"""Metric aggregation helpers for StatsBomb Open Data events."""

from __future__ import annotations

from typing import Any

TEAM_COLUMNS = (
    "sequence match_date competition season team venue opponent score_ft "
    "goals shots xg npxg npxg_per_shot sp_xg ht_xg ppda field_tilt_pct zone14_touches"
).split()

PLAYER_COLUMNS = (
    "sequence match_date competition season fixture score_ft "
    "player goals shots xg npxg key_passes xg_assisted"
).split()


def norm_text(text: str) -> str:
    """Normalize text for case-insensitive matching."""
    return " ".join(text.lower().strip().split())


def compute_team_match_metrics(events: list[dict[str, Any]], team_name: str) -> dict[str, Any]:
    """Compute xG, npxG, PPDA, field tilt, and zone-14 touches from match events."""
    shots = goals = ft_passes = opp_ft_passes = opp_build_passes = def_actions = z14 = 0
    xg = npxg = sp_xg = ht_xg = 0.0

    for ev in events:
        ev_team = (ev.get("team") or {}).get("name")
        ev_type = (ev.get("type") or {}).get("name")
        loc = ev.get("location") or []
        if ev_team == team_name:
            if len(loc) >= 2 and 80.0 <= loc[0] <= 102.0 and 30.0 <= loc[1] <= 50.0:
                z14 += 1
            if ev_type == "Pass" and loc and loc[0] >= 80.0:
                ft_passes += 1
            elif ev_type == "Shot":
                shots += 1
                info = ev.get("shot") or {}
                s_xg = float(info.get("statsbomb_xg") or 0.0)
                xg += s_xg
                if ev.get("period", 1) == 1:
                    ht_xg += s_xg
                if (info.get("type") or {}).get("name") != "Penalty":
                    npxg += s_xg
                if (ev.get("play_pattern") or {}).get("name") in (
                    "From Corner",
                    "From Free Kick",
                    "From Throw In",
                ):
                    sp_xg += s_xg
                if (info.get("outcome") or {}).get("name") == "Goal":
                    goals += 1
            elif ev_type in ("Duel", "Interception", "Foul Committed", "Ball Recovery"):
                if loc and loc[0] >= 48.0:
                    def_actions += 1
        elif ev_type == "Pass" and loc:
            if loc[0] >= 80.0:
                opp_ft_passes += 1
            if loc[0] <= 72.0:
                opp_build_passes += 1

    total_ft = ft_passes + opp_ft_passes
    return {
        "goals": goals,
        "shots": shots,
        "xg": round(xg, 3),
        "npxg": round(npxg, 3),
        "npxg_per_shot": round(npxg / shots, 3) if shots > 0 else None,
        "sp_xg": round(sp_xg, 3),
        "ht_xg": round(ht_xg, 3),
        "ppda": round(opp_build_passes / def_actions, 2) if def_actions > 0 else None,
        "field_tilt_pct": round(100.0 * ft_passes / total_ft, 1) if total_ft > 0 else None,
        "zone14_touches": z14,
    }


def compute_player_match_metrics(events: list[dict[str, Any]], player_query: str) -> dict[str, Any]:
    """Compute player shots, goals, xG, npxG, key passes, and xGA from match events."""
    q = norm_text(player_query)
    shots = goals = key_passes = 0
    xg = npxg = xg_assisted = 0.0
    matched_name: str | None = None
    shot_xg_by_id = {
        ev["id"]: float((ev.get("shot") or {}).get("statsbomb_xg") or 0.0)
        for ev in events
        if (ev.get("type") or {}).get("name") == "Shot" and ev.get("id")
    }

    for ev in events:
        p_name = (ev.get("player") or {}).get("name", "")
        if q not in norm_text(p_name):
            continue
        matched_name = matched_name or p_name
        ev_type = (ev.get("type") or {}).get("name")
        if ev_type == "Shot":
            shots += 1
            info = ev.get("shot") or {}
            s_xg = float(info.get("statsbomb_xg") or 0.0)
            xg += s_xg
            if (info.get("type") or {}).get("name") != "Penalty":
                npxg += s_xg
            if (info.get("outcome") or {}).get("name") == "Goal":
                goals += 1
        elif ev_type == "Pass":
            p_info = ev.get("pass") or {}
            if p_info.get("shot_assist") or p_info.get("goal_assist"):
                key_passes += 1
                xg_assisted += shot_xg_by_id.get(p_info.get("assisted_shot_id", ""), 0.0)

    if matched_name is None:
        return {
            "player_name": None,
            "played": False,
            "shots": None,
            "goals": None,
            "xg": None,
            "npxg": None,
            "key_passes": None,
            "xg_assisted": None,
        }

    return {
        "player_name": matched_name,
        "played": True,
        "shots": shots,
        "goals": goals,
        "xg": round(xg, 3),
        "npxg": round(npxg, 3),
        "key_passes": key_passes,
        "xg_assisted": round(xg_assisted, 3),
    }


