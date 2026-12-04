# Analyse pré-match (01) — Sheffield United vs West Ham

- **Compétition** : Championship anglaise (`2e` division, `18` journées jouées). Contrôle d'éligibilité validé : `18` matchs joués par chaque équipe, dont `9` à domicile pour Sheffield et `9` à l'extérieur pour West Ham, au-dessus du minimum de `6` matchs et de `3` sur le terrain du jour.
- **Date et coup d'envoi** : vendredi `4 décembre 2026` à `20 h 00` UTC (`20 h 00` à Sheffield).
- **Stade, météo et arbitre** :
  - *Enceinte et trajet* : Bramall Lane, Sheffield (`32 702` places, pelouse naturelle). West Ham vient de Londres ; le trajet du club est `null` pour ce match.
  - *Météo horaire* : `6.6 °C` à `20 h` UTC, `0` millimètre de pluie, vent de `5.0` kilomètres par heure, rafales à `11.2`. Soirée fraîche et calme.
  - *Arbitre* : `Sam Allison` (`43` matchs) : `3.33` cartons jaunes par match (moyenne `3.81`), `1` rouge, `2` penalties. Arbitre clément sur les cartons.
- **État des groupes et compositions (`statut avant H-1`)** : composition officielle : `null`.
  - **Sheffield (`Chris Wilder`, `11e` avec `27` points, `5-4-1` au dernier match)** : **cinq blessés** selon FotMob : `Jamie Shackleton`, `Matt Doherty`, `Femi Seriki`, `Joe Rothwell` et `Ryan Oné`.
  - **West Ham (`Scott Parker`, `10e` avec `27` points, `4-1-4-1` au dernier match)** : **quatre blessés** : `Jarrod Bowen`, `Alphonse Areola`, `Kyle Walker-Peters` et `Keiber Lamadrid`. `Bowen` est le principal créateur de l'équipe.
  - **Presse** : aucun article du dossier n'est repris ici.
