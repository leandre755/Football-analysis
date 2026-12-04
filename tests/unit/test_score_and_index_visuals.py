"""Unit tests for Branch A score-distribution and MatchIndexEngine PNG visuals."""

from __future__ import annotations

from pathlib import Path

from football_analysis.collectors.sport.match_index_visual import (
    VitibetEntry,
    compute_match_index,
    find_vitibet_entry,
    render_match_index_png,
)
from football_analysis.collectors.sport.prematch_stats_extractor import MatchRecord
from football_analysis.collectors.sport.score_distribution import (
    ScenarioAdjustment,
    TeamHalfRates,
    compute_score_distribution,
    render_score_distribution_png,
)


def _rec(idx: int, is_home: bool, gf: int, ga: int) -> MatchRecord:
    return MatchRecord(
        match_id=f"m{idx}",
        utc_time=f"2026-11-{idx + 1:02d}T15:00:00Z",
        is_home=is_home,
        opponent=f"Opp{idx}",
        gf=gf,
        ga=ga,
        h1_gf=gf // 2,
        h1_ga=ga // 2,
        h2_gf=gf - gf // 2,
        h2_ga=ga - ga // 2,
        corners_for=None,
        corners_against=None,
        yellow_for=None,
        red_for=0,
        red_against=0,
        fouls_for=None,
        fouls_against=None,
        big_chances_for=None,
        big_chances_against=None,
    )


def test_compute_match_index_and_render_png(tmp_path: Path) -> None:
    home_recs = [
        _rec(0, True, 2, 0),
        _rec(1, False, 1, 1),
        _rec(2, True, 3, 1),
        _rec(3, False, 2, 1),
        _rec(4, True, 2, 0),
        _rec(5, False, 1, 0),
    ]
    away_recs = [
        _rec(0, False, 0, 2),
        _rec(1, True, 1, 1),
        _rec(2, False, 1, 2),
        _rec(3, True, 0, 1),
        _rec(4, False, 0, 1),
        _rec(5, True, 1, 2),
    ]

    res = compute_match_index("Home FC", "Away FC", "Test League", home_recs, away_recs)
    assert res.is_valid is True
    assert res.index_val > 1.5
    assert sum(res.probs_1x2) == 100
    assert res.probs_1x2[0] > res.probs_1x2[2]

    out = tmp_path / "index.png"
    render_match_index_png(res, out)
    assert out.exists()
    assert out.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"

    ve = find_vitibet_entry(
        [VitibetEntry(home="Home", away="Away", index_val=1.50, probs_1x2=(55, 24, 21))],
        "Home FC",
        "Away FC",
    )
    assert ve is not None
    res_v = compute_match_index("Home FC", "Away FC", "Test League", home_recs, away_recs, ve)
    assert res_v.index_val == 1.50
    assert res_v.probs_1x2 == (55, 24, 21)
    assert res_v.source == "vitibet.com (direct)"


def test_compute_match_index_invalid_sample() -> None:
    home_recs = [_rec(0, True, 1, 0), _rec(1, False, 0, 1)]
    away_recs = [_rec(0, False, 0, 2), _rec(1, True, 1, 1)]

    res = compute_match_index("Short H", "Short A", "Test League", home_recs, away_recs)
    assert res.is_valid is False
    assert sum(res.probs_1x2) == 100


def test_render_score_distribution_png(tmp_path: Path) -> None:
    home = TeamHalfRates(name="Tottenham Hotspur", h1_gf=0.55, h1_ga=0.25, h2_gf=0.86, h2_ga=0.65)
    away = TeamHalfRates(name="Fulham", h1_gf=0.25, h1_ga=0.55, h2_gf=0.65, h2_ga=0.86)
    neutral = compute_score_distribution(home, away)
    adjusted = compute_score_distribution(
        home,
        away,
        ScenarioAdjustment(label="Équilibré vs Verrou frais", home_h1_mult=1.05),
    )

    out = tmp_path / "scores.png"
    render_score_distribution_png(neutral, adjusted, out)
    assert out.exists()
    assert out.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