def build_detail_row(
    seq: int,
    match: dict[str, Any],
    comp: dict[str, Any],
    events: list[dict[str, Any]],
    *,
    entity_type: str,
    query: str,
    resolved_name: str,
) -> tuple[list[Any], dict[str, Any]]:
    """Build a single detail row and return its metrics dictionary."""
    h_team = match["home_team"]["home_team_name"]
    a_team = match["away_team"]["away_team_name"]
    hs, as_ = match.get("home_score"), match.get("away_score")
    score_str = f"{hs}-{as_}" if (hs is not None and as_ is not None) else None

    if entity_type == "team":
        target = h_team if norm_text(query) in norm_text(h_team) else a_team
        opp = a_team if target == h_team else h_team
        venue = "H" if target == h_team else "A"
        m = compute_team_match_metrics(events, target)
        row = [
            seq,
            match.get("match_date"),
            comp.get("competition_name"),
            comp.get("season_name"),
            target,
            venue,
            opp,
            score_str,
            m["goals"],
            m["shots"],
            m["xg"],
            m["npxg"],
            m["npxg_per_shot"],
            m["sp_xg"],
            m["ht_xg"],
            m["ppda"],
            m["field_tilt_pct"],
            m["zone14_touches"],
        ]
        return row, m

    m = compute_player_match_metrics(events, resolved_name)
    row = [
        seq,
        match.get("match_date"),
        comp.get("competition_name"),
        comp.get("season_name"),
        f"{h_team} vs {a_team}",
        score_str,
        m["player_name"] or resolved_name,
        m["goals"],
        m["shots"],
        m["xg"],
        m["npxg"],
        m["key_passes"],
        m["xg_assisted"],
    ]
    return row, m


_PRIORITY_COMP_IDS = (2, 11, 7, 12, 9, 16, 43, 55, 37, 49)


def select_competitions(
    comps: list[dict[str, Any]],
    competition_id: int | None,
    season_id: int | None,
) -> list[dict[str, Any]]:
    """Order StatsBomb competitions with latest seasons of major leagues first."""
    filtered = [
        c
        for c in comps
        if (competition_id is None or c.get("competition_id") == competition_id)
        and (season_id is None or c.get("season_id") == season_id)
    ]

    def _season_year(c: dict[str, Any]) -> int:
        head = str(c.get("season_name", "0"))[:4]
        return int(head) if head.isdigit() else 0

    ordered = sorted(
        filtered,
        key=lambda c: (
            0 if c.get("competition_gender") == "male" else 1,
            _PRIORITY_COMP_IDS.index(int(c["competition_id"]))
            if c.get("competition_id") in _PRIORITY_COMP_IDS
            else 999,
            -_season_year(c),
        ),
    )
    latest_per_comp: list[dict[str, Any]] = []
    older: list[dict[str, Any]] = []
    seen_cids: set[int] = set()
    for c in ordered:
        cid = int(c["competition_id"])
        (latest_per_comp if cid not in seen_cids else older).append(c)
        seen_cids.add(cid)
    return latest_per_comp + older
