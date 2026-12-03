"""Unit tests for Players to watch (xG Stat) pre-match cards and Markdown sheets."""

from __future__ import annotations

from pathlib import Path

import pytest
from PIL import Image

from football_analysis.collectors.sport.players_to_watch import generate_players_to_watch
from football_analysis.collectors.sport.xgstat_client import MAX_TEAMS_LIMIT, resolve_team_slug
from football_analysis.collectors.sport.xgstat_metrics import (
    build_window_player,
    rating_to_tier,
)


def _sample_player(name: str, team_id: int, rating: float, xg: float, goals: int) -> dict:
    return {
        "wyId": 1001,
        "firstName": name.split()[0],
        "lastName": name.split()[-1],
        "shortName": name,
        "currentTeamId": team_id,
        "currentTeam": {"name": "Arsenal" if team_id == 1609 else "Brighton"},
        "position": "FW",
        "rating": rating,
        "minutesOnField": 450,
        "goalsTotal": goals,
        "assistsTotal": 1,
        "xGTotal": xg,
        "xATotal": 0.9,
        "xGITotal": xg + 0.9,
        "xGCalcTotal": goals - xg,
        "shotsTotal": 12,
        "form": [
            {
                "dateutc": "2026-11-10T15:00:00Z",
                "opponent": {"name": "Chelsea"},
                "result": "w",
                "position": "FW",
                "minsPlayed": 90,
                "overallRating": 7.6,
                "xG": 0.6,
                "xA": 0.3,
                "xGI": 0.9,
                "positives": [{"eventType": "goals", "count": 1, "impact": 1.0}],
            },
            {
                "dateutc": "2026-12-05T15:00:00Z",
                "opponent": {"name": "Future FC"},
                "result": "w",
                "position": "FW",
                "minsPlayed": 90,
                "overallRating": 9.0,
                "xG": 2.5,
                "xA": 1.0,
                "xGI": 3.5,
                "positives": [{"eventType": "goals", "count": 3, "impact": 3.0}],
            },
        ],
    }


def test_resolve_team_slug_and_rating_tier() -> None:
    assert resolve_team_slug("ARS") == "arsenal"
    assert resolve_team_slug("Man City") == "manchester-city"
    assert resolve_team_slug("PSG") == "paris-saint-germain"
    assert rating_to_tier(8.8, "match") == 1
    assert rating_to_tier(4.0, "match") == 10


def test_cutoff_utc_blocks_future_matches() -> None:
    player = _sample_player("Bukayo Saka", 1609, 7.8, 1.5, 2)
    windowed = build_window_player(player, 5, "trending", cutoff_utc="2026-12-01T00:00:00Z")
    assert len(windowed["form"]) == 1
    assert windowed["goalsTotal"] == 1
    assert abs(windowed["xGTotal"] - 0.6) < 1e-6


def test_generate_players_to_watch_renders_png_and_md_from_cache(tmp_path: Path) -> None:
    cache_dir = tmp_path / "cache"
    out_dir = tmp_path / "out"
    cache_dir.mkdir()
    squads = {
        "arsenal": [_sample_player("Bukayo Saka", 1609, 7.8, 1.8, 3)],
        "brighton": [_sample_player("Kaoru Mitoma", 1651, 7.4, 2.2, 0)],
    }
    import json

    (cache_dir / "xgstat_squads_cache.json").write_text(json.dumps(squads), encoding="utf-8")

    summary = generate_players_to_watch(
        teams=["arsenal", "brighton"],
        output_dir=out_dir,
        cache_dir=cache_dir,
        cutoff_utc="2026-12-01T00:00:00Z",
    )
    assert len(summary["generated"]) == 5
    for item in summary["generated"]:
        png = Path(item["png"])
        md = Path(item["md"])
        assert png.exists() and md.exists()
        with Image.open(png) as img:
            assert img.size == (1093, 667)
        text = md.read_text(encoding="utf-8")
        assert "Double-Aveugle" in text
        assert "Future FC" not in text


def test_max_teams_limit_is_enforced(tmp_path: Path) -> None:
    too_many = [f"team-{idx}" for idx in range(MAX_TEAMS_LIMIT + 1)]
    with pytest.raises(ValueError, match="between 1 and 10"):
        generate_players_to_watch(
            teams=too_many,
            output_dir=tmp_path / "out",
            cache_dir=tmp_path / "cache",
        )
