# Verrou 3 — tour 5 — reverse Ligue Europa du jeudi 10/12/2026 (16 fiches)

Relecture indépendante et neuve des 16 fiches reverse de Ligue Europa : `01`, `02`, `04`, `05`, `06`, `07`, `08`, `09`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`. Chaque fiche a été confrontée à son dossier oracle, aux données brutes (`goalDescription`, situations des tirs, `MissedPenalty`), à sa fiche pré-match (lecture seule) et aux résumés `_resume_batch_uel1.json` / `_resume_batch_uel2.json`. Aucun dossier `_marche` n'a été lu. Les 19 fiches de Ligue Conférence sont hors périmètre.

## Verdict général
DÉFAUTS : 6 (0 bloquant, 6 non bloquants)

## Défauts bloquants
Aucun.

## Défauts non bloquants

- [04_reverse_hapoel_be_er_vs_juventus.md] §6, ligne « Pistes 25 et 35 » — la fiche écrit « `Kozuch` attend l'heure, `60e`, comme documenté » alors que le dossier enregistre aussi un changement à la `46e` (`46` D Eliel Peretz -> Yonas Malede), avant le triple changement de la `60e` ; la série pré-match « jamais de changement à la pause (0/5) » est donc démentie ce soir-là et la fiche ne le dit pas (le changement a pu être forcé, mais rien au dossier ne l'indique).
- [08_reverse_omonia_nicosia_vs_celtic.md] §3.3 et §6 (Ligne 5) — Fabiano est rangé parmi « les deux gardiens du soir […] en déficit documenté avant le match (`Fabiano`/`Kaminski` côté Omonia…) » ; la fiche pré-match le donne au contraire à `+0,99` but évité cumulé sur `3` matchs (seul `Kaminski`, titulaire en `M-1`/`M-2`, cumule `-1,89`). Le déficit n'est établi que pour le duo écossais (`Johnstone -1,48`, `Sinisalo -2,14`, cumulés `-3,62`), qui est bien cité.
- [15_reverse_levski_sofia_vs_lillestrom.md] §4, dernier paragraphe — « Le réel donne `6` buts, soit le double du plafond » : l'événement prédit est « au plus `2` buts », donc `6` vaut le triple du plafond, pas le double ; erreur d'arithmétique qui ne change pas le verdict d'échec.
- [14_reverse_lech_poznan_vs_ferencvaros.md] §3.2, puce « Le plafond polonais à `1` but de jeu ouvert » — « son plancher de `1` but annoncé est dépassé… » : la fiche pré-match donne pour Lech un `plancher 0`, un `plafond 1` et un `centre 1` ; c'est le centre/plafond qui vaut `1`, pas le plancher.
- [17_reverse_rb_salzburg_vs_sparta_prague.md] bas de fiche et résumé de lot `_resume_batch_uel2.json` (entrée `17_rb_salzburg_vs_sparta_prague`) — le résumé donne `"causes": ["19", "13", "12"]` alors que la fiche cite en corps `Cause n°19`, `Cause n°13`, `Cause n°5` et `Cause n°2`, et n'a pas de ligne « Causes de l'index » en bas de fiche : divergence fiche ↔ résumé (les scores et verdicts, eux, concordent).
- [10_reverse_ac_milan_vs_sunderland.md, 11_reverse_afc_bournemouth_vs_viktoria_plzen.md, 13_reverse_benfica_vs_ofi_crete.md, 16_reverse_lyon_vs_union_st_gilloise.md, 17_reverse_rb_salzburg_vs_sparta_prague.md] §6, ligne « Rien à juger » incomplète — des pistes déclarées au dossier ne sont ni jugées dans le tableau ni listées en Rien à juger (ex. `10` : `21a`, `21b`, `22`, `23`, `31`, `33`, `6`, `8` ; `11` : `1`, `21a`, `21b`, `22`, `23`, `31`, `32`, `33`, `34`, `6`, `8`), alors que le brief range en Rien à juger les pistes sans effet prévu.

## Points vérifiés sans défaut

- Tous les scores (pause, final, `MT / Fin`, `1re / 2e MT`), buts (minute, joueur, camp), tirs, buts attendus, grosses occasions, possession, corners, cartons et fautes des 16 fiches correspondent à leurs dossiers ; les compositions, formes et remplacements cités en section 2 sont exacts (gardien réel, minutes des changements), et les écarts de feuille sont correctement rapportés (Pulisic/Modrić sur le banc, Carter-Vickers titulaire, Kabak titulaire, Medina présent, Hegyi dans les cages…).
- Le traitement des penaltys et coups de pied arrêtés est conforme : situation du brut reprise (penalty de Szmyt `45+5'`, de Paixão `74'`, de Høgh `89'` ; corners de Kovács, Strand Larsen, Mathisen, Kroupi, Aursnes, Schjelderup, Tolisso, Olsen, Dimitrov ; coup de pied arrêté d'Ekhator `1'` ; touche jouée de Moubarik `49'`) avec action décrite ou « non tranchée », et le penalty manqué de Gabrielsen (`60'`, AttemptSaved) comme celui d'Iglesias (`29'`) sont bien nommés.
- Cohérence interne et JSON de lot : tableau 1 ↔ récit ↔ section 4 ↔ tableau 6 sans contradiction de verdict relevée, et les 16 entrées `_resume_batch*` concordent avec les fiches sur événement, verdict, scores annoncés/réels et fichier source (seule la ligne « causes » du `17` diverge, listée ci-dessus).
