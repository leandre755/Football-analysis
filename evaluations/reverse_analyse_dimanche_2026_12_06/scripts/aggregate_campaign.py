#!/usr/bin/env python3
"""Agrège la campagne reverse du dimanche : prédictions, scores réels, verdicts de lots.

Produit une synthèse chiffrée Markdown dans data_previsions/agregat_campagne.md :
- réussite de l'événement prédit (depuis les résumés de lots),
- exactitude des scores MT / Fin et des repères MT-Fin / 1re-2e MT,
- calibration par palier de Note B,
- fréquence des causes invoquées et des pistes trompeuses.
"""

from __future__ import annotations

import json
import pathlib
import re
from collections import Counter

BASE = pathlib.Path(__file__).resolve().parents[1]
PRED_FILE = BASE / "data_previsions" / "predictions.json"
RES_DIR = BASE / "data_resultats"
OUT = BASE / "data_previsions" / "agregat_campagne.md"

LABEL_RE = re.compile(r"\b(V1|V2|X)\s*/\s*(V1|V2|X)\b")
SCORE_RE = re.compile(r"(\d+)\s*-\s*(\d+)")


def label(score: tuple[int, int]) -> str:
    h, a = score
    return "V1" if h > a else ("X" if h == a else "V2")


def first_label_pair(text: str | None) -> tuple[str, str] | None:
    m = LABEL_RE.search(text or "")
    return (m.group(1), m.group(2)) if m else None


def first_score(text: str | None) -> tuple[int, int] | None:
    m = SCORE_RE.search(text or "")
    return (int(m.group(1)), int(m.group(2))) if m else None


def load_results() -> dict[str, dict]:
    out = {}
    for path in RES_DIR.glob("[0-9][0-9]_*.json"):
        out[path.name[:2]] = json.loads(path.read_text(encoding="utf-8"))
    return out


