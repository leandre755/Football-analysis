"""Suite de tests unitaires couvrant les 5 modes CLI, les 5 onglets et les 22/22 métriques."""

import pathlib
import tempfile
import unittest

import openpyxl

from exporters import export_dataset_to_excel, export_dataset_to_markdown
from football_match_stats_scraper import (
    build_cli_parser,
    classify_corridor,
    compute_xt_gain,
    estimate_psxg_from_shot,
    is_progressive_action,
    is_strictly_before,
    resolve_exact_position,
    run_from_args,
    safe_mean,
    safe_ratio_pct,
)
from io_client import FootballIOClient


class TestPureMetricsAndConstraints(unittest.TestCase):
    """Vérifie les calculs purs, le zéro valeur inventée (None strict) et le mur temporel."""

    def test_zero_invented_values_none_strict(self) -> None:
        self.assertIsNone(safe_ratio_pct(5, 0))
        self.assertIsNone(safe_mean([None, None]))
        self.assertIsNone(estimate_psxg_from_shot({}, is_on_target=True))
        self.assertEqual(estimate_psxg_from_shot({"statsbomb_xg": 0.25}, is_on_target=False), 0.0)

    def test_strict_temporal_wall_before(self) -> None:
        self.assertTrue(is_strictly_before("2022-12-13T21:00:00Z", "2022-12-18T17:00:00Z"))
        self.assertFalse(is_strictly_before("2022-12-18T17:00:00Z", "2022-12-18T17:00:00Z"))
        self.assertFalse(is_strictly_before("2022-12-18T18:00:00Z", "2022-12-18T17:00:00Z"))

    def test_exact_position_distinction(self) -> None:
        self.assertEqual(resolve_exact_position("Right Wing", 433), "ailier droit")
        self.assertEqual(resolve_exact_position("Right Wing Back", 352), "piston droit")
        self.assertEqual(resolve_exact_position("Right Back", 433), "latéral droit")
        self.assertEqual(resolve_exact_position("Right Back", 352), "piston droit")
        self.assertEqual(resolve_exact_position("Left Back", 532), "piston gauche")

    def test_corridors_and_xt(self) -> None:
        self.assertEqual(classify_corridor(10.0), "Gauche")
        self.assertEqual(classify_corridor(40.0), "Axe")
        self.assertEqual(classify_corridor(70.0), "Droite")
        self.assertGreater(compute_xt_gain(60.0, 40.0, 108.0, 40.0), 0.05)
        self.assertTrue(is_progressive_action(60.0, 40.0, 85.0, 40.0))


