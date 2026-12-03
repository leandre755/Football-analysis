"""Tests unitaires pour le collecteur unifié de statistiques avancées (advanced_stats.py)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from openpyxl import load_workbook

from football_analysis.collectors.core.http_client import FetchOutcome
from football_analysis.collectors.sport import advanced_stats as mod


def test_extract_match_side_stats_computes_tackles_tilt_and_ppda_proxy() -> None:
    payload: dict[str, Any] = {
        "general": {
            "matchId": 999,
            "matchTimeUTCDate": "2026-11-29T12:00:00Z",
            "leagueName": "Premier League",
            "homeTeam": {"id": 8668, "name": "Everton"},
            "awayTeam": {"id": 8650, "name": "Liverpool"},
        },
        "content": {
            "stats": {
                "Periods": {
                    "All": {
                        "stats": [
                            {
                                "title": "Expected goals",
                                "stats": [
                                    {"key": "expected_goals", "stats": ["0.71", "1.49"]},
                                    {
                                        "key": "expected_goals_non_penalty",
                                        "stats": ["0.71", "1.49"],
                                    },
                                    {
                                        "key": "expected_goals_on_target",
                                        "stats": ["0.65", "1.12"],
                                    },
                                ],
                            },
                            {
                                "title": "Passes",
                                "stats": [
                                    {"key": "opposition_half_passes", "stats": ["100", "300"]},
                                    {"key": "own_half_passes", "stats": ["150", "90"]},
                                ],
                            },
                            {
                                "title": "Defence",
                                "stats": [
                                    {"key": "matchstats.headers.tackles", "stats": ["14", "11"]},
                                    {"key": "interceptions", "stats": ["9", "7"]},
                                ],
                            },
                            {
                                "title": "Discipline",
                                "stats": [{"key": "fouls", "stats": ["12", "7"]}],
                            },
                        ]
                    }
                }
            }
        },
    }
    row = mod._extract_match_side_stats(payload, 8650)
    assert row is not None
    assert row["side"] == "Exterieur"
    assert row["opponent"] == "Everton"
    assert row["xG"] == 1.49
    assert row["npxG"] == 1.49
    assert row["xGOT_PSxG"] == 1.12
    assert row["tackles_plus_interceptions"] == 18.0
    assert row["opp_half_tilt_pct"] == 75.0
    assert row["ppda_proxy"] == 6.0


def test_collect_advanced_stats_unified_team_with_cutoff_and_gk(
    tmp_path: Path, monkeypatch: Any
) -> None:
    monkeypatch.setattr(
        mod,
        "_resolve_fotmob_entity",
        lambda q, entity_type="team": ("8650", "Liverpool", None),
    )

    team_payload = {
        "overview": {"lastLineupStats": {"tournamentName": "Premier League"}},
        "fixtures": {
            "allFixtures": {
                "fixtures": [
                    {
                        "id": 101,
                        "tournament": {"name": "Premier League"},
                        "status": {"finished": True, "utcTime": "2026-11-22T16:30:00Z"},
                    },
                    {
                        "id": 102,
                        "tournament": {"name": "Premier League"},
                        "status": {"finished": True, "utcTime": "2026-11-29T12:00:00Z"},
                    },
                ]
            }
        },
    }
    match_101 = {
        "general": {
            "matchId": 101,
            "matchTimeUTCDate": "2026-11-22T16:30:00Z",
            "leagueName": "Premier League",
            "homeTeam": {"id": 8650, "name": "Liverpool"},
            "awayTeam": {"id": 10260, "name": "Man United"},
        },
        "content": {
            "stats": {
                "Periods": {
                    "All": {
                        "stats": [
                            {
                                "title": "Expected goals",
                                "stats": [{"key": "expected_goals", "stats": ["2.10", "0.80"]}],
                            }
                        ]
                    }
                }
            },
            "lineup": {
                "homeTeam": {
                    "starters": [
                        {"id": 319784, "name": "Alisson Becker", "positionId": 11},
                        {
                            "id": 1021382,
                            "name": "Florian Wirtz",
                            "positionId": 75,
                            "performance": {"rating": 8.4},
                        },
                    ]
                }
            },
        },
    }
    gk_payload = {
        "name": "Alisson Becker",
        "firstSeasonStats": {
            "statsSection": {
                "items": [
                    {
                        "title": "Goalkeeping",
                        "items": [
                            {"title": "Goals prevented", "statValue": "2.34"},
                            {"title": "Acted as sweeper", "statValue": "8"},
                            {"title": "High claims", "statValue": "8"},
                        ],
                    }
                ]
            }
        },
    }
    wirtz_payload = {
        "name": "Florian Wirtz",
        "firstSeasonStats": {
            "statsSection": {
                "items": [
                    {
                        "title": "Passing",
                        "items": [
                            {"title": "xA", "statValue": "3.10"},
                            {"title": "Chances created", "statValue": "25"},
                            {"title": "Line-breaking passes", "statValue": "19"},
                        ],
                    },
                    {
                        "title": "Defending",
                        "items": [{"title": "Recoveries", "statValue": "41"}],
                    },
                ]
            }
        },
    }

    def _fake_fetch(url: str, **kwargs: Any) -> FetchOutcome:
        if "teams?id=8650" in url:
            body = json.dumps(team_payload)
        elif "matchDetails?matchId=101" in url:
            body = json.dumps(match_101)
        elif "playerData?id=319784" in url:
            body = json.dumps(gk_payload)
        elif "playerData?id=1021382" in url:
            body = json.dumps(wirtz_payload)
        else:
            raise AssertionError(f"Unexpected URL: {url}")
        return FetchOutcome(
            url=url, final_url=url, status_code=200, headers={}, text=body, gate=None
        )

    monkeypatch.setattr(mod, "fetch_url", _fake_fetch)
    out_xlsx = tmp_path / "lfc_unified.xlsx"
    rep = mod.collect_advanced_stats(
        "Liverpool",
        entity_type="team",
        before_utc="2026-11-29T12:00:00Z",
        out_path=out_xlsx,
    )
    assert rep.status == "OK"
    wb = load_workbook(out_xlsx)
    assert "Resume_Dom_Ext" in wb.sheetnames
    assert "Joueurs_Cles_et_Gardien" in wb.sheetnames
    m_rows = list(wb["Matchs_Avances_FotMob"].iter_rows(min_row=2, values_only=True))
    assert len(m_rows) == 1
    assert m_rows[0][0] == 101
    cov = {
        r[1]: r[2] for r in wb["Couverture_22_Indicateurs"].iter_rows(min_row=2, values_only=True)
    }
    assert cov["xG"] == 2.1
    assert cov["PSxG +/- (Goals Prevented)"] == 2.34
    assert cov["xA"] == 3.1
    assert cov["Recoveries"] == 41.0
    assert cov["xT (Expected Threat)"] is None
