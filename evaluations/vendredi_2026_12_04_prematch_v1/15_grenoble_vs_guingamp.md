# Analyse pré-match (15) — Grenoble vs Guingamp

- **Compétition** : Ligue 2 (`14e` journée). Contrôle d'éligibilité validé : `13` matchs joués par chaque équipe, dont `6` à domicile pour Grenoble et `6` à l'extérieur pour Guingamp, au-dessus du minimum de `6` matchs et de `3` sur le terrain du jour.
- **Date et coup d'envoi** : vendredi `4 décembre 2026` à `19 h 00` UTC (`20 h 00` à Grenoble).
- **Stade, météo et arbitre** :
  - *Enceinte et trajet* : Stade des Alpes, Grenoble (`20 068` places, pelouse naturelle). Guingamp traverse la France depuis la Bretagne : `773` kilomètres à vol d'oiseau, `957` kilomètres par la route (fichier d'environnement du club).
  - *Météo horaire* : `6.7 °C` à `19 h` UTC, `0` millimètre de pluie, vent quasi nul (`1.1` kilomètre par heure, rafales à `1.4`) (fiche des faits du match). Soirée fraîche et sans vent.
  - *Arbitre* : `Antoine Valnet` (`34` matchs) : `4.18` cartons jaunes par match (moyenne `3.99`), `4` rouges, `9` penalties, `29` fautes sifflées par match (moyenne `27.78`). Arbitre dans la moyenne.
- **État des groupes et compositions (`statut avant H-1`)** : composition officielle : `null`. FotMob ne signale **aucun absent**. La presse du dossier signale l'élimination de Grenoble en Coupe de France : battu `1 - 0` par Nîmes (National `1`) le samedi `28/11`, le club n'a plus que le championnat, et la presse parle d'une « urgence » de victoire pour ce match.
  - **Grenoble (`Olivier Frapolli`, `18e` et dernier avec `11` points, `4-2-3-1` au dernier match)** : groupe complet selon FotMob.
  - **Guingamp (`Sylvain Ripoll`, `13e` avec `14` points, `4-4-2`)** : groupe complet selon FotMob.
