"""Collecteur unifié de statistiques avancées (22 indicateurs) via FotMob live + exports locaux."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any, Literal

from football_analysis.collectors.core.excel_writer import write_workbook_report
from football_analysis.collectors.core.http_client import fetch_url
from football_analysis.collectors.core.models import SheetSpec, WorkbookReport, utc_now_iso
from football_analysis.collectors.core.odds_sanitizer import sanitize_sport_text
from football_analysis.collectors.sport.fbref import parse_fbref_csv, parse_fbref_html_tables
from football_analysis.collectors.sport.fotmob import _BASE, _resolve_fotmob_entity
from football_analysis.collectors.sport.understat_parser import (
    build_understat_sheets,
    parse_understat_content,
)

_STAT_KEYS: tuple[tuple[str, str], ...] = (
    ("expected_goals", "xG"),
    ("expected_goals_non_penalty", "npxG"),
    ("expected_goals_on_target", "xGOT_PSxG"),
    ("expected_goals_open_play", "xG_open_play"),
    ("expected_goals_set_play", "xG_set_play"),
    ("touches_opp_box", "touches_opp_box"),
    ("passes", "passes_total"),
    ("accurate_passes", "passes_accurate"),
    ("own_half_passes", "own_half_passes"),
    ("opposition_half_passes", "opp_half_passes"),
    ("accurate_crosses", "accurate_crosses"),
    ("matchstats.headers.tackles", "tackles"),
    ("interceptions", "interceptions"),
    ("shot_blocks", "blocks"),
    ("clearances", "clearances"),
    ("aerials_won", "aerials_won"),
    ("ground_duels_won", "ground_duels_won"),
    ("keeper_saves", "keeper_saves"),
    ("fouls", "fouls_committed"),
)

_NUM_RE = re.compile(r"([+-]?\d+(?:\.\d+)?)")


def _parse_stat_num(raw: Any) -> float | None:
    if raw is None or isinstance(raw, bool):
        return None
    if isinstance(raw, (int, float)):
        return float(raw)
    if isinstance(raw, str):
        head = raw.strip().split("(", 1)[0].strip().replace(",", "")
        m = _NUM_RE.search(head)
        return float(m.group(1)) if m else None
    return None


def _extract_match_side_stats(
    match_payload: dict[str, Any],
    team_id: int,
) -> dict[str, Any] | None:
    general = match_payload.get("general") or {}
    home = general.get("homeTeam") or {}
    away = general.get("awayTeam") or {}
    if home.get("id") == team_id:
        idx, opp_idx, side, opp_name = 0, 1, "Domicile", away.get("name")
    elif away.get("id") == team_id:
        idx, opp_idx, side, opp_name = 1, 0, "Exterieur", home.get("name")
    else:
        return None

    raw_map: dict[str, tuple[Any, Any]] = {}
    groups = (
        (match_payload.get("content") or {})
        .get("stats", {})
        .get("Periods", {})
        .get("All", {})
        .get("stats", [])
    )
    for grp in groups:
        for item in grp.get("stats") or []:
            key = item.get("key")
            vals = item.get("stats")
            if key and isinstance(vals, list) and len(vals) == 2 and key not in raw_map:
                raw_map[key] = (vals[idx], vals[opp_idx])

    row: dict[str, Any] = {
        "match_id": general.get("matchId"),
        "utc_time": (general.get("matchTimeUTCDate") or "")[:10] or None,
        "league": general.get("leagueName"),
        "side": side,
        "opponent": sanitize_sport_text(str(opp_name or ""))[0] or None,
    }
    for key, col in _STAT_KEYS:
        pair = raw_map.get(key)
        row[col] = _parse_stat_num(pair[0]) if pair else None
        if key == "opposition_half_passes":
            row["opp_team_opp_half_passes"] = _parse_stat_num(pair[1]) if pair else None
        if key == "own_half_passes":
            row["opp_team_own_half_passes"] = _parse_stat_num(pair[1]) if pair else None

    tkl, intr = row.get("tackles"), row.get("interceptions")
    row["tackles_plus_interceptions"] = (
        round(tkl + intr, 2) if (tkl is not None and intr is not None) else None
    )
    my_opp, their_opp = row.get("opp_half_passes"), row.get("opp_team_opp_half_passes")
    if my_opp is not None and their_opp is not None and (my_opp + their_opp) > 0:
        row["opp_half_tilt_pct"] = round(100.0 * my_opp / (my_opp + their_opp), 1)
    else:
        row["opp_half_tilt_pct"] = None

    their_own = row.get("opp_team_own_half_passes")
    fouls = row.get("fouls_committed") or 0.0
    def_actions = (tkl or 0.0) + (intr or 0.0) + fouls
    row["ppda_proxy"] = (
        round(their_own / def_actions, 2) if (their_own is not None and def_actions > 0) else None
    )
    return row


def _extract_key_starters(
    match_payload: dict[str, Any],
    team_id: int,
    max_players: int,
) -> list[tuple[int, str, bool]]:
    general = match_payload.get("general") or {}
    home_id = (general.get("homeTeam") or {}).get("id")
    side_key = "homeTeam" if home_id == team_id else "awayTeam"
    starters = ((match_payload.get("content") or {}).get("lineup") or {}).get(side_key, {}).get(
        "starters"
    ) or []
    gk_list: list[tuple[int, str, bool]] = []
    outfield: list[tuple[float, int, str]] = []
    for p in starters:
        pid = p.get("id")
        if pid is None:
            continue
        name = sanitize_sport_text(str(p.get("name") or ""))[0] or str(pid)
        is_gk = p.get("positionId") == 11 or bool(p.get("isGoalkeeper"))
        if is_gk:
            gk_list.append((int(pid), name, True))
        else:
            rating = _parse_stat_num((p.get("performance") or {}).get("rating")) or 0.0
            outfield.append((rating, int(pid), name))
    outfield.sort(reverse=True)
    picked = gk_list[:1] + [
        (pid, name, False) for _, pid, name in outfield[: max(0, max_players - 1)]
    ]
    return picked


def _avg_subset(rows: list[dict[str, Any]], cols: list[str]) -> dict[str, float | None]:
    out: dict[str, float | None] = {}
    for c in cols:
        vals = [r[c] for r in rows if isinstance(r.get(c), (int, float))]
        out[c] = round(sum(vals) / len(vals), 2) if vals else None
    return out


def _collect_player_metrics(player_id: int) -> tuple[list[list[Any]], dict[str, Any]]:
    p_out = fetch_url(f"{_BASE}/api/data/playerData?id={player_id}", timeout=15, retries=1)
    if p_out.gate is not None or p_out.status_code != 200:
        return [], {}
    payload = p_out.as_json()
    p_name = sanitize_sport_text(str(payload.get("name") or player_id))[0]
    groups = ((payload.get("firstSeasonStats") or {}).get("statsSection") or {}).get("items") or []
    rows: list[list[Any]] = []
    metrics_map: dict[str, Any] = {}
    for grp in groups:
        sec = grp.get("title")
        for it in grp.get("items") or []:
            title = it.get("title")
            val = _parse_stat_num(it.get("statValue"))
            per90 = _parse_stat_num(it.get("per90"))
            pct = _parse_stat_num(it.get("percentileRank"))
            if title:
                metrics_map[title] = val
            rows.append([p_name, sec, title, val, per90, pct])
    return rows, metrics_map


def _build_coverage_rows(
    *,
    entity_type: Literal["team", "player"],
    team_avgs: dict[str, float | None],
    player_metrics: dict[str, Any],
    gk_metrics: dict[str, Any],
    squad_agg: dict[str, Any],
    has_fbref: bool,
    has_understat: bool,
) -> list[list[Any]]:
    def _val(team_k: str | None, player_k: str | None, *, gk: bool = False) -> Any:
        if entity_type == "player" and player_k:
            return player_metrics.get(player_k)
        if team_k and team_avgs.get(team_k) is not None:
            return team_avgs.get(team_k)
        if gk and player_k:
            return gk_metrics.get(player_k)
        if player_k:
            return squad_agg.get(player_k)
        return None

    fb_src = "Fichier local FBref" if has_fbref else "Non disponible en direct (FBref 403)"
    us_src = "Fichier local Understat" if has_understat else "Non disponible en direct (Understat)"

    specs = (
        ("Tir / Finition", "xG", _val("xG", "xG"), "FotMob Live"),
        ("Tir / Finition", "npxG", _val("npxG", "xG excl. penalty"), "FotMob Live"),
        ("Tir / Finition", "PSxG / xGOT", _val("xGOT_PSxG", "xGOT"), "FotMob Live"),
        ("Creation", "xA", _val(None, "xA"), "FotMob Live (joueurs)"),
        ("Creation", "xAG", None, fb_src),
        ("Creation", "SCA", None, fb_src),
        ("Creation", "GCA", None, fb_src),
        (
            "Creation",
            "Key Passes / Chances created",
            _val(None, "Chances created"),
            "FotMob Live (joueurs)",
        ),
        ("Progression", "xT (Expected Threat)", None, "Payant (Opta/StatsBomb event)"),
        (
            "Progression",
            "Passes cassant des lignes",
            _val(None, "Line-breaking passes"),
            "FotMob Live (proxy)",
        ),
        ("Progression", "Progressive Passes (10m+)", None, fb_src),
        ("Progression", "Progressive Carries (10m+)", None, fb_src),
        ("Progression", "xGChain", None, us_src),
        ("Progression", "xGBuildup", None, us_src),
        (
            "Progression",
            "Part passes moitie adverse (proxy Field Tilt %)",
            _val("opp_half_tilt_pct", None),
            "FotMob Live (proxy)",
        ),
        (
            "Defense / Pressing",
            "PPDA (proxy FotMob : passes adv. / act. def.)",
            _val("ppda_proxy", None),
            "FotMob Live (proxy) / Understat",
        ),
        (
            "Defense / Pressing",
            "Tackles + Interceptions",
            _val("tackles_plus_interceptions", "Tackles"),
            "FotMob Live",
        ),
        ("Defense / Pressing", "Recoveries", _val(None, "Recoveries"), "FotMob Live (joueurs)"),
        (
            "Defense / Pressing",
            "Aerial Duels Won %",
            _val(None, "Aerials won %"),
            "FotMob Live (joueurs)",
        ),
        (
            "Gardiens",
            "PSxG +/- (Goals Prevented)",
            _val(None, "Goals prevented", gk=True),
            "FotMob Live (gardien)",
        ),
        (
            "Gardiens",
            "Crosses Stopped % / High claims",
            _val(None, "High claims", gk=True),
            "FotMob Live (High claims) / FBref",
        ),
        (
            "Gardiens",
            "OPA (Acted as sweeper)",
            _val(None, "Acted as sweeper", gk=True),
            "FotMob Live (gardien)",
        ),
    )
    return [[cat, name, val, src] for cat, name, val, src in specs]


def _collect_team_sheets(
    team_id: int,
    *,
    last_n: int,
    league_only: bool,
    before_utc: str | None,
    with_squad: bool,
    max_players: int,
) -> tuple[list[SheetSpec], dict[str, float | None], dict[str, Any], dict[str, Any]]:
    team_out = fetch_url(f"{_BASE}/api/data/teams?id={team_id}", timeout=15, retries=1)
    if team_out.gate is not None or team_out.status_code != 200:
        return [], {}, {}, {}
    payload = team_out.as_json()
    main_league = ((payload.get("overview") or {}).get("lastLineupStats") or {}).get(
        "tournamentName"
    )
    if not main_league:
        main_league = (payload.get("details") or {}).get("sportsTeam", {}).get("leagueName")
    fixtures = (payload.get("fixtures") or {}).get("allFixtures", {}).get("fixtures") or []
    finished = [f for f in fixtures if (f.get("status") or {}).get("finished")]
    if before_utc:
        finished = [
            f for f in finished if ((f.get("status") or {}).get("utcTime") or "") < before_utc
        ]
    if league_only and main_league:
        league_fin = [f for f in finished if (f.get("tournament") or {}).get("name") == main_league]
        if league_fin:
            finished = league_fin
    selected = finished[-max(1, min(last_n, 10)) :]

    match_rows: list[dict[str, Any]] = []
    last_match_json: dict[str, Any] | None = None
    for fix in selected:
        mid = fix.get("id")
        if mid is None:
            continue
        m_out = fetch_url(f"{_BASE}/api/data/matchDetails?matchId={mid}", timeout=15, retries=1)
        if m_out.gate is not None or m_out.status_code != 200:
            continue
        try:
            m_json = m_out.as_json()
        except json.JSONDecodeError:
            continue
        parsed = _extract_match_side_stats(m_json, team_id)
        if parsed:
            match_rows.append(parsed)
            last_match_json = m_json

    cols = [
        "match_id",
        "utc_time",
        "league",
        "side",
        "opponent",
        "xG",
        "npxG",
        "xGOT_PSxG",
        "xG_open_play",
        "xG_set_play",
        "touches_opp_box",
        "opp_half_passes",
        "opp_half_tilt_pct",
        "ppda_proxy",
        "accurate_crosses",
        "tackles",
        "interceptions",
        "tackles_plus_interceptions",
        "blocks",
        "clearances",
        "aerials_won",
        "ground_duels_won",
        "keeper_saves",
        "fouls_committed",
    ]
    metric_cols = cols[5:]
    avgs = _avg_subset(match_rows, metric_cols)
    dom_avgs = _avg_subset([r for r in match_rows if r.get("side") == "Domicile"], metric_cols)
    ext_avgs = _avg_subset([r for r in match_rows if r.get("side") == "Exterieur"], metric_cols)

    split_rows = [[c, avgs[c], dom_avgs[c], ext_avgs[c]] for c in metric_cols]
    sheets = [
        SheetSpec(
            name="Matchs_Avances_FotMob",
            columns=cols,
            rows=[[r.get(c) for c in cols] for r in match_rows],
        ),
        SheetSpec(
            name="Resume_Dom_Ext",
            columns=["Indicateur", "Moyenne_Globale", "Moyenne_Domicile", "Moyenne_Exterieur"],
            rows=split_rows,
        ),
    ]

    gk_metrics: dict[str, Any] = {}
    squad_agg: dict[str, Any] = {}
    if with_squad and last_match_json is not None and max_players > 0:
        squad_rows: list[list[Any]] = []
        picked = _extract_key_starters(last_match_json, team_id, max_players)
        agg_lists: dict[str, list[float]] = {
            k: []
            for k in (
                "xA",
                "Chances created",
                "Line-breaking passes",
                "Recoveries",
                "Aerials won %",
            )
        }
        for pid, _pname, is_gk in picked:
            p_rows, p_map = _collect_player_metrics(pid)
            squad_rows.extend(p_rows)
            if is_gk:
                gk_metrics = p_map
            else:
                for k in agg_lists:
                    if isinstance(p_map.get(k), (int, float)):
                        agg_lists[k].append(float(p_map[k]))
        for k, vals in agg_lists.items():
            if vals:
                squad_agg[k] = round(sum(vals) / len(vals), 2)
        if squad_rows:
            sheets.append(
                SheetSpec(
                    name="Joueurs_Cles_et_Gardien",
                    columns=["joueur", "categorie", "indicateur", "valeur", "par_90", "percentile"],
                    rows=squad_rows,
                )
            )
    return sheets, avgs, gk_metrics, squad_agg


def collect_advanced_stats(
    query: str,
    *,
    entity_type: Literal["team", "player"] = "team",
    last_n: int = 5,
    league_only: bool = True,
    before_utc: str | None = None,
    with_squad: bool = True,
    max_players: int = 5,
    out_path: str | Path,
    fbref_file: str | Path | None = None,
    understat_file: str | Path | None = None,
) -> WorkbookReport:
    """Collect live FotMob advanced stats (team+GK+starters or player) + optional local exports."""
    entity_id, resolved_name, gate = _resolve_fotmob_entity(query, entity_type)
    if gate is not None or not entity_id:
        report = WorkbookReport(
            source="FotMob + Exports locaux",
            query=query,
            entity_type=entity_type,
            status=gate or "NOT_FOUND",
            fetched_at_utc=utc_now_iso(),
            provenance_url=_BASE,
            collection_mode="LIVE",
            warnings=["Entité introuvable sur FotMob."],
        )
        write_workbook_report(report, out_path)
        return report

    tid = int(entity_id)
    team_avgs: dict[str, float | None] = {}
    player_metrics: dict[str, Any] = {}
    gk_metrics: dict[str, Any] = {}
    squad_agg: dict[str, Any] = {}

    if entity_type == "team":
        sheets, team_avgs, gk_metrics, squad_agg = _collect_team_sheets(
            tid,
            last_n=last_n,
            league_only=league_only,
            before_utc=before_utc,
            with_squad=with_squad,
            max_players=max_players,
        )
    else:
        p_rows, player_metrics = _collect_player_metrics(tid)
        sheets = [
            SheetSpec(
                name="Joueur_Avance_FotMob",
                columns=["joueur", "categorie", "indicateur", "valeur", "par_90", "percentile"],
                rows=p_rows,
            )
        ]

    has_fbref, has_understat = False, False
    if fbref_file is not None and Path(fbref_file).is_file():
        fb_path = Path(fbref_file)
        fb_raw = fb_path.read_text(encoding="utf-8-sig", errors="replace")
        fb_sheets = (
            parse_fbref_csv(fb_raw)
            if fb_path.suffix.lower() == ".csv"
            else parse_fbref_html_tables(fb_raw)
        )
        if any(s.rows for s in fb_sheets):
            has_fbref = True
            sheets.extend(fb_sheets)
    if understat_file is not None and Path(understat_file).is_file():
        us_payload = parse_understat_content(
            Path(understat_file).read_text(encoding="utf-8-sig", errors="replace")
        )
        us_sheets = build_understat_sheets(us_payload, query=query, entity_type=entity_type)
        if any(s.rows for s in us_sheets):
            has_understat = True
            sheets.extend(us_sheets)

    cov_rows = _build_coverage_rows(
        entity_type=entity_type,
        team_avgs=team_avgs,
        player_metrics=player_metrics,
        gk_metrics=gk_metrics,
        squad_agg=squad_agg,
        has_fbref=has_fbref,
        has_understat=has_understat,
    )
    sheets.insert(
        0,
        SheetSpec(
            name="Couverture_22_Indicateurs",
            columns=["Categorie", "Indicateur", "Valeur_ou_Moyenne", "Source_ou_Statut"],
            rows=cov_rows,
        ),
    )
    endpoint_path = "teams" if entity_type == "team" else "playerData"
    report = WorkbookReport(
        source="FotMob + Exports locaux",
        query=resolved_name or query,
        entity_type=entity_type,
        status="OK" if any(s.rows for s in sheets[1:]) else "NOT_FOUND",
        fetched_at_utc=utc_now_iso(),
        provenance_url=f"{_BASE}/api/data/{endpoint_path}?id={tid}",
        collection_mode="LIVE",
        sheets=sheets,
    )
    write_workbook_report(report, out_path)
    return report


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Collecteur unifié stats avancées FotMob + exports."
    )
    parser.add_argument("--query", required=True, help="Nom de l'équipe ou du joueur")
    parser.add_argument("--type", dest="entity_type", choices=("team", "player"), default="team")
    parser.add_argument("--last-n", type=int, default=5, help="Nombre de matchs récents (équipe)")
    parser.add_argument("--all-comps", action="store_true", help="Inclure toutes compétitions")
    parser.add_argument(
        "--before-utc", default=None, help="Mur temporel ISO (ex. 2026-11-29T12:00:00Z)"
    )
    parser.add_argument(
        "--no-squad", action="store_true", help="Ne pas charger gardien + joueurs clés"
    )
    parser.add_argument(
        "--max-players", type=int, default=5, help="Nb max de titulaires clés (équipe)"
    )
    parser.add_argument("--out", required=True, help="Chemin du fichier .xlsx de sortie")
    parser.add_argument(
        "--fbref-file", default=None, help="Export HTML/CSV local FBref (optionnel)"
    )
    parser.add_argument(
        "--understat-file", default=None, help="Export HTML/JSON local Understat (opt.)"
    )
    args = parser.parse_args()
    rep = collect_advanced_stats(
        args.query,
        entity_type=args.entity_type,
        last_n=args.last_n,
        league_only=not args.all_comps,
        before_utc=args.before_utc,
        with_squad=not args.no_squad,
        max_players=args.max_players,
        out_path=args.out,
        fbref_file=args.fbref_file,
        understat_file=args.understat_file,
    )
    print(f"Statut: {rep.status} | Entité: {rep.query} | Fichier: {args.out}")
    for row in rep.sheets[0].rows:
        print(f"  - [{row[0]}] {row[1]}: {row[2]} ({row[3]})")


if __name__ == "__main__":
    main()
