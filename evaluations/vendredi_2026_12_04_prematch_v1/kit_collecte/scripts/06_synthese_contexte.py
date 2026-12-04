"""Étape 6 (facultative, après l'étape 5) — Synthèse lisible du contexte pré-match.

Lit <sortie>/contexte/ (météo, presse, FotMob) et écrit :
  - <sortie>/contexte/SYNTHESE_CONTEXTE.md    (un match par ligne)
  - <sortie>/contexte/synthese_contexte.json  (mêmes valeurs, pour traitement)

Météo au coup d'envoi : l'heure locale du stade est calculée avec le décalage UTC renvoyé par
Open-Meteo (utc_offset_seconds). Si cette heure locale tombe un autre jour que la feuille météo
(cas de Monterrey : coup d'envoi le 03/12 en heure locale), la valeur reste `null` et la météo
FotMob sert de repère.
Presse : un article est « récent » s'il est publié dans les 30 jours avant la collecte et avant
le coup d'envoi. Les cotes masquées sont comptées, pas supprimées.
Lieux de LIEUX_NON_VERIFIES : la ville géocodée reste affichée, mais la météo Open-Meteo
est écartée.

Usage : python 06_synthese_contexte.py --resolution ..\\sortie\\resolution.json --sortie ..\\sortie
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
import urllib.parse
import urllib.request
from datetime import UTC, datetime, timedelta
from email.utils import parsedate_to_datetime
from pathlib import Path

from openpyxl import load_workbook

TRANSLITERATION = str.maketrans({"ł": "l", "Ł": "L", "ø": "o", "æ": "ae", "ß": "ss"})
FENETRE_RECENTE = timedelta(days=30)
MOT_COTE = re.compile(
    r"\b(cotes?|odds?|odd|cuotas?|cuota|1x ?bet|bet365|bwin|unibet)\b", re.IGNORECASE
)
NOMBRE_COTE = re.compile(r"\d+[.,]\d{1,2}")
# Lieux renvoyés par le géocodage du dépôt qui ne correspondent pas au club (constaté le 03/12/2026
# sur plusieurs passages, sans relance utile). La météo Open-Meteo de ces matchs n'est pas retenue.
LIEUX_NON_VERIFIES = {
    "Annecy FC": "lieu géocodé à Avignon ; le club joue à Annecy",
    "Al Khaleej": "lieu géocodé à Abu Dhabi puis At Tubi ; hors du championnat saoudien",
    "Al Ahli": "lieu géocodé à Dubai (EAU) ; hors du championnat saoudien",
    "Al Nassr FC": "lieu géocodé à Karbala (Irak) ; hors du championnat saoudien",
}


def slug(texte: str) -> str:
    brut = unicodedata.normalize("NFKD", texte.translate(TRANSLITERATION))
    sans_accent = "".join(c for c in brut if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "_", sans_accent.lower()).strip("_")


def lire_couples(feuille) -> dict:
    return {
        r[0]: r[1] for r in feuille.iter_rows(values_only=True) if r and r[0] not in (None, "Champ")
    }


def lire_lignes(feuille) -> list[dict]:
    lignes = list(feuille.iter_rows(values_only=True))
    if not lignes:
        return []
    entetes = lignes[0]
    return [dict(zip(entetes, r, strict=False)) for r in lignes[1:]]


def en_nombre(valeur) -> float | None:
    try:
        return float(valeur)
    except (TypeError, ValueError):
        return None


def decalage_utc(latitude: float, longitude: float, jour: str) -> int | None:
    parametres = urllib.parse.urlencode(
        {
            "latitude": latitude,
            "longitude": longitude,
            "hourly": "temperature_2m",
            "timezone": "auto",
            "start_date": jour,
            "end_date": jour,
        }
    )
    try:
        with urllib.request.urlopen(
            f"https://api.open-meteo.com/v1/forecast?{parametres}", timeout=30
        ) as reponse:
            return int(json.loads(reponse.read().decode("utf-8"))["utc_offset_seconds"])
    except (OSError, ValueError, KeyError, TypeError):
        return None


def meteo_au_coup_d_envoi(chemin: Path, kickoff: datetime) -> dict:
    classeur = load_workbook(chemin, read_only=True, data_only=True)
    stade = lire_couples(classeur["Club_Stade_Altitude"])
    latitude, longitude = en_nombre(stade.get("latitude")), en_nombre(stade.get("longitude"))
    resultat = {
        "ville": stade.get("ville"),
        "altitude_m": en_nombre(stade.get("altitude_m")),
        "trajet_route_km": None,
        "heure_locale_coup_d_envoi": None,
        "open_meteo": None,
        "avertissement": None,
    }
    deplacement = lire_lignes(classeur["Deplacement_Adversaire"])
    if deplacement:
        resultat["trajet_route_km"] = en_nombre(deplacement[0].get("km_route"))

    offset = decalage_utc(latitude, longitude, kickoff.date().isoformat()) if latitude else None
    if offset is None:
        resultat["avertissement"] = "décalage horaire indisponible (Open-Meteo)"
        return resultat
    locale = kickoff + timedelta(seconds=offset)
    resultat["heure_locale_coup_d_envoi"] = locale.strftime("%Y-%m-%dT%H:%M")
    cle = locale.strftime("%Y-%m-%dT%H:00")
    ligne = next(
        (r for r in lire_lignes(classeur["Temperatures_Meteo"]) if r.get("heure_locale") == cle),
        None,
    )
    if ligne is None:
        resultat["avertissement"] = "heure locale hors de la feuille météo (jour différent)"
        return resultat
    resultat["open_meteo"] = {
        "temperature_c": en_nombre(ligne.get("temperature_c")),
        "temperature_ressentie_c": en_nombre(ligne.get("temperature_ressentie_c")),
        "precipitation_mm": en_nombre(ligne.get("precipitation_mm")),
        "vent_kmh": en_nombre(ligne.get("vent_kmh")),
        "humidite_pct": en_nombre(ligne.get("humidite_pct")),
    }
    return resultat


def presse_resume(chemin: Path, kickoff: datetime, collecte: datetime) -> dict:
    classeur = load_workbook(chemin, read_only=True, data_only=True)
    articles = []
    for nom in ("Presse_Locale_Club1", "Presse_Locale_Club2"):
        if nom in classeur.sheetnames:
            articles += lire_lignes(classeur[nom])
    recents = 0
    for a in articles:
        try:
            publie = parsedate_to_datetime(str(a.get("published_at"))).astimezone(UTC)
        except (TypeError, ValueError):
            continue
        if collecte - FENETRE_RECENTE <= publie <= kickoff:
            recents += 1
    return {
        "articles": len(articles),
        "plein_texte": sum(1 for a in articles if a.get("article_fetch_status") == "FULL_TEXT"),
        "recents_30j": recents,
        "cotes_masquees": sum(int(en_nombre(a.get("redacted_odds_count")) or 0) for a in articles),
        "signaux_cotes_visibles": signaux_cotes_visibles(articles),
    }


def signaux_cotes_visibles(articles: list[dict]) -> int:
    """Mot de cote suivi d'un nombre décimal dans un rayon de 25 caractères (approximatif)."""
    total = 0
    for a in articles:
        for valeur in a.values():
            if not isinstance(valeur, str):
                continue
            for m in MOT_COTE.finditer(valeur):
                voisinage = valeur[max(0, m.start() - 25) : m.end() + 25]
                if NOMBRE_COTE.search(voisinage):
                    total += 1
    return total


