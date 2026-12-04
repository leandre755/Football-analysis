"""Étape 1 — Retrouver les identifiants FotMob de chaque match de la liste.

Entrée  : matchs_vendredi.json (une liste de matchs, voir README.md)
Sorties : <sortie>/resolution.json        un bloc par match (ids, horaire UTC, compétition FotMob)
          <sortie>/cache/team_<id>.json   pages équipe (réutilisées par l'étape 2)

Usage   : python 01_resoudre_matchs.py --entree ..\\matchs_vendredi.json
          --sortie ..\\sortie --date 2026-12-04
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from urllib.parse import quote_plus

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fotmob_publique import BASE, fixtures_equipe, lire_page, normaliser, page_props  # noqa: E402


def candidats_equipe(terme: str) -> list[dict]:
    """Équipes proposées par la recherche publique FotMob pour un nom."""
    code, texte = lire_page(
        f"{BASE}/api/data/search/suggest?hits=8&lang=en&term={quote_plus(terme)}"
    )
    if code != 200:
        return []
    try:
        groupes = json.loads(texte)
    except json.JSONDecodeError:
        return []
    vus: set[int] = set()
    trouves: list[dict] = []
    for groupe in groupes:
        for opt in groupe.get("suggestions") or []:
            if str(opt.get("type", "")).lower() != "team" or not opt.get("name"):
                continue
            tid = int(opt["id"])
            if tid not in vus:
                vus.add(tid)
                trouves.append(
                    {"id": tid, "nom": opt["name"], "ligue_suggeree": opt.get("leagueName")}
                )
    return trouves


def choisir_equipe(noms: list[str], candidats: list[dict]) -> dict | None:
    """Priorité au nom exact (ou alias exact), puis à la ligue suggérée quand elle est donnée."""
    cles = {normaliser(n) for n in noms}
    return (
        sorted(candidats, key=lambda c: 0 if normaliser(c["nom"]) in cles else 1)[0]
        if candidats
        else None
    )


def equipe_en_cache(team_id: int, cache: Path) -> dict | None:
    fichier = cache / f"team_{team_id}.json"
    if fichier.exists():
        return json.loads(fichier.read_text(encoding="utf-8"))
    code, texte = lire_page(f"{BASE}/teams/{team_id}")
    if code != 200:
        return None
    obj = (page_props(texte).get("fallback") or {}).get(f"team-{team_id}")
    if not obj or "fixtures" not in obj:
        return None
    fichier.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")
    return obj


def rencontre_du_jour(
    obj: dict, noms_adverses: list[str], ids_adverses: set[int], date: str
) -> dict | None:
    """Rencontre du jour dont l'adversaire correspond par identifiant (prioritaire) ou par nom."""
    cles = {normaliser(n) for n in noms_adverses if normaliser(n)}
    for fx in fixtures_equipe(obj):
        utc = str((fx.get("status") or {}).get("utcTime") or "")
        if not utc.startswith(date):
            continue
        adversaire = fx.get("opponent") or {}
        if int(adversaire.get("id") or 0) in ids_adverses:
            return fx
        nom = normaliser(adversaire.get("name", ""))
        if any(cle == nom or (len(cle) >= 4 and (cle in nom or nom in cle)) for cle in cles):
            return fx
    return None


def resoudre(match: dict, cache: Path, date: str) -> dict:
    dom_noms = [match["domicile"]] + match.get("domicile_alias", [])
    ext_noms = [match["exterieur"]] + match.get("exterieur_alias", [])
    bloc = {
        "competition_liste": match["competition"],
        "statut": match.get("statut", "championnat"),
        "domicile_saisi": match["domicile"],
        "exterieur_saisi": match["exterieur"],
    }

    dom_c = choisir_equipe(dom_noms, candidats_equipe(match["domicile"]))
    if dom_c is None:
        return {**bloc, "statut_resolution": "EQUIPE_DOMICILE_INTROUVABLE"}
    dom_obj = equipe_en_cache(dom_c["id"], cache)
    if dom_obj is None:
        return {**bloc, "statut_resolution": "PAGE_DOMICILE_INDISPONIBLE"}

    ext_c = choisir_equipe(ext_noms, candidats_equipe(match["exterieur"]))
    ids_ext = {ext_c["id"]} if ext_c else set()
    fx = rencontre_du_jour(dom_obj, ext_noms, ids_ext, date)
    if fx is None:
        # Diagnostic : adversaires du domicile ce jour-là, pour ajouter un alias.
        du_jour = [
            (f.get("opponent") or {}).get("name")
            for f in fixtures_equipe(dom_obj)
            if str((f.get("status") or {}).get("utcTime") or "").startswith(date)
        ]
        return {
            **bloc,
            "statut_resolution": "NON_TROUVE",
            "adversaires_du_jour_du_domicile": du_jour,
        }

    ext_id = (
        int(fx["away"]["id"]) if int(fx["home"]["id"]) == dom_c["id"] else int(fx["home"]["id"])
    )
    ext_obj = equipe_en_cache(ext_id, cache)
    croisement = bool(ext_obj) and any(
        str(f.get("id")) == str(fx["id"]) for f in fixtures_equipe(ext_obj)
    )
    return {
        **bloc,
        "statut_resolution": "RESOLU",
        "domicile": {"id": dom_c["id"], "nom": dom_c["nom"]},
        "exterieur": {"id": ext_id, "nom": (fx.get("opponent") or {}).get("name")},
        "match": {
            "id_match": int(fx["id"]),
            "utc": str(fx["status"]["utcTime"]),
            "competition_fotmob": (fx.get("tournament") or {}).get("name"),
            "url_page": str(fx.get("pageUrl") or "").split("#")[0],
            "non_commence": bool(fx.get("notStarted")),
        },
        "croisement_equipe_exterieur": croisement,
    }


def main() -> int:
    parseur = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parseur.add_argument("--entree", required=True, type=Path)
    parseur.add_argument("--sortie", required=True, type=Path)
    parseur.add_argument("--date", default="2026-12-04", help="date UTC AAAA-MM-JJ")
    args = parseur.parse_args()

    cache = args.sortie / "cache"
    cache.mkdir(parents=True, exist_ok=True)
    matchs = json.loads(args.entree.read_text(encoding="utf-8-sig"))
    resultats = []
    for i, match in enumerate(matchs, 1):
        r = resoudre(match, cache, args.date)
        resultats.append(r)
        libelle = f"{match['domicile']} - {match['exterieur']}"
        print(f"[{i:02d}/{len(matchs)}] {libelle} : {r['statut_resolution']}")
        sys.stdout.flush()

    sortie = args.sortie / "resolution.json"
    sortie.write_text(json.dumps(resultats, ensure_ascii=False, indent=2), encoding="utf-8")
    nb = sum(1 for r in resultats if r["statut_resolution"] == "RESOLU")
    print(f"resolus={nb}/{len(resultats)} -> {sortie}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
