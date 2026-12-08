#!/usr/bin/env python3
"""Répare les résumés de lots : booléens MT/Fin et mi-temps stricts, pistes trompeuses relues dans les fiches."""

from __future__ import annotations

import json
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parents[1]
PRED = BASE / "data_previsions" / "predictions.json"
RES = BASE / "data_resultats"
LABEL_RE = re.compile(r"\b(V1|V2|X)\s*/\s*(V1|V2|X)\b")


def label(score: tuple[int, int]) -> str:
    return "V1" if score[0] > score[1] else ("X" if score[0] == score[1] else "V2")


def pair(text: str | None) -> tuple[str, str] | None:
    m = LABEL_RE.search(text or "")
    return (m.group(1), m.group(2)) if m else None


def main() -> int:
    preds = {r["num"]: r for r in json.loads(PRED.read_text(encoding="utf-8"))}
    results = {p.name[:2]: json.loads(p.read_text(encoding="utf-8")) for p in RES.glob("[0-9][0-9]_*.json")}
    changed_mt = changed_halves = changed_pistes = 0
    for path in sorted(BASE.glob("_resume_batch*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for match in data["matchs"]:
            num = match["num"]
            pred, res = preds[num], results.get(num, {})
            ft = tuple(res["ft"]) if res.get("ft") else None
            ht = tuple(res.get("ht") or (0, 0))
            mt_fin = pair(pred.get("mt_fin"))
            halves = pair(pred.get("halves"))
            strict_mtfin = bool(mt_fin) and bool(ft) and mt_fin == (label(ht), label(ft))
            strict_halves = bool(halves) and bool(ft) and halves == (label(ht), label((ft[0] - ht[0], ft[1] - ht[1])))
            if match.get("mt_fin_ok") != strict_mtfin:
                changed_mt += 1
                match["mt_fin_ok"] = strict_mtfin
            if match.get("halves_ok") != strict_halves:
                changed_halves += 1
                match["halves_ok"] = strict_halves
            fiche = BASE / f"{num}_reverse_"
            fiche_path = next(iter(BASE.glob(f"{num}_reverse_*.md")), None)
            if fiche_path:
                text = fiche_path.read_text(encoding="utf-8")
                section = text.split("## 6.", 1)[-1]
                found: list[str] = []
                for line in section.splitlines():
                    cells = [c.strip() for c in line.strip().strip("|").split("|")]
                    if len(cells) < 2 or not cells[0].startswith("Piste"):
                        continue
                    if "tromp" in cells[1].lower():
                        found += re.findall(r"\d+[ab]?", cells[0])
                found = list(dict.fromkeys(found))
                if sorted(found) != sorted(str(x) for x in (match.get("pistes_trompeuses") or [])):
                    changed_pistes += 1
                    match["pistes_trompeuses"] = found
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"mt_fin_ok corrigés : {changed_mt} · halves_ok corrigés : {changed_halves} · listes de pistes corrigées : {changed_pistes}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
