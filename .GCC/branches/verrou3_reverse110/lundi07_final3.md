# Verrou 3 — tour final 3 — reverse_analyse_lundi_2026_12_07

## Verdict général
DÉFAUTS : 1

## Défauts bloquants

## Défauts non bloquants
- [02_reverse_abha_vs_al_kholood.md] section 3.1, point 2 (ligne 37) — la phrase « Les deux équipes ont leur grosse occasion manquée dans le jeu (`1` de chaque côté) » est placée dans le point consacré à la seconde période et se lit donc comme un fait de cette période, alors que l'occasion manquée visiteuse date de la 1re mi-temps (déjà dite au point 1) : en 2e mi-temps, le dossier donne `Big chances missed` `1 - 0` (domicile-extérieur), soit une seule occasion manquée locale et aucune visiteuse ; la valeur `1` de chaque côté n'est exacte qu'en total de match, comme écrit en section 1 — preuve : dossier `02_abha_vs_al_kholood` 1re MT `Big chances missed` `0 - 1`, 2e MT `Big chances missed` `1 - 0 ; buts attendus 2e MT 0,79 - 0,64`.

## Points vérifiés sans défaut
- Scores de pause/finaux, `MT / Fin`, `1re MT / 2e MT`, buts (minute/joueur/camp), corners, cartons, tirs, buts attendus et cadrés, grosses occasions, possession et remplacements cités en sections 1, 2, 3 et 6 des 15 fiches : confrontés ligne à ligne aux 15 dossiers, aucune inversion domicile/extérieur ni minute de remplacement fausse relevée ; zéro penalty dans les buts du déroulé des 15 dossiers, et le contre son camp de Séville est traité comme non tranché au dossier dans la fiche `06`.
- Cohérence interne et JSON : pour les 15 matchs, les scores annoncés/réels et verdicts des tableaux de section 1 concordent avec `_resume_batch1.json` / `_resume_batch2.json`, et les pistes marquées `Trompeur` en section 6 concordent une à une avec les champs `pistes_trompeuses` des résumés (aucun chevauchement avec les listes « Rien à juger »).
- Synthèse de campagne : tous les chiffres concordent avec `agregat_campagne.md` et les résumés JSON, conventions explicitées et vérifiées — issue finale `8/15` au score central (liste #01, #04, #05, #07, #08, #10, #11, #15) contre `9/15` au premier code `MT / Fin` de l'agrégat, `MT / Fin` `6/15` au comptage « une des deux annonces » des fiches/JSON (#03, #04, #05, #06, #08, #15) contre `5/15` au comptage strict ; calibration `5/7` et `6/7` par palier, causes citées et comptes de pistes (29 : 9 matchs, 34 : 6, 24 et 13 : 4) revérifiés contre l'agrégat et les sections 6 ; les 15 lignes du tableau match par match concordent ; signature modèle/harnais présente en bas de la synthèse ; zéro cote relevée dans les 16 fichiers.
