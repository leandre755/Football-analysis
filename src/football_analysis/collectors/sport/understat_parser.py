"""Understat JSON/HTML payload parser and Excel sheet builder."""

from __future__ import annotations

import json
import re
from typing import Any

from football_analysis.collectors.core.models import SheetSpec

_JSON_PARSE_RE = re.compile(
    r"var\s+(datesData|playersData|shotsData|teamsData)\s*=\s*JSON\.parse\('([^']+)'\)"
)
_HEX_ESC_RE = re.compile(r"\\x([0-9a-fA-F]{2})")
_UNI_ESC_RE = re.compile(r"\\u([0-9a-fA-F]{4})")
_MATCH_COLS = (
    "date h_a opponent goals_for goals_against xg xga npxg npxga "
    "ppda_att ppda_def ppda_ratio deep_completions xpts"
).split()
_PLAYER_COLS = (
    "player_name position games time_min goals xg npxg assists xa "
    "shots key_passes xg_chain xg_buildup"
).split()


def _to_float(val: Any) -> float | None:
    if val in (None, "", "-"):
        return None
    try:
        return round(float(val), 4)
    except (TypeError, ValueError):
        return None


def _to_int(val: Any) -> int | None:
    if val in (None, "", "-"):
        return None
    try:
        return int(float(val))
    except (TypeError, ValueError):
        return None


def _decode_understat_json_blob(escaped: str) -> Any:
    unescaped = _HEX_ESC_RE.sub(lambda m: chr(int(m.group(1), 16)), escaped)
    unescaped = _UNI_ESC_RE.sub(lambda m: chr(int(m.group(1), 16)), unescaped)
    unescaped = unescaped.replace("\\'", "'").replace('\\"', '"').replace("\\\\", "\\")
    return json.loads(unescaped)


def parse_understat_content(raw_text: str) -> dict[str, Any]:
    """Extract Understat datasets from raw JSON or HTML script tags safely."""
    stripped = raw_text.strip()
    if stripped.startswith("{") or stripped.startswith("["):
        try:
            parsed = json.loads(stripped)
            return parsed if isinstance(parsed, dict) else {"datesData": parsed}
        except json.JSONDecodeError:
            return {}

    extracted: dict[str, Any] = {}
    for var_name, blob in _JSON_PARSE_RE.findall(raw_text):
        try:
            extracted[var_name] = _decode_understat_json_blob(blob)
        except json.JSONDecodeError:
            continue
    return extracted


def build_understat_sheets(
    payload: dict[str, Any],
    *,
    query: str = "",
    entity_type: str = "team",
) -> list[SheetSpec]:
    """Convert parsed Understat payloads into Excel SheetSpec definitions."""
    match_rows: list[list[Any]] = []
    if entity_type != "player":
        for item in payload.get("datesData") or []:
            side = item.get("h_a") or "h"
            opp_side = "a" if side == "h" else "h"
            goals, xg = item.get("goals") or {}, item.get("xG") or {}
            npxg, ppda = item.get("npxG") or {}, item.get("ppda") or {}
            att, defn = _to_float(ppda.get("att")), _to_float(ppda.get("def"))
            ratio = round(att / defn, 2) if (att is not None and defn and defn > 0) else None
            opp_obj = item.get(opp_side)
            opp_name = item.get("opponent") or (
                opp_obj.get("title") if isinstance(opp_obj, dict) else None
            )
            match_rows.append(
                [
                    item.get("datetime"),
                    side,
                    opp_name,
                    _to_int(goals.get(side)),
                    _to_int(goals.get(opp_side)),
                    _to_float(xg.get(side)),
                    _to_float(xg.get(opp_side)),
                    _to_float(npxg.get(side)),
                    _to_float(npxg.get(opp_side)),
                    att,
                    defn,
                    ratio,
                    _to_int(item.get("deep")),
                    _to_float(item.get("xPTS")),
                ]
            )

    q_low = " ".join(query.lower().split())
    player_rows: list[list[Any]] = []
    for pl in payload.get("playersData") or []:
        p_name = str(pl.get("player_name") or "")
        if entity_type == "player" and q_low and q_low not in p_name.lower():
            continue
        player_rows.append(
            [
                pl.get("player_name"),
                pl.get("position"),
                _to_int(pl.get("games")),
                _to_int(pl.get("time")),
                _to_int(pl.get("goals")),
                _to_float(pl.get("xG")),
                _to_float(pl.get("npxG")),
                _to_int(pl.get("assists")),
                _to_float(pl.get("xA")),
                _to_int(pl.get("shots")),
                _to_int(pl.get("key_passes")),
                _to_float(pl.get("xGChain")),
                _to_float(pl.get("xGBuildup")),
            ]
        )

    return [
        SheetSpec(name="Matchs_Understat", columns=_MATCH_COLS, rows=match_rows),
        SheetSpec(name="Joueurs_Understat", columns=_PLAYER_COLS, rows=player_rows),
    ]
