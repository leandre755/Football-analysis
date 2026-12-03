"""Player-specific parsing helpers for FotMob JSON payloads."""

from __future__ import annotations

import re
from typing import Any

from football_analysis.collectors.core.models import SheetSpec
from football_analysis.collectors.core.odds_sanitizer import sanitize_sport_text


def _to_number(raw: Any) -> int | float | Any:
    if raw is None or isinstance(raw, bool):
        return raw
    if isinstance(raw, (int, float)):
        return raw
    if isinstance(raw, str):
        s = raw.strip().replace(",", "")
        if re.fullmatch(r"[+-]?\d+", s):
            return int(s)
        if re.fullmatch(r"[+-]?\d+\.\d+", s):
            return float(s)
    return raw


def _build_player_profile_rows(payload: dict[str, Any]) -> tuple[list[list[Any]], int]:
    redactions = 0

    def _clean(val: Any) -> Any:
        nonlocal redactions
        if not isinstance(val, str):
            return val
        cleaned, hits = sanitize_sport_text(val)
        redactions += hits
        return cleaned

    injury = payload.get("injuryInformation") or {}
    expected = (
        injury.get("expectedReturn") if isinstance(injury.get("expectedReturn"), dict) else {}
    )
    pos_primary = (payload.get("positionDescription") or {}).get("primaryPosition") or {}
    rows: list[list[Any]] = [
        ["player_id", payload.get("id")],
        ["name", _clean(payload.get("name"))],
        ["team_name", _clean((payload.get("primaryTeam") or {}).get("teamName"))],
        ["position", _clean(pos_primary.get("label"))],
        ["birth_date", ((payload.get("birthDate") or {}).get("utcTime") or "")[:10] or None],
        ["contract_end", ((payload.get("contractEnd") or {}).get("utcTime") or "")[:10] or None],
        ["is_captain", payload.get("isCaptain")],
        ["injury_name", _clean(injury.get("name"))],
        ["injury_expected_return", _clean(expected.get("expectedReturnFallback"))],
        ["injury_last_updated", (injury.get("lastUpdated") or {}).get("utcTime")],
    ]
    for info in payload.get("playerInformation") or []:
        val_obj = info.get("value") or {}
        rows.append([info.get("title"), _clean(val_obj.get("fallback"))])
    return rows, redactions


def _build_player_season_rows(payload: dict[str, Any]) -> list[list[Any]]:
    rows: list[list[Any]] = []
    for stat in (payload.get("mainLeague") or {}).get("stats") or []:
        rows.append(["MainLeague", stat.get("title"), _to_number(stat.get("value")), None, None])

    fs = payload.get("firstSeasonStats") or {}
    for grp in (fs.get("statsSection") or {}).get("items") or []:
        sec_title = grp.get("title") or "SeasonStats"
        for it in grp.get("items") or []:
            rows.append(
                [
                    sec_title,
                    it.get("title"),
                    _to_number(it.get("statValue")),
                    _to_number(it.get("per90")),
                    _to_number(it.get("percentileRank")),
                ]
            )

    shotmap = fs.get("shotmap") or []
    if shotmap:
        xg_vals = [float(s["expectedGoals"]) for s in shotmap if s.get("expectedGoals") is not None]
        xgot_vals = [
            float(s["expectedGoalsOnTarget"])
            for s in shotmap
            if s.get("expectedGoalsOnTarget") is not None
        ]
        rows.extend(
            [
                ["Shotmap", "shots_count", len(shotmap), None, None],
                [
                    "Shotmap",
                    "shots_on_target",
                    sum(1 for s in shotmap if s.get("isOnTarget")),
                    None,
                    None,
                ],
                ["Shotmap", "total_xg", round(sum(xg_vals), 3) if xg_vals else None, None, None],
                [
                    "Shotmap",
                    "total_xgot",
                    round(sum(xgot_vals), 3) if xgot_vals else None,
                    None,
                    None,
                ],
                [
                    "Shotmap",
                    "inside_box_shots",
                    sum(1 for s in shotmap if s.get("isFromInsideBox")),
                    None,
                    None,
                ],
            ]
        )
    else:
        for metric in (
            "shots_count",
            "shots_on_target",
            "total_xg",
            "total_xgot",
            "inside_box_shots",
        ):
            rows.append(["Shotmap", metric, None, None, None])
    return rows


def _build_player_recent_rows(payload: dict[str, Any]) -> list[list[Any]]:
    rows: list[list[Any]] = []
    for match in (payload.get("recentMatches") or [])[:15]:
        rating_raw = (match.get("ratingProps") or {}).get("rating")
        rows.append(
            [
                (match.get("matchDate") or {}).get("utcTime"),
                match.get("leagueName"),
                match.get("teamName"),
                match.get("opponentTeamName"),
                match.get("isHomeTeam"),
                _to_number(match.get("homeScore")),
                _to_number(match.get("awayScore")),
                _to_number(match.get("minutesPlayed")),
                _to_number(match.get("goals")),
                _to_number(match.get("assists")),
                _to_number(rating_raw),
            ]
        )
    return rows


def parse_fotmob_player_payload(payload: dict[str, Any]) -> tuple[list[SheetSpec], int]:
    """Parse whitelisted player profile, injuries, season stats, and match logs."""
    if not payload or not isinstance(payload, dict):
        return [], 0
    has_identity = payload.get("id") is not None or bool(payload.get("name"))
    has_activity = bool(
        (payload.get("mainLeague") or {}).get("stats")
        or payload.get("recentMatches")
        or (payload.get("firstSeasonStats") or {}).get("shotmap")
    )
    if not (has_identity or has_activity):
        return [], 0
    profile_rows, redactions = _build_player_profile_rows(payload)
    season_rows = _build_player_season_rows(payload)
    match_rows = _build_player_recent_rows(payload)
    sheets = [
        SheetSpec(name="Profil_et_Blessure", columns=["Champ", "Valeur"], rows=profile_rows),
        SheetSpec(
            name="Stats_Saison",
            columns=["section", "metric", "value", "per_90", "percentile"],
            rows=season_rows,
        ),
        SheetSpec(
            name="Matchs_Recents_Joueur",
            columns=[
                "utc_time",
                "league",
                "team",
                "opponent",
                "is_home",
                "home_score",
                "away_score",
                "minutes_played",
                "goals",
                "assists",
                "rating",
            ],
            rows=match_rows,
        ),
    ]
    return sheets, redactions
