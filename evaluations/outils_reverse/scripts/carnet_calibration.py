#!/usr/bin/env python3
"""Carnet de calibration : réussite réelle des prédictions par palier, par type et par Note A.

Branche A pure : aucune cote, aucun conseil de pari.

Le carnet cumule chaque prédiction jugée en reverse (réussite ou échec) dans
`evaluations/outils_reverse/carnet_calibration.json`, puis réécrit
`carnet_calibration.md`. La ligne 1 de la Note B (methode/03) y lit la réussite
passée du type d'événement prédit ; la synthèse de chaque campagne y lit les
repères fixes (palier, Brier, pouvoir de tri, Note A).

Usage :
    carnet_calibration.py            # réécrit carnet_calibration.md depuis le JSON
"""

from __future__ import annotations

import json
import pathlib
import re
import unicodedata

OUTILS = pathlib.Path(__file__).resolve().parent.parent
CARNET_JSON = OUTILS / "carnet_calibration.json"
CARNET_MD = OUTILS / "carnet_calibration.md"

TYPES = (
    "Ne perd pas / pas mené à la pause",
    "Plafond de buts",
    "Au moins 2 ou 3 buts",
    "Une équipe marque",
    "Les deux équipes marquent",
    "Événement de mi-temps",
    "Victoire sèche",
    "Corners",
    "Équipe marque ou encaisse 2+",
    "Autre",
)


def _norm(text: str) -> str:
    text = unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode()
    return text.lower().replace("`", "")


def type_evenement(event: str) -> str:
    """Range une prédiction causale dans un type d'événement (texte libre de la fiche)."""
    e = _norm(event)
    if "aucune prediction" in e:
        return "Aucune prédiction"
    if "corner" in e:
        return "Corners"
    if "deux equipes marquent" in e or "les deux marquent" in e:
        return "Les deux équipes marquent"
    if "ne perd pas" in e or "pas mene" in e or "ne mene pas" in e:
        return "Ne perd pas / pas mené à la pause"
    if re.search(r"(0 - 0 a la (pause|mi-temps)|avant la pause|apres la pause|1re mi-temps|2e mi-temps|"
                 r"seconde mi-temps|1re mt|2e mt|en premiere periode|en seconde periode)", e):
        return "Événement de mi-temps"
    if re.search(r"(moins de [234][.,]5|au plus [123] but|[123] buts? (ou moins|maximum)|ne depasse pas|"
                 r"moins de [234] buts|ne marque pas plus d|ne marque pas|encaisse au plus|marque au plus)", e):
        return "Plafond de buts"
    if re.search(r"(au moins [23] buts dans le match|plus de [12][.,]5|[23] buts ou plus|^au moins [23] buts$)", e):
        return "Au moins 2 ou 3 buts"
    if re.search(r"(au moins [2-9] buts|encaisse au moins [2-9])", e):
        return "Équipe marque ou encaisse 2+"
    if re.search(r"(ne gagne pas|ne s.impose pas|pas de victoire|sans victoire)", e):
        return "Ne perd pas / pas mené à la pause"
    if re.search(r"(gagne|s.impose|victoire)", e):
        return "Victoire sèche"
    if "ne marquent pas" in e:
        return "Autre"
    if "marque" in e:
        return "Une équipe marque"
    return "Autre"


def _rate(rows: list[dict]) -> float:
    return 100.0 * sum(r["reussite"] for r in rows) / len(rows) if rows else float("nan")


def _mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else float("nan")


def brier(rows: list[dict], key) -> float:
    return _mean([(key(r) - r["reussite"]) ** 2 for r in rows])


def pouvoir_de_tri(rows: list[dict], key) -> float | None:
    """Probabilité qu'une réussite ait une valeur plus haute qu'un échec (0,50 = pile ou face)."""
    pos = [key(r) for r in rows if r["reussite"]]
    neg = [key(r) for r in rows if not r["reussite"]]
    if not pos or not neg:
        return None
    wins = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return wins / (len(pos) * len(neg))


def palier(note: float) -> str:
    if note < 6.0:
        return "< 6,0"
    if note < 6.5:
        return "6,0 à 6,4"
    if note < 7.0:
        return "6,5 à 6,9"
    if note < 7.5:
        return "7,0 à 7,4"
    if note < 8.0:
        return "7,5 à 7,9"
    return "8,0 et plus"


