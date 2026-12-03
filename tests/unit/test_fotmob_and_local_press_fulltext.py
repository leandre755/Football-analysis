"""Unit tests for FotMob parsers and Local Press full-text/quote extraction."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from openpyxl import load_workbook

from football_analysis.collectors.sport.fotmob import scrape_fotmob
from football_analysis.collectors.sport.fotmob_parser import (
    build_fotmob_search_variants,
    parse_fotmob_team_payload,
    pick_best_fotmob_suggestion,
)
from football_analysis.collectors.sport.fotmob_player_parser import parse_fotmob_player_payload
from football_analysis.collectors.sport.local_press import _resolve_profile, scrape_local_press
from football_analysis.collectors.sport.local_press_article import (
    decode_bing_news_url,
    extract_article_from_html,
    extract_quotes,
    fetch_and_extract_article,
    is_non_article_url,
    parse_bing_rss_feed,
)

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


def test_fotmob_search_variants_and_senior_selection() -> None:
    """Strip common French prefixes and prefer men's senior team over women/youth teams."""
    variants = build_fotmob_search_variants("Olympique de Marseille")
    assert variants[0] == "Olympique de Marseille"
    assert "Marseille" in variants

    groups = [
        {
            "suggestions": [
                {"type": "team", "id": "258657", "name": "Arsenal (W)", "score": 500},
                {"type": "team", "id": "950214", "name": "Arsenal U21", "score": 450},
                {"type": "team", "id": "9825", "name": "Arsenal", "score": 300},
            ]
        }
    ]
    picked = pick_best_fotmob_suggestion(groups, "Arsenal", "team")
    assert picked is not None
    assert picked["id"] == "9825"


def test_fotmob_offline_team_and_player_fixtures(tmp_path: Path) -> None:
    """Verify FotMob team uses participant, nulls upcoming scores, and parses player stats."""
    team_xlsx = tmp_path / "fotmob_om.xlsx"
    rep_t = scrape_fotmob(
        "Olympique de Marseille",
        entity_type="team",
        out_path=team_xlsx,
        local_file=FIXTURES / "fotmob_team_sample.json",
    )
    assert rep_t.status == "LOCAL_IMPORT"
    wb_t = load_workbook(team_xlsx)
    meta_t = {r[0]: r[1] for r in wb_t["00_Metadonnees"].iter_rows(min_row=2, values_only=True)}
    assert meta_t["status"] == "LOCAL_IMPORT"

    stats_row = next(wb_t["Stats_Equipe"].iter_rows(min_row=2, values_only=True))
    assert stats_row[2] == "Marseille"
    assert stats_row[3] == pytest.approx(18.4)  # participant, NOT topThree leader (24.1)
    assert stats_row[5] == "Paris Saint-Germain"

    fx_rows = list(wb_t["Matchs_Recents"].iter_rows(min_row=2, values_only=True))
    finished = next(r for r in fx_rows if r[6] == "FINISHED")
    upcoming = next(r for r in fx_rows if r[6] == "NOT_STARTED")
    assert finished[4] == 2 and finished[5] == 1
    assert upcoming[4] is None and upcoming[5] is None

    player_xlsx = tmp_path / "fotmob_saka.xlsx"
    rep_p = scrape_fotmob(
        "Bukayo Saka",
        entity_type="player",
        out_path=player_xlsx,
        local_file=FIXTURES / "fotmob_player_sample.json",
    )
    assert rep_p.status == "LOCAL_IMPORT"
    wb_p = load_workbook(player_xlsx)
    profile = {
        r[0]: r[1] for r in wb_p["Profil_et_Blessure"].iter_rows(min_row=2, values_only=True)
    }
    assert profile["contract_end"] == "2030-06-30"
    assert profile["injury_name"] == "Muscle injury"

    season_rows = list(wb_p["Stats_Saison"].iter_rows(min_row=2, values_only=True))
    shotmap_map = {r[1]: r[2] for r in season_rows if r[0] == "Shotmap"}
    assert shotmap_map["shots_count"] == 2
    assert shotmap_map["shots_on_target"] == 1
    assert shotmap_map["total_xg"] == pytest.approx(0.5)
    assert shotmap_map["total_xgot"] == pytest.approx(0.6)


