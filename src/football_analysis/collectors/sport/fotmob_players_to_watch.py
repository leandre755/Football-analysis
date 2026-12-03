"""FotMob data provider for Players to watch across all eligible leagues."""

from __future__ import annotations

import json
import re
from typing import Any
from urllib.parse import quote_plus

from football_analysis.collectors.core.http_client import fetch_url
from football_analysis.collectors.sport.fotmob_parser import (
    build_fotmob_search_variants,
    pick_best_fotmob_suggestion,
)

_FOTMOB_BASE = "https://www.fotmob.com"
_NEXT_DATA_RE = re.compile(
    r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', re.DOTALL
)
_TIMEOUT_SEC = 15
_MAX_FORM_MATCHES = 6


def _extract_next_data(html: str) -> dict[str, Any]:
    match = _NEXT_DATA_RE.search(html)
    if not match:
        raise RuntimeError("Missing __NEXT_DATA__ in FotMob page.")
    return json.loads(match.group(1))


def resolve_fotmob_team(query: str) -> tuple[int, str, str]:
    """Resolve a team query to (team_id, team_name, team_slug) on FotMob."""
    for term in build_fotmob_search_variants(query):
        url = f"{_FOTMOB_BASE}/api/data/search/suggest?hits=8&lang=en&term={quote_plus(term)}"
        out = fetch_url(url, timeout=10, retries=1)
        if out.gate is not None or out.status_code != 200:
            continue
        try:
            groups = out.as_json()
        except json.JSONDecodeError:
            continue
        if not isinstance(groups, list):
            continue
        best = pick_best_fotmob_suggestion(groups, query, "team")
        if best and best.get("id") is not None:
            tid = int(best["id"])
            tname = str(best.get("name") or query)
            slug = re.sub(r"[^a-z0-9]+", "-", tname.lower()).strip("-")
            return tid, tname, slug
    raise RuntimeError(f"Team '{query}' not found on FotMob.")


def _fetch_team_recent_fixtures(
    team_id: int,
    team_slug: str,
    *,
    league_hint: str | None = None,
    cutoff_utc: str | None = None,
    max_matches: int = _MAX_FORM_MATCHES,
) -> tuple[str, list[dict[str, Any]]]:
    url = f"{_FOTMOB_BASE}/teams/{team_id}/overview/{team_slug}"
    out = fetch_url(url, timeout=_TIMEOUT_SEC, retries=1)
    if out.status_code != 200 or ("__NEXT_DATA__" not in out.text and out.gate is not None):
        raise RuntimeError(f"FotMob team page failed ({out.gate or out.status_code}): {url}")
    props = _extract_next_data(out.text).get("props", {}).get("pageProps", {})
    fallback = props.get("fallback", {})
    team_data = fallback.get(f"team-{team_id}") or {}
    team_name = str((team_data.get("details") or {}).get("name") or team_slug)
    fixtures = ((team_data.get("fixtures") or {}).get("allFixtures") or {}).get("fixtures") or []

    finished: list[dict[str, Any]] = []
    l_low = (league_hint or "").strip().lower().replace("-", " ")
    for fx in fixtures:
        if not (fx.get("status") or {}).get("finished"):
            continue
        dt_utc = str((fx.get("status") or {}).get("utcTime") or "")
        if cutoff_utc and dt_utc and dt_utc >= cutoff_utc:
            continue
        if l_low:
            t_name = str((fx.get("tournament") or {}).get("name") or "").lower()
            if l_low not in t_name and t_name not in l_low:
                continue
        finished.append(fx)
    finished.sort(key=lambda x: str((x.get("status") or {}).get("utcTime") or ""))
    return team_name, finished[-max_matches:]


def _fetch_match_player_stats(page_url: str) -> tuple[dict[str, Any], dict[str, Any]]:
    full_url = page_url if page_url.startswith("http") else f"{_FOTMOB_BASE}{page_url}"
    out = fetch_url(full_url, timeout=_TIMEOUT_SEC, retries=1)
    if out.status_code != 200 or ("__NEXT_DATA__" not in out.text and out.gate is not None):
        raise RuntimeError(f"FotMob match failed ({out.gate or out.status_code}): {full_url}")
    props = _extract_next_data(out.text).get("props", {}).get("pageProps", {})
    return props.get("general") or {}, (props.get("content") or {}).get("playerStats") or {}


