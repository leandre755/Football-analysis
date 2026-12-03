"""Initialisation des effectifs et construction des lignes typées (<60 lignes/fonction)."""

from typing import Any

from .metrics_engine import resolve_exact_position, safe_ratio_pct
from .models import CorridorMatchRow, GoalkeeperMatchRow, PlayerMatchRow, TeamMatchRow


def init_player_dict(p_name: str, t_name: str, pos_exact: str, status: str) -> dict[str, Any]:
    """Initialise les compteurs d'un joueur pour un match."""
    return {
        "player": p_name,
        "team": t_name,
        "titulaire_ou_banc": status,
        "enter_min": 0 if status == "Titulaire" else None,
        "exit_min": None,
        "poste_exact": pos_exact,
        "is_gk": pos_exact == "gardien",
        "xg": 0.0,
        "npxg": 0.0,
        "psxg_xgot": 0.0,
        "buts": 0,
        "xa": 0.0,
        "xag": 0.0,
        "passes_decisives": 0,
        "key_passes": 0,
        "sca": 0,
        "gca": 0,
        "xt": 0.0,
        "passes_progressives": 0,
        "courses_progressives": 0,
        "xg_chain": 0.0,
        "xg_buildup": 0.0,
        "tacles_interceptions": 0,
        "recuperations": 0,
        "aerial_won": 0,
        "aerial_lost": 0,
        "fautes_commises": 0,
        "fautes_subies": 0,
        "cartons_jaunes": 0,
        "cartons_rouges": 0,
        "psxg_faced": 0.0,
        "goals_conceded": 0,
        "crosses_stopped": 0,
        "opa": 0,
    }


def setup_rosters(
    play_events: list[dict[str, Any]],
) -> tuple[str, str, dict[str, dict[str, Any]], int]:
    """Identifie (home_team, away_team, players_dict, max_minute)."""
    teams: list[str] = []
    formations: dict[str, Any] = {}
    players: dict[str, dict[str, Any]] = {}
    max_min = 90
    for e in play_events:
        max_min = max(max_min, int(e.get("minute", 0)))
        t_name = e.get("team", {}).get("name", "")
        if t_name and t_name not in teams and len(teams) < 2:
            teams.append(t_name)
        ev_type = e.get("type", {}).get("name", "")
        if ev_type == "Starting XI":
            fmt = e.get("tactics", {}).get("formation")
            formations[t_name] = fmt
            for item in e.get("tactics", {}).get("lineup", []):
                p_name = item.get("player", {}).get("name", "")
                pos_ex = resolve_exact_position(item.get("position", {}).get("name", ""), fmt)
                players[p_name] = init_player_dict(p_name, t_name, pos_ex, "Titulaire")
        elif ev_type == "Substitution":
            p_off = e.get("player", {}).get("name", "")
            p_on = e.get("substitution", {}).get("replacement", {}).get("name", "")
            if p_off in players:
                players[p_off]["exit_min"] = int(e.get("minute", 0))
            if p_on and p_on not in players:
                pos_ex = resolve_exact_position(
                    e.get("position", {}).get("name", ""), formations.get(t_name)
                )
                players[p_on] = init_player_dict(p_on, t_name, pos_ex, "Banc")
                players[p_on]["enter_min"] = int(e.get("minute", 0))
    h_t, a_t = (teams[0] if teams else "Home"), (teams[1] if len(teams) > 1 else "Away")
    return h_t, a_t, players, max_min


def _build_player_and_gk_rows(
    match_id: str,
    date_utc: str,
    competition: str,
    home_team: str,
    away_team: str,
    players: dict[str, dict[str, Any]],
    t_cnt: dict[str, dict[str, Any]],
    max_min: int,
) -> tuple[list[PlayerMatchRow], list[GoalkeeperMatchRow]]:
    """Construit les lignes Joueurs_Par_Match et Gardiens_Par_Match."""
    p_rows: list[PlayerMatchRow] = []
    gk_rows: list[GoalkeeperMatchRow] = []
    for p_name, pd in sorted(players.items(), key=lambda item: (item[1]["team"], -item[1]["xg"])):
        e_in, e_out = pd["enter_min"], (pd["exit_min"] if pd["exit_min"] is not None else max_min)
        mins = max(1, e_out - e_in) if e_in is not None else 0
        aer_pct = safe_ratio_pct(pd["aerial_won"], pd["aerial_won"] + pd["aerial_lost"])
        p_rows.append(
            PlayerMatchRow(
                match_id=match_id,
                date_utc=date_utc,
                competition=competition,
                equipe=pd["team"],
                joueur=p_name,
                titulaire_ou_banc=pd["titulaire_ou_banc"],
                minutes=mins,
                poste_exact=pd["poste_exact"],
                xg=round(pd["xg"], 3),
                npxg=round(pd["npxg"], 3),
                psxg_xgot=round(pd["psxg_xgot"], 3),
                buts=pd["buts"],
                xa=round(pd["xa"], 3),
                xag=round(pd["xag"], 3),
                passes_decisives=pd["passes_decisives"],
                key_passes=pd["key_passes"],
                sca=pd["sca"],
                gca=pd["gca"],
                xt=round(pd["xt"], 3),
                passes_progressives=pd["passes_progressives"],
                courses_progressives=pd["courses_progressives"],
                xg_chain=round(pd["xg_chain"], 3),
                xg_buildup=round(pd["xg_buildup"], 3),
                tacles_interceptions=pd["tacles_interceptions"],
                recuperations=pd["recuperations"],
                duels_aeriens_pct=aer_pct,
                fautes_commises=pd["fautes_commises"],
                fautes_subies=pd["fautes_subies"],
                cartons_jaunes=pd["cartons_jaunes"],
                cartons_rouges=pd["cartons_rouges"],
            )
        )
        if pd["is_gk"]:
            opp = away_team if pd["team"] == home_team else home_team
            gk_rows.append(
                GoalkeeperMatchRow(
                    match_id=match_id,
                    date_utc=date_utc,
                    equipe=pd["team"],
                    gardien=p_name,
                    minutes=mins,
                    psxg_plus_minus=round(pd["psxg_faced"] - pd["goals_conceded"], 3),
                    crosses_stopped_pct=safe_ratio_pct(
                        pd["crosses_stopped"], t_cnt[opp]["crosses_box"]
                    ),
                    opa=pd["opa"],
                )
            )
    return p_rows, gk_rows


