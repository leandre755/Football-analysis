#!/usr/bin/env python3
"""Collecte après-match + dossiers reverse pour une campagne pré-match donnée.

Résout les Match ID FotMob depuis les manifestes du pack (sinon recherche
publique par paires d'équipes filtrée sur la date), télécharge les pages SSR
publiques (jamais l'API matchDetails en 401), extrait un JSON compact par
match (score MT/fin, buts, cartons, remplacements avec minutes, formations,
titulaires, banc, statistiques par période, carte des tirs) puis assemble un
dossier « prédit (fiche figée) vs réel » par fiche. Aucune donnée absente
n'est inventée : les champs manquants restent null et le match est listé.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request

UA = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}
KEY_STATS = [
    "Ball possession", "Expected goals (xG)", "Expected goals on target (xGOT)",
    "xG on target (xGOT)", "Total shots", "Shots on target", "Big chances",
    "Big chances missed", "Corners", "Yellow cards", "Red cards",
    "Fouls committed", "Fouls", "Saves", "Touches in opposition box",
]
GOAL_TYPES = {"goal", "penalty", "own goal", "own_goal", "penalty - scored"}


def http_get(url: str) -> str:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as resp:
        return resp.read().decode("utf-8", errors="replace")


def norm(text: str) -> str:
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def tokens(text: str) -> set[str]:
    return {t for t in norm(text).split() if len(t) >= 3}


def slug_pair(stem: str) -> tuple[str, str] | None:
    body = re.sub(r"^\d+_", "", stem)
    m = re.match(r"(.+?)_vs_(.+)", body)
    return (m.group(1), m.group(2)) if m else None


def read_manifest_ids(prematch: pathlib.Path) -> dict[str, int]:
    """Mappe le slug de fiche (ex. '01_guiseley_vs_notts_county') au Match ID."""
    mapping: dict[str, int] = {}
    for path in sorted(prematch.rglob("MANIFEST*.md")):
        current: str | None = None
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            head = re.match(r"###\s+`?([\w-]+)`?", line.strip())
            if head:
                current = head.group(1)
            mid = re.search(r"Match ID\*\*\s*:\s*`?(\d+)`?", line)
            if mid and current:
                mapping.setdefault(current, int(mid.group(1)))
    return mapping


def resolve_by_search(stem: str, campaign_date: str) -> int | None:
    """Recherche publique FotMob par paires d'équipes, filtrée date + noms."""
    pair = slug_pair(stem)
    if not pair or not campaign_date:
        return None
    home_slug, away_slug = pair
    term = urllib.parse.quote_plus(f"{home_slug.replace('_', ' ')} {away_slug.replace('_', ' ')}")
    try:
        raw = http_get(f"https://www.fotmob.com/api/data/search/suggest?hits=8&lang=en&term={term}")
        payload = json.loads(raw)
    except Exception as err:  # réseau/API : on ne devine pas
        print(f"  [recherche {stem}] échec: {err}", file=sys.stderr)
        return None
    home_toks, away_toks = tokens(home_slug), tokens(away_slug)
    best_id, best_score = None, 0
    for group in payload if isinstance(payload, list) else []:
        for sug in group.get("suggestions", []) or []:
            if sug.get("type") != "match":
                continue
            status = sug.get("status", {}) or {}
            if not status.get("finished"):
                continue
            date = str(sug.get("matchDate") or "")[:10]
            if date != campaign_date:
                continue
            h_toks, a_toks = tokens(str(sug.get("homeTeamName", ""))), tokens(str(sug.get("awayTeamName", "")))
            score = 0
            if home_toks and home_toks <= h_toks:
                score += 40
            if away_toks and away_toks <= a_toks:
                score += 40
            if h_toks and h_toks <= home_toks and a_toks and a_toks <= away_toks:
                score += 20
            if score > best_score:
                best_id, best_score = int(sug["id"]), score
    return best_id if best_score >= 80 else None


def fetch_props(match_id: int, cache_dir: pathlib.Path) -> dict:
    cache_dir.mkdir(parents=True, exist_ok=True)
    cache = cache_dir / f"match_{match_id}.html"
    if cache.exists() and cache.stat().st_size > 0:
        html = cache.read_text(encoding="utf-8", errors="replace")
    else:
        html = http_get(f"https://www.fotmob.com/match/{match_id}")
        cache.write_text(html, encoding="utf-8")
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        return {}
    try:
        return json.loads(m.group(1))["props"]["pageProps"]
    except (json.JSONDecodeError, KeyError):
        return {}


