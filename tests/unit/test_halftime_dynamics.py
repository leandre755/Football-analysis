"""Unit tests for inter-half dynamics, `6` × `15`-min bands, `0 - 0` HT state & bench impact."""

from __future__ import annotations

from football_analysis.collectors.sport.halftime_dynamics import parse_half_period_stats
from football_analysis.collectors.sport.halftime_summary import (
    extract_interhalf_facts,
    summarize_halftime_dynamics,
)
from football_analysis.collectors.sport.prematch_stats_extractor import (
    MatchRecord,
    parse_match_record,
)
from football_analysis.collectors.sport.prematch_visuals import _rank_key
from football_analysis.collectors.sport.score_distribution import (
    HalftimeStateFeedback,
    ScenarioAdjustment,
    TeamHalfRates,
    compute_score_distribution,
    derive_halftime_feedback,
    format_distribution_markdown,
)


def _make_rec(
    idx: int,
    *,
    is_home: bool,
    h1_gf: int,
    h1_ga: int,
    h2_gf: int,
    h2_ga: int,
    bench_gf: int = 0,
    sub_min: int | None = 62,
) -> MatchRecord:
    return MatchRecord(
        match_id=str(500 + idx),
        utc_time=f"2026-11-{idx:02d}T19:00:00Z",
        is_home=is_home,
        opponent=f"Opp{idx}",
        gf=h1_gf + h2_gf,
        ga=h1_ga + h2_ga,
        h1_gf=h1_gf,
        h1_ga=h1_ga,
        h2_gf=h2_gf,
        h2_ga=h2_ga,
        corners_for=6,
        corners_against=4,
        yellow_for=2,
        red_for=0,
        red_against=0,
        fouls_for=11,
        fouls_against=12,
        big_chances_for=3,
        big_chances_against=1,
        h1_xg_for=1.10,
        h1_xg_against=0.35,
        h2_xg_for=0.65,
        h2_xg_against=0.40,
        h1_bc_for=2,
        h1_bc_against=0,
        h2_bc_for=1,
        h2_bc_against=1,
        h1_shots_for=7,
        h1_shots_against=3,
        h2_shots_for=8,
        h2_shots_against=4,
        h1_sot_for=3,
        h1_sot_against=1,
        h2_sot_for=3,
        h2_sot_against=1,
        h1_cor_for=4,
        h1_cor_against=2,
        h2_cor_for=2,
        h2_cor_against=2,
        goals_15m=(
            (1 if h1_gf > 0 else 0, 0),
            (0, 0),
            (max(0, h1_gf - 1), h1_ga),
            (0, 0),
            (0, 0),
            (h2_gf, h2_ga),
        ),
        shots_15m=((2, 1), (2, 1), (3, 1), (2, 1), (3, 1), (3, 2)),
        chances_15m=((1, 0), (0, 0), (1, 0), (0, 0), (0, 0), (1, 1)),
        first_tactical_sub_min=sub_min,
        halftime_subs=1 if sub_min == 45 else 0,
        bench_gf=bench_gf,
        bench_ga=0,
    )


