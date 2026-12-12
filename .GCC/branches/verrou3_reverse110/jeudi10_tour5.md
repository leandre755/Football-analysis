# Verrou 3 — tour 5 — reverse-analyse jeudi 10/12/2026

## Verdict général
AUCUN DÉFAUT

## Défauts bloquants
Aucun.

## Défauts non bloquants
Aucun.

## Points vérifiés sans défaut
- Les `8` fiches ont été confrontées ligne à ligne à leur dossier oracle et au brut lié (`goalDescription`, situation de chaque tir buteur, événement `MissedPenalty` du `02` à la `90+6e`, penalty converti du `06` à la `49e`) : scores de pause et finaux, minutes et buteurs, tirs, tirs cadrés, buts attendus par mi-temps, grosses occasions, corners, cartons, fautes, compositions, bancs et minutes des remplacements concordent partout, y compris l'ordre domicile-extérieur.
- Les buts sur coups de pied arrêtés sont lus à leur situation du brut sans attribution au-delà de l'origine (`FromCorner` aux `01`, `08` ; `SetPiece` au `03` ; `ThrowInSetPiece` aux `04`, `05`, `07` avec les deux tirs de la `50e` au `07` ; `FreeKick` au `08`), les penaltys des `02` et `06` sont nommés et séparés de la création de jeu courant (retraits hors penalty recalculés sur le brut), et la création est écrite séparément de la conversion dans les `8` fiches.
- Les annonces des fiches pré-match relues en cas de doute (sections `0`, `2`, `4` et `TL;DR`) étayent les sections `2`, `4` et `6` : aucun verdict « Juste » sur une annonce non vue, aucune piste « sans effet prévu » hors du « Rien à juger », et le `evaluations/reverse_analyse_jeudi_2026_12_10/_resume_batch1.json` concorde avec les fiches et les dossiers sur les scores annoncés/réels, les verdicts d'événement et la fiche source des `8` matchs.
