# Verrou 3 — tour 12 — UECL du 10/12/2026

Relecteur neuf : aucune de ces fiches n'a été écrite ni corrigée par moi. Périmètre : les 19 fiches UECL listées dans la mission. Oracles : dossiers `dossiers/<slug>_dossier_reverse.md`, `data_resultats/*.json`, fiches pré-match lues seulement en cas de doute, `_resume_batch_uecl1/2.json`.

## Verdict général

DÉFAUTS : 9

## Défauts bloquants

- [08_reverse_sc_freiburg_vs_panathinaikos.md] §2 « Lecture d'entraîneur » (l.30), §6 Piste 19 (l.79) et Piste 36 (l.86) — après la `53e`, la fiche écrit « score `1 - 2` domicile-extérieur » ; le score réel est `2 - 1` (Freiburg domicile `2`, Panathinaïkos extérieur `1`) : Freiburg égalise à la `49e` (Ginter) et passe devant à la `53e` (Matanović), elle n'a jamais été derrière en `2 - 1` pour le receveur. La paire est explicitement étiquetée domicile-extérieur et inversée. Preuve : dossier, buts `49 D Matthias Ginter`, `53 D Igor Matanović`, et la fiche elle-même écrit `2 - 1` en score final et `2e MT : 2 - 0` en §1.
- [09_reverse_stade_rennais_vs_dinamo_zagreb.md] « Rien à juger », Piste 19 (l.86) — « score `1 - 2` domicile-extérieur après le penalty de `Lepaul` » ; le penalty de la `80e` met Rennes (domicile) devant `2 - 1`, pas derrière `1 - 2`. Preuve : dossier, buts `61 D Sebastian Szymański`, `80 D Estéban Lepaul (Goal, Penalty)` ; la fiche écrit elle-même, même ligne du tableau Piste 19, « puis `2 - 1` à la `80e` ».

## Défauts non bloquants

- [06_reverse_lincoln_red_imps_vs_fc_midtjylland.md] §3.3 (l.48) — « Hors corner, Midtjylland marque donc `3` fois pour `3,36` des `3,44` attendus totaux » : `3,36` ne se recompose pas depuis le brut. Le xG hors corner vaut `3,161` (tirs `FromCorner` : `0,279`) ; `3,36 = 3,44 − 0,08`, soit le total moins le seul but sur corner. Preuve : `data_resultats/06_lincoln_red_imps_vs_fc_midtjylland__6112483.json`, somme des xG extérieurs par situation.
- [07_reverse_riga_fc_vs_atalanta.md] §3.3 (l.49) — « hors penalty, `5` buts pour `3,23` attendus cadrés » : la fiche soustrait le xG du penalty (`0,79`) du total de buts attendus cadrés (`4,02`), alors que le xGOT du penalty n'est pas donné au dossier ; `3,23` n'est donc pas établi (but attendu substitué au but attendu cadré). Preuve : dossier, `xG on target (xGOT) 1.25 - 4.02`, aucune valeur xGOT par tir.
- [07_reverse_riga_fc_vs_atalanta.md] §6 « Pistes 33 et 36 » (l.84) — « l'Atalanta mène `2 - 0` dès la `38e` puis `5 - 0` à la `75e` » : notation équipe-d'abord (Atalanta extérieur) au lieu du format imposé domicile-extérieur ; la même ligne écrit ensuite correctement `1 - 5` domicile-extérieur. Preuve : dossier, `1re MT 7 - 4` tirs et buts aux `14e`/`38e` (0-2), `75e` (0-5).
- [11_reverse_agf_vs_fc_twente.md] §3.1 (l.36) — « Twente tire `11` fois contre `4`, touche la surface `17` fois contre `3` » : paires écrites extérieur-d'abord sans camp devant chaque valeur, alors que le dossier donne `4 - 11` tirs et `3 - 17` touches en `1re MT`. Le sens est lisible par le sujet de phrase, mais hors du format `<domicile> - <extérieur>`.
- [12_reverse_brighton_hove_albion_vs_as_monaco.md] Piste 19 (l.81) et Piste 36 (l.87) — « mené `0 - 1` puis `0 - 2` » et « à `0 - 2` contre lui » pour Monaco (extérieur) : notation équipe-d'abord inversée par rapport à l'affiche, même si `contre lui` et le sujet nommé lèvent l'ambiguïté. Preuve : dossier, Brighton mène `1 - 0` dès la `6e` puis `2 - 0` à la `54e`.
- [18_reverse_real_sociedad_vs_torreense.md] §2 « Lecture » (l.30) et Piste 36 (l.87) — « (`13` ballons touchés contre `55`) » : statistique appariée écrite extérieur-d'abord sans camp devant chaque valeur (dossier `Touches in opposition box 55 - 13`) ; « il mène `2 - 1` puis à égalité `2 - 2` » pour Torreense (extérieur) suit l'équipe et non l'affiche (`1 - 2` puis `2 - 2` en domicile-extérieur).
- [14_reverse_fc_thun_vs_kaa_gent.md] Piste 23 (l.83) — « total de `2e MT` entière, part pendant son avance `2 - 0` (de la `30e` à la `34e` seulement…) non isolable » : l'avance `2 - 0` de Thun date de la `1re MT` (`30e`-`34e`), elle ne peut donc pas découper le total des corners de `2e MT` ; la convention de fenêtre est appliquée à une période qui ne recoupe pas l'état du score décrit.

## Points vérifiés sans défaut

- Les 19 fiches ont été confrontées à leurs dossiers : scores pause/final et `MT / Fin`, `1re MT / 2e MT`, buts (minute, joueur, camp), cartons, corners, tirs, tirs cadrés, xG/xGOT, grosses occasions, possession et touches dans la surface concordent pour la très grande majorité des valeurs citées ; les compositions, gardiens titulaires et minutes de remplacement cités en section 2 correspondent aux listes réelles.
- Les listes nominatives des 19 `Piste 21b` ont été vérifiées une à une contre les fiches pré-match : chaque joueur annoncé est retrouvé dans la fiche reverse (y compris les absents) ; les comptabilités §6 déplient toutes les pistes annoncées, et les `pistes_trompeuses` / `causes` des deux résumés JSON correspondent aux verdicts et aux causes écrites dans les fiches.
- Chaque fiche garde les 6 sections, le lien pré-match valide, la signature modèle/harnais, zéro cote ou conseil de pari ; les penaltys sont rattachés à leur origine (corner, penalty, contre son camp) et déclarés non tranchés au-delà quand aucune source lue ne décrit l'action.