- **Planches visuelles et fiches obligatoires inspectées avant rédaction** :
  - Statistiques et faits : [`Faits et tendances`](planches/15_grenoble_vs_guingamp_01_faits_et_tendances.png) · [`Statistiques Grenoble (domicile)`](planches/15_grenoble_vs_guingamp_02_stats_domicile.png) · [`Statistiques Guingamp (extérieur)`](planches/15_grenoble_vs_guingamp_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Grenoble`](planches/15_grenoble_vs_guingamp_04_pression_domicile.png) · [`Pression Guingamp`](planches/15_grenoble_vs_guingamp_05_pression_exterieur.png)
  - Boussole et indice : [`Boussole des scores`](planches/15_grenoble_vs_guingamp_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/15_grenoble_vs_guingamp_07_indice_niveau.png)
  - Réseaux de passes : moyenne sur `6` matchs [`Grenoble`](planches/passing_networks/grenoble/moyenne_6_matchs.png) · [`Guingamp`](planches/passing_networks/guingamp/moyenne_6_matchs.png)
    - *Grenoble, `5` derniers matchs* : [`M-1`](planches/passing_networks/grenoble/M-1_5803322.png) · [`M-2`](planches/passing_networks/grenoble/M-2_5803312.png) · [`M-3`](planches/passing_networks/grenoble/M-3_5803300.png) · [`M-4`](planches/passing_networks/grenoble/M-4_5803296.png) · [`M-5`](planches/passing_networks/grenoble/M-5_5803282.png)
    - *Guingamp, `5` derniers matchs* : [`M-1`](planches/passing_networks/guingamp/M-1_5803318.png) · [`M-2`](planches/passing_networks/guingamp/M-2_5803311.png) · [`M-3`](planches/passing_networks/guingamp/M-3_5803301.png) · [`M-4`](planches/passing_networks/guingamp/M-4_5803291.png) · [`M-5`](planches/passing_networks/guingamp/M-5_5803283.png)
  - Joueurs à surveiller (`5` visuels) : [`Top notes`](players_to_watch/15_grenoble_vs_guingamp/1_top_rated.png) · [`Dynamique`](players_to_watch/15_grenoble_vs_guingamp/2_trending.png) · [`Surperformance`](players_to_watch/15_grenoble_vs_guingamp/3_overperformers.png) · [`Sous-performance`](players_to_watch/15_grenoble_vs_guingamp/4_underperformers.png) · [`Créateurs`](players_to_watch/15_grenoble_vs_guingamp/5_chance_creators.png)
    - *Fiches texte des visuels* : [`1`](players_to_watch/15_grenoble_vs_guingamp/fiche_1_top_rated.md) · [`2`](players_to_watch/15_grenoble_vs_guingamp/fiche_2_trending.md) · [`3`](players_to_watch/15_grenoble_vs_guingamp/fiche_3_overperformers.md) · [`4`](players_to_watch/15_grenoble_vs_guingamp/fiche_4_underperformers.md) · [`5`](players_to_watch/15_grenoble_vs_guingamp/fiche_5_chance_creators.md)
  - Dossier tactique : [`Dossier tactique (5 onglets)`](data_prematch/bundles/15_grenoble_vs_guingamp.md) · Dossier chiffré : [`dossier`](data_prematch/dossiers/15_grenoble_vs_guingamp.md) · Presse : [`articles résumés`](data_prematch/local_press/15_grenoble_vs_guingamp.md)
- **Garantie Double-Aveugle** : analyse sportive pure (`0` cote, `0` référence au marché, `0` conseil de pari).

---

## 0. Lecture d'entraîneur

- **Calendrier** : Grenoble a joué à Nantes le lundi `23/11` (`11` jours sans championnat) ; Guingamp a reçu Rodez le `20/11` (`14` jours). Grenoble a donc joué le `28/11` (élimination à Nîmes) : `6` jours de repos seulement. Les autres matchs de coupe sont `null`. Pour les collecter : `football_match_stats_scraper.py --mode team --team "Grenoble" --all-competitions --last-n 8 --before 2026-12-04T19:00:00Z`, puis la même commande avec `--team "Guingamp"`. Ensuite, Grenoble va au Red Star le `12/12`.
- **Ce que chacun gagne ou risque** : Grenoble est dernier (`11` points, à égalité avec Clermont et Sochaux) et n'a gagné qu'`1` de ses `6` derniers matchs. Guingamp (`13e`, `14` points) n'a que `3` points d'avance sur la zone rouge.
- **Grenoble (`Frapolli`)** : il cherche son système (`4-1-4-1` la plupart du temps, puis `5-3-2`, `4-4-2` et `4-2-3-1` sur les quatre derniers matchs). Il change tard (vers la `67e` à domicile) et son banc pèse peu : à domicile, ses remplaçants n'ont marqué aucun but, contre `4` pour les remplaçants adverses.
  - *Sûr, sauf blessure inconnue* : `Alexandre Olliero` (gardien, `13` titularisations sur `13`), `Maël Corboz` (milieu, `2` buts), `Nesta Zahui` (latéral droit, `13` occasions créées), `Ugo Bonnet` (attaquant, `3` buts, `2` passes décisives). *Probable* : `Christ-Owen Kouassi` et `Aurélien Pelon` en défense centrale, `Yvann Maçon` (côté droit ou gauche selon les matchs), `Lucas Bernadou` au milieu, `Jean-Guy Akpa Akpro`, `Samba Diba`, `Baptiste Mouazan`.
  - *Inconnu* : `Clément Vidal` (défenseur central, `12` titularisations) et `Matthéo Xantippe` (latéral gauche, `11` occasions créées), absents du dernier onze ; raison `null`.
- **Guingamp (`Ripoll`)** : `4-4-2` presque toute la saison. Il change vers la `61e` à l'extérieur ; ses remplaçants y ont marqué `1` but, contre `1` pour les remplaçants adverses.
  - *Sûr, sauf blessure inconnue* : `Adrián Ortolá` (gardien, `13` sur `13`), `Albin Démouchy` (défenseur central), `Dylan Louiserre` (milieu), `Samir Ben Brahim` (milieu ou attaquant côté gauche, `3` buts), `Amine Hemia` (meneur, `15` occasions créées). *Probable* : `Erwin Koffi` (latéral droit), `Donatien Gomis` (défenseur central), `Jérémie Matumona` (latéral gauche), `Amadou Samoura`, `Tom Ducrocq`, `Brandon Bokangu`.
- **Prédiction simple de comparaison** : même onze que le dernier match des deux côtés.

---

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Signal fort : deuxièmes mi-temps animées`
- **Preuve factuelle** :
  - **Grenoble à domicile (`6` matchs)** : `1` victoire, `2` nuls, `3` défaites, `6` buts pour `10` contre. **Première mi-temps** : `2` victoires, `3` nuls, `1` défaite, `3 : 2` (`0 - 0` à la pause dans `3` réceptions). **Deuxième mi-temps** : **`3 : 8`**, **but encaissé après la pause dans `5` réceptions sur `6`**, et au moins un but après la pause dans `5` réceptions sur `6`.
  - **Guingamp à l'extérieur (`6` matchs)** : `1` victoire, `1` nul, `4` défaites, `5` buts pour `9` contre ; il n'a pas marqué dans `3` déplacements. **Première mi-temps** : `2` victoires, `2` nuls, `2` défaites, `3 : 2`. **Deuxième mi-temps** : `2 : 7`, au moins un but après la pause dans `4` déplacements sur `6`.
  - **Saison (`13` matchs chacun)** : Grenoble `3-2-8`, `13 : 23`, **`5 : 16` après la pause**, `9` buts encaissés entre la `76e` et la fin ; Guingamp `4-2-7`, `17 : 21`, `10 : 12` après la pause. **Chacune des deux équipes a vu au moins un but après la pause dans `11` de ses `13` matchs.**

### Ligne 2 — Forme récente (`6` derniers matchs)
- **État du signal** : `Signal léger en faveur de Guingamp`
- **Preuve factuelle** :
  - *Grenoble* : `1` victoire, `0` nul, `5` défaites (`0.50` point par match) : Montpellier `0 - 2`, Boulogne `0 - 2`, Pau `1 - 2`, Dijon `1 - 3`, Reims `3 - 2`, Nantes `0 - 1`.
  - *Guingamp* : `2` victoires, `0` nul, `4` défaites (`1.00` point par match) : Nancy `0 - 1`, Pau `1 - 2`, Clermont `2 - 0`, Saint-Étienne `3 - 0`, Dunkerque `0 - 3`, Rodez `1 - 3`. Deux défaites de suite.

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : uniquement la Ligue 2 `2026/27`. Les matchs de Coupe de France éventuels ne sont pas comptés (feuilles `null`).

### Ligne 4 — Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal équilibré`
- **Preuve factuelle** :
  - *Série domicile de Grenoble (`6` matchs)* : Metz (`6e`, `0 - 0`), Annecy (`8e`, `1 - 2`), Clermont (`16e`, `1 - 1`), Boulogne (`14e`, `0 - 2`), Dijon (`9e`, `1 - 3`), Reims (`4e`, `3 - 2`). Il n'a pas battu les deux équipes du bas reçues (Clermont, Boulogne). Match de référence : **Boulogne (`14e`, `0 - 2`)**, l'adversaire de rang le plus proche de Guingamp (`13e`), avec deux buts encaissés après la `79e`.
  - *Série extérieure de Guingamp (`6` matchs)* : Metz (`6e`, `1 - 2`), Sochaux (`17e`, `0 - 1`), Reims (`4e`, `2 - 2`), Nancy (`2e`, `0 - 1`), Clermont (`16e`, `2 - 0`), Dunkerque (`10e`, `0 - 3`). Match de référence : **Sochaux (`17e`, `0 - 1`)**, l'adversaire de rang le plus proche de Grenoble (`18e`).
  - *Confrontation de la saison* : aucune.

### Ligne 5 — Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Signal modéré`
- **Preuve factuelle** :
  - *Grenoble* : la victoire `3 - 2` contre Reims est flatteuse (`1.21` contre `1.31` buts attendus, `2` tirs après la pause contre `11`) ; la défaite `0 - 1` à Nantes aussi (penalty de `Corboz` raté à la `90e`), mais `Olliero` y a sauvé `+2.03`. En octobre, `Olliero` avait encaissé plus que prévu (`−1.44`, `−0.40`, `−0.86`, `−0.91`), puis `+0.07` contre Reims.
  - *Guingamp* : la défaite `1 - 3` contre Rodez est sévère (`2.10` contre `1.99`) avec un penalty de `Hemia` raté à la `31e`. `Ortolá` alterne (`−0.94` à Dunkerque, `+1.03` contre Rodez). `Hemia` crée beaucoup mais n'a marqué aucun but (`−1.6`) ; `Ben Brahim` marque au-dessus de ses occasions (`+1.4`).

### Ligne 6 — Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Signal neutre`
- **Preuve factuelle** : aucun absent signalé. Chez Grenoble, `Vidal` et `Xantippe`, titulaires habituels, n'étaient pas dans le dernier onze (raison `null`). Onze officiel inconnu.

### Ligne 7 — Production de corners
- **État du signal** : `Signal en faveur de Guingamp`
- **Preuve factuelle** : Grenoble obtient `4.0` corners chez lui (`1.5` avant la pause, `2.5` après) et en concède `5.3`. Guingamp en obtient `3.8` à l'extérieur et en concède `3.2`. Boussole corners : `3.73 - 4.83` (total `8.56`). Grenoble encaisse beaucoup sur corner (`5` buts sur corner, pour `40` tirs de ce type).

---

## 2. Pistes à l'essai appliquées

- **Piste 4 — Scores trompeurs** : la victoire de Grenoble contre Reims cache une deuxième mi-temps subie (`2` tirs contre `11`) ; la défaite de Guingamp contre Rodez cache un penalty raté.
- **Piste 5 — Enchaînement de matchs** : Grenoble a joué sa coupe le `28/11` (`6` jours de repos) ; Guingamp a `14` jours. Fatigue légère, surtout côté Grenoble.
- **Piste 6 — Enjeu réel et moral** : la presse locale reproche à Guingamp un « manque d'envie » sur le terrain (`Ouest-France`, `02/12`) ; l'enjeu est la survie pour les deux équipes, pas un relâchement. Le rachat du club par Cyril Hanouna a été démenti le `24/11`.
- **Piste 17 — Contrecoup moral** : l'élimination de Grenoble en coupe face à un National `1` (`28/11`) s'ajoute à `5` défaites en `6` matchs de championnat : le moral est touché, surtout en début de match.
- **Piste 8 — Météo et arbitre** : `6.7 °C`, sans vent ni pluie. `Valnet` est dans la moyenne. Aucun effet net.
- **Pistes 11, 12 et 21b — Finition** : `Ben Brahim` (`+1.4`), `Démouchy` (`+0.9`) et `Corboz` au-dessus de leurs occasions ; `Hemia` (`−1.6`, `0` but, penalty raté), `Mouazan` (`−0.9`) et `Bokangu` en dessous.
- **Piste 13 — Mécanismes par mi-temps** : Grenoble s'effondre après la pause (`5 : 16` sur la saison, `9` buts encaissés entre la `76e` et la fin) ; Guingamp aussi à l'extérieur (`2 : 7` après la pause). Les deux premières mi-temps sont prudentes, les deuxièmes s'ouvrent.
- **Piste 15 — Corners** : Grenoble encaisse `5` buts sur corner ; Guingamp a marqué `2` buts sur corner et `3` sur coup de pied arrêté.
- **Piste 19 — Mentalité selon le score** : à `0 - 0` à la pause (`4` matchs sur la saison), Grenoble n'a gagné aucune deuxième mi-temps (`1` nul, `3` défaites, `1 : 5`). Quand il mène à la pause (`5` matchs), il gagne `1` deuxième mi-temps, fait `2` nuls et en perd `2` (`2 : 4`). Guingamp à `0 - 0` à la pause à l'extérieur (`2` matchs) a perdu les deux deuxièmes mi-temps (`1 : 3`). À domicile, les remplaçants de Grenoble n'ont marqué aucun but, contre `4` pour les remplaçants adverses ; à l'extérieur, ceux de Guingamp ont marqué `1` but, contre `1` pour les remplaçants adverses.
- **Piste 22 — Associations stables** : Grenoble n'a aucune association forte (meilleure paire `Xantippe` – `Corboz` à `9.7` passes par match, et `Xantippe` n'était pas dans le dernier onze) : équipe instable. Guingamp relance par `Ortolá` – `Démouchy` (`21.0`).
- **Piste 25 et Piste 35 — Profil des entraîneurs** : `Frapolli` change de système presque à chaque match et change tard ; `Ripoll` garde son `4-4-2`. Voir la section `0`.
- **Piste 29 — Régime de 1re mi-temps** :
  - *Grenoble « verrou frais (`0 - 0` fréquent) »* : `0 - 0` à la pause dans `3` réceptions sur `6`.
  - *Guingamp « équilibré »* : `0 - 0` à la pause dans `2` déplacements sur `6`.
