"""StatsBomb Open Data collector exporting match and player metrics to Excel."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Literal

from football_analysis.collectors.core.excel_writer import write_workbook_report
from football_analysis.collectors.core.http_client import fetch_url
from football_analysis.collectors.core.models import (
    CollectorStatus,
    SheetSpec,
    WorkbookReport,
    utc_now_iso,
)
from football_analysis.collectors.sport.statsbomb_metrics import (
    PLAYER_COLUMNS,
    TEAM_COLUMNS,
    build_detail_row,
    norm_text,
    select_competitions,
)

_BASE = "https://raw.githubusercontent.com/statsbomb/open-data/master/data"


def _find_team_matches(
    team_query: str,
    comps: list[dict[str, Any]],
    max_comp_probes: int = 45,
) -> tuple[list[dict[str, Any]], dict[str, Any] | None]:
    q = norm_text(team_query)
    for comp in comps[:max_comp_probes]:
        url = f"{_BASE}/matches/{comp['competition_id']}/{comp['season_id']}.json"
        out = fetch_url(url, stealthy_headers=False)
        if out.status_code != 200:
            continue
        matches = out.as_json()
        matched = [
            m
            for m in matches
            if q in norm_text(m["home_team"]["home_team_name"])
            or q in norm_text(m["away_team"]["away_team_name"])
        ]
        if matched:
            matched.sort(key=lambda m: m.get("match_date", ""), reverse=True)
            return matched, comp
    return [], None


def _resolve_player_team(
    player_query: str,
    comps: list[dict[str, Any]],
    team_hint: str | None,
    max_probes: int = 24,
) -> tuple[str | None, list[dict[str, Any]], dict[str, Any] | None]:
    if team_hint:
        matches, comp = _find_team_matches(team_hint, comps)
        return player_query, matches, comp

    q = norm_text(player_query)
    seen_teams: set[str] = set()
    probes = 0
    for comp in comps[:12]:
        url = f"{_BASE}/matches/{comp['competition_id']}/{comp['season_id']}.json"
        out = fetch_url(url, stealthy_headers=False)
        if out.status_code != 200:
            continue
        matches = out.as_json()
        comp_probes = 0
        for match in matches:
            h_name = match["home_team"]["home_team_name"]
            a_name = match["away_team"]["away_team_name"]
            if h_name in seen_teams and a_name in seen_teams:
                continue
            seen_teams.update((h_name, a_name))
            probes += 1
            comp_probes += 1
            if probes > max_probes:
                return None, [], None
            if comp_probes > 3:
                break
            l_out = fetch_url(f"{_BASE}/lineups/{match['match_id']}.json", stealthy_headers=False)
            if l_out.status_code != 200:
                continue
            for team_entry in l_out.as_json():
                for pl in team_entry.get("lineup", []):
                    full = norm_text(pl.get("player_name", ""))
                    nick = norm_text(pl.get("player_nickname") or "")
                    if q in full or (nick and q in nick):
                        t_name = team_entry["team_name"]
                        t_matches = [
                            m
                            for m in matches
                            if m["home_team"]["home_team_name"] == t_name
                            or m["away_team"]["away_team_name"] == t_name
                        ]
                        t_matches.sort(key=lambda m: m.get("match_date", ""), reverse=True)
                        return pl.get("player_name"), t_matches, comp
    return None, [], None


def _collect_match_rows(
    matches: list[dict[str, Any]],
    comp: dict[str, Any],
    *,
    entity_type: str,
    query: str,
    resolved_name: str,
    max_matches: int,
) -> tuple[list[list[Any]], dict[str, float]]:
    rows: list[list[Any]] = []
    totals: dict[str, float] = {"xg": 0.0, "npxg": 0.0, "goals": 0.0, "shots": 0.0, "active": 0.0}
    for seq, match in enumerate(matches[:max_matches], start=1):
        ev_out = fetch_url(f"{_BASE}/events/{match['match_id']}.json", stealthy_headers=False)
        if ev_out.status_code != 200:
            continue
        row, m = build_detail_row(
            seq,
            match,
            comp,
            ev_out.as_json(),
            entity_type=entity_type,
            query=query,
            resolved_name=resolved_name,
        )
        rows.append(row)
        if m["xg"] is not None:
            totals["active"] += 1
            totals["xg"] += float(m["xg"])
            totals["npxg"] += float(m["npxg"])
            totals["goals"] += int(m["goals"])
            totals["shots"] += int(m["shots"])
    return rows, totals


def _save_empty_report(
    query: str,
    entity_type: str,
    status: CollectorStatus,
    url: str,
    warning: str,
    out_path: str | Path,
) -> WorkbookReport:
    report = WorkbookReport(
        source="StatsBomb Open Data",
        query=query,
        entity_type=entity_type,
        status=status,
        fetched_at_utc=utc_now_iso(),
        provenance_url=url,
        collection_mode="LIVE",
        warnings=[warning],
    )
    write_workbook_report(report, out_path)
    return report


def scrape_statsbomb(
    query: str,
    *,
    entity_type: Literal["team", "player"] = "team",
    out_path: str | Path,
    competition_id: int | None = None,
    season_id: int | None = None,
    team_hint: str | None = None,
    max_matches: int = 5,
) -> WorkbookReport:
    """Collect StatsBomb Open Data metrics for a team or player into an .xlsx file."""
    comps_url = f"{_BASE}/competitions.json"
    comps_out = fetch_url(comps_url, stealthy_headers=False)
    if comps_out.status_code != 200:
        return _save_empty_report(
            query,
            entity_type,
            comps_out.gate or "NOT_FOUND",
            comps_url,
            comps_out.error or f"HTTP {comps_out.status_code}",
            out_path,
        )

    comps = select_competitions(comps_out.as_json(), competition_id, season_id)
    if entity_type == "team":
        matches, comp = _find_team_matches(query, comps)
        resolved_name = query
    else:
        p_name, matches, comp = _resolve_player_team(query, comps, team_hint)
        resolved_name = p_name or query

    if not matches or comp is None:
        return _save_empty_report(
            query,
            entity_type,
            "NOT_FOUND",
            comps_url,
            "Aucune correspondance dans StatsBomb Open Data (archives publiques).",
            out_path,
        )

    rows, totals = _collect_match_rows(
        matches,
        comp,
        entity_type=entity_type,
        query=query,
        resolved_name=resolved_name,
        max_matches=max_matches,
    )
    n = len(rows)
    active_n = int(totals["active"])
    summary_rows = [
        ["resolved_entity", resolved_name],
        ["competition", f"{comp.get('competition_name')} ({comp.get('season_name')})"],
        ["matches_analyzed", n],
        ["matches_played", active_n if n else None],
        ["total_goals", int(totals["goals"]) if active_n else None],
        ["total_shots", int(totals["shots"]) if active_n else None],
        ["total_xg", round(totals["xg"], 3) if active_n else None],
        ["total_npxg", round(totals["npxg"], 3) if active_n else None],
        ["avg_npxg_per_match", round(totals["npxg"] / active_n, 3) if active_n else None],
    ]
    cols = TEAM_COLUMNS if entity_type == "team" else PLAYER_COLUMNS
    report = WorkbookReport(
        source="StatsBomb Open Data",
        query=query,
        entity_type=entity_type,
        status="OK" if n else "NOT_FOUND",
        fetched_at_utc=utc_now_iso(),
        provenance_url=f"{_BASE}/matches/{comp['competition_id']}/{comp['season_id']}.json",
        collection_mode="LIVE",
        sheets=[
            SheetSpec(name="Matchs_Detail", columns=cols, rows=rows),
            SheetSpec(
                name="Synthese_Metriques",
                columns=["Indicateur", "Valeur"],
                rows=summary_rows,
            ),
        ],
    )
    write_workbook_report(report, out_path)
    return report
