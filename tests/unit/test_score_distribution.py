"""Unit tests for the Branch A score-distribution compass."""

from __future__ import annotations

import pytest

from football_analysis.collectors.sport.score_distribution import (
    ScenarioAdjustment,
    TeamHalfRates,
    compute_score_distribution,
    format_distribution_markdown,
)


def test_neutral_distribution_sums_and_anti_lissage_tail() -> None:
    inter = TeamHalfRates(name="Inter", h1_gf=1.33, h1_ga=0.50, h2_gf=1.83, h2_ga=0.67)
    genoa = TeamHalfRates(name="Genoa", h1_gf=0.80, h1_ga=0.80, h2_gf=0.20, h2_ga=0.40)

    neutral = compute_score_distribution(inter, genoa)
    assert abs(sum(neutral.h1_1x2) - 1.0) < 1e-6
    assert abs(sum(neutral.ft_1x2) - 1.0) < 1e-6
    assert abs(sum(neutral.home_h1_probs.values()) - 1.0) < 1e-6
    assert abs(sum(neutral.away_ft_probs.values()) - 1.0) < 1e-6
    assert neutral.h1_home_2_plus > 0.25

    boosted = compute_score_distribution(
        inter,
        genoa,
        ScenarioAdjustment(label="H-1 Thuram+Lautaro sans Østigård", home_h1_mult=1.35),
    )
    assert boosted.h1_home_2_plus > neutral.h1_home_2_plus
    assert boosted.exp_h1[0] > neutral.exp_h1[0]


def test_invalid_multiplier_raises() -> None:
    a = TeamHalfRates(name="A", h1_gf=0.5, h1_ga=0.5, h2_gf=0.5, h2_ga=0.5)
    b = TeamHalfRates(name="B", h1_gf=0.5, h1_ga=0.5, h2_gf=0.5, h2_ga=0.5)
    with pytest.raises(ValueError, match="strictly positive"):
        compute_score_distribution(a, b, ScenarioAdjustment(home_h1_mult=0.0))


def test_markdown_formatting_has_zero_odds() -> None:
    a = TeamHalfRates(name="Nice", h1_gf=1.17, h1_ga=0.83, h2_gf=0.83, h2_ga=0.50)
    b = TeamHalfRates(name="Troyes", h1_gf=0.20, h1_ga=0.60, h2_gf=0.00, h2_ga=0.60)
    md = format_distribution_markdown(compute_score_distribution(a, b))
    assert "Boussole de distribution" in md
    assert "1re mi-temps" in md
    assert "1xBet" not in md
