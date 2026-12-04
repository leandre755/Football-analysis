# Analyse pré-match (12) — Boulogne vs Pau

- **Compétition** : Ligue 2 (`14e` journée). Contrôle d'éligibilité validé : `13` matchs joués par chaque équipe, dont `6` à domicile pour Boulogne et `6` à l'extérieur pour Pau, au-dessus du minimum de `6` matchs et de `3` sur le terrain du jour.
- **Date et coup d'envoi** : vendredi `4 décembre 2026` à `19 h 00` UTC (`20 h 00` à Boulogne-sur-Mer).
- **Stade, météo et arbitre** :
  - *Enceinte et trajet* : Stade de la Libération, Boulogne-sur-Mer (`15 242` places, pelouse naturelle). Pau traverse la France : `838` kilomètres à vol d'oiseau, `1 048` kilomètres par la route (fichier d'environnement du club).
  - *Météo horaire* : `8.5 °C` à `19 h` UTC, `0` millimètre de pluie, vent de `5` kilomètres par heure, rafales à `10.4` (fiche des faits du match). Soirée douce pour la saison, sans vent.
  - *Arbitre* : `Pierre Retail` (`6` matchs seulement) : `3.83` cartons jaunes par match (moyenne `3.99`), `1` rouge, `0` penalty, `29.17` fautes sifflées par match (moyenne `27.78`). Petit échantillon.
- **État des groupes et compositions (`statut avant H-1`)** : composition officielle : `null`. FotMob ne signale **aucun absent**. La presse paloise du `03/12` décrit Boulogne comme « solide défensivement mais peu efficace offensivement », habitué aux nuls (`7` en `13` journées, dont `4` en `6` réceptions).
  - **Boulogne (`Fabien Dagneaux`, `14e` avec `13` points, `5-3-2`)** : groupe complet selon FotMob.
  - **Pau (`Thierry Debès`, `5e` avec `20` points, `5-3-2`)** : groupe complet selon FotMob. `Anthony Briançon` (défenseur central) a été expulsé contre Nantes le `07/11` et n'a pas joué le `20/11` ; son retour est `Inconnu`.
