"""Parseur modulaire d'événements d'un match (fonctions <60 lignes, fichier <250 lignes)."""

from collections import defaultdict
from typing import Any

from .metrics_engine import (
    classify_corridor,
    compute_xt_gain,
    estimate_psxg_from_shot,
    is_progressive_action,
    resolve_exact_position,
)
from .models import (
    KARUN_SINGH_XT_GRID,
    CorridorMatchRow,
    GoalkeeperMatchRow,
    PlayerMatchRow,
    TeamMatchRow,
)
from .row_builders import finalize_match_rows, init_player_dict, setup_rosters


def _handle_pass_or_carry(
    e: dict[str, Any],
    ev_type: str,
    pd: dict[str, Any],
    tc: dict[str, Any],
    x: float,
    y: float,
    corr: str,
    trail: list[dict[str, str]],
) -> None:
    """Traite un événement Pass ou Carry (xT, progressivité, couloirs, passes clés)."""
    if ev_type == "Pass":
        p_obj = e.get("pass", {})
        ex, ey = (float(v) for v in p_obj.get("end_location", [x, y])[:2])
        if x >= 48.0:
            tc["att_passes_60"] += 1
        if x >= 60.0:
            tc["corridor_att"][corr] += 1
        if p_obj.get("cross") or (ex >= 102.0 and 18.0 <= ey <= 62.0 and abs(ey - y) >= 18.0):
            tc["crosses_box"] += 1
            tc["corridor_cross"][corr] += 1
        if "outcome" not in p_obj:
            xt_v = compute_xt_gain(x, y, ex, ey)
            pd["xt"] += xt_v
            tc["corridor_xt"][corr] += xt_v
            if is_progressive_action(x, y, ex, ey):
                pd["passes_progressives"] += 1
                tc["corridor_prgp"][corr] += 1
            if ex >= 80.0:
                tc["ft_passes"] += 1
            if ex >= 96.0 and 18.0 <= ey <= 62.0:
                r_idx = min(max(int((ey / 80.0) * 8), 0), 7)
                c_idx = min(max(int((ex / 120.0) * 12), 0), 11)
                pd["xa"] += KARUN_SINGH_XT_GRID[r_idx][c_idx] * 0.35
        if p_obj.get("shot_assist") or p_obj.get("goal_assist"):
            pd["key_passes"] += 1
        if p_obj.get("goal_assist"):
            pd["passes_decisives"] += 1
        trail.append({"player": pd["player"], "team": pd["team"]})
    else:
        ex, ey = (float(v) for v in e.get("carry", {}).get("end_location", [x, y])[:2])
        xt_v = compute_xt_gain(x, y, ex, ey)
        pd["xt"] += xt_v
        tc["corridor_xt"][corr] += xt_v
        if x >= 60.0:
            tc["corridor_att"][corr] += 1
        if is_progressive_action(x, y, ex, ey):
            pd["courses_progressives"] += 1


