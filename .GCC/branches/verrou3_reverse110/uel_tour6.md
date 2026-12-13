# Verrou 3 — tour 6 — reverse UEL/UECL du jeudi 10/12/2026 (16 fiches)

## Verdict général
DÉFAUTS : 6

## Défauts bloquants
- [02_reverse_anderlecht_vs_tsg_hoffenheim.md] §2 (l.28) et §5 (l.65) — « marqueur à la `90+2e` à `0 - 3` » : le score est faux au moment du but de `Maamar`. Preuve dossier : buts Hoffenheim à `22'`, `29'`, `43'` et `56'`, but Anderlecht à `90+2'`, score final `1 - 4` ; avant la `90+2e` le score était donc `0 - 4`, pas `0 - 3` (`0 - 3` n'existe qu'à la pause).
- [08_reverse_omonia_nicosia_vs_celtic.md] §6, ligne Piste 30 (l.79) — « Omonia produit `2,94` attendu, `20` tirs et `2` buts avant le repos » : `2,94` et `20` sont les totaux du match, attribués à tort à la première mi-temps. Preuve dossier : `1re MT` = `1,17` attendu et `11` tirs (les `2` buts, eux, sont bien avant le repos) ; `2,94` et `20` sont les valeurs du match complet.
- [15_reverse_levski_sofia_vs_lillestrom.md] §2 (l.28) — « après le `3 - 2` de la `76e` » : score inversé. Preuve dossier : à la `76e`, `Nyheim` marque pour Lillestrøm, soit `2 - 3` (Levski – Lillestrøm) ; le score final est `3 - 3`.

## Défauts non bloquants
- [05_reverse_jagiellonia_bialysto_vs_crystal_palace.md] §6, ligne Ligne 2 (l.71) — « Jagiellonia … ne mène jamais après la `45+5e` » : faux au sens littéral. Preuve dossier : buts `16'` E, `22'` D, `45+5'` D (penalty), `64'` E ; Jagiellonia mène `2 - 1` de la `45+5e` à la `64e` (la formulation visait sans doute « n'est jamais menée »).
- [07_reverse_nk_celje_vs_olympiacos.md] §6, ligne Piste 19 (l.77) — « Celje menée `1 - 1` ne s'effondre pas » : Celje n'a jamais été menée. Preuve dossier : `25'` D, `48'` E ; `1 - 0` à la pause puis `1 - 1`.
- [16_reverse_lyon_vs_union_st_gilloise.md] §3.3 (l.49) — « Lyon mène toujours à la pause chez lui sur `2` réceptions (`2 : 0` en `1re` MT) » : l'agrégat `2 : 0` et la moyenne `1 - 0` sont justes, mais pas « toujours ». Preuve fiche pré-match (l.37) : bilan `1re` MT à domicile `1` V - `1` N, « `0 - 0` à la pause `1` fois sur `2` ».

## Points vérifiés sans défaut
- Les 16 fiches ont été confrontées à leurs dossiers et aux JSON bruts : scores de pause et finaux, minutes/joueurs/camp de chaque but, cartons, remplacements cités en section 2, statistiques (tirs, cadrés, xG, xGOT, grosses occasions, possession, corners) par match et par mi-temps concordent partout ailleurs ; les liens vers les fiches pré-match existent et pointent le bon dossier.
- Les 5 penaltys du périmètre (05 converti, 06 manqué à `29'` puis converti à `74'`, 08 converti à `89'`, 15 manqué à `60'`) sont tous nommés, jamais rangés dans le hasard par réflexe ; les buts sur coups de pied arrêtés (corners de 01, 05, 09, 11, 12 ×2, 13 ×2, 14 ×2, 15 ×2, 16 ; touche de 15 ; coup franc de 04) sont soit décrits par leur situation, soit laissés « non tranchés » faute d'action décrite dans les sources lues, et les propres buts de 14 sont correctement attribués.
- Les résumés `_resume_batch_uel1.json` et `_resume_batch_uel2.json` recoupés avec les fiches : verdicts d'événement, scores annoncés/réels, MT/Fin, mi-temps, notes B et pistes trompeuses concordent pour les 16 matchs ; aucune cote ni conseil de pari dans les fiches, la signature modèle/harnais est présente en bas de chaque fiche.
