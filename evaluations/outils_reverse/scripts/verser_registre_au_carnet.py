#!/usr/bin/env python3
"""Verse au carnet de calibration les prédictions jugées du registre de suivi du canal.

Branche A pure : aucune cote, aucun conseil de pari.

Les campagnes du canal Claude Duet (13/12, 15/12, 16/12, 17/12/2026) n'ont pas de
dossier `data_previsions/` ni de résumé de lot JSON : leur prédiction de référence,
sa Note B et le verdict de la reverse sont écrits dans
`evaluations/outils_reverse/registre_suivi_reverse_canal.md`. Ce script lit ce
registre et verse chaque prédiction jugée (« PASSÉE » ou « RATÉE ») dans le carnet,
sans Note A ni fréquence habituelle (non relevées dans le registre). Les matchs
« sans prédiction » et ceux en attente sont ignorés. La campagne du 26/12, qui a
son résumé de lot, passe par `agregat_campagne.py` et n'est pas reprise ici.

Usage :
    verser_registre_au_carnet.py
"""

from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import carnet_calibration  # noqa: E402  (même dossier)

REGISTRE = carnet_calibration.OUTILS / "registre_suivi_reverse_canal.md"
CAMPAGNES = {
    "2026-12-13": "dimanche 13/12 (canal)",
    "2026-12-15": "mardi 15/12 (canal)",
    "2026-12-16": "mercredi 16/12 (canal)",
    "2026-12-17": "jeudi 17/12 (canal)",
}
NOTE_RE = re.compile(r"\((?:Note B )?(\d+[.,]\d)")
VERDICT_OK = re.compile(r"(PASSÉE|prédiction passée)", re.IGNORECASE)
VERDICT_KO = re.compile(r"(RATÉE|prédiction ratée)", re.IGNORECASE)


def lignes() -> list[dict]:
    rows = []
    for line in REGISTRE.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| 2026-"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        date, _heure, match, prediction, _fiche, statut = cells[:6]
        if date not in CAMPAGNES or "SANS PRÉDICTION" in statut or not statut.startswith("fait"):
            continue
        texte = prediction
        if texte.lower().startswith("voir fiche"):  # Al-Fayha – Al Nassr : prédiction écrite dans le statut
            m = re.search(r"PASSÉE : ([^;]+?) (\d+[.,]\d)", statut)
            if not m:
                continue
            texte = f"{m.group(1)} ({m.group(2)})"
        note = NOTE_RE.search(texte)
        if not note:
            continue
        ok, ko = VERDICT_OK.search(statut), VERDICT_KO.search(statut)
        if bool(ok) == bool(ko):
            continue
        evenement = re.sub(r"^V ", "Victoire de ", texte.split("(")[0].strip())
        rows.append({"campagne": CAMPAGNES[date], "match": match, "evenement": evenement,
                     "type": carnet_calibration.type_evenement(evenement),
                     "note_b": float(note.group(1).replace(",", ".")), "note_a": None,
                     "frequence": None, "reussite": int(bool(ok)), "vu_dans_fiche": None})
    return rows


if __name__ == "__main__":
    nouvelles = lignes()
    total = carnet_calibration.ajouter(nouvelles)
    for campagne in CAMPAGNES.values():
        group = [r for r in nouvelles if r["campagne"] == campagne]
        print(f"{campagne} : {len(group)} prédictions, {sum(r['reussite'] for r in group)} réussies")
    print(f"Carnet : {len(total)} prédictions au total")