def test_local_press_article_decoding_quotes_paywall_and_sanitization(tmp_path: Path) -> None:
    """Verify Bing URL decoding, namespaced RSS Source, quote extraction, and Double-Blind clean."""
    bing_link = (
        "http://www.bing.com/news/apiclick.aspx?ref=FexRss&url="
        "https%3A%2F%2Fwww.laprovence.com%2Farticle%2Fom-lens.html"
    )
    decoded = decode_bing_news_url(bing_link)
    assert decoded == "https://www.laprovence.com/article/om-lens.html"
    assert is_non_article_url("https://www.gettyimages.fr/photos/atalanta") is True
    assert is_non_article_url("https://www.lequipe.fr/Football/Video/resume/123") is True
    assert is_non_article_url("https://www.msn.com/it-it/sport/calcio/foo/ar-AA123") is True
    assert is_non_article_url(decoded) is False

    escaped_link = bing_link.replace("&", "&amp;")
    xml_rss = (
        '<rss version="2.0" xmlns:ns0="https://www.bing.com/news/ns/1.0"><channel><item>'
        "<title>OM : point groupe avant Lens</title>"
        f"<link>{escaped_link}</link>"
        "<description>Article complet.</description>"
        "<pubDate>Tue, 24 Nov 2026 10:00:00 GMT</pubDate>"
        "<ns0:Source>La Provence</ns0:Source>"
        "</item></channel></rss>"
    )
    parsed_rss = parse_bing_rss_feed(xml_rss)
    assert len(parsed_rss) == 1
    assert parsed_rss[0]["outlet"] == "La Provence"
    assert parsed_rss[0]["url"] == decoded

    sample_html = (FIXTURES / "local_press_article_sample.html").read_text(encoding="utf-8")
    body, quotes, status = extract_article_from_html(sample_html)
    assert status == "FULL_TEXT"
    assert body is not None and "cookies" not in body.lower()
    assert quotes is not None and "Notre bloc médian" in quotes

    paywall_html = (
        "<html><body><article><p>Réservé aux abonnés : "
        "connectez-vous pour lire la suite.</p></article></body></html>"
    )
    pw_body, pw_quotes, pw_status = extract_article_from_html(paywall_html)
    assert pw_body is None and pw_quotes is None and pw_status == "PAYWALL_OR_BLOCKED"

    lp_xlsx = tmp_path / "lp_fulltext.xlsx"
    scrape_local_press(
        "Olympique de Marseille",
        out_path=lp_xlsx,
        injected_home_items=[
            {
                "published_at": "2026-11-24",
                "title": "OM : préparation avant Lens",
                "summary": "Entraînement à huis clos",
                "url": decoded,
                "outlet": "La Provence",
                "raw_html": sample_html,
            }
        ],
    )
    ws = load_workbook(lp_xlsx)["Presse_Locale_Club1"]
    headers = [c.value for c in ws[1]]
    row = next(ws.iter_rows(min_row=2, values_only=True))
    mapped = dict(zip(headers, row, strict=True))
    assert mapped["article_fetch_status"] == "FULL_TEXT"
    assert mapped["word_count"] >= 40
    assert "Notre bloc médian" in str(mapped["quotes_extracted"])
    assert "1.95" not in str(mapped["article_text_sanitized"])
    assert "Betclic" not in str(mapped["article_text_sanitized"])
    assert mapped["redacted_odds_count"] >= 2
    assert extract_quotes('Coach said "We are ready to press high all game".') is not None


def test_antibug_regressions_fotmob_and_local_press(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Verify fixes for all 7 defects surfaced by antibug forensic audit."""
    _, _, g_status, _ = fetch_and_extract_article("https://news.google.com/rss/articles/CBMi123")
    assert g_status == "RSS_ONLY"

    barca_s = [
        {"type": "team", "id": 8634, "name": "FC Barcelona", "score": 900},
        {"type": "team", "id": 1234, "name": "Barcelona SC", "score": 50},
    ]
    assert (pick_best_fotmob_suggestion([{"suggestions": barca_s}], "Barcelona", "team") or {})[
        "id"
    ] == 8634
    wh_s = [
        {"type": "team", "id": 8654, "name": "West Ham United", "score": 400},
        {"type": "team", "id": 9999, "name": "West Ham (W)", "score": 420},
    ]
    assert (pick_best_fotmob_suggestion([{"suggestions": wh_s}], "West Ham", "team") or {})[
        "id"
    ] == 8654

    cancelled_fx = {
        "notStarted": False,
        "status": {"utcTime": "2026-11-28", "finished": False, "cancelled": True},
        "home": {"name": "A", "score": 0},
        "away": {"name": "B", "score": 0},
    }
    fx_sheets, _ = parse_fotmob_team_payload(
        {"fixtures": {"allFixtures": {"fixtures": [cancelled_fx]}}}
    )
    fx_row = next(s for s in fx_sheets if s.name == "Matchs_Recents").rows[0]
    assert fx_row[4] is None and fx_row[5] is None and fx_row[6] == "CANCELLED"

    err_json = tmp_path / "err.json"
    err_json.write_text(json.dumps({"error": "Not found"}), encoding="utf-8")
    assert (
        scrape_fotmob(
            "Unknown", entity_type="player", out_path=tmp_path / "err.xlsx", local_file=err_json
        ).status
        == "NOT_FOUND"
    )

    shot = {"isOnTarget": True, "expectedGoals": None, "expectedGoalsOnTarget": None}
    p_sheets, _ = parse_fotmob_player_payload({"id": 1, "firstSeasonStats": {"shotmap": [shot]}})
    s_map = {r[1]: r[2] for r in p_sheets[1].rows if r[0] == "Shotmap"}
    assert s_map["total_xg"] is None and s_map["total_xgot"] is None

    noisy_html = (
        "<html><body><article><p>Lire aussi</p></article><main><div itemprop='articleBody'>"
        "<p>Longue conférence de presse au Vélodrome avant le choc de Ligue 1 ce dimanche soir "
        "avec plusieurs annonces sur la condition physique du groupe.</p>"
        "</div></main></body></html>"
    )
    n_body, _, n_status = extract_article_from_html(noisy_html)
    assert n_status == "PARTIAL_TEXT" or n_status == "FULL_TEXT"
    assert n_body is not None and "Vélodrome" in n_body

    monkeypatch.setattr(
        "football_analysis.collectors.sport.local_press.geocode_club_stadium", lambda _: None
    )
    assert _resolve_profile("Lillestrøm")[1] == "fallback"
    assert _resolve_profile("Dinamo Brest")[1] == "fallback"
    assert _resolve_profile("SC Internacional")[1] == "fallback"
    assert _resolve_profile("Arsenal FC")[1] == "registry"
