"""xG Stat HTTP client, league registry, team aliases, and asset loader."""

from __future__ import annotations

import base64
import io
import json
import re
import urllib.parse
import urllib.request
from typing import Any

from PIL import Image

from football_analysis.collectors.core.http_client import fetch_url

MAX_TEAMS_LIMIT = 10
_IMAGE_TIMEOUT_SECONDS = 10
_HTML_TIMEOUT_SECONDS = 15
_IMAGE_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

SUPPORTED_LEAGUES: dict[str, dict[str, Any]] = {
    "premier-league": {
        "name": "Premier League",
        "slug": "premier-league",
        "url": "https://www.xgstat.com/competitions/premier-league",
        "players_url": "https://www.xgstat.com/competitions/premier-league/2026-2027/players",
        "standings_url": "https://www.xgstat.com/competitions/premier-league/teams/standings",
        "default_teams": ["arsenal", "brighton"],
    },
    "la-liga": {
        "name": "La Liga",
        "slug": "la-liga",
        "url": "https://www.xgstat.com/competitions/la-liga",
        "players_url": "https://www.xgstat.com/competitions/la-liga/2026-2027/players",
        "standings_url": "https://www.xgstat.com/competitions/la-liga/teams/standings",
        "default_teams": ["fc-barcelona", "real-madrid"],
    },
    "serie-a": {
        "name": "Serie A",
        "slug": "serie-a",
        "url": "https://www.xgstat.com/competitions/serie-a",
        "players_url": "https://www.xgstat.com/competitions/serie-a/2026-2027/players",
        "standings_url": "https://www.xgstat.com/competitions/serie-a/teams/standings",
        "default_teams": ["inter", "milan"],
    },
    "bundesliga": {
        "name": "Bundesliga",
        "slug": "bundesliga",
        "url": "https://www.xgstat.com/competitions/bundesliga",
        "players_url": "https://www.xgstat.com/competitions/bundesliga/2026-2027/players",
        "standings_url": "https://www.xgstat.com/competitions/bundesliga/teams/standings",
        "default_teams": ["bayern-munchen", "borussia-dortmund"],
    },
    "ligue-1": {
        "name": "Ligue 1",
        "slug": "ligue-1",
        "url": "https://www.xgstat.com/competitions/ligue-1",
        "players_url": "https://www.xgstat.com/competitions/ligue-1/2026-2027/players",
        "standings_url": "https://www.xgstat.com/competitions/ligue-1/teams/standings",
        "default_teams": ["paris-saint-germain", "olympique-marsella"],
    },
    "championship": {
        "name": "Championship",
        "slug": "championship",
        "url": "https://www.xgstat.com/competitions/championship",
        "players_url": "https://www.xgstat.com/competitions/championship/2026-2027/players",
        "standings_url": "https://www.xgstat.com/competitions/championship/teams/standings",
        "default_teams": ["burnley", "sheffield-united"],
    },
}

