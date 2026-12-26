# Reverse-analyse (`#05`) — Stoke City `1 - 2` Wrexham

- **Compétition et coup d'envoi** : Championship anglaise 2026/2027, `23e` journée, samedi `26/12/2026`, `15 h 00` UTC, stade de Stoke City. Arbitre annoncé par le pack du `25/12` : David Webb (non confirmé par les sources lues).
- **Fiche d'avant-match** : [`05_stoke_vs_wrexham.md`](../samedi_2026_12_26_prematch_v3/05_stoke_vs_wrexham.md), écrite le `25/12`, onze de Stoke non publié à l'écriture, Note B ramenée de `7,8` à `7,5 / 10` par la mise à jour du pack Gemini du `25/12` (section 7). Aucune reprise `H-1` datée : la section `## 6` est restée à « inconnu ». Prédiction en **observation** (Note A sous `5`).
- **Sources du match** (lues le `26/12/2026` entre `17 h 30` et `18 h 10` UTC, date vérifiée) : scoremondo (score final et de la pause, buteurs, passeurs, minutes, cartons, remplacements, tirs, tirs cadrés, corners) ; VAVEL (onzes et systèmes, statistiques **arrêtées à la `42e`**, dernière mise à jour lue) ; soccerstats.com (score final).
- **Données manquantes** : possession et fautes du match entier (seulement à la `42e`) ; grosses occasions et arrêts du match entier ; buts attendus ; récit des buts au-delà du passeur ; découpage par mi-temps des tirs. Wrexham est présenté en `3-4-2-1` par VAVEL avec cinq défenseurs listés : disposition **non tranchée**. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Pour compléter en local : `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx stoke_wrexham_26_12.xlsx --out-md stoke_wrexham_26_12.md`.
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `0 - 2` | Raté |
| Score final | `1 - 0` (central), variantes `0 - 0`, `1 - 1` | `1 - 2` | Raté |
| Fourchettes | Stoke `0` à `2`, Wrexham `0` à `1`, total `0` à `3` | Stoke `1`, Wrexham `2`, total `3` | **Hors fourchette** (Wrexham au-dessus de son plafond) |
| `MT / Fin` | `X / V1` | `V2 / V2` | Raté |
| `1re MT / 2e MT` séparées | `X / V1` (`0 - 0` puis `1 - 0`) | `V2 / V1` (`0 - 2` puis `1 - 0`) | Raté sur la `1re` période, juste sur la `2e` (`1 - 0`, score exact de la période) |
| **Prédiction principale : Stoke ne perd pas** | Note B `7,5 / 10`, Note A `4,5 / 10` (observation) | défaite `1 - 2` | **ÉCHEC** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (scoremondo, minutes et passeurs) :
  - `36'` Nathan Broadhead pour Wrexham (`0 - 1`), passe de Jacques Ekomié. Jeu courant selon les sources lues ; construction au-delà du passeur **non décrite**.
  - `42'` Jacques Ekomié pour Wrexham (`0 - 2`), passe de George Dobson, frappe décrite comme « clinique » par VAVEL. Construction au-delà du passeur **non décrite**.
  - `59'` Million Manhoef pour Stoke (`1 - 2`), passe de Luca Bombino. Construction **non décrite**.