def _stat_val(flat: dict[str, dict[str, Any]], key: str, default: float = 0.0) -> float:
    raw = (flat.get(key) or {}).get("value")
    try:
        return float(raw) if raw is not None else default
    except (TypeError, ValueError):
        return default


def _split_name(full_name: str) -> tuple[str, str]:
    parts = full_name.strip().split()
    if len(parts) <= 1:
        return "", full_name.strip()
    return parts[0], " ".join(parts[1:])


def fetch_fotmob_squad_players(
    team_query: str,
    *,
    league_hint: str | None = None,
    cutoff_utc: str | None = None,
    max_matches: int = _MAX_FORM_MATCHES,
) -> list[dict[str, Any]]:
    """Build normalized player dicts (matching xgstat_metrics schema) from FotMob."""
    team_id, resolved_name, team_slug = resolve_fotmob_team(team_query)
    team_name, fixtures = _fetch_team_recent_fixtures(
        team_id,
        team_slug,
        league_hint=league_hint,
        cutoff_utc=cutoff_utc,
        max_matches=max_matches,
    )
    if not fixtures and league_hint:
        team_name, fixtures = _fetch_team_recent_fixtures(
            team_id, team_slug, league_hint=None, cutoff_utc=cutoff_utc, max_matches=max_matches
        )
    display_team = team_name or resolved_name
    by_player: dict[int, dict[str, Any]] = {}

    for fx in fixtures:
        page_url = str(fx.get("pageUrl") or "")
        if not page_url:
            continue
        dt_utc = str((fx.get("status") or {}).get("utcTime") or "")
        try:
            _gen, p_stats = _fetch_match_player_stats(page_url)
        except RuntimeError:
            continue
        for pid_str, p_obj in p_stats.items():
            if int(p_obj.get("teamId", 0) or 0) != team_id:
                continue
            pid = int(p_obj.get("id", pid_str) or 0)
            flat: dict[str, dict[str, Any]] = {
                str(it["key"]): it.get("stat", {})
                for grp in p_obj.get("stats", [])
                for it in grp.get("stats", {}).values()
                if it.get("key")
            }
            mins = int(_stat_val(flat, "minutes_played", 0.0))
            if mins <= 0:
                continue
            rating = _stat_val(flat, "rating_title", 0.0)
            xg = _stat_val(flat, "expected_goals", 0.0)
            xa = _stat_val(flat, "expected_assists", 0.0)
            goals = int(_stat_val(flat, "goals", 0.0))
            assists = int(_stat_val(flat, "assists", 0.0))
            shots = int(_stat_val(flat, "total_shots", 0.0))
            full_name = str(p_obj.get("name") or "Unknown")
            first, last = _split_name(full_name)

            entry = by_player.setdefault(
                pid,
                {
                    "playerId": pid,
                    "shortName": full_name,
                    "firstName": first,
                    "lastName": last,
                    "currentTeamId": team_id,
                    "currentTeam": {"name": display_team, "officialName": display_team},
                    "minutesOnField": 0,
                    "matchesPlayed": 0,
                    "goalsTotal": 0,
                    "assistsTotal": 0,
                    "xGTotal": 0.0,
                    "xATotal": 0.0,
                    "xGITotal": 0.0,
                    "shotsTotal": 0,
                    "_ratings": [],
                    "form": [],
                },
            )
            entry["minutesOnField"] += mins
            entry["matchesPlayed"] += 1
            entry["goalsTotal"] += goals
            entry["assistsTotal"] += assists
            entry["xGTotal"] += xg
            entry["xATotal"] += xa
            entry["xGITotal"] += xg + xa
            entry["shotsTotal"] += shots
            if rating > 0:
                entry["_ratings"].append(rating)
            entry["form"].append(
                {
                    "dateutc": dt_utc,
                    "overallRating": rating if rating > 0 else None,
                    "xG": round(xg, 3),
                    "xA": round(xa, 3),
                    "xGI": round(xg + xa, 3),
                    "positives": [
                        {"eventType": "goals", "count": goals},
                        {"eventType": "assists", "count": assists},
                        {"eventType": "shots", "count": shots},
                    ],
                }
            )

    players_out: list[dict[str, Any]] = []
    for entry in by_player.values():
        ratings = entry.pop("_ratings")
        entry["rating"] = round(sum(ratings) / len(ratings), 2) if ratings else None
        entry["xGCalcTotal"] = round(entry["goalsTotal"] - entry["xGTotal"], 3)
        entry["form"].sort(key=lambda m: str(m.get("dateutc") or ""))
        players_out.append(entry)
    return players_out
