# Analyse pré-match (10) — Toulouse vs Paris Saint-Germain

- **Compétition** : Ligue 1 française (`13e` journée). Contrôle d'éligibilité validé : `12` matchs joués par chaque équipe, dont `6` à domicile pour Toulouse et `7` à l'extérieur pour le PSG, au-dessus du minimum de `6` matchs et de `3` sur le terrain du jour.
- **Date et coup d'envoi** : vendredi `4 décembre 2026` à `19 h 45` UTC (`20 h 45` à Toulouse).
- **Stade, météo et arbitre** :
  - *Enceinte et trajet* : Stadium de Toulouse (`33 150` places, pelouse naturelle). Le PSG vient de Paris ; le trajet du club est `null` pour ce match.
  - *Météo horaire* : `8.8 °C` à `19 h 45` UTC, `0` millimètre de pluie, vent de `4.7` kilomètres par heure, rafales à `10.4` (fiche des faits du match). Soirée douce et calme.
  - *Arbitre* : `Mathieu Vernice` (`31` matchs) : `4.45` cartons jaunes par match (moyenne `3.71`), `5` rouges, `12` penalties, `25.58` fautes sifflées par match (moyenne `24.26`). Arbitre sévère sur les cartons et les penalties.
- **État des groupes et compositions (`statut avant H-1`)** : composition officielle : `null`.
  - **Toulouse (`Jens Berthel Askou`, `10e` avec `17` points, `4-4-2` au dernier match)** : `Rasmus Nicolaisen` et `Rafik Messali` **blessés** selon FotMob.
  - **PSG (`Luis Enrique`, `1er` avec `29` points, `4-3-3` au dernier match)** : `Nuno Mendes`, `Désiré Doué` et `Khvicha Kvaratskhelia` **blessés**.
  - **Presse** : les articles du dossier sont surtout des pronostics et des cotes de paris. Nous ne les reprenons pas.
