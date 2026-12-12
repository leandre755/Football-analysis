#!/usr/bin/env python3
"""Contrôle technique local des fiches reverse d'une campagne (script, pas sous-agent).

Vérifie : fiche présente pour chaque dossier, sections 1 à 6 du format, lien
vers la fiche pré-match résolu, signature modèle/harnais en fin de fichier,
absence de cote/bookmaker/conseil de pari, et cohérence des scores du résumé
JSON de lot avec les données collectées (data_resultats). Rapport seulement :
aucun fichier n'est modifié.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

SECTIONS = [
    "## 1. Prédit contre réel",
    "## 2. Composition et lecture d'entraîneur",
    "## 3. Pourquoi ça a tenu, pourquoi ça a manqué",
    "## 4. Ce que la note aurait dû dire",
    "## 5. Leçon",
    "## 6. Critères et pistes, un par un",
]
BOOKMAKERS = ["1xbet", "bet365", "bwin", "unibet", "pmu", "winamax", "pinnacle", "betway", "melbet", "22bet"]
ODDS_RE = re.compile(r"cote\s+(de|à|d'environ)?\s*\d|\(cote|conseil de pari|mise\s+(totale|de)\b", re.I)
LINK_RE = re.compile(r"\]\(<(\.\./[^>]+)>\)|\]\((\.\./[^)]+)\)")


def score_tuple(text):
    m = re.search(r"(\d+)\s*-\s*(\d+)", str(text or ""))
    return (int(m.group(1)), int(m.group(2))) if m else None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reverse", required=True)
    parser.add_argument("--prematch", required=True)
    args = parser.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    reverse, prematch = pathlib.Path(args.reverse), pathlib.Path(args.prematch)
    problems: list[str] = []
    dos_dir = reverse / "dossiers"
    expected = {}
    for dos in sorted(dos_dir.glob("*_dossier_reverse.md")):
        stem = dos.name[: -len("_dossier_reverse.md")]
        expected[stem] = prematch / f"{stem}.md"
    results = {}
    for path in (reverse / "data_resultats").glob("*.json"):
        stem = path.name.split("__")[0]
        results[stem] = json.loads(path.read_text(encoding="utf-8"))
    resumes: dict[str, dict] = {}
    for path in sorted(reverse.glob("_resume_batch*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as err:
            problems.append(f"{path.name}: JSON illisible ({err})")
            continue
        for m in data.get("matchs", []):
            resumes[m.get("fiche", "")] = m

    for stem, fiche_path in expected.items():
        num_slug = stem
        m = re.match(r"(\d+)_(.*)", stem)
        reverse_name = f"{m.group(1)}_reverse_{m.group(2)}.md" if m else f"{stem}_reverse.md"
        target = reverse / reverse_name
        if not target.exists():
            problems.append(f"{stem}: fiche reverse absente ({reverse_name})")
            continue
        text = target.read_text(encoding="utf-8", errors="replace")
        for sec in SECTIONS:
            if sec not in text:
                problems.append(f"{reverse_name}: section manquante « {sec} »")
        if not re.search(r"\[.+\u2014.+\]\s*$", text.strip()):
            problems.append(f"{reverse_name}: signature modèle/harnais absente en fin de fichier")
        for bm in BOOKMAKERS:
            if bm in text.lower():
                problems.append(f"{reverse_name}: mention bookmaker « {bm} »")
        for hit in ODDS_RE.finditer(text):
            problems.append(f"{reverse_name}: mention de cote/pari suspecte « {hit.group(0)} »")
        links = [g1 or g2 for g1, g2 in LINK_RE.findall(text)]
        prematch_links = [ln for ln in links if ".." in ln and (reverse / ln).resolve().name == fiche_path.name]
        if not prematch_links:
            problems.append(f"{reverse_name}: aucun lien résolu vers la fiche pré-match {fiche_path.name}")
        else:
            resolved = (reverse / prematch_links[0]).resolve()
            if not resolved.exists():
                problems.append(f"{reverse_name}: lien pré-match cassé ({prematch_links[0]})")
        res = resumes.get(stem)
        if res is None:
            problems.append(f"{stem}: absent des résumés de lots JSON")
            continue
        data = results.get(stem, {})
        ft = tuple(data["ft"]) if data.get("ft") else None
        ht = tuple(data["ht"]) if data.get("ht") else None
        if ft:
            if score_tuple(res.get("fin_reelle")) != ft:
                problems.append(f"{stem}: résumé fin_reelle {res.get('fin_reelle')} != collecté {ft}")
            if score_tuple(res.get("mt_reel")) != ht:
                problems.append(f"{stem}: résumé mt_reel {res.get('mt_reel')} != collecté {ht}")
            if bool(res.get("fin_exact")) != (score_tuple(res.get("fin_annonce")) == ft and res.get("fin_annonce") not in (None, "null")):
                # fin_exact doit refléter l'annonce du résumé elle-même
                if score_tuple(res.get("fin_annonce")) == ft and not res.get("fin_exact"):
                    problems.append(f"{stem}: résumé fin_exact incohérent avec ses propres annonces")
        if res.get("event_verdict") not in ("Réussite", "Échec", "Partiel", "Sans prédiction"):
            problems.append(f"{stem}: event_verdict invalide « {res.get('event_verdict')} »")

    print(f"{reverse.name}: {len(expected) - sum(1 for p in problems if 'fiche reverse absente' in p)}/{len(expected)} fiches présentes · résumés: {len(resumes)}")
    if problems:
        print(f"{len(problems)} anomalie(s):")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("AUCUNE ANOMALIE TECHNIQUE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
