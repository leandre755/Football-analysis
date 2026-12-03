"""Live FotMob team and player statistics collector exporting to Excel."""

from __future__ import annotations

import json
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
from football_analysis.collectors.sport.fotmob_parser import (
    build_fotmob_search_variants,
    parse_fotmob_team_payload,
    pick_best_fotmob_suggestion,
)
from football_analysis.collectors.sport.fotmob_player_parser import (
    parse_fotmob_player_payload,
)

_BASE = "https://www.fotmob.com"


def _resolve_fotmob_entity(
    query: str,
    entity_type: Literal["team", "player"],
) -> tuple[str | None, str | None, CollectorStatus | None]:
    for term in build_fotmob_search_variants(query):
        url = f"{_BASE}/api/data/search/suggest?hits=8&lang=en&term={quote_plus(term)}"
        out = fetch_url(url, timeout=10, retries=1)
        if out.gate is not None:
            return None, None, out.gate
        if out.status_code != 200:
            continue
        try:
            groups = out.as_json()
        except json.JSONDecodeError:
            continue
        if not isinstance(groups, list):
            continue
        best = pick_best_fotmob_suggestion(groups, query, entity_type)
        if best and best.get("id") is not None:
            return str(best["id"]), str(best.get("name") or query), None
    return None, None, "NOT_FOUND"


def _parse_payload_by_type(
    payload: dict[str, Any],
    entity_type: Literal["team", "player"],
) -> tuple[list[SheetSpec], int]:
    if entity_type == "team":
        return parse_fotmob_team_payload(payload)
    return parse_fotmob_player_payload(payload)


def scrape_fotmob(
    query: str,
    *,
    entity_type: Literal["team", "player"] = "team",
    out_path: str | Path,
    local_file: str | Path | None = None,
) -> WorkbookReport:
    """Resolve team or player on FotMob and export Opta-grade stats to Excel."""
    if local_file is not None:
        src = Path(local_file)
        raw = src.read_text(encoding="utf-8-sig", errors="replace")
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError:
            payload = {}
        sheets, redactions = (
            _parse_payload_by_type(payload, entity_type) if isinstance(payload, dict) else ([], 0)
        )
        has_rows = any(s.rows for s in sheets)
        warnings = (
            [f"Double-Aveugle : {redactions} occurrence(s) masquée(s)."] if redactions else []
        )
        report = WorkbookReport(
            source="FotMob (Opta API)",
            query=query,
            entity_type=entity_type,
            status="LOCAL_IMPORT" if has_rows else "NOT_FOUND",
            fetched_at_utc=utc_now_iso(),
            provenance_url=str(src),
            collection_mode="LOCAL_FILE",
            sheets=sheets,
            warnings=warnings,
        )
        write_workbook_report(report, out_path)
        return report

    entity_id, resolved_name, gate = _resolve_fotmob_entity(query, entity_type)
    if gate is not None or not entity_id:
        report = WorkbookReport(
            source="FotMob (Opta API)",
            query=query,
            entity_type=entity_type,
            status=gate or "NOT_FOUND",
            fetched_at_utc=utc_now_iso(),
            provenance_url=f"{_BASE}/api/data/search/suggest?term={quote_plus(query)}",
            collection_mode="LIVE",
            warnings=["Entité introuvable ou accès bloqué sur FotMob."],
        )
        write_workbook_report(report, out_path)
        return report

    endpoint = (
        f"{_BASE}/api/data/teams?id={entity_id}"
        if entity_type == "team"
        else f"{_BASE}/api/data/playerData?id={entity_id}"
    )
    data_out = fetch_url(endpoint, timeout=15, retries=1)
    if data_out.gate is not None or data_out.status_code != 200:
        report = WorkbookReport(
            source="FotMob (Opta API)",
            query=resolved_name or query,
            entity_type=entity_type,
            status=data_out.gate or "NOT_FOUND",
            fetched_at_utc=utc_now_iso(),
            provenance_url=endpoint,
            collection_mode="LIVE",
            warnings=[f"Accès FotMob indisponible ({data_out.status_code})."],
        )
        write_workbook_report(report, out_path)
        return report

    try:
        payload = data_out.as_json()
    except json.JSONDecodeError:
        payload = {}

    sheets, redactions = (
        _parse_payload_by_type(payload, entity_type) if isinstance(payload, dict) else ([], 0)
    )
    has_rows = any(s.rows for s in sheets)
    warnings = [f"Double-Aveugle : {redactions} occurrence(s) masquée(s)."] if redactions else []
    report = WorkbookReport(
        source="FotMob (Opta API)",
        query=resolved_name or query,
        entity_type=entity_type,
        status="OK" if has_rows else "NOT_FOUND",
        fetched_at_utc=utc_now_iso(),
        provenance_url=endpoint,
        collection_mode="LIVE",
        sheets=sheets,
        warnings=warnings,
    )
    write_workbook_report(report, out_path)
    return report
