#!/usr/bin/env python3
"""Collecte après-match du dimanche 06/12/2026 via les pages SSR publiques FotMob.

Lit les Match ID depuis les MANIFEST_COLLECTE.md de la campagne pré-match, ouvre
https://www.fotmob.com/match/<matchId> (HTTP 200, jamais /api/data/... qui renvoie 401),
extrait la balise __NEXT_DATA__ et écrit un JSON compact par match dans data_resultats/.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[3]
PREM = ROOT / "evaluations" / "dimanche_2026_12_06_prematch_v3"
OUT_DIR = pathlib.Path(__file__).resolve().parents[1] / "data_resultats"
CACHE_DIR = pathlib.Path(__file__).resolve().parents[1] / "cache_ssr"
MANIFESTS = [
    PREM / "partie1_matchs_01_a_42" / "MANIFEST_COLLECTE.md",
    PREM / "partie2_matchs_43_a_83" / "MANIFEST_COLLECTE.md",
]
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def read_manifest_ids() -> dict[str, int]:
    """Associe le préfixe de fiche (ex. '35') au Match ID FotMob du manifeste."""
    mapping: dict[str, int] = {}
    for path in MANIFESTS:
        if not path.exists():
            continue
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        current: str | None = None
        for line in lines:
            head = re.match(r"###\s+`?(\d{2})_", line.strip())
            if head:
                current = head.group(1)
            mid = re.search(r"Match ID\*\*\s*:\s*`?(\d+)`?", line)
            if mid and current:
                mapping.setdefault(current, int(mid.group(1)))
    return mapping


def fetch_ssr(match_id: int) -> dict:
    """Télécharge la page SSR (avec cache disque) et renvoie pageProps."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache = CACHE_DIR / f"match_{match_id}.html"
    if cache.exists() and cache.stat().st_size > 0:
        html = cache.read_text(encoding="utf-8", errors="replace")
    else:
        url = f"https://www.fotmob.com/match/{match_id}"
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
        try:
            with urllib.request.urlopen(req, timeout=40) as resp:
                html = resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as err:
            print(f"[{match_id}] HTTP {err.code}", file=sys.stderr)
            return {}
        cache.write_text(html, encoding="utf-8")
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        return {}
    try:
        return json.loads(m.group(1))["props"]["pageProps"]
    except (json.JSONDecodeError, KeyError):
        return {}


def parse_minute(time_str: str) -> int:
    """Convertit '45+2' en 47 (minutes entières pour la mi-temps)."""
    s = str(time_str or "")
    m = re.match(r"(\d+)(?:\+(\d+))?", s)
    if not m:
        return 0
    return int(m.group(1)) + (int(m.group(2)) if m.group(2) else 0)


def compact_match(props: dict) -> dict:
    """Réduit pageProps aux champs utiles à la reverse-analyse."""
    if not props or "general" not in props:
        return {}
    general = props.get("general", {})
    header = props.get("header", {})
    content = props.get("content", {})
    status = header.get("status", {})
    score_str = str(status.get("scoreStr") or "")

    ft_h = ft_a = None
    if "-" in score_str:
        parts = [p.strip() for p in score_str.split("-")]
        if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            ft_h, ft_a = int(parts[0]), int(parts[1])

    events: list[dict] = []
    raw_events = (header.get("events", {}) or {}).get("events", []) or []
    if not raw_events:
        raw_events = ((content.get("matchFacts", {}) or {}).get("events") or {}).get("events", []) or []
    for ev in raw_events:
        player = ev.get("player")
        events.append(
            {
                "min": parse_minute(ev.get("timeStr", ev.get("time", ""))),
                "timeStr": ev.get("timeStr"),
                "type": ev.get("type"),
                "player": (player.get("name") if isinstance(player, dict) else player) or ev.get("name"),
                "teamId": ev.get("teamId"),
                "home": ev.get("isHome"),
                "card": ev.get("card"),
                "goalDescription": ev.get("goalDescription"),
            }
        )

    goal_types = {"goal", "penalty", "own goal", "own_goal", "penalty - scored"}
    ht_h = ht_a = 0
    for ev in events:
        in_first_half = ev["min"] <= 45 or str(ev.get("timeStr") or "").startswith("45+")
        if str(ev["type"]).lower() in goal_types and in_first_half:
            if ev["home"]:
                ht_h += 1
            else:
                ht_a += 1
    has_ht = bool(events) and (any(ev["min"] > 45 for ev in events) or bool(status.get("finished")))

    stats: dict[str, list] = {}
    for period in ("All", "FirstHalf", "SecondHalf"):
        block = ((content.get("stats", {}) or {}).get("Periods", {}) or {}).get(period) or {}
        for group in block.get("stats", []) or []:
            for item in group.get("stats", []) or []:
                title = item.get("title")
                vals = item.get("stats")
                if title and vals:
                    stats[f"{period}:{title}"] = vals

    shots: list[dict] = []
    for sh in ((content.get("shotmap", {}) or {}).get("shots", []) or []):
        shots.append(
            {
                "teamId": sh.get("teamId"),
                "min": sh.get("min"),
                "xg": sh.get("expectedGoals") or sh.get("xG"),
                "type": sh.get("eventType"),
                "situation": sh.get("situation"),
                "home": sh.get("teamId") == (general.get("homeTeam") or {}).get("id"),
            }
        )

    lineup = content.get("lineup", {}) or {}
    starters: dict[str, list[str]] = {}
    for side in ("homeTeam", "awayTeam"):
        block = lineup.get(side) or {}
        names = []
        for group in ("starters",):
            for entry in block.get(group, []) or []:
                name = (entry.get("name") or (entry.get("player") or {}).get("name"))
                if name:
                    names.append(name)
        starters[side] = names

    return {
        "matchId": general.get("matchId"),
        "home": (general.get("homeTeam") or {}).get("name"),
        "away": (general.get("awayTeam") or {}).get("name"),
        "league": (general.get("leagueName") or (general.get("parentLeagueName") or "")),
        "kickoffUtc": general.get("matchTimeUTC") or general.get("matchTimeUTCDate"),
        "finished": status.get("finished"),
        "reason": status.get("reason"),
        "ft": [ft_h, ft_a],
        "ht": [ht_h, ht_a] if has_ht else None,
        "events": events,
        "stats": stats,
        "shots": shots,
        "starters": starters,
    }


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    ids = read_manifest_ids()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    files = sorted(p.name for p in PREM.glob("*.md") if re.match(r"\d{2}_", p.name))
    done = 0
    for name in files:
        num = name[:2]
        match_id = ids.get(num)
        if not match_id:
            print(f"[{num}] pas de Match ID dans le manifeste ({name})", file=sys.stderr)
            continue
        out = OUT_DIR / f"{num}_{match_id}.json"
        if out.exists() and out.stat().st_size > 0:
            done += 1
            continue
        props = fetch_ssr(match_id)
        data = compact_match(props)
        if not data:
            print(f"[{num}] extraction impossible ({match_id})", file=sys.stderr)
            continue
        data["fiche"] = name
        out.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        done += 1
        print(f"[{num}] {data['home']} {data['ft']} {data['away']} (MT {data['ht']})")
    print(f"Total: {done}/{len(files)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