def _handle_shot(
    e: dict[str, Any],
    pd: dict[str, Any],
    tc: dict[str, Any],
    players: dict[str, dict[str, Any]],
    event_by_id: dict[str, dict[str, Any]],
    trail: list[dict[str, str]],
    poss_shots: dict[int, list[tuple[float, str, str | None]]],
    opp_team: str,
) -> None:
    """Traite un événement Shot (xG, npxG, PSxG/xGOT, xAG, SCA, GCA, types de buts)."""
    s_obj = e.get("shot", {})
    xg_v = float(s_obj.get("statsbomb_xg", 0.0) or 0.0)
    s_type = s_obj.get("type", {}).get("name", "Open Play")
    out_n = s_obj.get("outcome", {}).get("name", "")
    is_pen, is_goal = (s_type == "Penalty"), (out_n == "Goal")
    psxg_v = estimate_psxg_from_shot(s_obj, out_n in ("Goal", "Saved", "Saved To Post")) or 0.0
    pd["xg"] += xg_v
    if not is_pen:
        pd["npxg"] += xg_v
    pd["psxg_xgot"] += psxg_v

    kp_id = s_obj.get("key_pass_id")
    assister = event_by_id.get(kp_id, {}).get("player", {}).get("name") if kp_id else None
    if assister and assister in players:
        players[assister]["xag"] += xg_v
        players[assister]["xa"] += xg_v * 0.65

    for act in [a for a in trail[-6:] if a["team"] == pd["team"]][-2:]:
        players[act["player"]]["sca"] += 1
        if is_goal:
            players[act["player"]]["gca"] += 1
    if not is_pen:
        poss_shots[int(e.get("possession", 0))].append((xg_v, pd["player"], assister))
    if is_goal:
        pd["buts"] += 1
        tc["goals_ft"] += 1
        if int(e.get("period", 1)) == 1:
            tc["goals_ht"] += 1
        pat = e.get("play_pattern", {}).get("name", "")
        if is_pen:
            tc["pen_g"] += 1
        elif s_type in ("Free Kick", "Corner") or "From " in pat:
            tc["set_piece_g"] += 1
        else:
            tc["open_play_g"] += 1
    opp_gks = [pl for pl, pdata in players.items() if pdata["team"] == opp_team and pdata["is_gk"]]
    if opp_gks:
        players[opp_gks[-1]]["psxg_faced"] += psxg_v
        if is_goal:
            players[opp_gks[-1]]["goals_conceded"] += 1
    trail.append({"player": pd["player"], "team": pd["team"]})


def _handle_defense_and_gk(
    e: dict[str, Any],
    ev_type: str,
    pd: dict[str, Any],
    tc: dict[str, Any],
    x: float,
) -> None:
    """Traite les actions défensives, cartons, duels aériens et interventions du gardien."""
    for key in ("foul_committed", "bad_behaviour"):
        c_name = e.get(key, {}).get("card", {}).get("name", "")
        if c_name == "Yellow Card":
            pd["cartons_jaunes"] += 1
        elif c_name in ("Red Card", "Second Yellow"):
            pd["cartons_rouges"] += 1
            tc["red"] += 1
    if ev_type == "Duel":
        d_obj = e.get("duel", {})
        d_type = d_obj.get("type", {}).get("name", "")
        if "Tackle" in d_type:
            pd["tacles_interceptions"] += 1
            if x >= 48.0:
                tc["def_act_60"] += 1
        elif "Aerial" in d_type:
            if d_obj.get("outcome", {}).get("name", "") in ("Won", "Success", "Success In Play"):
                pd["aerial_won"] += 1
            else:
                pd["aerial_lost"] += 1
    elif ev_type == "Interception":
        pd["tacles_interceptions"] += 1
        if x >= 48.0:
            tc["def_act_60"] += 1
    elif ev_type == "Foul Committed":
        pd["fautes_commises"] += 1
        if x >= 48.0:
            tc["def_act_60"] += 1
    elif ev_type == "Ball Recovery":
        if not e.get("ball_recovery", {}).get("recovery_failure", False):
            pd["recuperations"] += 1
    if any(e.get(k, {}).get("aerial_won") for k in ("pass", "clearance", "shot")):
        pd["aerial_won"] += 1
    if pd["is_gk"]:
        if ev_type == "Goal Keeper":
            gk_sub = e.get("goalkeeper", {}).get("type", {}).get("name", "")
            if gk_sub in ("Collected", "Punch"):
                pd["crosses_stopped"] += 1
            if gk_sub == "Keeper Sweeper" or x > 18.0:
                pd["opa"] += 1
        elif ev_type in ("Clearance", "Interception", "Duel", "Ball Recovery") and x > 18.0:
            pd["opa"] += 1


