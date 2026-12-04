"""Étape 4 — Produire les visuels (boussole + indice) à partir du cache, avec le pipeline du dépôt.

Cette étape utilise le code du dépôt Football-analysis (dossier src, environnement .venv).
Elle ne se connecte à FotMob que via le cache de l'étape 2 : sans cache complet, le pipeline échoue
au lieu d'inventer des données.

Usage : python 04_visuels_match.py --resolution ..\\sortie\\resolution.json --sortie ..\\sortie `
          --src C:\\Users\\OmniM\\Code\\Football-analysis\\src `
          --python C:\\Users\\OmniM\\Code\\Football-analysis\\.venv\\Scripts\\python.exe
Sorties : <sortie>/planches/NN_<domicile>_vs_<exterieur>_06_boussole_scores.png
          et _07_indice_niveau.png
          <sortie>/visuels_bilan.json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

TRANSLITERATION = str.maketrans({"ł": "l", "Ł": "L", "ø": "o", "æ": "ae", "ß": "ss"})


def slug(texte: str) -> str:
    brut = unicodedata.normalize("NFKD", texte.translate(TRANSLITERATION))
    sans_accent = "".join(c for c in brut if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "_", sans_accent.lower()).strip("_")


def main() -> int:
    parseur = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parseur.add_argument("--resolution", required=True, type=Path)
    parseur.add_argument("--sortie", required=True, type=Path)
    parseur.add_argument(
        "--src", required=True, type=Path, help="dossier src du dépôt Football-analysis"
    )
    parseur.add_argument("--python", required=True, type=Path, help="python de .venv du dépôt")
    args = parseur.parse_args()

    cache = args.sortie / "cache"
    planches = args.sortie / "planches"
    planches.mkdir(parents=True, exist_ok=True)
    env = {**os.environ, "PYTHONPATH": str(args.src)}
    resolutions = json.loads(args.resolution.read_text(encoding="utf-8-sig"))

    bilan = []
    for i, r in enumerate(resolutions, 1):
        if r.get("statut_resolution") != "RESOLU":
            continue
        m = r["match"]
        prefixe = f"{i:02d}_{slug(r['domicile']['nom'])}_vs_{slug(r['exterieur']['nom'])}"
        cmd = [
            str(args.python),
            "-m",
            "football_analysis.collectors.cli",
            "match-visuals",
            "--home-id",
            str(r["domicile"]["id"]),
            "--away-id",
            str(r["exterieur"]["id"]),
            "--cutoff-utc",
            m["utc"].replace(".000Z", "Z"),
            "--out-dir",
            str(planches),
            "--prefix",
            prefixe,
            "--competition",
            m["competition_fotmob"],
            "--cache-dir",
            str(cache),
        ]
        p = subprocess.run(
            cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env
        )
        entree = {
            "n": i,
            "prefixe": prefixe,
            "competition": m["competition_fotmob"],
            "code_retour": p.returncode,
        }
        if p.returncode == 0:
            entree["resultat"] = json.loads(p.stdout)
        else:
            entree["erreur"] = p.stderr[-800:]
        bilan.append(entree)
        print(f"[{i:02d}] {prefixe} : {'OK' if p.returncode == 0 else 'ECHEC'}")
        sys.stdout.flush()

    (args.sortie / "visuels_bilan.json").write_text(
        json.dumps(bilan, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    reussis = sum(1 for b in bilan if b["code_retour"] == 0)
    print(f"ok={reussis}/{len(bilan)} -> {args.sortie / 'visuels_bilan.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
