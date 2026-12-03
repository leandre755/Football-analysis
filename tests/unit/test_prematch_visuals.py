"""Unit tests for mandatory 3-image pre-match stats & causal facts generator."""

from __future__ import annotations

import json
import struct
from pathlib import Path

from football_analysis.collectors.sport.prematch_stats_extractor import (
    MatchRecord,
    extract_causal_facts,
    load_team_competition_records,
    parse_match_record,
    summarize_split,
)
from football_analysis.collectors.sport.prematch_visuals import (
    render_facts_png,
    render_team_stats_png,
)


def _sample_record(
    idx: int,
    *,
    is_home: bool,
    gf: int,
    ga: int,
    h1_gf: int,
    h1_ga: int,
    corners_for: int = 7,
    yellow_for: int = 3,
) -> MatchRecord:
    return MatchRecord(
        match_id=str(100 + idx),
        utc_time=f"2026-10-{10 + idx:02d}T18:00:00Z",
        is_home=is_home,
        opponent=f"Adv{idx}",
        gf=gf,
        ga=ga,
        h1_gf=h1_gf,
        h1_ga=h1_ga,
        h2_gf=gf - h1_gf,
        h2_ga=ga - h1_ga,
        corners_for=corners_for,
        corners_against=4,
        yellow_for=yellow_for,
        red_for=0,
        red_against=0,
        fouls_for=13,
        fouls_against=11,
        big_chances_for=3,
        big_chances_against=2,
    )


def test_parse_match_record_splits_halves_and_stats() -> None:
    raw = {
        "general": {"matchId": "9001"},
        "header": {
            "teams": [{"id": 10, "name": "Club A"}, {"id": 20, "name": "Club B"}],
            "status": {"utcTime": "2026-11-01T19:00:00Z", "scoreStr": "1 - 3"},
        },
        "content": {
            "matchFacts": {
                "events": {
                    "events": [
                        {"type": "Goal", "isHome": False, "time": 22},
                        {"type": "Half", "halfStrShort": "HT"},
                        {"type": "Goal", "isHome": True, "time": 55},
                        {"type": "Goal", "isHome": False, "time": 70},
                        {"type": "Goal", "isHome": False, "time": 88},
                        {"type": "Card", "card": "Red", "isHome": True, "time": 75},
                    ]
                }
            },
            "stats": {
                "Periods": {
                    "All": {
                        "stats": [
                            {
                                "stats": [
                                    {"key": "corners", "stats": [4, 8]},
                                    {"key": "yellow_cards", "stats": [2, 3]},
                                    {"key": "fouls", "stats": [14, 9]},
                                    {"key": "big_chance", "stats": [1, 5]},
                                ]
                            }
                        ]
                    }
                }
            },
        },
    }
    rec_away = parse_match_record(raw, team_id=20)
    assert not rec_away.is_home
    assert (rec_away.gf, rec_away.ga) == (3, 1)
    assert (rec_away.h1_gf, rec_away.h1_ga) == (1, 0)
    assert (rec_away.h2_gf, rec_away.h2_ga) == (2, 1)
    assert (rec_away.corners_for, rec_away.corners_against) == (8, 4)
    assert (rec_away.big_chances_for, rec_away.big_chances_against) == (5, 1)
    assert rec_away.red_against == 1


def test_cutoff_handles_millisecond_iso_suffix_without_leak(tmp_path: Path) -> None:
    """Ensure `19:30:00.000Z` is NOT treated as `< 19:30:00Z`."""
    team_payload = {
        "details": {"name": "TestFC"},
        "fixtures": {
            "allFixtures": {
                "fixtures": [
                    {
                        "id": "1",
                        "tournament": {"name": "Ligue 1"},
                        "status": {"finished": True, "utcTime": "2026-11-10T18:00:00.000Z"},
                    },
                    {
                        "id": "2",
                        "tournament": {"name": "Coupe"},
                        "status": {"finished": True, "utcTime": "2026-11-21T18:00:00.000Z"},
                    },
                    {
                        "id": "3",
                        "tournament": {"name": "Ligue 1"},
                        "status": {"finished": True, "utcTime": "2026-11-27T19:30:00.000Z"},
                    },
                ]
            }
        },
    }
    (tmp_path / "team_55.json").write_text(json.dumps(team_payload), encoding="utf-8")
    m1 = {
        "general": {"matchId": "1"},
        "header": {
            "teams": [{"id": 55, "name": "TestFC"}, {"id": 99, "name": "Opp"}],
            "status": {"utcTime": "2026-11-10T18:00:00.000Z", "scoreStr": "2 - 1"},
        },
        "content": {},
    }
    (tmp_path / "match_1.json").write_text(json.dumps(m1), encoding="utf-8")
    # Auto-detection must pick the target match (`Ligue 1`), NOT the recent `Coupe` tie.
    tname, comp, recs = load_team_competition_records(
        55, cutoff_utc="2026-11-27T19:30:00Z", competition_name=None, cache_dir=tmp_path
    )
    assert tname == "TestFC"
    assert comp == "Ligue 1"
    assert [r.match_id for r in recs] == ["1"]


def test_splits_facts_why_and_png_rendering(tmp_path: Path) -> None:
    recs = [
        _sample_record(1, is_home=False, gf=1, ga=2, h1_gf=1, h1_ga=1),
        _sample_record(2, is_home=False, gf=3, ga=2, h1_gf=1, h1_ga=1),
        _sample_record(3, is_home=False, gf=1, ga=3, h1_gf=1, h1_ga=1),
        _sample_record(4, is_home=True, gf=2, ga=1, h1_gf=0, h1_ga=1),
        _sample_record(5, is_home=True, gf=1, ga=2, h1_gf=1, h1_ga=0),
        _sample_record(6, is_home=False, gf=2, ga=2, h1_gf=1, h1_ga=1),
    ]
    away_s = summarize_split([r for r in recs if not r.is_home])
    assert away_s["btts"] == "100 %"
    assert away_s["h1_any"] == "100 %"
    assert away_s["h1_sc_conc"] == "100 % / 100 %"

    facts = extract_causal_facts("Borussia Mönchengladbach", recs, venue_is_home=False)
    assert len(facts) >= 5
    assert all(f["why"].startswith("Pourquoi :") for f in facts)
    assert all("BTTS" not in f["fact"] for f in facts)

    p_facts = render_facts_png(
        "Werder Bremen", "Borussia Mönchengladbach", "Bundesliga", facts, tmp_path / "f1.png"
    )
    p_stats = render_team_stats_png(
        "Borussia Mönchengladbach", "EXTÉRIEUR", "Bundesliga", recs, tmp_path / "f2.png"
    )
    for p in (p_facts, p_stats):
        b = p.read_bytes()
        assert b[:8] == b"\x89PNG\r\n\x1a\n"
        w, h = struct.unpack(">II", b[16:24])
        assert w >= 1200 and h >= 700