def composition_resume(chemin: Path) -> dict:
    donnees = json.loads(chemin.read_text(encoding="utf-8"))
    for cle, statut in (
        ("composition_probable", "probable (FotMob predicted)"),
        ("composition_confirmee", "confirmée"),
        ("derniere_composition_connue", "dernier onze connu, non prédit"),
    ):
        equipes = donnees.get(cle)
        if equipes:
            return {
                "statut": statut,
                "source": donnees.get("source_lineup_fotmob"),
                "titulaires_domicile": len(equipes["domicile"]["titulaires"]),
                "titulaires_exterieur": len(equipes["exterieur"]["titulaires"]),
                "indisponibles": len(equipes["domicile"]["indisponibles"])
                + len(equipes["exterieur"]["indisponibles"]),
                "entraineurs": [
                    equipes["domicile"]["entraineur"],
                    equipes["exterieur"]["entraineur"],
                ],
            }
    return {
        "statut": "aucune composition",
        "source": None,
        "titulaires_domicile": 0,
        "titulaires_exterieur": 0,
        "indisponibles": 0,
        "entraineurs": [None, None],
    }


def meteo_fotmob(chemin: Path) -> dict | None:
    donnees = json.loads(chemin.read_text(encoding="utf-8"))
    return donnees.get("meteo_fotmob")