- **Planches visuelles et fiches obligatoires inspectées avant rédaction** :
  - Statistiques et faits : [`Faits et tendances`](planches/01_sheffield_united_vs_west_ham_01_faits_et_tendances.png) · [`Statistiques Sheffield (domicile)`](planches/01_sheffield_united_vs_west_ham_02_stats_domicile.png) · [`Statistiques West Ham (extérieur)`](planches/01_sheffield_united_vs_west_ham_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Sheffield`](planches/01_sheffield_united_vs_west_ham_04_pression_domicile.png) · [`Pression West Ham`](planches/01_sheffield_united_vs_west_ham_05_pression_exterieur.png)
  - Boussole et indice : [`Boussole des scores`](planches/01_sheffield_united_vs_west_ham_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/01_sheffield_united_vs_west_ham_07_indice_niveau.png)
  - Réseaux de passes : moyenne sur `6` matchs [`Sheffield`](planches/passing_networks/sheffield_united/moyenne_6_matchs.png) · [`West Ham`](planches/passing_networks/west_ham_united/moyenne_6_matchs.png)
  - Joueurs à surveiller (`5` visuels) : [`Top notes`](players_to_watch/01_sheffield_united_vs_west_ham/1_top_rated.png) · [`Dynamique`](players_to_watch/01_sheffield_united_vs_west_ham/2_trending.png) · [`Surperformance`](players_to_watch/01_sheffield_united_vs_west_ham/3_overperformers.png) · [`Sous-performance`](players_to_watch/01_sheffield_united_vs_west_ham/4_underperformers.png) · [`Créateurs`](players_to_watch/01_sheffield_united_vs_west_ham/5_chance_creators.png)
    - *Fiches texte des visuels* : [`1`](players_to_watch/01_sheffield_united_vs_west_ham/fiche_1_top_rated.md) · [`2`](players_to_watch/01_sheffield_united_vs_west_ham/fiche_2_trending.md) · [`3`](players_to_watch/01_sheffield_united_vs_west_ham/fiche_3_overperformers.md) · [`4`](players_to_watch/01_sheffield_united_vs_west_ham/fiche_4_underperformers.md) · [`5`](players_to_watch/01_sheffield_united_vs_west_ham/fiche_5_chance_creators.md)
  - Dossier tactique : [`Dossier tactique (5 onglets)`](data_prematch/bundles/01_sheffield_united_vs_west_ham.md) · Dossier chiffré : [`dossier`](data_prematch/dossiers/01_sheffield_united_vs_west_ham.md) · Presse : [`articles résumés`](data_prematch/local_press/01_sheffield_united_vs_west_ham.md)
- **Garantie Double-Aveugle** : analyse sportive pure (`0` cote, `0` référence au marché, `0` conseil de pari).

---

## 0. Lecture d'entraîneur

- **Calendrier** : Sheffield a joué à Queens Park Rangers le `28/11` (`1 - 1`, `6` jours de repos) ; West Ham a battu Stoke `1 - 0` à domicile le `28/11` (`6` jours). Pas de coupe dans nos données (`null`). Pour les collecter : `football_match_stats_scraper.py --mode team --team "Sheffield United" --all-competitions --last-n 8 --before 2026-12-04T20:00:00Z`, puis la même commande avec `--team "West Ham United"`.
- **Ce que chacun gagne ou risque** : les deux équipes sont au milieu de tableau (`10e` et `11e`, `27` points chacune). Chacune peut profiter d'une victoire pour se rapprocher des places de play-off.
- **Sheffield (`Wilder`)** : `4-4-2` la plupart du temps, `5-4-1` au dernier match. Le dossier ne donne pas d'impact de banc exploitable pour ce match.
  - *Sûr, sauf blessure inconnue* : `Michael Cooper` (gardien au dernier match), `Mark McGuinness` et `Liam Kitching` (défenseurs centraux), `Hamza Choudhury` (milieu), `Harrison Burrows` (milieu), `Ben Brereton` (attaquant), `Patrick Bamford` (attaquant). *Probable* : `Kalvin Phillips`, `Sydie Peck`, `Romelle Donovan`.
  - *Inconnu* : cinq absents, dont `Shackleton` et `Rothwell` (milieux) : leurs remplaçants directs ne sont pas identifiés dans nos données.
- **West Ham (`Parker`)** : `4-1-4-1` au dernier match, `4-4-2` et `4-2-3-1` ailleurs. Le dossier ne donne pas d'impact de banc exploitable pour ce match.
  - *Sûr, sauf blessure inconnue* : `Mads Hermansen` (gardien), `Arne Engels` et `Konstantinos Mavropanos` (défenseurs), `Edson Álvarez` (milieu défensif), `Tomás Souček` (milieu), `Divine Mukasa` (ailier), `Edvin Austbø` (milieu), `Valentín Castellanos` (attaquant). *Probable* : `Morato`, `Oliver Scarles`.
  - *Inconnu* : `Bowen` (principal créateur) et `Areola` absents ; leurs remplaçants directs ne sont pas identifiés dans nos données.
- **Prédiction simple de comparaison** : pour Sheffield, le onze du `28/11` moins les blessés ; pour West Ham, le onze du `28/11` moins `Bowen`, `Areola`, `Walker-Peters` et `Lamadrid`.

---

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Signal fort : West Ham marque après la pause à l'extérieur, Sheffield encaisse peu après la pause à domicile`
- **Preuve factuelle** :
  - **Sheffield à domicile (`9` matchs)** : `4` victoires, `3` nuls, `2` défaites, `14` buts pour `8` contre ; cage inviolée dans `4` matchs sur `9`. **Première mi-temps** : `3` victoires, `3` nuls, `3` défaites, `6 : 5`. **Deuxième mi-temps** : `8 : 3`, avec un but encaissé après la pause dans `3` matchs sur `9`.
  - **West Ham à l'extérieur (`9` matchs)** : `3` victoires, `4` nuls, `2` défaites, `19` buts pour `13` contre ; il a marqué dans `8` déplacements sur `9`. **Première mi-temps** : `3` victoires, `3` nuls, `3` défaites, `6 : 9`, **un but encaissé avant la pause dans `5` déplacements sur `9`**. **Deuxième mi-temps** : **`13 : 4`**, avec un but marqué après la pause dans `6` déplacements sur `9`.
  - **Saison (`18` matchs chacun)** : Sheffield `7-6-5`, `27 : 21`, `16 : 11` avant la pause, `11 : 10` après ; West Ham `7-6-5`, `39 : 25`, `13 : 17` avant la pause, **`26 : 8` après la pause**.

### Ligne 2 — Forme récente (`6` derniers matchs)
- **État du signal** : `Signal en faveur de Sheffield`
- **Preuve factuelle** :
  - *Sheffield* : `3` victoires, `2` nuls, `1` défaite (`1.83` point par match) : Wrexham `1 - 0`, Preston `3 - 2`, Charlton `1 - 2`, Watford `4 - 0`, Southampton `1 - 1`, QPR `1 - 1`.
  - *West Ham* : `1` victoire, `2` nuls, `3` défaites (`0.83` point par match) : WBA `1 - 3`, Cardiff `3 - 3`, Blackburn `1 - 2`, Preston `1 - 1`, Portsmouth `0 - 1`, Stoke `1 - 0`.

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : uniquement la Championship `2026/27`. Les coupes (FA Cup, EFL Cup) ne sont pas comptées.

### Ligne 4 — Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal équilibré`
- **Preuve factuelle** :
  - *Série domicile de Sheffield (`9` matchs)* : Birmingham (`5e`, `0 - 0`), Bolton (`15e`, `3 - 2`), Norwich (`12e`, `1 - 3`), Wolves (`2e`, `0 - 1`), Lincoln (`21e`, `3 - 0`), Derby (`24e`, `1 - 1`), Wrexham (`14e`, `1 - 0`), Watford (`20e`, `4 - 0`), Southampton (`6e`, `1 - 1`). Sheffield n'a pas gagné contre les équipes du haut du tableau reçues (Wolves, Birmingham). Match de référence : **Norwich (`12e`, `1 - 3`)**, l'adversaire de rang le plus proche de West Ham (`10e`).
  - *Série extérieure de West Ham (`9` matchs)* : Burnley (`22e`, `2 - 2`), Swansea (`7e`, `1 - 0`), Millwall (`18e`, `2 - 2`), Bolton (`15e`, `3 - 2`), Cardiff (`19e`, `3 - 3`), Blackburn (`9e`, `1 - 2`), Lincoln (`21e`, `6 - 0`), Portsmouth (`13e`, `0 - 1`), Bristol City (`17e`, `1 - 0`). Match de référence : **Blackburn (`9e`, `1 - 2`)**, l'adversaire le plus proche de Sheffield (`11e`) dans cette série.
  - *Confrontation de la saison* : aucune.

### Ligne 5 — Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Signal en faveur de Sheffield`
- **Preuve factuelle** :
  - *Sheffield* : la victoire `3 - 2` à Preston est au-dessus du jeu (`1.34` buts attendus pour Sheffield, `0.62` pour Preston sur la rencontre). Le `1 - 1` à QPR cache une seconde mi-temps où QPR a créé plus (`1.14` buts attendus en seconde mi-temps, `0.13` pour Sheffield).
  - *West Ham* : la défaite `1 - 3` contre WBA est proche du jeu (`2.06` buts attendus pour WBA sur la rencontre). Le nul `3 - 3` à Cardiff cache une seconde mi-temps où West Ham a créé `2.52` buts attendus contre `0.08` pour Cardiff.

### Ligne 6 — Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Signal en défaveur de West Ham`
- **Preuve factuelle** : quatre absents chez West Ham, dont `Bowen`, son principal créateur ; cinq chez Sheffield. Onze officiel inconnu des deux côtés.

### Ligne 7 — Production de corners
- **État du signal** : `Signal en faveur de West Ham`
- **Preuve factuelle** : Sheffield obtient `4.7` corners à domicile et en concède `4.7`. West Ham en obtient `7.1` à l'extérieur (`2.9` avant la pause, `4.2` après) et en concède `4.0`. Boussole corners : `4.2 - 5.7` (total `9.9`).

---

## 2. Pistes à l'essai appliquées

- **Piste 1 — Défense recomposée** : Sheffield joue sans `Doherty` et `Seriki` ; West Ham sans `Walker-Peters`.
- **Piste 3 — Absence d'un joueur irremplaçable** : `Bowen` (West Ham) absent : perte du principal créateur de l'équipe.
- **Piste 4 — Scores trompeurs** : le `3 - 2` de Sheffield à Preston est au-dessus du jeu ; le `3 - 3` de West Ham à Cardiff cache une seconde mi-temps où West Ham a beaucoup créé.
- **Piste 5 — Enchaînement de matchs** : `6` jours de repos chacun ; pas de fatigue attendue.
- **Piste 8 — Météo et arbitre** : `6.6 °C`, sans vent. `Allison` siffle `3.33` cartons par match : arbitre clément. Aucun effet net.
- **Piste 11, 12 et 21b — Finition** : le détail par joueur est dans les fiches texte des visuels ; à relire avant publication.
- **Piste 13 — Mécanismes par mi-temps** : West Ham encaisse souvent avant la pause à l'extérieur (`5` déplacements sur `9`), puis marque après (`13 : 4` en deuxième mi-temps). Sheffield, à domicile, est un « sprinter d'entame » selon le dossier, mais marque surtout après la pause (`8 : 3`).
- **Piste 15 — Corners** : West Ham obtient `7.1` corners à l'extérieur, et marque sur corner (`7` buts sur `54` tirs de ce type) ; Sheffield en concède `4.7`.
- **Piste 17 — Contrecoup moral** : West Ham a perdu `3` de ses `6` derniers matchs ; l'équipe est fragile après la défaite `0 - 1` à Portsmouth (`24/11`).
- **Piste 19 — Mentalité selon le score** : West Ham, mené à la pause sur la saison, a perdu la deuxième mi-temps dans la plupart des cas (`0 : 1` à Portsmouth et `1 : 2` à Preston, deux matchs où il a encaissé avant la pause) ; Sheffield, mené à la pause, a gagné ou fait nul dans la plupart de ses matchs.
- **Piste 22 — Associations stables** : association peu mesurée dans nos données ; à vérifier dans le réseau de passes des planches.
- **Piste 25 et Piste 35 — Profil des entraîneurs** : `Wilder` change peu de système ; `Parker` a changé de système sur les derniers matchs. Voir la section `0`.
- **Piste 29 — Régime de 1re mi-temps** :
  - *Sheffield « sprinter d'entame (`1'`-`30'`) »* : régime du dossier, à domicile.
  - *West Ham « équilibré »* : régime du dossier, sans `0 - 0` à la pause dominant.
- **Piste 34 — Corners (observation)** : total `9.9`, avec West Ham devant dans les deux mi-temps.
- **Pistes non déclenchées** : `2` (aucune confrontation récente), `6` (enjeu sportif normal), `7` (aucun nouvel entraîneur), `9` et `10` (pas un match européen), `14` (presse sans information de jeu), `16` (pas de `5-4-1` attendu chez West Ham), `18` (aucun verrouillage `1`-contre-`1` net), `20` et `21a` (aucune charge ni menace de suspension connue), `23` (pas de domination stérile attendue), `24` (un `0 - 0` final est possible pour Sheffield à domicile, `4` cages inviolées sur `9`), `26` à `28` (pas une coupe), `30`, `31` et `33` (rien de précis dans les données).

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Sheffield (`3` victoires, `2` nuls, `1` défaite sur les `6` derniers)
1. **`M-1` (`28/11`, Ext. à QPR, nul `1 - 1`, `1 - 0` MT)** : Sheffield mène à la pause, QPR égalise ; `1.14` but attendu pour QPR en seconde mi-temps.
2. **`M-2` (`24/11`, Dom. vs Southampton, nul `1 - 1`, `0 - 1` MT)** : mené à la pause, égalisation après.
3. **`M-3` (`21/11`, Dom. vs Watford, victoire `4 - 0`, `2 - 0` MT)** : `0.98` but attendu pour Sheffield, `0.16` pour Watford à la pause.
4. **`M-4` (`07/11`, Ext. à Charlton, défaite `1 - 2`, `1 - 1` MT)** : égalité à la pause, défaite après.
5. **`M-5` (`03/11`, Ext. à Preston, victoire `3 - 2`, `3 - 1` MT)** : `1.34` but attendu pour Sheffield, `0.62` pour Preston ; trois buts avant la pause.

#### West Ham (`1` victoire, `2` nuls, `3` défaites sur les `6` derniers)
1. **`M-1` (`28/11`, Dom. vs Stoke, victoire `1 - 0`, `0 - 0` MT)** : match fermé jusqu'à la deuxième mi-temps.
2. **`M-2` (`24/11`, Ext. à Portsmouth, défaite `0 - 1`, `0 - 1` MT)** : mené à la pause, sans réaction.
3. **`M-3` (`21/11`, Dom. vs Preston, nul `1 - 1`, `0 - 1` MT)** : mené à la pause, égalisation tardive.
4. **`M-4` (`07/11`, Ext. à Blackburn, défaite `1 - 2`, `0 - 0` MT)** : pas de premier but avant la pause ; Blackburn marque après.
5. **`M-5` (`04/11`, Ext. à Cardiff, nul `3 - 3`, `0 - 3` MT)** : trois buts encaissés avant la pause, trois marqués après.

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui | Dynamiques qui S'ARRÊTENT aujourd'hui |
|---|---|
| **West Ham marque après la pause à l'extérieur** (`13 : 4` en deuxième mi-temps sur `9` déplacements). | **Le rendement de West Ham hors de Londres** : `3` victoires et `4` nuls en `9` déplacements, mais `1` victoire en `6` derniers matchs. |
| **Sheffield encaisse peu après la pause à domicile** (`3` matchs sur `9` avec un but encaissé après la pause). | **La série de Sheffield à domicile** (`4` victoires en `9`) : elle peut se stabiliser face à un adversaire qui marque en fin de match. |

### C. Analyse Tactique (`Systèmes, duels 1-contre-1 et partage des buts par phase de jeu`)
1. **Confrontation des structures (`5-4-1` vs `4-1-4-1`)** : deux équipes qui défendent à cinq ou à cinq-quatre ; Sheffield joue un bloc plus bas, West Ham a plus le ballon.
2. **Duels `1`-contre-`1` sur les ailes** : `Mukasa` (West Ham, ailier) contre le latéral de Sheffield ; côté Sheffield, `Bamford` et `Brereton` affrontent les centraux de West Ham.
3. **Partage exact des buts par phase de jeu (`18` matchs)** :
   - *Sheffield* : en attaque (`27` buts), `12` dans le jeu courant, `5` sur coup de pied arrêté, `3` sur corner, `3` en contre, `2` sur penalty, `1` sur coup franc, `1` sur touche ; en défense (`21` buts), `16` dans le jeu courant, `3` en contre, `2` sur corner.
   - *West Ham* : en attaque (`39` buts), `24` dans le jeu courant, `7` sur corner, `4` en contre, `2` sur coup de pied arrêté, `1` penalty, `1` but contre son propre camp ; en défense (`25` buts), `12` dans le jeu courant, `4` sur corner, `4` penalties, `2` sur touche, `1` en contre, `1` sur coup franc, `1` contre son propre camp.

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et Double notation (`/ 10`)

1. **Verrou `1` — Plancher et plafond de buts** :
   - **Sheffield (`1` but, plancher `0`)** : il a marqué dans `7` matchs sur `9` à domicile ; West Ham a encaissé dans `7` déplacements sur `9`.
   - **West Ham (`1` but, plancher `0`)** : il a marqué dans `8` déplacements sur `9` ; Sheffield a encaissé dans `5` matchs sur `9` à domicile.
   - *Pourquoi ce nombre de buts et pas un de plus ou de moins* : pourquoi pas `2` pour West Ham ? Il l'a fait `2` fois à l'extérieur (`2 - 2` à Burnley et à Millwall) ; Sheffield encaisse `2` buts ou plus dans `2` matchs sur `9` à domicile. Pourquoi pas `0` ? Il a marqué dans `8` déplacements sur `9`. Pour Sheffield, pourquoi `2` ? Il l'a fait `3` fois à domicile (`3 - 2` contre Bolton, `4 - 0` contre Watford, `3 - 0` contre Lincoln) ; c'est la variante principale. Pourquoi pas `0` ? Il a gardé sa cage inviolée dans `4` matchs sur `9` à domicile.
   - *Occasions et buts* : West Ham crée `4.1` grosses occasions par match à l'extérieur et en concède `1.6` ; Sheffield en crée `1.9` à domicile et en concède `2.1`. Le volume de West Ham est réel ; son efficacité à l'extérieur est au-dessus de la moyenne.
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin** : `0 - 0` à la pause puis `1 - 2` au final, soit une deuxième mi-temps `1 - 2` pour West Ham. Cela colle : West Ham marque en deuxième mi-temps à l'extérieur (`13 : 4` sur la saison à l'extérieur). La boussole ajustée met `X / V2` en deuxième combinaison `MT / Fin`.
3. **Confrontation avec la boussole (`2` passes)** :
   - *Passe `1` (neutre)* : `0.73 - 0.55` à la pause (`35 / 40 / 25`, `0 - 0` `29 %`), `1.44 - 1.53` au final (`36 / 24 / 40`, les deux marquent `57 %`, `3+` buts `56 %`).
   - *Passe `2` (ajustée)* : `0.77 - 0.54` à la pause (`39 / 36 / 25`, `0 - 0` `25 %`), `1.46 - 1.53` au final (`39 / 23 / 38`, les deux marquent `57 %`, `3+` buts `56 %`). Scores cités : `1 - 1`, `1 - 0`, `2 - 1`, `1 - 2`, `0 - 1`.
   - *Indice d'écart de niveau* : `−0.43` (`1.51 - 1.50` buts attendus, force terrain `0.00`, écart de forme `+1.33`) : léger avantage à West Ham. Source : modèle calibré interne `(55/32/13)` de la collecte ; pas de site de pronostics pour ce match.
   - *Lecture critique* : les écarts sont faibles et le modèle donne West Ham très légèrement devant ; le vainqueur reste un pile ou face. La boussole ne contredit pas la deuxième mi-temps de West Ham.
   - *Visuels liés* : [`Boussole des scores`](planches/01_sheffield_united_vs_west_ham_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/01_sheffield_united_vs_west_ham_07_indice_niveau.png)
