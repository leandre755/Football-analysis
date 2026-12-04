"""Parseur des payloads JSON live Sofascore vers les 4 tables unitaires (zéro valeur inventée)."""

import re
from collections import defaultdict
from typing import Any

from io_client import extract_match_utc_string
from metrics_engine import classify_corridor, safe_ratio_pct
from models import CorridorMatchRow, GoalkeeperMatchRow, PlayerMatchRow, TeamMatchRow

SOFA_POS_MAP: dict[str, str] = {
    "G": "gardien",
    "D": "défenseur / latéral",
    "M": "milieu",
    "F": "attaquant / ailier",
}


def _parse_leading_int(raw: str | None) -> int:
    """Extrait le premier entier d'une chaîne Sofascore (ex: '114/147 (78%)' -> 114)."""
    if not raw:
        return 0
    m = re.match(r"(\d+)", str(raw).strip())
    return int(m.group(1)) if m else 0


def _extract_incidents_summary(
    incidents: list[dict[str, Any]],
) -> tuple[dict[str, dict[str, int]], dict[str, dict[str, int]]]:
    """Extrait les buts par type (jeu courant, CPA, penalty) et les cartons par joueur."""
    team_inc = {
        "home": {"open": 0, "cpa": 0, "pen": 0, "red": 0},
        "away": {"open": 0, "cpa": 0, "pen": 0, "red": 0},
    }
    player_cards: dict[str, dict[str, int]] = defaultdict(lambda: {"yellow": 0, "red": 0})
    for inc in incidents:
        i_type = inc.get("incidentType")
        i_class = str(inc.get("incidentClass", "")).lower()
        side = "home" if inc.get("isHome") else "away"
        if i_type == "goal":
            is_cpa = any(x in i_class for x in ("free", "corner", "set"))
            k = "pen" if "penalty" in i_class else ("cpa" if is_cpa else "open")
            team_inc[side][k] += 1
        elif i_type == "card":
            p_name = inc.get("player", {}).get("name", "")
            if "red" in i_class or "yellowred" in i_class:
                team_inc[side]["red"] += 1
                if p_name:
                    player_cards[p_name]["red"] += 1
            elif "yellow" in i_class and p_name:
                player_cards[p_name]["yellow"] += 1
    return team_inc, player_cards


def _extract_shotmap_agg(
    shots: list[dict[str, Any]],
) -> tuple[dict[str, dict[str, float]], dict[str, dict[str, int]]]:
    """Agrège xG, npxG, xGOT par joueur et la répartition des tirs par couloir."""
    p_shots: dict[str, dict[str, float]] = defaultdict(
        lambda: {"xg": 0.0, "npxg": 0.0, "xgot": 0.0}
    )
    corr_shots = {
        "home": {"Gauche": 0, "Axe": 0, "Droite": 0},
        "away": {"Gauche": 0, "Axe": 0, "Droite": 0},
    }
    for sh in shots:
        p_name = sh.get("player", {}).get("name", "")
        xg_v = float(sh.get("xg", 0.0) or 0.0)
        xgot_v = float(sh.get("xgot", 0.0) or 0.0)
        sit = str(sh.get("situation", "")).lower()
        if p_name:
            p_shots[p_name]["xg"] += xg_v
            if sit != "penalty":
                p_shots[p_name]["npxg"] += xg_v
            p_shots[p_name]["xgot"] += xgot_v
        coords = sh.get("playerCoordinates", {})
        if coords.get("y") is not None:
            side = "home" if sh.get("isHome") else "away"
            corr_shots[side][classify_corridor(float(coords["y"]), pitch_width=100.0)] += 1
    return p_shots, corr_shots


