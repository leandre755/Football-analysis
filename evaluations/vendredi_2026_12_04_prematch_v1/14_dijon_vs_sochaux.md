# Analyse pré-match (14) — Dijon vs Sochaux

- **Compétition** : Ligue 2 (`14e` journée). Contrôle d'éligibilité validé : `13` matchs joués par chaque équipe, dont `6` à domicile pour Dijon et `7` à l'extérieur pour Sochaux, au-dessus du minimum de `6` matchs et de `3` sur le terrain du jour.
- **Date et coup d'envoi** : vendredi `4 décembre 2026` à `19 h 00` UTC (`20 h 00` à Dijon).
- **Stade, météo et arbitre** :
  - *Enceinte et trajet* : Stade Gaston-Gérard, Dijon (`16 098` places, pelouse naturelle). Sochaux vient de Montbéliard : `133` kilomètres à vol d'oiseau, `164` kilomètres par la route (fichier d'environnement du club). Petit derby régional ; la préfecture de la Côte-d'Or a pris un arrêté pour encadrer les supporters visiteurs (site du club de Sochaux, `02/12`).
  - *Météo horaire* : `3.7 °C` à `19 h` UTC, `0` millimètre de pluie, vent de `5.2` kilomètres par heure, rafales à `9.7` (fiche des faits du match). Soirée froide et calme.
  - *Arbitre* : `Thomas Vincent` (`6` matchs seulement) : `4.83` cartons jaunes par match, au-dessus de la moyenne (`3.99`), `0` rouge, `1` penalty, **`33.17` fautes sifflées par match** (moyenne `27.78`). Arbitre qui coupe beaucoup le jeu ; petit échantillon.
- **État des groupes et compositions (`statut avant H-1`)** : composition officielle : `null`. FotMob ne signale **aucun absent**. Sochaux est qualifié pour les `32es` de finale de la Coupe de France (au Paris FC, `19-20/12`) : il a donc joué un tour fin novembre (feuille `null`).
  - **Dijon (`Baptiste Ridira`, `9e` avec `18` points, `4-1-3-2`)** : groupe complet selon FotMob.
  - **Sochaux (`Vincent Hognon`, `17e` avec `11` points, `4-2-3-1`)** : groupe complet selon FotMob.
