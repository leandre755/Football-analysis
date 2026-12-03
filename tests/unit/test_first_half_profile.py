"""Unit tests for `1re` mi-temps regimes, `0 - 0` AND-gate conjunction, PNG cells & compass."""

from __future__ import annotations

import math

from football_analysis.collectors.sport.first_half_profile import (
    classify_team_h1_regime,
    derive_first_half_profile,
    extract_first_half_facts,
)
from football_analysis.collectors.sport.halftime_summary import summarize_halftime_dynamics
from football_analysis.collectors.sport.prematch_stats_extractor import (
    MatchRecord,
    parse_match_record,
)
from football_analysis.collectors.sport.score_distribution import (
    ScenarioAdjustment,
    TeamHalfRates,
    compute_score_distribution,
    format_distribution_markdown,
)


def _rec(
    idx: int,
    *,
    is_home: bool,
    h1_gf: int,
    h1_ga: int,
    g_0_15: tuple[int, int] = (0, 0),
    g_16_30: tuple[int, int] = (0, 0),
    g_31_45: tuple[int, int] = (0, 0),
    h1_first_goal: int = 0,
) -> MatchRecord:
    return MatchRecord(
        match_id=str(1000 + idx),
        utc_time=f"2026-11-{idx:02d}T19:00:00Z",
        is_home=is_home,
        opponent=f"Opp{idx}",
        gf=h1_gf + 1,
        ga=h1_ga,
        h1_gf=h1_gf,
        h1_ga=h1_ga,
        h2_gf=1,
        h2_ga=0,
        corners_for=5,
        corners_against=4,
        yellow_for=2,
        red_for=0,
        red_against=0,
        fouls_for=10,
        fouls_against=11,
        big_chances_for=2,
        big_chances_against=1,
        h1_xg_for=0.90 if h1_gf > 0 else 0.35,
        h1_xg_against=0.80 if h1_ga > 0 else 0.30,
        h2_xg_for=0.80,
        h2_xg_against=0.40,
        h1_bc_for=1,
        h1_bc_against=1,
        h2_bc_for=1,
        h2_bc_against=0,
        h1_shots_for=7,
        h1_shots_against=4,
        h2_shots_for=6,
        h2_shots_against=5,
        h1_sot_for=3,
        h1_sot_against=1,
        h2_sot_for=2,
        h2_sot_against=2,
        h1_cor_for=3,
        h1_cor_against=2,
        h2_cor_for=2,
        h2_cor_against=2,
        goals_15m=(g_0_15, g_16_30, g_31_45, (0, 0), (1, 0), (0, 0)),
        shots_15m=((2, 1), (2, 1), (3, 2), (2, 1), (2, 2), (2, 2)),
        chances_15m=((1, 0), (0, 0), (0, 1), (0, 0), (1, 0), (0, 0)),
        h1_first_goal=h1_first_goal,
        first_tactical_sub_min=62,
        halftime_subs=0,
        bench_gf=0,
        bench_ga=0,
    )


def test_parse_match_record_first_goal_and_markerless_second_half_guard() -> None:
    raw = {
        "general": {"matchId": "901"},
        "header": {
            "teams": [{"id": 10, "name": "Home"}, {"id": 20, "name": "Away"}],
            "status": {"utcTime": "2026-11-20T19:45:00Z", "scoreStr": "1 - 1"},
        },
        "content": {
            "matchFacts": {
                "events": {
                    # Markerless payload: 18' away goal is 1H, 68' home goal is 2H (>45)
                    "events": [
                        {"type": "Goal", "time": 18, "isHome": False, "playerId": 7},
                        {"type": "Goal", "time": 68, "isHome": True, "playerId": 9},
                    ]
                }
            },
            "stats": {"Periods": {}},
        },
    }
    rec_h = parse_match_record(raw, team_id=10)
    rec_a = parse_match_record(raw, team_id=20)
    assert (rec_h.h1_gf, rec_h.h1_ga, rec_h.h2_gf, rec_h.h2_ga) == (0, 1, 1, 0)
    assert rec_h.h1_first_goal == -1
    assert rec_a.h1_first_goal == 1


def test_summarize_halftime_dynamics_exposes_5_new_h1_cells() -> None:
    recs = [
        _rec(1, is_home=True, h1_gf=1, h1_ga=0, g_0_15=(1, 0), h1_first_goal=1),
        _rec(2, is_home=True, h1_gf=0, h1_ga=0),
        _rec(3, is_home=True, h1_gf=0, h1_ga=2, g_16_30=(0, 2), h1_first_goal=-1),
        _rec(4, is_home=True, h1_gf=2, h1_ga=0, g_0_15=(1, 0), g_31_45=(1, 0), h1_first_goal=1),
    ]
    cells = summarize_halftime_dynamics(recs)
    assert cells["h1_wdl"] == "2 - 1 - 1"
    assert cells["h1_0_0"] == "1/4 (25 %)"
    assert cells["h1_first_goal"] == "2 : 1"
    assert cells["h1_last3"] == "0-0 | 0-2 | 2-0"
    assert cells["h1_h2_shots_ag"] == "4.0(1.0) | 5.0(2.0)"