def _parse_sofascore_players(
    match_id: str,
    date_utc: str,
    comp_name: str,
    home_team: str,
    away_team: str,
    lineups: dict[str, Any],
    p_shots: dict[str, dict[str, float]],
    player_cards: dict[str, dict[str, int]],
) -> tuple[list[PlayerMatchRow], list[GoalkeeperMatchRow], dict[str, dict[str, float | int]]]:
    """Construit Joueurs_Par_Match et Gardiens_Par_Match avec None strict si absent."""
    p_rows: list[PlayerMatchRow] = []
    gk_rows: list[GoalkeeperMatchRow] = []
    t_tot: dict[str, dict[str, float | int]] = {
        "home": {"xg": 0.0, "npxg": 0.0, "aw": 0, "al": 0},
        "away": {"xg": 0.0, "npxg": 0.0, "aw": 0, "al": 0},
    }
    for side, eq_name in (("home", home_team), ("away", away_team)):
        for entry in lineups.get(side, {}).get("players", []):
            p_info, st = entry.get("player", {}), entry.get("statistics", {})
            if not st:
                continue
            p_name = str(p_info.get("name", "Unknown"))
            raw_pos = str(entry.get("position", p_info.get("position", "M")))
            status = "Banc" if entry.get("substitute", False) else "Titulaire"
            mins = int(st.get("minutesPlayed", 0) or 0)
            sh_d = p_shots[p_name]
            xg_v = round(float(st.get("expectedGoals", sh_d["xg"]) or 0.0), 3)
            npxg_v = round(float(sh_d["npxg"]) if p_name in p_shots else xg_v, 3)
            xgot_r = st.get("expectedGoalsOnTarget")
            xgot_v = round(float(xgot_r), 3) if xgot_r is not None else round(sh_d["xgot"], 3)
            xa_r = st.get("expectedAssists")
            xa_v = round(float(xa_r), 3) if xa_r is not None else None
            prgc_r = st.get("progressiveBallCarriesCount")
            prgc_v = int(prgc_r) if prgc_r is not None else None

            aw, al = int(st.get("aerialWon", 0) or 0), int(st.get("aerialLost", 0) or 0)
            t_tot[side]["xg"] = float(t_tot[side]["xg"]) + xg_v
            t_tot[side]["npxg"] = float(t_tot[side]["npxg"]) + npxg_v
            t_tot[side]["aw"] = int(t_tot[side]["aw"]) + aw
            t_tot[side]["al"] = int(t_tot[side]["al"]) + al
            tkl_int = int(st.get("totalTackle", 0) or 0) + int(st.get("interceptionWon", 0) or 0)
            p_rows.append(
                PlayerMatchRow(
                    match_id,
                    date_utc,
                    comp_name,
                    eq_name,
                    p_name,
                    status,
                    mins,
                    SOFA_POS_MAP.get(raw_pos, raw_pos),
                    xg_v,
                    npxg_v,
                    xgot_v,
                    int(st.get("goals", 0) or 0),
                    xa_v,
                    None,
                    int(st.get("goalAssist", 0) or 0),
                    int(st.get("keyPass", 0) or 0),
                    None,
                    None,
                    None,
                    None,
                    prgc_v,
                    None,
                    None,
                    tkl_int,
                    int(st.get("ballRecovery", 0) or 0),
                    safe_ratio_pct(aw, aw + al),
                    int(st.get("fouls", 0) or 0),
                    int(st.get("wasFouled", 0) or 0),
                    player_cards[p_name]["yellow"],
                    player_cards[p_name]["red"],
                )
            )
            if raw_pos == "G":
                cl = int(st.get("goodHighClaim", 0) or 0) + int(st.get("punches", 0) or 0)
                mc = int(st.get("crossNotClaimed", 0) or 0)
                gp = st.get("goalsPrevented", st.get("keeperSaveValue"))
                gk_rows.append(
                    GoalkeeperMatchRow(
                        match_id,
                        date_utc,
                        eq_name,
                        p_name,
                        mins,
                        round(float(gp), 3) if gp is not None else None,
                        safe_ratio_pct(cl, cl + mc),
                        int(st.get("totalKeeperSweeper", 0) or 0),
                    )
                )
    return p_rows, gk_rows, t_tot


