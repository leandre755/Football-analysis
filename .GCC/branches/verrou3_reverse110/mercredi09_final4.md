# Verrou 3 — relecture finale 4 de campagne — Reverse-analyses mercredi 09/12/2026

## Verdict général
DÉFAUTS : 3 (1 bloquant, 2 non bloquants)

## Défauts bloquants
- [15_reverse_arezzo_vs_cesena.md] §3.3 (puce « Le gardien du soir n'est pas celui annoncé ») et §6 (Ligne 5) — « `Siano`, lui, concède `3` buts sur `4,02` cadré aretin » / « `Siano` en surrégime (`+2,06`) concède bien `3` buts sur `4,02` cadré » : faux, Siano n'encaisse que `2` buts (`35'` Mancuso sur penalty, `89'` Olivieri) ; le `3` est le total de l'autre gardien, `Del Frate`, après le repos. Preuve : dossier 15, Score final `2 - 1`, buts `29' Guidi`, `35' Mancuso (Penalty)`, `89' Olivieri`, xGOT domicile `4.02`.

## Défauts non bloquants
- [02_reverse_slovan_bratislava_vs_shakhtar_donetsk.md, 04_reverse_borussia_dortmund_vs_inter.md, 09_reverse_vfb_stuttgart_vs_lille.md] §1 à §6, plusieurs occurrences — le qualificatif « stokeois/stokoise » y désigne Shakhtar Donetsk (#02), l'Inter (#04) et Stuttgart (#09), alors que Stoke City n'existe que dans la fiche #11. Vocabulaire hérité de la fiche pré-match, mais nom de club faux dans la fiche reverse.
- [03_reverse_arsenal_vs_real_madrid.md] §2, puce Arsenal — « `Hincapié` débute en défense centrale » n'est étayé par aucune donnée du dossier : la formation `4-2-3-1` et l'ordre des titulaires (`Raya` ; `Timber`, `Konsa`, `Gabriel`, `Hincapié`) le placent au poste de latéral gauche qu'occupait `Calafiori` attendu, entré à la `66e` pour lui.

## Points vérifiés sans défaut
- En-têtes, scores MT/finaux, `MT/Fin`, `1re/2e MT`, buts (minute/joueur/camp), cartons, corners, tirs/cadrés, grosses occasions, xG/xGOT, possessions, touches et remplacements des `22` fiches confrontés ligne à ligne aux `22` dossiers : un seul écart trouvé (#15, ci-dessus).
- Les `3` `_resume_batch*.json` concordent avec les fiches (`22` matchs, `14` réussites / `8` échecs, scores annoncés/réels, causes et pistes trompeuses) et l'agrégat automatique suit : `58` buts annoncés contre `60` réels, `3/22` scores finaux exacts, `3/22` pauses exactes, `8/22` issues finales, `5/22` issues à la pause, `4/22` `MT/Fin`, `1/22` `1re/2e MT`, erreur moyenne sur le score final `2,09`.
- Synthèse : les `22` lignes du tableau concordent avec les fiches, les paliers de note se réconcilient avec l'agrégat (`11/17` + `1/2` hors palier = `12/19`), les comptes de causes et de pistes concordent avec les JSON et les tableaux §6, les exemples cités restent dans la campagne, la signature modèle/harnais est présente en bas et aucune cote n'apparaît.