def load_resumes() -> list[dict]:
    matches: list[dict] = []
    for path in sorted(BASE.glob("_resume_batch*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        matches.extend(data.get("matchs", []))
    return matches


def pct(part: int, total: int) -> str:
    return f"{(100 * part / total):.1f} %" if total else "n/a"


def palier(note: float | None) -> str:
    if note is None:
        return "inconnu"
    if note >= 8.0:
        return "8.0+ (limpide)"
    if note >= 7.0:
        return "7.0-7.5 (lisible)"
    if note >= 6.0:
        return "6.0-6.5 (piégeux)"
    return "< 6.0"


def base_rate(event: str, home: str, away: str) -> float | None:
    """Fréquence habituelle documentée (1 789 matchs) de l'événement choisi, si connue."""
    e = (event or "").lower()
    h = (home or "").lower()
    a = (away or "").lower()
    first = lambda name: next((w for w in re.split(r"[\s\-']+", name) if len(w) >= 4), "")  # noqa: E731
    is_home = bool(first(h) and first(h) in e)
    is_away = bool(first(a) and first(a) in e)
    side = "home" if is_home and not is_away else ("away" if is_away and not is_home else None)
    table = {
        "home": {"ne perd pas": 69, "gagne": 44, "marque": 78, "au plus 1 but": 53, "avant la pause": 49, "1re mi-temps": 49, "après la pause": 59, "2e mi-temps": 59},
        "away": {"ne perd pas": 56, "gagne": 31, "marque": 72, "au plus 1 but": 62, "avant la pause": 43, "1re mi-temps": 43, "après la pause": 52, "2e mi-temps": 52},
    }
    if "les deux équipes marquent" in e:
        return 56.0
    if "3 buts ou moins" in e:
        return 67.0
    if "au moins 3 buts" in e or "3 buts ou plus" in e:
        return 56.0
    if "au moins 2 buts" in e or "2 buts ou plus" in e:
        return 79.0
    if "moins de 3 buts" in e:
        return 44.0
    if "0 - 0 à la pause" in e:
        return 28.0
    if "au moins un but après la pause" in e:
        return 81.0
    if side:
        for key, rate in table[side].items():
            if key in e:
                if "ne marque pas" in e:
                    return 100.0 - rate
                return float(rate)
    return None


def main() -> int:
    preds = {r["num"]: r for r in json.loads(PRED_FILE.read_text(encoding="utf-8"))}
    results = load_results()
    resumes = {m["num"]: m for m in load_resumes()}

    def match_flags(num: str) -> dict:
        pred = preds.get(num, {})
        data = results.get(num, {})
        ft = tuple(data["ft"]) if data.get("ft") else None
        ht = tuple(data.get("ht") or (0, 0))
        pair = first_label_pair(pred.get("mt_fin"))
        ps_mt = first_score(pred.get("mt"))
        ps_fin = first_score(pred.get("final"))
        return {
            "mt_exact": ps_mt == ht,
            "fin_exact": ps_fin == ft if ft else False,
            "mtfin_ok": bool(pair) and pair == (label(ht), label(ft)) if ft else False,
            "note_b": pred.get("note_b"),
        }

    n = 0
    mt_exact = fin_exact = mt_label_ok = fin_label_ok = mtfin_ok = halves_ok = 0
    total_goals_pred = total_goals_real = 0
    abs_error_fin: list[int] = []
    one_goal_miss = 0
    by_palier: dict[str, list[bool]] = {}
    cause_counter: Counter[str] = Counter()
    piste_counter: Counter[str] = Counter()
    verdict_counter: Counter[str] = Counter()
    rows = []

    for num, pred in sorted(preds.items()):
        data = results.get(num)
        if not data or not data.get("ft"):
            continue
        n += 1
        ft = tuple(data["ft"])
        ht = tuple(data.get("ht") or (0, 0))
        real_mt, real_fin = label(ht), label(ft)

        pair = first_label_pair(pred.get("mt_fin"))
        pred_mt_lbl, pred_fin_lbl = pair if pair else ("?", "?")
        halves = first_label_pair(pred.get("halves"))
        real_halves = (label(ht), label((ft[0] - ht[0], ft[1] - ht[1])))

        ps_mt = first_score(pred.get("mt"))
        ps_fin = first_score(pred.get("final"))
        mt_e = ps_mt == ht
        fin_e = ps_fin == ft
        mt_ok = pred_mt_lbl == real_mt
        fin_ok = pred_fin_lbl == real_fin
        mtfin_ok_this = mt_ok and fin_ok
        halves_ok_this = bool(halves) and halves == real_halves

        mt_exact += mt_e
        fin_exact += fin_e
        mt_label_ok += mt_ok
        fin_label_ok += fin_ok
        mtfin_ok += mtfin_ok_this
        halves_ok += halves_ok_this
        if ps_fin:
            total_goals_pred += ps_fin[0] + ps_fin[1]
            err = abs(ps_fin[0] - ft[0]) + abs(ps_fin[1] - ft[1])
            abs_error_fin.append(err)
            if err == 1:
                one_goal_miss += 1
        total_goals_real += ft[0] + ft[1]

        res = resumes.get(num, {})
        verdict = res.get("event_verdict")
        if verdict:
            verdict_counter[verdict] += 1
            br = base_rate(res.get("event", ""), data.get("home", ""), data.get("away", ""))
            by_palier.setdefault(palier(pred.get("note_b")), []).append((verdict == "Réussite", br))
        for c in res.get("causes", []) or []:
            cause_counter[str(c)] += 1
        for p in res.get("pistes_trompeuses", []) or []:
            piste_counter[str(p)] += 1

        rows.append(
            {
                "num": num,
                "match": f"{data.get('home')} - {data.get('away')}",
                "pred": pred.get("prediction"),
                "verdict": verdict or "-",
                "mt": f"{ps_mt[0]}-{ps_mt[1]}" if ps_mt else "?",
                "mt_reel": f"{ht[0]}-{ht[1]}",
                "fin": f"{ps_fin[0]}-{ps_fin[1]}" if ps_fin else "?",
                "fin_reel": f"{ft[0]}-{ft[1]}",
                "note_b": pred.get("note_b"),
            }
        )

    lines = ["# Agrégat de campagne reverse-analyse — dimanche 06/12/2026", ""]
    lines += [
        "## Chiffres automatiques (indépendants des résumés)",
        "",
        f"- Matchs traités : `{n}`",
        f"- Score final exact : `{fin_exact}/{n}` ({pct(fin_exact, n)})",
        f"- Score à la mi-temps exact : `{mt_exact}/{n}` ({pct(mt_exact, n)})",
        f"- Issue finale (1/N/2) juste : `{fin_label_ok}/{n}` ({pct(fin_label_ok, n)})",
        f"- Issue à la pause juste : `{mt_label_ok}/{n}` ({pct(mt_label_ok, n)})",
        f"- `MT / Fin` juste : `{mtfin_ok}/{n}` ({pct(mtfin_ok, n)})",
        f"- `1re MT / 2e MT` juste : `{halves_ok}/{n}` ({pct(halves_ok, n)})",
        f"- Buts annoncés au total : `{total_goals_pred}` contre `{total_goals_real}` réels",
        f"- Écart final d'un seul but : `{one_goal_miss}/{n}` matchs",
        f"- Erreur moyenne sur le score final (somme des écarts par équipe) : `{(sum(abs_error_fin)/len(abs_error_fin)):.2f}`",
        "",
    ]
    if verdict_counter:
        lines += ["## Verdict des prédictions causales (résumés de lots)", ""]
        for key in ("Réussite", "Partiel", "Échec"):
            if verdict_counter.get(key):
                lines.append(f"- {key} : `{verdict_counter[key]}/{sum(verdict_counter.values())}` ({pct(verdict_counter[key], sum(verdict_counter.values()))})")
        lines += ["", "### Calibration par palier de Note B", ""]
        for palier_name, vals in sorted(by_palier.items()):
            ok = sum(1 for v, _ in vals if v)
            rates = [r for _, r in vals if r is not None]
            usual = f"`{sum(rates)/len(rates):.0f} %` de fréquence habituelle moyenne sur `{len(rates)}` matchs mesurables" if rates else "fréquence habituelle non mesurée"
            lines.append(f"- `{palier_name}` : `{ok}/{len(vals)}` réussites ({pct(ok, len(vals))}) · {usual}")
        lines += ["", "### Causes invoquées dans les fiches reverse", ""]
        for cause, count in cause_counter.most_common():
            nums = [m["num"] for m in resumes.values() if str(cause) in [str(c) for c in (m.get("causes") or [])]]
            flags = [match_flags(n) for n in nums]
            ok = sum(1 for m in resumes.values() if m["num"] in nums and m.get("event_verdict") == "Réussite")
            fails = sum(1 for m in resumes.values() if m["num"] in nums and m.get("event_verdict") == "Échec")
            fin_ex = sum(1 for f in flags if f["fin_exact"])
            mt_ex = sum(1 for f in flags if f["mt_exact"])
            mtfin = sum(1 for f in flags if f["mtfin_ok"])
            notes = [f["note_b"] for f in flags if f["note_b"]]
            avg_note = f"{sum(notes)/len(notes):.1f}" if notes else "n/a"
            lines.append(
                f"- `Cause n°{cause}` : `{count}` matchs · événements `{ok}` réussites / `{fails}` échecs · score final exact `{fin_ex}` · MT exacte `{mt_ex}` · `MT/Fin` juste `{mtfin}` · Note B moyenne `{avg_note}`"
            )
        lines += ["", "### Pistes jugées trompeuses (croisées aux chiffres)", ""]
        for piste, count in piste_counter.most_common(15):
            nums = [m["num"] for m in resumes.values() if piste in [str(p) for p in (m.get("pistes_trompeuses") or [])]]
            flags = [match_flags(n) for n in nums]
            ok = sum(1 for m in resumes.values() if m["num"] in nums and m.get("event_verdict") == "Réussite")
            fails = sum(1 for m in resumes.values() if m["num"] in nums and m.get("event_verdict") == "Échec")
            fin_ex = sum(1 for f in flags if f["fin_exact"])
            mtfin = sum(1 for f in flags if f["mtfin_ok"])
            lines.append(
                f"- `Piste {piste}` : `{count}` matchs · événements `{ok}` réussites / `{fails}` échecs · score final exact `{fin_ex}` · `MT/Fin` juste `{mtfin}`"
            )
        lines += [""]

    lines += ["## Tableau des matchs", "", "| # | Match | Prédiction | Verdict | MT prédit | MT réel | Fin prédite | Fin réelle | Note B |", "|---|---|---|---|---|---|---|---|---:|"]
    for r in rows:
        lines.append(
            f"| {r['num']} | {r['match']} | {str(r['pred'])[:70]} | {r['verdict']} | {r['mt']} | {r['mt_reel']} | {r['fin']} | {r['fin_reel']} | {r['note_b']} |"
        )
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:30]))
    print(f"...\nÉcrit : {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