def ligne_tableau(s: dict) -> str:
    om = s["meteo"]["open_meteo"]
    if om:
        meteo = (
            f"{om['temperature_c']} °C, pluie {om['precipitation_mm']} mm, "
            f"vent {om['vent_kmh']} km/h, hum. {om['humidite_pct']} %"
        )
    else:
        meteo = f"non disponible ({s['meteo']['avertissement']})"
    fm = s["meteo_fotmob"]
    fotmob = (
        f"{fm['temperature']} °C, {fm['description']}, précip. {fm['precipChance']} %"
        if fm
        else "non disponible"
    )
    p = s["presse"]
    compo = s["composition"]
    detail = f"{compo['statut']}"
    if compo["titulaires_domicile"]:
        detail += f" ({compo['titulaires_domicile']}/{compo['titulaires_exterieur']} titulaires)"
    return (
        f"| {s['n']:02d} | {s['competition']} | {s['domicile']} – {s['exterieur']} | "
        f"{s['kickoff_utc'][:16].replace('T', ' ')} UTC | {s['meteo']['ville']} | "
        f"{meteo} | {fotmob} | "
        f"{p['articles']} / {p['recents_30j']} / {p['plein_texte']} | {detail} |"
    )


def main() -> int:
    parseur = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parseur.add_argument("--resolution", required=True, type=Path)
    parseur.add_argument("--sortie", required=True, type=Path)
    parseur.add_argument(
        "--collecte-utc",
        default=None,
        help="instant de collecte AAAA-MM-JJTHH:MM (UTC), défaut : maintenant",
    )
    args = parseur.parse_args()

    racine = args.sortie / "contexte"
    collecte = (
        datetime.fromisoformat(args.collecte_utc).replace(tzinfo=UTC)
        if args.collecte_utc
        else datetime.now(UTC)
    )
    resolutions = json.loads(args.resolution.read_text(encoding="utf-8-sig"))
    syntheses, lignes = [], []
    for i, r in enumerate(resolutions, 1):
        if r.get("statut_resolution") != "RESOLU":
            continue
        prefixe = f"{i:02d}_{slug(r['domicile']['nom'])}_vs_{slug(r['exterieur']['nom'])}"
        kickoff = datetime.fromisoformat(
            r["match"]["utc"].replace("Z", "+00:00").replace(".000", "")
        ).astimezone(UTC)
        s = {
            "n": i,
            "prefixe": prefixe,
            "competition": r["match"]["competition_fotmob"],
            "domicile": r["domicile"]["nom"],
            "exterieur": r["exterieur"]["nom"],
            "kickoff_utc": r["match"]["utc"],
            "meteo": meteo_au_coup_d_envoi(racine / "meteo" / f"{prefixe}.xlsx", kickoff),
            "meteo_fotmob": meteo_fotmob(racine / "fotmob" / f"{prefixe}.json"),
            "presse": presse_resume(racine / "presse" / f"{prefixe}.xlsx", kickoff, collecte),
            "composition": composition_resume(racine / "fotmob" / f"{prefixe}.json"),
        }
        if r["domicile"]["nom"] in LIEUX_NON_VERIFIES:
            s["meteo"]["open_meteo"] = None
            s["meteo"]["avertissement"] = LIEUX_NON_VERIFIES[r["domicile"]["nom"]]
        syntheses.append(s)
        lignes.append(ligne_tableau(s))

    (racine / "synthese_contexte.json").write_text(
        json.dumps(syntheses, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    entete = [
        f"# Contexte pré-match : météo, presse, composition ({len(syntheses)} matchs)",
        "",
        f"Référence temporelle de la synthèse : {collecte.strftime('%Y-%m-%d %H:%M')} UTC "
        "(chaque fichier porte sa propre heure de collecte).",
        "Presse « récente » = publiée dans les 30 jours avant la collecte et avant le coup "
        "d'envoi ; colonne presse = articles / récents / plein texte.",
        "Composition « probable » = type `predicted` de FotMob seulement. "
        "« Dernier onze connu » n'est pas une prédiction.",
        f"Signaux de cote encore visibles dans la presse (approximatif) : "
        f"{sum(s['presse']['signaux_cotes_visibles'] for s in syntheses)} dans "
        f"{sum(1 for s in syntheses if s['presse']['signaux_cotes_visibles'])} match(s), "
        "à nettoyer avant toute analyse.",
        "",
        "| NN | Compétition | Match | Coup d'envoi | Ville | Météo Open-Meteo au coup d'envoi "
        "| Météo FotMob | Presse | Composition |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    (racine / "SYNTHESE_CONTEXTE.md").write_text(
        "\n".join(entete + lignes) + "\n", encoding="utf-8"
    )
    print(f"matchs={len(syntheses)} -> {racine / 'SYNTHESE_CONTEXTE.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
