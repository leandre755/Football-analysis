# Verrou 3 — tour 28 — Reverse-analyses UEL/UECL du jeudi 10/12/2026

## Verdict général
DÉFAUTS : 11 (0 bloquant, 11 non bloquants)

## Défauts bloquants
- Aucun.

## Défauts non bloquants
- [02_reverse_anderlecht_vs_tsg_hoffenheim.md] §3.2 « Ce qui a tenu », puce « La création allemande réelle » (l. 42) — « son vrai moteur était `Asllani`/`Lemperle`/`Kramarić` » est une fausse attribution : le pré-match nomme `Hložek`, `Lemperle` et `Kramarić` comme « vrais convertisseurs » (Pistes 11/12) et `Kramarić`/`Lemperle` comme « vrais moteurs de la création » (Ligne 5) ; `Asllani` n'y figure que parmi les inconnues du onze (section 0 : « répartition exacte entre `Asllani`, `Wimmer`, `Lemperle` et `Moerstedt` »).
- [08_reverse_omonia_nicosia_vs_celtic.md] §2 « Lecture » (l. 30) — « deux équipes sans leur base annoncée (`Šatka` absent pour Omonia, `Carter-Vickers` présent contre l'annonce pour Celtic) » se contredit dans la même phrase : le Celtic a justement son central annoncé indisponible sur la feuille. Preuve : pré-match l. 24 (« `5` indisponibles (dont le central `Carter-Vickers` ») ; dossier l. 41 (`Carter-Vickers` titulaire).
- [08_reverse_omonia_nicosia_vs_celtic.md] §6 Piste 22 (l. 87) — « sans que la rotation elle-même soit mesurable au dossier (seuls les onze de départ sont donnés) » est faux sur la donnée : le dossier donne les onze de départ ET les bancs complets des deux équipes (l. 38-42). La rotation n'est pas mesurable faute d'historique de rotation au dossier, pas parce que les bancs manquent.
- [07_reverse_nk_celje_vs_olympiacos.md] §6 Piste 30 (l. 81) — « Le lanceur invisible de Celje annoncé coupable par le duo `Tutyškinas`–`Avdyli` » : mot erroné, il s'agit de « coupé ». Preuve : pré-match 07 l. 95 « Si Olympiacos coupe le duo Tutyškinas–Avdyli, la relance de Celje n'a plus de lanceur ».
- [06_reverse_marseille_vs_celta_vigo.md] §6 Ligne 5 (l. 73) — `De Lange` jugé sans buts attendus cadrés concédés ni arrêts (« concède `1` but sans erreur documentée ») alors que le dossier donne `xGOT` extérieur `2,38` au total (`1,14` en `2e` MT) et `5` tirs cadrés subis pour `1` but (`4` arrêts) ; `methode/03` §3 règle 4 : un gardien se juge sur les buts attendus cadrés concédés, les tirs cadrés subis et les arrêts.
- [09_reverse_sk_brann_vs_braga.md] §6 Ligne 5 (l. 74) — `Fontes` jugé sans `xGOT` ni arrêts (« concède sur le seul cadré norvégien ») alors que le dossier donne `0,64` de buts attendus cadrés concédés et `1` tir cadré subi pour `1` but (`0` arrêt).
- [10_reverse_ac_milan_vs_sunderland.md] §6 Ligne 5 (l. 75) — `Maignan` jugé sans `xGOT` (« garde sa cage sur `4` tirs cadrés visiteurs ») alors que le dossier donne `0,58` de buts attendus cadrés concédés à l'extérieur.
- [11_reverse_afc_bournemouth_vs_viktoria_plzen.md] fin de §6 — ligne `[Causes de l'index : ...]` absente alors que §3.3 cite `Cause n°19`, `Cause n°10` et `Cause n°5` et que `_resume_batch_uel2.json` porte `causes: ["10","19","5"]` ; les `14` autres fiches du périmètre la portent.
- [16_reverse_lyon_vs_union_st_gilloise.md] fin de §6 — même absence : §3.3 cite `Cause n°1` et `Cause n°2`, le résumé JSON porte `causes: ["2","1"]`.
- [16_reverse_lyon_vs_union_st_gilloise.md] §1 tableau, ligne `MT / Fin` (l. 16) — `V1 / X` écrit alors que le dossier porte `MT / Fin : None` (non fourni au pré-match). La valeur se dérive bien de `1 - 0` à la pause / `1 - 1` final, mais n'existe pas au dossier avec cette valeur.
- [17_reverse_rb_salzburg_vs_sparta_prague.md] §1 tableau, ligne `MT / Fin` (l. 16) — même cas : `X / V1` écrit alors que le dossier porte `None` ; dérivation correcte de `0 - 0` / `2 - 1`, mais valeur absente du dossier.

## Points vérifiés sans défaut
- Les `16` fiches ont été confrontées ligne à ligne à leur dossier : scores de pause et finaux, `MT / Fin`, `1re / 2e MT`, buts (minute, joueur, camp, origine), cartons, remplacements, compositions, statistiques par mi-temps (`tirs`, `cadrés`, `xG`, `xGOT`, `grosses occasions`, `possession`, `fautes`, `corners`, `touches dans la surface`) : aucune divergence chiffrée, aucun score inversé.
- Chaque affirmation qui cite le brut a été recoupée dans les JSON liés (tirs minutés et fenêtres après borne, `Keeper saves`, passes réussies par mi-temps, penaltys manqués, `xG` des buts, absences de `PPDA`/coordonnées/`passes progressives`) : valeurs retrouvées, et aucune donnée réellement présente n'a été déclarée absente.
- Les deux résumés de lot concordent avec les fiches : verdicts, scores annoncés/réels, notes B, champ `causes` et `pistes_trompeuses` identiques au §6 de chaque fiche ; les `Piste 21b` nommées au pré-match sont retrouvées une à une dans les fiches (listes complètes des deux camps).

[SubQ Savant 1.4 Free — OpenCode]
