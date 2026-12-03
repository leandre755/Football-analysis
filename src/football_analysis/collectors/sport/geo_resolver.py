"""Football club, stadium, and city resolution via Wikipedia and Nominatim."""

from __future__ import annotations

import re
from typing import Any
from urllib.parse import quote

from football_analysis.collectors.core.http_client import fetch_nominatim_json, fetch_url

_WIKI_HDR = {"User-Agent": "FootballAnalysisCollector/1.0 (local-sports-research)"}


def _wiki_search_title(query: str, skip_season: bool = False) -> str | None:
    sr = fetch_url(
        "https://en.wikipedia.org/w/api.php",
        params={
            "action": "query",
            "list": "search",
            "srsearch": query,
            "format": "json",
            "srlimit": "5",
        },
        headers=_WIKI_HDR,
        stealthy_headers=False,
    )
    if sr.status_code != 200:
        return None
    hits = (sr.as_json().get("query") or {}).get("search") or []
    for hit in hits:
        title = str(hit.get("title") or "")
        if skip_season and "season" in title.lower():
            continue
        return title or None
    return str(hits[0]["title"]) if hits else None


def _wiki_coordinates(title: str) -> tuple[float, float] | None:
    out = fetch_url(
        "https://en.wikipedia.org/w/api.php",
        params={"action": "query", "prop": "coordinates", "titles": title, "format": "json"},
        headers=_WIKI_HDR,
        stealthy_headers=False,
    )
    if out.status_code != 200:
        return None
    pages = ((out.as_json().get("query") or {}).get("pages") or {}).values()
    for page in pages:
        coords = page.get("coordinates") or []
        if coords:
            return float(coords[0]["lat"]), float(coords[0]["lon"])
    return None


def fetch_club_wikipedia_context(club_name: str) -> dict[str, Any]:
    """Resolve stadium name, city, capacity, surface, and coordinates from Wikipedia."""
    info: dict[str, Any] = {
        "club_title": None,
        "stadium_name": None,
        "city_hint": None,
        "wiki_title": None,
        "capacity": None,
        "surface": None,
        "opened": None,
        "lat": None,
        "lon": None,
    }
    club_title = _wiki_search_title(f"{club_name} football club", skip_season=True)
    if club_title:
        info["club_title"] = club_title
        club_page = fetch_url(
            f"https://en.wikipedia.org/wiki/{quote(club_title.replace(' ', '_'))}",
            headers=_WIKI_HDR,
            stealthy_headers=False,
        )
        if club_page.status_code == 200:
            for tr in club_page.as_selector().css("table.infobox tr"):
                th = " ".join(tr.css("th ::text").getall()).strip().lower()
                td = " ".join(tr.css("td ::text").getall()).strip()
                if not td:
                    continue
                if re.search(r"\b(?:ground|stadium|home)\b", th) and info["stadium_name"] is None:
                    info["stadium_name"] = re.split(r"[,(\[]", td)[0].strip()
                elif re.search(r"\b(?:location|city|town)\b", th) and info["city_hint"] is None:
                    info["city_hint"] = td

    st_title = _wiki_search_title(info["stadium_name"] or f"{club_name} stadium")
    if st_title:
        info["wiki_title"] = st_title
        coords = _wiki_coordinates(st_title)
        if coords:
            info["lat"], info["lon"] = coords
        st_page = fetch_url(
            f"https://en.wikipedia.org/wiki/{quote(st_title.replace(' ', '_'))}",
            headers=_WIKI_HDR,
            stealthy_headers=False,
        )
        if st_page.status_code == 200:
            for tr in st_page.as_selector().css("table.infobox tr"):
                th = " ".join(tr.css("th ::text").getall()).strip().lower()
                td = " ".join(tr.css("td ::text").getall()).strip()
                if not td:
                    continue
                if "capacity" in th and info["capacity"] is None:
                    info["capacity"] = td
                elif "surface" in th and info["surface"] is None:
                    info["surface"] = td
                elif "opened" in th and info["opened"] is None:
                    info["opened"] = td
                elif re.search(r"\b(?:location|city|town)\b", th) and info["city_hint"] is None:
                    info["city_hint"] = td
    return info


def geocode_club_stadium(
    club_name: str,
    wiki_ctx: dict[str, Any] | None = None,
) -> dict[str, Any] | None:
    """Resolve stadium/city coordinates and address via Wikipedia coords + Nominatim."""
    ctx = wiki_ctx or fetch_club_wikipedia_context(club_name)
    if ctx.get("lat") is not None and ctx.get("lon") is not None:
        rev = fetch_nominatim_json(
            "https://nominatim.openstreetmap.org/reverse",
            params={"lat": str(ctx["lat"]), "lon": str(ctx["lon"]), "format": "json"},
        )
        if rev.status_code == 200:
            hit = rev.as_json()
            addr = hit.get("address") or {}
            return {
                "display_name": hit.get("display_name"),
                "city": addr.get("city")
                or addr.get("town")
                or addr.get("village")
                or ctx.get("city_hint"),
                "country": addr.get("country"),
                "country_code": addr.get("country_code"),
                "lat": float(ctx["lat"]),
                "lon": float(ctx["lon"]),
            }

    queries: list[str] = []
    if ctx.get("stadium_name") and ctx.get("city_hint"):
        queries.append(f"{ctx['stadium_name']} {ctx['city_hint']}")
    if ctx.get("stadium_name"):
        queries.append(str(ctx["stadium_name"]))
    queries.extend([f"{club_name} stadium", club_name])

    for query in queries:
        out = fetch_nominatim_json(
            "https://nominatim.openstreetmap.org/search",
            params={"q": query, "format": "json", "addressdetails": "1", "limit": "5"},
        )
        if out.status_code != 200:
            continue
        items = out.as_json()
        if not items:
            continue
        preferred = next(
            (x for x in items if x.get("type") in ("stadium", "pitch", "sports_centre")),
            items[0],
        )
        addr = preferred.get("address") or {}
        city = addr.get("city") or addr.get("town") or addr.get("village") or ctx.get("city_hint")
        return {
            "display_name": preferred.get("display_name"),
            "city": city,
            "country": addr.get("country"),
            "country_code": addr.get("country_code"),
            "lat": float(preferred["lat"]),
            "lon": float(preferred["lon"]),
        }
    return None
