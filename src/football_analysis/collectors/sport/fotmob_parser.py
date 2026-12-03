"""Pure parsing helpers for FotMob search suggestions and team payloads."""

from __future__ import annotations

import re
from typing import Any, Literal

from football_analysis.collectors.core.models import SheetSpec
from football_analysis.collectors.sport.fotmob_player_parser import _to_number

_LEADING_PREFIXES = (
    "olympique de ",
    "olympique ",
    "rc ",
    "fc ",
    "as ",
    "ac ",
    "sc ",
    "us ",
    "ogc ",
    "osc ",
    "stade ",
    "real ",
    "club ",
    "cf ",
)
_TRAILING_SUFFIXES = (" fc", " cf", " sc")
_YOUTH_OR_WOMEN_RE = re.compile(
    r"\(\s*w\s*\)|\b(?:women|u19|u21|u23|ii)\b|(?<=\s)b(?=$|\s)",
    re.IGNORECASE,
)


def build_fotmob_search_variants(query: str) -> list[str]:
    """Return ordered deduplicated FotMob search terms stripping common club prefixes."""
    cleaned = " ".join(query.strip().split())
    if not cleaned:
        return []
    variants = [cleaned]
    low = cleaned.lower()
    for pref in _LEADING_PREFIXES:
        if low.startswith(pref):
            stripped = cleaned[len(pref) :].strip()
            if stripped and stripped not in variants:
                variants.append(stripped)
    for suff in _TRAILING_SUFFIXES:
        if low.endswith(suff):
            stripped = cleaned[: -len(suff)].strip()
            if stripped and stripped not in variants:
                variants.append(stripped)
    return variants


def pick_best_fotmob_suggestion(
    groups: list[dict[str, Any]],
    query: str,
    entity_type: Literal["team", "player"],
) -> dict[str, Any] | None:
    """Select best senior matching team or player candidate from FotMob suggestions."""
    q_low = query.lower()
    q_tokens = [t for t in re.split(r"\W+", q_low) if len(t) >= 2]
    candidates: list[tuple[int, float, dict[str, Any]]] = []

    for group in groups:
        for item in group.get("suggestions") or []:
            if item.get("type") != entity_type:
                continue
            name = str(item.get("name") or "")
            name_low = name.lower()
            score = sum(25 for tok in q_tokens if tok in name_low)
            if name_low == q_low:
                score += 50
            for marker_match in _YOUTH_OR_WOMEN_RE.findall(name_low):
                marker = marker_match.lower().strip()
                if marker == "b":
                    if not re.search(r"(?<=\s)b(?=$|\s)", q_low):
                        score -= 60
                elif marker not in q_low:
                    score -= 60
            candidates.append((score, float(item.get("score") or 0.0), item))

    if not candidates:
        return None
    candidates.sort(key=lambda c: (c[0], c[1]), reverse=True)
    return candidates[0][2]


_TEAM_STATS_COLS = (
    "metric metric_key team_name value league_rank league_leader leader_value"
).split()
_FX_COLS = "utc_time tournament home_team away_team home_score away_score status".split()
_COACH_COLS = ("season coach_name league wins draws losses points_per_game win_pct").split()
_SQUAD_COLS = "section player_id name role age height_cm country shirt_number".split()


def _parse_team_stats_sheets(payload: dict[str, Any]) -> tuple[SheetSpec, SheetSpec]:
    stats = payload.get("stats") or {}
    team_rows: list[list[Any]] = []
    for item in stats.get("teams") or []:
        part = item.get("participant") or {}
        stat_obj = part.get("stat") or {}
        top_three = item.get("topThree") or []
        leader = top_three[0] if top_three else {}
        team_rows.append(
            [
                item.get("header"),
                stat_obj.get("name") or item.get("localizedTitleId"),
                part.get("name"),
                _to_number(part.get("value")),
                part.get("rank"),
                leader.get("name"),
                _to_number(leader.get("value")),
            ]
        )

    player_rows: list[list[Any]] = []
    for item in stats.get("players") or []:
        part = item.get("participant") or {}
        player_rows.append(
            [
                item.get("header"),
                part.get("name"),
                _to_number(part.get("value")),
                part.get("rank"),
            ]
        )

    return (
        SheetSpec(name="Stats_Equipe", columns=_TEAM_STATS_COLS, rows=team_rows),
        SheetSpec(
            name="Top_Joueurs_Stats",
            columns=["category", "player_name", "value", "league_rank"],
            rows=player_rows,
        ),
    )