- **Piste 34 — Corners (observation)** : total `8.56`, avec plus de corners après la pause.
- **Pistes non déclenchées** : `1` (aucune défense recomposée connue, hors question `Vidal`), `2` (aucune confrontation récente), `3` (aucun joueur irremplaçable absent), `7` (aucun nouvel entraîneur), `9` et `10` (pas un match européen), `16` (pas de `5-4-1` attendu), `18` (aucun verrouillage `1`-contre-`1` net), `20` et `21a` (aucune charge ni menace de suspension connue), `23` (pas de domination stérile attendue), `24` (un `0 - 0` final est rare des deux côtés), `26` à `28` (pas une coupe), `30` à `33` (rien de précis dans les données).

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Grenoble (`1` victoire, `0` nul, `4` défaites)
1. **`M-1` (`23/11`, Ext. à Nantes `0 - 1`, `0 - 0` MT)** : but encaissé à la `47e` ; à onze contre dix dès la `57e`, penalty de `Corboz` raté à la `90e` ; `Olliero` `+2.03`.
2. **`M-2` (`06/11`, Dom. vs Reims `3 - 2`, `2 - 1` MT)** : `Corboz` (`4e`), `Bonnet` (`45+2`), `Corboz` (`84e`) ; dominé après la pause (`2` tirs contre `11`).
3. **`M-3` (`30/10`, Dom. vs Dijon `1 - 3`, `0 - 1` MT)** : deux buts encaissés, `Bonnet` réduit l'écart (`83e`), troisième but à la `90+5`.
4. **`M-4` (`23/10`, Ext. à Pau `1 - 2`, `1 - 0` MT)** : `Bonnet` ouvre (`31e`), renversé à la `77e` et à la `89e`.
5. **`M-5` (`16/10`, Dom. vs Boulogne `0 - 2`, `0 - 0` MT)** : deux buts encaissés à la `79e` et à la `90+2`.

