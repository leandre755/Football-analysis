"""Full-text open-access article and quote extraction helpers for local press."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from urllib.parse import parse_qs, urlparse

from scrapling.parser import Selector

from football_analysis.collectors.core.http_client import detect_upstream_gate, fetch_url

_TAG_STRIP = re.compile(r"<[^>]+>")
_QUOTE_PATTERNS = (
    re.compile(r"«\s*([^»]{20,260}?)\s*»"),
    re.compile(r"“([^”]{20,260}?)”"),
    re.compile(r'"([^"\n]{20,260}?)"'),
)

_NON_ARTICLE_SUBSTRINGS = (
    "gettyimages.",
    "/bot-wall",
    "/video/",
    "/videos/",
    "/photos/",
    "youtube.com",
    "youtu.be",
    "dailymotion.com",
    "tiktok.com",
    "instagram.com",
    "facebook.com",
    "x.com/",
    "twitter.com/",
    "msn.com/",
)
_RSS_REDIRECT_PREFIX = "news.google.com/rss/articles/"

_BOILERPLATE_MARKERS = (
    "cookies",
    "consentement",
    "vos choix",
    "politique de confidentialité",
    "accept all",
    "cookie policy",
    "privacy policy",
)

_PAYWALL_MARKERS = (
    "réservé aux abonnés",
    "cet article est réservé",
    "abonnés uniquement",
    "subscribers only",
    "subscribe to continue",
    "already a subscriber",
    "connectez-vous pour lire",
)


def decode_bing_news_url(raw_link: str | None) -> str | None:
    """Decode direct publisher URL from Bing News ``apiclick`` redirect links."""
    if not raw_link:
        return None
    cleaned = raw_link.strip()
    if not cleaned:
        return None
    if "bing.com/news/apiclick" in cleaned.lower():
        parsed = urlparse(cleaned)
        target = (parse_qs(parsed.query).get("url") or [None])[0]
        if target:
            return target.strip()
    return cleaned


def is_non_article_url(url: str | None) -> bool:
    """Return True for photo galleries, videos, social feeds, bot-walls, or JS redirects."""
    if not url:
        return True
    low = url.lower()
    return any(marker in low for marker in _NON_ARTICLE_SUBSTRINGS)


def parse_bing_rss_feed(xml_text: str) -> list[dict[str, str | None]]:
    """Parse Bing News RSS items, extracting decoded URLs and namespaced ``Source``."""
    items: list[dict[str, str | None]] = []
    if not xml_text.strip():
        return items
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return items

    for item in root.findall(".//item"):
        outlet: str | None = None
        for child in item:
            if child.tag.endswith("Source") and child.text:
                outlet = child.text.strip()
                break
        desc_raw = item.findtext("description") or ""
        summary = " ".join(_TAG_STRIP.sub(" ", desc_raw).split()) or None
        raw_link = (item.findtext("link") or "").strip() or None
        items.append(
            {
                "published_at": (item.findtext("pubDate") or "").strip() or None,
                "title": (item.findtext("title") or "").strip() or None,
                "outlet": outlet,
                "summary": summary,
                "url": decode_bing_news_url(raw_link),
            }
        )
    return items


def extract_quotes(text: str, max_quotes: int = 5) -> str | None:
    """Extract distinct direct quotes (20..260 chars) in French or English delimiters."""
    if not text:
        return None
    found: list[str] = []
    seen: set[str] = set()
    for pattern in _QUOTE_PATTERNS:
        for match in pattern.findall(text):
            cleaned = " ".join(match.split()).strip()
            key = cleaned.lower()
            if len(cleaned) < 20 or len(cleaned) > 260 or key in seen:
                continue
            seen.add(key)
            found.append(f"« {cleaned} »")
            if len(found) >= max_quotes:
                return " | ".join(found)
    return " | ".join(found) if found else None


def _filter_paragraphs(raw_paragraphs: list[str]) -> list[str]:
    cleaned: list[str] = []
    seen: set[str] = set()
    for para in raw_paragraphs:
        norm = " ".join(para.split()).strip()
        if len(norm) < 45:
            continue
        low = norm.lower()
        if any(marker in low for marker in _BOILERPLATE_MARKERS) or low in seen:
            continue
        seen.add(low)
        cleaned.append(norm)
    return cleaned


def _collect_clean_paragraphs(sel: Selector) -> list[str]:
    for selector in ("article p", '[itemprop="articleBody"] p', "main p", "p"):
        nodes = sel.css(selector)
        if not nodes:
            continue
        raw = [" ".join(p.css("::text").getall()).strip() for p in nodes]
        cleaned = _filter_paragraphs(raw)
        if cleaned:
            return cleaned
    return []


def extract_article_from_html(html: str) -> tuple[str | None, str | None, str]:
    """Extract clean article body and quotes from HTML without bypassing paywalls."""
    if not html or not html.strip():
        return None, None, "NO_BODY_EXTRACTED"
    if detect_upstream_gate(200, html) == "BLOCKED_ANTI_BOT":
        return None, None, "PAYWALL_OR_BLOCKED"

    sel = Selector(html)
    paragraphs = _collect_clean_paragraphs(sel)
    body = "\n".join(paragraphs).strip()
    if len(body) > 4000:
        body = body[:4000].rsplit(" ", 1)[0].strip()

    low_html = html.lower()
    if len(body) < 500 and any(marker in low_html for marker in _PAYWALL_MARKERS):
        return None, None, "PAYWALL_OR_BLOCKED"

    if len(body) >= 180:
        return body, extract_quotes(body), "FULL_TEXT"
    if body:
        return body, extract_quotes(body), "PARTIAL_TEXT"
    return None, None, "NO_BODY_EXTRACTED"


def fetch_and_extract_article(
    url: str | None,
    *,
    raw_html: str | None = None,
    preset_text: str | None = None,
) -> tuple[str | None, str | None, str, int | None]:
    """Fetch open-access article (or parse injected HTML/text) and return extraction status."""
    if preset_text is not None:
        cleaned = " ".join(preset_text.split()).strip()
        if len(cleaned) > 4000:
            cleaned = cleaned[:4000].rsplit(" ", 1)[0].strip()
        if not cleaned:
            return None, None, "NO_BODY_EXTRACTED", None
        return cleaned, extract_quotes(cleaned), "FULL_TEXT", len(cleaned.split())

    if raw_html is not None:
        body, quotes, status = extract_article_from_html(raw_html)
        return body, quotes, status, (len(body.split()) if body else None)

    if url is None or _RSS_REDIRECT_PREFIX in url.lower():
        return None, None, "RSS_ONLY", None
    if is_non_article_url(url):
        return None, None, "SKIPPED_NON_ARTICLE", None

    outcome = fetch_url(url, timeout=8, retries=0)
    if outcome.gate is not None or outcome.status_code != 200:
        return None, None, "PAYWALL_OR_BLOCKED", None

    body, quotes, status = extract_article_from_html(outcome.text)
    word_count = len(body.split()) if body else None
    return body, quotes, status, word_count
