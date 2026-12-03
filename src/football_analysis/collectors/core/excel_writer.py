"""OpenPyXL workbook writer preserving honest null cells and metadata."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from football_analysis.collectors.core.models import SheetSpec, WorkbookReport

_INVALID_SHEET_CHARS = re.compile(r"[\[\]:*?/\\]")
_HEADER_FILL = PatternFill(start_color="DDEBF7", end_color="DDEBF7", fill_type="solid")
_HEADER_FONT = Font(bold=True, color="1F2937")
_META_HEADER_FILL = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")


def sanitize_sheet_name(raw_name: str, existing: set[str]) -> str:
    """Produce a valid unique Excel worksheet title (max 31 characters)."""
    cleaned = _INVALID_SHEET_CHARS.sub("_", raw_name).strip() or "Sheet"
    base = cleaned[:31]
    candidate = base
    suffix = 2
    while candidate in existing:
        tag = f"_{suffix}"
        candidate = f"{base[: 31 - len(tag)]}{tag}"
        suffix += 1
    existing.add(candidate)
    return candidate


def _normalize_cell_value(value: Any) -> Any:
    if value is None:
        return None
    if isinstance(value, (bool, int, float, str)):
        return value
    return str(value)


def _count_null_cells(sheets: list[SheetSpec]) -> int:
    total = 0
    for sheet in sheets:
        width = len(sheet.columns)
        for row in sheet.rows:
            padded = list(row) + [None] * max(0, width - len(row))
            total += sum(1 for val in padded[:width] if val is None)
    return total


def _apply_sheet_layout(ws: Any, sheet: SheetSpec, is_meta: bool = False) -> None:
    ws.append(list(sheet.columns))
    header_fill = _META_HEADER_FILL if is_meta else _HEADER_FILL
    for col_idx in range(1, len(sheet.columns) + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.font = _HEADER_FONT
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="left", vertical="center")

    width = len(sheet.columns)
    for row in sheet.rows:
        normalized = [_normalize_cell_value(v) for v in row[:width]]
        if len(normalized) < width:
            normalized.extend([None] * (width - len(normalized)))
        ws.append(normalized)

    ws.freeze_panes = "A2"
    if width > 0:
        last_col = get_column_letter(width)
        last_row = max(1, len(sheet.rows) + 1)
        ws.auto_filter.ref = f"A1:{last_col}{last_row}"

    for col_idx, header in enumerate(sheet.columns, start=1):
        max_len = len(str(header))
        for row in sheet.rows[:200]:
            if col_idx - 1 < len(row) and row[col_idx - 1] is not None:
                max_len = max(max_len, len(str(row[col_idx - 1])))
        ws.column_dimensions[get_column_letter(col_idx)].width = min(48, max(12, max_len + 3))


def write_workbook_report(report: WorkbookReport, out_path: str | Path) -> Path:
    """Write a ``WorkbookReport`` to an ``.xlsx`` file with ``00_Metadonnees`` first."""
    target = Path(out_path)
    target.parent.mkdir(parents=True, exist_ok=True)

    wb = Workbook()
    default_ws = wb.active
    used_names: set[str] = set()

    null_cells = _count_null_cells(report.sheets)
    total_rows = sum(len(s.rows) for s in report.sheets)
    warnings_text = " | ".join(report.warnings) if report.warnings else None

    meta_rows: list[list[Any]] = [
        ["source", report.source],
        ["query", report.query],
        ["entity_type", report.entity_type],
        ["status", report.status],
        ["collection_mode", report.collection_mode],
        ["fetched_at_utc", report.fetched_at_utc],
        ["provenance_url", report.provenance_url],
        ["sheets_data_count", len(report.sheets)],
        ["rows_data_count", total_rows],
        ["null_cells_count", null_cells],
        ["warnings", warnings_text],
    ]
    meta_sheet = SheetSpec(name="00_Metadonnees", columns=["Champ", "Valeur"], rows=meta_rows)
    default_ws.title = sanitize_sheet_name(meta_sheet.name, used_names)
    _apply_sheet_layout(default_ws, meta_sheet, is_meta=True)

    for sheet in report.sheets:
        title = sanitize_sheet_name(sheet.name, used_names)
        ws = wb.create_sheet(title=title)
        _apply_sheet_layout(ws, sheet, is_meta=False)

    wb.calculation.fullCalcOnLoad = True
    wb.save(target)
    return target