TEAM_META: dict[int, dict[str, str]] = {
    1609: {"name": "Arsenal", "abbrev": "ARS", "slug": "arsenal"},
    1610: {"name": "Chelsea", "abbrev": "CHE", "slug": "chelsea"},
    1611: {"name": "Manchester United", "abbrev": "MUN", "slug": "manchester-united"},
    1612: {"name": "Liverpool", "abbrev": "LIV", "slug": "liverpool"},
    1613: {"name": "Newcastle United", "abbrev": "NEW", "slug": "newcastle-united"},
    1614: {"name": "Aston Villa", "abbrev": "AVL", "slug": "aston-villa"},
    1616: {"name": "Fulham", "abbrev": "FUL", "slug": "fulham"},
    1619: {"name": "Southampton", "abbrev": "SOU", "slug": "southampton"},
    1623: {"name": "Everton", "abbrev": "EVE", "slug": "everton"},
    1624: {"name": "Tottenham Hotspur", "abbrev": "TOT", "slug": "tottenham-hotspur"},
    1625: {"name": "Manchester City", "abbrev": "MCI", "slug": "manchester-city"},
    1628: {"name": "Crystal Palace", "abbrev": "CRY", "slug": "crystal-palace"},
    1629: {"name": "Wolverhampton Wanderers", "abbrev": "WOL", "slug": "wolverhampton-wanderers"},
    1630: {"name": "Leeds United", "abbrev": "LEE", "slug": "leeds-united"},
    1631: {"name": "Leicester City", "abbrev": "LEI", "slug": "leicester-city"},
    1632: {"name": "Sunderland", "abbrev": "SUN", "slug": "sunderland"},
    1633: {"name": "West Ham United", "abbrev": "WHU", "slug": "west-ham-united"},
    1634: {"name": "Ipswich Town", "abbrev": "IPS", "slug": "ipswich-town"},
    1636: {"name": "Sheffield United", "abbrev": "SHU", "slug": "sheffield-united"},
    1640: {"name": "Coventry City", "abbrev": "COV", "slug": "coventry-city"},
    1642: {"name": "Nottingham Forest", "abbrev": "NFO", "slug": "nottingham-forest"},
    1646: {"name": "Burnley", "abbrev": "BUR", "slug": "burnley"},
    1651: {"name": "Brighton & Hove Albion", "abbrev": "BHA", "slug": "brighton"},
    1659: {"name": "AFC Bournemouth", "abbrev": "BOU", "slug": "bournemouth"},
    1660: {"name": "Luton Town", "abbrev": "LUT", "slug": "luton-town"},
    1669: {"name": "Brentford", "abbrev": "BRE", "slug": "brentford"},
    1672: {"name": "Hull City", "abbrev": "HUL", "slug": "hull-city"},
}

TEAM_ALIASES: dict[str, str] = {}
for _meta in TEAM_META.values():
    TEAM_ALIASES[_meta["slug"].lower()] = _meta["slug"]
    TEAM_ALIASES[_meta["abbrev"].lower()] = _meta["slug"]
    TEAM_ALIASES[_meta["name"].lower()] = _meta["slug"]
TEAM_ALIASES.update(
    {
        "man city": "manchester-city",
        "man utd": "manchester-united",
        "spurs": "tottenham-hotspur",
        "tottenham": "tottenham-hotspur",
        "villa": "aston-villa",
        "leeds": "leeds-united",
        "newcastle": "newcastle-united",
        "forest": "nottingham-forest",
        "palace": "crystal-palace",
        "hull": "hull-city",
        "ipswich": "ipswich-town",
        "coventry": "coventry-city",
        "barcelona": "fc-barcelona",
        "barca": "fc-barcelona",
        "atletico": "atletico-de-madrid",
        "psg": "paris-saint-germain",
    }
)


def resolve_team_slug(raw_team: str) -> str:
    """Resolve team name, abbreviation, or raw string into an xG Stat slug."""
    cleaned = raw_team.strip().lower()
    if cleaned in TEAM_ALIASES:
        return TEAM_ALIASES[cleaned]
    return re.sub(r"[^a-z0-9]+", "-", cleaned).strip("-")


def _extract_next_f_payloads(html: str) -> list[str]:
    payloads: list[str] = []
    for match in re.finditer(r'self\.__next_f\.push\(\[1,(".*?")\]\)', html, re.DOTALL):
        try:
            payloads.append(json.loads(match.group(1)))
        except json.JSONDecodeError:
            continue
    return payloads