#### Guingamp (`2` victoires, `0` nul, `3` défaites)
1. **`M-1` (`20/11`, Dom. vs Rodez `1 - 3`, `1 - 1` MT)** : `Démouchy` égalise (`24e`), penalty de `Hemia` raté (`31e`), deux buts encaissés après la pause (`70e`, `88e`).
2. **`M-2` (`06/11`, Ext. à Dunkerque `0 - 3`, `0 - 1` MT)** : battu nettement après la pause (`1.94` but attendu concédé).
3. **`M-3` (`31/10`, Dom. vs Saint-Étienne `3 - 0`, `1 - 0` MT)** : `Kielt` (`37e`), `Averlant` (`50e`), `Samoura` (`85e`) contre le leader.
4. **`M-4` (`23/10`, Ext. à Clermont `2 - 0`, `2 - 0` MT)** : doublé de `Ben Brahim` (`24e`, `29e`).
5. **`M-5` (`16/10`, Dom. vs Pau `1 - 2`, `0 - 2` MT)** : mené `0 - 2`, `Averlant` réduit l'écart (`75e`).

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui | Dynamiques qui S'ARRÊTENT aujourd'hui |
|---|---|
| **Grenoble craque après la pause** (`5 : 16` sur la saison, `9` buts encaissés après la `75e`). | **La victoire de Grenoble contre Reims** : obtenue en subissant ; elle ne change pas la tendance. |
| **Deuxièmes mi-temps animées des deux côtés** (`11` matchs sur `13` chacun avec but après la pause). | **Les grosses victoires de Guingamp en octobre** (`2 - 0`, `3 - 0`) : suivies de deux défaites nettes. |
| **`Hemia` crée sans marquer** (`0` but, `15` occasions créées). | |

