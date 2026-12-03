"""FBref collector using Scrapling Fetcher and Selector with local HTML/CSV import."""

from __future__ import annotations

import csv
import re
import time
import unicodedata
from pathlib import Path
from typing import Any, Literal
from urllib.parse import quote_plus

from scrapling.parser import Selector

from football_analysis.collectors.core.excel_writer import write_workbook_report
from football_analysis.collectors.core.http_client import (
    FetchOutcome,
    detect_upstream_gate,
    fetch_url,
)
from football_analysis.collectors.core.models import (
    CollectionMode,
    CollectorStatus,
    SheetSpec,
    WorkbookReport,
    utc_now_iso,
)

_FBREF_BASE = "https://fbref.com"
_COMMENT_BLOCK_RE = re.compile(r"<!--((?:(?!-->).)*?)-->", re.S)
_STATS_TABLE_TAG_RE = re.compile(r"<table[^>]*class=[\"'][^\"']*stats_table", re.I)
_DIRECT_FBREF_URL_RE = re.compile(
    r"^https?://(?:www\.)?fbref\.com/en/(squads|players)/([0-9a-f]{8})(?:/([^/?#]+))?",
    re.I,
)
_ENTITY_LINK_RE = re.compile(r"^/en/(squads|players)/([0-9a-f]{8})/([^/?#]+)$", re.I)
_LAST_FBREF_DIRECT_CALL: float = 0.0
_FBREF_MIN_INTERVAL_SEC: float = 6.1  # Respect FBref max 10 requests/min rule


def _respect_fbref_rate_limit() -> None:
    """Enforce Sports Reference 10 requests/minute rate limit (>= 6s between live calls)."""
    global _LAST_FBREF_DIRECT_CALL
    elapsed = time.monotonic() - _LAST_FBREF_DIRECT_CALL
    if _LAST_FBREF_DIRECT_CALL > 0 and elapsed < _FBREF_MIN_INTERVAL_SEC:
        time.sleep(_FBREF_MIN_INTERVAL_SEC - elapsed)
    _LAST_FBREF_DIRECT_CALL = time.monotonic()


def _coerce_fbref_value(raw: str | None) -> Any:
    if raw is None or not (cleaned := raw.strip()):
        return None
    no_comma = cleaned.replace(",", "")
    if re.fullmatch(r"[+-]?\d+", no_comma):
        return int(no_comma)
    if re.fullmatch(r"[+-]?\d+\.\d+", no_comma):
        return float(no_comma)
    return cleaned


def unwrap_commented_tables(html: str) -> str:
    """Expose FBref stats tables hidden inside individual HTML comments."""

    def _replace(match: re.Match[str]) -> str:
        inner = match.group(1)
        return inner if _STATS_TABLE_TAG_RE.search(inner) else match.group(0)

    return _COMMENT_BLOCK_RE.sub(_replace, html)


def parse_fbref_html_tables(html: str, max_tables: int = 8) -> list[SheetSpec]:
    """Parse all ``table.stats_table`` elements using Scrapling Selector."""
    sel = Selector(unwrap_commented_tables(html))
    sheets: list[SheetSpec] = []
    for idx, table in enumerate(sel.css("table.stats_table")[:max_tables], start=1):
        table_id = table.attrib.get("id") or f"fbref_table_{idx}"
        col_order: list[str] = []
        parsed_dicts: list[dict[str, Any]] = []
        for tr in table.css("tbody tr"):
            classes = (tr.attrib.get("class") or "").split()
            if "thead" in classes or "over_header" in classes:
                continue
            row_map: dict[str, Any] = {}
            for cell in tr.css("th, td"):
                stat_name = cell.attrib.get("data-stat")
                if not stat_name:
                    continue
                if stat_name not in col_order:
                    col_order.append(stat_name)
                row_map[stat_name] = _coerce_fbref_value(" ".join(cell.css("::text").getall()))
            if row_map:
                parsed_dicts.append(row_map)
        if col_order:
            rows = [[row_map.get(col) for col in col_order] for row_map in parsed_dicts]
            sheets.append(SheetSpec(name=table_id, columns=col_order, rows=rows))
    return sheets


def parse_fbref_csv(csv_path: Path) -> list[SheetSpec]:
    """Parse a CSV exported directly from FBref into an Excel sheet."""
    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = list(csv.reader(handle))
    if not reader:
        return []
    columns = [c.strip() or f"col_{i}" for i, c in enumerate(reader[0], start=1)]
    rows = [[_coerce_fbref_value(cell) for cell in r] for r in reader[1:] if any(r)]
    return [SheetSpec(name=csv_path.stem[:31] or "fbref_csv", columns=columns, rows=rows)]


