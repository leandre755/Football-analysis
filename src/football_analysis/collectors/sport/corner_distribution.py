"""Corner distribution compass (`1re` MT, `2e` MT on HT score, `MT / Fin` & `1re / 2e MT`).

Strictly Branch A (pure sport analysis, zero odds, zero betting advice).
Models how corner production shifts between halves based on the halftime score state:
- Leading team (`+1`/`+2`) drops 2H corners (`2.59 -> 2.27` / `2.14` across 1,082 matches).
- Trailing team surges in 2nd-half corners (`2.41 -> 3.27` when `-1`).
- At `0 - 0` at halftime, both teams rise symmetrically (`2.39 -> 2.72`).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from football_analysis.collectors.sport.prematch_stats_extractor import MatchRecord
    from football_analysis.collectors.sport.score_distribution import DistributionSummary

_MAX_HALF_CORNERS = 14


@dataclass(frozen=True)
class CornerStateFeedback:
    """State-dependent 2nd-half corner multipliers conditioned on HT score (`1.0` = neutral)."""

    lead_home_h2_mult: float = 0.88
    lead_away_h2_mult: float = 0.88
    zero_zero_home_h2_mult: float = 1.12
    zero_zero_away_h2_mult: float = 1.12
    draw_home_h2_mult: float = 1.00
    draw_away_h2_mult: float = 1.00
    trail_home_h2_mult: float = 1.28
    trail_away_h2_mult: float = 1.28


@dataclass(frozen=True)
class CornerAdjustment:
    """Explicit causal corner multipliers (e.g. wingers out at H-1 or wind gusts >= 50 km/h)."""

    label: str = "Neutre (données pures)"
    home_h1_mult: float = 1.0
    away_h1_mult: float = 1.0
    home_h2_mult: float = 1.0
    away_h2_mult: float = 1.0
    overdispersion: float = 0.18
    state_feedback: CornerStateFeedback = field(default_factory=CornerStateFeedback)


@dataclass(frozen=True)
class CornerDistributionSummary:
    """Computed corner expectations and `MT / Fin` + `1re / 2e MT` rhythm matrices."""

    home_name: str
    away_name: str
    scenario_label: str
    exp_h1: tuple[float, float]
    exp_h2: tuple[float, float]
    exp_ft: tuple[float, float]
    h1_1x2: tuple[float, float, float]
    h2_1x2: tuple[float, float, float]
    ft_1x2: tuple[float, float, float]
    mt_fin_top: list[tuple[str, float]]
    h1_h2_top: list[tuple[str, float]]
    rhythm_readability: str


def _negbin_pmf(lam: float, max_k: int, k_disp: float) -> list[float]:
    lam = max(0.05, float(lam))
    r = 1.0 / max(0.01, float(k_disp))
    p = r / (r + lam)
    probs: list[float] = []
    for n in range(max_k):
        log_c = math.lgamma(n + r) - math.lgamma(r) - math.lgamma(n + 1)
        probs.append(math.exp(log_c + r * math.log(p) + n * math.log(1.0 - p)))
    probs.append(max(0.0, 1.0 - sum(probs)))
    tot = sum(probs)
    return [x / tot for x in probs]


def _joint(ph: list[float], pa: list[float]) -> list[list[float]]:
    return [[x * y for y in pa] for x in ph]


def _sign(h: int, a: int) -> str:
    return "V1" if h > a else ("X" if h == a else "V2")


def _matrix_1x2(mat: list[list[float]]) -> tuple[float, float, float]:
    p1 = px = p2 = 0.0
    for h, row in enumerate(mat):
        for a, p in enumerate(row):
            if h > a:
                p1 += p
            elif h == a:
                px += p
            else:
                p2 += p
    return (p1, px, p2)


def derive_corner_state_feedback(
    home_recs: list[MatchRecord],
    away_recs: list[MatchRecord],
) -> CornerStateFeedback:
    """Derive bounded `[0.65, 1.45]` 2H corner feedback multipliers from HT score splits."""
    cf_defaults = {"lead": 0.88, "zero": 1.12, "draw": 1.00, "trail": 1.28}
    ca_defaults = {"lead": 1.28, "zero": 1.12, "draw": 1.00, "trail": 0.88}

    def _ratio(
        sub: list[MatchRecord], base: float, cf_side: bool, prior: float
    ) -> tuple[float, int]:
        valid = [
            (r.h2_cor_for if cf_side else r.h2_cor_against)
            for r in sub
            if (r.h2_cor_for if cf_side else r.h2_cor_against) is not None
        ]
        if len(valid) < 2 or base <= 0.4:
            return prior, 0
        obs = sum(int(x) for x in valid if x is not None) / len(valid)
        shrunk = (len(valid) * (obs / base) + 8.0 * prior) / (len(valid) + 8.0)
        return min(1.45, max(0.65, shrunk)), len(valid)

    def _splits(
        recs: list[MatchRecord],
    ) -> tuple[dict[str, tuple[float, int]], dict[str, tuple[float, int]]]:
        with_c = [r for r in recs if r.h2_cor_for is not None and r.h2_cor_against is not None]
        if len(with_c) < 4:
            return (
                {k: (v, 0) for k, v in cf_defaults.items()},
                {k: (v, 0) for k, v in ca_defaults.items()},
            )
        base_cf = sum(int(r.h2_cor_for or 0) for r in with_c) / len(with_c)
        base_ca = sum(int(r.h2_cor_against or 0) for r in with_c) / len(with_c)
        buckets = {
            "lead": [r for r in with_c if r.h1_gf > r.h1_ga],
            "zero": [r for r in with_c if r.h1_gf == 0 and r.h1_ga == 0],
            "draw": [r for r in with_c if r.h1_gf == r.h1_ga and r.h1_gf > 0],
            "trail": [r for r in with_c if r.h1_gf < r.h1_ga],
        }
        cf_m = {k: _ratio(sub, base_cf, True, cf_defaults[k]) for k, sub in buckets.items()}
        ca_m = {k: _ratio(sub, base_ca, False, ca_defaults[k]) for k, sub in buckets.items()}
        return cf_m, ca_m

    def _pair(att: tuple[float, int], opp_def: tuple[float, int]) -> float:
        w1, w2 = max(1, att[1]), max(1, opp_def[1])
        return round(min(1.45, max(0.65, (w1 * att[0] + w2 * opp_def[0]) / (w1 + w2))), 3)

    h_cf, h_ca = _splits(home_recs)
    a_cf, a_ca = _splits(away_recs)
    return CornerStateFeedback(
        lead_home_h2_mult=_pair(h_cf["lead"], a_ca["trail"]),
        trail_away_h2_mult=_pair(a_cf["trail"], h_ca["lead"]),
        zero_zero_home_h2_mult=_pair(h_cf["zero"], a_ca["zero"]),
        zero_zero_away_h2_mult=_pair(a_cf["zero"], h_ca["zero"]),
        draw_home_h2_mult=_pair(h_cf["draw"], a_ca["draw"]),
        draw_away_h2_mult=_pair(a_cf["draw"], h_ca["draw"]),
        trail_home_h2_mult=_pair(h_cf["trail"], a_ca["lead"]),
        lead_away_h2_mult=_pair(a_cf["lead"], h_ca["trail"]),
    )


def _classify_corner_rhythm(
    mt_fin_top: list[tuple[str, float]],
    h1_h2_top: list[tuple[str, float]],
) -> str:
    if len(mt_fin_top) < 2 or len(h1_h2_top) < 2:
        return "Faible — bascule ouverte (indicatif)"
    p1, p2 = mt_fin_top[0][1], mt_fin_top[1][1]
    q1, q2 = h1_h2_top[0][1], h1_h2_top[1][1]
    if p1 >= 0.38 and (p1 - p2) >= 0.12 and q1 >= 0.30 and (q1 - q2) >= 0.08:
        return "Forte (rythme corners net)"
    if p1 >= 0.28 and (p1 - p2) >= 0.06:
        return "Moyenne (sensible au 1er but)"
    return "Faible — bascule ouverte (indicatif)"


def compute_corner_distribution(
    home_name: str,
    away_name: str,
    home_recs: list[MatchRecord],
    away_recs: list[MatchRecord],
    score_summary: DistributionSummary | None = None,
    adjustment: CornerAdjustment | None = None,
) -> CornerDistributionSummary | None:
    """Compute `1re` MT, state-conditioned `2e` MT & `MT/Fin` + `1re/2e MT` corner matrices."""
    adj = adjustment or CornerAdjustment()
    if min(adj.home_h1_mult, adj.away_h1_mult, adj.home_h2_mult, adj.away_h2_mult) <= 0:
        raise ValueError("All corner multipliers must be strictly positive.")

    h_ven = [
        r for r in home_recs if r.is_home and r.h1_cor_for is not None and r.h2_cor_for is not None
    ]
    a_ven = [
        r
        for r in away_recs
        if not r.is_home and r.h1_cor_for is not None and r.h2_cor_for is not None
    ]
    if len(h_ven) < 3 or len(a_ven) < 3:
        return None

    def _avg(recs: list[MatchRecord], attr: str) -> float:
        vals = [int(getattr(r, attr) or 0) for r in recs]
        return sum(vals) / len(vals)

    lam_h1_h = 0.5 * (_avg(h_ven, "h1_cor_for") + _avg(a_ven, "h1_cor_against")) * adj.home_h1_mult
    lam_h1_a = 0.5 * (_avg(a_ven, "h1_cor_for") + _avg(h_ven, "h1_cor_against")) * adj.away_h1_mult
    base_h2_h = 0.5 * (_avg(h_ven, "h2_cor_for") + _avg(a_ven, "h2_cor_against")) * adj.home_h2_mult
    base_h2_a = 0.5 * (_avg(a_ven, "h2_cor_for") + _avg(h_ven, "h2_cor_against")) * adj.away_h2_mult

    mat_c1 = _joint(
        _negbin_pmf(lam_h1_h, _MAX_HALF_CORNERS, adj.overdispersion),
        _negbin_pmf(lam_h1_a, _MAX_HALF_CORNERS, adj.overdispersion),
    )

    if score_summary is not None:
        p1, px, p2 = score_summary.h1_1x2
        p00 = min(px, score_summary.h1_zero_zero)
        p_sdraw = max(0.0, px - p00)
        state_probs = {"lead": p1, "zero_zero": p00, "draw": p_sdraw, "trail": p2}
    else:
        state_probs = {"lead": 0.35, "zero_zero": 0.29, "draw": 0.11, "trail": 0.25}

    fb = adj.state_feedback
    state_mults = {
        "lead": (fb.lead_home_h2_mult, fb.trail_away_h2_mult),
        "zero_zero": (fb.zero_zero_home_h2_mult, fb.zero_zero_away_h2_mult),
        "draw": (fb.draw_home_h2_mult, fb.draw_away_h2_mult),
        "trail": (fb.trail_home_h2_mult, fb.lead_away_h2_mult),
    }

    n_h = _MAX_HALF_CORNERS + 1
    n_f = 2 * _MAX_HALF_CORNERS + 1
    mat_c2_mix = [[0.0 for _ in range(n_h)] for _ in range(n_h)]
    mat_ft = [[0.0 for _ in range(n_f)] for _ in range(n_f)]
    mt_fin_map: dict[str, float] = {}
    h1_h2_map: dict[str, float] = {}
    eff_h2_h = eff_h2_a = 0.0

    for st_name, st_prob in state_probs.items():
        if st_prob <= 0.0:
            continue
        mh, ma = state_mults[st_name]
        m2 = _joint(
            _negbin_pmf(base_h2_h * mh, _MAX_HALF_CORNERS, adj.overdispersion),
            _negbin_pmf(base_h2_a * ma, _MAX_HALF_CORNERS, adj.overdispersion),
        )
        for h2, r2 in enumerate(m2):
            for a2, p2_val in enumerate(r2):
                mat_c2_mix[h2][a2] += st_prob * p2_val
                eff_h2_h += st_prob * p2_val * h2
                eff_h2_a += st_prob * p2_val * a2

        for h1, r1 in enumerate(mat_c1):
            for a1, p1_val in enumerate(r1):
                if p1_val == 0.0:
                    continue
                s_h1 = _sign(h1, a1)
                w1 = st_prob * p1_val
                for h2, r2 in enumerate(m2):
                    for a2, p2_val in enumerate(r2):
                        jp = w1 * p2_val
                        mat_ft[h1 + h2][a1 + a2] += jp
                        k_mf = f"{s_h1} / {_sign(h1 + h2, a1 + a2)}"
                        k_hh = f"{s_h1} / {_sign(h2, a2)}"
                        mt_fin_map[k_mf] = mt_fin_map.get(k_mf, 0.0) + jp
                        h1_h2_map[k_hh] = h1_h2_map.get(k_hh, 0.0) + jp

    mt_fin_top = sorted(mt_fin_map.items(), key=lambda x: x[1], reverse=True)
    h1_h2_top = sorted(h1_h2_map.items(), key=lambda x: x[1], reverse=True)

    return CornerDistributionSummary(
        home_name=home_name,
        away_name=away_name,
        scenario_label=adj.label,
        exp_h1=(round(lam_h1_h, 2), round(lam_h1_a, 2)),
        exp_h2=(round(eff_h2_h, 2), round(eff_h2_a, 2)),
        exp_ft=(round(lam_h1_h + eff_h2_h, 2), round(lam_h1_a + eff_h2_a, 2)),
        h1_1x2=_matrix_1x2(mat_c1),
        h2_1x2=_matrix_1x2(mat_c2_mix),
        ft_1x2=_matrix_1x2(mat_ft),
        mt_fin_top=mt_fin_top,
        h1_h2_top=h1_h2_top,
        rhythm_readability=_classify_corner_rhythm(mt_fin_top, h1_h2_top),
    )


def format_corner_distribution_markdown(summary: CornerDistributionSummary) -> str:
    """Format corner `MT / Fin` & `1re / 2e MT` compass in plain French (observation pure)."""

    def pct(v: float) -> str:
        return f"`{round(100 * v)} %`"

    mf_top = ", ".join(f"`{s}` ({round(100 * p)} %)" for s, p in summary.mt_fin_top[:4])
    hh_top = ", ".join(f"`{s}` ({round(100 * p)} %)" for s, p in summary.h1_h2_top[:4])
    h1_s = f"{pct(summary.h1_1x2[0])} / {pct(summary.h1_1x2[1])} / {pct(summary.h1_1x2[2])}"
    h2_s = f"{pct(summary.h2_1x2[0])} / {pct(summary.h2_1x2[1])} / {pct(summary.h2_1x2[2])}"
    ft_s = f"{pct(summary.ft_1x2[0])} / {pct(summary.ft_1x2[1])} / {pct(summary.ft_1x2[2])}"
    return "\n".join(
        [
            f"### Boussole Corners — {summary.home_name} vs {summary.away_name} "
            f"({summary.scenario_label})",
            (
                f"- **Attendu corners (`1re MT` | `2e MT` → `Total`)** : "
                f"`{summary.exp_h1[0]:.2f} - {summary.exp_h1[1]:.2f}` | "
                f"`{summary.exp_h2[0]:.2f} - {summary.exp_h2[1]:.2f}` → "
                f"**`{summary.exp_ft[0]:.2f} - {summary.exp_ft[1]:.2f}`** "
                f"(total `{summary.exp_ft[0] + summary.exp_ft[1]:.2f}`)"
            ),
            (
                f"- **Avantage corners (`1 / N / 2`)** : `1re MT` {h1_s} · "
                f"`2e MT` {h2_s} · `Fin` {ft_s}"
            ),
            f"- **Rythme corners (`{summary.rhythm_readability}` — observation pure)** :",
            f"  - `MT / Fin` corners : {mf_top}",
            f"  - `1re MT / 2e MT` corners séparées : {hh_top}",
        ]
    )


def extract_corner_facts(
    team_name: str,
    recs: list[MatchRecord],
    venue_is_home: bool,
) -> list[dict[str, str]]:
    """Surface plain-French `1re`/`2e` MT & score-state corner facts for Planche 1."""
    with_c = [
        r
        for r in recs
        if r.h1_cor_for is not None
        and r.h2_cor_for is not None
        and r.h1_cor_against is not None
        and r.h2_cor_against is not None
    ]
    if len(with_c) < 4:
        return []
    facts: list[dict[str, str]] = []
    v_recs = [r for r in with_c if r.is_home == venue_is_home]
    v_lbl = "Dom." if venue_is_home else "Ext."

    if len(v_recs) >= 4:
        h1_f = sum(int(r.h1_cor_for or 0) for r in v_recs) / len(v_recs)
        h2_f = sum(int(r.h2_cor_for or 0) for r in v_recs) / len(v_recs)
        h1_a = sum(int(r.h1_cor_against or 0) for r in v_recs) / len(v_recs)
        h2_a = sum(int(r.h2_cor_against or 0) for r in v_recs) / len(v_recs)
        if abs(h1_f - h2_f) >= 0.9:
            side = "avant la pause" if h1_f > h2_f else "après la pause"
            facts.append(
                {
                    "team": f"{team_name} ({v_lbl})",
                    "num": f"{h1_f:.1f} / {h2_f:.1f}",
                    "fact": (
                        f"corners obtenus 1re / 2e MT — poussée nette {side} "
                        f"(concédés {h1_a:.1f} / {h2_a:.1f})"
                    ),
                    "why": (
                        "Pourquoi : asymétrie claire entre l'entame sur les couloirs et la gestion "
                        "après la pause (Piste 23 / 34)."
                    ),
                }
            )

    base_h2_f = sum(int(r.h2_cor_for or 0) for r in with_c) / len(with_c)
    lead_c = [r for r in with_c if r.h1_gf > r.h1_ga]
    if len(lead_c) >= 3 and base_h2_f > 0:
        lf = sum(int(r.h2_cor_for or 0) for r in lead_c) / len(lead_c)
        la = sum(int(r.h2_cor_against or 0) for r in lead_c) / len(lead_c)
        if lf <= base_h2_f * 0.80 or la >= lf + 1.0:
            facts.append(
                {
                    "team": team_name,
                    "num": f"{lf:.1f} : {la:.1f}",
                    "fact": f"corners 2e MT quand mène à la pause (sur {len(lead_c)} matchs)",
                    "why": (
                        "Pourquoi : une fois devant, le bloc recule et cède les couloirs "
                        "(chute des corners obtenus, hausse des concédés)."
                    ),
                }
            )

    trail_c = [r for r in with_c if r.h1_gf < r.h1_ga]
    if len(trail_c) >= 3 and base_h2_f > 0:
        tf = sum(int(r.h2_cor_for or 0) for r in trail_c) / len(trail_c)
        ta = sum(int(r.h2_cor_against or 0) for r in trail_c) / len(trail_c)
        if tf >= max(base_h2_f * 1.20, 3.0):
            facts.append(
                {
                    "team": team_name,
                    "num": f"{tf:.1f} : {ta:.1f}",
                    "fact": f"corners 2e MT quand mené à la pause (sur {len(trail_c)} matchs)",
                    "why": (
                        "Pourquoi : poursuite du score en 2e MT avec centres et débordements "
                        "répétés (Piste 34)."
                    ),
                }
            )
    return facts