### C. Analyse Tactique (`Systèmes, duels 1-contre-1 et partage des buts par phase de jeu`)
1. **Confrontation des structures (`4-2-3-1` vs `4-4-2`)** : Guingamp a nettement plus le ballon (`393.5` passes réussies par match, `82.6 %`) que Grenoble (`288.8`, `79.0 %`). Les deux attaquent surtout à gauche (`42 %` chacun) et peu dans l'axe (`19 %`). Guingamp passe par `Hemia` (`71.3` ballons par match) et `Matumona` (`74.2`) ; Grenoble par `Corboz`.
2. **Duels `1`-contre-`1` sur les ailes** : chaque côté gauche offensif affronte le latéral droit adverse : `Ben Brahim` (Guingamp) contre `Zahui` (Grenoble), qui monte beaucoup (`13` occasions créées) ; de l'autre côté, l'ailier gauche de Grenoble contre `Koffi`, latéral droit et créateur de Guingamp.
3. **Partage exact des buts par phase de jeu (`13` matchs)** :
   - *Grenoble* : en attaque (`13` buts), `7` dans le jeu courant, `3` en contre, `2` sur corner et `1` but contre son camp d'un adversaire (`0` penalty marqué sur `1`) ; en défense (`23` buts), `14` dans le jeu courant, **`5` sur corner**, `3` en contre, `1` sur coup de pied arrêté.
   - *Guingamp* : en attaque (`17` buts), `10` dans le jeu courant, `3` sur coup de pied arrêté, `2` sur corner, `2` en contre (`0` penalty marqué sur `2`) ; en défense (`21` buts), `15` dans le jeu courant, `2` en contre, `2` sur corner, `1` sur penalty, `1` sur coup de pied arrêté.

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et Double notation (`/ 10`)