- **Planches visuelles et fiches obligatoires inspectées avant rédaction** :
  - Statistiques et faits : [`Faits et tendances`](planches/12_boulogne_vs_pau_01_faits_et_tendances.png) · [`Statistiques Boulogne (domicile)`](planches/12_boulogne_vs_pau_02_stats_domicile.png) · [`Statistiques Pau (extérieur)`](planches/12_boulogne_vs_pau_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Boulogne`](planches/12_boulogne_vs_pau_04_pression_domicile.png) · [`Pression Pau`](planches/12_boulogne_vs_pau_05_pression_exterieur.png)
  - Boussole et indice : [`Boussole des scores`](planches/12_boulogne_vs_pau_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/12_boulogne_vs_pau_07_indice_niveau.png)
  - Réseaux de passes : moyenne sur `6` matchs [`Boulogne`](planches/passing_networks/boulogne/moyenne_6_matchs.png) · [`Pau`](planches/passing_networks/pau/moyenne_6_matchs.png)
    - *Boulogne, `5` derniers matchs* : [`M-1`](planches/passing_networks/boulogne/M-1_5803320.png) · [`M-2`](planches/passing_networks/boulogne/M-2_5803308.png) · [`M-3`](planches/passing_networks/boulogne/M-3_5803302.png) · [`M-4`](planches/passing_networks/boulogne/M-4_5803290.png) · [`M-5`](planches/passing_networks/boulogne/M-5_5803282.png)
    - *Pau, `5` derniers matchs* : [`M-1`](planches/passing_networks/pau/M-1_5803323.png) · [`M-2`](planches/passing_networks/pau/M-2_5803315.png) · [`M-3`](planches/passing_networks/pau/M-3_5803303.png) · [`M-4`](planches/passing_networks/pau/M-4_5803296.png) · [`M-5`](planches/passing_networks/pau/M-5_5803283.png)
  - Joueurs à surveiller (`5` visuels) : [`Top notes`](players_to_watch/12_boulogne_vs_pau/1_top_rated.png) · [`Dynamique`](players_to_watch/12_boulogne_vs_pau/2_trending.png) · [`Surperformance`](players_to_watch/12_boulogne_vs_pau/3_overperformers.png) · [`Sous-performance`](players_to_watch/12_boulogne_vs_pau/4_underperformers.png) · [`Créateurs`](players_to_watch/12_boulogne_vs_pau/5_chance_creators.png)
    - *Fiches texte des visuels* : [`1`](players_to_watch/12_boulogne_vs_pau/fiche_1_top_rated.md) · [`2`](players_to_watch/12_boulogne_vs_pau/fiche_2_trending.md) · [`3`](players_to_watch/12_boulogne_vs_pau/fiche_3_overperformers.md) · [`4`](players_to_watch/12_boulogne_vs_pau/fiche_4_underperformers.md) · [`5`](players_to_watch/12_boulogne_vs_pau/fiche_5_chance_creators.md)
  - Dossier tactique : [`Dossier tactique (5 onglets)`](data_prematch/bundles/12_boulogne_vs_pau.md) · Dossier chiffré : [`dossier`](data_prematch/dossiers/12_boulogne_vs_pau.md) · Presse : [`articles résumés`](data_prematch/local_press/12_boulogne_vs_pau.md)
- **Garantie Double-Aveugle** : analyse sportive pure (`0` cote, `0` référence au marché, `0` conseil de pari).

---

## 0. Lecture d'entraîneur

- **Calendrier** : les deux équipes ont joué le `20/11` (Boulogne à Metz `1 - 2`, Pau au Red Star `1 - 2`) : environ `14` jours sans championnat. Un tour de Coupe de France a pu se jouer entre-temps : feuilles `null`. Pour les collecter : `football_match_stats_scraper.py --mode team --team "Boulogne" --all-competitions --last-n 8 --before 2026-12-04T19:00:00Z`, puis la même commande avec `--team "Pau"`. Ensuite, Boulogne reçoit Rodez le `11/12` et Pau reçoit Saint-Étienne le `12/12`.
- **Ce que chacun gagne ou risque** : Pau (`5e`, `20` points) est à égalité de points avec Metz et le Red Star, à `1` point de Reims (`4e`) : une victoire le rapproche du haut. Boulogne (`14e`, `13` points) n'a que `2` points d'avance sur les trois derniers (`11` points).
- **Boulogne (`Dagneaux`)** : défense à cinq (`5-3-2`, parfois `3-1-4-2` quand il a le ballon). Il change tard (vers la `66e`) et ses remplaçants n'ont marqué aucun but à domicile, les remplaçants adverses non plus.
  - *Sûr, sauf blessure inconnue* : `Blondy Nna Noukeu` (gardien, `13` titularisations sur `13`), `Antoine Kerriou` (défenseur central, `13` sur `13`), `Adrien Pinot` (défenseur central), `Noah Fatar` (piston droit), `Julien Boyer` (piston gauche), `Nolan Binet` (milieu), `Abdel Hbouch` (attaquant qui décroche, `3` buts, `16` occasions créées). *Probable* : `Mathieu Mion` en défense, `Sonny Duflos` et `Joffrey Bultel` au milieu, `Théo Epailly` devant.
  - *Inconnu* : **si `Demba Thiam` revient** (défenseur, `10` titularisations, expulsé le `30/10`, sur le banc selon FotMob), la défense à cinq retrouve un titulaire habituel ; sinon `Mion` reste. `Fatar` et `Boyer` jouent pistons en `5-3-2` et ailiers en `3-1-4-2`.
- **Pau (`Debès`)** : `5-3-2` dans `12` matchs sur `13`, défense à trois et pistons. Il change tôt à l'extérieur (vers la `57e`) ; ses remplaçants y ont marqué `2` buts, contre `2` pour les remplaçants adverses.
  - *Sûr, sauf blessure inconnue* : `Brice Maubleu` (gardien, `13` sur `13`), `Gaëtan Paquiez` et `Axel Bamba` (défenseurs centraux), `Jessy Benet` (milieu créateur, `23` occasions créées), `Cheikh Fall` (milieu, `3` buts), `Hacène Benali` (attaquant, `3` buts). *Probable* : `Mathys Tourraine` (piston gauche), `Lorenzo Rajot` (milieu central), `Souleymane Basse`, `Babacar Leye` (`4` buts).
  - *Inconnu* : `Tom Pouilly` (piston droit, `10` titularisations, `17` occasions créées) n'a plus joué depuis le `23/10` ; raison `null`. Sans lui, le côté droit de Pau perd son premier centreur.
  - *Inconnu* : **si `Briançon` revient**, Pau retrouve son défenseur central qui relance le plus (`18.8` passes par match avec `Paquiez`) ; **sinon**, `Axel Dodote` reste en défense, comme le `20/11`.
- **Prédiction simple de comparaison** : même onze que le dernier match des deux côtés.

---

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Signal de match fermé`
- **Preuve factuelle** :
  - **Boulogne à domicile (`6` matchs)** : `1` victoire, `4` nuls, `1` défaite, `7` buts pour `5` contre. **Jamais plus de `3` buts dans un match chez lui** (`0`, `2`, `2`, `3`, `2`, `3`). **Première mi-temps** : `3` victoires, `2` nuls, `1` défaite, `3 : 1`. **Deuxième mi-temps** : `4 : 4`.
  - **Pau à l'extérieur (`6` matchs)** : `3` victoires, `1` nul, `2` défaites, `9` buts pour `7` contre. **Première mi-temps** : `3` victoires, `2` nuls, `1` défaite, `5 : 2`, dont `3` buts dans le premier quart d'heure. **Deuxième mi-temps** : `4 : 5`, **but encaissé après la pause dans `5` déplacements sur `6`**.
  - **Saison (`13` matchs chacun)** : Boulogne `2-7-4`, `11 : 10`, **jamais plus de `3` buts dans un de ses `13` matchs**, jamais `3` buts encaissés, `6` fois `0 - 0` à la pause ; Pau `6-2-5`, `17 : 15`, `3` matchs à `4` buts ou plus (Rodez `2 - 2`, Laval `3 - 2`, Metz `3 - 1`).

### Ligne 2 — Forme récente (`6` derniers matchs)
- **État du signal** : `Signal en faveur de Pau, à nuancer`
- **Preuve factuelle** :
  - *Boulogne* : `2` victoires, `2` nuls, `2` défaites (`1.33` point par match) : Sochaux `1 - 1`, Grenoble `2 - 0`, Reims `1 - 1`, Laval `0 - 1`, Annecy `3 - 0`, Metz `1 - 2`.
  - *Pau* : `4` victoires, `0` nul, `2` défaites (`2.00` points par match) : Laval `3 - 2`, Guingamp `2 - 1`, Grenoble `2 - 1`, Metz `3 - 1`, Nantes `0 - 2`, Red Star `1 - 2`. **Il reste sur deux défaites.**

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : uniquement la Ligue 2 `2026/27`. Les matchs de Coupe de France éventuels ne sont pas comptés (feuilles `null`).

### Ligne 4 — Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal équilibré`
- **Preuve factuelle** :
  - *Série domicile de Boulogne (`6` matchs)* : Nancy (`2e`, `0 - 0`), Red Star (`7e`, `1 - 1`), Dijon (`9e`, `1 - 1`), Nantes (`12e`, `1 - 2`), Reims (`4e`, `1 - 1`), Annecy (`8e`, `3 - 0`). Il a tenu tête aux équipes du haut (`0 - 0` contre Nancy, `1 - 1` contre Reims). Match de référence : **Reims (`4e`, `1 - 1`)**, l'adversaire de rang le plus proche de Pau (`5e`).
  - *Série extérieure de Pau (`6` matchs)* : Dijon (`9e`, `1 - 0`), Rodez (`11e`, `2 - 2`), Montpellier (`3e`, `0 - 1`), Guingamp (`13e`, `2 - 1`), Metz (`6e`, `3 - 1`), Red Star (`7e`, `1 - 2`). Match de référence : **Guingamp (`13e`, `2 - 1`)**, l'adversaire de rang le plus proche de Boulogne (`14e`).
  - *Confrontation de la saison* : aucune.

### Ligne 5 — Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Signal neutre`
- **Preuve factuelle** :
  - *Boulogne* : le `3 - 0` contre Annecy est plus large que le jeu (`1.28` contre `0.56` buts attendus). `Nna Noukeu` a été excellent en début de saison (`+1.57`, `+1.49`) mais est moins décisif depuis (`−0.80`, `−0.80`, `+0.29`, `−0.23` sur ses quatre derniers matchs). `Hbouch` marque moins que ses occasions sur ses `5` derniers matchs (`−0.6`), `Pinot` plus (`+0.8`).
  - *Pau* : la victoire `2 - 1` à Guingamp est flatteuse (`0.61` contre `2.00`). `Maubleu` est régulier, un peu en dessous récemment (`−0.08`, `−0.48`, `−0.15`). `Cheikh Fall` marque bien au-dessus de ses occasions (`+1.7`) ; `Leye` et `Benet` en dessous (`−0.8` chacun).

### Ligne 6 — Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Signal neutre`
- **Preuve factuelle** : aucun absent signalé. Une question : le retour de `Briançon` dans la défense de Pau. Onze officiel inconnu.

### Ligne 7 — Production de corners
- **État du signal** : `Signal en faveur de Pau avant la pause`
- **Preuve factuelle** : Boulogne obtient `3.7` corners chez lui et en concède `5.3`. Pau en obtient `3.7` à l'extérieur, dont `2.5` avant la pause et `1.2` après, et en concède `5.8`. Pau a marqué **`5` buts sur corner** cette saison. Boussole corners : `4.96 - 4.65` (total `9.61`), avec Pau devant avant la pause (`2.25 - 2.67`).

---

## 2. Pistes à l'essai appliquées

- **Piste 4 — Scores trompeurs** : le `3 - 0` de Boulogne contre Annecy et le `2 - 1` de Pau à Guingamp sont plus larges ou plus heureux que le jeu.
- **Piste 5 — Enchaînement de matchs** : deux semaines sans championnat des deux côtés ; pas de fatigue attendue.
- **Piste 8 — Météo et arbitre** : `8.5 °C`, sans vent ni pluie ; `Retail` siffle beaucoup de fautes (`29.17` par match) mais n'a donné aucun penalty en `6` matchs. Peu d'effet attendu sur les buts.
- **Pistes 11, 12 et 21b — Finition** : `Fall` (`+1.7`) et `Pinot` (`+0.8`) au-dessus de leurs occasions ; `Hbouch` (`−0.6`), `Leye` et `Benet` (`−0.8`) en dessous sur leurs `5` derniers matchs. Les deux attaques ne créent pas beaucoup : Boulogne `2.5` grosses occasions par match chez lui, Pau `2.5` à l'extérieur.
- **Piste 13 — Mécanismes par mi-temps** : Pau frappe tôt à l'extérieur (`3` buts dans le premier quart d'heure) puis encaisse après la pause (`5` déplacements sur `6`). Boulogne marque avant la pause chez lui (`3 : 1`).
- **Piste 15 — Corners** : Pau marque sur corner (`5` buts) et obtient surtout ses corners avant la pause ; Boulogne concède `5.3` corners par match chez lui mais n'a encaissé qu'`1` but sur corner.
- **Piste 19 — Mentalité selon le score** : quand Pau mène à la pause à l'extérieur (`3` matchs), il gagne `1` fois et perd `2` deuxièmes mi-temps (`2 : 3`) ; il ne tient pas ses avances. Quand Boulogne mène à la pause chez lui (`3` matchs), il gagne `1` deuxième mi-temps et en perd `2` (`2 : 2`). Les remplaçants de Boulogne n'ont marqué aucun but à domicile, les remplaçants adverses non plus ; ceux de Pau ont marqué `2` buts à l'extérieur, contre `2` pour les remplaçants adverses.
- **Piste 22 — Associations stables** : Boulogne relance par `Kerriou` – `Nna Noukeu` (`15.8` passes par match) ; Pau par `Briançon` – `Paquiez` (`18.8`), association cassée si `Briançon` ne revient pas.
- **Piste 23 — Frein aux corners** : Pau obtient deux fois moins de corners après la pause qu'avant (`1.2` contre `2.5`) : il gère.
- **Piste 24 — Mécanisme d'un `0 - 0`** : Boulogne a fini `0 - 0` contre Nancy chez lui et compte `7` nuls ; deux défenses à cinq. Le `0 - 0` final est possible, mais Pau a marqué dans `5` déplacements sur `6`.
- **Piste 25 et Piste 35 — Profil des entraîneurs** : `Dagneaux` garde son bloc à cinq et change tard ; `Debès` change tôt et s'appuie sur son banc. Voir la section `0`.
- **Piste 29 — Régime de 1re mi-temps** : les deux sont classés « équilibrés ». Boulogne a fini `2` premières mi-temps sur `6` à `0 - 0` chez lui, Pau `2` sur `6` à l'extérieur.
- **Piste 34 — Corners (observation)** : total `9.61`.
- **Pistes non déclenchées** : `1` (aucune défense recomposée connue, hors question `Briançon`), `2` (aucune confrontation récente), `6` (enjeu sportif normal, aucun relâchement ni conflit), `9` et `10` (pas un match européen), `3` (aucun joueur irremplaçable absent), `7` (aucun nouvel entraîneur), `14` (presse sans conflit ni facteur de bascule), `16` (les deux jouent déjà à cinq derrière), `17` (pas d'objectif majeur perdu), `18` (aucun verrouillage `1`-contre-`1` net), `20` et `21a` (aucune charge ni menace de suspension connue), `26` à `28` (pas une coupe), `30` à `33` (rien de précis dans les données).

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Boulogne (`2` victoires, `1` nul, `2` défaites)
1. **`M-1` (`20/11`, Ext. à Metz `1 - 2`, `1 - 1` MT)** : `Fatar` ouvre (`27e`), Metz égalise à la `43e` puis gagne à la `88e`, alors qu'il jouait à dix depuis la `81e`.
2. **`M-2` (`06/11`, Dom. vs Annecy `3 - 0`, `1 - 0` MT)** : `Pinot` (`11e`), `Lecolier` (`72e`, entré), `Boyer` (`85e`) ; victoire plus large que le jeu.
3. **`M-3` (`30/10`, Ext. à Laval `0 - 1`, `0 - 1` MT)** : but encaissé à la `34e`, `Thiam` expulsé à la `43e`.
4. **`M-4` (`26/10`, Dom. vs Reims `1 - 1`, `1 - 0` MT)** : `Duflos` (`35e`), égalisation de Reims à la `84e`.
5. **`M-5` (`16/10`, Ext. à Grenoble `2 - 0`, `0 - 0` MT)** : `Binet` (`79e`), `Hbouch` (`90+2`).

#### Pau (`3` victoires, `0` nul, `2` défaites)
1. **`M-1` (`20/11`, Ext. au Red Star `1 - 2`, `0 - 1` MT)** : mené à la `22e`, `Sebas` égalise (`68e`, entré), but encaissé à la `90+11`.
2. **`M-2` (`07/11`, Dom. vs Nantes `0 - 2`, `0 - 1` MT)** : penalty encaissé (`28e`), `Briançon` expulsé à la `55e`.
3. **`M-3` (`30/10`, Ext. à Metz `3 - 1`, `1 - 0` MT)** : doublé de `Fall` (`11e`, `64e`), `Benali` (`68e`), penalty de `Benet` raté à la `18e`.
4. **`M-4` (`23/10`, Dom. vs Grenoble `2 - 1`, `0 - 1` MT)** : mené, renversé par `Benali` (`77e`, passe de `Sebas`, entré) et `Rajot` (`89e`, entré).
5. **`M-5` (`16/10`, Ext. à Guingamp `2 - 1`, `2 - 0` MT)** : `Fall` (`6e`), `Brahimi` (`33e`), puis dominé après la pause.

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui | Dynamiques qui S'ARRÊTENT aujourd'hui |
|---|---|
| **Matchs de Boulogne pauvres en buts** (jamais plus de `3` en `13` matchs). | **La série de victoires de Pau** (`5` de suite, de mi-septembre à fin octobre) : il reste sur deux défaites. |
| **Pau encaisse après la pause à l'extérieur** (`5` déplacements sur `6`). | **Le `3 - 0` contre Annecy** : exception dans la saison de Boulogne, plus large que le jeu. |
| **Pau dangereux sur corner** (`5` buts) et tôt dans les matchs. | |

### C. Analyse Tactique (`Systèmes, duels 1-contre-1 et partage des buts par phase de jeu`)
1. **Confrontation des structures (`5-3-2` vs `5-3-2`)** : deux défenses à cinq face à face. Pau a un peu plus le ballon (`331.7` passes réussies par match, `78.9 %`) que Boulogne (`270.5`, `74.2 %`). Les deux attaquent surtout à droite (Boulogne `46 %`, Pau `47 %`) et peu dans l'axe (`20 %` et `21 %`).
2. **Duels `1`-contre-`1` sur les ailes** : les deux attaquent par la droite, donc chaque piston droit affronte le piston gauche adverse : `Fatar` (Boulogne) contre `Tourraine`, le piston gauche de Pau, et le côté droit de Pau, privé de `Pouilly`, contre `Boyer`. Ces duels de pistons décident des centres ; dans l'axe, `Hbouch` décroche face à une défense à trois.
3. **Partage exact des buts par phase de jeu (`13` matchs)** :
   - *Boulogne* : en attaque (`11` buts), `7` dans le jeu courant, `2` en contre, `1` sur corner, `1` sur coup franc ; en défense (`10` buts), `4` dans le jeu courant, `2` en contre, `1` sur corner, `1` sur coup de pied arrêté, `1` sur action individuelle, `1` sur penalty.
   - *Pau* : en attaque (`17` buts), `9` dans le jeu courant, **`5` sur corner**, `2` sur coup de pied arrêté, `1` sur penalty (`0` en contre sur `18` tirs) ; en défense (`15` buts), `11` dans le jeu courant, `2` sur corner, `2` sur penalty.

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et Double notation (`/ 10`)

1. **Verrou `1` — Plancher et plafond de buts** :
   - **Boulogne (`1` but, plancher `0`)** : il a marqué dans `5` réceptions sur `6`, mais jamais plus d'`1` but sauf contre Annecy.
   - **Pau (`1` but, plancher `0`)** : il a marqué dans `5` déplacements sur `6`, face à une défense qui n'a encaissé `2` buts que `2` fois en `13` matchs.
   - *Pourquoi ce nombre de buts et pas un de plus ou de moins* : pourquoi pas `2` pour Boulogne ? Il ne l'a fait que `2` fois en `13` matchs (Grenoble `2 - 0`, Annecy `3 - 0`), et `Hbouch` rate plus que la normale. Pourquoi pas `0` ? Pau encaisse après la pause dans presque tous ses déplacements. Pour Pau, pourquoi pas `2` ? Il l'a fait `3` fois à l'extérieur, mais contre des défenses plus ouvertes (Rodez, Guingamp, Metz) ; Boulogne n'a encaissé `2` buts que contre Nantes chez lui et Metz à l'extérieur. Pourquoi pas `0` ? Pau marque tôt et sur corner, et Boulogne concède `5.3` corners par match chez lui.
   - *Occasions et buts* : peu de grosses occasions des deux côtés (`2.5` par match pour chacun sur ce terrain, `1.3` concédée par Boulogne chez lui). Les buts de `Fall` reposent sur une réussite au-dessus de ses occasions (`+1.7`) qui peut baisser ; ceux de Boulogne aussi, avec `Pinot` (`+0.8`). Rien n'indique un match à beaucoup d'occasions.
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin** : `0 - 0` à la pause puis `1 - 1`, soit une deuxième mi-temps `1 - 1`. Cela colle : sur ce terrain, Boulogne et Pau ont chacun fini `2` premières mi-temps sur `6` à `0 - 0`, mais chacun mène à la pause dans `3` matchs sur `6` : deux entames qui se neutralisent, d'où le nul à la pause, issue la plus probable de la boussole (`39 %` ajusté, `0 - 0` `27 %`). Après la pause, Pau encaisse presque toujours à l'extérieur. La boussole place `X / X` en troisième combinaison `MT / Fin` (`16 %`), derrière `V1 / V1` (`23 %`) et `V2 / V2` (`20 %`) : le vainqueur reste ouvert, et je garde le nul faute de levier net. Le danger pour ce `0 - 0` est un but de Pau dans le premier quart d'heure.
3. **Confrontation avec la boussole (`2` passes)** :
   - *Passe `1` (neutre)* : `0.51 - 0.60` à la pause (`25 / 44 / 31`, `0 - 0` `34 %`), `1.22 - 1.22` au final (`37 / 27 / 36`, les deux marquent `47 %`, `3+` buts `43 %`).
   - *Passe `2` (ajustée)* : `0.64 - 0.65` à la pause (`30 / 39 / 31`, `0 - 0` `27 %`), `1.36 - 1.24` au final (`39 / 28 / 34`, les deux marquent `53 %`, `3+` buts `48 %`). Scores cités : `1 - 1`, `0 - 1`, `1 - 0`, `2 - 1`, `0 - 0`.
   - *Indice d'écart de niveau* : `+0.60` pour Boulogne (`1.15 - 1.15` buts attendus, force terrain `0.00`, écart de forme `+0.17`). Source : site de pronostics `vitibet` ; ses pourcentages de victoire ne sont pas repris ici, c'est une source externe de pronostics.
   - *Lecture critique* : les deux sources voient un match très équilibré avec environ `2.5` buts au total. Avec ce volume, `4` buts ou plus arrivent environ une fois sur quatre en théorie ; Boulogne n'y est jamais arrivé en `13` matchs, ce que la boussole ne voit pas. Je suis la boussole sur le score, et Boulogne sur le plafond.
   - *Visuels liés* : [`Boussole des scores`](planches/12_boulogne_vs_pau_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/12_boulogne_vs_pau_07_indice_niveau.png)
4. **Double notation (`/ 10`)** :
   - **Note A — `Lisibilité du score et de l'issue` : `4.0 / 10`** (`1 - 1`, `0 - 1`, `1 - 0` et `0 - 0` sont presque à égalité).
   - **Note B — `Fiabilité de la prédiction causale (au plus 3 buts dans le match)` : `8.0 / 10` — palier `Prédiction limpide`** :
     1. *Cohérence Terrain du jour + `5` derniers matchs* : **`2.0 / 2`** (Boulogne : `13` matchs sur `13` à `3` buts ou moins ; ses `5` derniers aussi ; Pau : `4` déplacements sur `6`).
     2. *Effectifs et fraîcheur* : **`1.5 / 2`** (aucun absent signalé, deux semaines de repos ; question `Briançon`).
     3. *Alignement Tactique & Conditions* : **`1.5 / 2`** (deux défenses à cinq, peu d'occasions de part et d'autre, soirée calme ; mais un but tôt de Pau peut ouvrir le match, comme à Metz).
     4. *Sécurité Gardiens & Finition* : **`1.5 / 2`** (`Nna Noukeu` et `Maubleu` réguliers ; `Fall` au-dessus de ses occasions).
     5. *Couverture des variantes & vitesse de validation* : **`1.5 / 2`** (tous les scores jusqu'à `2 - 1`, `1 - 2` et `3 - 0` passent ; seul un match à `4` buts ou plus casse la prédiction ; la validation se fait à la fin).
   - **Condition `H-1`** : vérifier que la défense à cinq de Boulogne (`Kerriou`, `Pinot`, `Fatar`, `Boyer`) est en place. Si deux de ces défenseurs manquent, la note descend sous `7.5`.

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
Deux blocs à cinq se neutralisent ; Pau tente d'entrer fort, obtient ses corners avant la pause, mais Boulogne tient. Pause `0 - 0`. Après la pause, Pau ouvre le score sur un corner ou une action de ses entrants, puis recule comme il le fait souvent ; Boulogne égalise. Issue la plus probable : `1 - 1`, avec `0 - 1` et `1 - 0` très proches.

### 2. Conclusion logique
Le fait le plus solide est le plafond des matchs de Boulogne : en `13` matchs, jamais plus de `3` buts, jamais `3` buts encaissés, une défense à cinq qui concède peu d'occasions, face à un Pau qui joue aussi à cinq et crée peu. Le vainqueur est indécis : je préfère donc « au plus `3` buts dans le match » à une prédiction sur l'issue. Les `5` visuels vont dans ce sens : `Hbouch`, `Fatar` et `Benali` sont les mieux notés ([`Top notes`](players_to_watch/12_boulogne_vs_pau/1_top_rated.png)) ; `Benet`, `Benali` et `Fall` sont les plus en forme ([`Dynamique`](players_to_watch/12_boulogne_vs_pau/2_trending.png)) ; `Fall` et `Pinot` marquent au-dessus de leurs occasions ([`Surperformance`](players_to_watch/12_boulogne_vs_pau/3_overperformers.png)) ; `Leye`, `Benet` et `Hbouch` en dessous ([`Sous-performance`](players_to_watch/12_boulogne_vs_pau/4_underperformers.png)) ; `Hbouch`, `Benet` et `Sebas` créent le plus ([`Créateurs`](players_to_watch/12_boulogne_vs_pau/5_chance_creators.png)). Leçon de l'index des erreurs (Cause n°10) : une série se lit avec la force des adversaires ; les `3` matchs de Pau à `4` buts ou plus sont venus contre des défenses bien plus ouvertes que celle de Boulogne.

### 3. Points de fragilité et angles morts
- **But très tôt de Pau** : il oblige Boulogne à sortir et peut ouvrir le match.
- **Corners de Pau** (`5` buts) face à un Boulogne qui en concède `5.3` par match chez lui.
- **Gardien de Boulogne moins décisif** depuis un mois.
- **Feuilles de Coupe de France `null`** et onzes officiels inconnus.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués dans ces conditions, il y a au plus `3` buts environ `8` fois ; au final, environ `3` victoires de Boulogne, `4` nuls et `3` victoires de Pau.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : `0 - 0` à la pause, puis `1 - 1` au final.
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Égalité (0 - 0)`
   - **Score et issue finale** : `Match nul (1 - 1)` *(variantes `0 - 1`, `1 - 0`)*
   - **`MT / Fin`** : `X / X`
   - **`1re MT / 2e MT` séparées** : `X / X`
   - **Lisibilité du rythme inter-mi-temps** : `Faible — bascule ouverte (indicatif)`
   - **Rythme corners (observation pure)** : total autour de `9.61` ; `MT / Fin` corners : `V2 / V2` (32 %), `V1 / V1` (29 %) ; `1re MT / 2e MT` corners : `V2 / V1` (25 %), `V1 / V1` (19 %)
3. **Prédiction causale la plus probable** : **Condition et cause** : Boulogne n'a jamais vu plus de `3` buts dans un de ses `13` matchs, sa défense à cinq concède peu d'occasions, et Pau joue aussi à cinq et crée peu → **Conséquence** : **`Au plus 3 buts dans le match`**.
4. **Double notation (`/ 10`)** :
   - **Note A (`Lisibilité du score et de l'issue`)** : **`4.0 / 10`**
   - **Note B (`Fiabilité de la prédiction causale`)** : **`8.0 / 10` — `Prédiction limpide`** (`2.0 + 1.5 + 1.5 + 1.5 + 1.5`)

`[Claude Opus 5.5 — Claude Code]`
