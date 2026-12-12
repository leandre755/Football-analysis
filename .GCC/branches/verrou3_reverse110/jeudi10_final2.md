# Verrou 3 — tour final2 — jeudi 10/12/2026 domestique (reverse-analyse)

## Verdict général
DÉFAUTS : 4

## Défauts bloquants
- Aucun défaut bloquant.

## Défauts non bloquants
- [SYNTHESE_REVERSE_ANALYSE_JEUDI_10_12.md] §1, en-tête de campagne (ligne 3) — le match #01 est compté comme « `1` Championship » — preuve : dossier `01_leicester_vs_sheffield_wed_dossier_reverse.md` (ligne 16) « League One », brut `01_leicester_vs_sheffield_wed__5837307.json` (`league` = League One), fiche pré-match `01` (ligne 3) League One et fiche reverse `01` (ligne 3) League One.
- [SYNTHESE_REVERSE_ANALYSE_JEUDI_10_12.md] §4, tableau des causes (lignes 54-57) — tableau incomplet : seules les Causes n°19, 13, 3 et 2 sont listées, alors que l'agrégat et le JSON en comptent sept — preuve : `data_previsions/agregat_campagne.md` (lignes 28-34) Cause n°5 `2` matchs (`2` réussites / `0` échec), Cause n°1 `2` matchs (`2 / 0`), Cause n°9 `1` match (`1 / 0`) ; `_resume_batch1.json` causes `5` sur #03/#06, `1` sur #06/#08, `9` sur #05, absentes du tableau de synthèse.
- [SYNTHESE_REVERSE_ANALYSE_JEUDI_10_12.md] §4, paragraphe des pistes trompeuses (ligne 59) — la glose sur la Piste 34 (« le rythme des corners annoncé ne se réalise qu'en direction, rarement en volume par période ») contredit les verdicts « Trompeur » des fiches concernées — preuve : fiche `01` §6 Piste 34 annoncée `V1 / V1` et `V1 / V2`, réelle `3 - 3` (`X / X`) ; fiche `06` §6 Piste 34 annoncée `V2 / V2`, réelle `5 - 4` (`X / V1`) ; fiche `07` §6 Piste 34 annoncée `V1 / V1`, réelle `3 - 6` — dans ces cas la direction elle-même est égale ou inversée, pas réalisée.
- [SYNTHESE_REVERSE_ANALYSE_JEUDI_10_12.md] §4, ligne Cause n°3 (ligne 56) — l'exemple « Al Riyadh à `0 - 0` malgré le penalty manqué de la `90+6e` » ne nomme pas le tireur et laisse attribuer ce penalty à Al Riyadh — preuve : brut `02_abha_vs_al_riyadh__1000021486.json`, événement `MissedPenalty` `90 + 6` de `Keshim Al Qahtani` (`home: true`, donc Abha), tir `Penalty` `0,7884` `AttemptSaved` ; la synthèse elle-même nomme correctement « le penalty manqué d'Abha » en §5 (ligne 63).

## Points vérifiés sans défaut
- Les scores (pause, final, `MT / Fin`, `1re / 2e MT`), buts, minutes, corners, cartons, tirs, buts attendus, grosses occasions, possessions et remplacements cités en §1-§2 des 8 fiches concordent avec les dossiers et les bruts, y compris les penaltys (manqué d'Abha `90+6e`, converti de ZED `49e` avec `goalDescription` Penalty) et les buts sur coups de pied arrêtés nommés avec leur situation du brut et l'action « non tranchée » quand elle n'est pas décrite ; la symétrie §3.2/§3.3 et la séparation création/conversion sont tenues dans les 8 fiches.
- Le résumé JSON et l'agrégat concordent avec les fiches : événements `7` réussites / `1` échec, score final exact `0/8`, mi-temps exacte `1/8`, issue finale juste `5/8`, `MT / Fin` juste `2/8`, `1re / 2e MT` juste `2/8`, buts annoncés `15` contre `16` réels, erreur moyenne `1,38`, calibration `1/1` au palier `6.0-6.5` et `6/7` au palier `7.0-7.5` ; les verdicts par match de la synthèse (§3) concordent avec chaque fiche.
- Forme vérifiée : 6 sections complètes et non compressées dans les 8 fiches, liens vers les fiches pré-match justes, signature modèle/harnais présente en bas des 8 fiches et de la synthèse, zéro cote ou valeur de marché.
