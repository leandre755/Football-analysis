"""Parseur des pages SSR FotMob (__NEXT_DATA__) vers les 4 tables unitaires (zéro 403 local)."""

from collections import defaultdict
from typing import Any

from metrics_engine import resolve_exact_position, safe_ratio_pct
from models import CorridorMatchRow, GoalkeeperMatchRow, PlayerMatchRow, TeamMatchRow

FOTMOB_POS_ID_MAP: dict[int, str] = {
    11: "Goalkeeper",
    32: "Right Back",
    33: "Right Center Back",
    34: "Right Center Back",
    35: "Center Back",
    36: "Left Center Back",
    37: "Left Center Back",
    38: "Left Back",
    51: "Right Wing Back",
    59: "Left Wing Back",
    62: "Right Midfield",
    64: "Right Defensive Midfield",
    65: "Center Defensive Midfield",
    66: "Left Defensive Midfield",
    68: "Left Midfield",
    72: "Right Midfield",
    74: "Right Center Midfield",
    75: "Center Midfield",
    76: "Left Center Midfield",
    78: "Left Midfield",
    82: "Right Wing",
    83: "Right Attacking Midfield",
    85: "Center Attacking Midfield",
    87: "Left Attacking Midfield",
    88: "Left Wing",
    103: "Right Wing",
    105: "Secondary Striker",
    107: "Left Wing",
    115: "Center Forward",
}


