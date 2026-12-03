"""Pre-kickoff `1re` mi-temps tempo & `0 - 0` conjunction profiler (Branch A only).

Models the distinct causal physics of a first half (`0'` to `45+'` at `0 - 0` and `100 %` energy):
1. Recent 1st-half inflection (`M-4..M-1` goals & expected goals shrunk toward venue baseline).
2. `1'-30'` sprint vs `31'-45+'` late-wear split and `1er` goal tendency on the venue of the day.
3. Conjunction (`ET` gate) for `0 - 0` halftime locks: `0 - 0` rises above baseline only when BOTH
   teams lock early play; a single open starter pulls `0 - 0` down or keeps it neutral.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from football_analysis.collectors.sport.prematch_stats_extractor import MatchRecord

_BASELINE_HT_ZERO_RATE = 0.292


@dataclass(frozen=True)
class FirstHalfProfile:
    """Derived pre-kickoff `1re` mi-temps multipliers and plain-French regime labels."""

    home_h1_mult: float = 1.0
    away_h1_mult: float = 1.0
    zero_lock_mult: float = 1.0
    home_regime: str = "Équilibré"
    away_regime: str = "Équilibré"


def classify_team_h1_regime(recs: list[MatchRecord], is_home: bool) -> str:
    """Classify a team's `1re` mi-temps venue behavior into one of `5` plain-French regimes."""
    ven = [r for r in recs if r.is_home == is_home]
    if len(ven) < 3:
        return "Échantillon court"
    n = len(ven)
    z0_rate = sum(1 for r in ven if r.h1_gf == 0 and r.h1_ga == 0) / n
    rec3 = recs[-3:]
    rec3_z0 = sum(1 for r in rec3 if r.h1_gf == 0 and r.h1_ga == 0)
    gf_30 = sum(r.goals_15m[0][0] + r.goals_15m[1][0] for r in ven)
    ga_30 = sum(r.goals_15m[0][1] + r.goals_15m[1][1] for r in ven)
    gf_45 = sum(r.goals_15m[2][0] for r in ven)
    ga_tot = sum(r.h1_ga for r in ven)
    gf_tot = sum(r.h1_gf for r in ven)
    losses_ht = sum(1 for r in ven if r.h1_gf < r.h1_ga)

    if z0_rate >= 0.50 or (z0_rate >= 0.37 and rec3_z0 >= 2 and ga_30 <= 2):
        return "Verrou frais (0 - 0 fréquent)"
    if losses_ht >= max(3, round(0.55 * n)) or (ga_30 >= max(4, gf_30 + 3) and ga_tot >= n):
        return "Fragile d'entame (cède tôt)"
    if gf_30 >= max(4, round(0.65 * max(1, gf_tot))) and gf_30 > ga_30:
        return "Sprinter d'entame (1'-30')"
    if gf_45 >= max(3, round(0.55 * max(1, gf_tot))) and gf_45 > gf_30:
        return "Usure avant la pause (31'-45+')"
    return "Équilibré"


def _recent_vs_venue_h1(all_r: list[MatchRecord], ven_r: list[MatchRecord], gf_side: bool) -> float:
    if len(all_r) < 3 or len(ven_r) < 3:
        return 1.0
    rec4 = all_r[-4:]
    base = sum((r.h1_gf if gf_side else r.h1_ga) for r in ven_r) / len(ven_r)
    rec = sum((r.h1_gf if gf_side else r.h1_ga) for r in rec4) / len(rec4)
    r_xg = [r.h1_xg_for if gf_side else r.h1_xg_against for r in rec4]
    r_xg_clean = [x for x in r_xg if x is not None]
    if r_xg_clean:
        rec = 0.55 * rec + 0.45 * (sum(r_xg_clean) / len(r_xg_clean))
    if base <= 0.12:
        return min(1.25, max(0.80, 1.0 + 0.45 * (rec - base)))
    shrunk = (len(rec4) * (rec / base) + 5.0 * 1.0) / (len(rec4) + 5.0)
    return min(1.25, max(0.75, shrunk))


def _opening_30_edge(ven_r: list[MatchRecord], gf_side: bool) -> float:
    if len(ven_r) < 4:
        return 1.0
    g30 = sum(
        (r.goals_15m[0][0] + r.goals_15m[1][0])
        if gf_side
        else (r.goals_15m[0][1] + r.goals_15m[1][1])
        for r in ven_r
    )
    gtot = sum((r.h1_gf if gf_side else r.h1_ga) for r in ven_r)
    if gtot == 0:
        return 0.90
    return min(1.10, max(0.92, 0.96 + 0.10 * (g30 / gtot)))


