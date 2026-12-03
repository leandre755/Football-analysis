"""Calcul du classement par compétition et de l'impact Avec vs Sans joueur titulaire."""

from collections import defaultdict
from typing import Any

from .io_client import extract_match_utc_string, is_strictly_before
from .metrics_engine import safe_mean
from .models import CorridorMatchRow, ImpactAbsenceRow, PlayerMatchRow, TeamMatchRow


def compute_standings_ranks(
    schedule: list[dict[str, Any]], before_iso: str | None = None
) -> dict[str, dict[str, int | None]]:
    """Calcule le classement par compétition avant --before pour renseigner rang_adversaire."""
    comp_pts: dict[str, dict[str, tuple[int, int, int]]] = defaultdict(
        lambda: defaultdict(lambda: (0, 0, 0))
    )
    for m in schedule:
        if not is_strictly_before(extract_match_utc_string(m), before_iso):
            continue
        comp_raw = m.get("competition", {}).get("competition_name", "Competition")
        comp = str(m.get("_competition_label", comp_raw))
        h_name = str(m.get("home_team", {}).get("home_team_name", ""))
        a_name = str(m.get("away_team", {}).get("away_team_name", ""))
        hs, as_ = m.get("home_score"), m.get("away_score")
        if hs is None or as_ is None or not h_name or not a_name:
            continue
        h_pts = 3 if hs > as_ else (1 if hs == as_ else 0)
        a_pts = 3 if as_ > hs else (1 if hs == as_ else 0)
        p0, gd0, gf0 = comp_pts[comp][h_name]
        comp_pts[comp][h_name] = (p0 + h_pts, gd0 + (int(hs) - int(as_)), gf0 + int(hs))
        p1, gd1, gf1 = comp_pts[comp][a_name]
        comp_pts[comp][a_name] = (p1 + a_pts, gd1 + (int(as_) - int(hs)), gf1 + int(as_))

    return {
        comp: {
            t_n: idx
            for idx, (t_n, _) in enumerate(
                sorted(tbl.items(), key=lambda kv: (-kv[1][0], -kv[1][1], -kv[1][2], kv[0])),
                start=1,
            )
        }
        for comp, tbl in comp_pts.items()
    }


def _select_impact_candidates(
    t_matches: list[TeamMatchRow],
    eq_players: list[PlayerMatchRow],
    target_player: str | None,
) -> list[str]:
    """Sélectionne les joueurs cibles pour l'analyse Avec titulaire vs Sans (absent/banc)."""
    if target_player:
        tl = target_player.lower()
        matched = sorted({pr.joueur for pr in eq_players if tl in pr.joueur.lower()})
        return matched or [target_player]
    starters_count: dict[str, int] = defaultdict(int)
    for pr in eq_players:
        if pr.titulaire_ou_banc == "Titulaire":
            starters_count[pr.joueur] += 1
    cands = [
        j_n
        for j_n, s_c in sorted(starters_count.items(), key=lambda kv: (-kv[1], kv[0]))
        if 0 < s_c < len(t_matches)
    ]
    if not cands and starters_count:
        cands = [max(starters_count.items(), key=lambda kv: kv[1])[0]]
    return cands[:6]


def compute_impact_rows(
    team_rows: list[TeamMatchRow],
    player_rows: list[PlayerMatchRow],
    corridor_rows: list[CorridorMatchRow],
    target_team: str | None = None,
    target_player: str | None = None,
) -> list[ImpactAbsenceRow]:
    """Compare Avec titulaire vs Sans lui en cloisonnant strictement par compétition."""
    impacts: list[ImpactAbsenceRow] = []
    by_comp_team: dict[tuple[str, str], list[TeamMatchRow]] = defaultdict(list)
    for tr in team_rows:
        if not target_team or target_team.lower() in tr.equipe.lower():
            by_comp_team[(tr.competition, tr.equipe)].append(tr)

    corr_map = {(cr.match_id, cr.equipe, cr.couloir): cr.xt_genere for cr in corridor_rows}
    for (comp, eq), t_matches in by_comp_team.items():
        if len(t_matches) < 2 and not target_player:
            continue
        m_ids = {m.match_id for m in t_matches}
        eq_players = [pr for pr in player_rows if pr.equipe == eq and pr.match_id in m_ids]
        for cand in _select_impact_candidates(t_matches, eq_players, target_player):
            st_ids = {
                pr.match_id
                for pr in eq_players
                if pr.joueur == cand and pr.titulaire_ou_banc == "Titulaire"
            }
            with_m = [m for m in t_matches if m.match_id in st_ids]
            without_m = [m for m in t_matches if m.match_id not in st_ids]
            groups = (("Avec (Titulaire)", with_m), ("Sans (Absent ou Banc)", without_m))
            for label, subset in groups:
                impacts.append(
                    ImpactAbsenceRow(
                        competition=comp,
                        equipe=eq,
                        joueur_cible=cand,
                        condition=label,
                        nb_matchs=len(subset),
                        points_par_match=safe_mean([m.points_match for m in subset], 2),
                        npxg=safe_mean([m.npxg for m in subset], 2),
                        xga=safe_mean([m.xga for m in subset], 2),
                        xt_gauche=safe_mean(
                            [corr_map.get((m.match_id, eq, "Gauche")) for m in subset], 3
                        ),
                        xt_axe=safe_mean(
                            [corr_map.get((m.match_id, eq, "Axe")) for m in subset], 3
                        ),
                        xt_droite=safe_mean(
                            [corr_map.get((m.match_id, eq, "Droite")) for m in subset], 3
                        ),
                        sca=safe_mean([m.sca for m in subset], 1),
                        field_tilt_pct=safe_mean([m.field_tilt_pct for m in subset], 1),
                        ppda=safe_mean([m.ppda for m in subset], 2),
                    )
                )
    return impacts
