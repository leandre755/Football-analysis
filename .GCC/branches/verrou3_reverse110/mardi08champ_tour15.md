# Verrou 3 — tour 15 — reverse-analyses mardi 08/12/2026 (championnats)

Relecteur neuf, non-auteur. Fiches relues : `01` à `14`, `16`, `18`, `19` (17 fiches). Oracles : dossiers `*_dossier_reverse.md` régénérés, données brutes `data_resultats/*.json` (situations des tirs buteurs, `goalDescription`, arrêts), fiches pré-match `mardi_2026_12_08_prematch_v3` en lecture seule, résumés `_resume_batch1.json` et `_resume_batch2.json`. Aucun dossier `_marche` lu.

## Verdict général
DÉFAUTS : 6 (0 bloquant, 6 non bloquants)

## Défauts bloquants
- Aucun.

## Défauts non bloquants
- [01_reverse_blackburn_vs_norwich.md] §6, Piste 13 rangée dans « Rien à juger » — la piste avait une annonce vérifiable en pré-match (« les buts de Norwich tombent plutôt en seconde période ») et les données sont présentes au dossier : elle aurait dû être jugée (réel : buts de Norwich à `5'` et `50'`, un par mi-temps) plutôt que déclarée « aucune annonce vérifiable ».
- [02_reverse_millwall_vs_sheffield_utd.md] §2 et Ligne 6 (`À affiner`) — `Mathis Servais` est cité comme entrant à la `66'` et buteur à la `73'` sans confronter le fait que la fiche pré-match le classait parmi les indisponibles de Millwall : la contradiction de feuille locale la plus nette reste tacite, alors que les cas `Tanganga`/`Peck`/`Bamford` sont, eux, traités.
- [06_reverse_wrexham_vs_charlton.md] §6, Piste 34 (`À affiner`) — la ligne ne traite que la répartition par période (`1re` MT partagée `1 - 1`) et laisse de côté le repère `MT / Fin` annoncé `V1 / V1`, faux à la pause (corners `1 - 1`, donc `X`) ; le verdict reste partiel.
- [07_reverse_birmingham_vs_watford.md] §6, Piste 21b (`À affiner`) — la ligne crédite « `Priske` marque comme annoncé à hauteur de ses occasions », alors que `Priske` ne figurait pas dans les listes de la Piste 21b pré-match (Birmingham haut : `Stansfield`, `Klarer`, `Cochrane` ; bas : `Millar`, `Neumann`, `Gray` ; Watford bas : `Bravo`, `Kyprianou`) : l'annonce citée vient de la ligne de prédiction, pas de cette piste.
- [08_reverse_west_ham_vs_middlesbrough.md] §6, Piste 21b (`Trompeur`) — le verdict ignore que `Lankshear`, annoncé « vers le haut » par la Piste 21b pré-match, a marqué à la `41'` ; la ligne ne retient que les têtes `Mavropanos`/`Souček` (`Souček` n'étant d'ailleurs pas dans la liste 21b) : verdict unilatéral là où la piste est partagée.
- [10_reverse_carrarese_vs_pisa.md] §4 (« Ce que la note aurait dû dire ») — « attaque surtout par la gauche (`Tramoni`/`Marras`) » : la fiche pré-match place `Tramoni` à gauche mais `Marras` à droite ; le duo cité pour le couloir gauche est faux pour `Marras`.

## Points vérifiés sans défaut
- Les 17 fiches confrontées à leurs dossiers : scores (pause, final, `MT / Fin`, `1re / 2e MT`), ordre domicile-extérieur, buts (minute, joueur, camp), cartons, remplacements et minutes des entrées/sorties citées en section 2 sont exacts (`01` à `14`, `16`, `18`, `19`), y compris les cas limites du dossier signalés honnêtement (carte des tirs ≠ total de buts attendus en `10` et `12`).
- Statistiques citées (xG et xG cadré, tirs, tirs cadrés, grosses occasions manquées, corners par mi-temps, possession, fautes, arrêts de gardien) toutes retrouvées aux dossiers ou aux données brutes ; les penaltys du lot (`04` min `88`, `11` min `45+1`) sont nommés avec « action non décrite, part non tranchée », aucun penalty manqué n'est passé sous silence, les rouges (`10` `Leone`, `16` `Ramadan`) sont nommés.
- Cohérence fiche ↔ JSON des lots : verdicts d'événement, notes B, scores annoncés/réels, `MT / Fin`, `1re / 2e MT` et listes `pistes_trompeuses` concordent pour les 17 matchs ; la fiche `18` (match reporté) ne contredit pas le JSON (`Sans prédiction`, réel `null`) et n'invente aucun score ni leçon sportive.
