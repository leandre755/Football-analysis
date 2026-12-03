"""Unit tests for FBref/Understat/1xBet offline parsers, market math, and press sanitization."""

from __future__ import annotations

from pathlib import Path

import pytest
from openpyxl import load_workbook

from football_analysis.collectors.market.odds_1xbet import scrape_1xbet_odds
from football_analysis.collectors.sport.fbref import scrape_fbref
from football_analysis.collectors.sport.local_press import scrape_local_press
from football_analysis.collectors.sport.the_athletic import scrape_the_athletic
from football_analysis.collectors.sport.understat import scrape_understat

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


def test_fbref_local_html_parses_commented_tables_and_nulls(tmp_path: Path) -> None:
    """Parse FBref standard table + HTML-commented keeper table while keeping blanks as None."""
    out_xlsx = tmp_path / "fbref_test.xlsx"
    rep = scrape_fbref(
        "Arsenal",
        out_path=out_xlsx,
        local_file=FIXTURES / "fbref_team_sample.html",
    )
    assert rep.status == "LOCAL_IMPORT"
    wb = load_workbook(out_xlsx)
    assert "stats_standard" in wb.sheetnames
    assert "stats_keeper_adv" in wb.sheetnames

    std_rows = list(wb["stats_standard"].iter_rows(min_row=2, values_only=True))
    assert len(std_rows) == 2  # internal tr.thead row skipped
    assert std_rows[0][0] == "Bukayo Saka"
    assert std_rows[1][0] == "David Raya"
    assert std_rows[1][6] is None  # blank npxg_per_shot stays None, never 0

    gk_rows = list(wb["stats_keeper_adv"].iter_rows(min_row=2, values_only=True))
    assert gk_rows[0][0] == "David Raya"
    assert gk_rows[0][2] == pytest.approx(3.4)


def test_fbref_cloudflare_local_file_detected(tmp_path: Path) -> None:
    """Reject Cloudflare HTML snapshot cleanly as BLOCKED_ANTI_BOT."""
    rep = scrape_fbref(
        "Arsenal",
        out_path=tmp_path / "fbref_cf.xlsx",
        local_file=FIXTURES / "cloudflare_403.html",
    )
    assert rep.status == "BLOCKED_ANTI_BOT"


def test_understat_local_html_and_maintenance(tmp_path: Path) -> None:
    """Decode hex-escaped Understat JSON blobs and detect maintenance HTML."""
    out_ok = tmp_path / "understat_ok.xlsx"
    rep = scrape_understat(
        "Arsenal",
        out_path=out_ok,
        local_file=FIXTURES / "understat_team_sample.html",
    )
    assert rep.status == "LOCAL_IMPORT"
    wb = load_workbook(out_ok)
    match_rows = list(wb["Matchs_Understat"].iter_rows(min_row=2, values_only=True))
    assert len(match_rows) == 2
    assert match_rows[0][2] == "Chelsea"
    assert match_rows[0][11] == pytest.approx(8.4)
    assert match_rows[0][12] == 11

    player_rows = list(wb["Joueurs_Understat"].iter_rows(min_row=2, values_only=True))
    assert player_rows[0][0] == "Bukayo Saka"
    assert player_rows[0][6] == pytest.approx(4.09)
    assert player_rows[0][7] == 5

    rep_maint = scrape_understat(
        "Arsenal",
        out_path=tmp_path / "understat_maint.xlsx",
        local_file=FIXTURES / "understat_maintenance.html",
    )
    assert rep_maint.status == "MAINTENANCE_UPSTREAM"


