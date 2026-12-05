"""Usual event frequencies and team series: the starting point of the `Note B`.

Strictly Branch A (pure sport analysis, zero odds, zero betting advice).

Why the usual frequency comes first: replayed on 246 past matches (04/12/2026), the
series of the two teams on the day's venue predicted the next match worse than the
usual frequency alone (series announcing 92 % happened 78 % of the time). The series
is therefore printed as information, never as the estimate itself.

Usage:
    python -m football_analysis.collectors.sport.reference_rates
        --cache evaluations/<campaign>/cache --before 2026-12-04T19:00:00Z
        --home <fotmob_team_id> --away <fotmob_team_id> [--league <id>]
"""

from __future__ import annotations

import argparse
import io
import json
import sys
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path

Score = tuple[int, int]
# Un résultat n'est connu qu'une fois le match fini : sans cette marge, un match
# commencé juste avant le coup d'envoi visé ferait entrer une information future.
RESULT_DELAY = timedelta(hours=3)


@dataclass(frozen=True)
class FinishedMatch:
    """One finished match, home side first in every score."""

    match_id: int
    kickoff: datetime
    home_id: int
    away_id: int
    league_id: int
    ht: Score
    ft: Score


EVENTS: dict[str, Callable[[Score, Score], bool]] = {
    "Domicile gagne": lambda ht, ft: ft[0] > ft[1],
    "Extérieur gagne": lambda ht, ft: ft[1] > ft[0],
    "Domicile ne perd pas": lambda ht, ft: ft[0] >= ft[1],
    "Extérieur ne perd pas": lambda ht, ft: ft[1] >= ft[0],
    "Domicile pas mené à la pause": lambda ht, ft: ht[0] >= ht[1],
    "Extérieur pas mené à la pause": lambda ht, ft: ht[1] >= ht[0],
    "Domicile marque": lambda ht, ft: ft[0] >= 1,
    "Extérieur marque": lambda ht, ft: ft[1] >= 1,
    "Domicile marque avant la pause": lambda ht, ft: ht[0] >= 1,
    "Extérieur marque avant la pause": lambda ht, ft: ht[1] >= 1,
    "Domicile marque au plus 1 but": lambda ht, ft: ft[0] <= 1,
    "Extérieur marque au plus 1 but": lambda ht, ft: ft[1] <= 1,
    "Domicile marque après la pause": lambda ht, ft: ft[0] > ht[0],
    "Extérieur marque après la pause": lambda ht, ft: ft[1] > ht[1],
    "Les deux équipes marquent": lambda ht, ft: min(ft) >= 1,
    "2 buts ou plus": lambda ht, ft: sum(ft) >= 2,
    "3 buts ou plus": lambda ht, ft: sum(ft) >= 3,
    "3 buts ou moins": lambda ht, ft: sum(ft) <= 3,
    "Au moins un but après la pause": lambda ht, ft: sum(ft) > sum(ht),
    "0 - 0 à la pause": lambda ht, ft: ht == (0, 0),
}


def parse_utc(text: str) -> datetime:
    """Parse an ISO time and refuse one without a time zone."""
    moment = datetime.fromisoformat(text.replace("Z", "+00:00"))
    if moment.tzinfo is None:
        raise ValueError(f"Time zone required: {text!r}")
    return moment


def _score(pair: tuple[object, object]) -> Score:
    """Refuse a score that is not made of two non-negative integers."""
    if not all(type(value) is int and value >= 0 for value in pair):
        raise ValueError(f"Unreadable score: {pair!r}")
    return pair[0], pair[1]


def parse_match(payload: dict) -> FinishedMatch | None:
    """Read one cached FotMob match page; None if the match is not a finished result."""
    general = payload["general"]
    status = payload["header"]["status"]
    if not status.get("finished") or status.get("cancelled") or status.get("awarded"):
        return None
    facts = (payload.get("content") or {}).get("matchFacts") or {}
    events = (facts.get("events") or {}).get("events") or []
    halves = {
        e.get("halfStrShort"): (e.get("homeScore"), e.get("awayScore"))
        for e in events
        if isinstance(e, dict) and e.get("type") == "Half"
    }
    ht, ft = halves.get("HT"), halves.get("FT")
    if ht is None or ft is None or None in ht or None in ft:
        return None
    return FinishedMatch(
        match_id=int(general["matchId"]),
        kickoff=parse_utc(general["matchTimeUTCDate"]),
        home_id=int(general["homeTeam"]["id"]),
        away_id=int(general["awayTeam"]["id"]),
        league_id=int(general.get("parentLeagueId") or general["leagueId"]),
        ht=_score(ht),
        ft=_score(ft),
    )


