"""Overround removal math and Excel sheet builder for 1xBet odds."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any

from football_analysis.collectors.core.models import SheetSpec


@dataclass(slots=True)
class OddsOption:
    """Single normalized betting option row."""

    market: str
    selection: str
    line: float | None
    odds: float


def _pair_overround(odd_a: float | None, odd_b: float | None) -> float | None:
    if odd_a and odd_b and odd_a > 0 and odd_b > 0:
        return round((1.0 / odd_a) + (1.0 / odd_b), 6)
    return None


def _net_prob(odd: float | None, overround: float | None) -> float | None:
    if odd and overround and odd > 0 and overround > 0:
        return round((1.0 / odd) / overround, 6)
    return None


def _build_1x2_dc_rows(
    options: list[OddsOption],
    match_meta: dict[str, Any] | None,
    match_date: str | None,
) -> list[list[Any]]:
    odds_1x2 = {o.selection: o.odds for o in options if o.market == "1X2"}
    ov_1x2: float | None = None
    p_net = {"1": None, "N": None, "2": None}
    if all(k in odds_1x2 and odds_1x2[k] > 0 for k in ("1", "N", "2")):
        inv = {k: 1.0 / odds_1x2[k] for k in ("1", "N", "2")}
        ov_1x2 = round(sum(inv.values()), 6)
        p_net = {k: round(inv[k] / ov_1x2, 6) for k in ("1", "N", "2")}

    rows: list[list[Any]] = []
    if match_meta:
        ts_val = match_meta.get("S")
        ko = datetime.fromtimestamp(ts_val, tz=UTC).strftime("%Y-%m-%d") if ts_val else match_date
        rows.append(
            [
                "Match_Info",
                f"{match_meta.get('O1')} vs {match_meta.get('O2')} ({ko or 'date_null'})",
                None,
                None,
                None,
                None,
            ]
        )

    for sel in ("1", "N", "2"):
        o_val = odds_1x2.get(sel)
        rows.append(
            [
                "1X2",
                sel,
                o_val,
                round(1.0 / o_val, 6) if o_val and o_val > 0 else None,
                ov_1x2,
                p_net.get(sel),
            ]
        )

    dc_odds = {o.selection: o.odds for o in options if o.market == "Double Chance"}
    dc_pairs = {
        "1X": ("1", "N"),
        "12": ("1", "2"),
        "X2": ("N", "2"),
    }
    for sel, (a_key, b_key) in dc_pairs.items():
        o_val = dc_odds.get(sel)
        pa, pb = p_net[a_key], p_net[b_key]
        p_ref = round(pa + pb, 6) if (pa is not None and pb is not None) else None
        rows.append(
            [
                "Double Chance",
                sel,
                o_val,
                round(1.0 / o_val, 6) if o_val and o_val > 0 else None,
                None,
                p_ref,
            ]
        )
    return rows


def _build_ou_rows(options: list[OddsOption]) -> list[list[Any]]:
    by_line: dict[float | None, dict[str, float]] = {}
    for o in options:
        if o.market == "Over/Under":
            by_line.setdefault(o.line, {})[o.selection] = o.odds

    rows: list[list[Any]] = []
    for line_val in sorted(by_line, key=lambda x: x if x is not None else 999.0):
        pair = by_line[line_val]
        ov, un = pair.get("Over"), pair.get("Under")
        ov_pair = _pair_overround(ov, un)
        rows.append(
            [
                line_val,
                ov,
                un,
                ov_pair,
                _net_prob(ov, ov_pair),
                _net_prob(un, ov_pair),
            ]
        )
    return rows


def _build_btts_handicap_rows(options: list[OddsOption]) -> list[list[Any]]:
    rows: list[list[Any]] = []
    btts = {o.selection: o.odds for o in options if o.market == "BTTS"}
    if btts:
        y_o, n_o = btts.get("Oui"), btts.get("Non")
        b_ov = _pair_overround(y_o, n_o)
        rows.append(["BTTS", None, y_o, n_o, b_ov, _net_prob(y_o, b_ov), _net_prob(n_o, b_ov)])

    hcap_lines: dict[float | None, dict[str, float]] = {}
    for o in options:
        if o.market == "Handicap":
            if o.line is None:
                canon: float | None = None
            elif o.selection == "Handicap Away":
                canon = 0.0 if o.line == 0 else -o.line
            else:
                canon = 0.0 if o.line == 0 else o.line
            hcap_lines.setdefault(canon, {})[o.selection] = o.odds
    for line_val in sorted(hcap_lines, key=lambda x: x if x is not None else 999.0):
        pair = hcap_lines[line_val]
        h_o, a_o = pair.get("Handicap Home"), pair.get("Handicap Away")
        h_ov = _pair_overround(h_o, a_o)
        rows.append(
            ["Handicap", line_val, h_o, a_o, h_ov, _net_prob(h_o, h_ov), _net_prob(a_o, h_ov)]
        )
    return rows


def build_market_sheets(
    match_meta: dict[str, Any] | None,
    options: list[OddsOption],
    match_date: str | None,
) -> list[SheetSpec]:
    """Build all market Excel sheets with rigorous vig removal."""
    return [
        SheetSpec(
            name="Resume_1X2_et_DC",
            columns=[
                "marche",
                "issue",
                "cote",
                "p_implicite_brute",
                "overround",
                "p_marche_nette",
            ],
            rows=_build_1x2_dc_rows(options, match_meta, match_date),
        ),
        SheetSpec(
            name="Over_Under_Lignes",
            columns=[
                "ligne",
                "cote_over",
                "cote_under",
                "overround_paire",
                "p_nette_over",
                "p_nette_under",
            ],
            rows=_build_ou_rows(options),
        ),
        SheetSpec(
            name="BTTS_et_Handicaps",
            columns=[
                "marche",
                "ligne",
                "cote_option_1",
                "cote_option_2",
                "overround_paire",
                "p_nette_1",
                "p_nette_2",
            ],
            rows=_build_btts_handicap_rows(options),
        ),
        SheetSpec(
            name="Toutes_Options_Brutes",
            columns=["marche", "selection", "ligne", "cote"],
            rows=[[o.market, o.selection, o.line, o.odds] for o in options],
        ),
    ]