def section_calibration(rows: list[dict], titre: str) -> list[str]:
    """Repères fixes de calibration (methode/05 §1) sur des prédictions jugées."""
    rows = [r for r in rows if r.get("note_b") is not None]
    if not rows:
        return [f"### {titre}", "", "Aucune prédiction jugée avec une Note B.", ""]
    fmt = lambda x: "n/a" if x != x else f"{x:.0f} %"  # noqa: E731  (NaN -> n/a)
    lines = [f"### {titre}", "", f"- Prédictions jugées : `{len(rows)}` · réussite `{fmt(_rate(rows))}` "
             f"pour `{fmt(10 * _mean([r['note_b'] for r in rows]))}` annoncés en moyenne", ""]
    lines += ["| Note B | Prédictions | Annoncé | Réel | Fréquence habituelle |", "|---|---:|---:|---:|---:|"]
    for name in ("< 6,0", "6,0 à 6,4", "6,5 à 6,9", "7,0 à 7,4", "7,5 à 7,9", "8,0 et plus"):
        group = [r for r in rows if palier(r["note_b"]) == name]
        if group:
            freqs = [r["frequence"] for r in group if r.get("frequence") is not None]
            lines.append(f"| {name} | {len(group)} | {fmt(10 * _mean([r['note_b'] for r in group]))} | "
                         f"{fmt(_rate(group))} | {fmt(_mean(freqs))} |")
    clim = _rate(rows) / 100
    tri = pouvoir_de_tri(rows, lambda r: r["note_b"])
    lines += ["", f"- Score de Brier de la note : `{brier(rows, lambda r: r['note_b'] / 10):.3f}` · "
              f"« toujours la moyenne » : `{brier(rows, lambda r: clim):.3f}` (plus bas = mieux)",
              f"- Pouvoir de tri de la note : `{'n/a' if tri is None else f'{tri:.2f}'}` (`0,50` = pile ou face)"]
    with_a = [r for r in rows if r.get("note_a") is not None]
    if with_a:
        hi = [r for r in with_a if r["note_a"] >= 5.0]
        lo = [r for r in with_a if r["note_a"] < 5.0]
        lines.append(f"- Selon la Note A : `5` ou plus `{fmt(_rate(hi))}` sur `{len(hi)}` · sous `5` "
                     f"`{fmt(_rate(lo))}` sur `{len(lo)}`")
    lines += ["", "| Type d'événement | Prédictions | Annoncé | Réel | Fréquence habituelle |", "|---|---:|---:|---:|---:|"]
    for name in TYPES:
        group = [r for r in rows if r.get("type") == name]
        if group:
            freqs = [r["frequence"] for r in group if r.get("frequence") is not None]
            lines.append(f"| {name} | {len(group)} | {fmt(10 * _mean([r['note_b'] for r in group]))} | "
                         f"{fmt(_rate(group))} | {fmt(_mean(freqs))} |")
    lines.append("")
    return lines


def charger() -> list[dict]:
    return json.loads(CARNET_JSON.read_text(encoding="utf-8")) if CARNET_JSON.exists() else []


def ajouter(nouvelles: list[dict]) -> list[dict]:
    """Fusionne des prédictions jugées dans le carnet (clé campagne + match), sans doublon."""
    carnet = {(r["campagne"], r["match"]): r for r in charger()}
    for r in nouvelles:
        carnet[(r["campagne"], r["match"])] = r
    rows = sorted(carnet.values(), key=lambda r: (r["campagne"], r["match"]))
    CARNET_JSON.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    ecrire_md(rows)
    return rows


def ecrire_md(rows: list[dict]) -> None:
    lines = ["# Carnet de calibration des prédictions (cumul)", "",
             "Branche A : aucune cote. Tenu par `scripts/carnet_calibration.py` et `scripts/agregat_campagne.py`.",
             "La ligne `1` de la Note B y lit la réussite passée du type d'événement prédit (methode/03).",
             "Point de départ : étude du `15/12/2026` (campagnes du `04` au `10/12`, règle de la Note B du `04/12`).",
             "Le type est rangé automatiquement à partir du texte de la prédiction : à quelques cas près, il peut différer "
             "du classement vérifié à la main de l'étude (ex. `43` « une équipe marque » ici, `50` dans l'étude).",
             ""]
    lines += section_calibration(rows, "Toutes campagnes")
    campagnes = sorted({r["campagne"] for r in rows})
    lines += ["### Par campagne", "", "| Campagne | Prédictions | Annoncé | Réel |", "|---|---:|---:|---:|"]
    for c in campagnes:
        group = [r for r in rows if r["campagne"] == c and r.get("note_b") is not None]
        if group:
            lines.append(f"| {c} | {len(group)} | {10 * _mean([r['note_b'] for r in group]):.0f} % | "
                         f"{_rate(group):.0f} % |")
    CARNET_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    ecrire_md(charger())
    print(f"Écrit : {CARNET_MD} ({len(charger())} prédictions)")
