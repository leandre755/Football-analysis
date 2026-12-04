"""Étape 3 (facultative) — Contrôle d'exhaustivité : quelles rencontres tombent le 04/12 (UTC) ?

Lit la page publique de chaque ligue (saison complète) et liste les rencontres :
  - du jour J (00 h 00 – 23 h 59 UTC) ;
  - et du lendemain 00 h 00 – 02 h 59 UTC (règle de la fenêtre nocturne du registre).
Le nom de ligue lu sur la page sert de contrôle : un id faux se voit tout de suite.

Usage : python 03_controler_ligues.py --sortie ..\\sortie --date 2026-12-04
Sortie : <sortie>/controle_ligues.json
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fotmob_publique import BASE, lire_page, page_props  # noqa: E402

# id FotMob -> libellé attendu (contrôlés le 03/12/2026 : le nom lu sur la page doit correspondre)
LIGUES = {
    47: "Premier League",
    48: "Championship",
    109: "League Two",
    108: "League One",
    87: "LaLiga",
    140: "LaLiga2",
    55: "Serie A",
    86: "Serie B",
    54: "Bundesliga",
    146: "2. Bundesliga",
    53: "Ligue 1",
    110: "Ligue 2",
    57: "Eredivisie",
    61: "Liga Portugal",
    71: "Süper Lig",
    59: "Eliteserien",
    38: "Bundesliga (Autriche)",
    63: "Premier League (Russie)",
    196: "Ekstraklasa",
    64: "Premiership (Écosse)",
    40: "First Division A (Belgique)",
    46: "Superligaen",
    135: "Super League 1 (Grèce)",
    69: "Super League (Suisse)",
    126: "Premier Division (Irlande)",
    536: "Saudi Pro League",
    223: "J. League",
    9080: "K League 1",
    113: "A-League",
    519: "Premier League (Égypte)",
    537: "Premier Soccer League",
    274: "Primera A (Colombie)",
    230: "Liga MX",
    268: "Série A (Brésil)",
    112: "Liga Profesional (Argentine)",
    130: "MLS",
}


def rencontres_de_la_ligue(lid: int) -> tuple[str | None, list[dict]]:
    code, texte = lire_page(f"{BASE}/leagues/{lid}/overview")
    if code != 200:
        return None, []
    pp = page_props(texte)
    nom = (pp.get("details") or {}).get("name")
    fx = pp.get("fixtures") or {}
    liste = (
        (fx.get("allMatches") if isinstance(fx, dict) else fx)
        or (pp.get("overview") or {}).get("matches")
        or []
    )
    return nom, liste


def main() -> int:
    parseur = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parseur.add_argument("--sortie", required=True, type=Path)
    parseur.add_argument("--date", default="2026-12-04")
    args = parseur.parse_args()
    # Fenêtre 00 h–02 h UTC du jour suivant (règle nocturne du registre).
    lendemain = (date.fromisoformat(args.date) + timedelta(days=1)).isoformat()

    sortie, bilan = [], []
    for lid, attendu in LIGUES.items():
        nom, liste = rencontres_de_la_ligue(lid)
        jour, nuit = [], []
        for fx in liste:
            utc = str((fx.get("status") or {}).get("utcTime") or "")
            domicile = (fx.get("home") or {}).get("name")
            exterieur = (fx.get("away") or {}).get("name")
            ligne = f"{utc} | {domicile} - {exterieur} | id={fx.get('id')}"
            if utc.startswith(args.date):
                jour.append(ligne)
            elif utc[:13] in (f"{lendemain}T00", f"{lendemain}T01", f"{lendemain}T02"):
                nuit.append(ligne)
        statut = "OK" if nom else "PAGE_INDISPONIBLE"
        compte = f"jour={len(jour)} | nuit_J+1={len(nuit)}"
        bilan.append(f"{lid} | attendu={attendu} | page={nom} | {compte} | {statut}")
        sortie.append(
            {
                "id": lid,
                "attendu": attendu,
                "nom_page": nom,
                "statut": statut,
                "jour": jour,
                "fenetre_nuit_J+1": nuit,
            }
        )
        print(bilan[-1])
        sys.stdout.flush()

    fichier = args.sortie / "controle_ligues.json"
    fichier.parent.mkdir(parents=True, exist_ok=True)
    fichier.write_text(json.dumps(sortie, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"-> {fichier}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