1. **Verrou `1` — Plancher et plafond de buts** :
   - **Grenoble (`1` but, plancher `0`)** : il a marqué dans `4` réceptions sur `6` ; Guingamp a encaissé dans `5` déplacements sur `6`.
   - **Guingamp (`1` but, plancher `0`)** : il n'a marqué que dans `3` déplacements sur `6`, mais Grenoble encaisse après la pause presque à chaque réception.
   - *Pourquoi ce nombre de buts et pas un de plus ou de moins* : pourquoi pas `2` pour Grenoble ? Il ne l'a fait qu'une fois chez lui (Reims) et crée `1.3` grosse occasion par match. Pourquoi pas `0` ? Guingamp encaisse après la pause à l'extérieur (`7` buts en `6` deuxièmes mi-temps). Pour Guingamp, pourquoi pas `2` ? Il ne l'a fait que `2` fois en `6` déplacements, et `Hemia` ne marque pas. Pourquoi pas `0` ? Grenoble a encaissé dans `5` réceptions sur `6`, souvent en fin de match et sur corner.
   - *Occasions et buts* : Guingamp crée plus (`2.5` grosses occasions par match à l'extérieur, `2.2` concédées par Grenoble chez lui) mais finit mal (`Hemia` `−1.6`, deux penalties ratés sur la saison). Grenoble ne crée presque rien (`1.3`) ; ses buts viennent de `Corboz` et `Bonnet`. Le volume de buts après la pause vient surtout des défaillances de fin de match, pas de la qualité des attaques.
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin** : `0 - 0` à la pause puis `1 - 1`, soit une deuxième mi-temps `1 - 1`. Cela colle : la boussole met le `0 - 0` à la pause en tête (`37 %` ajusté) et la deuxième mi-temps plus chargée (`0.79 - 1.02`) ; Grenoble finit `3` premières mi-temps sur `6` à `0 - 0` chez lui et craque après ; Guingamp encaisse aussi après la pause à l'extérieur.
3. **Confrontation avec la boussole (`2` passes)** :
   - *Passe `1` (neutre)* : `0.51 - 0.38` à la pause (`29 / 50 / 21`, `0 - 0` `43 %`), `1.37 - 1.41` au final (`37 / 25 / 38`, les deux marquent `53 %`, `3+` buts `51 %`).
   - *Passe `2` (ajustée)* : `0.56 - 0.46` à la pause (`30 / 46 / 23`, `0 - 0` `37 %`), `1.36 - 1.48` au final (`36 / 24 / 40`, les deux marquent `54 %`, `3+` buts `53 %`). Scores cités : `1 - 1`, `1 - 0`, `0 - 1`, `1 - 2`, `2 - 1`.
   - *Indice d'écart de niveau* : `−0.36` pour Grenoble, donc un léger avantage à Guingamp (`1.26 - 1.39` buts attendus, force terrain `0.00`, écart de forme `−0.83`). Source : site de pronostics `vitibet` ; ses pourcentages de victoire ne sont pas repris ici, c'est une source externe de pronostics.
   - *Lecture critique* : la boussole attend environ `1.8` but après la pause, soit une deuxième mi-temps sans but dans environ `16 %` des cas ; les deux équipes sont exactement à ce niveau (`2` matchs sur `13` chacune sans but après la pause). Le vainqueur est un pile ou face.
   - *Visuels liés* : [`Boussole des scores`](planches/15_grenoble_vs_guingamp_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/15_grenoble_vs_guingamp_07_indice_niveau.png)
4. **Double notation (`/ 10`)** :
   - **Note A — `Lisibilité du score et de l'issue` : `3.5 / 10`** (`1 - 1`, `1 - 0`, `0 - 1`, `1 - 2` et `2 - 1` sont presque à égalité).
   - **Note B — `Fiabilité de la prédiction causale (au moins un but après la pause)` : `8.0 / 10` — palier `Prédiction limpide`** :
     1. *Cohérence Terrain du jour + `5` derniers matchs* : **`2.0 / 2`** (`11` matchs sur `13` de chaque côté ; `5` réceptions sur `6` pour Grenoble ; les `5` derniers matchs de Grenoble aussi).
     2. *Effectifs et fraîcheur* : **`1.5 / 2`** (aucun absent signalé ; défense de Grenoble changeante, `Vidal` incertain).
     3. *Alignement Tactique & Conditions* : **`1.5 / 2`** (Grenoble change tard et son banc ne marque pas, Guingamp a le ballon ; soirée calme ; mais deux attaques peu efficaces).
     4. *Sécurité Gardiens & Finition* : **`1.5 / 2`** (`Olliero` a sauvé Grenoble à Nantes et peut recommencer ; `Hemia` ne marque pas).
     5. *Couverture des variantes & vitesse de validation* : **`1.5 / 2`** (n'importe quel but après la pause, pour l'une ou l'autre équipe, valide ; seule une deuxième mi-temps sans but la casse ; mais la validation peut attendre la fin).
   - **Condition `H-1`** : vérifier que les gardiens `Olliero` et `Ortolá` sont titulaires et qu'aucune des deux équipes n'aligne un bloc à cinq derrière. Si Grenoble revient à `5-3-2`, la note descend à `7.5`.

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
Guingamp a le ballon et passe par `Hemia` ; Grenoble, prudent chez lui, tient la première mi-temps comme souvent. Pause `0 - 0`. Après la pause, le match s'ouvre : Guingamp marque, sur coup de pied arrêté ou par `Ben Brahim`, Grenoble se découvre et répond par `Bonnet` ou `Corboz`. Issue la plus probable : `1 - 1`, avec `0 - 1` et `1 - 2` très proches.

### 2. Conclusion logique
Le fait le plus solide est la deuxième mi-temps : Grenoble craque presque toujours après la pause (`5 : 16` sur la saison), Guingamp encaisse aussi après la pause à l'extérieur, et chacune a vu au moins un but après la pause dans `11` de ses `13` matchs. Le vainqueur, lui, est un pile ou face. Je préfère donc « au moins un but après la pause » à une prédiction sur l'issue. Les `5` visuels vont dans ce sens : `Ben Brahim`, `Corboz` et `Koffi` sont les mieux notés ([`Top notes`](players_to_watch/15_grenoble_vs_guingamp/1_top_rated.png)) ; `Hemia`, `Bonnet` et `Corboz` sont les plus en forme ([`Dynamique`](players_to_watch/15_grenoble_vs_guingamp/2_trending.png)) ; `Ben Brahim`, `Démouchy` et `Corboz` marquent au-dessus de leurs occasions ([`Surperformance`](players_to_watch/15_grenoble_vs_guingamp/3_overperformers.png)) ; `Hemia`, `Mouazan` et `Bokangu` en dessous ([`Sous-performance`](players_to_watch/15_grenoble_vs_guingamp/4_underperformers.png)) ; `Hemia`, `Koffi` et `Akpa Akpro` créent le plus ([`Créateurs`](players_to_watch/15_grenoble_vs_guingamp/5_chance_creators.png)). Leçon de l'index des erreurs (Cause n°14) : il ne faut pas lisser la deuxième mi-temps en `1 - 0` ou `1 - 1` par défaut ; ici, la deuxième mi-temps chargée vient d'une cause précise, l'usure de Grenoble et un banc qui ne marque pas.

### 3. Points de fragilité et angles morts
- **Deux attaques peu efficaces** : Grenoble crée très peu, Guingamp rate beaucoup.
- **`Olliero`** peut refaire le match de Nantes (`+2.03`).
- **Grenoble revenu à cinq derrière** fermerait davantage le match.
- **Feuilles de coupe `null`** et onzes officiels inconnus.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués dans ces conditions, il y a au moins un but après la pause environ `8` fois ; au final, environ `3` victoires de Grenoble, `3` nuls et `4` victoires de Guingamp.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : `0 - 0` à la pause, puis `1 - 1` au final.
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Égalité (0 - 0)`
   - **Score et issue finale** : `Match nul (1 - 1)` *(variantes `0 - 1`, `1 - 2`)*
   - **`MT / Fin`** : `X / X` *(4e combinaison de la boussole : choix assumé, voir section 4)*
   - **`1re MT / 2e MT` séparées** : `X / X` *(4e combinaison de la boussole : choix assumé)*
   - **Lisibilité du rythme inter-mi-temps** : `Faible — bascule ouverte (indicatif)`
   - **Rythme corners (observation pure)** : total autour de `8.56` ; `MT / Fin` corners : `V2 / V2` (39 %), `V1 / V1` (19 %) ; `1re MT / 2e MT` corners : `V2 / V2` (25 %), `V2 / V1` (17 %)
3. **Prédiction causale la plus probable** : **Condition et cause** : Grenoble encaisse après la pause dans `5` réceptions sur `6` (`5 : 16` sur la saison) avec un banc qui ne marque pas, Guingamp encaisse aussi après la pause à l'extérieur, et les deux ont vu un but après la pause dans `11` matchs sur `13` → **Conséquence** : **`Au moins un but en deuxième mi-temps`**.
4. **Double notation (`/ 10`)** :
   - **Note A (`Lisibilité du score et de l'issue`)** : **`3.5 / 10`**
   - **Note B (`Fiabilité de la prédiction causale`)** : **`8.0 / 10` — `Prédiction limpide`** (`2.0 + 1.5 + 1.5 + 1.5 + 1.5`)

`[Claude Opus 5.5 — Claude Code]`
