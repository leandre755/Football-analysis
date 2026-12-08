#!/usr/bin/env python3
"""Extrait des fiches pré-match du dimanche : événement prédit, scores MT/Fin, notes A/B, pistes appliquées."""

from __future__ import annotations

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[3]
PREM = ROOT / "evaluations" / "dimanche_2026_12_06_prematch_v3"
OUT = pathlib.Path(__file__).resolve().parents[1] / "data_previsions" / "predictions.json"


def norm_number(text: str) -> float | None:
    m = re.search(r"(\d+(?:[.,]\d+)?)", text or "")
    return float(m.group(1).replace(",", ".")) if m else None


def tldr_block(text: str) -> str:
    idx = text.find("## En bref (TL;DR)")
    return text[idx:] if idx != -1 else text[-6000:]


def first_match(pattern: str, text: str, flags: int = 0) -> str | None:
    m = re.search(pattern, text, flags)
    return m.group(1).strip() if m else None


def line_with(text: str, keyword: str) -> str:
    for ln in text.splitlines():
        if keyword in ln:
            return ln
    return ""


def extract_note(tldr: str, label: str) -> float | None:
    for ln in tldr.splitlines():
        idx = ln.find(label)
        if idx == -1:
            continue
        m = re.search(r"(\d+(?:[.,]\d+)?)\s*/\s*10", ln[idx:])
        if m:
            return float(m.group(1).replace(",", "."))
    return None


def extract_consequence(pred_line: str) -> str:
    if "Conséquence" not in pred_line:
        return pred_line.replace("**", "").strip()
    tail = pred_line.split("Conséquence", 1)[1]
    if ":" in tail:
        tail = tail.split(":", 1)[1]
    tail = tail.strip()
    m = re.match(r"\*\*(.+?)\*\*", tail)
    if m:
        return m.group(1).strip()
    return tail.strip("*` ").split(".")[0].strip()


def parse_fiche(path: pathlib.Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    tldr = tldr_block(text)
    num = path.name[:2]

    mt = first_match(r"\*\*À la mi-temps\*\*\s*:\s*(.+)", tldr)
    final = first_match(r"\*\*Score et issue finale\*\*\s*:\s*(.+)", tldr)
    mt_fin = first_match(r"\*\*`MT / Fin`\*\*\s*:\s*(.+)", tldr)
    halves = first_match(r"\*\*`1re MT / 2e MT`[^*]*\*\*\s*:\s*(.+)", tldr)
    note_a = extract_note(tldr, "Note A")
    note_b = extract_note(tldr, "Note B")

    pred_line = line_with(tldr, "Prédiction causale la plus probable")
    consequence = extract_consequence(pred_line)

    pistes = re.findall(r"\*\*Piste (\d+[ab]?)", text)
    return {
        "num": num,
        "fiche": path.name,
        "prediction": (consequence or "").strip(),
        "mt": mt,
        "final": final,
        "mt_fin": mt_fin,
        "halves": halves,
        "note_a": note_a,
        "note_b": note_b,
        "pistes_appliquees": pistes,
        "pred_line": pred_line.strip()[:1500],
    }


def main() -> int:
    try:
        import sys

        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    OUT.parent.mkdir(parents=True, exist_ok=True)
    rows = [parse_fiche(p) for p in sorted(PREM.glob("[0-9][0-9]_*.md"))]
    OUT.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(rows)} fiches -> {OUT}")
    for r in rows:
        print(f"{r['num']} | {r['prediction'][:80]} | MT {r['mt']} | Fin {r['final']} | A {r['note_a']} B {r['note_b']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
