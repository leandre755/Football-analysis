"""Understat collector with maintenance detection and local HTML/JSON parsing."""

from __future__ import annotations

from pathlib import Path
from typing import Literal

from football_analysis.collectors.core.excel_writer import write_workbook_report
from football_analysis.collectors.core.http_client import detect_upstream_gate, fetch_url
from football_analysis.collectors.core.models import (
    CollectorStatus,
    WorkbookReport,
    utc_now_iso,
)
from football_analysis.collectors.sport.understat_parser import (
    build_understat_sheets,
    parse_understat_content,
)

__all__ = ["parse_understat_content", "scrape_understat"]

_BASE = "https://understat.com"
_LEAGUES = ("EPL", "Ligue_1", "La_liga", "Serie_A", "Bundesliga")


def _save_gate_report(
    query: str,
    entity_type: str,
    status: CollectorStatus,
    url: str,
    mode: Literal["LIVE", "LOCAL_FILE"],
    warning: str,
    out_path: str | Path,
) -> WorkbookReport:
    report = WorkbookReport(
        source="Understat",
        query=query,
        entity_type=entity_type,
        status=status,
        fetched_at_utc=utc_now_iso(),
        provenance_url=url,
        collection_mode=mode,
        sheets=build_understat_sheets({}, query=query, entity_type=entity_type),
        warnings=[warning],
    )
    write_workbook_report(report, out_path)
    return report


def scrape_understat(
    query: str,
    *,
    entity_type: Literal["team", "player"] = "team",
    out_path: str | Path,
    season: str = "2025",
    local_file: str | Path | None = None,
) -> WorkbookReport:
    """Collect Understat xG/PPDA/deep data or detect maintenance / parse local export."""
    if local_file is not None:
        raw_text = Path(local_file).read_text(encoding="utf-8", errors="replace")
        gate = detect_upstream_gate(200, raw_text)
        if gate is not None:
            return _save_gate_report(
                query,
                entity_type,
                gate,
                str(local_file),
                "LOCAL_FILE",
                f"Fichier local Understat bloqué/indisponible ({gate}).",
                out_path,
            )
        payload = parse_understat_content(raw_text)
        sheets = build_understat_sheets(payload, query=query, entity_type=entity_type)
        status: CollectorStatus = "LOCAL_IMPORT" if any(s.rows for s in sheets) else "NOT_FOUND"
        report = WorkbookReport(
            source="Understat",
            query=query,
            entity_type=entity_type,
            status=status,
            fetched_at_utc=utc_now_iso(),
            provenance_url=str(local_file),
            collection_mode="LOCAL_FILE",
            sheets=sheets,
        )
        write_workbook_report(report, out_path)
        return report

    if entity_type == "team":
        slug = query.strip().replace(" ", "_")
        urls = [f"{_BASE}/team/{slug}/{season}"]
    else:
        urls = [f"{_BASE}/league/{lg}/{season}" for lg in _LEAGUES]

    last_url = urls[0]
    for url in urls:
        outcome = fetch_url(url)
        last_url = outcome.final_url
        if outcome.gate is not None:
            return _save_gate_report(
                query,
                entity_type,
                outcome.gate,
                outcome.final_url,
                "LIVE",
                f"Understat indisponible ({outcome.gate}). Passer --local-file quand disponible.",
                out_path,
            )
        payload = parse_understat_content(outcome.text)
        sheets = build_understat_sheets(payload, query=query, entity_type=entity_type)
        if any(s.rows for s in sheets):
            report = WorkbookReport(
                source="Understat",
                query=query,
                entity_type=entity_type,
                status="OK",
                fetched_at_utc=utc_now_iso(),
                provenance_url=outcome.final_url,
                collection_mode="LIVE",
                sheets=sheets,
            )
            write_workbook_report(report, out_path)
            return report

    return _save_gate_report(
        query,
        entity_type,
        "NOT_FOUND",
        last_url,
        "LIVE",
        "Aucune donnée Understat trouvée pour cette requête.",
        out_path,
    )