def load_matches(
    cache_dirs: Iterable[Path], before: datetime
) -> tuple[list[FinishedMatch], int, list[int]]:
    """Results known at `before`, plus unreadable file count and conflicting match ids.

    A match id cached with two different results is excluded rather than guessed.
    """
    found: dict[int, FinishedMatch] = {}
    conflicts: set[int] = set()
    unreadable = 0
    for folder in cache_dirs:
        if not folder.is_dir():
            raise FileNotFoundError(f"Cache folder not found: {folder}")
        for path in sorted(folder.glob("match_*.json")):
            try:
                match = parse_match(json.loads(path.read_text(encoding="utf-8-sig")))
            except (OSError, ValueError, KeyError, TypeError, AttributeError):
                unreadable += 1
                continue
            if match is None or match.kickoff + RESULT_DELAY > before:
                continue
            known = found.setdefault(match.match_id, match)
            if (known.home_id, known.away_id, known.ht, known.ft) != (
                match.home_id,
                match.away_id,
                match.ht,
                match.ft,
            ):
                conflicts.add(match.match_id)
    kept = [m for m in found.values() if m.match_id not in conflicts]
    return sorted(kept, key=lambda m: m.kickoff), unreadable, sorted(conflicts)


def usual_rates(matches: list[FinishedMatch]) -> dict[str, float]:
    """Share of all matches in which each event happened."""
    if not matches:
        raise ValueError("No finished match before the cut-off: no usual frequency.")
    return {
        name: sum(test(m.ht, m.ft) for m in matches) / len(matches) for name, test in EVENTS.items()
    }


def team_series(
    matches: list[FinishedMatch], team_id: int, at_home: bool, league_id: int | None = None
) -> dict[str, tuple[int, int]]:
    """(times the event happened, matches) for one team on one venue."""
    own = [
        m
        for m in matches
        if (m.home_id if at_home else m.away_id) == team_id
        and (league_id is None or m.league_id == league_id)
    ]
    return {name: (sum(test(m.ht, m.ft) for m in own), len(own)) for name, test in EVENTS.items()}


def format_markdown(
    matches: list[FinishedMatch], home_id: int, away_id: int, league_id: int | None = None
) -> str:
    """Table: usual frequency first, then both series for information."""
    usual = usual_rates(matches)
    home = team_series(matches, home_id, True, league_id)
    away = team_series(matches, away_id, False, league_id)
    lines = [
        f"Fréquence habituelle sur {len(matches)} matchs terminés avant le coup d'envoi.",
        "Chaque série compte le même fait de match : dans les réceptions de l'équipe à domicile,",
        "puis dans les déplacements de l'équipe visiteuse.",
        "",
        "| Événement | Fréquence habituelle | Série à domicile | Série à l'extérieur |",
        "|---|---:|---:|---:|",
    ]
    scope = "toutes compétitions" if league_id is None else f"compétition {league_id} seule"
    lines.insert(3, f"Séries : {scope}.")
    for name, rate in usual.items():
        cells = " | ".join(f"{k} / {n}" for k, n in (home[name], away[name]))
        lines.append(f"| {name} | {rate:.0%} | {cells} |")
    lines += ["", "Les séries sont une information : seules, elles ne prédisent pas le match."]
    for team_id, series, venue in ((home_id, home, "à domicile"), (away_id, away, "à l'extérieur")):
        if not next(iter(series.values()))[1]:
            lines.append(f"Attention : aucun match {venue} de l'équipe {team_id} dans le cache.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    """Command line entry point."""
    parser = argparse.ArgumentParser(description="Fréquences habituelles et séries d'un match.")
    parser.add_argument("--cache", action="append", required=True, type=Path)
    parser.add_argument("--before", required=True, help="Coup d'envoi du match visé (UTC).")
    parser.add_argument("--home", required=True, type=int)
    parser.add_argument("--away", required=True, type=int)
    parser.add_argument("--league", type=int, default=None, help="Limite les séries.")
    args = parser.parse_args(argv)
    # Une sortie redirigée sous Windows serait sinon écrite en cp1252 et illisible.
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    matches, unreadable, conflicts = load_matches(args.cache, parse_utc(args.before))
    if not matches:
        parser.error(f"No finished match before the cut-off ({unreadable} unreadable file(s)).")
    print(format_markdown(matches, args.home, args.away, args.league))
    if unreadable:
        print(f"\nFichiers de cache illisibles ignorés : {unreadable}.")
    if conflicts:
        print(f"\nMatchs écartés car enregistrés avec deux résultats différents : {conflicts}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
