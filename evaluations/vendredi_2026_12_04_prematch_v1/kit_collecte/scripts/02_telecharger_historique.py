"""Étape 2 — Télécharger l'historique nécessaire à chaque match et contrôler l'éligibilité.

Pour chaque match RESOLU de resolution.json :
  - on lit les pages équipe (cache) ;
  - on garde les rencontres TERMINÉES, de la MÊME compétition FotMob, AVANT le coup d'envoi ;
  - on télécharge la page publique de chaque rencontre (cache/match_<id>.json) si elle manque ;
  - on compte les matchs (total, à domicile, à l'extérieur) et on applique le seuil du registre.

Sorties : <sortie>/cache/match_<id>.json   pages de match (même forme que l'API matchDetails)
          <sortie>/eligibilite.json        comptes et verdict par match
          <sortie>/telechargement.json     échecs éventuels (à relancer)

Usage   : python 02_telecharger_historique.py --sortie ..\\sortie
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fotmob_publique import BASE, fixtures_equipe, lire_page, page_props  # noqa: E402

SEUIL_TOTAL = 6
SEUIL_LIEU = 3


def historique_equipe(team_id: int, cache: Path, comp: str, kick: str) -> list[dict]:
    fichier = cache / f"team_{team_id}.json"
    if not fichier.exists():
        raise FileNotFoundError(f"page équipe absente : {fichier} (relancer l'étape 1)")
    obj = json.loads(fichier.read_text(encoding="utf-8"))
    lignes = []
    for fx in fixtures_equipe(obj):
        st = fx.get("status") or {}
        if (fx.get("tournament") or {}).get("name") != comp:
            continue
        if not st.get("finished") or not str(st.get("utcTime") or "") < kick:
            continue
        lignes.append(
            {
                "id": int(fx["id"]),
                "utc": str(st.get("utcTime")),
                "url": str(fx.get("pageUrl") or "").split("#")[0],
                "a_domicile": int((fx.get("home") or {}).get("id") or 0) == team_id,
            }
        )
    return lignes


def telecharger_match(mid: int, url: str, cache: Path) -> str | None:
    """Retourne None si la page est enregistrée, sinon le motif de l'échec."""
    fichier = cache / f"match_{mid}.json"
    if fichier.exists():
        return None
    code, texte = lire_page(BASE + url)
    if code != 200:
        return f"HTTP {code}"
    pp = page_props(texte)
    if "general" not in pp or "header" not in pp:
        return "FORME_INATTENDUE"
    fichier.write_text(json.dumps(pp, ensure_ascii=False), encoding="utf-8")
    return None


def verdict(total: int, dom: int, ext: int, statut: str) -> str:
    if statut == "coupe_experimentale":
        return "COUPE_PROTOCOLE_EXPERIMENTAL"
    if total >= SEUIL_TOTAL and dom >= SEUIL_LIEU and ext >= SEUIL_LIEU:
        return "OK"
    return "SEUIL_NON_ATTEINT"


def main() -> int:
    parseur = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parseur.add_argument("--sortie", required=True, type=Path)
    args = parseur.parse_args()

    cache = args.sortie / "cache"
    resolus = [
        r
        for r in json.loads((args.sortie / "resolution.json").read_text(encoding="utf-8-sig"))
        if r.get("statut_resolution") == "RESOLU"
    ]
    eligibilite, echecs = [], []
    pages_vues: set[int] = set()

    for i, r in enumerate(resolus, 1):
        m = r["match"]
        comp, kick = m["competition_fotmob"], m["utc"]
        dom_id, ext_id = r["domicile"]["id"], r["exterieur"]["id"]
        hist_dom = historique_equipe(dom_id, cache, comp, kick)
        hist_ext = historique_equipe(ext_id, cache, comp, kick)
        total_dom = len(hist_dom)
        total_ext = len(hist_ext)
        dom_lieu = sum(1 for h in hist_dom if h["a_domicile"])
        ext_lieu = sum(1 for h in hist_ext if not h["a_domicile"])
        echecs_match = []
        for h in hist_dom + hist_ext:
            if h["id"] in pages_vues:
                continue
            pages_vues.add(h["id"])
            motif = telecharger_match(h["id"], h["url"], cache)
            if motif:
                echecs_match.append({"match_id": h["id"], "motif": motif, "url": h["url"]})
        echecs.extend(echecs_match)
        verdict_final = verdict(min(total_dom, total_ext), dom_lieu, ext_lieu, r["statut"])
        eligibilite.append(
            {
                "domicile": r["domicile"]["nom"],
                "exterieur": r["exterieur"]["nom"],
                "competition_fotmob": comp,
                "utc": kick,
                "domicile_total": total_dom,
                "domicile_a_domicile": dom_lieu,
                "exterieur_total": total_ext,
                "exterieur_a_l_exterieur": ext_lieu,
                "verdict": verdict_final,
            }
        )
        print(
            f"[{i:02d}] {r['domicile']['nom']} - {r['exterieur']['nom']} | {comp} | "
            f"dom {total_dom}/{dom_lieu} | ext {total_ext}/{ext_lieu} | {verdict_final}"
        )
        sys.stdout.flush()

    (args.sortie / "eligibilite.json").write_text(
        json.dumps(eligibilite, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (args.sortie / "telechargement.json").write_text(
        json.dumps(echecs, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(
        f"pages_historique={len(pages_vues)} echecs={len(echecs)}"
        f" -> {args.sortie / 'eligibilite.json'}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
