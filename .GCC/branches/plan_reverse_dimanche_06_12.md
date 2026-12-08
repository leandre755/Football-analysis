# Plan — Reverse-analyse complète du dimanche 06/12/2026 (`77` fiches)

## Objectif
Confronter les `77` fiches pré-match du dimanche `06/12/2026` aux résultats réels, produire une fiche reverse par match, une synthèse croisant causes et chiffres, puis mettre à jour `methode/07_index_erreurs_predictions.md`, `methode/04_pistes_a_prouver.md` et `acteurs/`.

## Étapes
1. Collecte SSR FotMob des `77` matchs (`scripts/collect_results.py` → `data_resultats/`, cache `cache_ssr/`). Fait : `77/77`.
2. Extraction des prédictions figées (`scripts/extract_predictions.py` → `data_previsions/predictions.json`). Fait.
3. Dossiers compacts prédit/réel (`scripts/build_dossiers.py` → `dossiers/`). Fait : `77`.
4. Rédaction des fiches reverse par lots de `8` à `10` (`_resume_batchN.json` par lot). En cours.
5. Agrégation (`scripts/aggregate_campaign.py` → `data_previsions/agregat_campagne.md`) et synthèse `SYNTHESE_REVERSE_DIMANCHE_06_12.md`.
6. Mise à jour de l'index des erreurs, des pistes (observations datées) et de `acteurs/` sur faits marquants.
7. Revue indépendante non-auteur (`Verrou 3`) puis corrections.

## Règles
- Fiches pré-match et dossiers marché en lecture seule, `0` cote dans les fiches reverse.
- Ne jamais réécrire l'avant-match avec le recul du score.
- Chaque chiffre porte sa cause ; séparer le lisible du hasard.

[SubQ Savant 1.4 Free - OpenCode]
