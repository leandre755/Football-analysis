"""Isolated 1xBet match odds collector & vig-removal exporter (Branch B only)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from urllib.parse import quote_plus

from football_analysis.collectors.core.excel_writer import write_workbook_report
from football_analysis.collectors.core.http_client import fetch_url
from football_analysis.collectors.core.models import (
    CollectorStatus,
    WorkbookReport,
    utc_now_iso,
)
from football_analysis.collectors.market.odds_1xbet_math import OddsOption, build_market_sheets
from football_analysis.collectors.market.odds_1xbet_parser import (
    extract_first_team,
    parse_csv_options,
    parse_game_options,
    parse_html_options,
    select_best_game,
)

_BASE_FEED = "https://1xbet.com/service-api/LineFeed"


def _scrape_local(
    src: Path,
    match_query: str,
    match_date: str | None,
    out_path: str | Path,
) -> WorkbookReport:
    match_meta: dict[str, Any] | None = None
    options: list[OddsOption] = []
    if src.suffix.lower() == ".json":
        try:
            data = json.loads(src.read_text(encoding="utf-8-sig"))
            match_meta = select_best_game(data, match_query, match_date)
            if match_meta is not None:
                options = parse_game_options(match_meta)
        except json.JSONDecodeError:
            match_meta, options = None, []
    elif src.suffix.lower() == ".csv":
        options = parse_csv_options(src)
    else:
        options = parse_html_options(src.read_text(encoding="utf-8", errors="replace"))

    status: CollectorStatus = "LOCAL_IMPORT" if options else "NOT_FOUND"
    report = WorkbookReport(
        source="1xBet (Branch B)",
        query=f"{match_query} | {match_date}" if match_date else match_query,
        entity_type="match_odds",
        status=status,
        fetched_at_utc=utc_now_iso(),
        provenance_url=str(src),
        collection_mode="LOCAL_FILE",
        sheets=build_market_sheets(match_meta, options, match_date),
    )
    write_workbook_report(report, out_path)
    return report


def scrape_1xbet_odds(
    match_query: str,
    *,
    match_date: str | None = None,
    out_path: str | Path,
    local_file: str | Path | None = None,
) -> WorkbookReport:
    """Fetch 1xBet match odds or parse local JSON/HTML/CSV export into a separate workbook."""
    if local_file is not None:
        return _scrape_local(Path(local_file), match_query, match_date, out_path)

    first_team = extract_first_team(match_query)
    search_url = f"{_BASE_FEED}/Web_SearchZip?text={quote_plus(first_team)}&limit=25&lng=fr"
    out = fetch_url(search_url)
    if out.gate is not None:
        report = WorkbookReport(
            source="1xBet (Branch B)",
            query=f"{match_query} | {match_date}" if match_date else match_query,
            entity_type="match_odds",
            status=out.gate,
            fetched_at_utc=utc_now_iso(),
            provenance_url=out.final_url,
            collection_mode="LIVE",
            sheets=build_market_sheets(None, [], match_date),
            warnings=[
                f"API 1xBet bloquée par anti-bot ({out.status_code}). "
                "Enregistre le JSON/HTML du match depuis ton navigateur puis passe --local-file."
            ],
        )
        write_workbook_report(report, out_path)
        return report

    chosen: dict[str, Any] | None = None
    prov_url = out.final_url
    try:
        chosen = select_best_game(out.as_json(), match_query, match_date)
    except Exception:
        chosen = None

    if chosen is None:
        feed_url = f"{_BASE_FEED}/Get1x2_VZip?sports=1&count=250&lng=fr&mode=4"
        feed_out = fetch_url(feed_url)
        if feed_out.status_code == 200:
            try:
                chosen = select_best_game(feed_out.as_json(), match_query, match_date)
                prov_url = feed_out.final_url
            except Exception:
                chosen = None

    options: list[OddsOption] = []
    if chosen is not None:
        gid = chosen.get("I")
        if gid and not chosen.get("GE"):
            detail_url = (
                f"{_BASE_FEED}/GetGameZip?id={gid}&lng=fr"
                "&isSubGames=true&GroupEvents=true&countevents=250&grMode=4"
            )
            detail_out = fetch_url(detail_url)
            if detail_out.status_code == 200:
                try:
                    detail_val = detail_out.as_json().get("Value")
                    if isinstance(detail_val, dict):
                        chosen = detail_val
                        prov_url = detail_out.final_url
                except Exception:
                    pass
        options = parse_game_options(chosen)

    report = WorkbookReport(
        source="1xBet (Branch B)",
        query=f"{match_query} | {match_date}" if match_date else match_query,
        entity_type="match_odds",
        status="OK" if options else "NOT_FOUND",
        fetched_at_utc=utc_now_iso(),
        provenance_url=prov_url,
        collection_mode="LIVE",
        sheets=build_market_sheets(chosen, options, match_date),
    )
    write_workbook_report(report, out_path)
    return report
