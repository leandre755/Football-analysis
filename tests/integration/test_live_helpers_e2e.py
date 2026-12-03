"""Live end-to-end tests invoking all 9 helpers through CLI and inspecting .xlsx files."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

from openpyxl import load_workbook

from football_analysis.collectors.cli import main as cli_main

XLSX_READ = Path(
    r"C:\Users\OmniM\.gemini\config\plugins\user-plugin\skills\xlsx\scripts\xlsx_read.py"
)


def _verify_xlsx_via_skill_reader(xlsx_path: Path) -> dict[str, Any] | None:
    if not XLSX_READ.exists():
        return None
    res = subprocess.run(
        [sys.executable, str(XLSX_READ), str(xlsx_path), "--sheets"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=15,
        check=True,
    )
    return json.loads(res.stdout)


def _meta(xlsx_path: Path) -> dict[str, Any]:
    wb = load_workbook(xlsx_path)
    return {r[0]: r[1] for r in wb["00_Metadonnees"].iter_rows(min_row=2, values_only=True)}


def _rows(xlsx_path: Path, sheet: str) -> list[tuple[Any, ...]]:
    return list(load_workbook(xlsx_path)[sheet].iter_rows(min_row=2, values_only=True))


def test_live_statsbomb_team_and_player_cli(tmp_path: Path) -> None:
    """Verify StatsBomb Open Data live extraction for team and player names."""
    team_xlsx = tmp_path / "sb_arsenal.xlsx"
    cmd_t = ["statsbomb", "--query", "Arsenal", "--type", "team", "--max-matches", "2"]
    assert cli_main([*cmd_t, "--out", str(team_xlsx)]) == 0
    info = _verify_xlsx_via_skill_reader(team_xlsx)
    if info is not None:
        assert any(s["name"] == "Matchs_Detail" for s in info["sheets"])
    assert len(_rows(team_xlsx, "Matchs_Detail")) == 2

    player_xlsx = tmp_path / "sb_saka.xlsx"
    cmd_p = [
        "statsbomb",
        "--query",
        "Bukayo Saka",
        "--type",
        "player",
        "--team-hint",
        "England",
        "--max-matches",
        "2",
    ]
    assert cli_main([*cmd_p, "--out", str(player_xlsx)]) == 0
    assert len(_rows(player_xlsx, "Matchs_Detail")) == 2


def test_live_whoscored_and_transfermarkt_cli(tmp_path: Path) -> None:
    """Verify live WhoScored and Transfermarkt name resolution for teams and players."""
    ws_team = tmp_path / "ws_arsenal.xlsx"
    assert (
        cli_main(["whoscored", "--query", "Arsenal", "--type", "team", "--out", str(ws_team)]) == 0
    )
    ws_t_status = _meta(ws_team)["status"]
    assert ws_t_status in ("OK", "BLOCKED_ANTI_BOT")
    if ws_t_status == "OK":
        assert len(_rows(ws_team, "Stats_WhoScored")) >= 10

    ws_pl = tmp_path / "ws_saka.xlsx"
    assert (
        cli_main(["whoscored", "--query", "Bukayo Saka", "--type", "player", "--out", str(ws_pl)])
        == 0
    )
    ws_p_status = _meta(ws_pl)["status"]
    assert ws_p_status in ("OK", "BLOCKED_ANTI_BOT")
    if ws_p_status == "OK":
        assert len(_rows(ws_pl, "Stats_WhoScored")) >= 1

    tm_team = tmp_path / "tm_om.xlsx"
    cmd_tm = ["transfermarkt", "--query", "Olympique de Marseille", "--type", "team"]
    assert cli_main([*cmd_tm, "--out", str(tm_team)]) == 0
    assert len(_rows(tm_team, "Effectif_Contrats")) >= 15

    tm_pl = tmp_path / "tm_saka.xlsx"
    assert (
        cli_main(
            ["transfermarkt", "--query", "Bukayo Saka", "--type", "player", "--out", str(tm_pl)]
        )
        == 0
    )
    assert len(_rows(tm_pl, "Profil_Contrat")) >= 5


def test_live_news_mirror_and_environment_cli(tmp_path: Path) -> None:
    """Verify The Athletic RSS, mirror/dynamic local press, and altitude/weather/travel."""
    ath = tmp_path / "ath_arsenal.xlsx"
    assert cli_main(["athletic", "--query", "Arsenal", "--max-items", "5", "--out", str(ath)]) == 0
    assert len(_rows(ath, "The_Athletic_News")) >= 1

    lp_mirror = tmp_path / "lp_om_lens.xlsx"
    cmd_lp = [
        "local-press",
        "--team",
        "Olympique de Marseille",
        "--away-team",
        "RC Lens",
        "--max-items",
        "4",
    ]
    assert cli_main([*cmd_lp, "--out", str(lp_mirror)]) == 0
    wb_lp = load_workbook(lp_mirror)
    assert "Comparatif_Miroir" in wb_lp.sheetnames
    ws_om = wb_lp["Presse_Locale_Club1"]
    om_headers = [c.value for c in ws_om[1]]
    om_rows = [
        dict(zip(om_headers, r, strict=True)) for r in ws_om.iter_rows(min_row=2, values_only=True)
    ]
    assert len(om_rows) >= 1
    assert any(
        r["article_fetch_status"] == "FULL_TEXT"
        and (r["word_count"] or 0) >= 50
        and r["article_text_sanitized"]
        for r in om_rows
    )
    assert any("news.google.com/rss/articles" not in str(r["url"]) for r in om_rows)

    lp_heldout = tmp_path / "lp_atalanta.xlsx"
    assert (
        cli_main(
            ["local-press", "--team", "Atalanta", "--max-items", "3", "--out", str(lp_heldout)]
        )
        == 0
    )
    ws_ata = load_workbook(lp_heldout)["Presse_Locale_Club1"]
    ata_headers = [c.value for c in ws_ata[1]]
    ata_rows = [
        dict(zip(ata_headers, r, strict=True))
        for r in ws_ata.iter_rows(min_row=2, values_only=True)
    ]
    assert len(ata_rows) >= 1
    assert "bergam" in str(ata_rows[0]["ville"]).lower()
    assert any(r["article_fetch_status"] == "FULL_TEXT" for r in ata_rows)

    env_om = tmp_path / "env_om_lens.xlsx"
    cmd_env = ["club-env", "--club", "Olympique de Marseille", "--away-club", "RC Lens"]
    assert cli_main([*cmd_env, "--out", str(env_om)]) == 0
    _verify_xlsx_via_skill_reader(env_om)
    om_meta = {r[0]: r[1] for r in _rows(env_om, "Club_Stade_Altitude")}
    assert om_meta["altitude_m"] is not None and float(om_meta["altitude_m"]) < 80.0
    assert len(_rows(env_om, "Temperatures_Meteo")) >= 24
    travel = _rows(env_om, "Deplacement_Adversaire")[0]
    assert float(travel[4]) > 700.0

    env_mad = tmp_path / "env_madrid.xlsx"
    assert cli_main(["club-env", "--club", "Real Madrid", "--out", str(env_mad)]) == 0
    mad_meta = {r[0]: r[1] for r in _rows(env_mad, "Club_Stade_Altitude")}
    assert mad_meta["altitude_m"] is not None and float(mad_meta["altitude_m"]) > 550.0


def test_live_gated_sources_and_1xbet_live_cli(tmp_path: Path) -> None:
    """Verify FBref/Understat gate detection and 1xBet live + unmatched behavior."""
    fb = tmp_path / "fb_live.xlsx"
    assert cli_main(["fbref", "--query", "Arsenal", "--out", str(fb)]) == 0
    assert _meta(fb)["status"] == "BLOCKED_ANTI_BOT"

    us = tmp_path / "us_live.xlsx"
    assert cli_main(["understat", "--query", "Arsenal", "--out", str(us)]) == 0
    assert _meta(us)["status"] in ("MAINTENANCE_UPSTREAM", "OK")

    ox_missing = tmp_path / "ox_missing.xlsx"
    assert (
        cli_main(
            ["odds-1xbet", "--match", "Club Inexistant XYZ vs Club ABC", "--out", str(ox_missing)]
        )
        == 0
    )
    assert _meta(ox_missing)["status"] in ("BLOCKED_ANTI_BOT", "NOT_FOUND")

    ox_live = tmp_path / "ox_live_match.xlsx"
    assert (
        cli_main(
            ["odds-1xbet", "--match", "Auxerre vs Olympique de Marseille", "--out", str(ox_live)]
        )
        == 0
    )
    status_live = _meta(ox_live)["status"]
    assert status_live in ("OK", "BLOCKED_ANTI_BOT", "NOT_FOUND")
    if status_live == "OK":
        _verify_xlsx_via_skill_reader(ox_live)
        assert len(_rows(ox_live, "Resume_1X2_et_DC")) >= 6
        assert len(_rows(ox_live, "Over_Under_Lignes")) >= 5
        assert len(_rows(ox_live, "BTTS_et_Handicaps")) >= 2


def test_live_fotmob_team_and_player_cli(tmp_path: Path) -> None:
    """Verify live FotMob team and player extraction without Cloudflare or browser."""
    fm_om = tmp_path / "fm_om.xlsx"
    assert (
        cli_main(
            ["fotmob", "--query", "Olympique de Marseille", "--type", "team", "--out", str(fm_om)]
        )
        == 0
    )
    assert _meta(fm_om)["status"] == "OK"
    assert len(_rows(fm_om, "Stats_Equipe")) >= 15
    assert len(_rows(fm_om, "Effectif_FotMob")) >= 15
    assert len(_rows(fm_om, "Matchs_Recents")) >= 5

    fm_ars = tmp_path / "fm_arsenal.xlsx"
    assert cli_main(["fotmob", "--query", "Arsenal", "--type", "team", "--out", str(fm_ars)]) == 0
    assert _meta(fm_ars)["status"] == "OK"
    _verify_xlsx_via_skill_reader(fm_ars)
    assert len(_rows(fm_ars, "Stats_Equipe")) >= 15
    assert len(_rows(fm_ars, "Top_Joueurs_Stats")) >= 20
    assert len(_rows(fm_ars, "Effectif_FotMob")) >= 15
    assert len(_rows(fm_ars, "Matchs_Recents")) >= 5

    fm_saka = tmp_path / "fm_saka.xlsx"
    assert (
        cli_main(["fotmob", "--query", "Bukayo Saka", "--type", "player", "--out", str(fm_saka)])
        == 0
    )
    assert _meta(fm_saka)["status"] == "OK"
    assert len(_rows(fm_saka, "Profil_et_Blessure")) >= 5
    assert len(_rows(fm_saka, "Stats_Saison")) >= 5
    assert len(_rows(fm_saka, "Matchs_Recents_Joueur")) >= 1
