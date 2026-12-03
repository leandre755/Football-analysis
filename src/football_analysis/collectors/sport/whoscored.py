"""WhoScored team and player statistics collector exporting to Excel."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Literal
from urllib.parse import quote_plus

from football_analysis.collectors.core.excel_writer import write_workbook_report
from football_analysis.collectors.core.http_client import fetch_url
from football_analysis.collectors.core.models import (
    CollectorStatus,
    SheetSpec,
    WorkbookReport,
    utc_now_iso,
)

_BASE = "https://www.whoscored.com"
_LINK_RE = re.compile(r"^/(teams|players)/(\d+)/show/([^/?#]+)$", re.IGNORECASE)
_STATS_COLS = (
    "player_name team_name tournament season age height_cm weight_kg positions "
    "apps sub_on mins_played goals assists shots_per_game pass_success_pct "
    "aerial_won_per_game yellow_cards red_cards motm rating"
).split()


def _score_candidate(path: str, slug: str, query: str, entity_type: str) -> int:
    q_tokens = [t for t in re.split(r"\W+", query.lower()) if len(t) >= 2]
    slug_low = slug.lower()
    score = 50 if path.lower().startswith(f"/{entity_type}s/") else 0
    score += sum(20 for tok in q_tokens if tok in slug_low)
    if any(b in slug_low for b in ("-u19", "-u21", "-u23", "-women", "-ladies", "-b-team")):
        if not any(b.strip("-") in query.lower() for b in ("u19", "u21", "u23", "women")):
            score -= 30
    if any(slug_low.startswith(c) for c in ("england-", "france-", "spain-", "italy-", "germany-")):
        score += 15
    return score


def _resolve_entity(
    query: str,
    entity_type: str,
) -> tuple[str | None, str | None, CollectorStatus | None]:
    outcome = fetch_url(f"{_BASE}/Search/?t={quote_plus(query)}")
    if outcome.gate is not None:
        return None, None, outcome.gate
    if outcome.status_code != 200:
        return None, None, "NOT_FOUND"

    candidates: list[tuple[int, str, str]] = []
    for href in outcome.as_selector().css("a::attr(href)").getall():
        m = _LINK_RE.match(href.strip())
        if not m:
            continue
        kind, entity_id, slug = m.groups()
        if kind.lower() != f"{entity_type}s":
            continue
        candidates.append(
            (_score_candidate(href, slug, query, entity_type), entity_id, f"{_BASE}{href}")
        )
    if not candidates:
        return None, None, "NOT_FOUND"
    candidates.sort(key=lambda item: item[0], reverse=True)
    _, best_id, best_url = candidates[0]
    return best_id, best_url, None


def _extract_page_context(html: str) -> dict[str, str | None]:
    def _m(pattern: str) -> str | None:
        hit = re.search(pattern, html)
        return hit.group(1) if hit else None

    return {
        "team_id": _m(r"\bteamId\s*:\s*(\d+)"),
        "stage_id": _m(r"\bstageId\s*:\s*(\d+)"),
        "stage_name": _m(r'\bstageName\s*:\s*["\']([^"\']+)["\']'),
        "tournament_id": _m(r'"TournamentId"\s*:\s*(\d+)'),
        "tournament_name": _m(r'"TournamentName"\s*:\s*"([^"]+)"'),
        "region_name": _m(r'"RegionName"\s*:\s*"([^"]+)"'),
    }


def _round_opt(val: Any, digits: int) -> float | None:
    if val in (None, "", "-"):
        return None
    try:
        return round(float(val), digits)
    except (TypeError, ValueError):
        return None


def _stats_rows_from_json(payload: dict[str, Any]) -> list[list[Any]]:
    return [
        [
            it.get("name"),
            it.get("teamName"),
            it.get("tournamentName"),
            it.get("seasonName"),
            it.get("age"),
            it.get("height"),
            it.get("weight"),
            it.get("positionText") or it.get("playedPositionsShort"),
            it.get("apps"),
            it.get("subOn"),
            it.get("minsPlayed"),
            it.get("goal"),
            it.get("assistTotal"),
            _round_opt(it.get("shotsPerGame"), 2),
            _round_opt(it.get("passSuccess"), 1),
            _round_opt(it.get("aerialWonPerGame"), 2),
            it.get("yellowCard"),
            it.get("redCard"),
            it.get("manOfTheMatch"),
            _round_opt(it.get("rating"), 2),
        ]
        for it in (payload.get("playerTableStats") or [])
    ]


def _feed_params(entity_id: str, entity_type: str, ctx: dict[str, str | None]) -> dict[str, str]:
    return {
        "category": "summary",
        "subcategory": "all",
        "statsAccumulationType": "0",
        "isCurrent": "true",
        "playerId": entity_id if entity_type == "player" else "",
        "teamIds": entity_id if entity_type == "team" else "",
        "matchId": "",
        "stageId": (ctx["stage_id"] or "") if entity_type == "team" else "",
        "tournamentOptions": (ctx["tournament_id"] or "") if entity_type == "team" else "",
        "sortBy": "Rating",
        "sortAscending": "",
        "age": "",
        "ageComparisonType": "",
        "appearances": "",
        "appearancesComparisonType": "",
        "field": "Overall",
        "nationality": "",
        "positionOptions": "",
        "timeOfTheGameEnd": "",
        "timeOfTheGameStart": "",
        "isMinApp": "false",
        "page": "",
        "includeZeroValues": "true",
        "numberOfPlayersToPick": "30",
    }


def scrape_whoscored(
    query: str,
    *,
    entity_type: Literal["team", "player"] = "team",
    out_path: str | Path,
    local_file: str | Path | None = None,
) -> WorkbookReport:
    """Resolve team or player on WhoScored and export statistics to Excel."""
    if local_file is not None:
        raw = Path(local_file).read_text(encoding="utf-8", errors="replace")
        try:
            payload = json.loads(raw) if raw.lstrip().startswith("{") else {}
        except json.JSONDecodeError:
            payload = {}
        rows = _stats_rows_from_json(payload)
        report = WorkbookReport(
            source="WhoScored",
            query=query,
            entity_type=entity_type,
            status="LOCAL_IMPORT" if rows else "NOT_FOUND",
            fetched_at_utc=utc_now_iso(),
            provenance_url=str(local_file),
            collection_mode="LOCAL_FILE",
            sheets=[SheetSpec(name="Stats_WhoScored", columns=_STATS_COLS, rows=rows)],
        )
        write_workbook_report(report, out_path)
        return report

    entity_id, entity_url, gate = _resolve_entity(query, entity_type)
    if gate is not None or not entity_id or not entity_url:
        report = WorkbookReport(
            source="WhoScored",
            query=query,
            entity_type=entity_type,
            status=gate or "NOT_FOUND",
            fetched_at_utc=utc_now_iso(),
            provenance_url=f"{_BASE}/Search/?t={quote_plus(query)}",
            collection_mode="LIVE",
            warnings=["Entité introuvable ou bloquée sur WhoScored."],
        )
        write_workbook_report(report, out_path)
        return report

    page_out = fetch_url(entity_url)
    if page_out.gate is not None or page_out.status_code != 200:
        report = WorkbookReport(
            source="WhoScored",
            query=query,
            entity_type=entity_type,
            status=page_out.gate or "NOT_FOUND",
            fetched_at_utc=utc_now_iso(),
            provenance_url=entity_url,
            collection_mode="LIVE",
            warnings=[f"Accès WhoScored indisponible ({page_out.status_code})."],
        )
        write_workbook_report(report, out_path)
        return report

    ctx = _extract_page_context(page_out.text)
    feed_out = fetch_url(
        f"{_BASE}/StatisticsFeed/1/GetPlayerStatistics",
        params=_feed_params(entity_id, entity_type, ctx),
        headers={
            "X-Requested-With": "XMLHttpRequest",
            "Referer": entity_url,
            "Accept": "application/json, text/javascript, */*; q=0.01",
        },
    )
    rows: list[list[Any]] = []
    if feed_out.status_code == 200:
        try:
            rows = _stats_rows_from_json(feed_out.as_json())
        except json.JSONDecodeError:
            rows = []
    ctx_rows = [["entity_id", entity_id], *[[k, v] for k, v in ctx.items()]]
    report = WorkbookReport(
        source="WhoScored",
        query=query,
        entity_type=entity_type,
        status="OK" if rows else (feed_out.gate or "NOT_FOUND"),
        fetched_at_utc=utc_now_iso(),
        provenance_url=entity_url,
        collection_mode="LIVE",
        sheets=[
            SheetSpec(name="Contexte_Tournoi", columns=["Champ", "Valeur"], rows=ctx_rows),
            SheetSpec(name="Stats_WhoScored", columns=_STATS_COLS, rows=rows),
        ],
    )
    write_workbook_report(report, out_path)
    return report
