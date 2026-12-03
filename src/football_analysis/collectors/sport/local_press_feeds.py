"""Bing News & Google News RSS discovery helpers for local press."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from urllib.parse import quote_plus

from football_analysis.collectors.core.http_client import fetch_url
from football_analysis.collectors.sport.local_press_article import (
    is_non_article_url,
    parse_bing_rss_feed,
)
from football_analysis.collectors.sport.local_press_registry import LocalPressProfile


def _normalize_mkt(hl: str, gl: str) -> str:
    return hl if "-" in hl else f"{hl}-{gl}"


def build_bing_rss_url(query: str, profile: LocalPressProfile) -> str:
    """Build localized Bing News RSS search URL."""
    mkt = _normalize_mkt(profile.hl, profile.gl)
    return f"https://www.bing.com/news/search?q={quote_plus(query)}&format=rss&cc={profile.gl}&mkt={mkt}"


def build_google_rss_url(club_name: str, profile: LocalPressProfile) -> str:
    """Build fallback Google News RSS search URL."""
    if profile.outlets:
        outlets_q = " OR ".join(f'"{o}"' for o in profile.outlets)
        q = f'"{club_name}" ({outlets_q})'
    else:
        q = f'"{club_name}" "{profile.city}"'
    return (
        f"https://news.google.com/rss/search?q={quote_plus(q)}"
        f"&hl={profile.hl}&gl={profile.gl}&ceid={profile.ceid}"
    )


def parse_google_rss_feed(xml_text: str) -> list[dict[str, str | None]]:
    """Parse fallback Google News RSS items."""
    items: list[dict[str, str | None]] = []
    if not xml_text.strip():
        return items
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return items
    for item in root.findall(".//item"):
        source_el = item.find("source")
        items.append(
            {
                "published_at": (item.findtext("pubDate") or "").strip() or None,
                "title": (item.findtext("title") or "").strip() or None,
                "outlet": (
                    source_el.text.strip() if source_el is not None and source_el.text else None
                ),
                "summary": None,
                "url": (item.findtext("link") or "").strip() or None,
            }
        )
    return items


def discover_live_candidates(
    club_name: str,
    profile: LocalPressProfile,
    max_items: int,
) -> tuple[str, list[dict[str, str | None]]]:
    """Discover article candidates via Bing News RSS (direct URLs), falling back to Google RSS."""
    queries: list[str] = []
    if profile.outlets:
        outlets_q = " OR ".join(f'"{o}"' for o in profile.outlets)
        queries.append(f'"{club_name}" ({outlets_q})')
    if profile.city and profile.city.lower() != club_name.lower():
        queries.append(f'"{club_name}" "{profile.city}"')
    queries.append(f'"{club_name}"')

    candidates: list[dict[str, str | None]] = []
    seen_keys: set[str] = set()
    primary_url = build_bing_rss_url(queries[0], profile)

    for q_text in queries:
        rss_url = build_bing_rss_url(q_text, profile)
        out = fetch_url(rss_url, timeout=10, retries=0, stealthy_headers=False)
        if out.status_code != 200:
            continue
        for entry in parse_bing_rss_feed(out.text):
            url = entry.get("url")
            title_key = (entry.get("title") or "").lower().strip()
            if not title_key or title_key in seen_keys or is_non_article_url(url):
                continue
            seen_keys.add(title_key)
            candidates.append(entry)
        if len(candidates) >= max_items:
            return primary_url, candidates

    if not candidates:
        g_url = build_google_rss_url(club_name, profile)
        g_out = fetch_url(g_url, timeout=10, retries=0, stealthy_headers=False)
        if g_out.status_code == 200:
            candidates.extend(parse_google_rss_feed(g_out.text))
            if candidates:
                return g_url, candidates
    return primary_url, candidates