- **Planches visuelles et fiches obligatoires inspectées avant rédaction** :
  - Statistiques et faits : [`Faits et tendances`](planches/14_dijon_vs_sochaux_01_faits_et_tendances.png) · [`Statistiques Dijon (domicile)`](planches/14_dijon_vs_sochaux_02_stats_domicile.png) · [`Statistiques Sochaux (extérieur)`](planches/14_dijon_vs_sochaux_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Dijon`](planches/14_dijon_vs_sochaux_04_pression_domicile.png) · [`Pression Sochaux`](planches/14_dijon_vs_sochaux_05_pression_exterieur.png)
  - Boussole et indice : [`Boussole des scores`](planches/14_dijon_vs_sochaux_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/14_dijon_vs_sochaux_07_indice_niveau.png)
  - Réseaux de passes : moyenne sur `6` matchs [`Dijon`](planches/passing_networks/dijon/moyenne_6_matchs.png) · [`Sochaux`](planches/passing_networks/sochaux/moyenne_6_matchs.png)
    - *Dijon, `5` derniers matchs* : [`M-1`](planches/passing_networks/dijon/M-1_5803321.png) · [`M-2`](planches/passing_networks/dijon/M-2_5803310.png) · [`M-3`](planches/passing_networks/dijon/M-3_5803300.png) · [`M-4`](planches/passing_networks/dijon/M-4_5803292.png) · [`M-5`](planches/passing_networks/dijon/M-5_5803288.png)
    - *Sochaux, `5` derniers matchs* : [`M-1`](planches/passing_networks/sochaux/M-1_5803325.png) · [`M-2`](planches/passing_networks/sochaux/M-2_5803314.png) · [`M-3`](planches/passing_networks/sochaux/M-3_5803306.png) · [`M-4`](planches/passing_networks/sochaux/M-4_5803297.png) · [`M-5`](planches/passing_networks/sochaux/M-5_5803285.png)
  - Joueurs à surveiller (`5` visuels) : [`Top notes`](players_to_watch/14_dijon_vs_sochaux/1_top_rated.png) · [`Dynamique`](players_to_watch/14_dijon_vs_sochaux/2_trending.png) · [`Surperformance`](players_to_watch/14_dijon_vs_sochaux/3_overperformers.png) · [`Sous-performance`](players_to_watch/14_dijon_vs_sochaux/4_underperformers.png) · [`Créateurs`](players_to_watch/14_dijon_vs_sochaux/5_chance_creators.png)
    - *Fiches texte des visuels* : [`1`](players_to_watch/14_dijon_vs_sochaux/fiche_1_top_rated.md) · [`2`](players_to_watch/14_dijon_vs_sochaux/fiche_2_trending.md) · [`3`](players_to_watch/14_dijon_vs_sochaux/fiche_3_overperformers.md) · [`4`](players_to_watch/14_dijon_vs_sochaux/fiche_4_underperformers.md) · [`5`](players_to_watch/14_dijon_vs_sochaux/fiche_5_chance_creators.md)
  - Dossier tactique : [`Dossier tactique (5 onglets)`](data_prematch/bundles/14_dijon_vs_sochaux.md) · Dossier chiffré : [`dossier`](data_prematch/dossiers/14_dijon_vs_sochaux.md) · Presse : [`articles résumés`](data_prematch/local_press/14_dijon_vs_sochaux.md)
- **Garantie Double-Aveugle** : analyse sportive pure (`0` cote, `0` référence au marché, `0` conseil de pari).

---

## 0. Lecture d'entraîneur

- **Calendrier** : Dijon a joué à Nancy le `20/11` (`14` jours sans championnat) ; Sochaux a reçu Dunkerque le lundi `23/11` (`11` jours), puis a joué à Saint-Dié le `29/11` en Coupe de France (`0 - 0`, qualification aux tirs au but ; feuille `null`). Pour les collecter : `football_match_stats_scraper.py --mode team --team "Sochaux" --all-competitions --last-n 8 --before 2026-12-04T19:00:00Z`, puis la même commande avec `--team "Dijon"`. Ensuite, Dijon va à Guingamp le `11/12`.
- **Ce que chacun gagne ou risque** : Sochaux (`17e`, `11` points) est en zone rouge avec Clermont et Grenoble et **reste sur `5` défaites de suite**. Dijon (`9e`, `18` points) est à `2` points de la `5e` place.
- **Dijon (`Ridira`)** : `4-1-3-2` presque toute la saison, `4-4-2` ou `4-3-1-2` par moments. Il change tôt (vers la `56e` à domicile) et son banc pèse : sur la saison, ses remplaçants ont marqué `8` buts, contre `4` pour les remplaçants adverses.
  - *Sûr, sauf blessure inconnue* : `Paul Delecroix` (gardien, `12` titularisations sur `12` depuis la `2e` journée), `Lenny Lacroix` (défenseur central, `13` sur `13`), `Jordan Marié` (milieu devant la défense), `Adel Lembezat` (milieu offensif, `22` occasions créées), `Brandon Ndezi` (milieu). *Probable* : `Ismaïl Bouleghcha` (latéral droit), `Waly Diouf` (défenseur central), `Moussa Faty` (latéral gauche), `Paul Bellon` (milieu), `Yanis Barka` (`4` buts) et `Júlio Tavarès` (`4` buts) devant.
  - *Inconnu* : `Samy Chouchane` (`3` buts, `19` occasions créées, `6` titularisations en `13` apparitions) titulaire ou non.
- **Sochaux (`Hognon`)** : `4-2-3-1` sur les `13` matchs. Il change vers la `57e` à l'extérieur ; ses remplaçants y ont marqué `3` buts, contre `0` pour les remplaçants adverses.
  - *Sûr, sauf blessure inconnue* : `Mehdi Jeannin` (gardien, `13` sur `13`), `Mathieu Peybernes` (défenseur central), `Julien Masson` (milieu défensif), `Élie N'Gatta` (latéral droit), `Dalangunypole Gomis` (défenseur central). *Probable* : `Dylan Tavares` (latéral gauche), `Honoré Bayanginisa` (milieu), `Don Deedson Louicius` (côté droit, `2` buts), `Samy Baghdadi`, `Victor Lobry`, `Kapitbafan Djoco` (avant-centre).
  - *Inconnu* : `Benjamin Gomel` (`3` buts, `12` occasions créées), absent du dernier onze.
- **Prédiction simple de comparaison** : même onze que le dernier match des deux côtés.

---

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Signal fort : Sochaux ne marque jamais avant la pause à l'extérieur`
- **Preuve factuelle** :
  - **Dijon à domicile (`6` matchs)** : `3` victoires, `0` nul, `3` défaites, `11` buts pour `10` contre ; il a marqué dans `5` réceptions sur `6`. **Première mi-temps** : `2` victoires, `4` nuls, **`0` défaite**, `7 : 4` : **jamais mené à la pause chez lui**. **Deuxième mi-temps** : `4 : 6`.
  - **Sochaux à l'extérieur (`7` matchs)** : `0` victoire, `4` nuls, `3` défaites, `4` buts pour `8` contre ; il n'a pas marqué dans `4` déplacements sur `7`. **Première mi-temps** : `0` victoire, `4` nuls, `3` défaites, **`0 : 5`** : **aucun but avant la pause en `7` déplacements**. **Deuxième mi-temps** : `4 : 3`.
  - **Saison (`13` matchs chacun)** : Dijon `5-3-5`, `21 : 20` ; Sochaux `2-5-6`, `10 : 18`, **`3` buts avant la pause en `13` matchs**, devant à la pause seulement `2` fois, toutes deux à domicile.

### Ligne 2 — Forme récente (`6` derniers matchs)
- **État du signal** : `Signal fort en faveur de Dijon`
- **Preuve factuelle** :
  - *Dijon* : `3` victoires, `0` nul, `3` défaites (`1.50` point par match) : Metz `4 - 2`, Reims `2 - 4`, Rodez `1 - 2`, Grenoble `3 - 1`, Red Star `1 - 0`, Nancy `0 - 1`.
  - *Sochaux* : `0` victoire, `1` nul, `5` défaites (`0.17` point par match) : Boulogne `1 - 1`, Metz `2 - 3`, Annecy `1 - 3`, Reims `0 - 2`, Nancy `0 - 1`, Dunkerque `2 - 3`. **Cinq défaites de suite.**

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : uniquement la Ligue 2 `2026/27`. Le tour de Coupe de France de Sochaux n'est pas compté (feuille `null`).

### Ligne 4 — Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal en faveur de Dijon`
- **Preuve factuelle** :
  - *Série domicile de Dijon (`6` matchs)* : Pau (`5e`, `0 - 1`), Saint-Étienne (`1er`, `2 - 3`), Laval (`15e`, `3 - 2`), Metz (`6e`, `4 - 2`), Rodez (`11e`, `1 - 2`), Red Star (`7e`, `1 - 0`). Il marque presque toujours chez lui, mais encaisse aussi. Match de référence : **Laval (`15e`, `3 - 2`)**, l'adversaire de rang le plus proche de Sochaux (`17e`).
  - *Série extérieure de Sochaux (`7` matchs)* : Red Star (`7e`, `0 - 0`), Clermont (`16e`, `0 - 0`), Pau (`5e`, `1 - 1`), Laval (`15e`, `1 - 1`), Metz (`6e`, `2 - 3`), Reims (`4e`, `0 - 2`), Nancy (`2e`, `0 - 1`). Match de référence : **Red Star (`7e`, `0 - 0`)**, l'adversaire de rang le plus proche de Dijon (`9e`).
  - *Confrontation de la saison* : aucune.

### Ligne 5 — Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Signal en faveur de Dijon`
- **Preuve factuelle** :
  - *Dijon* : la victoire `1 - 0` contre le Red Star est méritée (`0.98` contre `0.30`). `Delecroix` est irrégulier (`−1.82` à Reims et `−0.91` contre Rodez en octobre, `+0.46` à Grenoble, `−0.41` à Nancy). `Barka` marque bien au-dessus de ses occasions (`+2.1`, `4` buts) ; `Lago` (`−1.7`) et `Chouchane` (`−1.1`) en dessous.
  - *Sochaux* : la défaite contre Dunkerque (`2 - 3`) est sévère (`1.64` contre `0.88` buts attendus) : **`Jeannin` a encaissé bien plus que prévu (`−1.80`)**. Ses cinq derniers matchs : `−0.63`, `−0.54`, `−0.32`, `+0.11`, `−1.80`. `Louicius` marque au-dessus de ses occasions (`+1.3`).

### Ligne 6 — Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Signal neutre`
- **Preuve factuelle** : aucun absent signalé. Sochaux a joué sa coupe à Saint-Dié le `29/11`, qualification aux tirs au but. Onze officiel inconnu.

### Ligne 7 — Production de corners
- **État du signal** : `Signal en faveur de Dijon`
- **Preuve factuelle** : Dijon obtient `4.7` corners chez lui et en concède `3.3`. Sochaux en obtient `3.4` à l'extérieur et en concède `6.6`. Boussole corners : `5.75 - 3.57` (total `9.32`), Dijon devant dans les deux mi-temps.

---

## 2. Pistes à l'essai appliquées

- **Piste 4 — Scores trompeurs** : la défaite de Sochaux contre Dunkerque est plus lourde que le jeu (gardien à `−1.80`) ; sa série de défaites cache des matchs serrés (`0 - 1` à Nancy, `2 - 3` à Metz).
- **Piste 5 — Enchaînement de matchs** : Sochaux a joué à Saint-Dié le `29/11` (`8e` tour de la Coupe de France, `0 - 0`, victoire aux tirs au but `3 - 1`) : `5` jours de repos seulement, et un match tendu au bout du suspense. Effet modéré côté Sochaux.
- **Piste 6 — Enjeu réel** : derby régional sous arrêté préfectoral ; Sochaux joue sa survie. Pas de relâchement attendu ; l'enjeu pousse plutôt Sochaux à fermer le jeu.
- **Piste 8 — Météo et arbitre** : `3.7 °C`, sans vent ni pluie. `Vincent` siffle énormément de fautes (`33.17` par match) : jeu haché, peu propice aux buts rapides.
- **Pistes 11, 12 et 21b — Finition** : `Barka` (`+2.1`) et `Louicius` (`+1.3`) au-dessus de leurs occasions ; `Lago` (`−1.7`) et `Chouchane` (`−1.1`) en dessous.
- **Piste 13 — Mécanismes par mi-temps** : Sochaux ne marque qu'après la pause à l'extérieur (`0 : 5` avant, `4 : 3` après) ; Dijon fait l'essentiel avant la pause chez lui (`7 : 4`).
- **Piste 15 — Corners** : Sochaux concède `6.6` corners par match à l'extérieur, mais n'a encaissé aucun but sur corner de la saison (`24` tirs) ; Dijon ne marque presque jamais sur corner (`1` but en `27` tirs).
- **Piste 17 — Contrecoup moral** : `5` défaites de suite pour Sochaux. Le moral touche surtout son début de match.
- **Piste 19 — Mentalité selon le score** : Sochaux mené à la pause à l'extérieur (`3` matchs) a gagné `2` deuxièmes mi-temps et fait `1` nul (`3 : 1`) : il réagit après la pause, aidé par son banc (`3` buts de ses remplaçants à l'extérieur, `0` pour les remplaçants adverses). À domicile, les remplaçants de Dijon ont marqué `2` buts, contre `2` pour les remplaçants adverses ; quand Dijon est à égalité avec buts à la pause chez lui (`2` matchs), il a perdu les deux deuxièmes mi-temps (`1 : 3`).
- **Piste 22 — Associations stables** : Dijon relance par `Lacroix` – `Diouf` (`25.0` passes par match) ; Sochaux par `Peybernes` – `N'Gatta` (`17.8`) et `Gomis` – `Peybernes` (`16.0`).
- **Piste 24 — Mécanisme d'un `0 - 0`** : Sochaux a fini `2` déplacements sur `7` à `0 - 0` (Red Star, Clermont). Mais Dijon n'a jamais fini `0 - 0` chez lui et y marque presque toujours.
- **Piste 25 et Piste 35 — Profil des entraîneurs** : `Ridira` change tôt et son banc marque ; `Hognon` garde son `4-2-3-1` malgré la série. Voir la section `0`.
- **Piste 29 — Régime de 1re mi-temps** :
  - *Dijon « équilibré »* : `0 - 0` à la pause dans `2` réceptions sur `6`.
  - *Sochaux « verrou frais (`0 - 0` fréquent) »* : `0 - 0` à la pause dans `4` déplacements sur `7`, et `0` but marqué avant la pause.
