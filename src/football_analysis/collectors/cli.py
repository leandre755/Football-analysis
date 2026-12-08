"""Unified CLI entrypoint for all sporting, press, environment, and market helpers."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from football_analysis.collectors.core.models import WorkbookReport
from football_analysis.collectors.market.coupon_renderer import render_coupon_from_json
from football_analysis.collectors.market.odds_1xbet import scrape_1xbet_odds
from football_analysis.collectors.sport.club_environment import scrape_club_environment
from football_analysis.collectors.sport.fbref import scrape_fbref
from football_analysis.collectors.sport.fotmob import scrape_fotmob
from football_analysis.collectors.sport.local_press import scrape_local_press
from football_analysis.collectors.sport.one_shot_match import (
    collect_match_one_shot,
    generate_boussole_and_index_visuals,
)
from football_analysis.collectors.sport.statsbomb import scrape_statsbomb
from football_analysis.collectors.sport.the_athletic import scrape_the_athletic
from football_analysis.collectors.sport.transfermarkt import scrape_transfermarkt
from football_analysis.collectors.sport.understat import scrape_understat
from football_analysis.collectors.sport.whoscored import scrape_whoscored


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="football-collect")
    sub = parser.add_subparsers(dest="command", required=True)

    for name in ("statsbomb", "whoscored", "transfermarkt", "understat", "fbref", "fotmob"):
        p = sub.add_parser(name)
        p.add_argument("--query", required=True)
        p.add_argument("--type", choices=("team", "player"), default="team")
        p.add_argument("--out", required=True)
        if name in ("whoscored", "transfermarkt", "understat", "fbref", "fotmob"):
            p.add_argument("--local-file", default=None)
        if name == "statsbomb":
            p.add_argument("--max-matches", type=int, default=5)
            p.add_argument("--team-hint", default=None)
        if name == "understat":
            p.add_argument("--season", default="2025")

    p_ath = sub.add_parser("athletic")
    p_ath.add_argument("--query", required=True)
    p_ath.add_argument("--out", required=True)
    p_ath.add_argument("--max-items", type=int, default=20)

    p_lp = sub.add_parser("local-press")
    p_lp.add_argument("--team", required=True)
    p_lp.add_argument("--away-team", default=None)
    p_lp.add_argument("--out", required=True)
    p_lp.add_argument("--max-items", type=int, default=12)
    p_lp.add_argument("--no-full-text", action="store_true")

    p_env = sub.add_parser("club-env")
    p_env.add_argument("--club", required=True)
    p_env.add_argument("--away-club", default=None)
    p_env.add_argument("--date", default=None)
    p_env.add_argument("--out", required=True)

    p_odd = sub.add_parser("odds-1xbet")
    p_odd.add_argument("--match", required=True)
    p_odd.add_argument("--date", default=None)
    p_odd.add_argument("--local-file", default=None)
    p_odd.add_argument("--out", required=True)

    p_cpn = sub.add_parser("coupon-render")
    p_cpn.add_argument("--spec", type=Path, required=True)
    p_cpn.add_argument("--out", type=Path, required=True)
    p_cpn.add_argument("--width", type=int, default=1080)
    p_cpn.add_argument("--logo-cache", type=Path, default=None)

    p_mv = sub.add_parser("match-visuals")
    p_mv.add_argument("--home-id", type=int, required=True)
    p_mv.add_argument("--away-id", type=int, required=True)
    p_mv.add_argument("--cutoff-utc", required=True)
    p_mv.add_argument("--out-dir", type=Path, required=True)
    p_mv.add_argument("--prefix", required=True)
    p_mv.add_argument("--competition", default=None)
    p_mv.add_argument("--cache-dir", type=Path, default=None)
    p_mv.add_argument("--no-vitibet", action="store_true")

    p_os = sub.add_parser("one-shot")
    p_os.add_argument("--home-id", type=int, required=True)
    p_os.add_argument("--away-id", type=int, required=True)
    p_os.add_argument("--cutoff-utc", required=True)
    p_os.add_argument("--out-dir", type=Path, required=True)
    p_os.add_argument("--prefix", required=True)
    p_os.add_argument("--competition", default=None)
    p_os.add_argument("--league-slug", default="premier-league")
    p_os.add_argument("--match-date", default=None)
    p_os.add_argument("--cache-dir", type=Path, default=None)
    p_os.add_argument("--no-vitibet", action="store_true")
    p_os.add_argument("--skip-press", action="store_true")
    p_os.add_argument("--skip-networks", action="store_true")

    for sub_p in sub.choices.values():
        sub_p.add_argument("--strict-live", action="store_true")
    return parser


def _dispatch(args: argparse.Namespace) -> WorkbookReport:
    cmd = args.command
    if cmd == "statsbomb":
        return scrape_statsbomb(
            args.query,
            entity_type=args.type,
            out_path=args.out,
            max_matches=args.max_matches,
            team_hint=args.team_hint,
        )
    if cmd == "whoscored":
        return scrape_whoscored(
            args.query, entity_type=args.type, out_path=args.out, local_file=args.local_file
        )
    if cmd == "transfermarkt":
        return scrape_transfermarkt(
            args.query, entity_type=args.type, out_path=args.out, local_file=args.local_file
        )
    if cmd == "understat":
        return scrape_understat(
            args.query,
            entity_type=args.type,
            out_path=args.out,
            season=args.season,
            local_file=args.local_file,
        )
    if cmd == "fbref":
        return scrape_fbref(
            args.query, entity_type=args.type, out_path=args.out, local_file=args.local_file
        )
    if cmd == "fotmob":
        return scrape_fotmob(
            args.query, entity_type=args.type, out_path=args.out, local_file=args.local_file
        )
    if cmd == "athletic":
        return scrape_the_athletic(args.query, out_path=args.out, max_items=args.max_items)
    if cmd == "local-press":
        return scrape_local_press(
            args.team,
            away_team_name=args.away_team,
            out_path=args.out,
            max_items=args.max_items,
            fetch_full_text=not args.no_full_text,
        )
    if cmd == "club-env":
        return scrape_club_environment(
            args.club, away_club_name=args.away_club, match_date=args.date, out_path=args.out
        )
    return scrape_1xbet_odds(
        args.match, match_date=args.date, out_path=args.out, local_file=args.local_file
    )


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint printing a JSON summary of the generated workbook."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = _build_parser().parse_args(argv)
    if args.command == "coupon-render":
        res = render_coupon_from_json(
            args.spec,
            args.out,
            width_px=args.width,
            logo_cache_dir=args.logo_cache,
        )
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0
    if args.command == "match-visuals":
        res = generate_boussole_and_index_visuals(
            args.home_id,
            args.away_id,
            args.cutoff_utc,
            args.out_dir,
            args.prefix,
            competition_name=args.competition,
            cache_dir=args.cache_dir,
            use_vitibet=not args.no_vitibet,
        )
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0
    if args.command == "one-shot":
        res = collect_match_one_shot(
            args.home_id,
            args.away_id,
            args.cutoff_utc,
            args.out_dir,
            args.prefix,
            competition_name=args.competition,
            league_slug=args.league_slug,
            match_date=args.match_date,
            cache_dir=args.cache_dir,
            use_vitibet=not args.no_vitibet,
            skip_press=args.skip_press,
            skip_networks=args.skip_networks,
        )
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0
    report = _dispatch(args)
    payload: dict[str, Any] = {
        "source": report.source,
        "query": report.query,
        "status": report.status,
        "out_path": args.out,
        "sheets": {s.name: len(s.rows) for s in report.sheets},
        "warnings": report.warnings,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    if args.strict_live and report.status in (
        "BLOCKED_ANTI_BOT",
        "MAINTENANCE_UPSTREAM",
        "NOT_FOUND",
    ):
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
