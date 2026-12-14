# Verrou 3 — tour 30 — mardi 08/12/2026 (championnats, 17 fiches reverse corrigées)

## Verdict général
AUCUN DÉFAUT

## Défauts bloquants
- aucun

## Défauts non bloquants
- aucun

## Points vérifiés sans défaut
- Relecture indépendante des 17 fiches (`01_blackburn` à `19_siwelele`, fiche 18 comprise) contre leurs dossiers : scores à la pause et finaux, `MT / Fin`, `1re / 2e MT`, buts (minute, joueur, camp), tirs, tirs cadrés, grosses occasions et manquées, possession, corners par mi-temps, cartons, fautes, gardiens et minutes des remplacements concordent partout ; les 17 entrées des résumés de lot (`_resume_batch1/2.json`) correspondent aux fiches et aux dossiers (verdicts, scores annoncés/réels, notes, causes §3.3, pistes trompeuses, leçons et faits acteurs).
- Vérifications au brut lié : origines des buts (`FromCorner`, `FastBreak`, `FreeKick`, `SetPiece`, `IndividualPlay`, `RegularPlay`, penalty et contre-son-camp), carte des tirs minutée pour chaque fenêtre citée (11 tirs après la 57e sur 05, 6 tirs à 1,008 après la 58e sur 13, 5 tirs à 0,228 après la 87e sur 12, 4 tirs à 0,254 après la 52e sur 09, 0,514/0,511 sur 10, 0,078 après la 73e sur 02), `Keeper saves` et `xGOT` de chaque gardien jugé, événement VAR sur 13, sortie précoce de `Reda` sur 16 : toutes les valeurs sont exactes.
- Conventions de forme contrôlées une à une : ordre domicile–extérieur avec camps nommés (aucune paire inversée), zéro « ce soir », zéro cote, signatures modèle/harnais sur les 17 fiches et liens pré-match justes ; comptabilité §6 complète (chaque piste déclarée jugée ou en « Rien à juger » avec motif fermé, listes 21b complètes des deux côtés, volets conditionnés au score scindés sur 01/02/04/05/06/07/08/09/10/11/12/13/14/19), décompositions de note révisées exactes (03, 04, 08, 10, 13) ; fiche 18 (match reporté) : report constaté, aucun score ni leçon sportive inventée, verdict « Sans prédiction » cohérent dans le JSON.