def extract_fotmob_team_payload(
    page_props: dict[str, Any],
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    """Extrait les matchs (allFixtures) et le classement (ranks) d'une équipe FotMob."""
    fallback = page_props.get("fallback", {})
    team_obj = next(
        (v for k, v in fallback.items() if k.startswith("team-") and isinstance(v, dict)), {}
    )
    fixtures = team_obj.get("fixtures", {}).get("allFixtures", {}).get("fixtures", [])
    ranks: dict[str, int] = {}
    for tbl_block in team_obj.get("overview", {}).get("table", []):
        for row in tbl_block.get("data", {}).get("table", {}).get("all", []):
            if row.get("name") and row.get("idx") is not None:
                ranks[str(row["name"])] = int(row["idx"])
    return list(fixtures), ranks


def _extract_fotmob_events_summary(
    mf_events: list[dict[str, Any]],
) -> tuple[str | None, dict[str, dict[str, int]], dict[str, dict[str, int]]]:
    """Extrait le score MT, les buts par type (jeu courant, CPA, penalty) et les cartons."""
    score_mt: str | None = None
    team_inc = {
        "home": {"open": 0, "cpa": 0, "pen": 0, "red": 0},
        "away": {"open": 0, "cpa": 0, "pen": 0, "red": 0},
    }
    p_cards: dict[str, dict[str, int]] = defaultdict(lambda: {"yellow": 0, "red": 0})
    for ev in mf_events:
        ev_type = ev.get("type")
        side = "home" if ev.get("isHome") else "away"
        if ev_type == "Half" and ev.get("halfStrShort") == "HT":
            score_mt = f"{ev.get('homeScore', 0)}-{ev.get('awayScore', 0)}"
        elif ev_type == "Goal":
            desc = str(ev.get("goalDescription", "")).lower()
            is_cpa = "free" in desc or "corner" in desc
            key = "pen" if "penalty" in desc else ("cpa" if is_cpa else "open")
            team_inc[side][key] += 1
        elif ev_type == "Card":
            c_type = str(ev.get("card", "")).lower()
            p_name = str(ev.get("player", {}).get("name", "") or ev.get("nameStr", ""))
            if "red" in c_type:
                team_inc[side]["red"] += 1
                if p_name:
                    p_cards[p_name]["red"] += 1
            elif "yellow" in c_type and p_name:
                p_cards[p_name]["yellow"] += 1
    return score_mt, team_inc, p_cards


def _parse_fotmob_players(
    match_id: str,
    date_utc: str,
    comp_name: str,
    home_team: str,
    away_team: str,
    home_id: int,
    content: dict[str, Any],
    p_cards: dict[str, dict[str, int]],
) -> tuple[list[PlayerMatchRow], list[GoalkeeperMatchRow], dict[str, dict[str, int | float]]]:
    """Construit Joueurs_Par_Match et Gardiens_Par_Match depuis content['playerStats']."""
    lineup = content.get("lineup", {})
    starters_pos: dict[int, tuple[str, str]] = {}
    for side_k in ("homeTeam", "awayTeam"):
        tm_lu = lineup.get(side_k, {})
        fmt = tm_lu.get("formation")
        for st_p in tm_lu.get("starters", []):
            pid = int(st_p.get("id", 0) or 0)
            raw_role = FOTMOB_POS_ID_MAP.get(int(st_p.get("positionId", 0) or 0), "Center Midfield")
            starters_pos[pid] = ("Titulaire", resolve_exact_position(raw_role, fmt))

    has_shotmap = bool(content.get("shotmap", {}).get("shots"))
    p_rows: list[PlayerMatchRow] = []
    gk_rows: list[GoalkeeperMatchRow] = []
    agg: dict[str, dict[str, int | float]] = {
        "home": {"ft_p": 0, "aw": 0, "at": 0, "xg": 0.0, "npxg": 0.0, "cross_tot": 0},
        "away": {"ft_p": 0, "aw": 0, "at": 0, "xg": 0.0, "npxg": 0.0, "cross_tot": 0},
    }
    for pid_str, p_obj in content.get("playerStats", {}).items():
        pid = int(p_obj.get("id", pid_str) or 0)
        p_name = str(p_obj.get("name", "Unknown"))
        is_home = int(p_obj.get("teamId", 0) or 0) == home_id
        side, eq_name = ("home", home_team) if is_home else ("away", away_team)
        flat: dict[str, dict[str, Any]] = {
            str(it["key"]): it.get("stat", {})
            for grp in p_obj.get("stats", [])
            for it in grp.get("stats", {}).values()
            if it.get("key")
        }
        if not flat:
            continue
        mins = int(flat.get("minutes_played", {}).get("value", 0) or 0)
        status, pos_ex = starters_pos.get(
            pid, ("Banc", "gardien" if p_obj.get("isGoalkeeper") else "joueur de champ")
        )
        xg_v = round(float(flat.get("expected_goals", {}).get("value", 0.0) or 0.0), 3)
        npxg_raw = flat.get("expected_goals_non_penalty", {}).get("value", xg_v)
        npxg_v = round(float(npxg_raw or 0.0), 3)
        xgot_r = flat.get("expected_goals_on_target_variant", {}).get("value")
        xgot_v = round(float(xgot_r), 3) if xgot_r is not None else (0.0 if has_shotmap else None)
        xa_r = flat.get("expected_assists", {}).get("value")
        xa_v = round(float(xa_r), 3) if xa_r is not None else (0.0 if mins > 0 else None)

        agg[side]["cross_tot"] = int(agg[side]["cross_tot"]) + int(
            flat.get("accurate_crosses", {}).get("total", 0) or 0
        )
        aw = int(flat.get("aerials_won", {}).get("value", 0) or 0)
        at = int(flat.get("aerials_won", {}).get("total", 0) or 0)
        agg[side]["ft_p"] = int(agg[side]["ft_p"]) + int(
            flat.get("passes_into_final_third", {}).get("value", 0) or 0
        )
        agg[side]["aw"], agg[side]["at"] = int(agg[side]["aw"]) + aw, int(agg[side]["at"]) + at
        agg[side]["xg"] = float(agg[side]["xg"]) + xg_v
        agg[side]["npxg"] = float(agg[side]["npxg"]) + npxg_v
        tkl_int = int(flat.get("matchstats.headers.tackles", {}).get("value", 0) or 0) + int(
            flat.get("interceptions", {}).get("value", 0) or 0
        )
        p_rows.append(
            PlayerMatchRow(
                match_id,
                date_utc,
                comp_name,
                eq_name,
                p_name,
                status,
                mins,
                pos_ex,
                xg_v,
                npxg_v,
                xgot_v,
                int(flat.get("goals", {}).get("value", 0) or 0),
                xa_v,
                None,
                int(flat.get("assists", {}).get("value", 0) or 0),
                int(flat.get("chances_created", {}).get("value", 0) or 0),
                None,
                None,
                None,
                None,
                None,
                None,
                None,
                tkl_int,
                int(flat.get("recoveries", {}).get("value", 0) or 0),
                safe_ratio_pct(aw, at),
                int(flat.get("fouls", {}).get("value", 0) or 0),
                int(flat.get("was_fouled", {}).get("value", 0) or 0),
                p_cards[p_name]["yellow"],
                p_cards[p_name]["red"],
            )
        )
        if p_obj.get("isGoalkeeper"):
            gp = flat.get("goals_prevented", {}).get("value")
            if gp is None and mins > 0:
                f_raw = flat.get("expected_goals_on_target_faced", {}).get("value", 0.0)
                c_raw = flat.get("goals_conceded", {}).get("value", 0.0)
                gp = float(f_raw or 0.0) - float(c_raw or 0.0)
            stopped = int(flat.get("keeper_high_claim", {}).get("value", 0) or 0) + int(
                flat.get("punches", {}).get("value", 0) or 0
            )
            gk_rows.append(
                GoalkeeperMatchRow(
                    match_id,
                    date_utc,
                    eq_name,
                    p_name,
                    mins,
                    round(float(gp), 3) if gp is not None else None,
                    float(stopped),
                    int(flat.get("keeper_sweeper", {}).get("value", 0) or 0),
                )
            )
    for gk in gk_rows:
        opp_s = "away" if gk.equipe == home_team else "home"
        st_cnt = int(gk.crosses_stopped_pct or 0)
        gk.crosses_stopped_pct = safe_ratio_pct(st_cnt, int(agg[opp_s]["cross_tot"]))
    return p_rows, gk_rows, agg


def parse_fotmob_match_props(
    page_props: dict[str, Any], source_url: str, ranks: dict[str, int] | None = None
) -> tuple[
    list[TeamMatchRow], list[PlayerMatchRow], list[GoalkeeperMatchRow], list[CorridorMatchRow]
]:
    """Transforme le JSON __NEXT_DATA__ d'un match FotMob en lignes typées (Onglets 1 à 4)."""
    gen, content = page_props.get("general", {}), page_props.get("content", {})
    hdr_t = page_props.get("header", {}).get("teams", [{}, {}])
    match_id = str(gen.get("matchId", "unknown"))
    raw_dt = str(gen.get("matchTimeUTCDate", "1970-01-01T00:00:00Z"))
    date_utc = raw_dt.split(".")[0].rstrip("Z") + "Z"
    comp_name = str(gen.get("leagueName", "Competition"))
    home_team = str(gen.get("homeTeam", {}).get("name", hdr_t[0].get("name", "Home")))
    away_team = str(gen.get("awayTeam", {}).get("name", hdr_t[-1].get("name", "Away")))
    home_id = int(gen.get("homeTeam", {}).get("id", hdr_t[0].get("id", 0)) or 0)

    t_stats = {
        str(it["key"]): it["stats"]
        for grp in content.get("stats", {}).get("Periods", {}).get("All", {}).get("stats", [])
        for it in grp.get("stats", [])
        if it.get("key") and isinstance(it.get("stats"), list)
    }
    mf_ev = content.get("matchFacts", {}).get("events", {}).get("events", [])
    score_mt, inc_sum, p_cards = _extract_fotmob_events_summary(mf_ev)
    p_rows, gk_rows, agg = _parse_fotmob_players(
        match_id, date_utc, comp_name, home_team, away_team, home_id, content, p_cards
    )
    h_sc, a_sc = hdr_t[0].get("score"), hdr_t[-1].get("score")
    tot_ft = int(agg["home"]["ft_p"]) + int(agg["away"]["ft_p"])
    att_zones = content.get("attackingZones", {})
    t_rows, c_rows = [], []

    for side, eq, opp, dom_ext, gf, ga, idx in (
        ("home", home_team, away_team, "Domicile", h_sc, a_sc, 0),
        ("away", away_team, home_team, "Extérieur", a_sc, h_sc, 1),
    ):
        opp_s = "away" if side == "home" else "home"
        has_sc = gf is not None and ga is not None
        pts = (3.0 if gf > ga else (1.0 if gf == ga else 0.0)) if has_sc else None
        xg_a = t_stats.get("expected_goals", [None, None])
        npxg_a = t_stats.get("expected_goals_non_penalty", [None, None])
        xg_v = float(xg_a[idx]) if xg_a[idx] is not None else round(float(agg[side]["xg"]), 2)
        o_xg = xg_a[1 - idx]
        xga_v = float(o_xg) if o_xg is not None else round(float(agg[opp_s]["xg"]), 2)
        npxg_r = npxg_a[idx]
        npxg_v = float(npxg_r) if npxg_r is not None else round(float(agg[side]["npxg"]), 2)
        opp_h = int((t_stats.get("opposition_half_passes", [0, 0])[1 - idx]) or 0)
        def_a = (
            int((t_stats.get("matchstats.headers.tackles", [0, 0])[idx]) or 0)
            + int((t_stats.get("interceptions", [0, 0])[idx]) or 0)
            + int((t_stats.get("fouls", [0, 0])[idx]) or 0)
        )
        mt_p = score_mt.split("-") if (score_mt and "-" in score_mt) else None
        mt_s = (f"{mt_p[0]}-{mt_p[1]}" if idx == 0 else f"{mt_p[1]}-{mt_p[0]}") if mt_p else None
        inc_s = inc_sum[side]
        aer_pct = safe_ratio_pct(int(agg[side]["aw"]), int(agg[side]["at"]))
        t_rows.append(
            TeamMatchRow(
                match_id,
                date_utc,
                comp_name,
                eq,
                dom_ext,
                opp,
                (ranks or {}).get(opp),
                mt_s,
                f"{gf}-{ga}" if has_sc else None,
                pts,
                inc_s["open"],
                inc_s["cpa"],
                inc_s["pen"],
                inc_s["red"],
                xg_v,
                xga_v,
                npxg_v,
                round(opp_h / def_a, 2) if def_a > 0 else None,
                safe_ratio_pct(int(agg[side]["ft_p"]), tot_ft),
                None,
                None,
                None,
                None,
                aer_pct,
                f"FotMob SSR ({source_url})",
            )
        )
        z_tot = att_zones.get(side, {}).get("total", {})
        for corr, z_k in (("Gauche", "left"), ("Axe", "center"), ("Droite", "right")):
            zv = z_tot.get(z_k)
            c_rows.append(
                CorridorMatchRow(
                    match_id,
                    date_utc,
                    comp_name,
                    eq,
                    opp,
                    corr,
                    float(zv) if zv is not None else None,
                    None,
                    None,
                    None,
                    None,
                )
            )
    return t_rows, p_rows, gk_rows, c_rows