def _init_team_counters(home_team: str, away_team: str) -> dict[str, dict[str, Any]]:
    """Initialise les compteurs collectifs et de couloirs pour les deux équipes."""
    return {
        t: {
            "goals_ht": 0,
            "goals_ft": 0,
            "open_play_g": 0,
            "set_piece_g": 0,
            "pen_g": 0,
            "red": 0,
            "ft_passes": 0,
            "att_passes_60": 0,
            "def_act_60": 0,
            "crosses_box": 0,
            "corridor_att": {"Gauche": 0, "Axe": 0, "Droite": 0},
            "corridor_xt": {"Gauche": 0.0, "Axe": 0.0, "Droite": 0.0},
            "corridor_prgp": {"Gauche": 0, "Axe": 0, "Droite": 0},
            "corridor_cross": {"Gauche": 0, "Axe": 0, "Droite": 0},
        }
        for t in (home_team, away_team)
    }


def parse_single_match_events(
    match_id: str,
    date_utc: str,
    competition: str,
    provenance: str,
    events: list[dict[str, Any]],
    ranks: dict[str, int | None] | None = None,
) -> tuple[
    list[TeamMatchRow], list[PlayerMatchRow], list[GoalkeeperMatchRow], list[CorridorMatchRow]
]:
    """Orchestre le parsing d'un match vers les 4 tables unitaires."""
    play_events = [e for e in events if int(e.get("period", 1)) <= 4]
    home_team, away_team, players, max_min = setup_rosters(play_events)
    event_by_id = {e["id"]: e for e in play_events if "id" in e}
    poss_players: dict[int, set[str]] = defaultdict(set)
    poss_shots: dict[int, list[tuple[float, str, str | None]]] = defaultdict(list)
    trail: list[dict[str, str]] = []
    t_cnt = _init_team_counters(home_team, away_team)

    for e in play_events:
        ev_type, t_name = e.get("type", {}).get("name", ""), e.get("team", {}).get("name", "")
        p_name = e.get("player", {}).get("name", "")
        if t_name not in t_cnt or not p_name:
            continue
        if p_name not in players:
            pos_ex = resolve_exact_position(e.get("position", {}).get("name", ""))
            players[p_name] = init_player_dict(p_name, t_name, pos_ex, "Banc")
            players[p_name]["enter_min"] = int(e.get("minute", 0))
        pd, tc = players[p_name], t_cnt[t_name]
        loc = e.get("location", [0.0, 0.0])
        x, y = (float(loc[0]), float(loc[1])) if len(loc) >= 2 else (0.0, 0.0)
        if ev_type in ("Pass", "Carry", "Dribble", "Shot", "Ball Receipt*"):
            poss_players[int(e.get("possession", 0))].add(p_name)
        if ev_type in ("Pass", "Carry"):
            _handle_pass_or_carry(e, ev_type, pd, tc, x, y, classify_corridor(y), trail)
        elif ev_type in ("Dribble", "Foul Won"):
            if ev_type == "Foul Won":
                pd["fautes_subies"] += 1
            trail.append({"player": p_name, "team": t_name})
        elif ev_type == "Shot":
            opp = away_team if t_name == home_team else home_team
            _handle_shot(e, pd, tc, players, event_by_id, trail, poss_shots, opp)
        _handle_defense_and_gk(e, ev_type, pd, tc, x)

    for poss_id, s_list in poss_shots.items():
        tot_xg = sum(s[0] for s in s_list)
        shooters, assisters = {s[1] for s in s_list if s[1]}, {s[2] for s in s_list if s[2]}
        for pl in poss_players[poss_id]:
            if pl in players:
                players[pl]["xg_chain"] += tot_xg
                if pl not in shooters and pl not in assisters:
                    players[pl]["xg_buildup"] += tot_xg

    return finalize_match_rows(
        match_id,
        date_utc,
        competition,
        provenance,
        home_team,
        away_team,
        players,
        t_cnt,
        max_min,
        ranks,
    )
