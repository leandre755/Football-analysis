# Verrou 3 — tour 16 — Reverse-analyses Ligue Conférence du jeudi 10/12/2026 (19 fiches)

## Verdict général
DÉFAUTS : 2

## Défauts bloquants
- [14_reverse_fc_thun_vs_kaa_gent.md] §6, ligne `Piste 19` (L80) — paire de score écrite extérieur-domicile : « Gent ... menée `0 - 2` » alors que Gent est le camp extérieur et Thun le domicile ; le format imposé par `methode/03` §3 est `<domicile> - <extérieur>`, donc `2 - 0`. Preuve dossier : buts `21'` et `30'` Nils Reichmuth (Thun domicile), soit Thun `2` - Gent `0` à la `30e`.
- [18_reverse_sint_truidense_vs_ajax_amsterdam.md] §6, ligne `Piste 19` (L81) et puce *Rien à juger* (L90) — paires de score écrites extérieur-domicile : « Ajax mené `0 - 1` dès la `52e` » et « `0 - 0` puis `0 - 1` dès la `52e`, `0 - 2` dès la `82e` » alors qu'Ajax est le camp extérieur ; format imposé = `1 - 0` à la `52e`, `2 - 0` à la `82e`. Preuve dossier : buts `52'` et `82'` Samed Baždar (Sint-Truiden domicile).

## Défauts non bloquants
- Aucun.

## Points vérifiés sans défaut
- Les 19 fiches ont été confrontées à leurs dossiers : scores de pause et finaux, `MT / Fin`, `1re MT / 2e MT`, buts (minute, camp, origine), statistiques (buts attendus et cadrés, tirs, tirs cadrés, grosses occasions, possession, corners, cartons, fautes, ballons dans la surface) et compositions/remplacements cités s'y retrouvent à l'identique.
- Les découpages au brut ont été recomputés à la minute sur plusieurs fiches : Rennes (`0,309` avant l'égalisation + `1,456` après = `1,764`), Real Sociedad (`0,10` après la `67e`, dont `0,347` pour `46e`-`67e`), Brighton (`10` tirs / `0,815` après la `54e`, tir `FastBreak` de Diop arrêté à la `81e`), Getafe (`9` tirs / `2,169` de `54e`-`72e`, `6` cadrés) et Hajduk (`0,101` avant le rouge, puis `0,045` visiteur avant le penalty de la `45+4'`) : les sommes annoncées correspondent au brut lié.
- Les résumés JSON des deux lots concordent avec les fiches pour les 19 matchs (verdicts, scores annoncés/réels, `MT / Fin`, `1re / 2e MT`, `Note B`, champ `causes`, champ `pistes_trompeuses`) ; les 19 fiches portent leur lien pré-match, une section 6 complète et leur signature modèle/harnais.

[SubQ Savant 1.4 Free — OpenCode]
