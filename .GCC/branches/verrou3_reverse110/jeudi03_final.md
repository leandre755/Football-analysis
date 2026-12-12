# Verrou 3 — relecture finale — campagne du jeudi 03/12/2026

## Verdict général
DÉFAUTS : 2

## Défauts bloquants
- [SYNTHESE_REVERSE_ANALYSE_JEUDI_03_12.md] §3, ligne 46 (tableau « Causes », ligne Cause n°1) — la synthèse conclut que « le `0 - 0` MT central était un score isolé, pas une issue majoritaire », alors que le `4/6` cité est précisément une majorité de `0 - 0` à la pause — preuve : fiche pré-match `01_tottenham_hotspur_vs_fulham.md`, Ligne 1 : Fulham dehors en `1re` MT `1 - 4 - 1` (`1 : 1` aux buts, « `4/6` soit `67 %` de `0 - 0` à la pause ») ; fiche reverse `01`, §3.3 : la Cause n°1 y est lue comme « le `4/6` de `0 - 0` coexiste avec un bilan `1 : 1` aux buts, donc un but marqué ou encaissé dans les deux autres déplacements », sans jamais nier que le `0 - 0` fût l'issue majoritaire de cette distribution.
- [SYNTHESE_REVERSE_ANALYSE_JEUDI_03_12.md] §4, ligne 54 (première puce, fiche `01`) — la synthèse affirme que « le seul but de jeu ouvert du soir tombe côté visiteur », ce qui classe le but de Muniz (`21e`) en but de jeu ouvert et, par exclusion, le but égalisateur de Bergvall (`60e`) hors du jeu ouvert — preuve : le dossier `01_tottenham_hotspur_vs_fulham_dossier_reverse.md` (§ Buts) ne donne pour chaque but que minute, joueur et camp (`21` Muniz, `60` Bergvall), aucune situation ni type d'action ; la fiche reverse `01` (§5 et §6, Pistes 21b et 11) dit au contraire que l'attribution du but de Muniz à une grosse occasion convertie « n'est pas établie » par l'oracle et ne classe ni l'un ni l'autre but en jeu ouvert ou arrêté.

## Défauts non bloquants
- Aucun relevé.

## Points vérifiés sans défaut
- Les quatre fiches concordent avec leurs dossiers sur les scores de pause et finaux, `MT / Fin`, `1re MT / 2e MT`, minutes et camps des buts, xG, tirs et cadrés, grosses occasions, possession, touches dans la surface, corners, cartons, fautes et minutes des remplacements cités ; la section 2 confronte bien les onzes réels aux annonces pré-match (retournements `Maddison`/`Bergvall` fiche `01`, absents annoncés retrouvés fiche `03`, gardien `Bounou` titulaire fiche `04`).
- Le résumé `_resume_batch1.json` et l'agrégat concordent avec les fiches : verdicts Réussite / Échec / Sans prédiction / Réussite, scores annoncés et réels, Notes B `7,5` / `6,5` / `5,0` / `7,5`, causes recomptées par match et pistes trompeuses recomptées en section 6 (`Piste 29` ×2, `Piste 19` ×1, `Piste 14` ×1) ; calibration par palier conforme à l'agrégat (`6.0-6.5` : `0/1`, `7.0-7.5` : `2/2`), totaux `8` buts annoncés contre `9` réels, erreur moyenne `1,25`.
- Forme : structure en `6` sections complète dans les quatre fiches, liens vers les fiches pré-match justes, signature modèle/harnais présente en bas des quatre fiches et de la synthèse, aucune valeur de cote ni conseil de pari ; création et conversion sont distinguées (notamment fiche `04` : `2` grosses occasions converties sur `5`, plus le but hors compteur de Martinelli à la `39e`).