- **Piste 34 — Corners (observation)** : total `9.32`.
- **Pistes non déclenchées** : `1` (aucune défense recomposée connue), `2` (aucune confrontation récente), `3` (aucun joueur irremplaçable absent), `7` (aucun nouvel entraîneur), `9` et `10` (pas un match européen), `14` (presse sans conflit ; club sain financièrement selon la presse), `16` (pas de `5-4-1` attendu), `18` (aucun verrouillage `1`-contre-`1` net), `20` et `21a` (aucune charge ni menace de suspension connue), `23` (pas de domination stérile attendue), `26` à `28` (pas une coupe), `30` à `33` (rien de précis dans les données).

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Dijon (`2` victoires, `0` nul, `3` défaites)
1. **`M-1` (`20/11`, Ext. à Nancy `0 - 1`, `0 - 0` MT)** : but encaissé à la `48e`, `0` tir cadré de tout le match.
2. **`M-2` (`06/11`, Dom. vs Red Star `1 - 0`, `0 - 0` MT)** : `11` tirs à `1` avant la pause sans marquer, puis `Barka` à la `72e`.
3. **`M-3` (`30/10`, Ext. à Grenoble `3 - 1`, `1 - 0` MT)** : `Tavarès` (`16e`), `Ndezi` (`50e`), `Barka` (`90+5`).
4. **`M-4` (`24/10`, Dom. vs Rodez `1 - 2`, `1 - 1` MT)** : mené dès la `2e`, `Barka` égalise (`23e`), but encaissé à la `90+2` malgré `10` corners.
5. **`M-5` (`16/10`, Ext. à Reims `2 - 4`, `1 - 3` MT)** : trois buts encaissés en `17` minutes.