def test_parse_half_period_6_bands_shotmap_null_xg_header_and_bench_goals() -> None:
    raw = {
        "general": {"matchId": "777"},
        "header": {
            "teams": [{"id": 1, "name": "Grimsby"}, {"id": 2, "name": "Colchester"}],
            "status": {"utcTime": "2026-12-01T19:45:00Z", "scoreStr": "2 - 1"},
        },
        "content": {
            "matchFacts": {
                "events": {
                    "events": [
                        {"type": "Goal", "time": 12, "isHome": False, "playerId": 99},
                        {
                            "type": "Substitution",
                            "time": 45,
                            "overloadTime": 3,
                            "isHome": True,
                            "swap": [
                                {"id": "50", "name": "StoppageInj"},
                                {"id": "51", "name": "Out"},
                            ],
                        },
                        {"type": "Half", "halfStrShort": "HT"},
                        {
                            "type": "Substitution",
                            "time": 66,
                            "isHome": True,
                            "swap": [
                                {"id": "101", "name": "Josh Andrews"},
                                {"id": "102", "name": "Andy Cook"},
                            ],
                        },
                        {
                            "type": "Goal",
                            "time": 68,
                            "isHome": True,
                            "ownGoal": True,
                            "playerId": 50,
                        },
                        {"type": "Goal", "time": 82, "isHome": True, "playerId": 101},
                    ]
                }
            },
            "shotmap": {
                "shots": [
                    {"min": 12, "period": "FirstHalf", "teamId": 2, "expectedGoals": 0.35},
                    {"min": 22, "period": "FirstHalf", "teamId": 1, "expectedGoals": 0.08},
                    {"min": 45, "period": "FirstHalf", "teamId": 1, "expectedGoals": 0.42},
                    {"min": 55, "period": "SecondHalf", "teamId": 1, "expectedGoals": 0.11},
                    {"min": 68, "period": "SecondHalf", "teamId": 2, "isOwnGoal": True},
                    {"min": 82, "period": "SecondHalf", "teamId": 1, "expectedGoals": 0.51},
                ]
            },
            "stats": {
                "Periods": {
                    "All": {"stats": []},
                    "FirstHalf": {
                        "stats": [
                            {
                                "stats": [
                                    {"key": "expected_goals", "stats": [None, None]},
                                    {"key": "expected_goals", "stats": ["0.95", "0.42"]},
                                    {"key": "big_chance", "stats": [1, 1]},
                                    {"key": "total_shots", "stats": [6, 2]},
                                    {"key": "ShotsOnTarget", "stats": [2, 1]},
                                    {"key": "corners", "stats": [5, 2]},
                                ]
                            }
                        ]
                    },
                    "SecondHalf": {
                        "stats": [
                            {
                                "stats": [
                                    {"key": "expected_goals", "stats": ["1.38", "0.18"]},
                                    {"key": "big_chance", "stats": [3, 0]},
                                    {"key": "total_shots", "stats": [11, 4]},
                                    {"key": "ShotsOnTarget", "stats": [2, 2]},
                                    {"key": "corners", "stats": [3, 2]},
                                ]
                            }
                        ]
                    },
                }
            },
        },
    }
    rec = parse_match_record(raw, team_id=1)
    assert (rec.h1_xg_for, rec.h1_xg_against) == (0.95, 0.42)
    assert (rec.h2_xg_for, rec.h2_xg_against) == (1.38, 0.18)
    assert (rec.h1_shots_for, rec.h2_shots_for) == (6, 11)
    assert (rec.h1_cor_for, rec.h2_cor_for) == (5, 3)
    # 6 goal bands: 12' away -> band 0 (0, 1); 68' home -> band 4 (1, 0); 82' home -> band 5 (1, 0)
    assert rec.goals_15m == ((0, 1), (0, 0), (0, 0), (0, 0), (1, 0), (1, 0))
    # 6 shotmap bands (own goal at 68' excluded):
    assert rec.shots_15m == ((0, 1), (1, 0), (1, 0), (1, 0), (0, 0), (1, 0))
    assert rec.chances_15m == ((0, 1), (0, 0), (1, 0), (0, 0), (0, 0), (1, 0))
    assert rec.first_tactical_sub_min == 66
    assert rec.halftime_subs == 0
    assert rec.bench_gf == 1
    assert rec.bench_ga == 0


def test_missing_half_periods_returns_honest_nulls() -> None:
    hp = parse_half_period_stats({"content": {}}, is_home=True, team_id=1)
    assert hp.h1_xg_for is None
    assert hp.shots_15m is None
    assert hp.first_tactical_sub_min is None
    assert summarize_halftime_dynamics([]) == {}


def test_state_feedback_discriminates_lockdown_0_0_and_collapse_vs_control() -> None:
    home = TeamHalfRates(name="LutonHome", h1_gf=1.20, h1_ga=0.35, h2_gf=0.90, h2_ga=0.45)
    away = TeamHalfRates(name="Visitor", h1_gf=0.35, h1_ga=1.10, h2_gf=0.45, h2_ga=0.90)

    indep = compute_score_distribution(home, away)
    assert abs(sum(p for _, p in indep.mt_fin_top) - 1.0) < 1e-6
    assert abs(sum(p for _, p in indep.h1_h2_top) - 1.0) < 1e-6

    lockdown = compute_score_distribution(
        home,
        away,
        ScenarioAdjustment(
            label="Verrouillage à 1-0 / 2-0 et accélération après 0-0",
            state_feedback=HalftimeStateFeedback(
                lead_home_h2_mult=0.65,
                trail_away_h2_mult=0.70,
                zero_zero_home_h2_mult=1.35,
                zero_zero_away_h2_mult=0.75,
            ),
        ),
    )
    assert dict(lockdown.h1_h2_top)["V1 / X"] > dict(indep.h1_h2_top)["V1 / X"]
    assert dict(lockdown.h1_h2_top)["X / V1"] > dict(indep.h1_h2_top)["X / V1"]

    collapse = compute_score_distribution(
        home,
        away,
        ScenarioAdjustment(
            label="Recul subi en menant",
            state_feedback=HalftimeStateFeedback(lead_home_h2_mult=0.65, trail_away_h2_mult=1.45),
        ),
    )
    assert dict(collapse.h1_h2_top)["V1 / V2"] > dict(indep.h1_h2_top)["V1 / V2"]

    md = format_distribution_markdown(lockdown)
    assert "Rythme inter-mi-temps" in md
    assert "xG" not in md
    assert "BTTS" not in md


