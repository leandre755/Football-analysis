"""Unit tests for MatchIndexEngine (55/32/13) and CLI match-visuals / one-shot."""

from __future__ import annotations

import json
from pathlib import Path

from football_analysis.collectors import cli
from football_analysis.collectors.sport.match_index_engine import MatchIndexEngine, TeamStats


def test_match_index_engine_calibrated_tottenham_fulham() -> None:
    tott = TeamStats(
        name="Tottenham Hotspur",
        league="Premier League",
        all_p=12,
        all_gf=14,
        all_ga=11,
        all_pts=18,
        home_p=6,
        home_gf=9,
        home_ga=6,
        home_pts=10,
        away_p=6,
        away_gf=5,
        away_ga=5,
        away_pts=8,
        form_p=6,
        form_gf=11,
        form_ga=2,
        form_pts=15,
    )
    fulham = TeamStats(
        name="Fulham",
        league="Premier League",
        all_p=12,
        all_gf=12,
        all_ga=15,
        all_pts=11,
        home_p=6,
        home_gf=8,
        home_ga=10,
        home_pts=5,
        away_p=6,
        away_gf=4,
        away_ga=5,
        away_pts=6,
        form_p=6,
        form_gf=6,
        form_ga=5,
        form_pts=9,
    )
    pred = MatchIndexEngine().compute_prediction(tott, fulham)
    assert pred.is_valid is True
    assert pred.expected_goals_home == 1.20
    assert pred.expected_goals_away == 0.85
    assert pred.index == 0.70
    assert (pred.prob_home, pred.prob_draw, pred.prob_away) == (44, 27, 29)


def test_cli_match_visuals_and_one_shot_dispatch(monkeypatch, capsys, tmp_path: Path) -> None:
    monkeypatch.setattr(
        cli,
        "generate_boussole_and_index_visuals",
        lambda *a, **kw: {"index_val": 0.70, "index_source": "vitibet.com (direct)"},
    )
    rc1 = cli.main(
        [
            "match-visuals",
            "--home-id",
            "8586",
            "--away-id",
            "9879",
            "--cutoff-utc",
            "2026-12-03T05:00:00Z",
            "--out-dir",
            str(tmp_path),
            "--prefix",
            "01_test",
        ]
    )
    assert rc1 == 0
    out1 = json.loads(capsys.readouterr().out)
    assert out1["index_val"] == 0.70

    monkeypatch.setattr(
        cli,
        "collect_match_one_shot",
        lambda *a, **kw: {"match": "A vs B", "steps": {"base_planches": ["a.png"]}},
    )
    rc2 = cli.main(
        [
            "one-shot",
            "--home-id",
            "8586",
            "--away-id",
            "9879",
            "--cutoff-utc",
            "2026-12-03T05:00:00Z",
            "--out-dir",
            str(tmp_path),
            "--prefix",
            "01_test",
        ]
    )
    assert rc2 == 0
    out2 = json.loads(capsys.readouterr().out)
    assert out2["match"] == "A vs B"
