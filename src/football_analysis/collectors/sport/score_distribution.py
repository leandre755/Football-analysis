"""Mathematical score-distribution compass (1st half, 2nd half & full time — Branch A only).

Provides an objective anti-smoothing probability distribution (goals `0, 1, 2, 3+` per half,
exact-score matrices, and state-conditioned `MT / Fin` & `1re / 2e MT` rhythm matrices) from
observed goals and expected-goals rates, with optional transparent causal scenario multipliers
and halftime-score feedback (`vases communicants`). Never touches market odds.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from football_analysis.collectors.sport.first_half_profile import (
    FirstHalfProfile,
    derive_first_half_profile,
)
from football_analysis.collectors.sport.score_distribution_visual import (
    render_score_distribution_png,
)

if TYPE_CHECKING:
    from football_analysis.collectors.sport.prematch_stats_extractor import MatchRecord

__all__ = [
    "DistributionSummary",
    "FirstHalfProfile",
    "HalftimeStateFeedback",
    "ScenarioAdjustment",
    "TeamHalfRates",
    "compute_score_distribution",
    "derive_first_half_profile",
    "derive_halftime_feedback",
    "format_distribution_markdown",
    "render_score_distribution_png",
]

_MAX_HALF_GOALS = 6
_MAX_FT_GOALS = 9


@dataclass(frozen=True)
class TeamHalfRates:
    """Per-half scoring and conceding rates (venue-filtered, strictly pre-kickoff)."""

    name: str
    h1_gf: float
    h1_ga: float
    h2_gf: float
    h2_ga: float
    h1_xg_for: float | None = None
    h1_xg_against: float | None = None
    h2_xg_for: float | None = None
    h2_xg_against: float | None = None
    h1_xgot_for: float | None = None
    h1_xgot_against: float | None = None
    h2_xgot_for: float | None = None
    h2_xgot_against: float | None = None


@dataclass(frozen=True)
class HalftimeStateFeedback:
    """State-dependent 2nd-half multipliers conditioned on the halftime score (`1.0` = neutral)."""

    lead_home_h2_mult: float = 1.0
    lead_away_h2_mult: float = 1.0
    zero_zero_home_h2_mult: float = 1.0
    zero_zero_away_h2_mult: float = 1.0
    draw_home_h2_mult: float = 1.0
    draw_away_h2_mult: float = 1.0
    trail_home_h2_mult: float = 1.0
    trail_away_h2_mult: float = 1.0


@dataclass(frozen=True)
class ScenarioAdjustment:
    """Explicit, transparent causal multipliers (all 1.0 in neutral baseline)."""

    label: str = "Neutre (données pures)"
    home_h1_mult: float = 1.0
    away_h1_mult: float = 1.0
    home_h2_mult: float = 1.0
    away_h2_mult: float = 1.0
    first_half_zero_mult: float = 1.0
    overdispersion: float = 0.15
    state_feedback: HalftimeStateFeedback = field(default_factory=HalftimeStateFeedback)


@dataclass(frozen=True)
class DistributionSummary:
    """Computed probability distributions for 1st half, 2nd half, full time and rhythm pairs."""

    home_name: str
    away_name: str
    scenario_label: str
    exp_h1: tuple[float, float]
    exp_h2: tuple[float, float]
    exp_ft: tuple[float, float]
    home_h1_probs: dict[str, float]
    away_h1_probs: dict[str, float]
    home_ft_probs: dict[str, float]
    away_ft_probs: dict[str, float]
    h1_top_scores: list[tuple[str, float]]
    ft_top_scores: list[tuple[str, float]]
    h1_1x2: tuple[float, float, float]
    ft_1x2: tuple[float, float, float]
    h1_over_1_5: float
    h1_home_2_plus: float
    h1_away_2_plus: float
    h1_zero_zero: float
    ft_btts: float
    ft_over_2_5: float
    mt_fin_top: list[tuple[str, float]] = field(default_factory=list)
    h1_h2_top: list[tuple[str, float]] = field(default_factory=list)
    h1_readability: str = "Faible — entame partagée (indicatif)"
    rhythm_readability: str = "Faible — bascule ouverte (indicatif)"


def _blend_rate(goals: float, xg: float | None, xgot: float | None) -> float:
    g = max(0.0, float(goals))
    if xg is not None and xgot is not None:
        return max(0.02, 0.50 * g + 0.30 * max(0.0, xg) + 0.20 * max(0.0, xgot))
    if xg is not None:
        return max(0.02, 0.55 * g + 0.45 * max(0.0, xg))
    return max(0.02, g)


def _goal_pmf(lam: float, max_goals: int, overdispersion: float) -> list[float]:
    lam = max(0.01, float(lam))
    k = max(0.0, float(overdispersion))
    probs: list[float] = []
    if k <= 1e-9:
        for n in range(max_goals):
            probs.append(math.exp(-lam) * (lam**n) / math.factorial(n))
    else:
        r = 1.0 / k
        p = r / (r + lam)
        for n in range(max_goals):
            log_coeff = math.lgamma(n + r) - math.lgamma(r) - math.lgamma(n + 1)
            log_prob = log_coeff + r * math.log(p) + n * math.log(1.0 - p)
            probs.append(math.exp(log_prob))
    probs.append(max(0.0, 1.0 - sum(probs)))
    total = sum(probs)
    return [x / total for x in probs]


def _bucket_0_1_2_3plus(pmf: list[float]) -> dict[str, float]:
    return {"0": pmf[0], "1": pmf[1], "2": pmf[2], "3+": sum(pmf[3:])}


def _joint_matrix(p_home: list[float], p_away: list[float]) -> list[list[float]]:
    return [[ph * pa for pa in p_away] for ph in p_home]


def _sign_label(h: int, a: int) -> str:
    return "V1" if h > a else ("X" if h == a else "V2")


def _summarize_matrix(
    mat: list[list[float]],
) -> tuple[tuple[float, float, float], list[tuple[str, float]]]:
    p_home = p_draw = p_away = 0.0
    scores: list[tuple[str, float]] = []
    for h, row in enumerate(mat):
        for a, prob in enumerate(row):
            if h > a:
                p_home += prob
            elif h == a:
                p_draw += prob
            else:
                p_away += prob
            scores.append((f"{h} - {a}", prob))
    scores.sort(key=lambda item: item[1], reverse=True)
    return (p_home, p_draw, p_away), scores[:6]


def derive_halftime_feedback(
    home_recs: list[MatchRecord],
    away_recs: list[MatchRecord],
) -> HalftimeStateFeedback:
    """Derive bounded `[0.65, 1.45]` 2nd-half feedback multipliers (attack × mirror defense)."""

    def _ratio(sub: list[MatchRecord], base: float, gf_side: bool) -> tuple[float, int]:
        if len(sub) < 2 or base <= 0.08:
            return 1.0, 0
        obs = sum((r.h2_gf if gf_side else r.h2_ga) for r in sub) / len(sub)
        shrunk = (len(sub) * (obs / base) + 2.0 * 1.0) / (len(sub) + 2.0)
        return min(1.45, max(0.65, shrunk)), len(sub)

    def _splits(
        recs: list[MatchRecord],
    ) -> tuple[dict[str, tuple[float, int]], dict[str, tuple[float, int]]]:
        keys = ("lead", "zero", "draw", "trail")
        if len(recs) < 4:
            ones = dict.fromkeys(keys, (1.0, 0))
            return ones, dict(ones)
        base_gf = sum(r.h2_gf for r in recs) / len(recs)
        base_ga = sum(r.h2_ga for r in recs) / len(recs)
        buckets = {
            "lead": [r for r in recs if r.h1_gf > r.h1_ga],
            "zero": [r for r in recs if r.h1_gf == 0 and r.h1_ga == 0],
            "draw": [r for r in recs if r.h1_gf == r.h1_ga and r.h1_gf > 0],
            "trail": [r for r in recs if r.h1_gf < r.h1_ga],
        }
        gf_m = {k: _ratio(sub, base_gf, True) for k, sub in buckets.items()}
        ga_m = {k: _ratio(sub, base_ga, False) for k, sub in buckets.items()}
        return gf_m, ga_m

    def _pair(att: tuple[float, int], opp_def: tuple[float, int]) -> float:
        w1, w2 = max(1, att[1]), max(1, opp_def[1])
        blended = (w1 * att[0] + w2 * opp_def[0]) / (w1 + w2)
        return round(min(1.45, max(0.65, blended)), 3)

    h_gf, h_ga = _splits(home_recs)
    a_gf, a_ga = _splits(away_recs)
    return HalftimeStateFeedback(
        lead_home_h2_mult=_pair(h_gf["lead"], a_ga["trail"]),
        trail_away_h2_mult=_pair(a_gf["trail"], h_ga["lead"]),
        zero_zero_home_h2_mult=_pair(h_gf["zero"], a_ga["zero"]),
        zero_zero_away_h2_mult=_pair(a_gf["zero"], h_ga["zero"]),
        draw_home_h2_mult=_pair(h_gf["draw"], a_ga["draw"]),
        draw_away_h2_mult=_pair(a_gf["draw"], h_ga["draw"]),
        trail_home_h2_mult=_pair(h_gf["trail"], a_ga["lead"]),
        lead_away_h2_mult=_pair(a_gf["lead"], h_ga["trail"]),
    )


def _classify_h1_readability(
    h1_1x2: tuple[float, float, float],
    h1_zero_zero: float,
) -> str:
    s1, s2, _ = sorted(h1_1x2, reverse=True)
    if (
        (h1_1x2[0] >= 0.45 and h1_1x2[0] - h1_1x2[1] >= 0.10)
        or (h1_1x2[2] >= 0.43 and h1_1x2[2] - h1_1x2[1] >= 0.08)
        or (h1_zero_zero >= 0.42 and h1_1x2[1] >= 0.50)
    ):
        return "Forte (tendance d'entame franche)"
    if s1 >= 0.39 and (s1 - s2) >= 0.05:
        return "Moyenne (avantage léger d'entame)"
    return "Faible — entame partagée (indicatif)"


def _classify_rhythm_readability(
    mt_fin_top: list[tuple[str, float]],
    h1_h2_top: list[tuple[str, float]],
) -> str:
    if len(mt_fin_top) < 2 or len(h1_h2_top) < 2:
        return "Faible — bascule ouverte (indicatif)"
    p1, p2 = mt_fin_top[0][1], mt_fin_top[1][1]
    q1, q2 = h1_h2_top[0][1], h1_h2_top[1][1]
    if p1 >= 0.36 and (p1 - p2) >= 0.11 and q1 >= 0.28 and (q1 - q2) >= 0.06:
        return "Forte (rythme inter-mi-temps net)"
    if p1 >= 0.27 and (p1 - p2) >= 0.05:
        return "Moyenne (sensible à un but tardif de 1re MT)"
    return "Faible — bascule ouverte (indicatif)"


def compute_score_distribution(
    home: TeamHalfRates,
    away: TeamHalfRates,
    adjustment: ScenarioAdjustment | None = None,
) -> DistributionSummary:
    """Compute exact 1st-half, state-conditioned 2nd-half, full-time & rhythm distributions."""
    adj = adjustment or ScenarioAdjustment()
    fb = adj.state_feedback
    all_mults = (
        adj.home_h1_mult,
        adj.away_h1_mult,
        adj.home_h2_mult,
        adj.away_h2_mult,
        adj.first_half_zero_mult,
        fb.lead_home_h2_mult,
        fb.lead_away_h2_mult,
        fb.zero_zero_home_h2_mult,
        fb.zero_zero_away_h2_mult,
        fb.draw_home_h2_mult,
        fb.draw_away_h2_mult,
        fb.trail_home_h2_mult,
        fb.trail_away_h2_mult,
    )
    if min(all_mults) <= 0:
        raise ValueError("All scenario multipliers must be strictly positive.")

    lam_h1_h = (
        0.5
        * (
            _blend_rate(home.h1_gf, home.h1_xg_for, home.h1_xgot_for)
            + _blend_rate(away.h1_ga, away.h1_xg_against, away.h1_xgot_against)
        )
        * adj.home_h1_mult
    )
    lam_h1_a = (
        0.5
        * (
            _blend_rate(away.h1_gf, away.h1_xg_for, away.h1_xgot_for)
            + _blend_rate(home.h1_ga, home.h1_xg_against, home.h1_xgot_against)
        )
        * adj.away_h1_mult
    )
    base_h2_h = (
        0.5
        * (
            _blend_rate(home.h2_gf, home.h2_xg_for, home.h2_xgot_for)
            + _blend_rate(away.h2_ga, away.h2_xg_against, away.h2_xgot_against)
        )
        * adj.home_h2_mult
    )
    base_h2_a = (
        0.5
        * (
            _blend_rate(away.h2_gf, away.h2_xg_for, away.h2_xgot_for)
            + _blend_rate(home.h2_ga, home.h2_xg_against, home.h2_xgot_against)
        )
        * adj.away_h2_mult
    )

    pmf_h1_h = _goal_pmf(lam_h1_h, _MAX_HALF_GOALS, adj.overdispersion)
    pmf_h1_a = _goal_pmf(lam_h1_a, _MAX_HALF_GOALS, adj.overdispersion)
    mat_h1 = _joint_matrix(pmf_h1_h, pmf_h1_a)
    if abs(adj.first_half_zero_mult - 1.0) > 1e-6:
        p00 = mat_h1[0][0]
        if 0.005 < p00 < 0.98:
            if adj.first_half_zero_mult >= 1.0:
                new_p00 = min(max(0.78, p00), min(0.99, p00 * adj.first_half_zero_mult))
            else:
                new_p00 = max(min(0.03, p00), max(0.005, p00 * adj.first_half_zero_mult))
            scale = (1.0 - new_p00) / (1.0 - p00)
            for h_i, row_i in enumerate(mat_h1):
                for a_i in range(len(row_i)):
                    row_i[a_i] = new_p00 if (h_i == 0 and a_i == 0) else row_i[a_i] * scale
            pmf_h1_h = [sum(r_i) for r_i in mat_h1]
            pmf_h1_a = [
                sum(mat_h1[h_i][a_i] for h_i in range(len(mat_h1))) for a_i in range(len(mat_h1[0]))
            ]
            lam_h1_h = sum(h_i * p_i for h_i, p_i in enumerate(pmf_h1_h))
            lam_h1_a = sum(a_i * p_i for a_i, p_i in enumerate(pmf_h1_a))

    h2_mats = {
        "lead": _joint_matrix(
            _goal_pmf(base_h2_h * fb.lead_home_h2_mult, _MAX_HALF_GOALS, adj.overdispersion),
            _goal_pmf(base_h2_a * fb.trail_away_h2_mult, _MAX_HALF_GOALS, adj.overdispersion),
        ),
        "zero_zero": _joint_matrix(
            _goal_pmf(base_h2_h * fb.zero_zero_home_h2_mult, _MAX_HALF_GOALS, adj.overdispersion),
            _goal_pmf(base_h2_a * fb.zero_zero_away_h2_mult, _MAX_HALF_GOALS, adj.overdispersion),
        ),
        "draw": _joint_matrix(
            _goal_pmf(base_h2_h * fb.draw_home_h2_mult, _MAX_HALF_GOALS, adj.overdispersion),
            _goal_pmf(base_h2_a * fb.draw_away_h2_mult, _MAX_HALF_GOALS, adj.overdispersion),
        ),
        "trail": _joint_matrix(
            _goal_pmf(base_h2_h * fb.trail_home_h2_mult, _MAX_HALF_GOALS, adj.overdispersion),
            _goal_pmf(base_h2_a * fb.lead_away_h2_mult, _MAX_HALF_GOALS, adj.overdispersion),
        ),
    }

    mat_ft = [[0.0 for _ in range(_MAX_FT_GOALS + 1)] for _ in range(_MAX_FT_GOALS + 1)]
    mt_fin_map: dict[str, float] = {}
    h1_h2_map: dict[str, float] = {}
    eff_h2_h = eff_h2_a = 0.0

    for h1, row1 in enumerate(mat_h1):
        for a1, p1 in enumerate(row1):
            if p1 == 0.0:
                continue
            if h1 > a1:
                st = "lead"
            elif h1 < a1:
                st = "trail"
            else:
                st = "zero_zero" if h1 == 0 else "draw"
            s_h1 = _sign_label(h1, a1)
            m2 = h2_mats[st]
            for h2, row2 in enumerate(m2):
                for a2, p2 in enumerate(row2):
                    jp = p1 * p2
                    ih = min(_MAX_FT_GOALS, h1 + h2)
                    ia = min(_MAX_FT_GOALS, a1 + a2)
                    mat_ft[ih][ia] += jp
                    eff_h2_h += jp * h2
                    eff_h2_a += jp * a2
                    k_mf = f"{s_h1} / {_sign_label(h1 + h2, a1 + a2)}"
                    k_hh = f"{s_h1} / {_sign_label(h2, a2)}"
                    mt_fin_map[k_mf] = mt_fin_map.get(k_mf, 0.0) + jp
                    h1_h2_map[k_hh] = h1_h2_map.get(k_hh, 0.0) + jp

    h1_1x2, h1_top = _summarize_matrix(mat_h1)
    ft_1x2, ft_top = _summarize_matrix(mat_ft)
    ft_home_marg = [sum(row) for row in mat_ft]
    ft_away_marg = [sum(mat_ft[h][a] for h in range(len(mat_ft))) for a in range(len(mat_ft))]
    mt_fin_top = sorted(mt_fin_map.items(), key=lambda x: x[1], reverse=True)
    h1_h2_top = sorted(h1_h2_map.items(), key=lambda x: x[1], reverse=True)

    return DistributionSummary(
        home_name=home.name,
        away_name=away.name,
        scenario_label=adj.label,
        exp_h1=(round(lam_h1_h, 2), round(lam_h1_a, 2)),
        exp_h2=(round(eff_h2_h, 2), round(eff_h2_a, 2)),
        exp_ft=(round(lam_h1_h + eff_h2_h, 2), round(lam_h1_a + eff_h2_a, 2)),
        home_h1_probs=_bucket_0_1_2_3plus(pmf_h1_h),
        away_h1_probs=_bucket_0_1_2_3plus(pmf_h1_a),
        home_ft_probs=_bucket_0_1_2_3plus(ft_home_marg),
        away_ft_probs=_bucket_0_1_2_3plus(ft_away_marg),
        h1_top_scores=h1_top,
        ft_top_scores=ft_top,
        h1_1x2=h1_1x2,
        ft_1x2=ft_1x2,
        h1_over_1_5=sum(p for h, r in enumerate(mat_h1) for a, p in enumerate(r) if h + a >= 2),
        h1_home_2_plus=sum(pmf_h1_h[2:]),
        h1_away_2_plus=sum(pmf_h1_a[2:]),
        h1_zero_zero=mat_h1[0][0],
        ft_btts=sum(p for h, r in enumerate(mat_ft) for a, p in enumerate(r) if h >= 1 and a >= 1),
        ft_over_2_5=sum(p for h, r in enumerate(mat_ft) for a, p in enumerate(r) if h + a >= 3),
        mt_fin_top=mt_fin_top,
        h1_h2_top=h1_h2_top,
        h1_readability=_classify_h1_readability(h1_1x2, mat_h1[0][0]),
        rhythm_readability=_classify_rhythm_readability(mt_fin_top, h1_h2_top),
    )


def format_distribution_markdown(summary: DistributionSummary) -> str:
    """Format the distribution compass in plain French (zero odds, zero jargon)."""

    def pct(val: float) -> str:
        return f"`{round(100 * val)} %`"

    h1_scores = ", ".join(f"`{s}` ({round(100 * p)} %)" for s, p in summary.h1_top_scores[:5])
    ft_scores = ", ".join(f"`{s}` ({round(100 * p)} %)" for s, p in summary.ft_top_scores[:5])
    mf_top = ", ".join(f"`{s}` ({round(100 * p)} %)" for s, p in summary.mt_fin_top[:4])
    hh_top = ", ".join(f"`{s}` ({round(100 * p)} %)" for s, p in summary.h1_h2_top[:4])
    return "\n".join(
        [
            f"### Boussole de distribution — {summary.home_name} vs {summary.away_name} "
            f"({summary.scenario_label})",
            (
                f"- **1re mi-temps (`{summary.h1_readability}`)** : attendu "
                f"`{summary.exp_h1[0]:.2f} - {summary.exp_h1[1]:.2f}` · "
                f"Issue pause (`1 / N / 2`) : {pct(summary.h1_1x2[0])} / "
                f"{pct(summary.h1_1x2[1])} / {pct(summary.h1_1x2[2])} · "
                f"`0 - 0` {pct(summary.h1_zero_zero)} · `2+` buts match "
                f"{pct(summary.h1_over_1_5)} · `{summary.home_name} 2+` "
                f"{pct(summary.h1_home_2_plus)} · `{summary.away_name} 2+` "
                f"{pct(summary.h1_away_2_plus)}"
            ),
            f"  - Scores MT les plus probables : {h1_scores}",
            (
                f"- **Match complet (2e MT `{summary.exp_h2[0]:.2f} - {summary.exp_h2[1]:.2f}`)** :"
                f" attendu `{summary.exp_ft[0]:.2f} - {summary.exp_ft[1]:.2f}` · "
                f"Issue (`1 / N / 2`) : {pct(summary.ft_1x2[0])} / {pct(summary.ft_1x2[1])} / "
                f"{pct(summary.ft_1x2[2])} · Les deux marquent {pct(summary.ft_btts)} · `3+` buts "
                f"{pct(summary.ft_over_2_5)}"
            ),
            f"  - Scores finaux les plus probables : {ft_scores}",
            f"- **Rythme inter-mi-temps (`{summary.rhythm_readability}`)** :",
            f"  - `MT / Fin` : {mf_top}",
            f"  - `1re MT / 2e MT` séparées : {hh_top}",
        ]
    )