def derive_first_half_profile(
    home_recs: list[MatchRecord],
    away_recs: list[MatchRecord],
) -> FirstHalfProfile:
    """Derive bounded `1re` MT multipliers & `AND`-gate `0 - 0` lock strictly `< kickoff`."""
    h_ven_raw = [r for r in home_recs if r.is_home]
    a_ven_raw = [r for r in away_recs if not r.is_home]
    if len(home_recs) < 4 or len(away_recs) < 4 or len(h_ven_raw) < 3 or len(a_ven_raw) < 3:
        return FirstHalfProfile(
            home_regime=classify_team_h1_regime(home_recs, True),
            away_regime=classify_team_h1_regime(away_recs, False),
        )
    h_ven = h_ven_raw
    a_ven = a_ven_raw

    h_att = 0.70 * _recent_vs_venue_h1(home_recs, h_ven, True) + 0.30 * _opening_30_edge(
        h_ven, True
    )
    a_def = _recent_vs_venue_h1(away_recs, a_ven, False)
    a_att = 0.70 * _recent_vs_venue_h1(away_recs, a_ven, True) + 0.30 * _opening_30_edge(
        a_ven, True
    )
    h_def = _recent_vs_venue_h1(home_recs, h_ven, False)

    h_mult = round(min(1.28, max(0.74, 0.55 * h_att + 0.45 * a_def)), 3)
    a_mult = round(min(1.28, max(0.74, 0.55 * a_att + 0.45 * h_def)), 3)

    z_h = sum(1 for r in h_ven if r.h1_gf == 0 and r.h1_ga == 0) / len(h_ven)
    z_a = sum(1 for r in a_ven if r.h1_gf == 0 and r.h1_ga == 0) / len(a_ven)
    rz_h = sum(1 for r in home_recs[-3:] if r.h1_gf == 0 and r.h1_ga == 0) / len(home_recs[-3:])
    rz_a = sum(1 for r in away_recs[-3:] if r.h1_gf == 0 and r.h1_ga == 0) / len(away_recs[-3:])
    eff_z_h = 0.70 * z_h + 0.30 * rz_h
    eff_z_a = 0.70 * z_a + 0.30 * rz_a

    # Strict AND-gate: >1.0 only when BOTH venue rates AND effective rates >= baseline.
    if (
        z_h >= _BASELINE_HT_ZERO_RATE
        and z_a >= _BASELINE_HT_ZERO_RATE
        and eff_z_h >= _BASELINE_HT_ZERO_RATE
        and eff_z_a >= _BASELINE_HT_ZERO_RATE
    ):
        joint_z = min(eff_z_h, eff_z_a)
    else:
        joint_z = min(
            _BASELINE_HT_ZERO_RATE,
            0.65 * min(eff_z_h, eff_z_a) + 0.35 * max(eff_z_h, eff_z_a),
        )
    z_mult = round(min(1.26, max(0.76, (6.0 * (joint_z / _BASELINE_HT_ZERO_RATE) + 4.0) / 10.0)), 3)

    return FirstHalfProfile(
        home_h1_mult=h_mult,
        away_h1_mult=a_mult,
        zero_lock_mult=z_mult,
        home_regime=classify_team_h1_regime(home_recs, True),
        away_regime=classify_team_h1_regime(away_recs, False),
    )


def infer_h1_first_goal(rec: MatchRecord) -> int:
    """Return `+1` if team scored first in `1re` MT, `-1` if conceded first, `0` if `0 - 0`."""
    if rec.h1_first_goal != 0:
        return rec.h1_first_goal
    if rec.h1_gf == 0 and rec.h1_ga == 0:
        return 0
    if rec.h1_gf > 0 and rec.h1_ga == 0:
        return 1
    if rec.h1_ga > 0 and rec.h1_gf == 0:
        return -1
    for b in range(3):
        gf_b, ga_b = rec.goals_15m[b]
        if gf_b != ga_b:
            return 1 if gf_b > ga_b else -1
    return 1 if rec.h1_gf >= rec.h1_ga else -1