class TestFiveModesAndFiveSheets(unittest.TestCase):
    """Vérifie l'exécution réelle des 5 modes CLI, des 5 onglets et des 22/22 métriques."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.client = FootballIOClient()

    def test_mode_1_single_match(self) -> None:
        parser = build_cli_parser()
        with tempfile.TemporaryDirectory() as tmp:
            xlsx, md = pathlib.Path(tmp) / "m1.xlsx", pathlib.Path(tmp) / "m1.md"
            args = parser.parse_args(
                [
                    "--provider",
                    "statsbomb",
                    "--mode",
                    "match",
                    "--match-id",
                    "3869685",
                    "--out-xlsx",
                    str(xlsx),
                    "--out-md",
                    str(md),
                ]
            )
            ds = run_from_args(args, client=self.client)
            self.assertEqual(len(ds.team_matches), 2)
            self.assertGreater(len(ds.player_matches), 20)
            self.assertEqual(len(ds.gk_matches), 2)
            self.assertEqual(len(ds.corridors), 6)
            wb = openpyxl.load_workbook(xlsx)
            self.assertEqual(
                wb.sheetnames,
                [
                    "Matchs_Equipe",
                    "Joueurs_Par_Match",
                    "Gardiens_Par_Match",
                    "Couloirs_Match",
                    "Impact_Absences",
                ],
            )
            md_txt = md.read_text(encoding="utf-8")
            self.assertNotIn("Indice Composite", md_txt)
            self.assertNotIn("Cumul Global", md_txt)

    def test_mode_2_upcoming_and_before_wall(self) -> None:
        parser = build_cli_parser()
        with tempfile.TemporaryDirectory() as tmp:
            xlsx, md = pathlib.Path(tmp) / "m2.xlsx", pathlib.Path(tmp) / "m2.md"
            args = parser.parse_args(
                [
                    "--provider",
                    "statsbomb",
                    "--mode",
                    "upcoming",
                    "--home",
                    "Argentina",
                    "--away",
                    "France",
                    "--league",
                    "FIFA World Cup 2022",
                    "--last-n",
                    "2",
                    "--before",
                    "2022-12-18T12:00:00Z",
                    "--out-xlsx",
                    str(xlsx),
                    "--out-md",
                    str(md),
                ]
            )
            ds = run_from_args(args, client=self.client)
            m_ids = {r.match_id for r in ds.team_matches}
            self.assertNotIn("3869685", m_ids)
            self.assertEqual(len(ds.team_matches), 4)

    def test_mode_3_4_5_team_player_impact(self) -> None:
        parser = build_cli_parser()
        with tempfile.TemporaryDirectory() as tmp:
            xlsx, md = pathlib.Path(tmp) / "m5.xlsx", pathlib.Path(tmp) / "m5.md"
            args = parser.parse_args(
                [
                    "--provider",
                    "statsbomb",
                    "--mode",
                    "impact",
                    "--team",
                    "Argentina",
                    "--player",
                    "Di María",
                    "--league",
                    "FIFA World Cup 2022",
                    "--before",
                    "2022-12-19T00:00:00Z",
                    "--out-xlsx",
                    str(xlsx),
                    "--out-md",
                    str(md),
                ]
            )
            ds = run_from_args(args, client=self.client)
            self.assertEqual(len(ds.team_matches), 7)
            self.assertEqual(len(ds.impacts), 2)
            self.assertEqual(ds.impacts[0].condition, "Avec (Titulaire)")
            self.assertEqual(ds.impacts[1].condition, "Sans (Absent ou Banc)")
            self.assertGreater(ds.impacts[0].nb_matchs, 0)
            self.assertGreater(ds.impacts[1].nb_matchs, 0)
            export_dataset_to_excel(ds, xlsx)
            export_dataset_to_markdown(ds, md)

    def test_live_2026_all_22_metrics_populated(self) -> None:
        parser = build_cli_parser()
        with tempfile.TemporaryDirectory() as tmp:
            xlsx, md = pathlib.Path(tmp) / "pl2026.xlsx", pathlib.Path(tmp) / "pl2026.md"
            args = parser.parse_args(
                [
                    "--mode",
                    "upcoming",
                    "--home",
                    "Newcastle United",
                    "--away",
                    "Manchester United",
                    "--league",
                    "Premier League",
                    "--last-n",
                    "2",
                    "--before",
                    "2026-12-02T20:15:00Z",
                    "--out-xlsx",
                    str(xlsx),
                    "--out-md",
                    str(md),
                ]
            )
            ds = run_from_args(args, client=self.client)
            self.assertEqual(len(ds.team_matches), 4)
            t_fields = (
                "xg",
                "xga",
                "npxg",
                "ppda",
                "field_tilt_pct",
                "xt",
                "passes_progressives",
                "sca",
                "gca",
                "duels_aeriens_pct",
            )
            for tr in ds.team_matches:
                self.assertTrue(tr.date_utc.startswith("2026-"))
                self.assertEqual(tr.competition, "Premier League")
                for attr in t_fields:
                    self.assertIsNotNone(getattr(tr, attr), f"Team {attr} is None")
            p_fields = (
                "xg",
                "npxg",
                "psxg_xgot",
                "xa",
                "xag",
                "key_passes",
                "sca",
                "gca",
                "xt",
                "passes_progressives",
                "courses_progressives",
                "xg_chain",
                "xg_buildup",
                "tacles_interceptions",
                "recuperations",
            )
            for pr in ds.player_matches:
                for attr in p_fields:
                    self.assertIsNotNone(getattr(pr, attr), f"Player {attr} is None")
            for gk in ds.gk_matches:
                for attr in ("psxg_plus_minus", "crosses_stopped_pct", "opa"):
                    self.assertIsNotNone(getattr(gk, attr), f"GK {attr} is None")
            c_fields = ("pct_attaques", "xt_genere", "xt_concede", "passes_progressives", "centres")
            for cr in ds.corridors:
                for attr in c_fields:
                    self.assertIsNotNone(getattr(cr, attr), f"Corridor {attr} is None")


if __name__ == "__main__":
    unittest.main()
