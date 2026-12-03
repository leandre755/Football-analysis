"""Unit tests for corner `MT / Fin` & `1re / 2e MT` distribution, facts & PNG rows."""

from __future__ import annotations

import math

import pytest

from football_analysis.collectors.sport.corner_distribution import (
    CornerAdjustment,
    CornerStateFeedback,
    compute_corner_distribution,
    derive_corner_state_feedback,
    extract_corner_facts,
    format_corner_distribution_markdown,
)
from football_analysis.collectors.sport.halftime_summary import summarize_halftime_dynamics
from football_analysis.collectors.sport.prematch_stats_extractor import MatchRecord
from football_analysis.collectors.sport.prematch_visuals import _STATS_ROWS
from football_analysis.collectors.sport.score_distribution import (
    TeamHalfRates,
    compute_score_distribution,
)


def _crec(
    idx: int,
    *,
    is_home: bool,
    h1_gf: int = 0,
    h1_ga: int = 0,
    h1_cf: int = 3,
    h1_ca: int = 2,
    h2_cf: int = 3,
    h2_ca: int = 2,
) -> MatchRecord:
    return MatchRecord(
        match_id=str(2000 + idx),
        utc_time=f"2026-11-{idx:02d}T19:00:00Z",
        is_home=is_home,
        opponent=f"Opp{idx}",
        gf=h1_gf + 1,
        ga=h1_ga,
        h1_gf=h1_gf,
        h1_ga=h1_ga,
        h2_gf=1,
        h2_ga=0,
        corners_for=h1_cf + h2_cf,
        corners_against=h1_ca + h2_ca,
        yellow_for=2,
        red_for=0,
        red_against=0,
        fouls_for=10,
        fouls_against=11,
        big_chances_for=2,
        big_chances_against=1,
        h1_xg_for=0.60,
        h1_xg_against=0.40,
        h2_xg_for=0.70,
        h2_xg_against=0.50,
        h1_bc_for=1,
        h1_bc_against=1,
        h2_bc_for=1,
        h2_bc_against=0,
        h1_shots_for=6,
        h1_shots_against=4,
        h2_shots_for=6,
        h2_shots_against=5,
        h1_sot_for=2,
        h1_sot_against=1,
        h2_sot_for=2,
        h2_sot_against=2,
        h1_cor_for=h1_cf,
        h1_cor_against=h1_ca,
        h2_cor_for=h2_cf,
        h2_cor_against=h2_ca,
        goals_15m=((0, 0), (0, 0), (0, 0), (0, 0), (1, 0), (0, 0)),
        shots_15m=((2, 1), (2, 1), (2, 2), (2, 1), (2, 2), (2, 2)),
        chances_15m=((0, 0), (1, 0), (0, 1), (0, 0), (1, 0), (0, 0)),
        h1_first_goal=0,
        first_tactical_sub_min=65,
        halftime_subs=0,
        bench_gf=0,
        bench_ga=0,
    )


def test_derive_corner_state_feedback_defaults_and_bounded_shrinkage() -> None:
    short = [_crec(1, is_home=True), _crec(2, is_home=False)]
    fb_def = derive_corner_state_feedback(short, short)
    assert fb_def == CornerStateFeedback()

    recs = [
        _crec(1, is_home=True, h1_gf=2, h1_ga=0, h2_cf=1, h2_ca=5),
        _crec(2, is_home=True, h1_gf=1, h1_ga=0, h2_cf=1, h2_ca=5),
        _crec(3, is_home=False, h1_gf=0, h1_ga=2, h2_cf=6, h2_ca=1),
        _crec(4, is_home=False, h1_gf=0, h1_ga=1, h2_cf=6, h2_ca=1),
        _crec(5, is_home=True, h1_gf=0, h1_ga=0, h2_cf=3, h2_ca=3),
    ]
    fb = derive_corner_state_feedback(recs, recs)
    assert 0.65 <= fb.lead_home_h2_mult < 0.90
    assert 1.15 < fb.trail_home_h2_mult <= 1.45