def test_derive_feedback_0_0_state_and_facts_zero_banned_acronyms() -> None:
    recs = [
        _make_rec(1, is_home=True, h1_gf=2, h1_ga=0, h2_gf=0, h2_ga=0, bench_gf=1),
        _make_rec(2, is_home=True, h1_gf=1, h1_ga=0, h2_gf=0, h2_ga=0, bench_gf=1),
        _make_rec(3, is_home=False, h1_gf=1, h1_ga=0, h2_gf=0, h2_ga=0, bench_gf=1),
        _make_rec(4, is_home=True, h1_gf=0, h1_ga=0, h2_gf=2, h2_ga=0, bench_gf=1),
        _make_rec(5, is_home=True, h1_gf=0, h1_ga=0, h2_gf=2, h2_ga=0, bench_gf=0),
        _make_rec(6, is_home=False, h1_gf=0, h1_ga=0, h2_gf=1, h2_ga=0, bench_gf=0),
    ]
    fb = derive_halftime_feedback(recs, recs)
    assert fb.lead_home_h2_mult < 1.0
    assert fb.zero_zero_home_h2_mult > 1.0
    summary = summarize_halftime_dynamics(recs)
    assert summary["h2_when_0_0"].startswith("3m (3-0-0")
    assert "/" in summary["shots_15m_h1"]
    assert "/" in summary["chances_15m_h1"]
    facts = extract_interhalf_facts("Club Test", recs, venue_is_home=True)
    assert len(facts) >= 3
    for f in facts:
        for banned in ("xG", "npxG", "BTTS", "xGOT", "ppm", "XI-Type"):
            assert banned not in f["fact"]
            assert banned not in f["why"]
    # Away team that collapses defensively when leading at HT (0:6 in 3 matches) boosts trail_home
    away_fragile_lead = [
        _make_rec(1, is_home=False, h1_gf=1, h1_ga=0, h2_gf=0, h2_ga=2),
        _make_rec(2, is_home=False, h1_gf=1, h1_ga=0, h2_gf=0, h2_ga=2),
        _make_rec(3, is_home=False, h1_gf=1, h1_ga=0, h2_gf=0, h2_ga=2),
        _make_rec(4, is_home=False, h1_gf=0, h1_ga=0, h2_gf=1, h2_ga=0),
    ]
    fb_mirror = derive_halftime_feedback(recs, away_fragile_lead)
    assert fb_mirror.trail_home_h2_mult > fb.trail_home_h2_mult
    # Large n=6 lockdown on home lead is not flipped > 1.0 by a tiny n=2 noisy away trail outlier
    home_6_lock = [
        _make_rec(i, is_home=True, h1_gf=1, h1_ga=0, h2_gf=0, h2_ga=1) for i in range(1, 7)
    ] + [_make_rec(7, is_home=True, h1_gf=0, h1_ga=0, h2_gf=3, h2_ga=0)]
    away_2_noisy = [
        _make_rec(1, is_home=False, h1_gf=0, h1_ga=1, h2_gf=0, h2_ga=3),
        _make_rec(2, is_home=False, h1_gf=0, h1_ga=1, h2_gf=0, h2_ga=3),
        _make_rec(3, is_home=False, h1_gf=0, h1_ga=0, h2_gf=1, h2_ga=0),
        _make_rec(4, is_home=False, h1_gf=0, h1_ga=0, h2_gf=1, h2_ga=0),
    ]
    assert derive_halftime_feedback(home_6_lock, away_2_noisy).lead_home_h2_mult < 1.0
    assert _rank_key({"num": "0:4"}) == 8.0