4. **Double notation (`/ 10`)** :
   - **Note A — `Lisibilité du score et de l'issue` : `3.5 / 10`** (`1 - 1`, `1 - 2`, `2 - 1` et `0 - 1` sont presque à égalité).
   - **Note B — `Fiabilité de la prédiction causale (West Ham marque en deuxième mi-temps)` : `7.0 / 10` — palier `Lisible sous réserve`** :
     1. *Cohérence Terrain du jour + `5` derniers matchs* : **`1.5 / 2`** (West Ham marque en deuxième mi-temps dans `6` déplacements sur `9` ; son bilan récent est moins bon).
     2. *Effectifs et fraîcheur* : **`1.0 / 2`** (`Bowen` absent chez West Ham, cinq blessés chez Sheffield).
     3. *Alignement Tactique & Conditions* : **`2.0 / 2`** (West Ham encaisse avant la pause à l'extérieur dans `5` déplacements sur `9`, puis marque après ; `6.6 °C`, sans vent).
     4. *Sécurité Gardiens & Finition* : **`1.0 / 2`** (`Hermansen` et `Cooper` sans données de forme exploitables dans nos données).
     5. *Couverture des variantes & vitesse de validation* : **`1.5 / 2`** (`1 - 1`, `1 - 2`, `0 - 1` passent ; un West Ham sans but après la pause casse la prédiction ; on sait tout à la `90e`).
   - **Condition `H-1`** : vérifier que `Bowen` est bien absent. S'il revient, la note monte à `7.5`.

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
Sheffield prend le ballon à domicile et joue un bloc bas ; West Ham, sans `Bowen`, tient la première mi-temps sans trop attaquer. Pause `0 - 0`, ou `1 - 0` pour Sheffield sur un corner. Après la pause, West Ham accélère et marque, puis Sheffield égalise ou bascule sur une contre-attaque. Issue la plus probable : `1 - 2`, avec `1 - 1` et `0 - 1` très proches.

### 2. Conclusion logique
Le fait le plus solide est la deuxième mi-temps de West Ham à l'extérieur : `13` buts marqués après la pause sur `9` déplacements, face à une défense de Sheffield qui encaisse peu après la pause à domicile. Le vainqueur reste indécis, et l'absence de `Bowen` pèse sur West Ham. Je préfère donc « West Ham marque en deuxième mi-temps » à une prédiction sur l'issue. Les `5` visuels vont dans ce sens ([`Top notes`](players_to_watch/01_sheffield_united_vs_west_ham/1_top_rated.png), [`Dynamique`](players_to_watch/01_sheffield_united_vs_west_ham/2_trending.png), [`Surperformance`](players_to_watch/01_sheffield_united_vs_west_ham/3_overperformers.png), [`Sous-performance`](players_to_watch/01_sheffield_united_vs_west_ham/4_underperformers.png), [`Créateurs`](players_to_watch/01_sheffield_united_vs_west_ham/5_chance_creators.png)) ; le détail par joueur est à relire dans les fiches texte avant publication. Leçon de l'index des erreurs (Cause n°12) : la deuxième mi-temps d'une équipe qui encaisse avant la pause à l'extérieur ne se fond pas dans la moyenne de saison.

### 3. Points de fragilité et angles morts
- **Absence de `Bowen`** : le principal créateur de West Ham n'est pas là.
- **Cinq blessés chez Sheffield** : la défense et le milieu peuvent être fragilisés.
- **Arbitre `Allison`** : clément sur les cartons, sans effet mesuré.
- **Presse** : aucune information du dossier n'est reprise ici.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués dans ces conditions, West Ham marque en deuxième mi-temps environ `6` fois ; au final, Sheffield gagne environ `4` fois, `3` nuls et West Ham `3` fois.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : `0 - 0` à la pause, puis `1 - 2` au final.
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Égalité (0 - 0)`
   - **Score et issue finale** : `Victoire West Ham (1 - 2)` *(variantes `1 - 1`, `0 - 1`)*
   - **`MT / Fin`** : `X / 2`
   - **`1re MT / 2e MT` séparées** : `X / 2`
   - **Lisibilité du rythme inter-mi-temps** : `Moyenne (sensible à un but tardif de 1re MT)`
   - **Rythme corners (observation pure)** : total autour de `9.9` ; `MT / Fin` corners : `V2 / V2` (47 %), `V1 / V1` (15 %) ; `1re MT / 2e MT` corners : `V2 / V2` (30 %), `V2 / V1` (21 %)
3. **Prédiction causale la plus probable** : **Condition et cause** : West Ham encaisse avant la pause dans `5` déplacements sur `9` mais marque en deuxième mi-temps (`13 : 4` à l'extérieur), avec `Bowen` absent → **Conséquence** : **`West Ham marque en deuxième mi-temps`**.
4. **Double notation (`/ 10`)** :
   - **Note A (`Lisibilité du score et de l'issue`)** : **`3.5 / 10`**
   - **Note B (`Fiabilité de la prédiction causale`)** : **`7.0 / 10` — `Lisible sous réserve`** (`1.5 + 1.0 + 2.0 + 1.0 + 1.5`)

`[Claude Haiku 5.5 — Claude Code]`
