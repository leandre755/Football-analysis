# Verrou 3 — tour 9 — UEL/UECL jeudi 10/12/2026 (16 fiches Ligue Europa)

## Verdict général
DÉFAUTS : 1 (0 bloquant, 1 non bloquant)

## Défauts bloquants
- Aucun.

## Défauts non bloquants
- [14_reverse_lech_poznan_vs_ferencvaros.md] §3.3, puce « Ferencváros a payé sa finition » — la fiche écrit « `6` cadrés avant la pause repoussés par `Lis` » alors que l'un de ces `6` cadrés est le but de `Joseph` (`37e`), que `Lis` concède : il a repoussé `5` tirs sur `6`, pas `6`. Preuve : dossier 14, `1re MT`, `Shots on target` `0 - 6`, `xG on target` `0 - 1,84`, but de `Joseph` (`37e`) listé au dossier ; la §6 Ligne 5 de la fiche écrit d'ailleurs correctement « `6` cadrés, `1` but concédé sur `1,84` attendu cadré ».

## Points vérifiés sans défaut
- Scores (pause, final, `MT / Fin`, `1re / 2e MT`), buts (minutes, joueurs, camps, y compris contre-son-camp), cartons, corners par mi-temps, tirs, tirs cadrés, buts attendus et attendus cadrés, grosses occasions, possession, fautes, remplacements et compositions : confrontés aux 16 dossiers et aux données brutes, tous concordent, ordre domicile-extérieur compris ; les totaux par mi-temps additionnent exactement les totaux du match.
- Origines des buts et faits de jeu : chaque situation annoncée (corner, coup de pied arrêté, touche jouée, penalty) correspond au tir brut correspondant (`FromCorner`, `SetPiece`, `ThrowInSetPiece`, `Penalty`) ; les penaltys manqués de `Borja Iglesias` (06, `29e`) et `Ruben Gabrielsen` (15, `60e`) sont nommés et lus comme « non tranchés » au-delà de l'origine ; les buts de `Szmyt` (05), `Paixão` (06) et `Høgh` (08) sont bien traités comme penaltys.
- Résumés JSON de lot (`_resume_batch_uel1.json`, `_resume_batch_uel2.json`) : verdicts d'événement, scores annoncés/réels, notes B et fichiers sources correspondent aux fiches et aux dossiers. Les 16 fiches ont leurs 6 sections, le lien pré-match juste, la signature modèle/harnais, zéro cote ou contenu de marché.