#### Sochaux (`0` victoire, `0` nul, `5` défaites)
1. **`M-1` (`23/11`, Dom. vs Dunkerque `2 - 3`, `1 - 1` MT)** : `Louicius` ouvre (`6e`), trois buts encaissés entre la `40e` et la `58e`, `Jeannin` `−1.80`.
2. **`M-2` (`06/11`, Ext. à Nancy `0 - 1`, `0 - 0` MT)** : à onze contre dix dès la `35e`, mais battu à la `74e`.
3. **`M-3` (`02/11`, Ext. à Reims `0 - 2`, `0 - 2` MT)** : deux buts encaissés dans les `11` premières minutes.
4. **`M-4` (`23/10`, Dom. vs Annecy `1 - 3`, `0 - 1` MT)** : doublé de `Sahi`, `Bayanginisa` réduit l'écart (`65e`).
5. **`M-5` (`17/10`, Ext. à Metz `2 - 3`, `0 - 2` MT)** : but contre son camp de `Agouzoul` (`10e`), deux buts sochaliens après la pause (`46e`, `90+2`).

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui | Dynamiques qui S'ARRÊTENT aujourd'hui |
|---|---|
| **Sochaux muet avant la pause à l'extérieur** (`0` but en `7` déplacements). | **Les matchs serrés de Sochaux** (`0 - 1` à Nancy, `2 - 3` à Metz) : sa série vient surtout de défaites nettes avant la pause (`0 - 2` à Reims, `0 - 2` contre Metz à la pause). |
| **Dijon jamais mené à la pause chez lui** (`0` sur `6`). | **La réussite de `Barka`** (`+2.1`) : peut baisser. |
| **Sochaux réagit après la pause** grâce à son banc (`3` buts de ses remplaçants à l'extérieur). | |

### C. Analyse Tactique (`Systèmes, duels 1-contre-1 et partage des buts par phase de jeu`)
1. **Confrontation des structures (`4-1-3-2` vs `4-2-3-1`)** : Dijon a plus le ballon (`414.0` passes réussies par match, `81.2 %`) que Sochaux (`329.2`, `77.0 %`). Dijon construit par sa charnière `Lacroix` – `Diouf` et `Marié` devant elle, avec deux attaquants qui fixent les centraux ; Sochaux défend avec deux milieux devant sa défense et attaque peu dans l'axe (`20 %`).
2. **Duels `1`-contre-`1` sur les ailes** : Dijon attaque un peu plus à droite (`40 %`) avec `Bouleghcha` face à `Dylan Tavares` ; Sochaux attaque à droite (`42 %`) avec `Louicius` et `N'Gatta` face au latéral gauche de Dijon.
3. **Partage exact des buts par phase de jeu (`13` matchs)** :
   - *Dijon* : en attaque (`21` buts), `15` dans le jeu courant, `2` en contre, `1` sur coup de pied arrêté, `1` sur corner, `1` sur penalty, `1` sur action individuelle ; en défense (`20` buts), `15` dans le jeu courant, `2` sur corner, `1` sur coup de pied arrêté, `1` sur coup franc, `1` en contre.
   - *Sochaux* : en attaque (`10` buts), `7` dans le jeu courant, `2` sur corner, `1` sur penalty ; en défense (`18` buts), `14` dans le jeu courant, **`4` en contre**, `0` sur corner.

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et Double notation (`/ 10`)

1. **Verrou `1` — Plancher et plafond de buts** :
   - **Dijon (`1` but, plancher `0`)** : il a marqué dans `5` réceptions sur `6` ; Sochaux a encaissé dans `5` déplacements sur `7`.
   - **Sochaux (`1` but, plancher `0`)** : il n'a pas marqué dans `4` déplacements sur `7`, mais Dijon n'a gardé sa cage inviolée qu'une fois chez lui.
   - *Pourquoi ce nombre de buts et pas un de plus ou de moins* : pourquoi pas `2` pour Dijon ? Il l'a fait `3` fois chez lui sur `6`, mais Sochaux n'a encaissé `2` buts ou plus que `2` fois en `7` déplacements, à Metz (`6e`) et à Reims (`4e`). Pourquoi pas `0` ? Dijon marque presque toujours chez lui et Sochaux concède `6.6` corners par match. Pour Sochaux, pourquoi pas `0` ? Dijon encaisse chez lui dans `5` réceptions sur `6`, et le banc de Sochaux marque après la pause. Pourquoi pas `2` ? Sochaux n'a marqué `2` buts qu'une fois en `7` déplacements (à Metz).
   - *Occasions et buts* : Dijon crée `3.3` grosses occasions par match chez lui, Sochaux `1.3` à l'extérieur. Le but de Dijon repose sur un vrai volume ; celui de Sochaux sur son banc et sur `Louicius`, au-dessus de ses occasions. Avant la pause, Sochaux ne crée presque rien à l'extérieur (`0.30` but attendu en moyenne).
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin** : `0 - 0` à la pause puis `1 - 1`, soit une deuxième mi-temps `1 - 1`. Cela colle : la boussole ajustée met le `0 - 0` à la pause en tête (`36 %`) et `X / X` en deuxième combinaison `MT / Fin` (`18 %`) ; Sochaux finit `4` premières mi-temps sur `7` à `0 - 0` à l'extérieur et ne marque qu'après la pause ; Dijon cède souvent après la pause chez lui (`4 : 6`).
3. **Confrontation avec la boussole (`2` passes)** :
   - *Passe `1` (neutre)* : `0.87 - 0.48` à la pause (`42 / 39 / 20`, `0 - 0` `28 %`), `1.58 - 1.27` au final (`45 / 24 / 31`, les deux marquent `54 %`, `3+` buts `53 %`).
   - *Passe `2` (ajustée)* : `0.78 - 0.40` à la pause (`38 / 45 / 16`, `0 - 0` `36 %`), `1.46 - 1.21` au final (`40 / 28 / 32`, les deux marquent `51 %`, `3+` buts `48 %`). Scores cités : `0 - 0`, `1 - 1`, `0 - 1`, `1 - 0`, `2 - 1`.
   - *Indice d'écart de niveau* : `+1.24` pour Dijon (`1.56 - 1.16` buts attendus, force terrain `0.74`, écart de forme `+1.33`). Source : site de pronostics `vitibet` ; ses pourcentages de victoire ne sont pas repris ici, c'est une source externe de pronostics.
   - *Lecture critique* : la boussole donne Sochaux devant à la pause dans `16 %` des cas ; les faits sont plus nets (`0` but avant la pause en `7` déplacements). L'indice voit un Dijon nettement supérieur ; la boussole met `V1 / V1` en tête (`27 %`) et `X / X` seulement en deuxième (`18 %`) : je garde `1 - 1` comme score central pour une raison précise : les deux équipes marquent avant la pause dans la plupart de leurs matchs, et aucune n'est nettement devant. C'est un choix assumé contre la première place de la boussole.
   - *Visuels liés* : [`Boussole des scores`](planches/14_dijon_vs_sochaux_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/14_dijon_vs_sochaux_07_indice_niveau.png)
4. **Double notation (`/ 10`)** :
   - **Note A — `Lisibilité du score et de l'issue` : `4.0 / 10`** (`1 - 1`, `1 - 0`, `0 - 0` et `2 - 1` sont très proches).
   - **Note B — `Fiabilité de la prédiction causale (Dijon n'est pas mené à la pause)` : `8.5 / 10` — palier `Prédiction limpide`** :
     1. *Cohérence Terrain du jour + `5` derniers matchs* : **`2.0 / 2`** (Dijon jamais mené à la pause chez lui ; Sochaux sans but avant la pause en `7` déplacements et `3` buts avant la pause sur la saison).
     2. *Effectifs et fraîcheur* : **`1.5 / 2`** (aucun absent signalé ; Sochaux a joué à Saint-Dié le `29/11` et s'est qualifié aux tirs au but).
     3. *Alignement Tactique & Conditions* : **`1.5 / 2`** (Sochaux crée `0.30` but attendu avant la pause à l'extérieur ; arbitre qui coupe le jeu ; mais Dijon encaisse avant la pause dans `4` réceptions sur `6`).
     4. *Sécurité Gardiens & Finition* : **`1.5 / 2`** (`Delecroix` irrégulier ; `Louicius` au-dessus de ses occasions).
     5. *Couverture des variantes & vitesse de validation* : **`2.0 / 2`** (`0 - 0`, `1 - 0`, `1 - 1`, `2 - 1` à la pause passent ; seul Sochaux devant à la pause casse la prédiction ; on sait tout à la `45e`).
   - **Condition `H-1`** : vérifier que `Lacroix`, `Marié` et `Delecroix` sont titulaires pour Dijon. Si deux d'entre eux manquent, la note descend sous `7.5`.

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
Dijon a le ballon et les corners ; Sochaux, bas et prudent dans un match haché par l'arbitre, ne sort presque pas avant la pause. Dijon pousse sans forcément concrétiser : pause `0 - 0`, ou `1 - 0` s'il trouve l'ouverture. Après la pause, Dijon marque, puis recule comme souvent chez lui ; Sochaux lance ses entrants et égalise. Issue la plus probable : `1 - 1`, avec `1 - 0` et `0 - 0` très proches.

### 2. Conclusion logique
Le fait le plus solide est la première mi-temps de Sochaux à l'extérieur : `0` but en `7` déplacements, `0` fois devant à la pause, face à un Dijon jamais mené à la pause chez lui. Le vainqueur est plus incertain : Dijon cède souvent après la pause et Sochaux réagit grâce à son banc. Je préfère donc « Dijon n'est pas mené à la pause » à une prédiction sur l'issue. Les `5` visuels vont dans ce sens : `Bouleghcha`, `Diouf` et `Lembezat` sont les mieux notés ([`Top notes`](players_to_watch/14_dijon_vs_sochaux/1_top_rated.png)) ; `Chouchane`, `Lago` et `Tavarès` sont les plus en forme ([`Dynamique`](players_to_watch/14_dijon_vs_sochaux/2_trending.png)) ; `Barka` et `Louicius` marquent au-dessus de leurs occasions ([`Surperformance`](players_to_watch/14_dijon_vs_sochaux/3_overperformers.png)) ; `Lago`, `Chouchane` et `Clairicia` en dessous ([`Sous-performance`](players_to_watch/14_dijon_vs_sochaux/4_underperformers.png)) ; `Chouchane`, `Lembezat` et `Lacroix` créent le plus ([`Créateurs`](players_to_watch/14_dijon_vs_sochaux/5_chance_creators.png)). Leçon de l'index des erreurs (Cause n°12) : la deuxième mi-temps ne s'ajoute pas à la première ; si Dijon mène à la pause, il recule et le banc de Sochaux entre en jeu : je ne prédis donc pas de victoire nette de Dijon.

### 3. Points de fragilité et angles morts
- **Dijon encaisse avant la pause chez lui** (`4` réceptions sur `6`) : un but de Sochaux sur une erreur suffit.
- **Penalty** : `Vincent` siffle énormément de fautes.
- **Feuille de coupe de Sochaux `null`** et onzes officiels inconnus.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués dans ces conditions, Dijon n'est pas mené à la pause environ `8` à `9` fois ; au final, Dijon gagne environ `4` fois, `3` nuls et `3` victoires de Sochaux.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : `0 - 0` à la pause, puis `1 - 1` au final.
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Égalité (0 - 0)`
   - **Score et issue finale** : `Match nul (1 - 1)` *(variantes `1 - 0`, `0 - 0`)*
   - **`MT / Fin`** : `X / X`
   - **`1re MT / 2e MT` séparées** : `X / X`
   - **Lisibilité du rythme inter-mi-temps** : `Moyenne (sensible à un but tardif de 1re MT)`
   - **Rythme corners (observation pure)** : total autour de `9.32` ; `MT / Fin` corners : `V1 / V1` (45 %), `V2 / V2` (17 %) ; `1re MT / 2e MT` corners : `V1 / V1` (32 %), `V2 / V1` (20 %)
3. **Prédiction causale la plus probable** : **Condition et cause** : Sochaux n'a marqué aucun but avant la pause en `7` déplacements et reste sur `5` défaites, face à un Dijon jamais mené à la pause chez lui → **Conséquence** : **`Dijon n'est pas mené à la pause`**.
4. **Double notation (`/ 10`)** :
   - **Note A (`Lisibilité du score et de l'issue`)** : **`4.0 / 10`**
   - **Note B (`Fiabilité de la prédiction causale`)** : **`8.5 / 10` — `Prédiction limpide`** (`2.0 + 1.5 + 1.5 + 1.5 + 2.0`)

`[Claude Opus 5.5 — Claude Code]`
