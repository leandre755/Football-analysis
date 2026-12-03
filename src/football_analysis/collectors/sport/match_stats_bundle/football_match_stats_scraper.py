#!/usr/bin/env python3
"""
Point d'entrée CLI (Python 3.12+) : Sofascore Live 2026 par défaut + StatsBomb Open Data.

Modes CLI :
  1. --mode match --match-id <ID> [--before <ISO_UTC>]
  2. --mode upcoming --home <eq1> --away <eq2> --league <ligue> [--last-n 5] [--before <UTC>]
  3. --mode team --team <equipe> (--league <ligue> | --all-competitions) [--before <UTC>]
  4. --mode player --player <nom_ou_id> --league <ligue> [--before <UTC>]
  5. --mode impact --team <equipe> --player <nom_ou_id> --league <ligue> [--before <UTC>]
"""

import argparse
import pathlib

from exporters import export_dataset_to_excel, export_dataset_to_markdown
from impact_engine import compute_impact_rows
from io_client import FootballIOClient, is_strictly_before, parse_iso_utc
from metrics_engine import (
    classify_corridor,
    compute_xt_gain,
    estimate_psxg_from_shot,
    is_progressive_action,
    resolve_exact_position,
    safe_mean,
    safe_ratio_pct,
)
from models import KARUN_SINGH_XT_GRID, AnalyticsDataset
from modes_runner import ModesRunner

__all__ = [
    "KARUN_SINGH_XT_GRID",
    "AnalyticsDataset",
    "FootballIOClient",
    "MatchAnalyticsExtractor",
    "ModesRunner",
    "build_cli_parser",
    "classify_corridor",
    "compute_impact_rows",
    "compute_xt_gain",
    "estimate_psxg_from_shot",
    "export_dataset_to_excel",
    "export_dataset_to_markdown",
    "is_progressive_action",
    "is_strictly_before",
    "parse_iso_utc",
    "resolve_exact_position",
    "run_from_args",
    "safe_mean",
    "safe_ratio_pct",
]


class MatchAnalyticsExtractor:
    """Façade compatible avec les tests unitaires pour les 5 modes d'analyse."""

    def __init__(self, client: FootballIOClient | None = None, provider: str = "auto") -> None:
        self.client = client or FootballIOClient()
        self.runner = ModesRunner(client=self.client, provider=provider)

    def extract_match(
        self, match_id: int | str = 16363662, before_iso: str | None = None
    ) -> AnalyticsDataset:
        """Exécute le mode 1 (match unique) et retourne l'AnalyticsDataset des 5 onglets."""
        return self.runner.run_match_mode(match_id=match_id, before_iso=before_iso)


def build_cli_parser() -> argparse.ArgumentParser:
    """Construit l'analyseur d'arguments CLI couvrant strictement les 5 modes."""
    parser = argparse.ArgumentParser(
        description="Extraction tactique des 22 métriques football (5 modes CLI & 5 onglets)."
    )
    parser.add_argument(
        "--provider",
        choices=["auto", "sofascore", "statsbomb"],
        default="auto",
        help="Source de données : 'auto'/'sofascore' (Live 2026 toutes ligues) ou 'statsbomb'.",
    )
    parser.add_argument(
        "--mode",
        choices=["match", "upcoming", "team", "player", "impact"],
        default="match",
        help="Mode d'exécution CLI (match, upcoming, team, player, impact).",
    )
    parser.add_argument("--match-id", type=str, default="16363662", help="ID du match.")
    parser.add_argument("--home", type=str, default=None, help="Équipe domicile (upcoming).")
    parser.add_argument("--away", type=str, default=None, help="Équipe extérieur (upcoming).")
    parser.add_argument("--team", type=str, default=None, help="Équipe cible (team/impact).")
    parser.add_argument("--player", type=str, default=None, help="Joueur cible (player/impact).")
    parser.add_argument("--league", type=str, default=None, help="Compétition cible.")
    parser.add_argument(
        "--all-competitions",
        action="store_true",
        help="Active le suivi multi-compétitions (mode team, sans fusion de moyennes).",
    )
    parser.add_argument("--last-n", type=int, default=5, help="Nombre de derniers matchs.")
    parser.add_argument(
        "--before",
        type=str,
        default=None,
        help="Mur temporel strict ISO UTC (filtre match_date_utc < --before).",
    )
    parser.add_argument(
        "--out-xlsx",
        type=str,
        default="stats_match_20_metriques.xlsx",
        help="Chemin de sortie du classeur Excel (.xlsx à 5 onglets).",
    )
    parser.add_argument(
        "--out-md",
        type=str,
        default="rapport_stats_match_20_metriques.md",
        help="Chemin de sortie du rapport Markdown (.md à 5 sections).",
    )
    return parser


def _validate_mode_args(args: argparse.Namespace) -> None:
    """Vérifie la cohérence des arguments obligatoires selon le mode sélectionné."""
    if args.mode == "upcoming" and (not args.home or not args.away or not args.league):
        raise ValueError("Le mode 'upcoming' requiert --home, --away et --league.")
    if args.mode == "team":
        if not args.team:
            raise ValueError("Le mode 'team' requiert --team.")
        if not args.league and not args.all_competitions:
            raise ValueError("Le mode 'team' requiert soit --league, soit --all-competitions.")
    if args.mode == "player" and (not args.player or not args.league):
        raise ValueError("Le mode 'player' requiert --player et --league.")
    if args.mode == "impact" and (not args.team or not args.player or not args.league):
        raise ValueError("Le mode 'impact' requiert --team, --player et --league.")


def run_from_args(
    args: argparse.Namespace, client: FootballIOClient | None = None
) -> AnalyticsDataset:
    """Exécute le mode demandé à partir d'un Namespace d'arguments et génère les livrables."""
    _validate_mode_args(args)
    provider = getattr(args, "provider", "auto")
    runner = ModesRunner(client=client, provider=provider)

    if args.mode == "match":
        dataset = runner.run_match_mode(match_id=args.match_id, before_iso=args.before)
    elif args.mode == "upcoming":
        dataset = runner.run_upcoming_mode(
            home=args.home,
            away=args.away,
            league=args.league,
            last_n=args.last_n,
            before_iso=args.before,
        )
    elif args.mode == "team":
        dataset = runner.run_team_mode(
            team=args.team,
            league=args.league,
            all_competitions=bool(args.all_competitions),
            before_iso=args.before,
        )
    elif args.mode == "player":
        dataset = runner.run_player_mode(
            player=args.player,
            league=args.league,
            before_iso=args.before,
        )
    else:
        dataset = runner.run_impact_mode(
            team=args.team,
            player=args.player,
            league=args.league,
            before_iso=args.before,
        )

    export_dataset_to_excel(dataset, pathlib.Path(args.out_xlsx))
    export_dataset_to_markdown(dataset, pathlib.Path(args.out_md))
    return dataset


def main(argv: list[str] | None = None) -> None:
    """Exécution CLI principale."""
    parser = build_cli_parser()
    args = parser.parse_args(argv)
    ds = run_from_args(args)
    print(
        f"[OK] Mode '{ds.mode}' exécuté : {len(ds.team_matches)} lignes Matchs_Equipe, "
        f"{len(ds.player_matches)} lignes Joueurs_Par_Match, "
        f"{len(ds.gk_matches)} lignes Gardiens_Par_Match, "
        f"{len(ds.corridors)} lignes Couloirs_Match, "
        f"{len(ds.impacts)} lignes Impact_Absences."
    )


if __name__ == "__main__":
    main()
