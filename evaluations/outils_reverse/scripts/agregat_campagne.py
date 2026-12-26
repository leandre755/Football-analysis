#!/usr/bin/env python3
"""Agrège une campagne reverse : exactitudes automatiques + verdicts des lots.

Usage : agregat_campagne.py --reverse <dossier_reverse> --label "<titre>"
Lit data_previsions/predictions.json, data_resultats/<stem>__<id>.json et les
_resume_batch*.json du dossier reverse. Écrit l'agrégat Markdown dans le
dossier reverse (data_previsions/agregat_campagne.md) et l'affiche en partie.
Les matchs sans score final collecté (reporté) sont comptés à part, jamais
dans les taux de réussite.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import carnet_calibration  # noqa: E402  (même dossier)

LABEL_RE = re.compile(r"\b(V1|V2|X)\s*/\s*(V1|V2|X)\b")
SCORE_RE = re.compile(r"(\d+)\s*-\s*(\d+)")


def label(score) -> str:
    if not score:
        return "?"
    return "V1" if score[0] > score[1] else ("X" if score[0] == score[1] else "V2")


def first_label_pair(text):
    m = LABEL_RE.search(text or "")
    return (m.group(1), m.group(2)) if m else None


def first_score(text):
    m = SCORE_RE.search(text or "")
    return (int(m.group(1)), int(m.group(2))) if m else None


def pct(part: int, total: int) -> str:
    return f"{(100 * part / total):.1f} %" if total else "n/a"


def palier(note) -> str:
    if note is None:
        return "inconnu"
    if note >= 8.0:
        return "8.0+ (limpide)"
    if note >= 7.0:
        return "7.0-7.5 (lisible)"
    if note >= 6.0:
        return "6.0-6.5 (piégeux)"
    return "< 6.0"


def base_rate(event: str, home: str, away: str):
    """Fréquence habituelle documentée (1 789 matchs, methode/03) si identifiable."""
    e, h, a = (event or "").lower(), (home or "").lower(), (away or "").lower()

    def first(name):
        return next((w for w in re.split(r"[\s\-']+", name) if len(w) >= 4), "")

    is_home = bool(first(h) and first(h) in e)
    is_away = bool(first(a) and first(a) in e)
    side = "home" if is_home and not is_away else ("away" if is_away and not is_home else None)
    table = {
        "home": {"ne perd pas": 69, "gagne": 44, "au plus 1 but": 53,
                 "avant la pause": 49, "1re mi-temps": 49, "après la pause": 59, "2e mi-temps": 59, "marque": 78},
        "away": {"ne perd pas": 56, "gagne": 31, "au plus 1 but": 62,
                 "avant la pause": 43, "1re mi-temps": 43, "après la pause": 52, "2e mi-temps": 52, "marque": 72},
    }
    if "les deux équipes marquent" in e:
        return 56.0
    if "3 buts ou moins" in e:
        return 67.0
    if not side or "dans le match" in e:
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
        if re.search(r"(marque|encaisse) au moins [2-9]", e):
            return None
        for key, rate in table[side].items():
            if key in e:
                if key == "gagne" and "ne gagne pas" in e:
                    return 100.0 - rate
                return 100.0 - rate if "ne marque pas" in e else float(rate)
    return None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reverse", required=True)
    parser.add_argument("--label", default="campagne")
    parser.add_argument("--sans-carnet", action="store_true",
                        help="ne pas verser les prédictions jugées dans le carnet de calibration cumulé")
    args = parser.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    base = pathlib.Path(args.reverse)
    pred_file = base / "data_previsions" / "predictions.json"
    preds = {r["stem"]: r for r in json.loads(pred_file.read_text(encoding="utf-8"))}
    results = {}
    for path in (base / "data_resultats").glob("*.json"):
        stem = path.name.split("__")[0]
        results[stem] = json.loads(path.read_text(encoding="utf-8"))
    resumes: dict[str, dict] = {}
    for path in sorted(base.glob("_resume_batch*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print(f"JSON illisible ignoré: {path}", file=sys.stderr)
            continue
        for m in data.get("matchs", []):
            resumes[m.get("fiche", "")] = m

    def annonce_score(stem, field_pred, field_resume):
        parsed = first_score(preds.get(stem, {}).get(field_pred))
        return parsed if parsed else first_score(resumes.get(stem, {}).get(field_resume))

    def annonce_pair(stem, field_pred, field_resume):
        pair = first_label_pair(preds.get(stem, {}).get(field_pred))
        return pair if pair else first_label_pair(resumes.get(stem, {}).get(field_resume))

    n = n_ht = postponed = 0
    fin_exact = mt_exact = fin_label_ok = mt_label_ok = mtfin_ok = halves_ok = 0
    total_goals_pred = total_goals_real = one_goal_miss = 0
    abs_error_fin: list[int] = []
    by_palier: dict[str, list] = {}
    cause_counter: Counter = Counter()
    piste_counter: Counter = Counter()
    verdict_counter: Counter = Counter()
    rows = []
    calib: list[dict] = []
    reflex_mt00 = reflex_11 = reflex_home = goals_ht_pred = goals_ht_real = 0

    for stem in sorted(preds):
        data = results.get(stem, {})
        pred = preds[stem]
        res = resumes.get(stem, {})
        ft = tuple(data["ft"]) if data.get("ft") else None
        short = re.sub(r"^\d+_", "", stem)
        if not ft:
            postponed += 1
            rows.append((short, f"{data.get('home') or '?'} - {data.get('away') or '?'}",
                         pred.get("prediction"), res.get("event_verdict") or "reporté/non joué",
                         "?", "?", "?", "non joué", pred.get("note_b")))
            continue
        n += 1
        ht = tuple(data["ht"]) if data.get("ht") else None
        ps_mt = annonce_score(stem, "mt", "mt_annonce")
        ps_fin = annonce_score(stem, "final", "fin_annonce")
        pair = annonce_pair(stem, "mt_fin", "mt_fin_annonce")
        halves_pair = annonce_pair(stem, "halves", "halves_annonce")
        real_fin = label(ft)
        fin_e = ps_fin == ft
        fin_ok = bool(pair) and pair[1] == real_fin
        if not pair and ps_fin:
            fin_ok = label(ps_fin) == real_fin
        fin_exact += fin_e
        fin_label_ok += fin_ok
        if ht is not None:
            n_ht += 1
            real_mt = label(ht)
            real_halves = (real_mt, label((ft[0] - ht[0], ft[1] - ht[1])))
            mt_e = ps_mt == ht
            mt_ok = bool(pair) and pair[0] == real_mt
            # Si MT/Fin annoncé absent mais scores annoncés présents, dériver les issues.
            if not pair and ps_mt:
                mt_ok = label(ps_mt) == real_mt
                if ps_fin:
                    pair = (label(ps_mt), label(ps_fin))
            if not halves_pair and ps_mt and ps_fin:
                halves_pair = (label(ps_mt), label((ps_fin[0] - ps_mt[0], ps_fin[1] - ps_mt[1])))
            mt_exact += mt_e
            mt_label_ok += mt_ok
            mtfin_ok += mt_ok and fin_ok
            halves_ok += bool(halves_pair) and halves_pair == real_halves
            reflex_mt00 += ht == (0, 0)
            goals_ht_real += ht[0] + ht[1]
            if ps_mt:
                goals_ht_pred += ps_mt[0] + ps_mt[1]
        if ps_fin:
            total_goals_pred += ps_fin[0] + ps_fin[1]
            err = abs(ps_fin[0] - ft[0]) + abs(ps_fin[1] - ft[1])
            abs_error_fin.append(err)
            one_goal_miss += err == 1
        total_goals_real += ft[0] + ft[1]
        reflex_11 += ft == (1, 1)
        reflex_home += ft[0] > ft[1]
        verdict = res.get("event_verdict")
        note_b = pred.get("note_b") if pred.get("note_b") is not None else res.get("note_b")
        if verdict:
            verdict_counter[verdict] += 1
            if verdict in ("Réussite", "Échec", "Partiel"):
                br = base_rate(res.get("event", ""), data.get("home", ""), data.get("away", ""))
                by_palier.setdefault(palier(note_b), []).append((verdict == "Réussite", br))
                if verdict in ("Réussite", "Échec") and note_b is not None:
                    calib.append({"campagne": args.label, "match": stem, "evenement": res.get("event", ""),
                                  "type": carnet_calibration.type_evenement(res.get("event", "")),
                                  "note_b": float(note_b), "note_a": pred.get("note_a"), "frequence": br,
                                  "reussite": int(verdict == "Réussite"),
                                  "vu_dans_fiche": res.get("vu_dans_fiche")})
        for c in res.get("causes", []) or []:
            cause_counter[str(c)] += 1
        for p in res.get("pistes_trompeuses", []) or []:
            piste_counter[str(p)] += 1
        rows.append((short, f"{data.get('home')} - {data.get('away')}", pred.get("prediction"),
                     verdict or "-", f"{ps_mt[0]}-{ps_mt[1]}" if ps_mt else "?",
                     f"{ht[0]}-{ht[1]}" if ht is not None else "?", f"{ps_fin[0]}-{ps_fin[1]}" if ps_fin else "?",
                     f"{ft[0]}-{ft[1]}", note_b))

    lines = [f"# Agrégat automatique — {args.label}", ""]
    judged = sum(verdict_counter.get(k, 0) for k in ("Réussite", "Partiel", "Échec"))
    lines += [
        "## Chiffres automatiques (prédit figé vs réel collecté)",
        "",
        f"- Matchs joués confrontés : `{n}` · non joués/reportés : `{postponed}`",
        f"- Score final exact : `{fin_exact}/{n}` ({pct(fin_exact, n)})",
        f"- Score à la mi-temps exact : `{mt_exact}/{n_ht}` ({pct(mt_exact, n_ht)})",
        f"- Issue finale juste : `{fin_label_ok}/{n}` ({pct(fin_label_ok, n)})",
        f"- Issue à la pause juste : `{mt_label_ok}/{n_ht}` ({pct(mt_label_ok, n_ht)})",
        f"- `MT / Fin` juste : `{mtfin_ok}/{n_ht}` ({pct(mtfin_ok, n_ht)})",
        f"- `1re MT / 2e MT` juste : `{halves_ok}/{n_ht}` ({pct(halves_ok, n_ht)})",
        f"- Buts annoncés au total : `{total_goals_pred}` contre `{total_goals_real}` réels",
        f"- Écart final d'un seul but : `{one_goal_miss}/{n}` matchs",
        f"- Buts annoncés avant la pause : `{goals_ht_pred}` contre `{goals_ht_real}` réels (sur `{n_ht}` matchs avec score MT)",
        "",
        "### Comparaison aux réflexes sans analyse (methode/05, `15/12/2026`)",
        "",
        f"- Score de pause exact : nous `{pct(mt_exact, n_ht)}` · « toujours `0 - 0` » `{pct(reflex_mt00, n_ht)}`",
        f"- Score final exact : nous `{pct(fin_exact, n)}` · « toujours `1 - 1` » `{pct(reflex_11, n)}`",
        f"- Issue finale : nous `{pct(fin_label_ok, n)}` · « toujours domicile » `{pct(reflex_home, n)}`",
    ]
    if abs_error_fin:
        lines.append(f"- Erreur moyenne sur le score final (somme des écarts par équipe) : `{(sum(abs_error_fin)/len(abs_error_fin)):.2f}` (somme des écarts `{sum(abs_error_fin)}` sur `{len(abs_error_fin)}` matchs)")
    lines.append("")
    if verdict_counter:
        lines += ["## Verdict des prédictions causales (résumés de lots)", ""]
        for key in ("Réussite", "Partiel", "Échec", "Sans prédiction"):
            if verdict_counter.get(key):
                lines.append(f"- {key} : `{verdict_counter[key]}`" + (f" ({pct(verdict_counter[key], judged)})" if judged and key != "Sans prédiction" else ""))
        lines += ["", "### Calibration par palier de Note B", ""]
        for name, vals in sorted(by_palier.items()):
            ok = sum(1 for v, _ in vals if v)
            rates = [r for _, r in vals if r is not None]
            usual = f"`{sum(rates)/len(rates):.0f} %` de fréquence habituelle moyenne sur `{len(rates)}` matchs mesurables" if rates else "fréquence habituelle non mesurée"
            lines.append(f"- `{name}` : `{ok}/{len(vals)}` réussites ({pct(ok, len(vals))}) · {usual}")
        lines += ["", "### Causes invoquées dans les fiches reverse", ""]
        for cause, count in cause_counter.most_common():
            members = [s for s, m in resumes.items() if str(cause) in [str(c) for c in (m.get("causes") or [])]]
            ok = sum(1 for s in members if resumes[s].get("event_verdict") == "Réussite")
            fails = sum(1 for s in members if resumes[s].get("event_verdict") == "Échec")
            fines = sum(1 for s in members if s in preds and results.get(s, {}).get("ft")
                        and annonce_score(s, "final", "fin_annonce") == tuple(results[s]["ft"]))
            notes = [preds[s].get("note_b") for s in members if s in preds and preds[s].get("note_b") is not None]
            avg = f"{sum(notes)/len(notes):.1f}" if notes else "n/a"
            lines.append(f"- `Cause n°{cause}` : `{count}` matchs · événements `{ok}` réussites / `{fails}` échecs · score final exact `{fines}` · Note B moyenne `{avg}`")
        lines += ["", "### Pistes jugées trompeuses (croisées aux verdicts)", ""]
        for piste, count in piste_counter.most_common(15):
            members = [s for s, m in resumes.items() if str(piste) in [str(p) for p in (m.get("pistes_trompeuses") or [])]]
            ok = sum(1 for s in members if resumes[s].get("event_verdict") == "Réussite")
            fails = sum(1 for s in members if resumes[s].get("event_verdict") == "Échec")
            lines.append(f"- `Piste {piste}` : `{count}` matchs · événements `{ok}` réussites / `{fails}` échecs")
        lines.append("")
    if calib:
        lines += ["## Bilan de calibration de la campagne (repères fixes, methode/05 §1)", ""]
        lines += carnet_calibration.section_calibration(calib, "Cette campagne")
        vus = [c for c in calib if not c["reussite"]
                and str(c.get("vu_dans_fiche") or "").strip().lower().startswith("oui")]
        if any(c.get("vu_dans_fiche") is not None for c in calib):
            lines += [f"- Échecs dont la cause était déjà écrite dans la fiche (Cause n°21) : `{len(vus)}`", ""]
        if not args.sans_carnet:
            cumul = carnet_calibration.ajouter(calib)
            lines += [f"Versé au [carnet de calibration](../../outils_reverse/carnet_calibration.md) "
                      f"(`{len(cumul)}` prédictions au total).", ""]
    lines += ["## Tableau des matchs", "",
              "| Match | Prédiction | Verdict | MT prédit | MT réel | Fin prédite | Fin réelle | Note B |",
              "|---|---|---|---|---|---|---|---:|"]
    for r in rows:
        lines.append(f"| {r[1]} | {str(r[2])[:70]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | {r[8]} |")
    out = base / "data_previsions" / "agregat_campagne.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:22]))
    print(f"...\nÉcrit : {out} · Résumés de lots relus : {len(resumes)}/{len(preds)} fiches")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