def parse_minute(value) -> int:
    m = re.match(r"(\d+)(?:\+(\d+))?", str(value or ""))
    return int(m.group(1)) + (int(m.group(2)) if m and m.group(2) else 0) if m else 0


def player_name(entry) -> str | None:
    if isinstance(entry, dict):
        return entry.get("name") or (entry.get("player") or {}).get("name")
    return entry


def compact_match(props: dict) -> dict:
    if not props or "general" not in props:
        return {}
    general, header, content = props.get("general", {}), props.get("header", {}), props.get("content", {})
    status = header.get("status", {}) or {}
    events_raw = ((header.get("events", {}) or {}).get("events") or []) or \
        (((content.get("matchFacts", {}) or {}).get("events") or {}).get("events") or [])
    events, goals, cards, subs = [], [], [], []
    ht = None
    home_id = (general.get("homeTeam") or {}).get("id")
    for ev in events_raw:
        etype = str(ev.get("type") or "")
        low = etype.lower()
        rec = {
            "min": parse_minute(ev.get("timeStr", ev.get("time"))),
            "timeStr": str(ev.get("timeStr") or ev.get("time") or ""),
            "type": etype,
            "player": player_name(ev.get("player")) or ev.get("nameStr") or ev.get("name"),
            "home": ev.get("isHome"),
            "card": ev.get("card") or ev.get("cardDescription"),
        }
        events.append(rec)
        # Deux événements « Half » existent (45e puis 90e) : seul celui de la
        # 45e minute donne le score à la pause, l'autre porte le score final.
        lead = re.match(r"(\d+)", str(ev.get("timeStr") or ev.get("time") or ""))
        if low == "half" and ht is None and ev.get("homeScore") is not None and lead and int(lead.group(1)) <= 45:
            ht = [ev.get("homeScore"), ev.get("awayScore")]
        if low == "substitution":
            swap = ev.get("swap") or []
            subs.append({
                "min": rec["timeStr"],
                "in": (swap[0] or {}).get("name") if swap else None,
                "out": (swap[1] or {}).get("name") if len(swap) > 1 else None,
                "home": ev.get("isHome"),
                "injuredOut": bool(ev.get("injuredPlayerOut")),
            })
        elif low in GOAL_TYPES and not ev.get("isPenaltyShootoutEvent"):
            goals.append({**rec, "goalDescription": ev.get("goalDescription"), "ownGoal": bool(ev.get("ownGoal"))})
        elif low == "card":
            cards.append(rec)
    if ht is None and events_raw:
        # Repli : compter les buts tombés dans les 45 premières minutes
        # (minute de tête de l'horodatage, donc "45+2" compte en 1re MT).
        def first_half_goal(g) -> bool:
            head = re.match(r"(\d+)", str(g.get("timeStr") or ""))
            return bool(head) and int(head.group(1)) <= 45
        ht = [sum(1 for g in goals if g.get("home") and first_half_goal(g)),
              sum(1 for g in goals if not g.get("home") and first_half_goal(g))]
    score_str = str(status.get("scoreStr") or "")
    ft = None
    parts = [p.strip() for p in score_str.split("-")]
    if len(parts) == 2 and all(p.isdigit() for p in parts):
        ft = [int(parts[0]), int(parts[1])]
    elif events_raw and events_raw[-1].get("homeScore") is not None:
        ft = [events_raw[-1].get("homeScore"), events_raw[-1].get("awayScore")]
    stats: dict[str, list] = {}
    for period in ("All", "FirstHalf", "SecondHalf"):
        block = ((content.get("stats", {}) or {}).get("Periods", {}) or {}).get(period) or {}
        for group in block.get("stats", []) or []:
            for item in group.get("stats", []) or []:
                if item.get("title") and item.get("stats"):
                    stats[f"{period}:{item['title']}"] = item["stats"]
    shots = []
    for sh in ((content.get("shotmap", {}) or {}).get("shots", []) or []):
        shots.append({
            "min": sh.get("min"), "xg": sh.get("expectedGoals") or sh.get("xG"),
            "type": sh.get("eventType"), "situation": sh.get("situation"),
            "player": player_name(sh.get("player")) or sh.get("playerName"),
            "home": sh.get("teamId") == home_id,
        })
    lineup = content.get("lineup", {}) or {}
    sides = {}
    for key in ("homeTeam", "awayTeam"):
        block = lineup.get(key) or {}
        sides[key] = {
            "formation": block.get("formation"),
            "coach": player_name(block.get("coach")),
            "starters": [player_name(e) for e in (block.get("starters") or [])],
            "bench": [player_name(e) for e in (block.get("subs") or [])],
        }
    return {
        "matchId": general.get("matchId"),
        "home": (general.get("homeTeam") or {}).get("name"),
        "away": (general.get("awayTeam") or {}).get("name"),
        "league": general.get("leagueName") or general.get("parentLeagueName") or "",
        "kickoffUtc": general.get("matchTimeUTC") or general.get("matchTimeUTCDate"),
        "finished": status.get("finished"),
        "ft": ft, "ht": ht, "goals": goals, "cards": cards, "subs": subs,
        "events_minute": events, "stats": stats, "shots": shots, "lineup": sides,
    }


