# Reverse-analyse (`#03`) — Queens Park Rangers `1 - 1` Bristol City

- **Compétition et coup d'envoi** : Championship anglaise 2026/2027, `23e` journée, samedi `26/12/2026`, `15 h 00` UTC, Loftus Road. Arbitre : non donné par les sources lues.
- **Fiche d'avant-match** : [`03_qpr_vs_bristol_city.md`](../samedi_2026_12_26_prematch_v3/03_qpr_vs_bristol_city.md), écrite le `25/12`, onze de QPR non publié à l'écriture, avec la mise à jour du pack Gemini du `25/12` (section 7). Aucune reprise `H-1` datée : la section `## 6` est restée à « inconnu ». Prédiction en **observation** (Note A sous `5`).
- **Sources du match** (lues le `26/12/2026` entre `17 h 30` et `18 h 10` UTC, date vérifiée) : West London Sport (déroulé, occasions, action de chaque but, entraîneurs, remplaçants restés sur le banc) ; VAVEL (onzes, systèmes, buteurs, cartons, remplacements, statistiques de fin de match) ; soccerstats.com (score).
- **Données manquantes et conflits** : buts attendus ; découpage par mi-temps ; arbitre. Conflits : le passeur du but de QPR (Richard Kone chez VAVEL, Glen Kamara chez West London Sport) ; Luke McNally titulaire dans le onze de Bristol City chez VAVEL alors que la fiche et le pack du `25/12` le donnaient absent (statut **non tranché**, VAVEL n'étant pas recoupé) ; Bristol City en `4-2-3-1` ou en `4-4-2` selon la partie de la page VAVEL. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Pour compléter en local : `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx qpr_bristol_26_12.xlsx --out-md qpr_bristol_26_12.md`.
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `0 - 0` | **Exact** |
| Score final | `1 - 0` (central), variantes `0 - 0`, `1 - 1` | `1 - 1` | Raté sur le central, variante nommée |
| Fourchettes | QPR `0` à `3`, Bristol `0` à `1`, total `0` à `3` | QPR `1`, Bristol `1`, total `2` | Dans la fourchette |
| Trois scores probables | `1 - 0`, `1 - 1`, `2 - 0` | `1 - 1` | Deuxième des trois |
| `MT / Fin` | `X / V1` | `X / X` | Raté |
| `1re MT / 2e MT` séparées | `X / V1` (`0 - 0` puis `1 - 0`) | `X / X` (`0 - 0` puis `1 - 1`) | Raté sur la `2e` période |
| **Prédiction principale : QPR ne perd pas** | Note B `7,6 / 10`, Note A `4,5 / 10` (observation) | nul `1 - 1` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** :
  - `86'` Isak Alemayehu pour QPR (`1 - 0`), entré à la `76e`, `20` ans, premier but senior : ballon remis en retrait depuis la droite, frappe basse du gauche que Collins touche sans la retenir (West London Sport). Jeu courant. Passeur : Glen Kamara selon West London Sport, Richard Kone selon VAVEL (**non tranché**).
  - `90+2'` Sam Greenwood pour Bristol City (`1 - 1`), entré à la `67e` : Pierce Charles repousse une frappe de Sam Bell (entré à la `89e`), Greenwood reprend dans la mêlée (West London Sport). Jeu courant, second ballon dans la surface.
- **Occasions (QPR à domicile - Bristol City à l'extérieur, match entier, VAVEL)** : possession `51 % - 49 %`, équilibre ; tirs `13 - 21`, avantage Bristol City ; tirs cadrés `3 - 7`, avantage Bristol City ; grosses occasions `4 - 2`, avantage QPR ; arrêts `5 - 2`, avantage QPR (Charles `5`, Collins `2`) ; passes `450 - 436`, avantage QPR. Buts attendus : absents. Occasions décrites (West London Sport) : côté Bristol, Charles détourne un centre mal frappé de Wallace, but de Knight refusé pour hors-jeu, frappe de Horvat arrêtée ; côté QPR, volée de Smyth arrêtée par les jambes de Collins, coup franc de Chair juste à côté avant la pause, frappes de Madsen et Vale au-dessus, but de Kamara refusé pour hors-jeu, poteau de Dembélé dans une mêlée.
- **Corners et discipline (QPR - Bristol City)** : corners `11 - 10`, avantage QPR ; fautes `12 - 4`, QPR en commet trois fois plus ; cartons jaunes `1 - 1` (Kamara `70e` ; Knight `66e`) ; `0` rouge ; hors-jeu `2 - 2`, égalité.

## 2. Composition et lecture d'entraîneur

- **QPR (Julien Stéphan, `4-4-2` selon VAVEL)** : Charles (gardien, titulaire, tout le match) ; Adamson, Morrison, Edwards (titulaires, tout le match) ; Lamptey (titulaire sorti à la `81e`) ; Vale (titulaire sorti à la `63e`) ; Madsen (titulaire, tout le match) ; Kamara (titulaire, tout le match, averti) ; Smyth (titulaire sorti à la `63e`) ; Burrell (titulaire sorti à la `76e`) ; Chair (titulaire sorti à la `76e`). Entrants : Dembélé et Saito (entrants à la `63e` pour Smyth et Vale), Kone (entrant à la `76e` pour Burrell), Alemayehu (entrant à la `76e` pour Chair, buteur), Kemper (entrant à la `81e` pour Lamptey). Banc sans entrer (West London Sport) : Ward, Adjetey-Brew, Varane, Kolli.
- **Joueurs de QPR annoncés au pré-match** : le onze n'était pas publié (`null`). `Kone` et `Chair`, finisseurs dont la présence était la troisième condition de la section `## 6` : `Chair` **titulaire sorti à la `76e`**, `Kone` **entrant à la `76e`** pour Burrell ; `Burrell` (cité à `3` buts) : titulaire sorti à la `76e` ; `Poku`, `Cirkin`, `Dunne`, `Clarke-Salter`, `Mbengue`, `Lloyd` (absents annoncés) : absents des deux listes.
- **Bristol City (Louis Carey, intérim ; `4-2-3-1` ou `4-4-2` selon VAVEL)** : Collins (gardien, titulaire, tout le match) ; Tanner, Eile, McNally (statut non recoupé), Naif Eissat (titulaires, tout le match selon VAVEL) ; Horvat (titulaire sorti à la `67e`) ; Yah (titulaire sorti à la `73e`) ; Williams (titulaire, tout le match) ; Wallace (titulaire sorti à la `67e`) ; Ballard (titulaire sorti à la `73e`) ; Knight (titulaire sorti à la `89e`, averti, but refusé). Entrants : Greenwood et Hirakawa (entrants à la `67e` pour Horvat et Wallace), Adebayo (entrant à la `73e` pour Ballard), Randell (entrant à la `73e` pour Yah), Bell (entrant à la `89e` pour Knight). Banc sans entrer (West London Sport) : Tickle, Dickie, Atkinson, Cardines.
- **Joueurs de Bristol City annoncés au pré-match** : `Twine`, dont l'absence était la deuxième condition de la section `## 6` : **absent des deux listes** ; `Ballard`, seul buteur restant cité : **titulaire sorti à la `73e`** ; `McNally`, donné absent : titulaire selon VAVEL seulement (**non tranché**) ; `Pring`, `Tolaj` : absents des deux listes. Entraîneur : Louis Carey toujours en intérim (West London Sport parle d'une équipe « sans entraîneur ») : la première condition de la section `## 6` est réalisée, pas de nouvel entraîneur.
- **Lecture d'entraîneur (`Piste 35`)** : la fiche annonçait que Stéphan « attaquera d'entrée » et que Carey, intérimaire sans projet, alignerait « un bloc prudent pour limiter la casse ». Bristol City n'a pas joué en bloc prudent : il a eu la moitié du ballon (`49 %`), tiré `21` fois et domine par moments la première période selon West London Sport. Stéphan fait un double changement offensif à la `63e`, puis deux entrées offensives à la `76e` ; le but vient d'un de ces entrants.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Bristol City prend le dessus par moments en première période** : centre de Wallace détourné par Charles, but de Knight refusé pour hors-jeu, frappe de Horvat arrêtée. QPR répond par une volée de Smyth et un coup franc de Chair. `0 - 0` à la pause.
2. **Après la pause, QPR peine à prendre le contrôle** et Bristol City continue de menacer (West London Sport).
3. **Les changements décident** : QPR fait entrer quatre attaquants ou milieux offensifs entre la `63e` et la `76e` ; Alemayehu marque à la `86e`.
4. **Bristol City égalise dans le temps additionnel** sur un second ballon, par deux joueurs entrés (Bell, Greenwood).

### 3.2 Ce qui a tenu

- **QPR ne perd pas** : l'événement passe, sur un but encaissé à la `90+2e`. *Pourquoi il a passé* : QPR n'a pas perdu parce qu'il a marqué une fois à la `86e`, et Bristol City n'a pas converti ses `7` tirs cadrés avant le temps additionnel (Charles `5` arrêts). Ce n'est pas le mécanisme écrit (Bristol City sans moyens offensifs) qui l'a fait passer : Bristol City a tiré plus que QPR.
- **La pause `0 - 0`** (Verrou 2, `Piste 16`) : exacte. La fiche annonçait que QPR peinerait à casser le bloc en première période sans `Poku` ; QPR n'a pas marqué avant la pause, mais Bristol City n'était pas un bloc bas : le `0 - 0` vient d'abord du but de Knight refusé pour hors-jeu et des arrêts des deux gardiens (Charles sur Wallace et Horvat, Collins sur Smyth). Exact pour une part par des faits non lus.
- **Le but de QPR vient après la pause, par ses entrants** (scénario : « les entrées offensives de QPR donnent le but le plus probable ») : c'est ce qui s'est passé, à la `86e`, par Alemayehu entré à la `76e`.
- **La fourchette de Bristol City (`0` à `1`)** : un but.

### 3.3 Pourquoi `1 - 1` au lieu de `1 - 0`

- **Bristol City n'était pas l'équipe sans initiative annoncée** (`Piste 17`, `Piste 16`, `Ligne 6`) : la fiche le voyait « regroupé », « avec très peu de moyens de gagner », créant « presque rien sauf sur balle arrêtée ». *Création* : `21` tirs, `7` cadrés, `10` corners, un but refusé, sur le match entier. *Conversion* : `1` but, au second ballon à la `90+2e`, après `5` arrêts de Charles. La crise réelle (`5` défaites, intérim, échec du recrutement d'un entraîneur) n'a pas produit le repli annoncé. La fiche appuyait ce repli sur les `4` derniers déplacements (`0,55`, `0,37`, `1,17`, `0,59` but attendu selon le pack) : la fiche ne dit pas chez qui exactement ; parmi ses derniers déplacements lus figurent West Brom (`3e`), West Ham (`8e`), Derby (`21e`) et, selon le pack, Middlesbrough (`1er`). Trois de ces adversaires sont du haut du tableau ; le partage du ballon dans ces matchs n'est pas relevé (non vérifié). QPR (`11e`, `51 %` de possession ce soir) n'avait pas le profil des trois du haut. Un chiffre prolongé sans écrire contre qui il avait été obtenu (Cause n°10 et Cause n°16).
- **La défense de QPR, recomposée** (`Piste 1`) : la fiche annonçait que Bristol City pourrait marquer « sur balle arrêtée ou erreur de relance ». Le but vient d'un second ballon après un arrêt de Charles, dans une mêlée ; ni corner ni erreur de relance décrits : volet annoncé **partiellement** vu.
- **Le dernier quart d'heure** : le but arrive après deux changements de Bristol City à la `67e` et deux à la `73e` (Greenwood, Hirakawa, Adebayo, Randell), puis Bell à la `89e`. La fiche ne disait rien du banc de Bristol City. Le score réel était écrit comme variante (`1 - 1`, si le bloc tient) mais pas sa cause (la fiche ne voyait pas Bristol City créer) ; le score est dans la fourchette et la prédiction a passé, donc la colonne `vu_dans_fiche` ne s'applique pas (`05` §1.5).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la pause sans but, le but tardif de QPR par ses entrants.
- **Lisible mais mal lu** : les chiffres de création de Bristol City dehors venaient en majorité de déplacements chez des équipes du haut (West Brom, West Ham, Middlesbrough, plus Derby `21e`) ; QPR (`11e`) n'est pas de ce profil.
- **Part de hasard** : deux buts refusés pour hors-jeu (un de chaque côté), le poteau de Dembélé, le second ballon de la `90+2e`.

## 4. Ce que la note aurait dû dire

- **Note B `7,6 / 10` sur « QPR ne perd pas »** : réussite, compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). Mais l'événement a passé contre le mécanisme écrit : la cause du jour « Bristol City a très peu de moyens de gagner » ne s'est pas vue. La Note A sous `5` et la mise en observation (règle du `15/12`) étaient justes : le match était peu lisible.
- **Note A `4,5 / 10`** : juste. Le vainqueur n'est pas venu ; le score central `1 - 0` a été rattrapé dans le temps additionnel.

## 5. Leçon

Une équipe en crise sous intérim ne se replie pas forcément : ses chiffres de création récents dépendent des adversaires qui les ont produits. Avant d'écrire « ne crée presque rien », il faut vérifier contre qui ont été obtenus les derniers déplacements muets (ici trois équipes du haut et Derby ; partage du ballon non relevé) et si l'adversaire du jour a ce profil.

## 6. Critères et pistes, un par un

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |
| Ligne 1 (domicile contre extérieur) | À affiner | QPR ne perd pas chez lui, mais Bristol City, « muet lors de ses `3` derniers déplacements », marque et tire plus que QPR. |
| Ligne 2 (forme récente) | Rien à juger | Sans effet prévu : constat de forme sans annonce sur le match. |
| Ligne 3 (cloisonnement) | Rien à juger | Uniquement des matchs de championnat, sans effet prévu. |
| Ligne 4 (pondération selon l'adversaire) | À affiner | La fiche écrivait que la possession de QPR bute contre les équipes regroupées et que les nuls viennent de là ; nul `1 - 1`, mais Bristol City n'était pas regroupé : le résultat est venu, pas son mécanisme. |
| Ligne 5 (scores trompeurs) | Rien à juger | Non mesurable : buts attendus du match absents des sources lues. |
| Ligne 6 (feuille de match) | À affiner | Twine absent comme annoncé ; mais Bristol City crée sans lui (`21` tirs) et marque par un entrant. |
| Ligne 7 (corners) | Rien à juger | Pas de prédiction corners ; `11 - 10`. |
| Piste 7 (nouvel entraîneur) | Rien à juger | Condition jamais réalisée : pas de nouvel entraîneur nommé avant le match. |
| Piste 17 (contrecoup moral) | Trompeur | Annonce « peu d'initiative offensive » chez Bristol City : `21` tirs, `7` cadrés, un but refusé, un but. |
| Piste 1 (défense recomposée) | À affiner | Annonce « Bristol peut marquer sur balle arrêtée ou erreur de relance » : il marque, sur un second ballon après un arrêt. |
| Piste 16 (bloc bas) | Trompeur | Annonce d'un Bristol City regroupé : possession `49 %`, `21` tirs. |
| Piste 35 (lecture d'entraîneur) | À affiner | Stéphan attaque et ses entrants marquent ; Carey n'a pas aligné le bloc prudent annoncé. |


[modèle non exposé — Claude Code (Claude Duet)]