def _build_team_and_corridor_rows(
    match_id: str,
    date_utc: str,
    competition: str,
    provenance: str,
    home_team: str,
    away_team: str,
    players: dict[str, dict[str, Any]],
    t_cnt: dict[str, dict[str, Any]],
    ranks: dict[str, int | None] | None,
) -> tuple[list[TeamMatchRow], list[CorridorMatchRow]]:
    """Construit les lignes Matchs_Equipe et Couloirs_Match."""
    t_rows: list[TeamMatchRow] = []
    c_rows: list[CorridorMatchRow] = []
    tot_ft = t_cnt[home_team]["ft_passes"] + t_cnt[away_team]["ft_passes"]
    sides = ((home_team, away_team, "Domicile"), (away_team, home_team, "Extérieur"))
    for t_name, opp_name, side_label in sides:
        tp = [pd for pd in players.values() if pd["team"] == t_name]
        op = [pd for pd in players.values() if pd["team"] == opp_name]
        g_for, g_ag = t_cnt[t_name]["goals_ft"], t_cnt[opp_name]["goals_ft"]
        pts = 3.0 if g_for > g_ag else (1.0 if g_for == g_ag else 0.0)
        def_act = t_cnt[t_name]["def_act_60"]
        ppda_v = round(t_cnt[opp_name]["att_passes_60"] / def_act, 2) if def_act > 0 else None
        t_rows.append(
            TeamMatchRow(
                match_id=match_id,
                date_utc=date_utc,
                competition=competition,
                equipe=t_name,
                domicile_exterieur=side_label,
                adversaire=opp_name,
                rang_adversaire=(ranks or {}).get(opp_name),
                score_mt=f"{t_cnt[t_name]['goals_ht']}-{t_cnt[opp_name]['goals_ht']}",
                score_fin=f"{g_for}-{g_ag}",
                points_match=pts,
                buts_jeu_courant=t_cnt[t_name]["open_play_g"],
                buts_cpa=t_cnt[t_name]["set_piece_g"],
                buts_penalty=t_cnt[t_name]["pen_g"],
                cartons_rouges=t_cnt[t_name]["red"],
                xg=round(sum(p["xg"] for p in tp), 2),
                xga=round(sum(p["xg"] for p in op), 2),
                npxg=round(sum(p["npxg"] for p in tp), 2),
                ppda=ppda_v,
                field_tilt_pct=safe_ratio_pct(t_cnt[t_name]["ft_passes"], tot_ft),
                xt=round(sum(p["xt"] for p in tp), 2),
                passes_progressives=sum(p["passes_progressives"] for p in tp),
                sca=sum(p["sca"] for p in tp),
                gca=sum(p["gca"] for p in tp),
                duels_aeriens_pct=safe_ratio_pct(
                    sum(p["aerial_won"] for p in tp),
                    sum(p["aerial_won"] + p["aerial_lost"] for p in tp),
                ),
                provenance=provenance,
            )
        )
        tot_att = sum(t_cnt[t_name]["corridor_att"].values())
        for corr in ("Gauche", "Axe", "Droite"):
            opp_c = "Droite" if corr == "Gauche" else ("Gauche" if corr == "Droite" else "Axe")
            c_rows.append(
                CorridorMatchRow(
                    match_id=match_id,
                    date_utc=date_utc,
                    competition=competition,
                    equipe=t_name,
                    adversaire=opp_name,
                    couloir=corr,
                    pct_attaques=safe_ratio_pct(t_cnt[t_name]["corridor_att"][corr], tot_att),
                    xt_genere=round(t_cnt[t_name]["corridor_xt"][corr], 3),
                    xt_concede=round(t_cnt[opp_name]["corridor_xt"][opp_c], 3),
                    passes_progressives=t_cnt[t_name]["corridor_prgp"][corr],
                    centres=t_cnt[t_name]["corridor_cross"][corr],
                )
            )
    return t_rows, c_rows


def finalize_match_rows(
    match_id: str,
    date_utc: str,
    competition: str,
    provenance: str,
    home_team: str,
    away_team: str,
    players: dict[str, dict[str, Any]],
    t_cnt: dict[str, dict[str, Any]],
    max_min: int,
    ranks: dict[str, int | None] | None,
) -> tuple[
    list[TeamMatchRow], list[PlayerMatchRow], list[GoalkeeperMatchRow], list[CorridorMatchRow]
]:
    """Assemble et retourne les 4 listes typées pour un match."""
    p_rows, gk_rows = _build_player_and_gk_rows(
        match_id, date_utc, competition, home_team, away_team, players, t_cnt, max_min
    )
    t_rows, c_rows = _build_team_and_corridor_rows(
        match_id, date_utc, competition, provenance, home_team, away_team, players, t_cnt, ranks
    )
    return t_rows, p_rows, gk_rows, c_rows