def first_match(pattern: str, text: str) -> str | None:
    m = re.search(pattern, text)
    return m.group(1).strip() if m else None


def extract_prediction(path: pathlib.Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    idx = text.find("## En bref (TL;DR)")
    tldr = text[idx:] if idx != -1 else text[-8000:]
    def note(label: str):
        for ln in tldr.splitlines():
            i = ln.find(label)
            if i == -1:
                continue
            m = re.search(r"(\d+(?:[.,]\d+)?)\s*/\s*10", ln[i:])
            if m:
                return float(m.group(1).replace(",", "."))
        return None
    pred_line = next((ln for ln in tldr.splitlines() if "Prédiction causale la plus probable" in ln), "")
    consequence = pred_line
    if "Conséquence" in pred_line:
        tail = pred_line.split("Conséquence", 1)[1]
        tail = tail.split(":", 1)[1] if ":" in tail else tail
        m = re.match(r"\s*\*\*(.+?)\*\*", tail)
        consequence = m.group(1) if m else tail.strip("* ")
    sec_start = text.find("## 2. Pistes")
    sec = text[sec_start:text.find("\n## 3.", sec_start)] if sec_start != -1 else text
    return {
        "fiche": path.name, "stem": path.stem,
        "prediction": consequence.strip(), "pred_line": pred_line.strip()[:2000],
        "mt": first_match(r"\*\*À la mi-temps\*\*\s*:\s*(.+)", tldr),
        "final": first_match(r"\*\*Score et issue finale\*\*\s*:\s*(.+)", tldr),
        "mt_fin": first_match(r"\*\*`MT / Fin`\*\*\s*:\s*(.+)", tldr),
        "halves": first_match(r"\*\*`1re MT / 2e MT`[^*]*\*\*\s*:\s*(.+)", tldr),
        "note_a": note("Note A"), "note_b": note("Note B"),
        "pistes_appliquees": sorted(set(re.findall(r"\*\*Piste (\d+[ab]?)", sec))),
    }


def label(score) -> str:
    if not score or score[0] is None:
        return "?"
    return "V1" if score[0] > score[1] else ("X" if score[0] == score[1] else "V2")


def parse_score(text):
    m = re.search(r"(\d+)\s*-\s*(\d+)", text or "")
    return (int(m.group(1)), int(m.group(2))) if m else None


def stat_line(stats: dict, period: str, title: str):
    vals = stats.get(f"{period}:{title}")
    if vals and len(vals) >= 2:
        return f"{vals[0]} - {vals[1]}"
    return None


def build_dossier(pred: dict, data: dict | None, prematch: pathlib.Path, reverse: pathlib.Path, raw_name: str) -> str:
    rel_fiche = pathlib.Path(pathlib.Path("evaluations") / prematch.name / pred["fiche"])
    rel_link = _rel_link(reverse, rel_fiche)
    lines = [
        f"# Dossier reverse — {pred['fiche']}", "",
        f"- **Fiche pré-match** : [`{pred['fiche']}`]({rel_link})",
        f"- **Données brutes** : `{raw_name}`", "",
        "## Prédit (fiche figée avant coup d'envoi)",
        f"- **Événement prédit** : {pred.get('prediction')}",
        f"- **Ligne prédiction** : {pred.get('pred_line')}",
        f"- **Mi-temps annoncée** : {pred.get('mt')}",
        f"- **Final annoncé** : {pred.get('final')}",
        f"- **`MT / Fin`** : {pred.get('mt_fin')} · **`1re MT / 2e MT`** : {pred.get('halves')}",
        f"- **Note A** : `{pred.get('note_a')}` · **Note B** : `{pred.get('note_b')}`",
        f"- **Pistes déclarées** : {', '.join(pred.get('pistes_appliquees') or []) or 'aucune'}", "",
    ]
    if not data:
        lines += ["## Réel", "- **Statut** : `null` — match non résolu ou page non exploitable (voir rapport de collecte). Ne rien inventer.", ""]
        return "\n".join(lines) + "\n"
    ft, ht = data.get("ft"), data.get("ht")
    lines += [
        "## Réel",
        f"- **Match** : {data.get('home')} vs {data.get('away')} · {data.get('league')} · `{data.get('kickoffUtc')}`",
        f"- **Page publique** : [FotMob `{data.get('matchId')}`](https://www.fotmob.com/match/{data.get('matchId')})",
        f"- **Score final** : `{ft[0]} - {ft[1]}`" if ft else "- **Score final** : `null`",
        f"- **Score à la pause** : `{ht[0]} - {ht[1]}`" if ht else "- **Score à la pause** : `null`",
    ]
    if ft and ht:
        lines.append(f"- **`MT / Fin` réel** : `{label(ht)} / {label(ft)}` · **`1re MT / 2e MT` réels** : `{label(ht)} / {label([ft[0]-ht[0], ft[1]-ht[1]])}` (`2e MT` : `{ft[0]-ht[0]} - {ft[1]-ht[1]}`)")
    pmt, pfin = parse_score(pred.get("mt")), parse_score(pred.get("final"))
    if pmt and ht:
        lines.append(f"- **Écart MT** : annoncé `{pmt[0]} - {pmt[1]}` vs réel `{ht[0]} - {ht[1]}`")
    if pfin and ft:
        lines.append(f"- **Écart Fin** : annoncé `{pfin[0]} - {pfin[1]}` vs réel `{ft[0]} - {ft[1]}`")
    lines += ["", "## Buts, cartons et remplacements réels"]
    def goal_label(g):
        # Description (penalty, coup franc...) et situation du tir buteur au brut,
        # pour que les penaltys et coups de pied arrêtés ne soient jamais tus.
        shot = next((s for s in data.get("shots", [])
                     if s.get("min") == g.get("min") and s.get("type") in ("Goal", "goal")
                     and (not s.get("player") or not g.get("player") or s.get("player") in str(g.get("player")))), None)
        bits = [str(g.get("type") or "")]
        if g.get("goalDescription"):
            bits.append(str(g.get("goalDescription")))
        if shot and shot.get("situation"):
            bits.append(f"situation {shot.get('situation')}")
        if g.get("ownGoal"):
            bits.append("csc")
        return f"`{g.get('timeStr')}` {'D' if g.get('home') else 'E'} {g.get('player') or '?'} ({', '.join(b for b in bits if b)})"
    lines.append("- **Buts** : " + (" ; ".join(goal_label(g) for g in data.get("goals", [])) or "aucun"))
    lines.append("- **Cartons** : " + (" ; ".join(
        f"`{c.get('timeStr')}` {'D' if c.get('home') else 'E'} {c.get('player') or '?'} ({c.get('card') or c.get('type')})"
        for c in data.get("cards", [])) or "aucun"))
    lines.append("- **Remplacements** : " + (" ; ".join(
        f"`{s.get('min')}` {'D' if s.get('home') else 'E'} {s.get('out') or '?'} -> {s.get('in') or '?'}{' (sorti sur blessure)' if s.get('injuredOut') else ''}"
        for s in data.get("subs", [])) or "aucun"))
    lines += ["", "## Statistiques clés (Domicile - Extérieur)"]
    for period, lab in (("All", "Match"), ("FirstHalf", "1re MT"), ("SecondHalf", "2e MT")):
        rows = [f"`{t}` {v}" for t in KEY_STATS if (v := stat_line(data.get("stats", {}), period, t))]
        lines.append(f"- **{lab}** : " + (" · ".join(rows) if rows else "`null`"))
    for side, is_home in (("Domicile", True), ("Extérieur", False)):
        shots = [s for s in data.get("shots", []) if bool(s.get("home")) is is_home]
        xg = round(sum(float(s.get("xg") or 0) for s in shots), 2)
        lines.append(f"- **Carte des tirs {side}** : `{len(shots)}` tirs pour `{xg}` buts attendus")
    lines += ["", "## Compositions réelles"]
    for side, key in (("Domicile", "homeTeam"), ("Extérieur", "awayTeam")):
        block = (data.get("lineup") or {}).get(key) or {}
        lines.append(f"- **{side}** ({block.get('formation') or 'formation null'}, entraîneur {block.get('coach') or 'null'}) :")
        lines.append(f"  - **Titulaires** : {', '.join(block.get('starters') or []) or 'null'}")
        lines.append(f"  - **Banc (page)** : {', '.join(block.get('bench') or []) or 'null'}")
    return "\n".join(lines) + "\n"


def _rel_link(reverse: pathlib.Path, fiche_rel: pathlib.Path) -> str:
    parts = []
    rev_parts = reverse.parts
    common = 0
    for a, b in zip(rev_parts, fiche_rel.parts):
        if a != b:
            break
        common += 1
    parts += [".."] * (len(rev_parts) - common)
    parts += list(fiche_rel.parts[common:])
    return "/".join(parts)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prematch", required=True)
    parser.add_argument("--reverse", required=True)
    parser.add_argument("--date", default="", help="date de campagne YYYY-MM-DD (recherche de secours)")
    parser.add_argument("--fiches", default="", help="noms de fichiers séparés par virgules (défaut: toutes les fiches NN_*.md)")
    parser.add_argument("--force", action="store_true", help="recollecter même si le JSON existe")
    parser.add_argument("--ids", default="", help="résolutions manuelles vérifiées: stem=matchId,stem2=matchId2")
    args = parser.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    prematch, reverse = pathlib.Path(args.prematch), pathlib.Path(args.reverse)
    res_dir, dos_dir = reverse / "data_resultats", reverse / "dossiers"
    cache_dir, pred_dir = reverse / "cache_ssr", reverse / "data_previsions"
    for d in (res_dir, dos_dir, cache_dir, pred_dir):
        d.mkdir(parents=True, exist_ok=True)
    if args.fiches:
        files = [prematch / f.strip() for f in args.fiches.split(",") if f.strip()]
    else:
        files = [p for p in sorted(prematch.glob("[0-9]*.md")) if re.match(r"\d+_", p.name)]
    manifest_ids = read_manifest_ids(prematch)
    overrides = {}
    for part in args.ids.split(","):
        if "=" in part:
            stem_part, id_part = part.strip().split("=", 1)
            overrides[stem_part] = int(id_part)
    preds = {p.stem: extract_prediction(p) for p in files}
    (pred_dir / "predictions.json").write_text(
        json.dumps(list(preds.values()), ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Manifestes: {len(manifest_ids)} Match ID · Fiches: {len(files)}", file=sys.stderr)
    collected, unresolved, dossiers = 0, [], 0
    for fiche in files:
        stem = fiche.stem
        match_id = manifest_ids.get(stem)
        source = "manifeste"
        if stem in overrides:
            match_id, source = overrides[stem], "manuel vérifié (date/ligue/noms)"
        if not match_id:
            match_id = resolve_by_search(stem, args.date)
            source = "recherche"
        data, raw_name = None, f"{stem}__introuvable.json"
        if match_id:
            raw_path = res_dir / f"{stem}__{match_id}.json"
            raw_name = raw_path.name
            if raw_path.exists() and not args.force:
                data = json.loads(raw_path.read_text(encoding="utf-8"))
            else:
                try:
                    props = fetch_props(int(match_id), cache_dir)
                    data = compact_match(props) or None
                except Exception as err:
                    print(f"[{stem}] SSR échec ({match_id}): {err}", file=sys.stderr)
                    data = None
                if data:
                    data["fiche"] = fiche.name
                    data["id_source"] = source
                    raw_path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
                time.sleep(0.2)
        if data:
            collected += 1
            print(f"[{stem}] ({source} {match_id}) {data.get('home')} {data.get('ft')} {data.get('away')} MT {data.get('ht')} titulaires={len((data.get('lineup') or {}).get('homeTeam', {}).get('starters') or [])} remplacements={len(data.get('subs') or [])}")
        else:
            unresolved.append(stem)
            print(f"[{stem}] NON RÉSOLU (ID={match_id})", file=sys.stderr)
        dossier = build_dossier(preds[stem], data, prematch, reverse, raw_name)
        (dos_dir / f"{stem}_dossier_reverse.md").write_text(dossier, encoding="utf-8")
        dossiers += 1
    print(f"\nCollectés: {collected}/{len(files)} · Dossiers: {dossiers} · Non résolus: {len(unresolved)}")
    for stem in unresolved:
        print(f"  NON RÉSOLU {stem}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
