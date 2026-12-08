#!/usr/bin/env python3
"""Assemble un dossier de reverse-analyse compact par match : prédit (fiche) vs réel (FotMob SSR)."""

from __future__ import annotations

import json
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parents[1]
PRED_FILE = BASE / "data_previsions" / "predictions.json"
RES_DIR = BASE / "data_resultats"
OUT_DIR = BASE / "dossiers"

KEY_STATS = [
    "Ball possession",
    "Expected goals (xG)",
    "xG on target (xGOT)",
    "Total shots",
    "Shots on target",
    "Big chances",
    "Big chances missed",
    "Corners",
    "Yellow cards",
    "Red cards",
    "Fouls committed",
    "Fouls",
    "Saves",
    "Touches in opposition box",
]


def parse_score(text: str | None) -> tuple[int, int] | None:
    if not text:
        return None
    m = re.search(r"(\d+)\s*-\s*(\d+)", text)
    return (int(m.group(1)), int(m.group(2))) if m else None


def label(score: tuple[int, int] | None) -> str:
    if score is None:
        return "?"
    h, a = score
    return "V1" if h > a else ("X" if h == a else "V2")


def half_label(ft: tuple[int, int], ht: tuple[int, int]) -> str:
    return label((ft[0] - ht[0], ft[1] - ht[1]))


def stat_line(stats: dict, period: str, title: str) -> str | None:
    for key, vals in stats.items():
        if key.startswith(f"{period}:") and key.split(":", 1)[1] == title:
            return f"{vals[0]} - {vals[1]}"
    return None


def goals_timeline(data: dict) -> list[str]:
    goals = []
    for ev in data.get("events", []):
        if str(ev.get("type", "")).lower() in {"goal", "penalty", "own goal", "own_goal", "penalty - scored"}:
            side = "D" if ev.get("home") else "E"
            goals.append(f"`{ev.get('timeStr')}` {side} {ev.get('player') or '?'} ({ev.get('type')})")
    return goals


def cards_timeline(data: dict) -> list[str]:
    cards = []
    for ev in data.get("events", []):
        t = str(ev.get("type", "")).lower()
        if "card" in t or t in {"yellow card", "red card"}:
            side = "D" if ev.get("home") else "E"
            cards.append(f"`{ev.get('timeStr')}` {side} {ev.get('player') or '?'} ({ev.get('card') or ev.get('type')})")
    return cards


def shots_summary(data: dict) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for side, is_home in (("Domicile", True), ("Extérieur", False)):
        shots = [s for s in data.get("shots", []) if bool(s.get("home")) is is_home]
        xg = sum(float(s.get("xg") or 0) for s in shots)
        out[side] = {"tirs": len(shots), "xg": round(xg, 2)}
    return out


def main() -> int:
    preds = {r["num"]: r for r in json.loads(PRED_FILE.read_text(encoding="utf-8"))}
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    count = 0
    for res_path in sorted(RES_DIR.glob("[0-9][0-9]_*.json")):
        num = res_path.name[:2]
        data = json.loads(res_path.read_text(encoding="utf-8"))
        pred = preds.get(num)
        if not pred:
            continue
        ft = tuple(data["ft"]) if data.get("ft") else None
        ht = tuple(data["ht"]) if data.get("ht") else None
        pred_mt = parse_score(pred.get("mt"))
        pred_fin = parse_score(pred.get("final"))
        lines = [
            f"# Dossier reverse `#{num}` — {data.get('home')} vs {data.get('away')}",
            "",
            f"- **Compétition** : {data.get('league')} · **Coup d'envoi** : `{data.get('kickoffUtc')}`",
            f"- **Page publique** : [FotMob `{data.get('matchId')}`](https://www.fotmob.com/match/{data.get('matchId')})",
            f"- **Fiche pré-match** : [`{pred['fiche']}`](../../dimanche_2026_12_06_prematch_v3/{pred['fiche']})",
            f"- **Données brutes** : [`{res_path.name}`](../data_resultats/{res_path.name})",
            "",
            "## Prédit (fiche figée avant coup d'envoi)",
            f"- **Événement prédit** : {pred.get('prediction')}",
            f"- **Mi-temps annoncée** : {pred.get('mt')}",
            f"- **Final annoncé** : {pred.get('final')}",
            f"- **`MT / Fin`** : {pred.get('mt_fin')} · **`1re MT / 2e MT`** : {pred.get('halves')}",
            f"- **Note A (lisibilité)** : `{pred.get('note_a')}` · **Note B (chance que la prédiction passe)** : `{pred.get('note_b')}`",
            "",
            "## Réel",
            f"- **Score final** : `{ft[0]} - {ft[1]}` ({data.get('home')} - {data.get('away')})" if ft else "- **Score final** : `null`",
            f"- **Score à la pause** : `{ht[0]} - {ht[1]}`" if ht else "- **Score à la pause** : `null`",
        ]
        if ft and ht:
            lines += [
                f"- **`MT / Fin` réel** : `{label(ht)} / {label(ft)}` · **`1re MT / 2e MT` réels** : `{label(ht)} / {half_label(ft, ht)}` (`2e MT` : `{ft[0]-ht[0]} - {ft[1]-ht[1]}`)",
            ]
        if pred_mt and ht:
            lines.append(f"- **Écart MT** : annoncé `{pred_mt[0]} - {pred_mt[1]}` vs réel `{ht[0]} - {ht[1]}`")
        if pred_fin and ft:
            lines.append(f"- **Écart Fin** : annoncé `{pred_fin[0]} - {pred_fin[1]}` vs réel `{ft[0]} - {ft[1]}`")
        lines += ["", "## Buts et cartons réels"]
        goals = goals_timeline(data)
        cards = cards_timeline(data)
        lines.append("- **Buts** : " + (" ; ".join(goals) if goals else "aucun"))
        lines.append("- **Cartons/rouges** : " + (" ; ".join(cards) if cards else "aucun"))
        lines += ["", "## Statistiques clés (Domicile - Extérieur)"]
        for period, label_period in (("All", "Match"), ("FirstHalf", "1re MT"), ("SecondHalf", "2e MT")):
            rows = []
            for title in KEY_STATS:
                val = stat_line(data.get("stats", {}), period, title)
                if val:
                    rows.append(f"`{title}` {val}")
            if rows:
                lines.append(f"- **{label_period}** : " + " · ".join(rows))
        summ = shots_summary(data)
        lines.append(
            f"- **Carte des tirs** : Domicile `{summ['Domicile']['tirs']}` tirs pour `{summ['Domicile']['xg']}` buts attendus · Extérieur `{summ['Extérieur']['tirs']}` tirs pour `{summ['Extérieur']['xg']}` buts attendus"
        )
        lines += ["", "## Onzes réels (titulaires)"]
        for side, key in (("Domicile", "homeTeam"), ("Extérieur", "awayTeam")):
            names = data.get("starters", {}).get(key) or []
            lines.append(f"- **{side}** : " + (", ".join(names) if names else "`null`"))
        lines += ["", "## Pistes déclarées dans la fiche"]
        lines.append("- " + (", ".join(f"`{p}`" for p in pred.get("pistes_appliquees", [])) or "aucune"))
        out = OUT_DIR / f"{num}_dossier_reverse.md"
        out.write_text("\n".join(lines) + "\n", encoding="utf-8")
        count += 1
    print(f"{count} dossiers écrits dans {OUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