def _parse_team_fixtures_and_coach(payload: dict[str, Any]) -> tuple[SheetSpec, SheetSpec]:
    all_fx = ((payload.get("fixtures") or {}).get("allFixtures") or {}).get("fixtures") or []
    played: list[dict[str, Any]] = []
    upcoming: list[dict[str, Any]] = []
    for fx in all_fx:
        status = fx.get("status") or {}
        is_upcoming = bool(fx.get("notStarted")) or not bool(status.get("finished", True))
        (upcoming if is_upcoming else played).append(fx)

    selected = list(reversed(played[-10:])) + upcoming[:3]
    fx_rows: list[list[Any]] = []
    for fx in selected:
        status = fx.get("status") or {}
        unfinished = bool(fx.get("notStarted")) or not bool(status.get("finished", True))
        if status.get("cancelled"):
            status_label = "CANCELLED"
        elif unfinished:
            status_label = "NOT_STARTED"
        else:
            status_label = "FINISHED"
        home = fx.get("home") or {}
        away = fx.get("away") or {}
        fx_rows.append(
            [
                status.get("utcTime"),
                (fx.get("tournament") or {}).get("name"),
                home.get("name"),
                away.get("name"),
                None if unfinished else _to_number(home.get("score")),
                None if unfinished else _to_number(away.get("score")),
                status_label,
            ]
        )

    coach_history = ((payload.get("overview") or {}).get("coachHistory") or [])[-10:]
    coach_rows = [
        [
            c.get("season"),
            c.get("name"),
            c.get("leagueName"),
            c.get("win"),
            c.get("draw"),
            c.get("loss"),
            _to_number(c.get("pointsPerGame")),
            _to_number(c.get("winPercentage")),
        ]
        for c in reversed(coach_history)
    ]

    return (
        SheetSpec(name="Matchs_Recents", columns=_FX_COLS, rows=fx_rows),
        SheetSpec(name="Historique_Coach", columns=_COACH_COLS, rows=coach_rows),
    )


def parse_fotmob_team_payload(payload: dict[str, Any]) -> tuple[list[SheetSpec], int]:
    """Parse whitelisted sporting tables from FotMob team JSON payload."""
    if not payload or not isinstance(payload, dict):
        return [], 0
    stats_team_sheet, stats_players_sheet = _parse_team_stats_sheets(payload)
    fx_sheet, coach_sheet = _parse_team_fixtures_and_coach(payload)

    squad_groups = (payload.get("squad") or {}).get("squad") or []
    squad_rows: list[list[Any]] = []
    for grp in squad_groups:
        section = grp.get("title")
        for member in grp.get("members") or []:
            role_obj = member.get("role")
            role_val = (
                role_obj.get("fallback") or role_obj.get("key")
                if isinstance(role_obj, dict)
                else role_obj
            )
            squad_rows.append(
                [
                    section,
                    member.get("id"),
                    member.get("name"),
                    role_val,
                    member.get("age"),
                    member.get("height"),
                    member.get("cname") or member.get("ccode"),
                    member.get("shirtNumber"),
                ]
            )

    squad_sheet = SheetSpec(name="Effectif_FotMob", columns=_SQUAD_COLS, rows=squad_rows)
    return [stats_team_sheet, stats_players_sheet, squad_sheet, fx_sheet, coach_sheet], 0