def _extract_search_candidate_url(
    html: str, query: str, entity_type: Literal["team", "player"]
) -> str | None:
    """Resolve the best matching entity URL from an FBref ``search.fcgi`` results page."""
    target_kind = "squads" if entity_type == "team" else "players"
    ascii_q = unicodedata.normalize("NFKD", query).encode("ascii", "ignore").decode("ascii").lower()
    q_tokens = [t for t in re.split(r"\W+", ascii_q) if len(t) >= 2]
    css_query = "div.search-item a::attr(href), #searches a::attr(href), a::attr(href)"
    candidates: list[tuple[int, str]] = []
    for href in Selector(html).css(css_query).getall():
        clean_href = href.strip()
        m = _ENTITY_LINK_RE.match(clean_href)
        if not m or m.group(1).lower() != target_kind:
            continue
        slug_low = m.group(3).lower()
        if slug_low in ("history", "matchlogs", "dom_lg", "all_comps"):
            continue
        score = 50 + sum(20 for tok in q_tokens if tok in slug_low)
        is_minor = any(b in slug_low for b in ("-women", "-wfc", "-u19", "-u21", "-u23", "-b-"))
        wants_minor = any(tag in query.lower() for tag in ("women", "wfc", "u19", "u21", "u23"))
        if is_minor and not wants_minor:
            score -= 35
        candidates.append((score, f"{_FBREF_BASE}{clean_href}"))
    candidates.sort(key=lambda item: item[0], reverse=True)
    return candidates[0][1] if candidates else None


def _save_fbref_report(
    query: str,
    entity_type: Literal["team", "player"],
    status: CollectorStatus,
    provenance_url: str,
    mode: CollectionMode,
    out_path: str | Path,
    sheets: list[SheetSpec] | None = None,
    warnings: list[str] | None = None,
) -> WorkbookReport:
    report = WorkbookReport(
        source="FBref",
        query=query,
        entity_type=entity_type,
        status=status,
        fetched_at_utc=utc_now_iso(),
        provenance_url=provenance_url,
        collection_mode=mode,
        sheets=sheets or [],
        warnings=warnings or [],
    )
    write_workbook_report(report, out_path)
    return report


def _fetch_live_fbref(
    query: str, entity_type: Literal["team", "player"]
) -> tuple[FetchOutcome, str]:
    """Attempt direct FBref fetch via Scrapling Fetcher with search.fcgi resolution."""
    trimmed = query.strip()
    search_url = f"{_FBREF_BASE}/en/search/search.fcgi?search={quote_plus(query)}"
    target_url = trimmed if _DIRECT_FBREF_URL_RE.match(trimmed) else search_url
    _respect_fbref_rate_limit()
    outcome = fetch_url(target_url)
    if outcome.gate is None and outcome.status_code == 200:
        if not parse_fbref_html_tables(outcome.text, max_tables=1) and (
            "search.fcgi" in outcome.final_url
        ):
            resolved_url = _extract_search_candidate_url(outcome.text, query, entity_type)
            if resolved_url:
                _respect_fbref_rate_limit()
                outcome = fetch_url(resolved_url)
    return outcome, outcome.final_url


def _import_local_fbref(
    query: str, entity_type: Literal["team", "player"], src_path: Path, out_path: str | Path
) -> WorkbookReport:
    """Parse a locally saved FBref HTML or CSV export into an Excel workbook."""
    if src_path.suffix.lower() == ".csv":
        sheets = parse_fbref_csv(src_path)
    else:
        raw_html = src_path.read_text(encoding="utf-8", errors="replace")
        if detect_upstream_gate(200, raw_html) == "BLOCKED_ANTI_BOT":
            warn = "Le fichier HTML local contient un challenge Cloudflare non résolu."
            return _save_fbref_report(
                query,
                entity_type,
                "BLOCKED_ANTI_BOT",
                str(src_path),
                "LOCAL_FILE",
                out_path,
                warnings=[warn],
            )
        sheets = parse_fbref_html_tables(raw_html)
    status: CollectorStatus = "LOCAL_IMPORT" if sheets else "NOT_FOUND"
    return _save_fbref_report(
        query, entity_type, status, str(src_path), "LOCAL_FILE", out_path, sheets=sheets
    )


def scrape_fbref(
    query: str,
    *,
    entity_type: Literal["team", "player"] = "team",
    out_path: str | Path,
    local_file: str | Path | None = None,
) -> WorkbookReport:
    """Fetch FBref tables via Scrapling (live or local HTML/CSV) and export to Excel."""
    if local_file is not None:
        return _import_local_fbref(query, entity_type, Path(local_file), out_path)
    outcome, provenance_url = _fetch_live_fbref(query, entity_type)
    if outcome.gate is not None:
        warn = (
            f"FBref protégé par Cloudflare ({outcome.status_code}). "
            "Enregistre la page depuis ton navigateur puis passe --local-file."
        )
        return _save_fbref_report(
            query, entity_type, outcome.gate, provenance_url, "LIVE", out_path, warnings=[warn]
        )
    sheets = parse_fbref_html_tables(outcome.text)
    warnings = (
        []
        if sheets
        else ["Aucune table statistique FBref (table.stats_table) trouvée pour cette requête."]
    )
    return _save_fbref_report(
        query,
        entity_type,
        "OK" if sheets else "NOT_FOUND",
        provenance_url,
        "LIVE",
        out_path,
        sheets=sheets,
        warnings=warnings,
    )
