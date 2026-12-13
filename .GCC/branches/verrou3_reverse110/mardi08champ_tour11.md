# Verrou 3 — tour 11 — Championnats du mardi 08/12/2026 (17 fiches reverse)

## Verdict général
DÉFAUTS : 4

## Défauts bloquants
Aucun.

## Défauts non bloquants
- [08_reverse_west_ham_vs_middlesbrough.md] §4 « Ce que la note aurait dû dire », phrase « la poussée a produit du volume (18 tirs) sans qualité cadrée (0,42 but attendu cadré) » — les deux chiffres sont les totaux du match attribués à la seule poussée de 2e MT : le dossier donne en 2e MT 12 tirs, 1,05 but attendu et 0,30 but attendu cadré (match : 18 tirs, 0,42 cadré) ; la fiche écrit elle-même en §3.2 « 12 tirs, 1,05 but attendu ». Le même « 18 tirs après le repos » est repris dans la leçon de `_resume_batch1.json`.
- [13_reverse_sampdoria_vs_modena.md] §3.1 point 3, « après le but, 7 tirs pour 0,22 but attendu et 0 grosse occasion » — ce sont les totaux de la 2e MT entière (dossier 2e MT : 7 tirs, 0,22 but attendu, 0 grosse occasion, 1 tir cadré), pas la part jouée après le but de la 58e, que le dossier ne découpe pas ; la fiche le reconnaît elle-même en §3.3 et dans la Piste 36 (« sans part isolée après le but de la 58' »).
- [05_reverse_west_brom_vs_cardiff.md] §2, « Le dossier ne permet pas de vérifier la liste exacte des absents » — contredit par §6 (Ligne 6) qui la vérifie (« Ng, Osho, Lawlor, Chambers hors des deux listes ») ; et `Fish`, annoncé titulaire dans la charnière pré-match (`Fish - Bielik`), est absent du onze comme du banc au dossier, ce que §2 ne relève pas.
- [10_reverse_carrarese_vs_pisa.md] §2, « Caracciolo et Primasso, annoncés sûrs, ne débutent pas » — `Primasso` n'est pas seulement non-titulaire : il est absent des deux listes du dossier (banc : Marras, Moreo, Piccinini, Confente, Loria, Caracciolo, Coppola, Esteves, Ferrah, Frosali, Vural), alors que `Caracciolo` est bien sur le banc ; la nuance n'est dite nulle part dans la fiche.

## Points vérifiés sans défaut
- Les 17 fiches contre leurs dossiers : scores à la pause et finaux, ordre domicile-extérieur, tous les buts (minute, joueur, camp), cartons, corners, fautes, possession, tirs, grosses occasions, buts attendus, ballons dans la surface et remplacements cités : 0 divergence.
- Au brut (`data_resultats/`) : situations des buts citées dans les fiches (`FromCorner`, `SetPiece`, `FreeKick`, `FastBreak`, `RegularPlay`, `Penalty`, CSC) recoupées, arrêts de gardien cités (01, 03) exacts, et penaltys (04, 11) traités « action non tranchée » quand l'action n'est pas décrite ; aucun penalty manqué dans la campagne.
- Forme et JSON : les 17 liens vers les fiches pré-match pointent vers un fichier existant, 0 cote ou bookmaker, 6 sections et signature dans chaque fiche, et les 17 entrées de `_resume_batch1/2.json` (verdicts, MT/Fin, 1re/2e MT, Note B, pistes trompeuses) concordent avec les fiches ; fiche 18 (match reporté) : aucun score ni leçon sportive inventée, verdict « Sans prédiction » cohérent au JSON.

[SubQ Savant 1.4 Free — OpenCode]