def parse_sofascore_bundle(
    bundle: dict[str, Any], ranks: dict[str, int] | None = None
) -> tuple[
    list[TeamMatchRow], list[PlayerMatchRow], list[GoalkeeperMatchRow], list[CorridorMatchRow]
]:
    """Convertit un bundle Sofascore complet en lignes typées pour les onglets 1 à 4."""
    ev = bundle.get("event", {})
    match_id, date_utc = str(ev.get("id", "unknown")), extract_match_utc_string(ev)
    ut_name = ev.get("tournament", {}).get("uniqueTournament", {}).get("name")
    comp_name = str(ut_name or ev.get("tournament", {}).get("name", "Competition"))
    home_team = str(ev.get("homeTeam", {}).get("name", "Home"))
    away_team = str(ev.get("awayTeam", {}).get("name", "Away"))
    prov = f"Sofascore REST API ({bundle.get('source_url', '')})"

    t_st = {
        str(it.get("key", "")): (str(it.get("home", "")), str(it.get("away", "")))
        for per in bundle.get("statistics", {}).get("statistics", [])
        if per.get("period") == "ALL"
        for grp in per.get("groups", [])
        for it in grp.get("statisticsItems", [])
    }
    inc_sum, p_cards = _extract_incidents_summary(bundle.get("incidents", {}).get("incidents", []))
    p_shots, corr_shots = _extract_shotmap_agg(bundle.get("shotmap", {}).get("shotmap", []))
    p_rows, gk_rows, t_tot = _parse_sofascore_players(
        match_id,
        date_utc,
        comp_name,
        home_team,
        away_team,
        bundle.get("lineups", {}),
        p_shots,
        p_cards,
    )
    hs, as_ = ev.get("homeScore", {}), ev.get("awayScore", {})
    ft_h = _parse_leading_int(t_st.get("finalThirdPhaseStatistic", ("0", "0"))[0])
    ft_a = _parse_leading_int(t_st.get("finalThirdPhaseStatistic", ("0", "0"))[1])
    xg_st = t_st.get("expectedGoals", ("", ""))
    t_rows, c_rows = [], []

    sides = (
        ("home", home_team, away_team, "Domicile", hs, as_, ft_h, 0),
        ("away", away_team, home_team, "Extérieur", as_, hs, ft_a, 1),
    )
    for side, eq, opp, dom_ext, sc_f, sc_a, ft_p, idx in sides:
        gf, ga = sc_f.get("display"), sc_a.get("display")
        ght, gaht = sc_f.get("period1"), sc_a.get("period1")
        opp_s = "away" if side == "home" else "home"
        has_sc = gf is not None and ga is not None
        pts = (3.0 if gf > ga else (1.0 if gf == ga else 0.0)) if has_sc else None
        xg_v = float(xg_st[idx]) if xg_st[idx] else round(float(t_tot[side]["xg"]), 2)
        xga_v = float(xg_st[1 - idx]) if xg_st[1 - idx] else round(float(t_tot[opp_s]["xg"]), 2)
        aw, al = int(t_tot[side]["aw"]), int(t_tot[side]["al"])
        inc_s = inc_sum[side]
        t_rows.append(
            TeamMatchRow(
                match_id,
                date_utc,
                comp_name,
                eq,
                dom_ext,
                opp,
                (ranks or {}).get(opp),
                f"{ght}-{gaht}" if (ght is not None and gaht is not None) else None,
                f"{gf}-{ga}" if has_sc else None,
                pts,
                inc_s["open"],
                inc_s["cpa"],
                inc_s["pen"],
                inc_s["red"],
                xg_v,
                xga_v,
                round(float(t_tot[side]["npxg"]), 2),
                None,
                safe_ratio_pct(ft_p, ft_h + ft_a),
                None,
                None,
                None,
                None,
                safe_ratio_pct(aw, aw + al),
                prov,
            )
        )
        tot_sh = sum(corr_shots[side].values())
        for corr in ("Gauche", "Axe", "Droite"):
            c_rows.append(
                CorridorMatchRow(
                    match_id,
                    date_utc,
                    comp_name,
                    eq,
                    opp,
                    corr,
                    safe_ratio_pct(corr_shots[side][corr], tot_sh),
                    None,
                    None,
                    None,
                    None,
                )
            )
    return t_rows, p_rows, gk_rows, c_rows
