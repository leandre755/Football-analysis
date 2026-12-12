# Verrou 3 — relecture finale 2 — lundi 07/12/2026

## Verdict général
DÉFAUTS : 1

## Défauts bloquants
- Aucun.

## Défauts non bloquants
- [`SYNTHESE_REVERSE_ANALYSE_LUNDI_07_12.md`](../../../evaluations/reverse_analyse_lundi_2026_12_07/SYNTHESE_REVERSE_ANALYSE_LUNDI_07_12.md) section 1, ligne « Issue finale (`1 / N / 2`) juste » (`9 / 15`) — le chiffre reprend l'agrégat (comptage au premier code `MT / Fin` listé) sans expliciter la convention, alors que le décompte depuis les scores centraux des fiches et les champs `fin_annonce`/`fin_reelle` des résumés JSON donne `8 / 15` (`#01`, `#04`, `#05`, `#07`, `#08`, `#10`, `#11`, `#15`) ; la convention doit être explicitée comme elle l'est ligne « `MT / Fin` juste » pour le comptage conjoint — preuve : agrégat ligne 8 (`9/15`) contre son propre tableau des scores prédits/réels et les `fin_annonce`/`fin_reelle` de `_resume_batch1.json` et `_resume_batch2.json` (décompte central `8/15`).

## Points vérifiés sans défaut
- Les `15` fiches ont été confrontées une à une à leurs dossiers (scores de pause/finaux, minutes et buteurs, corners, cartons, tirs, buts attendus et cadrés, possessions, touches, entrées/sorties citées en section 2) et, pour les chiffres d'avant-match distinctifs, aux fiches pré-match : aucune valeur inventée, inversée ou de mauvaise minute relevée ; les penalties sont absents des dossiers, les rouges et le contre son camp de Séville–Málaga sont traités comme faits de jeu non tranchés/prévisibles à tort, et création/conversion sont séparées dans chaque fiche.
- La cohérence interne des `15` fiches (tableau de section 1, récits de section 3, note de section 4, verdicts `Trompeur` de section 6) concorde avec les verdicts, scores annoncés/réels, notes et pistes des deux résumés JSON de lot ; la calibration par palier de la synthèse (`5/7` en `6.0–6.5`, `6/7` en `7.0–7.5`, fréquences `59 %`/`63 %`) concorde avec l'agrégat, et les comptes de causes/pistes de la synthèse concordent avec l'agrégat, les JSON et les tableaux de section 6.
- Le tableau match par match de la synthèse, ses exemples de causes (`#03` Causes n°1 et n°3, `#04`/`#06`/`#11` pour la Cause n°9, `#13` pour la Cause n°19) et son double comptage `MT / Fin` (`6/15` fiches/JSON, `5/15` premier code de l'agrégat) sont exacts ; signature modèle/harnais présente en bas de la synthèse et des `15` fiches, structure en `6` sections respectée, aucune cote au-delà de la mention « `0` cote ».