def fetch_team_squad_players(
    team_slug: str,
    squads_cache: dict[str, list[dict[str, Any]]],
    *,
    force_live: bool = False,
) -> list[dict[str, Any]]:
    """Fetch a single club squad (~25-30 players) from xG Stat or cache."""
    if not force_live and team_slug in squads_cache:
        return squads_cache[team_slug]

    url = f"https://www.xgstat.com/teams/{team_slug}/squad"
    outcome = fetch_url(url, timeout=_HTML_TIMEOUT_SECONDS, retries=1)
    if outcome.gate is not None:
        if team_slug in squads_cache:
            return squads_cache[team_slug]
        raise RuntimeError(f"Upstream gate ({outcome.gate}) on {url}")
    if outcome.status_code != 200:
        if team_slug in squads_cache:
            return squads_cache[team_slug]
        raise RuntimeError(f"HTTP {outcome.status_code} on {url}")

    for decoded in _extract_next_f_payloads(outcome.text):
        if '"ok":true,"players":' not in decoded:
            continue
        for line in decoded.split("\n"):
            if '"ok":true,"players":' in line:
                parsed = json.loads(line.split(":", 1)[1])
                players = parsed[0]["players"]
                squads_cache[team_slug] = players
                return players

    if team_slug in squads_cache:
        return squads_cache[team_slug]
    raise RuntimeError(f"No squad payload found for '{team_slug}' ({url})")


def fetch_league_wide_data(
    league_slug: str,
    *,
    cache_json_path: str | None = None,
    force_live: bool = False,
) -> dict[str, Any]:
    """Fetch league-wide Players to watch rankings for a supported league."""
    league_cfg = SUPPORTED_LEAGUES.get(league_slug, SUPPORTED_LEAGUES["premier-league"])
    if not force_live and league_slug == "premier-league" and cache_json_path:
        try:
            with open(cache_json_path, encoding="utf-8") as handle:
                cached = json.load(handle)
            end_row = cached.get("endRow") or {}
            return {
                "scope_title": end_row.get("title", "All 224 rated players"),
                "scope_detail": end_row.get("detail", "Rating, xG and price for every player"),
                "team_names": [league_cfg["name"]],
                "team_slugs": [],
                "rated_count": 224,
                "total_squad_count": 224,
                "categories": cached["categories"],
            }
        except OSError:
            pass

    outcome = fetch_url(league_cfg["url"], timeout=_HTML_TIMEOUT_SECONDS, retries=1)
    if outcome.gate is not None:
        raise RuntimeError(f"Upstream gate ({outcome.gate}) on {league_cfg['url']}")
    if outcome.status_code != 200:
        raise RuntimeError(f"HTTP {outcome.status_code} on {league_cfg['url']}")

    keys = ("top-rated", "trending", "overperformers", "underperformers", "chance-creators")
    for decoded in _extract_next_f_payloads(outcome.text):
        if '"overperformers":' not in decoded or '"chance-creators":' not in decoded:
            continue
        for line in decoded.split("\n"):
            if '"overperformers":' in line and '"chance-creators":' in line:
                parsed = json.loads(line.split(":", 1)[1])
                props = parsed[3]["children"][1][3]
                data = props["data"]
                end_row = props.get("endRow") or {}
                return {
                    "scope_title": end_row.get(
                        "title", f"All rated players ({league_cfg['name']})"
                    ),
                    "scope_detail": end_row.get("detail", "Rating, xG and price for every player"),
                    "team_names": [league_cfg["name"]],
                    "team_slugs": [],
                    "rated_count": 224,
                    "total_squad_count": 224,
                    "categories": {key: data[key] for key in keys},
                }

    raise RuntimeError(f"No league rankings payload found for '{league_slug}'")


def load_image_asset(
    img_path: str | None,
    b64_cache: dict[str, str],
) -> Image.Image | None:
    """Load a player avatar or club badge from cache or xG Stat image proxy."""
    if not img_path:
        return None
    if img_path in b64_cache:
        raw = base64.b64decode(b64_cache[img_path])
        return Image.open(io.BytesIO(raw)).convert("RGBA")
    try:
        encoded = urllib.parse.quote(img_path, safe="")
        full_url = f"https://www.xgstat.com/_next/image?url={encoded}&w=128&q=85"
        req = urllib.request.Request(full_url, headers={"User-Agent": _IMAGE_UA})
        with urllib.request.urlopen(req, timeout=_IMAGE_TIMEOUT_SECONDS) as resp:
            raw = resp.read()
        b64_cache[img_path] = base64.b64encode(raw).decode("ascii")
        return Image.open(io.BytesIO(raw)).convert("RGBA")
    except Exception:
        return None
