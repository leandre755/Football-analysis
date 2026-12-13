# Verrou 3 — tour 27 — Reverse-analyses Ligue Europa du jeudi 10/12/2026 (16 fiches)

## Verdict général
DÉFAUTS : 11 (0 bloquant, 11 non bloquants)

## Défauts bloquants
- Aucun.

## Défauts non bloquants
- [05_reverse_jagiellonia_bialysto_vs_crystal_palace.md] §2 (l.29) et §6 Ligne 6 (l.74) — « `Mitchell` et `Chilwell`, annoncés indisponibles au pré-match » : `Chilwell` n'était pas annoncé indisponible, il était le remplaçant de `Mitchell` (condition `H-1` « `Chilwell` confirmé à gauche ») et il est absent des deux listes au dossier ; à l'inverse `Tomiyasu`, annoncé indisponible au pré-match, a débuté (sorti à la `58e`). Preuve : fiche pré-match l.11, l.23, l.25 ; dossier titulaires « Takehiro Tomiyasu ».
- [05_reverse_jagiellonia_bialysto_vs_crystal_palace.md] §6 Piste 18 (l.81) — « aucune mesure de pression ni de pourcentage de passes réussies par mi-temps ne figure au dossier/brut » : le brut lié donne bien les passes réussies par mi-temps (`FirstHalf:Accurate passes` `179 (80 %)` domicile / `191 (78 %)` extérieur ; `SecondHalf` `153 (71 %)` / `253 (82 %)`). La pression n'est effectivement pas mesurée, mais la seconde moitié de l'affirmation est fausse.
- [07_reverse_nk_celje_vs_olympiacos.md] §2 (l.30) — « `Yaremchuk`, remplaçant annoncé d'`El Kaabi` » : le pré-match laissait la pointe inconnue entre `Yaremchuk` et `Armando González` (« Inconnu : … le remplaçant d'`El Kaabi` en pointe »), il n'annonçait pas `Yaremchuk`.
- [08_reverse_omonia_nicosia_vs_celtic.md] §6 Piste 18 (l.81) — même affirmation fausse que dans la fiche 05 : passes réussies par mi-temps présentes au brut (`FirstHalf:Accurate passes` `231 (83 %)` / `220 (85 %)` ; `SecondHalf` `182 (84 %)` / `285 (89 %)`).
- [08_reverse_omonia_nicosia_vs_celtic.md] §6 Ligne 7 (l.75) — « l'avantage celtique de première mi-temps annoncé se voit » : le pré-match annonçait pour les corners `MT / Fin` indicatif `X / V2` (pas d'avantage celtique à la pause) ; le réel est `V2` en `1re` MT (`3 - 6`).
- [12_reverse_bayer_leverkusen_vs_besiktas.md] §6 Piste 35 (l.90) — « ossature allemande « sûre » (… `Quansah` …) … l'ossature allemande tient au coup d'envoi » : `Quansah` était sur le banc et est entré à la `46e` pour `Guéla Doué` (la même cellule l'écrit ensuite). Preuve : dossier remplacements `46` D Guéla Doué -> Jarell Quansah ; pré-match §0 (ossature sûre du dernier onze).
- [13_reverse_benfica_vs_ofi_crete.md] §2 (l.28) — « `Durán`, annoncé probable et blessé au pré-match » : le pré-match donne `Pavlidis` probable en pointe et `Durán` blessé (indisponible), jamais probable.
- [14_reverse_lech_poznan_vs_ferencvaros.md] §6 Piste 1 (l.79) — « l'axe ferencvárosien annoncé quasi intact (`Raemaekers`–`Zohoré`) » : le pré-match (l.85) dit « axe quasi intact au dernier onze (`Raemaekers`, `Mariano Gómez`) » ; dans le match analysé `Mariano Gómez` est entrant à la `70e`, pas titulaire.
- [14_reverse_lech_poznan_vs_ferencvaros.md] §6 Piste 21b (l.83) — `Ishak` est inclus dans la « liste complète » alors qu'il n'est pas nommé en Piste 21b du pré-match (l.97 : Bengtsson, Agnero, Gumny / Joseph, Lisztes, Yusuf).
- [16_lyon_vs_union_st_gilloise.md] §3.2 (l.44) — « `2 : 5` en `2e` MT à domicile avant le match » : la série `2 : 5` du pré-match est celle des secondes mi-temps européennes toutes rencontres ; à domicile, Lyon est à `1 : 2` en `2e` MT (pré-match Ligne 1).
- [01_reverse_az_alkmaar_vs_sk_sturm_graz.md] §6 Piste 21b (l.81) — « `Diakité` titulaire (`72e` remplacé) » : formulation hors du vocabulaire fermé ; il faut « titulaire sorti à la `72e` ». Preuve : dossier `72` E Oumar Diakité -> Nelson Weiper.

## Points vérifiés sans défaut
- Les 16 scores (pause, final, `MT / Fin`, `1re / 2e MT`), buts (minute, camp, joueur), cartons, corners et remplacements recoupés avec les dossiers et les JSON bruts : aucune valeur inversée ou inventée ; les 4 penaltys du lot (05, 06 ×2, 08, 15) sont tous nommés avec tireur et minute, et les 2 csc et 2 rouges sont correctement attribués.
- Les 16 résumés JSON de lot recoupés : événement, verdict, scores annoncés/réels, champ `causes`, `pistes_trompeuses`, leçons et faits acteurs correspondent aux fiches et aux tableaux §6.
- Comptabilité §6 vérifiée piste par piste contre les fiches pré-match : chaque piste déclarée est jugée une seule fois ou en « Rien à juger » avec un motif nommé, sans piste fantôme ni double verdict ; structure en 6 sections, lien pré-match et signature modèle/harnais présents sur les 16 fiches, zéro cote.
