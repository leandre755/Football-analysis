# Verrou 3 — tour 10 — reverse-analyses UEL/UECL du jeudi 10/12/2026 (16 fiches)

## Verdict général
DÉFAUTS : 3

## Défauts bloquants
Aucun.

## Défauts non bloquants
- [14_reverse_lech_poznan_vs_ferencvaros.md] §3.3 dernière puce (l. 51), §6 Piste 36 (l. 80), Pistes 25 et 35 (l. 84) — l'équipe en infériorité numérique est inversée : la fiche écrit « c'est Lech qui a géré la fin à dix contre onze », « c'est Lech qui, menant 2 - 1 à dix contre onze après la 64e » et « la gestion polonaise à dix », alors que l'exclu est un joueur de Ferencváros et que Lech évolue à onze contre dix. Preuve : dossier, `Cartons` : `64 E Nathan Zohoré (YellowRed)` et `Red cards 0 - 1` (Domicile - Extérieur) ; la fiche elle-même écrit correctement au §3.1 point 2 : « Ferencváros à dix ne revient pas ».
- [15_reverse_levski_sofia_vs_lillestrom.md] §3.3, 3e puce (l. 50) — incohérence arithmétique avec l'événement prédit : après le `1 - 1` de la 21e, l'événement « au plus 2 buts » n'admet plus aucun but, or la fiche écrit « il ne reste alors qu'à espérer un 2 - 0 en 2e MT », qui porterait le total à 4 buts. Preuve : dossier `Score à la pause : 1 - 1`, `Score final : 3 - 3` ; l'événement est « au plus 2 buts » (section 1 et résumé JSON du lot).
- [08_reverse_omonia_nicosia_vs_celtic.md] §4 (l. 60) — coquille : « surperformaiient » (trois i) pour « surperformaient ». Preuve : lecture de la ligne ; orthographe du mot.

## Points vérifiés sans défaut
- 16 fiches confrontées à leurs dossiers : scores de pause et finaux, `MT / Fin`, `1re / 2e MT`, buts (minute, joueur, camp, situation), statistiques (xG, tirs, cadrés, grosses occasions, possession, corners, cartons, fautes, ballons dans la surface), onze et remplacements : conformes.
- Penaltys : les manqués d'`Iglesias` (29e, 06) et de `Gabrielsen` (60e, 15) sont nommés et vérifiés dans les JSON bruts (`MissedPenalty`, tir `AttemptSaved`) ; les penaltys marqués (05, 06, 08) sont lus à part, sans être rangés dans le hasard.
- Résumés de lot : événements, verdicts, scores annoncés/réels, `MT / Fin`, mi-temps, Note B et pistes trompeuses cohérents avec les fiches et les dossiers ; aucun dossier `_marche` lu, aucune cote dans les fiches.
