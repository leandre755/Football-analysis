"""Étape 5 (facultative, à relancer avant le coup d'envoi) — Contexte pré-match.

Pour chaque match résolu (même numérotation NN que resolution.json) :
  - météo         : commande club-env du dépôt (Open-Meteo, coordonnées du stade)
                    -> <sortie>/contexte/meteo/NN_<prefixe>.xlsx
  - presse locale : commande local-press du dépôt (articles, cotes masquées)
                    -> <sortie>/contexte/presse/NN_<prefixe>.xlsx
  - FotMob        : page du match, blocs `lineup` et `weather`
                    -> <sortie>/contexte/fotmob/NN_<prefixe>.json

Une composition n'est rangée comme « probable » que si FotMob la marque `predicted`.
`lastStarting11` est le dernier onze de départ connu de l'équipe : ce n'est pas une prédiction,
il est rangé à part sous `derniere_composition_connue`.

Usage : python 05_contexte_match.py --resolution ..\\sortie\\resolution.json --sortie ..\\sortie `
          --src C:\\Users\\OmniM\\Code\\Football-analysis\\src `
          --python C:\\Users\\OmniM\\Code\\Football-analysis\\.venv\\Scripts\\python.exe `
          [--etapes meteo presse fotmob] [--numeros NN ...]
Sorties : <sortie>/contexte/manifeste_<etape>.json (une entrée par match, statuts et avertissements)
Avec --numeros, seuls les matchs indiqués sont relancés ; leurs entrées du manifeste
sont remplacées, les autres entrées sont conservées.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import unicodedata
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fotmob_publique import BASE, lire_page, page_props  # noqa: E402

ETAPES = ("meteo", "presse", "fotmob")
TRANSLITERATION = str.maketrans({"ł": "l", "Ł": "L", "ø": "o", "æ": "ae", "ß": "ss"})


def slug(texte: str) -> str:
    brut = unicodedata.normalize("NFKD", texte.translate(TRANSLITERATION))
    sans_accent = "".join(c for c in brut if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "_", sans_accent.lower()).strip("_")


def maintenant() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def lancer_cli(python: Path, src: Path, arguments: list[str]) -> tuple[int, dict | None, str]:
    """Lance une commande du dépôt ; renvoie (code, résumé JSON ou None, diagnostic)."""
    env = {**os.environ, "PYTHONPATH": str(src)}
    cmd = [str(python), "-X", "utf8", "-m", "football_analysis.collectors.cli", *arguments]
    p = subprocess.run(
        cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env
    )
    if p.returncode != 0:
        return p.returncode, None, p.stderr[-800:]
    try:
        return 0, json.loads(p.stdout), ""
    except json.JSONDecodeError:
        return 0, None, p.stdout[-800:]


def resume_cli(code: int, resume: dict | None, erreur: str) -> dict:
    return {
        "statut": "OK" if code == 0 and resume and resume.get("status") == "OK" else "ECHEC",
        "code_retour": code,
        "feuilles": (resume or {}).get("sheets"),
        "avertissements": (resume or {}).get("warnings", []),
        "erreur": erreur or None,
    }


def etape_meteo(m: dict, prefixe: str, python: Path, src: Path, dossier: Path) -> dict:
    fichier = dossier / f"{prefixe}.xlsx"
    code, resume, erreur = lancer_cli(
        python,
        src,
        [
            "club-env",
            "--club",
            m["domicile"]["nom"],
            "--away-club",
            m["exterieur"]["nom"],
            "--date",
            m["match"]["utc"][:10],
            "--out",
            str(fichier),
        ],
    )
    return resume_cli(code, resume, erreur) | {"fichier": f"meteo/{fichier.name}"}


def etape_presse(m: dict, prefixe: str, python: Path, src: Path, dossier: Path) -> dict:
    fichier = dossier / f"{prefixe}.xlsx"
    code, resume, erreur = lancer_cli(
        python,
        src,
        [
            "local-press",
            "--team",
            m["domicile"]["nom"],
            "--away-team",
            m["exterieur"]["nom"],
            "--out",
            str(fichier),
        ],
    )
    return resume_cli(code, resume, erreur) | {"fichier": f"presse/{fichier.name}"}


def cote_equipe(equipe: dict) -> dict:
    def joueur(j: dict) -> dict:
        return {
            "nom": j.get("name"),
            "numero": j.get("shirtNumber"),
            "position_id": j.get("positionId"),
        }

    entraineur = equipe.get("coach")
    return {
        "equipe": equipe.get("name"),
        "formation": equipe.get("formation"),
        "entraineur": entraineur.get("name") if isinstance(entraineur, dict) else None,
        "titulaires": [joueur(j) for j in equipe.get("starters") or []],
        "remplacants": [joueur(j) for j in equipe.get("subs") or []],
        "indisponibles": equipe.get("unavailable") or [],
    }


def etape_fotmob(m: dict, prefixe: str, dossier: Path) -> dict:
    url = m["match"]["url_page"]
    code, texte = lire_page(BASE + url)
    if code != 200:
        return {"statut": f"HTTP {code}", "fichier": None}
    contenu = page_props(texte).get("content") or {}
    lineup = contenu.get("lineup") or {}
    type_lineup = lineup.get("lineupType")
    equipes = None
    if lineup.get("homeTeam") and lineup.get("awayTeam"):
        equipes = {
            "domicile": cote_equipe(lineup["homeTeam"]),
            "exterieur": cote_equipe(lineup["awayTeam"]),
        }
    donnees = {
        "match_id": m["match"]["id_match"],
        "url_page": url,
        "kickoff_utc": m["match"]["utc"],
        "collecte_utc": maintenant(),
        "type_lineup_fotmob": type_lineup,
        "source_lineup_fotmob": lineup.get("source"),
        "composition_probable": equipes if type_lineup == "predicted" else None,
        "derniere_composition_connue": equipes if type_lineup == "lastStarting11" else None,
        "composition_confirmee": (
            equipes if type_lineup not in (None, "predicted", "lastStarting11") else None
        ),
        "meteo_fotmob": contenu.get("weather"),
    }
    fichier = dossier / f"{prefixe}.json"
    fichier.write_text(json.dumps(donnees, ensure_ascii=False, indent=2), encoding="utf-8")
    return {
        "statut": "OK",
        "fichier": f"fotmob/{fichier.name}",
        "type_lineup_fotmob": type_lineup,
        "composition_probable_presente": equipes is not None and type_lineup == "predicted",
    }


def fusionner_manifeste(
    chemin: Path, nouvelles: list[dict], relances: set[int] | None
) -> list[dict]:
    """Sans relance ciblée, le manifeste est remplacé ; avec --numeros, on garde les autres."""
    if not relances or not chemin.exists():
        return nouvelles
    existantes = json.loads(chemin.read_text(encoding="utf-8"))
    conservees = [e for e in existantes if e["n"] not in relances]
    return sorted(conservees + nouvelles, key=lambda e: e["n"])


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
    parseur.add_argument("--etapes", nargs="+", choices=ETAPES, default=list(ETAPES))
    parseur.add_argument(
        "--numeros", nargs="+", type=int, default=None, help="ne relancer que ces numéros NN"
    )
    args = parseur.parse_args()

    resolutions = json.loads(args.resolution.read_text(encoding="utf-8-sig"))
    racine = args.sortie / "contexte"
    dossiers = {etape: racine / etape for etape in args.etapes}
    for dossier in dossiers.values():
        dossier.mkdir(parents=True, exist_ok=True)
    manifestes: dict[str, list[dict]] = {etape: [] for etape in args.etapes}

    for i, r in enumerate(resolutions, 1):
        if r.get("statut_resolution") != "RESOLU":
            continue
        if args.numeros and i not in args.numeros:
            continue
        m = {
            "domicile": r["domicile"],
            "exterieur": r["exterieur"],
            "match": r["match"],
        }
        prefixe = f"{i:02d}_{slug(r['domicile']['nom'])}_vs_{slug(r['exterieur']['nom'])}"
        entete = {
            "n": i,
            "prefixe": prefixe,
            "competition": r["match"]["competition_fotmob"],
            "kickoff_utc": r["match"]["utc"],
        }
        for etape in args.etapes:
            if etape == "meteo":
                resultat = etape_meteo(m, prefixe, args.python, args.src, dossiers[etape])
            elif etape == "presse":
                resultat = etape_presse(m, prefixe, args.python, args.src, dossiers[etape])
            else:
                resultat = etape_fotmob(m, prefixe, dossiers[etape])
            manifestes[etape].append(entete | resultat)
            print(f"[{i:02d}] {etape} : {resultat['statut']}")
            sys.stdout.flush()

    relances = set(args.numeros) if args.numeros else None
    for etape in args.etapes:
        fichier = racine / f"manifeste_{etape}.json"
        finales = fusionner_manifeste(fichier, manifestes[etape], relances)
        fichier.write_text(json.dumps(finales, ensure_ascii=False, indent=2), encoding="utf-8")
        ok = sum(1 for e in finales if e["statut"] == "OK")
        print(f"{etape} : ok={ok}/{len(finales)} -> {fichier}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
