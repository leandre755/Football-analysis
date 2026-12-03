"""Fail-closed text sanitizer removing bookmaker odds and betting tips."""

from __future__ import annotations

import re

REDACTED_TOKEN = "[REDACTED_MARKET_DATA]"

_MARKET_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(
        r"\b(?:1xbet|bet365|winamax|unibet|betclic|parions\s*sport|bwin|"
        r"william\s*hill|pinnacle|betway|zebet|netbet|draftkings|fanduel|pmu)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b1[xX]2\s*[:=-]?\s*\d+(?:[.,]\d{1,3})?\s*/\s*\d+(?:[.,]\d{1,3})?"
        r"\s*/\s*\d+(?:[.,]\d{1,3})?",
        re.IGNORECASE,
    ),
    re.compile(r"@\s*[+-]?\d+(?:[.,]\d{1,3})?"),
    re.compile(
        r"\b(?:cot[ée]e?s?|cotes?|odds?|moneyline|line)\s*(?:de|à|a|of|at|:|=)?\s*"
        r"(?:\d+\s*/\s*\d+|[+-]\d{3,4}|\d+(?:[.,]\d{1,3})?)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:\d+\s*/\s*\d+|[+-]\d{3,4}|\d+(?:[.,]\d{1,3})?)\s*(?:odds|to\s*1)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"(?<!\S)[+-]\d{3,4}\s+(?:odds|moneyline|line)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:are|at|priced\s+at)\s+\d+\s*/\s*\d+\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:conseil\s+de\s+pari|pari\s+conseill[ée]|best\s+bet|value\s+bet|"
        r"betting\s+tip|pronostic\s+pari|mise\s+conseill[ée]e?)\b",
        re.IGNORECASE,
    ),
)


def sanitize_sport_text(text: str | None) -> tuple[str | None, int]:
    """Strip current-match odds, bookmakers, and betting tips from sporting text.

    Preserves ``None`` as ``None`` and leaves football metrics (e.g. ``1.85 xG``)
    or dates (``24.11``) untouched when not paired with odds or bookmaker markers.
    """
    if text is None:
        return None, 0
    cleaned = text
    total_redactions = 0
    for pattern in _MARKET_PATTERNS:
        cleaned, hits = pattern.subn(REDACTED_TOKEN, cleaned)
        total_redactions += hits
    return cleaned, total_redactions