- **Planches visuelles et fiches obligatoires inspectées avant rédaction** :
  - Statistiques et faits : [`Faits et tendances`](planches/10_toulouse_vs_psg_01_faits_et_tendances.png) · [`Statistiques Toulouse (domicile)`](planches/10_toulouse_vs_psg_02_stats_domicile.png) · [`Statistiques PSG (extérieur)`](planches/10_toulouse_vs_psg_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Toulouse`](planches/10_toulouse_vs_psg_04_pression_domicile.png) · [`Pression PSG`](planches/10_toulouse_vs_psg_05_pression_exterieur.png)
  - Boussole et indice : [`Boussole des scores`](planches/10_toulouse_vs_psg_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/10_toulouse_vs_psg_07_indice_niveau.png)
  - Réseaux de passes : moyenne sur `6` matchs [`Toulouse`](planches/passing_networks/toulouse/moyenne_6_matchs.png) · [`PSG`](planches/passing_networks/paris_saint_germain/moyenne_6_matchs.png)
  - Joueurs à surveiller (`5` visuels) : [`Top notes`](players_to_watch/10_toulouse_vs_psg/1_top_rated.png) · [`Dynamique`](players_to_watch/10_toulouse_vs_psg/2_trending.png) · [`Surperformance`](players_to_watch/10_toulouse_vs_psg/3_overperformers.png) · [`Sous-performance`](players_to_watch/10_toulouse_vs_psg/4_underperformers.png) · [`Créateurs`](players_to_watch/10_toulouse_vs_psg/5_chance_creators.png)
    - *Fiches texte des visuels* : [`1`](players_to_watch/10_toulouse_vs_psg/fiche_1_top_rated.md) · [`2`](players_to_watch/10_toulouse_vs_psg/fiche_2_trending.md) · [`3`](players_to_watch/10_toulouse_vs_psg/fiche_3_overperformers.md) · [`4`](players_to_watch/10_toulouse_vs_psg/fiche_4_underperformers.md) · [`5`](players_to_watch/10_toulouse_vs_psg/fiche_5_chance_creators.md)
  - Dossier tactique : [`Dossier tactique (5 onglets)`](data_prematch/bundles/10_toulouse_vs_psg.md) · Dossier chiffré : [`dossier`](data_prematch/dossiers/10_toulouse_vs_psg.md) · Presse : [`articles résumés`](data_prematch/local_press/10_toulouse_vs_psg.md)
- **Garantie Double-Aveugle** : analyse sportive pure (`0` cote, `0` référence au marché, `0` conseil de pari).

---

## 0. Lecture d'entraîneur

- **Calendrier** : Toulouse a battu Rennes `3 - 2` le `29/11` (`5` jours de repos) ; le PSG a battu Lorient `2 - 0` le `28/11` (`6` jours) et joue la Ligue des champions contre Aston Villa le `08/12`. Pas de coupe dans nos données (`null`). Pour les collecter : `football_match_stats_scraper.py --mode team --team "Toulouse" --all-competitions --last-n 8 --before 2026-12-04T19:45:00Z`, puis la même commande avec `--team "Paris Saint-Germain"`. Ensuite, le PSG reçoit Paris FC le `12/12`.
- **Ce que chacun gagne ou risque** : le PSG (`1er`, `29` points, `6` points devant Paris FC `2e` avec `23` points) doit gagner pour garder son avance. Toulouse (`10e`, `17` points) est dans le ventre du classement.
- **Toulouse (`Askou`)** : `4-4-2` dans la majorité de ses matchs, `4-2-3-1` et `4-2-2-2` ailleurs. Ses remplaçants ont marqué `1` but à domicile, contre `1` pour les remplaçants adverses.
  - *Sûr, sauf blessure inconnue* : `Guillaume Restes` (gardien, `11` titularisations sur `11`), `Mark McKenzie` et `Seny Koumbassa` (défenseurs centraux), `Christ Tapé` (latéral), `Cristian Cásseres` (milieu, `6` passes décisives, `33` occasions créées), `Thomas Jørgensen` (`4` buts), `Casper Tengstedt` (attaquant, `6` buts, `2` passes décisives). *Probable* : `Ismaïl Diallo`, `Niko Sigur`, `Jacen Russell-Rowe` (`3` buts).
  - *Inconnu* : `Messali` blessé ; son poste n'est pas précisé dans nos données.
- **PSG (`Luis Enrique`)** : `4-3-3` dans la majorité de ses matchs. Ses changements ne sont pas documentés ici de façon exploitable.
  - *Sûr, sauf blessure inconnue* : `Matvey Safonov` (gardien, `12` titularisations sur `12`), `Achraf Hakimi` (`9` titularisations, `3` buts, `3` passes décisives, `18` occasions créées), `Marquinhos` (`3` buts), `Willian Pacho`, `Lucas Hernández` (défenseurs), `João Neves`, `Vítinha` (`1` but, `17` occasions créées), `Fabián Ruiz` (`16` occasions créées), `Maghnes Akliouche` (`8` occasions créées), `Warren Zaïre-Emery` (`13` occasions créées), `Ferrán Torres` (`5` buts). *Probable* : `Senny Mayulu` (`4` buts en `4` titularisations), `Mika Godts`, `Ilya Zabarnyi`, `Ousmane Dembélé`.
  - *Inconnu* : `Mendes`, `Doué` et `Kvaratskhelia` blessés ; leurs remplaçants directs (côté gauche et pointe) ne sont pas identifiés dans nos données.
- **Prédiction simple de comparaison** : pour Toulouse, le onze du `29/11` moins `Nicolaisen` et `Messali` ; pour le PSG, le onze du `28/11` moins les trois blessés.

---

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Signal fort : le PSG marque après la pause à l'extérieur, Toulouse encaisse après la pause à domicile`
- **Preuve factuelle** :
  - **Toulouse à domicile (`6` matchs)** : `3` victoires, `1` nul, `2` défaites, `9` buts pour `8` contre ; cage inviolée dans `1` match sur `6`. **Première mi-temps** : `2` victoires, `4` nuls, `0` défaite, `3 : 0`, **`0 - 0` à la pause dans `4` matchs sur `6`**. **Deuxième mi-temps** : `6 : 8`, avec un but encaissé après la pause dans `5` matchs sur `6`.
  - **PSG à l'extérieur (`7` matchs)** : `5` victoires, `2` nuls, `0` défaite, `18` buts pour `9` contre ; il a marqué dans `7` déplacements sur `7`. **Première mi-temps** : `3` victoires, `1` nul, `3` défaites, `5 : 6`. **Deuxième mi-temps** : **`13 : 3`**, avec un but marqué après la pause dans `6` déplacements sur `7`.
  - **Saison (`12` matchs chacun)** : Toulouse `4-5-3`, `19 : 17`, `5 : 7` avant la pause, `14 : 10` après ; PSG `9-2-1`, `27 : 12`, **`18 : 6` après la pause**, `9 : 6` avant.

### Ligne 2 — Forme récente (`6` derniers matchs)
- **État du signal** : `Signal en faveur du PSG`
- **Preuve factuelle** :
  - *Toulouse* : `3` victoires, `2` nuls, `1` défaite (`1.83` point par match) : Le Mans `3 - 0`, Troyes `0 - 0`, Marseille `0 - 2`, Strasbourg `3 - 1`, Lens `1 - 1`, Rennes `3 - 2`.
  - *PSG* : `6` victoires sur `6` (`3.00` points par match) : Strasbourg `3 - 1`, Lyon `2 - 0`, Le Havre `5 - 1`, Troyes `1 - 0`, Nice `3 - 2`, Lorient `2 - 0`.

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : uniquement la Ligue 1 `2026/27`. Les matchs de Ligue des champions du PSG (`Barcelona 4 - 2`, `Villarreal 6 - 0`, `Roma 2 - 2`) et les coupes ne sont pas comptés.

### Ligne 4 — Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal en faveur du PSG`
- **Preuve factuelle** :
  - *Série domicile de Toulouse (`6` matchs)* : Lyon (`7e`, `0 - 2`), Lille (`5e`, `0 - 1`), Le Havre (`18e`, `3 - 2`), Troyes (`15e`, `0 - 0`), Strasbourg (`14e`, `3 - 1`), Rennes (`11e`, `3 - 2`). Toulouse a perdu contre les deux équipes du haut du tableau reçues (`Lyon`, `Lille`). Match de référence : **Lille (`5e`, `0 - 1`)**, l'adversaire de rang le plus proche du PSG (`1er`) dans cette série.
  - *Série extérieure du PSG (`7` matchs)* : Rennes (`11e`, `2 - 2`), Lille (`5e`, `2 - 2`), Brest (`4e`, `1 - 0`), Marseille (`3e`, `2 - 1`), Strasbourg (`14e`, `3 - 1`), Le Havre (`18e`, `5 - 1`), Nice (`6e`, `3 - 2`). Match de référence : **Rennes (`11e`, `2 - 2`)**, l'adversaire de rang le plus proche de Toulouse (`10e`).
  - *Confrontation de la saison* : aucune.

### Ligne 5 — Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Signal en faveur du PSG`
- **Preuve factuelle** :
  - *Toulouse* : la victoire `3 - 2` contre Rennes est méritée (`1.94` buts attendus pour Toulouse en première mi-temps). `Tengstedt` marque en dessous de ses occasions sur la saison (`−1.5`).
  - *PSG* : le `2 - 2` à Lille est proche du jeu (`1.50` contre `1.27` buts attendus) ; le `5 - 1` au Havre est au-dessus du jeu (`3.97` contre `2.00` buts attendus au total). `Mayulu` (`+1.6`) et `Hakimi` (`+1.6`) marquent au-dessus de leurs occasions.

### Ligne 6 — Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Signal en faveur du PSG`
- **Preuve factuelle** : `Nicolaisen` et `Messali` absents chez Toulouse ; `Mendes`, `Doué` et `Kvaratskhelia` chez le PSG. Le PSG garde un groupe large ; Toulouse a deux absents. Onze officiel inconnu des deux côtés.

### Ligne 7 — Production de corners
- **État du signal** : `Signal neutre`
- **Preuve factuelle** : Toulouse obtient `5.2` corners à domicile et en concède `4.5`. Le PSG en obtient `5.4` à l'extérieur et en concède `2.1`. Boussole corners : `3.77 - 5.23` (total `9.00`) ; le PSG est devant dans les deux mi-temps.

---

## 2. Pistes à l'essai appliquées

- **Piste 1 — Défense recomposée** : Toulouse joue sans `Nicolaisen` ; le PSG sans `Mendes` (latéral gauche). Deux défenses recomposées à des niveaux différents.
- **Piste 3 — Absence d'un joueur irremplaçable** : `Kvaratskhelia` et `Doué` (PSG) absents ; l'attaque du PSG repose sur `Dembélé`, `Akliouche` et `Torres`.
- **Piste 4 — Scores trompeurs** : le `5 - 1` du PSG au Havre est au-dessus du jeu ; le `3 - 2` de Toulouse contre Rennes est au niveau de ses buts attendus.
- **Piste 5 — Enchaînement de matchs** : le PSG a joué le `28/11` (`6` jours) et jouera la Ligue des champions le `08/12` (`4` jours après ce match) ; Toulouse a joué le `29/11` (`5` jours). Fatigue légère, surtout côté PSG à moyen terme.
- **Piste 8 — Météo et arbitre** : `8.8 °C`, sans vent ni pluie. `Vernice` siffle beaucoup de cartons et `12` penalties en `31` matchs : le risque de penalty est réel pour les deux équipes.
- **Piste 11, 12 et 21b — Finition** : `Mayulu` (`+1.6`) et `Hakimi` (`+1.6`) au-dessus de leurs occasions ; `Tengstedt` (`−1.5`) et `Torres` (`−1.3`) en dessous.
- **Piste 13 — Mécanismes par mi-temps** : le PSG marque après la pause (`13 : 3` à l'extérieur) ; Toulouse encaisse après la pause à domicile (`5` matchs sur `6`).
- **Piste 19 — Mentalité selon le score** : Toulouse, quand il mène à la pause sur la saison (`3` matchs), n'a gagné qu'une fois (`1` victoire, `2` défaites, `3 : 4` après la pause). Le PSG, quand il mène à la pause (`7` matchs), a gagné `3` fois, fait `3` nuls et perdu `1` (`7 : 4`).
- **Piste 22 — Associations stables** : association peu mesurée dans nos données ; à vérifier dans le réseau de passes des planches.
- **Piste 25 et Piste 35 — Profil des entraîneurs** : `Askou` alterne `4-4-2` et `4-2-3-1` ; `Luis Enrique` garde son `4-3-3`. Voir la section `0`.
- **Piste 29 — Régime de 1re mi-temps** :
  - *Toulouse « verrou frais (`0 - 0` fréquent) »* : `0 - 0` à la pause dans `4` matchs sur `6` à domicile.
  - *PSG « équilibré »* : `0 - 0` à la pause dans `1` match sur `7` à l'extérieur.
- **Piste 34 — Corners (observation)** : total `9.00`.
- **Pistes non déclenchées** : `2` (aucune confrontation récente), `6` (enjeu sportif normal), `7` (aucun nouvel entraîneur), `9` et `10` (la Ligue des champions du PSG n'est pas dans la fenêtre du match), `14` (presse à base de pronostics, non retenue), `16` (pas de `5-4-1` attendu), `17` (pas de défaite brutale récente), `18` (aucun verrouillage `1`-contre-`1` net), `20` et `21a` (pas de charge ni de menace de suspension connue), `23` (pas de domination stérile attendue), `24` (un `0 - 0` final est possible pour Toulouse à domicile, mais le PSG marque dans `7` déplacements sur `7`), `26` à `28` (pas une coupe), `30`, `31` et `33` (rien de précis dans les données).

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Toulouse (`3` victoires, `1` nul, `1` défaite sur les `5` derniers)
1. **`M-1` (`29/11`, Dom. vs Rennes, victoire `3 - 2`, `2 - 0` MT)** : Toulouse mène `2 - 0` à la pause ; Rennes revient à `2 - 2`, Toulouse marque le troisième but ensuite (`1.94` but attendu pour Toulouse sur la première mi-temps).
2. **`M-2` (`21/11`, Ext. à Lens, nul `1 - 1`, `1 - 0` MT)** : Toulouse mène à la pause, Lens égalise.
3. **`M-3` (`06/11`, Dom. vs Strasbourg, victoire `3 - 1`, `1 - 0` MT)** : avance à la pause, deux buts après.
4. **`M-4` (`01/11`, Ext. à Marseille, défaite `0 - 2`, `0 - 2` MT)** : deux buts encaissés avant la pause.
5. **`M-5` (`25/10`, Dom. vs Troyes, nul `0 - 0`, `0 - 0` MT)** : match fermé.

#### PSG (`5` victoires, `0` nul, `0` défaite sur les `5` derniers)
1. **`M-1` (`28/11`, Dom. vs Lorient, victoire `2 - 0`, `1 - 0` MT)** : `1.78` but attendu pour Lorient ; un seul but à la pause, un second après.
2. **`M-2` (`21/11`, Ext. à Nice, victoire `3 - 2`, `2 - 1` MT)** : `2` buts avant la pause, `1` encaissé avant et `1` après.
3. **`M-3` (`07/11`, Dom. vs Troyes, victoire `1 - 0`, `1 - 0` MT)** : match serré, un but avant la pause.
4. **`M-4` (`30/10`, Ext. au Havre, victoire `5 - 1`, `2 - 1` MT)** : `5` buts marqués, `1` encaissé ; `3.97` buts attendus au total contre `2.00`.
5. **`M-5` (`26/10`, Dom. vs Lyon, victoire `2 - 0`, `0 - 0` MT)** : match fermé à la pause, deux buts après.

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui | Dynamiques qui S'ARRÊTENT aujourd'hui |
|---|---|
| **Le PSG marque après la pause à l'extérieur** (`13 : 3` en deuxième mi-temps sur `7` déplacements). | **La série de victoires du PSG** (`6` sur `6`) : elle peut se stabiliser face à Toulouse. |
| **Toulouse encaisse après la pause à domicile** (`5` matchs sur `6`). | **Les absences au PSG** (`Doué`, `Kvaratskhelia`, `Mendes`) : la finition baisse. |
| **Le PSG marque en fin de match** (`7` buts entre la `76e` et la fin à l'extérieur). | |

### C. Analyse Tactique (`Systèmes, duels 1-contre-1 et partage des buts par phase de jeu`)
1. **Confrontation des structures (`4-4-2` vs `4-3-3`)** : le PSG a le ballon et joue large ; Toulouse défend à quatre et cherche les contres (`2` buts sur contre dans ses dernières rencontres).
2. **Duels `1`-contre-`1` sur les ailes** : `Hakimi` (`3` buts, `3` passes décisives, côté droit du PSG) contre le latéral gauche de Toulouse ; `Dembélé` et `Akliouche` sur le côté gauche du PSG face à `Tapé`.
3. **Partage exact des buts par phase de jeu (`12` matchs)** :
   - *Toulouse* : en attaque (`19` buts), `10` dans le jeu courant, `4` sur corner, `3` penalties, `1` en contre, `1` sur coup de pied arrêté ; en défense (`17` buts), `12` dans le jeu courant, `2` en contre, `1` sur corner, `1` sur coup de pied arrêté, `1` penalty.
   - *PSG* : en attaque (`27` buts), `14` dans le jeu courant, `4` sur corner (`27` tirs de ce type), `3` en contre, `2` sur coup de pied arrêté, `2` penalties, `1` coup franc, `1` sur touche ; en défense (`12` buts), `10` dans le jeu courant, `2` en contre.

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et Double notation (`/ 10`)

1. **Verrou `1` — Plancher et plafond de buts** :
   - **Toulouse (`1` but, plancher `0`)** : il a marqué dans `4` matchs sur `6` à domicile ; le PSG a encaissé dans `6` déplacements sur `7`.
   - **PSG (`2` buts, plancher `1`)** : il a marqué dans `7` déplacements sur `7` ; Toulouse a encaissé `2` buts ou plus dans `4` matchs sur `6` à domicile.
   - *Pourquoi ce nombre de buts et pas un de plus ou de moins* : pourquoi pas `3` pour le PSG ? Il l'a fait `2` fois à l'extérieur sur `7` (`3 - 1` à Strasbourg et `3 - 2` à Nice) ; Toulouse encaisse `3` buts ou plus dans `0` match sur `6` à domicile. Pourquoi pas `1` ? Le PSG marque presque toujours. Pour Toulouse, pourquoi pas `2` ? Il l'a fait `3` fois à domicile sur `6` (`3 - 2` contre Le Havre, `3 - 1` contre Strasbourg, `3 - 2` contre Rennes) : c'est sa variante principale. Pourquoi pas `0` ? Il marque dans `4` matchs sur `6` à domicile.
   - *Occasions et buts* : le PSG crée `4.8` grosses occasions par match à l'extérieur et en concède `2.2` ; Toulouse en crée `3.1` à domicile et en concède `2.0`. Le volume est du côté du PSG.
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin** : `0 - 0` à la pause puis `1 - 2` au final, soit une deuxième mi-temps `1 - 2` pour le PSG. Cela colle : Toulouse ne marque presque jamais avant la pause à domicile (`3` buts en `6` matchs), et le PSG fait l'essentiel de ses buts après la pause (`18 : 6` sur la saison). La boussole ajustée met `X / V2` en deuxième combinaison `MT / Fin` (`20 %`), derrière `V2 / V2` (`20 %`) ; je retiens `X / V2`.
3. **Confrontation avec la boussole (`2` passes)** :
   - *Passe `1` (neutre)* : `0.78 - 0.51` à la pause (`38 / 40 / 22`, `0 - 0` `29 %`), `1.55 - 1.93` au final (`32 / 21 / 47`, les deux marquent `64 %`, `3+` buts `66 %`).
   - *Passe `2` (ajustée)* : `0.83 - 0.63` à la pause (`38 / 35 / 27`, `0 - 0` `23 %`), `1.58 - 2.18` au final (`27 / 21 / 52`, les deux marquent `71 %`, `3+` buts `71 %`). Scores cités : `1 - 2`, `1 - 1`, `2 - 2`, `2 - 1`, `1 - 3`.
   - *Indice d'écart de niveau* : `−1.74` pour Toulouse, donc un net avantage au PSG (`1.33 - 1.90` buts attendus, force terrain `−1.12`, écart de forme `−1.33`). Source : site de pronostics `vitibet` ; ses pourcentages de victoire ne sont pas repris ici, c'est une source externe de pronostics.
   - *Lecture critique* : la boussole et l'indice convergent. Le vrai débat porte sur le score exact et la première mi-temps (`0 - 0` entre `23 %` et `29 %`). Je retiens le scénario de deuxième mi-temps plutôt que le score final.
   - *Visuels liés* : [`Boussole des scores`](planches/10_toulouse_vs_psg_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/10_toulouse_vs_psg_07_indice_niveau.png)
4. **Double notation (`/ 10`)** :
   - **Note A — `Lisibilité du score et de l'issue` : `4.0 / 10`** (`1 - 2`, `1 - 1`, `2 - 2` et `0 - 1` sont presque à égalité).
   - **Note B — `Fiabilité de la prédiction causale (PSG marque après la pause)` : `7.5 / 10` — palier `Lisible sous réserve`** :
     1. *Cohérence Terrain du jour + `5` derniers matchs* : **`2.0 / 2`** (PSG marque après la pause dans `6` déplacements sur `7` ; Toulouse encaisse après la pause dans `5` matchs sur `6` à domicile).
     2. *Effectifs et fraîcheur* : **`1.0 / 2`** (PSG privé de `Doué`, `Kvaratskhelia` et `Mendes` ; Toulouse de deux joueurs non identifiés ; Ligue des champions le `08/12` pour le PSG).
     3. *Alignement Tactique & Conditions* : **`2.0 / 2`** (`8.8 °C`, sans vent ; `Vernice` sévère sur les penalties, ce qui pousse la deuxième mi-temps ; deux défenses à quatre face à une attaque plus large).
     4. *Sécurité Gardiens & Finition* : **`1.0 / 2`** (`Safonov` solide mais peu de données sur ses arrêts ; `Restes` moins connu ; `Hakimi`, `Vítinha` et `Zaïre-Emery` réguliers).
     5. *Couverture des variantes & vitesse de validation* : **`1.5 / 2`** (`1 - 0`, `1 - 1`, `2 - 0` et `1 - 2` passent ; un `0 - 0` à la pause ne casse pas la prédiction ; un PSG sans but après la pause la casse ; on sait tout à la `90e`).
   - **Condition `H-1`** : vérifier que `Dembélé` et `Akliouche` sont titulaires côté PSG, et que la défense de Toulouse est en place. Si deux de ces trois joueurs manquent, la note descend sous `7.0`.

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
Toulouse, en `4-4-2`, défend bas et attend pour tenter un contre ; le PSG a le ballon mais n'accélère pas avant la pause. Pause `0 - 0`. Après la pause, le PSG accélère par `Hakimi` et `Dembélé`, marque un premier but, puis un second, pendant que Toulouse encaisse sur sa seconde heure. Issue la plus probable : `1 - 2`, avec `1 - 1` et `2 - 2` très proches.

### 2. Conclusion logique
Le fait le plus solide est le profil de deuxième mi-temps : le PSG marque après la pause (`18 : 6` sur la saison, `13 : 3` à l'extérieur) et Toulouse encaisse après la pause à domicile (`5` matchs sur `6`). Face à deux équipes privées de joueurs clés, ce signal tient. Le vainqueur est favori (le PSG est `1er`), mais je préfère « PSG marque après la pause » à une prédiction sur le score exact. Les `5` visuels vont dans ce sens : `Mayulu`, `Hakimi` et `Akliouche` sont les mieux notés ([`Top notes`](players_to_watch/10_toulouse_vs_psg/1_top_rated.png)) ; `Hakimi`, `Mayulu` et `Dembélé` sont les plus en forme ([`Dynamique`](players_to_watch/10_toulouse_vs_psg/2_trending.png)) ; `Mayulu`, `Hakimi` et `Zabarnyi` marquent au-dessus de leurs occasions ([`Surperformance`](players_to_watch/10_toulouse_vs_psg/3_overperformers.png)) ; `Tengstedt`, `Torres` et `Akliouche` en dessous ([`Sous-performance`](players_to_watch/10_toulouse_vs_psg/4_underperformers.png)) ; `Hakimi`, `Dembélé` et `Doué` créent le plus ([`Créateurs`](players_to_watch/10_toulouse_vs_psg/5_chance_creators.png)). Leçon de l'index des erreurs (Cause n°10) : une série de victoires à l'extérieur se lit avec la force des adversaires ; ici, Toulouse est `10e` et le PSG `1er`, donc la série est lisible.

### 3. Points de fragilité et angles morts
- **Penalties** : `Vernice` en a sifflé `12` en `31` matchs ; un penalty tôt pour Toulouse ferait basculer le match.
- **Absences au PSG** : la pointe `Doué` et `Kvaratskhelia` absents ; la finition baisse.
- **Feuilles de coupe `null`** et onzes officiels inconnus.
- **Presse** : articles de pronostics et de cotes, non retenus.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués dans ces conditions, le PSG marque après la pause environ `8` fois ; au final, le PSG gagne environ `6` fois, `2` nuls et Toulouse `2` fois.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : `0 - 0` à la pause, puis `1 - 2` au final.
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Égalité (0 - 0)`
   - **Score et issue finale** : `Victoire PSG (1 - 2)` *(variantes `1 - 1`, `2 - 2`)*
   - **`MT / Fin`** : `X / 2`
   - **`1re MT / 2e MT` séparées** : `X / 2`
   - **Lisibilité du rythme inter-mi-temps** : `Faible — bascule ouverte (indicatif)`
   - **Rythme corners (observation pure)** : total autour de `9.00` ; `MT / Fin` corners : `V2 / V2` (42 %), `V1 / V1` (17 %) ; `1re MT / 2e MT` corners : `V2 / V2` (27 %), `V2 / V1` (17 %)
3. **Prédiction causale la plus probable** : **Condition et cause** : le PSG marque après la pause (`18 : 6` sur la saison, `13 : 3` à l'extérieur) et Toulouse encaisse après la pause à domicile (`5` matchs sur `6`), avec des absences dans les deux camps → **Conséquence** : **`PSG marque après la pause`**.
4. **Double notation (`/ 10`)** :
   - **Note A (`Lisibilité du score et de l'issue`)** : **`4.0 / 10`**
   - **Note B (`Fiabilité de la prédiction causale`)** : **`7.5 / 10` — `Lisible sous réserve`** (`2.0 + 1.0 + 2.0 + 1.0 + 1.5`)

`[Claude Haiku 5.5 — Claude Code]`
