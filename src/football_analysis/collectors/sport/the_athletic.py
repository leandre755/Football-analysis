"""The Athletic public RSS metadata collector with strict odds sanitization."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from urllib.parse import quote_plus

from football_analysis.collectors.core.excel_writer import write_workbook_report
from football_analysis.collectors.core.http_client import fetch_url
from football_analysis.collectors.core.models import SheetSpec, WorkbookReport, utc_now_iso
from football_analysis.collectors.core.odds_sanitizer import sanitize_sport_text

_ATHLETIC_RSS = "https://www.nytimes.com/athletic/rss/football/"
_TAG_STRIP = re.compile(r"<[^>]+>")


def _clean_html_fragment(raw: str | None) -> str | None:
    if raw is None:
        return None
    text = " ".join(_TAG_STRIP.sub(" ", raw).split())
    return text or None


def _parse_rss_items(xml_text: str) -> list[dict[str, str | None]]:
    if not xml_text.strip():
        return []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return []
    items: list[dict[str, str | None]] = []
    for item in root.findall(".//item"):
        title = (item.findtext("title") or "").strip() or None
        link = (item.findtext("link") or "").strip() or None
        pub = (item.findtext("pubDate") or "").strip() or None
        desc = _clean_html_fragment(item.findtext("description"))
        creator = None
        for child in item:
            if child.tag.endswith("creator") and child.text:
                creator = child.text.strip()
            elif child.tag == "source" and child.text and not creator:
                creator = child.text.strip()
        items.append(
            {"title": title, "url": link, "published_at": pub, "summary": desc, "author": creator}
        )
    return items


def scrape_the_athletic(
    query: str,
    *,
    out_path: str | Path,
    max_items: int = 20,
    extra_items: list[dict[str, str | None]] | None = None,
) -> WorkbookReport:
    """Fetch public The Athletic RSS headlines/summaries for a team or player."""
    tokens = [t.lower() for t in query.split() if len(t) >= 2]
    collected: list[dict[str, str | None]] = []
    seen_titles: set[str] = set()

    if extra_items:
        collected.extend(extra_items)

    rss_out = fetch_url(_ATHLETIC_RSS, stealthy_headers=False)
    if rss_out.status_code == 200:
        for entry in _parse_rss_items(rss_out.text):
            haystack = f"{entry.get('title') or ''} {entry.get('summary') or ''}".lower()
            if not tokens or any(tok in haystack for tok in tokens):
                entry["author"] = entry.get("author") or "The Athletic RSS"
                collected.append(entry)

    gnews_url = (
        "https://news.google.com/rss/search?q="
        + quote_plus(f'site:nytimes.com/athletic "{query}"')
        + "&hl=en-GB&gl=GB&ceid=GB:en"
    )
    gnews_out = fetch_url(gnews_url, stealthy_headers=False)
    if gnews_out.status_code == 200:
        for entry in _parse_rss_items(gnews_out.text):
            entry["author"] = entry.get("author") or "The Athletic (via Google News RSS)"
            collected.append(entry)

    rows: list[list[Any]] = []
    total_redactions = 0
    for entry in collected:
        raw_title = entry.get("title")
        dedup_key = (raw_title or "").lower().strip()
        if not dedup_key or dedup_key in seen_titles:
            continue
        seen_titles.add(dedup_key)

        clean_title, red_t = sanitize_sport_text(raw_title)
        clean_summary, red_s = sanitize_sport_text(entry.get("summary"))
        red_total = red_t + red_s
        total_redactions += red_total
        rows.append(
            [
                entry.get("published_at"),
                clean_title,
                entry.get("author"),
                clean_summary,
                entry.get("url"),
                red_total,
            ]
        )
        if len(rows) >= max_items:
            break

    columns = [
        "published_at",
        "title_sanitized",
        "author_or_feed",
        "summary_sanitized",
        "url",
        "redacted_odds_count",
    ]
    warnings = ["Contenu complet réservé aux abonnés : métadonnées publiques RSS uniquement."]
    if total_redactions:
        warnings.append(
            f"Double-Aveugle : {total_redactions} occurrence(s) de cote/pari masquée(s)."
        )

    report = WorkbookReport(
        source="The Athletic (RSS Public)",
        query=query,
        entity_type="news",
        status="PAYWALL_METADATA_ONLY" if rows else "NOT_FOUND",
        fetched_at_utc=utc_now_iso(),
        provenance_url=_ATHLETIC_RSS,
        collection_mode="LIVE",
        sheets=[SheetSpec(name="The_Athletic_News", columns=columns, rows=rows)],
        warnings=warnings,
    )
    write_workbook_report(report, out_path)
    return report
