"""Aggregators & plain-French causal facts for `1re`/`2e` MT, `15`-min bands, HT state & bench.

Summarizes the `3` operational pillars requested for pre-match sheets & PNG tables:
1. True chances & shots split `1re` vs `2e` MT and across all `6` × `15`-minute bands.
2. Second-half behavior conditioned on exact halftime state (`Mène`, `0 - 0`, `Nul 1-1+`, `Mené`).
3. Lineup-to-bench shift (`1er` tactical sub minute, halftime subs `45e`, bench goals `M:E`).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from football_analysis.collectors.sport.corner_distribution import extract_corner_facts
from football_analysis.collectors.sport.first_half_profile import (
    extract_first_half_facts,
    infer_h1_first_goal,
)

if TYPE_CHECKING:
    from football_analysis.collectors.sport.prematch_stats_extractor import MatchRecord


def _fmt_pair_avg(vf: list[float | int], va: list[float | int], decimals: int = 2) -> str:
    if not vf or not va:
        return "null"
    fmt = f"{{:.{decimals}f}}"
    return f"{fmt.format(sum(vf) / len(vf))}:{fmt.format(sum(va) / len(va))}"


def _state_line(sub: list[MatchRecord]) -> str:
    if not sub:
        return "0 m."
    w2 = sum(1 for r in sub if r.h2_gf > r.h2_ga)
    d2 = sum(1 for r in sub if r.h2_gf == r.h2_ga)
    l2 = len(sub) - w2 - d2
    gf2 = sum(r.h2_gf for r in sub)
    ga2 = sum(r.h2_ga for r in sub)
    return f"{len(sub)}m ({w2}-{d2}-{l2} | {gf2}:{ga2})"


def _cor_state_line(sub: list[MatchRecord]) -> str:
    valid = [r for r in sub if r.h2_cor_for is not None and r.h2_cor_against is not None]
    if not valid:
        return "0 m."
    cf2 = sum(int(r.h2_cor_for or 0) for r in valid) / len(valid)
    ca2 = sum(int(r.h2_cor_against or 0) for r in valid) / len(valid)
    return f"{len(valid)}m ({cf2:.1f}:{ca2:.1f})"


def _goals_3bands(recs: list[MatchRecord], start_idx: int) -> str:
    parts: list[str] = []
    for b in range(start_idx, start_idx + 3):
        gf = sum(r.goals_15m[b][0] for r in recs)
        ga = sum(r.goals_15m[b][1] for r in recs)
        parts.append(f"{gf}:{ga}")
    return " | ".join(parts)


def _shots_only_3bands(recs: list[MatchRecord], start_idx: int) -> str:
    with_sm = [r for r in recs if r.shots_15m is not None]
    if not with_sm:
        return "null"
    n = len(with_sm)
    return " / ".join(
        f"{sum(r.shots_15m[b][0] for r in with_sm if r.shots_15m is not None) / n:.1f}"
        for b in range(start_idx, start_idx + 3)
    )


def _chances_only_3bands(recs: list[MatchRecord], start_idx: int) -> str:
    with_sm = [r for r in recs if r.chances_15m is not None]
    if not with_sm:
        return "null"
    n = len(with_sm)
    return " / ".join(
        f"{sum(r.chances_15m[b][0] for r in with_sm if r.chances_15m is not None) / n:.1f}"
        for b in range(start_idx, start_idx + 3)
    )


def summarize_halftime_dynamics(recs: list[MatchRecord]) -> dict[str, str]:
    """Compute display cells for `_STATS_ROWS` covering `1re`/`2e` MT, `15`-min bands & HT state."""
    if not recs:
        return {}
    h1_xgf = [r.h1_xg_for for r in recs if r.h1_xg_for is not None]
    h1_xga = [r.h1_xg_against for r in recs if r.h1_xg_against is not None]
    h2_xgf = [r.h2_xg_for for r in recs if r.h2_xg_for is not None]
    h2_xga = [r.h2_xg_against for r in recs if r.h2_xg_against is not None]
    h1_bcf = [r.h1_bc_for for r in recs if r.h1_bc_for is not None]
    h1_bca = [r.h1_bc_against for r in recs if r.h1_bc_against is not None]
    h2_bcf = [r.h2_bc_for for r in recs if r.h2_bc_for is not None]
    h2_bca = [r.h2_bc_against for r in recs if r.h2_bc_against is not None]
    h1_shf = [r.h1_shots_for for r in recs if r.h1_shots_for is not None]
    h2_shf = [r.h2_shots_for for r in recs if r.h2_shots_for is not None]
    h1_sha = [r.h1_shots_against for r in recs if r.h1_shots_against is not None]
    h2_sha = [r.h2_shots_against for r in recs if r.h2_shots_against is not None]
    h1_sot = [r.h1_sot_for for r in recs if r.h1_sot_for is not None]
    h2_sot = [r.h2_sot_for for r in recs if r.h2_sot_for is not None]
    h1_sota = [r.h1_sot_against for r in recs if r.h1_sot_against is not None]
    h2_sota = [r.h2_sot_against for r in recs if r.h2_sot_against is not None]
    h1_cf = [r.h1_cor_for for r in recs if r.h1_cor_for is not None]
    h2_cf = [r.h2_cor_for for r in recs if r.h2_cor_for is not None]
    h1_ca = [r.h1_cor_against for r in recs if r.h1_cor_against is not None]
    h2_ca = [r.h2_cor_against for r in recs if r.h2_cor_against is not None]

    shots_split = (
        f"{sum(h1_shf) / len(h1_shf):.1f}({sum(h1_sot) / len(h1_sot):.1f}) | "
        f"{sum(h2_shf) / len(h2_shf):.1f}({sum(h2_sot) / len(h2_sot):.1f})"
        if h1_shf and h2_shf and h1_sot and h2_sot
        else "null"
    )
    shots_ag_split = (
        f"{sum(h1_sha) / len(h1_sha):.1f}({sum(h1_sota) / len(h1_sota):.1f}) | "
        f"{sum(h2_sha) / len(h2_sha):.1f}({sum(h2_sota) / len(h2_sota):.1f})"
        if h1_sha and h2_sha and h1_sota and h2_sota
        else "null"
    )
    cor_split = (
        f"{sum(h1_cf) / len(h1_cf):.1f} / {sum(h2_cf) / len(h2_cf):.1f}"
        if h1_cf and h2_cf
        else "null"
    )
    cor_ag_split = (
        f"{sum(h1_ca) / len(h1_ca):.1f} / {sum(h2_ca) / len(h2_ca):.1f}"
        if h1_ca and h2_ca
        else "null"
    )

    lead_ht = [r for r in recs if r.h1_gf > r.h1_ga]
    zero_ht = [r for r in recs if r.h1_gf == 0 and r.h1_ga == 0]
    sdraw_ht = [r for r in recs if r.h1_gf == r.h1_ga and r.h1_gf > 0]
    trail_ht = [r for r in recs if r.h1_gf < r.h1_ga]
    n_tot = len(recs)
    d1_tot = len(zero_ht) + len(sdraw_ht)
    fg_for = sum(1 for r in recs if infer_h1_first_goal(r) == 1)
    fg_ag = sum(1 for r in recs if infer_h1_first_goal(r) == -1)
    last3_str = " | ".join(f"{r.h1_gf}-{r.h1_ga}" for r in recs[-3:])

    sub_mins = [r.first_tactical_sub_min for r in recs if r.first_tactical_sub_min is not None]
    sub_str = f"{round(sum(sub_mins) / len(sub_mins))}e" if sub_mins else "—"
    ht_s = sum(1 for r in recs if r.halftime_subs > 0)
    bg_f = sum(r.bench_gf for r in recs)
    bg_a = sum(r.bench_ga for r in recs)

    return {
        "h1_wdl": f"{len(lead_ht)} - {d1_tot} - {len(trail_ht)}",
        "h1_0_0": f"{len(zero_ht)}/{n_tot} ({round(100 * len(zero_ht) / n_tot)} %)",
        "h1_first_goal": f"{fg_for} : {fg_ag}",
        "h1_last3": last3_str,
        "h1_h2_shots": shots_split,
        "h1_h2_shots_ag": shots_ag_split,
        "h1_h2_xg": f"{_fmt_pair_avg(h1_xgf, h1_xga, 2)} | {_fmt_pair_avg(h2_xgf, h2_xga, 2)}",
        "h1_h2_bc": f"{_fmt_pair_avg(h1_bcf, h1_bca, 1)} | {_fmt_pair_avg(h2_bcf, h2_bca, 1)}",
        "h1_h2_cor": cor_split,
        "h1_h2_cor_ag": cor_ag_split,
        "shots_15m_h1": _shots_only_3bands(recs, 0),
        "chances_15m_h1": _chances_only_3bands(recs, 0),
        "shots_15m_h2": _shots_only_3bands(recs, 3),
        "chances_15m_h2": _chances_only_3bands(recs, 3),
        "goals_15m_h1": _goals_3bands(recs, 0),
        "goals_15m_h2": _goals_3bands(recs, 3),
        "h2_when_lead": _state_line(lead_ht),
        "h2_when_0_0": _state_line(zero_ht),
        "h2_when_sdraw": _state_line(sdraw_ht),
        "h2_when_trail": _state_line(trail_ht),
        "cor_2h_when_lead": _cor_state_line(lead_ht),
        "cor_2h_when_0_0": _cor_state_line(zero_ht),
        "cor_2h_when_trail": _cor_state_line(trail_ht),
        "bench_impact": f"{sub_str} ({ht_s} MT) | {bg_f}:{bg_a}",
    }


def extract_interhalf_facts(
    team_name: str,
    recs: list[MatchRecord],
    venue_is_home: bool,
) -> list[dict[str, str]]:
    """Surface actionable inter-half, `0 - 0` HT-state, `15`-min & bench facts in plain French."""
    if len(recs) < 4:
        return []
    facts: list[dict[str, str]] = []
    v_recs = [r for r in recs if r.is_home == venue_is_home]
    v_lbl = "Dom." if venue_is_home else "Ext."

    lead_all = [r for r in recs if r.h1_gf > r.h1_ga]
    if len(lead_all) >= 3:
        ga2 = sum(r.h2_ga for r in lead_all)
        gf2 = sum(r.h2_gf for r in lead_all)
        if ga2 == 0:
            facts.append(
                {
                    "team": team_name,
                    "num": f"{len(lead_all)}/{len(lead_all)}",
                    "fact": f"2es MT sans encaisser quand mène à la pause ({gf2}:{ga2})",
                    "why": (
                        "Pourquoi : bloc qui gère son avance après le repos "
                        "(éviter de forcer V/V en 1re/2e MT)."
                    ),
                }
            )
        elif sum(1 for r in lead_all if r.h2_ga > r.h2_gf) >= max(2, round(0.6 * len(lead_all))):
            facts.append(
                {
                    "team": team_name,
                    "num": f"{gf2}:{ga2}",
                    "fact": f"en 2e MT après avoir mené à la pause ({len(lead_all)} cas)",
                    "why": (
                        "Pourquoi : recul excessif une fois devant "
                        "(Piste 19 Profil 3 — vigilance sur la 2e MT)."
                    ),
                }
            )

    zero_all = [r for r in recs if r.h1_gf == 0 and r.h1_ga == 0]
    if len(zero_all) >= 3:
        w2 = sum(1 for r in zero_all if r.h2_gf > r.h2_ga)
        gf2, ga2 = sum(r.h2_gf for r in zero_all), sum(r.h2_ga for r in zero_all)
        if w2 >= max(2, round(0.6 * len(zero_all))):
            facts.append(
                {
                    "team": team_name,
                    "num": f"{w2}/{len(zero_all)}",
                    "fact": f"2es MT gagnées après un 0 - 0 à la pause ({gf2}:{ga2})",
                    "why": (
                        "Pourquoi : accélération après le repos et apport du banc "
                        "quand l'entame reste fermée à 0 - 0."
                    ),
                }
            )

    trail_all = [r for r in recs if r.h1_gf < r.h1_ga]
    if len(trail_all) >= 3:
        w2 = sum(1 for r in trail_all if r.h2_gf > r.h2_ga)
        gf2, ga2 = sum(r.h2_gf for r in trail_all), sum(r.h2_ga for r in trail_all)
        if w2 >= max(2, round(0.6 * len(trail_all))):
            facts.append(
                {
                    "team": team_name,
                    "num": f"{w2}/{len(trail_all)}",
                    "fact": f"2es MT gagnées après avoir été mené à la pause ({gf2}:{ga2})",
                    "why": (
                        "Pourquoi : réaction forte et poussée du banc quand mené "
                        "(Piste 19 Profil 2)."
                    ),
                }
            )

    bg_tot = sum(r.bench_gf for r in recs)
    if bg_tot >= 4:
        sub_mins = [r.first_tactical_sub_min for r in recs if r.first_tactical_sub_min is not None]
        s_avg = f"{round(sum(sub_mins) / len(sub_mins))}e" if sub_mins else "2e MT"
        facts.append(
            {
                "team": team_name,
                "num": str(bg_tot),
                "fact": f"buts inscrits par les remplaçants entrés en jeu (1er chgt moy. {s_avg})",
                "why": (
                    "Pourquoi : banc d'impact décisif après l'heure de jeu ; "
                    "vérifier qui démarre sur le banc à H-1."
                ),
            }
        )

    if len(v_recs) >= 4:
        g31 = sum(r.goals_15m[2][0] + r.goals_15m[2][1] for r in v_recs)
        h1_tot = sum(r.h1_gf + r.h1_ga for r in v_recs)
        if g31 >= 5 and h1_tot > 0 and g31 / h1_tot >= 0.65:
            m31 = sum(r.goals_15m[2][0] for r in v_recs)
            e31 = sum(r.goals_15m[2][1] for r in v_recs)
            facts.append(
                {
                    "team": f"{team_name} ({v_lbl})",
                    "num": f"{g31}/{h1_tot}",
                    "fact": f"buts de 1re MT concentrés entre 31e et pause ({m31}M : {e31}E)",
                    "why": (
                        "Pourquoi : bascule fréquente juste avant la pause "
                        "rendant le repère MT/Fin volatil."
                    ),
                }
            )
    facts.extend(extract_first_half_facts(team_name, recs, venue_is_home=venue_is_home))
    facts.extend(extract_corner_facts(team_name, recs, venue_is_home=venue_is_home))
    return facts
