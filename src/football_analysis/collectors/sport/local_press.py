"""Local regional press mirror collector with Bing direct URLs & full-text extraction."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from football_analysis.collectors.core.excel_writer import write_workbook_report
from football_analysis.collectors.core.models import SheetSpec, WorkbookReport, utc_now_iso
from football_analysis.collectors.core.odds_sanitizer import sanitize_sport_text
from football_analysis.collectors.sport.geo_resolver import geocode_club_stadium
from football_analysis.collectors.sport.local_press_article import fetch_and_extract_article
from football_analysis.collectors.sport.local_press_feeds import discover_live_candidates
from football_analysis.collectors.sport.local_press_registry import (
    CLUB_PRESS_REGISTRY,
    COUNTRY_LOCALE_DEFAULTS,
    LocalPressProfile,
)

_ARTICLE_COLS = [
    "club",
    "ville",
    "media_source",
    "published_at",
    "title_sanitized",
    "summary_sanitized",
    "article_fetch_status",
    "word_count",
    "quotes_extracted",
    "article_text_sanitized",
    "url",
    "redacted_odds_count",
]

_MIRROR_COLS = [
    "home_club",
    "home_city",
    "home_outlets",
    "home_articles",
    "home_full_text_count",
    "away_club",
    "away_city",
    "away_outlets",
    "away_articles",
    "away_full_text_count",
]


def _resolve_profile(club_name: str) -> tuple[LocalPressProfile, str]:
    key = " ".join(club_name.lower().strip().split())
    if key in CLUB_PRESS_REGISTRY:
        return CLUB_PRESS_REGISTRY[key], "registry"
    for known_key, profile in CLUB_PRESS_REGISTRY.items():
        pat = (
            rf"(?:fc|rc|ac|as|ogc|osc|stade|olympique(?:\s+de)?)\s+{re.escape(known_key)}"
            rf"|{re.escape(known_key)}\s+(?:fc|cf|sc)"
        )
        if re.fullmatch(pat, key):
            return profile, "registry"

    geo = geocode_club_stadium(club_name)
    if geo:
        city = str(geo.get("city") or club_name)
        cc = str(geo.get("country_code") or "en").lower()
        hl, gl, ceid = COUNTRY_LOCALE_DEFAULTS.get(cc, ("en-GB", "GB", "GB:en"))
        return LocalPressProfile(city=city, outlets=(), hl=hl, gl=gl, ceid=ceid), "geo_resolver"

    return (
        LocalPressProfile(city=club_name, outlets=(), hl="en-GB", gl="GB", ceid="GB:en"),
        "fallback",
    )


def _resolve_item_body(
    item: dict[str, Any],
    *,
    offline_only: bool,
    fetch_full_text: bool,
) -> tuple[str | None, str | None, str, int | None]:
    preset_text = item.get("article_text")
    raw_html = item.get("raw_html")
    if preset_text is not None or raw_html is not None:
        return fetch_and_extract_article(
            item.get("url"), raw_html=raw_html, preset_text=preset_text
        )
    if offline_only or not fetch_full_text:
        return None, None, "RSS_ONLY", None
    return fetch_and_extract_article(item.get("url"))


def _fetch_club_press_rows(
    club_name: str,
    max_items: int,
    *,
    fetch_full_text: bool,
    injected_items: list[dict[str, Any]] | None = None,
) -> tuple[LocalPressProfile, str, list[list[Any]], int, int]:
    profile, _origin = _resolve_profile(club_name)
    offline_only = injected_items is not None
    if offline_only:
        rss_url = "offline://injected"
        raw_items: list[dict[str, Any]] = list(injected_items or [])
    else:
        rss_url, raw_items = discover_live_candidates(club_name, profile, max_items)

    rows: list[list[Any]] = []
    total_red = 0
    full_text_count = 0
    seen: set[str] = set()
    budget = max(max_items * 3, max_items)

    for it in raw_items[:budget]:
        t_key = (it.get("title") or "").lower().strip()
        if not t_key or t_key in seen:
            continue
        seen.add(t_key)

        body, quotes, fetch_status, word_count = _resolve_item_body(
            it, offline_only=offline_only, fetch_full_text=fetch_full_text
        )
        if fetch_status == "SKIPPED_NON_ARTICLE":
            continue
        if fetch_status == "FULL_TEXT":
            full_text_count += 1

        clean_t, rt = sanitize_sport_text(it.get("title"))
        clean_s, rs = sanitize_sport_text(it.get("summary"))
        clean_q, rq = sanitize_sport_text(quotes)
        clean_b, rb = sanitize_sport_text(body)
        hits = rt + rs + rq + rb
        total_red += hits

        rows.append(
            [
                club_name,
                profile.city,
                it.get("outlet") or (", ".join(profile.outlets) if profile.outlets else None),
                it.get("published_at"),
                clean_t,
                clean_s,
                fetch_status,
                word_count,
                clean_q,
                clean_b,
                it.get("url"),
                hits,
            ]
        )
        if len(rows) >= max_items:
            break
    return profile, rss_url, rows, total_red, full_text_count


def scrape_local_press(
    team_name: str,
    *,
    away_team_name: str | None = None,
    out_path: str | Path,
    max_items: int = 12,
    fetch_full_text: bool = True,
    injected_home_items: list[dict[str, Any]] | None = None,
    injected_away_items: list[dict[str, Any]] | None = None,
) -> WorkbookReport:
    """Collect sanitized full-text local press articles for one club or a home/away pair."""
    p1, url1, rows1, red1, ft1 = _fetch_club_press_rows(
        team_name,
        max_items,
        fetch_full_text=fetch_full_text,
        injected_items=injected_home_items,
    )
    sheets = [SheetSpec(name="Presse_Locale_Club1", columns=_ARTICLE_COLS, rows=rows1)]
    total_red = red1
    has_data = bool(rows1)

    if away_team_name:
        p2, _url2, rows2, red2, ft2 = _fetch_club_press_rows(
            away_team_name,
            max_items,
            fetch_full_text=fetch_full_text,
            injected_items=injected_away_items,
        )
        total_red += red2
        has_data = has_data or bool(rows2)
        sheets.append(SheetSpec(name="Presse_Locale_Club2", columns=_ARTICLE_COLS, rows=rows2))
        mirror_rows = [
            [
                team_name,
                p1.city,
                ", ".join(p1.outlets) if p1.outlets else "Dynamique locale",
                len(rows1),
                ft1,
                away_team_name,
                p2.city,
                ", ".join(p2.outlets) if p2.outlets else "Dynamique locale",
                len(rows2),
                ft2,
            ]
        ]
        sheets.append(SheetSpec(name="Comparatif_Miroir", columns=_MIRROR_COLS, rows=mirror_rows))

    warnings: list[str] = []
    if total_red:
        warnings.append(f"Double-Aveugle : {total_red} occurrence(s) de cote/pari masquée(s).")

    report = WorkbookReport(
        source="Presse Locale Miroir (Full-Text + RSS)",
        query=f"{team_name} vs {away_team_name}" if away_team_name else team_name,
        entity_type="mirror_press" if away_team_name else "club_press",
        status="OK" if has_data else "NOT_FOUND",
        fetched_at_utc=utc_now_iso(),
        provenance_url=url1,
        collection_mode="LOCAL_FILE" if injected_home_items is not None else "LIVE",
        sheets=sheets,
        warnings=warnings,
    )
    write_workbook_report(report, out_path)
    return report
