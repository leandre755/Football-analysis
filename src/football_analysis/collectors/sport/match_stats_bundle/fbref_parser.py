"""Parseur HTML des tables de match FBref (Opta) pour enrichir xAG, SCA, GCA, PrgP et PrgC."""

import html as html_lib
import re
from typing import Any

from models import PlayerMatchRow, TeamMatchRow

ROW_RE = re.compile(r"<tr[^>]*>(.*?)</tr>", re.DOTALL)
CELL_RE = re.compile(r'<t[hd][^>]*data-stat="([^"]+)"[^>]*>(.*?)</t[hd]>', re.DOTALL)
TAG_RE = re.compile(r"<[^>]+>")


def parse_fbref_player_metrics(html_content: str) -> dict[str, dict[str, float | int]]:
    """
    Extrait par joueur les métriques Opta exclusives à FBref depuis le HTML d'un match :
    - xAG (`data-stat="xg_assist"`)
    - SCA (`data-stat="sca"`)
    - GCA (`data-stat="gca"`)
    - Progressive Passes (`data-stat="progressive_passes"`)
    - Progressive Carries (`data-stat="progressive_carries"`)
    """
    extracted: dict[str, dict[str, float | int]] = {}
    for row_html in ROW_RE.findall(html_content):
        cells = dict(CELL_RE.findall(row_html))
        if "player" not in cells:
            continue
        p_name = html_lib.unescape(TAG_RE.sub("", cells["player"]).strip())
        if not p_name or p_name.lower() in ("player", "players") or "players" in p_name.lower():
            continue
        entry = extracted.setdefault(p_name, {})
        for fb_key, out_key, is_float in (
            ("xg_assist", "xag", True),
            ("sca", "sca", False),
            ("gca", "gca", False),
            ("progressive_passes", "passes_progressives", False),
            ("progressive_carries", "courses_progressives", False),
        ):
            if fb_key in cells:
                raw = html_lib.unescape(TAG_RE.sub("", cells[fb_key]).strip())
                if raw:
                    try:
                        entry[out_key] = round(float(raw), 3) if is_float else int(float(raw))
                    except ValueError:
                        pass
    return extracted


def enrich_rows_with_fbref(
    team_rows: list[TeamMatchRow],
    player_rows: list[PlayerMatchRow],
    fbref_map: dict[str, dict[str, float | int]],
) -> None:
    """Fusionne en place les 5 métriques Opta FBref (xAG, SCA, GCA, PrgP, PrgC) dans les lignes."""
    if not fbref_map:
        return
    for pr in player_rows:
        matched: dict[str, Any] | None = fbref_map.get(pr.joueur)
        if not matched:
            p_low = pr.joueur.lower()
            matched = next(
                (v for k, v in fbref_map.items() if p_low in k.lower() or k.lower() in p_low),
                None,
            )
        if not matched:
            continue
        if "xag" in matched:
            pr.xag = float(matched["xag"])
        if "sca" in matched:
            pr.sca = int(matched["sca"])
        if "gca" in matched:
            pr.gca = int(matched["gca"])
        if "passes_progressives" in matched:
            pr.passes_progressives = int(matched["passes_progressives"])
        if "courses_progressives" in matched:
            pr.courses_progressives = int(matched["courses_progressives"])

    for tr in team_rows:
        tp = [p for p in player_rows if p.match_id == tr.match_id and p.equipe == tr.equipe]
        prgp_vals = [p.passes_progressives for p in tp if p.passes_progressives is not None]
        sca_vals = [p.sca for p in tp if p.sca is not None]
        gca_vals = [p.gca for p in tp if p.gca is not None]
        if prgp_vals:
            tr.passes_progressives = sum(prgp_vals)
        if sca_vals:
            tr.sca = sum(sca_vals)
        if gca_vals:
            tr.gca = sum(gca_vals)
