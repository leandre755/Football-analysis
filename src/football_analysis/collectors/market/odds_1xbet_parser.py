"""1xBet JSON, GE grouped events, HTML, and CSV parsers."""

from __future__ import annotations

import csv
import re
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from scrapling.parser import Selector

from football_analysis.collectors.core.models import utc_now_iso
from football_analysis.collectors.market.odds_1xbet_math import OddsOption

_STOP_TOKENS = {"vs", "v", "-", "fc", "cf", "sc", "ac"}
_NOISE_LEAGUES = ("alternatifs", "cyber", "3x3", "acl", "table", "esports")


def extract_first_team(match_query: str) -> str:
    """Return the first team name before vs/-/v for Web_SearchZip."""
    parts = re.split(r"\s+(?:vs?\.?|-)\s+", match_query.strip(), maxsplit=1, flags=re.I)
    return parts[0].strip() or match_query.strip()


def select_best_game(
    data: Any,
    match_query: str,
    match_date: str | None = None,
) -> dict[str, Any] | None:
    """Select the best matching football game or return None if no match fits."""
    raw_val = data.get("Value", data) if isinstance(data, dict) else data
    if isinstance(raw_val, list):
        games = raw_val
    elif isinstance(raw_val, dict):
        games = [raw_val]
    else:
        games = []
    if not games:
        return None

    q_low = match_query.lower()
    q_tokens = [t for t in re.split(r"\W+", q_low) if t not in _STOP_TOKENS and len(t) >= 2]
    if not q_tokens:
        return None

    candidates: list[tuple[int, dict[str, Any]]] = []
    for g in games:
        if g.get("SI") is not None and g.get("SI") != 1:
            continue
        label = f"{g.get('O1', '')} {g.get('O2', '')} {g.get('L', '')}".lower()
        if not all(tok in label for tok in q_tokens):
            continue
        score = 100
        league_low = str(g.get("L") or "").lower()
        for noise in _NOISE_LEAGUES:
            if noise in league_low and noise not in q_low:
                score -= 40
        if match_date and g.get("S"):
            g_date = datetime.fromtimestamp(g["S"], tz=UTC).strftime("%Y-%m-%d")
            if g_date != match_date:
                continue
            score += 50
        candidates.append((score, g))

    if not candidates:
        return None
    candidates.sort(key=lambda item: item[0], reverse=True)
    return candidates[0][1]


def _iter_raw_events(game: dict[str, Any]) -> list[tuple[int | None, dict[str, Any]]]:
    items: list[tuple[int | None, dict[str, Any]]] = []
    for ev in game.get("E") or []:
        items.append((ev.get("G"), ev))
    for grp in game.get("GE") or []:
        grp_g = grp.get("G")
        for col in grp.get("E") or []:
            entries = col if isinstance(col, list) else [col]
            for ev in entries:
                if isinstance(ev, dict):
                    items.append((ev.get("G") or grp_g, ev))
    return items


def parse_game_options(game: dict[str, Any]) -> list[OddsOption]:
    """Flatten both E and GE structures into normalized OddsOption rows."""
    options: list[OddsOption] = []
    for g_code, ev in _iter_raw_events(game):
        t_code, odd = ev.get("T"), ev.get("C")
        if odd is None:
            continue
        param = float(ev["P"]) if ev.get("P") is not None else None
        odd_f = float(odd)
        if g_code == 1 and t_code in (1, 2, 3):
            options.append(OddsOption("1X2", {1: "1", 2: "N", 3: "2"}[t_code], None, odd_f))
        elif g_code == 8 and t_code in (4, 5, 6):
            options.append(
                OddsOption("Double Chance", {4: "1X", 5: "12", 6: "X2"}[t_code], None, odd_f)
            )
        elif g_code == 17 and t_code in (9, 10):
            sel = "Over" if t_code == 9 else "Under"
            options.append(OddsOption("Over/Under", sel, param, odd_f))
        elif g_code == 19 and t_code in (180, 181) and param is None:
            options.append(OddsOption("BTTS", "Oui" if t_code == 180 else "Non", None, odd_f))
        elif g_code == 2 and t_code in (7, 8):
            sel = "Handicap Home" if t_code == 7 else "Handicap Away"
            options.append(OddsOption("Handicap", sel, param, odd_f))
        else:
            options.append(OddsOption(f"Group_{g_code}", f"T_{t_code}", param, odd_f))
    return options


def parse_csv_options(path: Path) -> list[OddsOption]:
    """Parse local CSV odds export."""
    options: list[OddsOption] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            if not row.get("odds"):
                continue
            line_raw = row.get("line")
            options.append(
                OddsOption(
                    market=(row.get("market") or "Unknown").strip(),
                    selection=(row.get("selection") or "Unknown").strip(),
                    line=float(line_raw) if line_raw not in (None, "") else None,
                    odds=float(row["odds"]),
                )
            )
    return options


def parse_html_options(html: str) -> list[OddsOption]:
    """Parse saved 1xBet HTML market cards via Scrapling Selector."""
    sel = Selector(html)
    options: list[OddsOption] = []
    for node in sel.css("[data-market]"):
        market = node.attrib.get("data-market") or "Unknown"
        title = " ".join(node.css(".bet-title::text").getall())
        selection = (node.attrib.get("data-selection") or title).strip()
        line_str = node.attrib.get("data-line")
        odd_str = " ".join(
            node.css(".bet-coef::text, [data-odds]::attr(data-odds)").getall()
        ).strip()
        if selection and odd_str:
            try:
                options.append(
                    OddsOption(
                        market=market,
                        selection=selection,
                        line=float(line_str) if line_str else None,
                        odds=float(odd_str),
                    )
                )
            except ValueError:
                continue
    return options


def timestamp_now() -> str:
    """Expose UTC timestamp helper."""
    return utc_now_iso()