def test_and_gate_zero_zero_conjunction_and_regime_classification() -> None:
    # Home sprinter (0/6 0-0, 7 goals in 1'-30') vs Away locker (5/6 0-0)
    sprinter = [
        _rec(i, is_home=True, h1_gf=1, h1_ga=0, g_0_15=(1, 0), h1_first_goal=1) for i in range(1, 7)
    ]
    locker_away = [_rec(i, is_home=False, h1_gf=0, h1_ga=0) for i in range(1, 6)] + [
        _rec(6, is_home=False, h1_gf=0, h1_ga=1, g_31_45=(0, 1), h1_first_goal=-1)
    ]
    locker_home = [_rec(i, is_home=True, h1_gf=0, h1_ga=0) for i in range(1, 6)] + [
        _rec(6, is_home=True, h1_gf=1, h1_ga=0, g_31_45=(1, 0), h1_first_goal=1)
    ]

    assert classify_team_h1_regime(sprinter, True) == "Sprinter d'entame (1'-30')"
    assert classify_team_h1_regime(locker_away, False) == "Verrou frais (0 - 0 fréquent)"

    # AND-gate check 1: Sprinter vs Locker MUST NOT boost 0-0 above 1.0!
    prof_mixed = derive_first_half_profile(sprinter, locker_away)
    assert prof_mixed.zero_lock_mult <= 1.0

    # AND-gate check 2: Locker vs Locker MUST boost 0-0 above 1.0!
    prof_locked = derive_first_half_profile(locker_home, locker_away)
    assert prof_locked.zero_lock_mult > 1.08

    facts = extract_first_half_facts("Stevenage", locker_away, venue_is_home=False)
    assert any("fermées à 0 - 0" in f["fact"] for f in facts)


def test_score_distribution_zero_mult_normalization_and_french_issue_pause() -> None:
    h = TeamHalfRates("Barnet", h1_gf=0.95, h1_ga=0.45, h2_gf=1.10, h2_ga=0.55)
    a = TeamHalfRates("Rotherham", h1_gf=0.15, h1_ga=0.80, h2_gf=0.60, h2_ga=0.95)
    base = compute_score_distribution(h, a)
    opened = compute_score_distribution(
        h, a, ScenarioAdjustment(label="Ouvert", first_half_zero_mult=0.80)
    )
    assert math.isclose(sum(opened.h1_1x2), 1.0, rel_tol=1e-9, abs_tol=1e-9)
    assert math.isclose(sum(opened.ft_1x2), 1.0, rel_tol=1e-9, abs_tol=1e-9)
    assert opened.h1_zero_zero < base.h1_zero_zero
    assert opened.h1_1x2[0] > base.h1_1x2[0]

    md = format_distribution_markdown(opened)
    assert "Issue pause (`1 / N / 2`)" in md
    for banned in ("xG", "npxG", "BTTS", "xGOT", "ppm", "XI-Type"):
        assert banned not in md


def test_monotonic_extreme_p00_bounds_and_venue_and_gate_guards() -> None:
    # Defect #1 regression: 0-goal teams (p00 ~ 0.9608) with mult > 1 MUST NOT drop to 0.78!
    z_h = TeamHalfRates("ZeroH", 0.0, 0.0, 0.0, 0.0)
    z_a = TeamHalfRates("ZeroA", 0.0, 0.0, 0.0, 0.0)
    d_base_z = compute_score_distribution(z_h, z_a)
    d_lock_z = compute_score_distribution(z_h, z_a, ScenarioAdjustment(first_half_zero_mult=1.26))
    assert d_lock_z.h1_zero_zero >= d_base_z.h1_zero_zero

    # High-scoring teams (p00 ~ 0.026) with mult < 1 MUST NOT rise to 0.03!
    hi_h = TeamHalfRates("HiH", 2.2, 2.0, 1.5, 1.5)
    hi_a = TeamHalfRates("HiA", 2.2, 2.0, 1.5, 1.5)
    d_base_hi = compute_score_distribution(hi_h, hi_a)
    d_open_hi = compute_score_distribution(
        hi_h, hi_a, ScenarioAdjustment(first_half_zero_mult=0.76)
    )
    assert d_open_hi.h1_zero_zero <= d_base_hi.h1_zero_zero

    # Defect #2 regression: 0/6 home 0-0 + 3/3 recent away 0-0 MUST keep zero_lock_mult <= 1.0!
    home_open_away_locked = [
        _rec(i, is_home=True, h1_gf=1, h1_ga=0, g_0_15=(1, 0), h1_first_goal=1) for i in range(1, 7)
    ] + [_rec(i, is_home=False, h1_gf=0, h1_ga=0) for i in range(7, 10)]
    away_wall = [_rec(i, is_home=False, h1_gf=0, h1_ga=0) for i in range(1, 7)]
    prof_off_venue = derive_first_half_profile(home_open_away_locked, away_wall)
    assert prof_off_venue.zero_lock_mult <= 1.0

    # Defect #3 regression: < 3 venue matches returns neutral 1.0 multipliers!
    short_home = [
        _rec(1, is_home=True, h1_gf=0, h1_ga=0),
        _rec(2, is_home=True, h1_gf=0, h1_ga=0),
        _rec(3, is_home=False, h1_gf=1, h1_ga=0),
        _rec(4, is_home=False, h1_gf=1, h1_ga=0),
    ]
    prof_short = derive_first_half_profile(short_home, away_wall)
    assert (prof_short.home_h1_mult, prof_short.away_h1_mult, prof_short.zero_lock_mult) == (
        1.0,
        1.0,
        1.0,
    )