def test_compute_corner_distribution_guards_and_probability_sums() -> None:
    h_short = [_crec(1, is_home=True), _crec(2, is_home=True)]
    a_ok = [_crec(i, is_home=False) for i in range(1, 5)]
    assert compute_corner_distribution("Home", "Away", h_short, a_ok) is None

    h_ok = [_crec(i, is_home=True, h1_cf=4, h1_ca=1, h2_cf=3, h2_ca=2) for i in range(1, 6)]
    with pytest.raises(ValueError):
        compute_corner_distribution(
            "Home",
            "Away",
            h_ok,
            a_ok,
            adjustment=CornerAdjustment(home_h1_mult=0.0),
        )

    summary = compute_corner_distribution("Home", "Away", h_ok, a_ok)
    assert summary is not None
    assert math.isclose(sum(summary.h1_1x2), 1.0, abs_tol=1e-3)
    assert math.isclose(sum(summary.h2_1x2), 1.0, abs_tol=1e-3)
    assert math.isclose(sum(summary.ft_1x2), 1.0, abs_tol=1e-3)
    assert math.isclose(sum(p for _, p in summary.mt_fin_top), 1.0, abs_tol=1e-3)
    assert math.isclose(sum(p for _, p in summary.h1_h2_top), 1.0, abs_tol=1e-3)

    md = format_corner_distribution_markdown(summary)
    assert "observation pure" in md
    for banned in ("xG", "BTTS", "npxG", "ppm"):
        assert banned not in md


def test_compute_corner_distribution_reacts_to_ht_score_state() -> None:
    h_recs = [_crec(i, is_home=True, h1_cf=3, h1_ca=2, h2_cf=3, h2_ca=2) for i in range(1, 6)]
    a_recs = [_crec(i, is_home=False, h1_cf=2, h1_ca=3, h2_cf=2, h2_ca=3) for i in range(1, 6)]

    dom_score = compute_score_distribution(
        TeamHalfRates("Home", 1.5, 0.2, 1.2, 0.3),
        TeamHalfRates("Away", 0.2, 1.5, 0.3, 1.2),
    )
    trail_score = compute_score_distribution(
        TeamHalfRates("Home", 0.2, 1.5, 0.3, 1.2),
        TeamHalfRates("Away", 1.5, 0.2, 1.2, 0.3),
    )
    c_dom = compute_corner_distribution("Home", "Away", h_recs, a_recs, score_summary=dom_score)
    c_trail = compute_corner_distribution("Home", "Away", h_recs, a_recs, score_summary=trail_score)
    assert c_dom is not None and c_trail is not None
    assert c_dom.exp_h2[0] < c_trail.exp_h2[0]
    assert c_dom.exp_h2[1] > c_trail.exp_h2[1]


def test_extract_corner_facts_and_png_rows() -> None:
    recs = [
        _crec(1, is_home=True, h1_gf=1, h1_ga=0, h1_cf=5, h1_ca=1, h2_cf=1, h2_ca=4),
        _crec(2, is_home=True, h1_gf=2, h1_ga=0, h1_cf=4, h1_ca=1, h2_cf=1, h2_ca=3),
        _crec(3, is_home=True, h1_gf=1, h1_ga=0, h1_cf=5, h1_ca=2, h2_cf=2, h2_ca=4),
        _crec(4, is_home=True, h1_gf=0, h1_ga=0, h1_cf=4, h1_ca=1, h2_cf=3, h2_ca=2),
        _crec(5, is_home=False, h1_gf=0, h1_ga=1, h1_cf=2, h1_ca=3, h2_cf=5, h2_ca=1),
        _crec(6, is_home=False, h1_gf=0, h1_ga=2, h1_cf=1, h1_ca=3, h2_cf=5, h2_ca=2),
        _crec(7, is_home=False, h1_gf=0, h1_ga=1, h1_cf=2, h1_ca=2, h2_cf=4, h2_ca=1),
    ]
    facts = extract_corner_facts("Équipe Test", recs, venue_is_home=True)
    assert len(facts) >= 2
    assert any("avant la pause" in f["fact"] for f in facts)
    assert any("mène à la pause" in f["fact"] for f in facts)
    assert any("mené à la pause" in f["fact"] for f in facts)

    cells = summarize_halftime_dynamics(recs)
    expected_keys = {
        "h1_h2_cor_ag",
        "cor_2h_when_lead",
        "cor_2h_when_0_0",
        "cor_2h_when_trail",
    }
    assert expected_keys.issubset(cells.keys())
    assert cells["cor_2h_when_lead"] == "3m (1.3:3.7)"
    assert cells["cor_2h_when_0_0"] == "1m (3.0:2.0)"
    assert cells["cor_2h_when_trail"] == "3m (4.7:1.3)"

    row_keys = {k for _, _, k in _STATS_ROWS if k}
    assert expected_keys.issubset(row_keys)
