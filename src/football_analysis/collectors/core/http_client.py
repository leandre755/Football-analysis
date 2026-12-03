"""HTTP fetching wrapper built on Scrapling Fetcher with gate detection."""

from __future__ import annotations

import json
import time
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from scrapling.fetchers import Fetcher
from scrapling.parser import Selector

from football_analysis.collectors.core.models import CollectorStatus

_DEFAULT_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
_OSM_UA = "FootballAnalysisCollector/1.0 (local-sports-research)"
_LAST_NOMINATIM_CALL: float = 0.0

_ANTI_BOT_MARKERS = (
    "just a moment...",
    "cf-mitigated",
    "turnstile",
    "incapsula",
    "imperva",
    "verify you are human",
    "enable javascript and cookies to continue",
)
_MAINTENANCE_MARKERS = (
    "we will come back soon",
    "/css/errors.css",
)


@dataclass(slots=True)
class FetchOutcome:
    """Normalized HTTP response with decoded text and Scrapling Selector."""

    url: str
    final_url: str
    status_code: int
    text: str
    headers: dict[str, str]
    gate: CollectorStatus | None
    error: str | None = None

    def as_selector(self) -> Selector:
        """Build an HTML Selector from the response text."""
        return Selector(self.text)

    def as_json(self) -> Any:
        """Parse the response text as JSON."""
        return json.loads(self.text)


def detect_upstream_gate(
    status_code: int,
    body: str,
    headers: Mapping[str, str] | None = None,
) -> CollectorStatus | None:
    """Detect Cloudflare/anti-bot challenges or upstream maintenance pages."""
    lowered_body = body.lower()
    lowered_hdrs = " ".join(f"{k}:{v}".lower() for k, v in (headers or {}).items())

    if any(marker in lowered_body for marker in _MAINTENANCE_MARKERS):
        return "MAINTENANCE_UPSTREAM"

    if status_code in (403, 429, 503):
        if any(m in lowered_body or m in lowered_hdrs for m in _ANTI_BOT_MARKERS):
            return "BLOCKED_ANTI_BOT"
        if "cloudflare" in lowered_hdrs or "cloudflare" in lowered_body:
            return "BLOCKED_ANTI_BOT"
        return "BLOCKED_ANTI_BOT"

    if any(m in lowered_body for m in ("just a moment...", "cf-mitigated", "turnstile")):
        return "BLOCKED_ANTI_BOT"

    return None


def _decode_response(response: Any) -> tuple[str, dict[str, str], str]:
    raw_body = getattr(response, "body", b"")
    if isinstance(raw_body, bytes):
        text = raw_body.decode("utf-8", errors="replace")
    else:
        text = str(getattr(response, "html_content", "") or getattr(response, "text", ""))
    hdrs = {str(k): str(v) for k, v in dict(getattr(response, "headers", {}) or {}).items()}
    final_url = str(getattr(response, "url", ""))
    return text, hdrs, final_url


def fetch_url(
    url: str,
    *,
    headers: Mapping[str, str] | None = None,
    params: Mapping[str, str] | None = None,
    timeout: int = 15,
    retries: int = 2,
    stealthy_headers: bool = True,
    impersonate: str = "chrome",
) -> FetchOutcome:
    """Execute a bounded HTTP GET via Scrapling Fetcher without anti-bot bypass."""
    req_headers = {"Accept-Language": "fr-FR,fr;q=0.9,en;q=0.8"}
    if headers:
        req_headers.update(headers)
    for attempt in range(2):
        try:
            resp = Fetcher.get(
                url,
                params=dict(params) if params else None,
                headers=req_headers,
                timeout=timeout,
                retries=retries,
                stealthy_headers=stealthy_headers,
                impersonate=impersonate,
                follow_redirects="safe",
            )
            status_code = int(getattr(resp, "status", 0) or 0)
            if status_code in (502, 504) and attempt == 0:
                time.sleep(1.0)
                continue
            text, resp_headers, final_url = _decode_response(resp)
            gate = detect_upstream_gate(status_code, text, resp_headers)
            return FetchOutcome(
                url=url,
                final_url=final_url or url,
                status_code=status_code,
                text=text,
                headers=resp_headers,
                gate=gate,
            )
        except Exception as exc:
            if attempt == 0:
                time.sleep(0.5)
                continue
            return FetchOutcome(
                url=url,
                final_url=url,
                status_code=0,
                text="",
                headers={},
                gate=None,
                error=f"{type(exc).__name__}: {exc}",
            )
    return FetchOutcome(url=url, final_url=url, status_code=0, text="", headers={}, gate=None)


def fetch_nominatim_json(url: str, params: Mapping[str, str], timeout: int = 15) -> FetchOutcome:
    """Rate-limited Nominatim request with compliant descriptive User-Agent."""
    global _LAST_NOMINATIM_CALL
    elapsed = time.monotonic() - _LAST_NOMINATIM_CALL
    if elapsed < 1.05:
        time.sleep(1.05 - elapsed)
    outcome = fetch_url(
        url,
        params=params,
        headers={"User-Agent": _OSM_UA, "Accept": "application/json", "Accept-Language": "en"},
        timeout=timeout,
        stealthy_headers=False,
    )
    _LAST_NOMINATIM_CALL = time.monotonic()
    return outcome


def default_browser_headers() -> dict[str, str]:
    """Return standard browser headers for XHR/JSON endpoints."""
    return {
        "User-Agent": _DEFAULT_UA,
        "Accept-Language": "fr-FR,fr;q=0.9,en;q=0.8",
    }
