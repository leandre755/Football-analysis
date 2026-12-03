"""Unit tests for core infrastructure, Double-Blind isolation, and null preservation."""

from __future__ import annotations

import ast
from pathlib import Path

from openpyxl import load_workbook

from football_analysis.collectors.core.excel_writer import write_workbook_report
from football_analysis.collectors.core.http_client import detect_upstream_gate
from football_analysis.collectors.core.models import SheetSpec, WorkbookReport, utc_now_iso
from football_analysis.collectors.core.odds_sanitizer import REDACTED_TOKEN, sanitize_sport_text

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
SRC_ROOT = Path(__file__).resolve().parents[2] / "src" / "football_analysis"


def test_double_blind_ast_isolation() -> None:
    """Verify core and sport collectors never import market modules."""
    targets = [
        SRC_ROOT / "collectors" / "core",
        SRC_ROOT / "collectors" / "sport",
    ]
    for folder in targets:
        if not folder.exists():
            continue
        for py_file in folder.rglob("*.py"):
            tree = ast.parse(py_file.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom) and node.module:
                    assert "market" not in node.module, f"Illegal market import in {py_file}"
                elif isinstance(node, ast.Import):
                    for alias in node.names:
                        assert "market" not in alias.name, f"Illegal market import in {py_file}"


def test_odds_sanitizer_redacts_odds_and_preserves_metrics() -> None:
    """Verify positive odds redaction and negative control on football metrics/dates."""
    none_val, count_none = sanitize_sport_text(None)
    assert none_val is None
    assert count_none == 0

    contaminated = "Victoire cotée à 1.85 chez 1xBet, pari conseillé Over 2.5 @ 1.92"
    cleaned, count = sanitize_sport_text(contaminated)
    assert cleaned is not None
    assert count >= 4
    for forbidden in ("1.85", "1xBet", "1.92", "pari conseillé"):
        assert forbidden.lower() not in cleaned.lower()
    assert REDACTED_TOKEN in cleaned

    safe_prose = "Victoire 2-1 le 24.11 avec 1.85 xG pour Arsenal (taille 1.85 m)"
    unchanged, safe_count = sanitize_sport_text(safe_prose)
    assert unchanged == safe_prose
    assert safe_count == 0


def test_upstream_gate_detection() -> None:
    """Detect Cloudflare Turnstile and Understat maintenance pages."""
    cf_html = (FIXTURES / "cloudflare_403.html").read_text(encoding="utf-8")
    assert detect_upstream_gate(403, cf_html, {"Server": "cloudflare"}) == "BLOCKED_ANTI_BOT"

    maint_html = (FIXTURES / "understat_maintenance.html").read_text(encoding="utf-8")
    assert detect_upstream_gate(200, maint_html) == "MAINTENANCE_UPSTREAM"

    assert detect_upstream_gate(200, "<html><body><p>Normal match stats</p></body></html>") is None


def test_excel_writer_preserves_null_cells(tmp_path: Path) -> None:
    """Ensure missing values remain true blank Excel cells and sheets stay <= 31 chars."""
    long_name = "Table_Very_Long_Name_With_Invalid_[Chars]:*?/\\"
    report = WorkbookReport(
        source="UnitTest",
        query="Test FC",
        entity_type="team",
        status="OK",
        fetched_at_utc=utc_now_iso(),
        provenance_url="https://example.org",
        collection_mode="LIVE",
        sheets=[
            SheetSpec(
                name=long_name,
                columns=["player", "xg", "notes"],
                rows=[["Player A", 1.25, None], ["Player B", None, "OK"]],
            )
        ],
    )
    out_xlsx = write_workbook_report(report, tmp_path / "null_check.xlsx")
    wb = load_workbook(out_xlsx)
    assert wb.sheetnames[0] == "00_Metadonnees"
    assert len(wb.sheetnames[1]) <= 31
    ws_data = wb[wb.sheetnames[1]]
    assert ws_data["C2"].value is None
    assert ws_data["B3"].value is None

    meta = {row[0]: row[1] for row in wb["00_Metadonnees"].iter_rows(min_row=2, values_only=True)}
    assert meta["null_cells_count"] == 2