def test_1xbet_local_json_and_overround_math(tmp_path: Path) -> None:
    """Verify 1X2, 2-way O/U/BTTS vig removal and Double Chance non-summing rule."""
    out_xlsx = tmp_path / "odds_1xbet.xlsx"
    rep = scrape_1xbet_odds(
        "Olympique de Marseille vs RC Lens",
        match_date="2026-11-28",
        out_path=out_xlsx,
        local_file=FIXTURES / "odds_1xbet_match_sample.json",
    )
    assert rep.status == "LOCAL_IMPORT"
    wb = load_workbook(out_xlsx)
    summary = list(wb["Resume_1X2_et_DC"].iter_rows(min_row=2, values_only=True))

    rows_1x2 = [r for r in summary if r[0] == "1X2"]
    assert len(rows_1x2) == 3
    p_net_sum = sum(r[5] for r in rows_1x2)
    assert p_net_sum == pytest.approx(1.0, abs=1e-4)

    rows_dc = {r[1]: r for r in summary if r[0] == "Double Chance"}
    assert rows_dc["1X"][4] is None  # NEVER compute overround by summing 1/odds_DC
    assert rows_dc["1X"][5] == pytest.approx(rows_1x2[0][5] + rows_1x2[1][5], abs=1e-4)

    ou_rows = list(wb["Over_Under_Lignes"].iter_rows(min_row=2, values_only=True))
    assert len(ou_rows) == 2
    for row in ou_rows:
        assert row[4] + row[5] == pytest.approx(1.0, abs=1e-4)

    rep_missing = scrape_1xbet_odds(
        "Unmatched Club A vs Unmatched Club B",
        out_path=tmp_path / "odds_missing.xlsx",
        local_file=FIXTURES / "odds_1xbet_match_sample.json",
    )
    assert rep_missing.status == "NOT_FOUND"


def test_press_helpers_sanitize_injected_odds(tmp_path: Path) -> None:
    """Verify press helpers leave zero leaked odds in generated workbooks."""
    ath_xlsx = tmp_path / "ath_sanitized.xlsx"
    scrape_the_athletic(
        "Arsenal",
        out_path=ath_xlsx,
        extra_items=[
            {
                "published_at": "2026-11-24",
                "title": "Arsenal preview @ 1.85 on 1xBet",
                "summary": "Best bet: Arsenal cotée à 1.90",
                "url": "https://example.org/ath",
                "author": "Reporter",
            }
        ],
    )
    wb_ath = load_workbook(ath_xlsx)
    first_row = next(wb_ath["The_Athletic_News"].iter_rows(min_row=2, values_only=True))
    assert "1.85" not in str(first_row[1])
    assert "1xBet" not in str(first_row[1])
    assert "1.90" not in str(first_row[3])
    assert first_row[5] >= 3

    lp_xlsx = tmp_path / "lp_sanitized.xlsx"
    scrape_local_press(
        "Olympique de Marseille",
        away_team_name="RC Lens",
        out_path=lp_xlsx,
        injected_home_items=[
            {
                "published_at": "2026-11-24",
                "title": "OM : cote de 2.10 sur Winamax",
                "summary": "Entraînement du jour sous 12°C",
                "article_text": (
                    "Longue conférence de presse au Vélodrome sur l'état de forme du milieu. "
                    "Un chroniqueur évoque même une cote à 1.95 sur Unibet avant le choc."
                ),
                "url": "https://example.org/om",
                "outlet": "La Provence",
            }
        ],
        injected_away_items=[
            {
                "published_at": "2026-11-24",
                "title": "RC Lens sans suspension",
                "summary": "Préparation tactique",
                "url": "https://example.org/lens",
                "outlet": "La Voix du Nord",
            }
        ],
    )
    wb_lp = load_workbook(lp_xlsx)
    ws_lp = wb_lp["Presse_Locale_Club1"]
    headers = [c.value for c in ws_lp[1]]
    om_row = dict(zip(headers, next(ws_lp.iter_rows(min_row=2, values_only=True)), strict=True))
    assert "2.10" not in str(om_row["title_sanitized"])
    assert "Winamax" not in str(om_row["title_sanitized"])
    assert "1.95" not in str(om_row["article_text_sanitized"])
    assert "Unibet" not in str(om_row["article_text_sanitized"])
    assert om_row["redacted_odds_count"] >= 4
