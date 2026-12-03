"""Regression tests covering all defects surfaced by independent audits."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from openpyxl import load_workbook

from football_analysis.collectors.cli import main as cli_main
from football_analysis.collectors.core.odds_sanitizer import sanitize_sport_text
from football_analysis.collectors.market.odds_1xbet import scrape_1xbet_odds
from football_analysis.collectors.sport.fbref import parse_fbref_html_tables
from football_analysis.collectors.sport.statsbomb_metrics import (
    build_detail_row,
    compute_player_match_metrics,
)
from football_analysis.collectors.sport.transfermarkt import scrape_transfermarkt
from football_analysis.collectors.sport.understat import parse_understat_content, scrape_understat
from football_analysis.collectors.sport.whoscored import scrape_whoscored

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


def test_odds_sanitizer_closes_fractional_and_american_bypasses() -> None:
    """Redact fractional, American, and trailing-odds formats while keeping metrics intact."""
    for sample in (
        "Arsenal odds of 5/2",
        "Arsenal are 5/2 to win",
        "Arsenal odds of +150; moneyline: -110; +220 odds; 1.85 odds",
    ):
        cleaned, count = sanitize_sport_text(sample)
        assert cleaned is not None and count >= 1
        assert "5/2" not in cleaned
        assert "+150" not in cleaned
        assert "-110" not in cleaned
        assert "+220" not in cleaned
        assert "1.85" not in cleaned

    safe = "Arsenal produit 1.85 xG le 24.11 (victoire 2-1, taille 1.85 m)"
    unchanged, safe_count = sanitize_sport_text(safe)
    assert unchanged == safe and safe_count == 0


def test_1xbet_handicap_complementary_pairing_bom_and_date_guard(tmp_path: Path) -> None:
    """Pair Asian Handicap -0.5/+0.5, read UTF-8 BOM JSON, and reject mismatched dates."""
    src_bom = tmp_path / "bom.json"
    raw_json = (FIXTURES / "odds_1xbet_match_sample.json").read_text(encoding="utf-8")
    src_bom.write_text(raw_json, encoding="utf-8-sig")

    out_xlsx = tmp_path / "bom_out.xlsx"
    rep = scrape_1xbet_odds(
        "Olympique de Marseille vs RC Lens",
        match_date="2026-11-28",
        out_path=out_xlsx,
        local_file=src_bom,
    )
    assert rep.status == "LOCAL_IMPORT"
    rows = list(load_workbook(out_xlsx)["BTTS_et_Handicaps"].iter_rows(min_row=2, values_only=True))
    hcap_half = next(r for r in rows if r[0] == "Handicap" and r[1] == -0.5)
    assert hcap_half[2] == pytest.approx(1.85)
    assert hcap_half[3] == pytest.approx(1.95)
    assert hcap_half[4] == pytest.approx((1.0 / 1.85) + (1.0 / 1.95), abs=1e-5)
    assert hcap_half[5] + hcap_half[6] == pytest.approx(1.0, abs=1e-4)

    rep_wrong_date = scrape_1xbet_odds(
        "Olympique de Marseille vs RC Lens",
        match_date="2026-11-20",
        out_path=tmp_path / "wrong_date.xlsx",
        local_file=src_bom,
    )
    assert rep_wrong_date.status == "NOT_FOUND"


def test_fbref_commented_table_survives_earlier_html_comments() -> None:
    """Unwrap commented stats_table even when an earlier HTML comment precedes another table."""
    html = (
        "<!-- nav --><table class='stats_table' id='t1'><tbody>"
        "<tr><th data-stat='player'>A</th></tr></tbody></table>"
        "<!-- <table class='stats_table' id='t2'><tbody>"
        "<tr><th data-stat='player'>B</th></tr></tbody></table> -->"
    )
    sheets = parse_fbref_html_tables(html)
    assert [s.name for s in sheets] == ["t1", "t2"]


def test_transfermarkt_local_squad_does_not_fabricate_injuries(tmp_path: Path) -> None:
    """Squad HTML imported via local_file must leave Absents_Actuels empty."""
    squad_html = tmp_path / "om_kader.html"
    cells = "".join(f"<td>v{i}</td>" for i in range(13))
    squad_html.write_text(
        f"<html><body><table class='items'><tbody><tr>{cells}</tr></tbody></table></body></html>",
        encoding="utf-8",
    )
    out_xlsx = tmp_path / "tm_squad.xlsx"
    rep = scrape_transfermarkt("OM", entity_type="team", out_path=out_xlsx, local_file=squad_html)
    assert rep.status == "LOCAL_IMPORT"
    wb = load_workbook(out_xlsx)
    assert len(list(wb["Effectif_Contrats"].iter_rows(min_row=2, values_only=True))) == 1
    assert len(list(wb["Absents_Actuels"].iter_rows(min_row=2, values_only=True))) == 0


def test_understat_utf8_null_side_and_player_filter(tmp_path: Path) -> None:
    """Handle non-Latin-1 text, null opponent objects, and player query filtering."""
    parsed = parse_understat_content(
        'var playersData = JSON.parse(\'[{"player_name":"Luka Modrić","xG":"1.2"}]\');'
    )
    assert parsed["playersData"][0]["player_name"] == "Luka Modrić"

    rep_missing = scrape_understat(
        "Nonexistent Player XYZ",
        entity_type="player",
        out_path=tmp_path / "us_missing.xlsx",
        local_file=FIXTURES / "understat_team_sample.html",
    )
    assert rep_missing.status == "NOT_FOUND"

    out_saka = tmp_path / "us_saka.xlsx"
    rep_saka = scrape_understat(
        "Bukayo Saka",
        entity_type="player",
        out_path=out_saka,
        local_file=FIXTURES / "understat_team_sample.html",
    )
    assert rep_saka.status == "LOCAL_IMPORT"
    wb = load_workbook(out_saka)
    assert len(list(wb["Matchs_Understat"].iter_rows(min_row=2, values_only=True))) == 0
    assert len(list(wb["Joueurs_Understat"].iter_rows(min_row=2, values_only=True))) == 1

    null_opp = tmp_path / "null_opp.json"
    null_opp.write_text(json.dumps({"datesData": [{"h_a": "h", "a": None}]}), encoding="utf-8")
    rep_null = scrape_understat("Team", out_path=tmp_path / "us_null.xlsx", local_file=null_opp)
    assert rep_null.status == "LOCAL_IMPORT"


def test_statsbomb_absent_player_and_missing_score_stay_none(tmp_path: Path) -> None:
    """Preserve None instead of 0.0 or 'None-None' for absent players and unplayed scores."""
    m = compute_player_match_metrics([], "Absent Player")
    assert m["played"] is False
    assert m["xg"] is None and m["shots"] is None

    row, _ = build_detail_row(
        1,
        {
            "home_team": {"home_team_name": "Team A"},
            "away_team": {"away_team_name": "Team B"},
            "home_score": None,
            "away_score": None,
            "match_date": "2026-11-24",
        },
        {"competition_name": "Test", "season_name": "2026"},
        [],
        entity_type="player",
        query="Absent",
        resolved_name="Absent",
    )
    assert row[5] is None

    assert cli_main(["fbref", "--query", "Šeško", "--out", str(tmp_path / "sesko.xlsx")]) == 0


def test_whoscored_local_json_handles_blank_floats_and_corrupt_json(tmp_path: Path) -> None:
    """Verify WhoScored offline JSON parser preserves blanks as None and handles bad JSON."""
    ws_json = tmp_path / "ws.json"
    ws_json.write_text(
        json.dumps(
            {
                "playerTableStats": [
                    {
                        "name": "Bukayo Saka",
                        "teamName": "Arsenal",
                        "apps": 10,
                        "rating": "",
                        "shotsPerGame": "2.456",
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    ws_xlsx = tmp_path / "ws_out.xlsx"
    rep = scrape_whoscored(
        "Bukayo Saka", entity_type="player", out_path=ws_xlsx, local_file=ws_json
    )
    assert rep.status == "LOCAL_IMPORT"
    row = next(load_workbook(ws_xlsx)["Stats_WhoScored"].iter_rows(min_row=2, values_only=True))
    assert row[0] == "Bukayo Saka"
    assert row[13] == pytest.approx(2.46)
    assert row[19] is None

    bad_json = tmp_path / "bad.json"
    bad_json.write_text("{corrupt", encoding="utf-8")
    assert (
        scrape_whoscored("Saka", out_path=tmp_path / "bad.xlsx", local_file=bad_json).status
        == "NOT_FOUND"
    )