- **Occasions (Stoke à domicile - Wrexham à l'extérieur)** : match entier (scoremondo) : tirs `21 - 10`, avantage Stoke ; tirs cadrés `6 - 4`, avantage Stoke ; corners `7 - 1`, avantage Stoke ; « attaques dangereuses » `78 - 19`, avantage Stoke. À la `42e` (VAVEL) : possession `64 % - 36 %`, avantage Stoke ; tirs `5 - 7`, avantage Wrexham ; tirs cadrés `3 - 3` ; grosses occasions `2 - 3`, avantage Wrexham ; passes `344 - 193` (`91 %` contre `84 %`), avantage Stoke. Donc, après la `42e` : tirs `16 - 3`, tirs cadrés `3 - 1`, avantage Stoke (déduit : total du match moins les chiffres de la `42e` ; la `42e` se situe juste avant le deuxième but de Wrexham selon VAVEL, ce but cadré étant peut-être compté d'un côté ou de l'autre de la borne : **à recouper**). Buts attendus : absents.
- **Discipline** (scoremondo) : cartons jaunes `1 - 1` (Stoke : Gallagher `90+1e` ; Wrexham : Doyle `90+1e`) ; `0` rouge. Fautes du match entier : absentes (à la `42e` : `1 - 4`).

## 2. Composition et lecture d'entraîneur

- **Stoke (Mark Robins selon le pack ; `3-4-3`, VAVEL)** : Johansson (gardien, titulaire, tout le match) ; Wilmot, Lawal, Graham (titulaires, tout le match) ; Ben Johnson (titulaire sorti à la `80e`) ; McGlynn, Galbraith (titulaires, tout le match) ; Bombino (titulaire sorti à la `70e`, passeur) ; Manhoef (titulaire, tout le match, buteur) ; Hirst (titulaire sorti à la `80e`) ; Devenny (titulaire, tout le match). Entrants : Gallagher (entrant à la `70e` pour Bombino, averti), Bozeník (entrant à la `80e` pour Ben Johnson), Tchamadeu (entrant à la `80e` pour Hirst).
- **Joueurs de Stoke annoncés au pré-match** : onze non publié (`null`). `Wilmot`, dont la présence en charnière était la première condition de la section `## 6` : **titulaire, tout le match** ; buteurs cités `Hirst` (titulaire sorti à la `80e`), `McGlynn` et `Galbraith` (titulaires, tout le match) ; `Soumaré`, `Cissé`, `Ampah` (absents annoncés) : absents des deux listes ; `Bocat` (statut inconnu) : absent des deux listes. Système : `3-4-3`, celui que le pack donnait pour « la majeure partie de la saison ».
- **Wrexham (Phil Parkinson, `3-4-2-1` selon VAVEL)** : Patterson (gardien, titulaire, tout le match) ; Kaboré (titulaire, tout le match) ; Cleworth (titulaire sorti à la `45e`) ; Worrall, Doyle (titulaires, tout le match ; Doyle averti) ; Ekomié (titulaire, tout le match, buteur et passeur) ; Dobson (titulaire sorti à la `83e`, passeur) ; Whiteman, Thomason (titulaires, tout le match) ; Broadhead (titulaire sorti à la `75e`, buteur) ; Moore (titulaire, tout le match). Entrants : Hyam (entrant à la `45e` pour Cleworth), O'Brien (entrant à la `75e` pour Broadhead), Matty James (entrant à la `83e` pour Dobson).
- **Joueurs de Wrexham annoncés au pré-match** : `Moore`, dont la présence était la deuxième condition de la section `## 6` : **titulaire, tout le match** ; `O'Hare`, `Windass`, `Revan`, `Sam Smith` (absents annoncés) : absents des deux listes ; `Vyner`, `Rathbone`, `Sheaf` (touchés ou incertains) : absents des deux listes. `Broadhead` et `Ekomié`, qui ont fait les deux buts, n'étaient pas nommés par la fiche.
- **Lecture d'entraîneur (`Piste 35`)** : la fiche annonçait pour Parkinson « dehors, il se replie » et un jeu direct vers `Moore` ; Wrexham a bien laissé le ballon à Stoke (`36 %` à la `42e`) et a marqué deux fois en six minutes, sans que les sources lues disent si c'est sur un ballon long, une transition ou une erreur. Parkinson change sa défense à la pause (Hyam pour Cleworth, raison non donnée). Pour Stoke, la fiche ne pouvait pas « penser comme lui » (entraîneur non vérifié avant le pack).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Stoke a le ballon, Wrexham attend** : `64 %` de possession pour Stoke à la `42e`, mais Wrexham tire plus (`7 - 5`) et a plus de grosses occasions (`3 - 2`) à ce moment.
2. **Wrexham marque deux fois en six minutes** : Broadhead à la `36e` (passe d'Ekomié), Ekomié à la `42e` (passe de Dobson). `0 - 2` à la pause.
3. **Stoke assiège après la pause** : Manhoef réduit l'écart à la `59e` ; Stoke finit à `21` tirs et `7` corners contre `10` et `1`, mais ne marque pas une deuxième fois.

### 3.2 Ce qui a tenu

- **Wrexham se replie** (`Piste 16`, volet « Wrexham dehors se replie ») : il laisse le ballon à Stoke, comme annoncé.
- **La `2e` période `1 - 0`** : la fiche annonçait `1 - 0` pour Stoke après la pause ; c'est le score exact de la `2e` période, mais sur un `0 - 2` à la pause qui change le sens du match.
- **Wilmot et Moore présents** : les deux conditions de la section `## 6` sont réalisées ; la fiche ne prévoyait de réanalyser dans aucun des deux cas.

### 3.3 Pourquoi `1 - 2` au lieu de `1 - 0`

- **La fiche décrivait un Stoke qui gagne sans le ballon, et Wrexham le lui a donné** : « peu de ballon (`46,5 %`), bloc solide, victoires étroites chez lui. Il gagne par la défense plus que par le volume. » Ce soir Stoke avait `64 %` du ballon à la `42e`. Parmi les victoires `1 - 0` citées (Norwich, QPR, West Brom), la fiche décrit celle contre West Brom comme « une victoire de défense contre une équipe qui a le ballon » ; pour Norwich et QPR, la possession n'est pas vérifiée match par match. Wrexham, en se repliant, a retourné la situation : c'est Stoke qui devait attaquer un bloc. La fiche contenait le contre-exemple : « M-3 : Lincoln `2 - 0` Stoke (défaite contre un bloc bas) », et elle annonçait elle-même le bloc bas de Wrexham (`Piste 16`). Les deux faits étaient écrits et ne se sont pas rejoints. C'est la Cause n°21 (« la fiche savait ») et la Cause n°19 (une série de victoires `1 - 0` prolongée sans écrire sa condition : Stoke qui défend sans le ballon).
- **Les buts de Wrexham** : *création*, à la `42e` : `7` tirs, `3` cadrés, `3` grosses occasions, pour `36 %` de possession. *Conversion* : `2` buts, par Broadhead et Ekomié, deux joueurs que la fiche n'avait pas nommés ; elle ne regardait que `Moore` et les balles arrêtées. La fourchette de Wrexham (`0` à `1`) s'appuyait sur `8` buts en `11` déplacements et sur l'absence d'`O'Hare` et `Windass` ; elle ne disait pas qui marquait à leur place (Wrexham avait pourtant gagné trois fois chez lui sans eux, selon la fiche).
- **Stoke ne revient qu'à `1 - 2`** : *création*, sur le match entier : `21` tirs, `6` cadrés, `7` corners ; après la `42e` (déduit) : `16` tirs pour `3` cadrés. *Conversion* : `1` but. Beaucoup de tirs non cadrés contre un bloc qui mène (`13` des `16` tirs après la `42e`, déduit) ; le nombre de grosses occasions après la `42e` n'est pas donné, donc la qualité des situations n'est pas mesurée. Volume sans finition (Cause n°3). Arrêts de Patterson sur le match entier : non donnés (à la `42e` : `2`).
- **Ce que la Note B ne disait pas** : la cause « la défense de Stoke a tenu chez lui contre le milieu et le haut du tableau » est une série de résultats ; le moteur (Stoke défend bas, puis frappe) dépend de l'adversaire qui a le ballon. Hypothèse non vérifiée : un visiteur qui se replie retire ce moteur (la construction des buts de Wrexham n'est pas décrite par les sources lues).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible dans la fiche** (`vu_dans_fiche` : **oui**) : « M-3 : Lincoln `2 - 0` Stoke (défaite contre un bloc bas) » et « Piste 16 (bloc bas) : allumée côté Wrexham dehors ». Ensemble, ces deux phrases annonçaient le profil de match qui a battu Stoke.
- **Lisible à l'`H-1`** : `Broadhead` et `Ekomié` titulaires, qui ont fait les deux buts ; la section `## 6` ne portait que sur `Wilmot` et `Moore`.
- **Part de hasard** : deux buts en six minutes avant la pause, et une conversion faible de Stoke après la pause ; elle n'explique pas le renversement de la possession, qui était lisible.

## 4. Ce que la note aurait dû dire

- **Note B `7,5 / 10` sur « Stoke ne perd pas »** : échec. Un seul match ne calibre pas une note (`05` §1.5), mais l'angle mort était visible avant le coup d'envoi : la note aurait dû retirer la confiance que donnait la série de victoires `1 - 0`, puisque la fiche annonçait elle-même un visiteur en bloc bas et une défaite de Stoke contre un bloc bas ; que ce profil retire le moteur de ces victoires reste une hypothèse à vérifier (`Piste 38`, construction des buts de Wrexham non décrite). La mise en observation (Note A sous `5`, règle du `15/12`) était juste : la fiche disait le match peu lisible.
- **Note A `4,5 / 10`** : juste ; aucun des trois scores écrits n'est tombé.

## 5. Leçon

Une équipe qui gagne sans le ballon (bloc, transitions, victoires `1 - 0`) ne garde peut-être pas ce rendement contre un visiteur qui refuse le ballon, puisqu'on lui donne alors le rôle qu'elle joue d'habitude le moins (hypothèse à vérifier, `Piste 38`). Avant de prolonger ses victoires à domicile, il faut regarder qui avait le ballon dans ces matchs et dans ses défaites contre des blocs bas, et le croiser avec le plan annoncé du visiteur.

## 6. Critères et pistes, un par un

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |
| Ligne 1 (domicile contre extérieur) | Trompeur | « Allumé pour Stoke en défense » : Stoke encaisse deux buts en première période chez lui. La solidité était « constatée, pas expliquée », et elle ne tenait pas dans le profil de match du jour. |
| Ligne 2 (forme récente) | Rien à juger | Sans effet prévu : constat de forme sans annonce sur le match. |
| Ligne 3 (cloisonnement) | Rien à juger | Uniquement des matchs de championnat, sans effet prévu. |
| Ligne 4 (pondération selon l'adversaire) | Trompeur | Les victoires `1 - 0` contre Norwich, QPR et West Brom ont servi de référence ; seule celle contre West Brom est décrite par la fiche comme obtenue sans le ballon (possession des deux autres non vérifiée), contre un visiteur au profil inverse de Wrexham replié. |
| Ligne 5 (scores trompeurs) | Rien à juger | Non mesurable : arrêts de Patterson sur le match entier absents des sources lues. |
| Ligne 6 (feuille de match) | Trompeur | « Sans `O'Hare` ni `Windass`, sa création dehors repose sur `Moore` et les balles arrêtées » : les deux buts viennent de Broadhead et Ekomié, ni de `Moore` ni d'une balle arrêtée décrite ; le premier en jeu courant selon les sources lues, l'origine du second non décrite (non tranchée). |
| Ligne 7 (corners) | Rien à juger | Pas de prédiction corners ; `7 - 1`. |
| Piste 16 (bloc bas) | Trompeur | Annonce « match fermé, peu de buts » : Wrexham s'est bien replié, mais le match a eu `3` buts et `31` tirs ; le match n'a pas été fermé ; hypothèse non vérifiée (construction des buts de Wrexham non décrite) : l'équipe qui recevait gagne d'habitude sans le ballon. |
| Piste 12 (efficacité) | Rien à juger | Non mesurable : arrêts de Patterson sur le match entier absents des sources lues. |
| Piste 35 (lecture d'entraîneur) | Juste | Volet Wrexham, le seul annoncé de façon vérifiable : Parkinson se replie dehors comme annoncé. Volet Stoke : lecture impossible au pré-match (entraîneur non vérifié). |

- **Rien à juger** : `Piste 5` (sans effet prévu au pré-match) ; `Piste 7` (sans effet prévu au pré-match).

[modèle non exposé — Claude Code (Claude Duet)]