def extract_first_half_facts(
    team_name: str,
    recs: list[MatchRecord],
    venue_is_home: bool,
) -> list[dict[str, str]]:
    """Surface actionable `1re` MT causal facts (locks, early sprints, fragility) in French."""
    if len(recs) < 4:
        return []
    facts: list[dict[str, str]] = []
    v_recs = [r for r in recs if r.is_home == venue_is_home]
    v_lbl = "Dom." if venue_is_home else "Ext."

    st_z0 = 0
    for r in reversed(recs):
        if r.h1_gf == 0 and r.h1_ga == 0:
            st_z0 += 1
        else:
            break
    if st_z0 >= 3:
        facts.append(
            {
                "team": team_name,
                "num": str(st_z0),
                "fact": "1res mi-temps consécutives fermées à 0 - 0 à la pause",
                "why": (
                    "Pourquoi : entames prudentes récentes ; vérifier à H-1 si l'adversaire "
                    "aligne ses finisseurs dès le coup d'envoi."
                ),
            }
        )

    st_w1 = 0
    for r in reversed(recs):
        if r.h1_gf > r.h1_ga:
            st_w1 += 1
        else:
            break
    if st_w1 >= 3:
        facts.append(
            {
                "team": team_name,
                "num": str(st_w1),
                "fact": "1res mi-temps consécutives menées à la pause",
                "why": (
                    "Pourquoi : démarrage tranchant récent ; ne se prolonge que si les "
                    "titulaires offensifs débutent bien à H-1."
                ),
            }
        )

    if len(v_recs) >= 5:
        nv = len(v_recs)
        w1 = sum(1 for r in v_recs if r.h1_gf > r.h1_ga)
        d1 = sum(1 for r in v_recs if r.h1_gf == r.h1_ga)
        l1 = nv - w1 - d1
        z0 = sum(1 for r in v_recs if r.h1_gf == 0 and r.h1_ga == 0)
        fg_f = sum(1 for r in v_recs if infer_h1_first_goal(r) == 1)
        fg_a = sum(1 for r in v_recs if infer_h1_first_goal(r) == -1)
        m1 = sum(r.h1_gf for r in v_recs)
        e1 = sum(r.h1_ga for r in v_recs)
        gf30 = sum(r.goals_15m[0][0] + r.goals_15m[1][0] for r in v_recs)
        ga30 = sum(r.goals_15m[0][1] + r.goals_15m[1][1] for r in v_recs)
        gf45 = sum(r.goals_15m[2][0] for r in v_recs)
        ga45 = sum(r.goals_15m[2][1] for r in v_recs)

        if z0 / nv >= 0.55:
            facts.append(
                {
                    "team": f"{team_name} ({v_lbl})",
                    "num": f"{z0}/{nv}",
                    "fact": f"1res mi-temps ({v_lbl.lower()}) fermées à 0 - 0 à la pause",
                    "why": (
                        "Pourquoi : bloc compact à 100 % d'énergie ; un 0 - 0 exige que "
                        "l'adversaire ne casse pas non plus tôt (porte ET)."
                    ),
                }
            )
        if l1 >= max(4, round(0.62 * nv)):
            facts.append(
                {
                    "team": f"{team_name} ({v_lbl})",
                    "num": f"{fg_f}:{fg_a}",
                    "fact": f"au 1er but en 1re MT ({v_lbl.lower()}, pause {w1}-{d1}-{l1})",
                    "why": (
                        "Pourquoi : cède souvent l'ouverture tôt ; interdiction du nul de "
                        "confort à la pause face à un onze complet."
                    ),
                }
            )
        elif w1 == 0 and m1 <= 1:
            facts.append(
                {
                    "team": f"{team_name} ({v_lbl})",
                    "num": f"{nv}/{nv}",
                    "fact": (
                        f"1res MT ({v_lbl.lower()}) sans mener à la pause "
                        f"({w1}-{d1}-{l1}, {m1}M:{e1}E)"
                    ),
                    "why": (
                        "Pourquoi : entame inoffensive sur ce terrain ; un nul à la pause "
                        "repose uniquement sur un 0 - 0, jamais sur un 1 - 1."
                    ),
                }
            )
        if (gf30 >= 5 or ga30 >= 5) and abs(gf30 - ga30) >= 4:
            facts.append(
                {
                    "team": f"{team_name} ({v_lbl})",
                    "num": f"{gf30}:{ga30}",
                    "fact": (
                        f"buts dans les 30 premières min ({v_lbl.lower()}, 31-45+ : {gf45}:{ga45})"
                    ),
                    "why": (
                        "Pourquoi : écart franc dès les 30 premières minutes avant tout "
                        "ajustement tactique possible."
                    ),
                }
            )
    return facts
