# Analyse pré-match (06) — Pisa vs Sampdoria

- **Compétition** : Serie B italienne (`2e` division). Contrôle d'éligibilité validé : `14` matchs joués par chaque équipe, dont `7` à domicile pour Pisa et `8` à l'extérieur pour Sampdoria, au-dessus du minimum de `6` matchs et de `3` sur le terrain du jour.
- **Date et coup d'envoi** : vendredi `4 décembre 2026` à `19 h 30` UTC (`20 h 30` à Pise).
- **Stade, météo et arbitre** :
  - *Enceinte et trajet* : Arena Garibaldi, Pise (`17 500` places, pelouse naturelle). Sampdoria vient de Gênes ; détail du trajet `null` (fichier d'environnement absent pour ce match).
  - *Météo horaire* : `3.1 °C` à `19 h` UTC, `0` millimètre de pluie, vent de `3.3` kilomètres par heure, rafales à `6.5` (fiche des faits du match). Soirée fraîche et calme.
  - *Arbitre* : `null` (aucune désignation dans nos données). Aucune statistique d'arbitre à reprendre.
- **État des groupes et compositions (`statut avant H-1`)** : composition officielle : `null`.
  - **Pisa (`Paolo Bianco`, `7e` avec `20` points, `3-1-2-1-3` au dernier match)** : **`Mateus Lusuardi` blessé**. Le reste du groupe est là selon FotMob.
  - **Sampdoria (`Luca D'Angelo`, `13e` avec `17` points, `4-2-3-1` au dernier match)** : **`Filippo Delli Carri` suspendu** et **six blessés** : `Manuel Cicconi`, `Karim Diop`, `Salvatore Esposito`, `Nikola Sekulov`, `Danel Sinani` et `Mattia Viti`. C'est le plus gros trou d'effectif du match.
  - **Presse** : les articles du dossier qui portent sur « Pisa » parlent du classement international PISA (éducation), sans lien avec le club. Aucune information utile sur le match dans cette collecte.
- **Planches visuelles et fiches obligatoires inspectées avant rédaction** :
  - Statistiques et faits : [`Faits et tendances`](planches/06_pisa_vs_sampdoria_01_faits_et_tendances.png) · [`Statistiques Pisa (domicile)`](planches/06_pisa_vs_sampdoria_02_stats_domicile.png) · [`Statistiques Sampdoria (extérieur)`](planches/06_pisa_vs_sampdoria_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Pisa`](planches/06_pisa_vs_sampdoria_04_pression_domicile.png) · [`Pression Sampdoria`](planches/06_pisa_vs_sampdoria_05_pression_exterieur.png)
  - Boussole et indice : [`Boussole des scores`](planches/06_pisa_vs_sampdoria_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/06_pisa_vs_sampdoria_07_indice_niveau.png)
  - Réseaux de passes : moyenne sur `6` matchs [`Pisa`](planches/passing_networks/pisa/moyenne_6_matchs.png) · [`Sampdoria`](planches/passing_networks/sampdoria/moyenne_6_matchs.png)
    - *Pisa, `5` derniers matchs* : [`M-1`](planches/passing_networks/pisa/M-1_5967169.png) · [`M-2`](planches/passing_networks/pisa/M-2_5967168.png) · [`M-3`](planches/passing_networks/pisa/M-3_5967154.png) · [`M-4`](planches/passing_networks/pisa/M-4_5967148.png) · [`M-5`](planches/passing_networks/pisa/M-5_5967130.png)
    - *Sampdoria, `5` derniers matchs* : [`M-1`](planches/passing_networks/sampdoria/M-1_5967177.png) · [`M-2`](planches/passing_networks/sampdoria/M-2_5967166.png) · [`M-3`](planches/passing_networks/sampdoria/M-3_5967156.png) · [`M-4`](planches/passing_networks/sampdoria/M-4_5967141.png) · [`M-5`](planches/passing_networks/sampdoria/M-5_5967136.png)
  - Joueurs à surveiller (`5` visuels) : [`Top notes`](players_to_watch/06_pisa_vs_sampdoria/1_top_rated.png) · [`Dynamique`](players_to_watch/06_pisa_vs_sampdoria/2_trending.png) · [`Surperformance`](players_to_watch/06_pisa_vs_sampdoria/3_overperformers.png) · [`Sous-performance`](players_to_watch/06_pisa_vs_sampdoria/4_underperformers.png) · [`Créateurs`](players_to_watch/06_pisa_vs_sampdoria/5_chance_creators.png)
    - *Fiches texte des visuels* : [`1`](players_to_watch/06_pisa_vs_sampdoria/fiche_1_top_rated.md) · [`2`](players_to_watch/06_pisa_vs_sampdoria/fiche_2_trending.md) · [`3`](players_to_watch/06_pisa_vs_sampdoria/fiche_3_overperformers.md) · [`4`](players_to_watch/06_pisa_vs_sampdoria/fiche_4_underperformers.md) · [`5`](players_to_watch/06_pisa_vs_sampdoria/fiche_5_chance_creators.md)
  - Dossier tactique : [`Dossier tactique (5 onglets)`](data_prematch/bundles/06_pisa_vs_sampdoria.md) · Dossier chiffré : [`dossier`](data_prematch/dossiers/06_pisa_vs_sampdoria.md) · Presse : [`articles résumés`](data_prematch/local_press/06_pisa_vs_sampdoria.md)
- **Garantie Double-Aveugle** : analyse sportive pure (`0` cote, `0` référence au marché, `0` conseil de pari).

---

## 0. Lecture d'entraîneur

- **Calendrier** : Pisa a joué à Arezzo le `29/11` (`5` jours de repos) ; Sampdoria a reçu Cremonese le `29/11` (`5` jours). Pas de coupe nationale dans nos données (`null`). Pour les collecter : `football_match_stats_scraper.py --mode team --team "Pisa" --all-competitions --last-n 8 --before 2026-12-04T19:30:00Z`, puis la même commande avec `--team "Sampdoria"`. Ensuite, Pisa et Sampdoria reçoivent tous deux le `12/12`.
- **Ce que chacun gagne ou risque** : Pisa (`7e`, `20` points) est à `2` points des `5e` et `6e` places et à `4` points de la `4e`. Sampdoria (`13e`, `17` points) est à `1` point de la `14e` place (Padova) et a perdu son dernier match (`Cremonese`, `1 - 2`).
- **Pisa (`Bianco`)** : `3-4-2-1` sur la plupart des matchs, `3-1-2-1-3` au dernier. Les systèmes varient ; le dossier ne permet pas d'établir l'heure exacte de ses changements.
  - *Sûr, sauf blessure inconnue* : `Simone Scuffet` (gardien au dernier match ; `Alessandro Confente` a joué `11` matchs, à confirmer), `Simone Zanon` et `Antonio Caracciolo` (défenseurs), `Mehdi Léris` (`13` matchs, `15` occasions créées), `Omar Correia` (`13` titularisations, `1` but, `2` passes décisives), `Mattéo Tramoni` (`3` buts, `5` passes décisives, `31` occasions créées : premier créateur). *Probable* : `Filippo Pittarello` (`5` buts en `9` titularisations), `Tommaso Marras` (`4` buts en `6` titularisations), `Giuseppe Leone`, `Andrea Primasso`.
  - *Inconnu* : `Lusuardi` blessé ; la défense à trois repose sur `Zanon`, `Caracciolo` et `Primasso`, dont les postes exacts ne sont pas vérifiés ici.
- **Sampdoria (`D'Angelo`)** : `4-2-3-1` au dernier match, `4-3-3` et `4-3-2-1` le reste du temps. Il est en place depuis le `24/10` (`7` matchs) : la fenêtre de la Piste 7 est dépassée. **Avec six blessés et un suspendu, son onze sera le plus incertain du match.**
  - *Sûr, sauf blessure inconnue* : `Andrey Krastev` et `Peter Vindahl Jensen` (gardiens, `7` titularisations chacun), `Antoine Makoumbou` (milieu, `12` titularisations sur `12`), `Lorenzo Insigne` (`4` buts, `2` passes décisives), `Lorenzo Mezzotero` (`4` buts), `Tjaš Begić` (`3` passes décisives, `19` occasions créées). *Probable* : `Kevin Mbabu` (`4` titularisations, `3` passes décisives), `Gennaro Tutino` (`3` buts), `Yari Verschaeren` (`21` occasions créées sur ses `12` apparitions).
  - *Inconnu* : `Delli Carri` suspendu (défenseur titulaire `12` fois sur `12`) : le remplaçant et le relais sur le côté gauche de la défense sont à désigner. `Sekulov`, `Sinani` et `Viti` blessés : leur poste n'est pas précisé dans nos données et n'est pas inventé ici.
- **Prédiction simple de comparaison** : pour Pisa, le onze du `29/11` moins `Lusuardi` ; pour Sampdoria, le onze du `29/11` moins `Delli Carri`, avec un remplaçant à désigner.

---

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Signal en faveur de Pisa chez lui, avec une défense qui encaisse en fin de première mi-temps`
- **Preuve factuelle** :
  - **Pisa à domicile (`7` matchs)** : `2` victoires, `3` nuls, `2` défaites, `12` buts pour `13` contre ; il a marqué dans `6` réceptions sur `7`. **Première mi-temps** : `2` victoires, `4` nuls, `1` défaite, `6 : 6`, `0 - 0` à la pause dans `2` réceptions. **Deuxième mi-temps** : `6 : 7`, dont `4` buts encaissés entre la `31e` et la `45e` sur le terrain du jour.
  - **Sampdoria à l'extérieur (`8` matchs)** : `2` victoires, `2` nuls, `4` défaites, `7` buts pour `14` contre ; il a marqué dans `6` déplacements sur `8`. **Première mi-temps** : `2` victoires, `3` nuls, `3` défaites, `4 : 8`, soit `8` buts encaissés avant la pause sur l'ensemble de ses déplacements. **Deuxième mi-temps** : `3 : 6`.
  - **Saison (`14` matchs chacun)** : Pisa `5-5-4`, `22 : 19`, `10 : 9` avant la pause ; Sampdoria `5-2-7`, `17 : 22`, `11 : 12` avant la pause.

### Ligne 2 — Forme récente (`6` derniers matchs)
- **État du signal** : `Signal équilibré`
- **Preuve factuelle** :
  - *Pisa* : `1` victoire, `3` nuls, `2` défaites (`1.17` point par match) : Palermo `3 - 3`, Avellino `0 - 2`, Südtirol `2 - 2`, Empoli `1 - 0`, Modena `1 - 1`, Arezzo `0 - 1`.
  - *Sampdoria* : `4` victoires, `0` nul, `2` défaites (`2.00` points par match) : Ascoli `0 - 2`, Entella `2 - 0`, Carrarese `1 - 0`, Benevento `3 - 1`, Padova `2 - 1`, Cremonese `1 - 2`. Sa dernière défaite est la plus récente.

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : uniquement la Serie B `2026/27`. Aucune coupe nationale n'est comptée (`null`).

### Ligne 4 — Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal en défaveur de Sampdoria à l'extérieur`
- **Preuve factuelle** :
  - *Série domicile de Pisa (`7` matchs)* : Padova (`14e`, `0 - 1`), Catanzaro (`15e`, `2 - 1`), Virtus Entella (`17e`, `1 - 4`), Cremonese (`10e`, `3 - 1`), Palermo (`1er`, `3 - 3`), Südtirol (`11e`, `2 - 2`), Modena (`2e`, `1 - 1`). Pisa n'a pas battu les deux premiers reçus et a encaissé `4` buts contre Entella (`17e`). Match de référence : **Padova (`14e`, `0 - 1`)**, l'adversaire de rang le plus proche de Sampdoria (`13e`).
  - *Série extérieure de Sampdoria (`8` matchs)* : Cesena (`6e`, `1 - 1`), Palermo (`1er`, `1 - 3`), Mantova (`3e`, `0 - 2`), Avellino (`5e`, `1 - 4`), Südtirol (`11e`, `1 - 1`), Ascoli (`4e`, `0 - 2`), Carrarese (`9e`, `1 - 0`), Padova (`14e`, `2 - 1`). Match de référence : **Cesena (`6e`, `1 - 1`)**, l'adversaire de rang le plus proche de Pisa (`7e`).
  - *Confrontation de la saison* : aucune.

### Ligne 5 — Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Signal neutre`
- **Preuve factuelle** :
  - *Pisa* : la victoire `1 - 0` à Empoli est méritée (`0.86` contre `0.36` buts attendus) ; la défaite `0 - 1` à Arezzo est sévère pour Pisa (`1.42` contre `0.96` buts attendus au total du match). `Correia` marque en dessous de ses occasions (`−0.8`).
  - *Sampdoria* : la défaite `0 - 2` à Ascoli est flatteuse pour Ascoli (`0.64` contre `0.59` buts attendus au total). `Mezzotero` marque au-dessus de ses occasions (`+1.9`) et `Tutino` aussi (`+1.4`).

### Ligne 6 — Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Signal en défaveur de Sampdoria`
- **Preuve factuelle** : `Delli Carri` suspendu et six blessés chez Sampdoria ; `Lusuardi` blessé chez Pisa. Onze officiel inconnu des deux côtés.

### Ligne 7 — Production de corners
- **État du signal** : `Signal neutre`
- **Preuve factuelle** : Pisa obtient `5.6` corners à domicile (`3.3` avant la pause, `2.3` après) et en concède `4.3`. Sampdoria en obtient `5.5` à l'extérieur, surtout après la pause (`2.1` avant, `3.4` après), et en concède `3.2`. Boussole corners : `4.52 - 5.18` (total `9.70`).

---

## 2. Pistes à l'essai appliquées

- **Piste 1 — Défense recomposée** : Sampdoria joue sans `Delli Carri` (suspendu) et avec `Viti` blessé ; le couloir gauche de la défense est à reconstruire.
- **Piste 4 — Scores trompeurs** : la défaite de Sampdoria à Ascoli est un match équilibré (`0.64` contre `0.59` buts attendus) ; la victoire de Pisa à Empoli est méritée.
- **Piste 5 — Enchaînement de matchs** : `5` jours de repos chacun ; pas de fatigue attendue.
- **Piste 7 — Changement d'entraîneur** : `D'Angelo` est en place depuis le `24/10` (`7` matchs) : fenêtre dépassée, effet terminé.
- **Piste 8 — Météo et arbitre** : `3.1 °C`, sans vent ni pluie. Arbitre `null` : aucun effet mesurable.
- **Piste 11, 12 et 21b — Finition** : `Mezzotero` (`+1.9`) et `Tutino` (`+1.4`) au-dessus de leurs occasions ; `Correia` (`−0.8`) en dessous.
- **Piste 13 — Mécanismes par mi-temps** : Sampdoria encaisse avant la pause à l'extérieur (`8` buts encaissés avant la pause sur ses `8` déplacements) ; Pisa marque tôt à domicile (`5` buts sur `6` en première mi-temps arrivent dans la première demi-heure).
- **Piste 15 — Corners** : Pisa a marqué `8` buts sur corner sur la saison (`44` tirs de ce type) ; Sampdoria en a concédé `2` (`22` tirs).
- **Piste 17 — Contrecoup moral** : Sampdoria a perdu son dernier match à domicile contre Cremonese (`1 - 2`) après quatre victoires de suite : contrecoup possible, mais modeste.
- **Piste 19 — Mentalité selon le score** : sur la saison, Sampdoria, quand il mène à la pause (`5` matchs), n'a marqué aucun but après la pause (`0`) et en a encaissé `3`, pour `3` nuls et `2` défaites. Pisa, mené à la pause sur la saison (`3` matchs), n'a gagné aucun de ces matchs (`2` nuls, `1` défaite) ; ses remplaçants ont marqué `4` buts sur la saison, contre `3` pour Sampdoria.
- **Piste 20 — Charge individuelle** : `Begić` a `14` apparitions dont `9` titularisations : aucune charge exceptionnelle détectée.
- **Piste 24 — Mécanisme d'un `0 - 0`** : `0 - 0` à la pause dans `2` réceptions sur `7` pour Pisa et `2` déplacements sur `8` pour Sampdoria. Le `0 - 0` n'est pas le scénario principal.
- **Piste 25 et Piste 35 — Profil des entraîneurs** : `D'Angelo` garde son `4-2-3-1` malgré les absences ; `Bianco` alterne les systèmes. Voir la section `0`.
- **Piste 29 — Régime de 1re mi-temps** :
  - *Pisa « sprinter d'entame (1'-30') »* : `5` de ses `6` buts de première mi-temps à domicile sont marqués dans la première demi-heure.
  - *Sampdoria « fragile d'entame (cède tôt) »* : `8` buts encaissés avant la pause sur ses `8` déplacements.
- **Piste 34 — Corners (observation)** : total `9.70`.
- **Pistes non déclenchées** : `2` (aucune confrontation récente), `3` (absences listées, mais aucun joueur irremplaçable identifié dans nos données), `6` (enjeu sportif normal), `9` et `10` (pas un match européen), `14` (presse sans information utile), `16` (pas de `5-4-1` attendu), `18` (aucun verrouillage `1`-contre-`1` net), `21a` (aucune donnée d'arbitre), `22` (associations non mesurées ici), `23` (pas de domination stérile attendue), `26` à `28` (pas une coupe), `30`, `31` et `33` (rien de précis dans les données).

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Pisa (`2` victoires, `2` nuls, `1` défaite)
1. **`M-1` (`29/11`, Ext. à Arezzo, défaite `0 - 1`, `0 - 1` MT)** : but encaissé à la `9e`, `12` corners contre `3`, mais `11` tirs en deuxième mi-temps sans but.
2. **`M-2` (`25/11`, Dom. vs Modena `1 - 1`, `0 - 0` MT)** : but de `Marras` à la `47e`, égalisation d'`Alessandro Bianco` (Modena) à la `64e`.
3. **`M-3` (`21/11`, Ext. à Empoli, victoire `1 - 0`, `1 - 0` MT)** : but de `Pittarello` (`2e`), passe de `Correia`.
4. **`M-4` (`07/11`, Dom. vs Südtirol `2 - 2`, `1 - 1` MT)** : buts de `Tramoni` (`26e`) et `Léris` (`73e`) ; un adversaire expulsé à la `89e`.
5. **`M-5` (`01/11`, Ext. à Avellino `0 - 2`, `0 - 1` MT)** : buts encaissés à la `26e` et à la `59e`.

#### Sampdoria (`4` victoires, `0` nul, `2` défaites sur les `6` derniers)
1. **`M-1` (`29/11`, Dom. vs Cremonese `1 - 2`, `0 - 1` MT)** : expulsion de `Delli Carri` à la `4e`, but contre son camp de `Krastev` à la `6e`, égalisation de `Meijer` à la `79e`, but de `Bonazzoli` à la `83e`.
2. **`M-2` (`25/11`, Ext. à Padova, victoire `2 - 1`, `1 - 1` MT)** : buts de `Mezzotero` (`19e`, `84e`), contre `Giunti` (`29e`).
3. **`M-3` (`21/11`, Dom. vs Benevento, victoire `3 - 1`, `3 - 1` MT)** : buts de `Tutino` (`10e`), `Insigne` (`22e`), `Mezzotero` (`34e`), contre `Sernicola` (`15e`).
4. **`M-4` (`08/11`, Ext. à Carrarese, victoire `1 - 0`, `1 - 0` MT)** : but de `Tutino` (`23e`), passe de `Begić`.
5. **`M-5` (`31/10`, Dom. vs Entella `2 - 0`, `2 - 0` MT)** : but contre son camp de `Tiritiello` (`23e`), but de `Mezzotero` (`42e`).

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui | Dynamiques qui S'ARRÊTENT aujourd'hui |
|---|---|
| **Pisa marque tôt à domicile** (`5` buts sur `6` en première mi-temps dans la première demi-heure). | **La bonne série de Sampdoria** (`4` victoires sur `6`) : elle s'est construite avec `Delli Carri`, suspendu aujourd'hui. |
| **Sampdoria encaisse avant la pause à l'extérieur** (`8` buts en `8` déplacements). | **La solidité de l'attaque de Sampdoria** : `Mezzotero` et `Tutino` marquent au-dessus de leurs occasions, réussite qui peut baisser. |

### C. Analyse Tactique (`Systèmes, duels 1-contre-1 et partage des buts par phase de jeu`)
1. **Confrontation des structures (`3-1-2-1-3` vs `4-2-3-1`)** : Pisa a nettement plus le ballon (`399.3` passes réussies par match, `83.0 %`) que Sampdoria (`212.7`, `73.0 %`). Pisa attaque surtout à gauche (`54 %` de ses actions dans le dernier tiers) ; Sampdoria, `45 %` à gauche aussi.
2. **Duels `1`-contre-`1` sur les ailes** : le duel clé est sur la gauche de la défense de Sampdoria, privée de `Delli Carri` ; Pisa y attaque le plus. Du côté droit, `Correia` affronte le couloir de Sampdoria avec `Mbabu` et `Depaoli` (postes à confirmer dans le dossier tactique).
3. **Partage exact des buts par phase de jeu (`14` matchs)** :
   - *Pisa* : en attaque (`22` buts), `8` dans le jeu courant, `8` sur corner, `4` en contre, `2` sur touche ; en défense (`19` buts), `13` dans le jeu courant, `3` sur coup de pied arrêté, `1` sur corner, `1` en contre, `1` sur touche.
   - *Sampdoria* : en attaque (`15` buts dans le jeu courant, `1` en contre ; le dossier ajoute `3` buts contre son propre camp, `2` en jeu courant et `1` en contre, listés dans la liste « pour ») ; en défense (`20` buts), `12` dans le jeu courant, `2` sur corner, `2` sur touche, `1` en contre, `1` sur coup de pied arrêté, `1` sur penalty, `1` but contre son camp sur coup de pied arrêté.

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et Double notation (`/ 10`)

1. **Verrou `1` — Plancher et plafond de buts** :
   - **Pisa (`1` but, plancher `0`)** : il a marqué dans `6` réceptions sur `7` ; Sampdoria a encaissé dans `6` déplacements sur `8`.
   - **Sampdoria (`1` but, plancher `0`)** : il a marqué dans `6` déplacements sur `8` ; Pisa a encaissé dans `6` réceptions sur `7`.
   - *Pourquoi ce nombre de buts et pas un de plus ou de moins* : pourquoi pas `2` pour Pisa ? Il l'a fait `4` fois à domicile (`Catanzaro`, `Cremonese`, `Palermo`, `Südtirol`), mais Sampdoria encaisse `2` buts ou plus dans `4` déplacements sur `8`. Pourquoi pas `0` ? Pisa marque à domicile dans `6` réceptions sur `7`. Pour Sampdoria, pourquoi pas `2` ? Il ne l'a fait qu'une fois à l'extérieur (`Padova`, `2 - 1`) ; son plafond est `1`. Pourquoi pas `0` ? Il n'a été muet qu'à `2` déplacements sur `8`.
   - *Occasions et buts* : Pisa crée `3.0` grosses occasions par match à domicile et en concède `2.4` ; Sampdoria en crée `1.4` à l'extérieur et en concède `2.4`. Le plancher de `1` but de Sampdoria dépend de la réussite de `Mezzotero` (`+1.9`) et de `Tutino` (`+1.4`), qui peut baisser.
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin** : `0 - 1` à la pause et `1 - 1` au final, soit une deuxième mi-temps `1 - 0` pour Pisa. Cela colle avec le profil : Sampdoria encaisse tôt à l'extérieur, Pisa marque tôt chez lui, puis le match se stabilise. La boussole ajustée place `V2 / X` (Sampdoria mène à la pause, nul au final) hors de ses quatre combinaisons `MT / Fin` les plus fréquentes : c'est un scénario de bascule, pas un scénario dominant. Je le garde parce que la combinaison de données le justifie, mais je le signale comme choix contre la boussole.
3. **Confrontation avec la boussole (`2` passes)** :
   - *Passe `1` (neutre)* : `0.89 - 0.60` à la pause (`40 / 37 / 24`, `0 - 0` `24 %`), `1.65 - 1.28` au final (`46 / 24 / 30`, les deux marquent `56 %`, `3+` buts `55 %`).
   - *Passe `2` (ajustée)* : `0.83 - 0.65` à la pause (`38 / 35 / 27`, `0 - 0` `22 %`), `1.55 - 1.33` au final (`43 / 24 / 34`, les deux marquent `56 %`, `3+` buts `54 %`). Scores cités : `1 - 1`, `1 - 0`, `0 - 1`, `2 - 1`, `2 - 0`.
   - *Indice d'écart de niveau* : `+1.53` pour Pisa (`1.60 - 1.36` buts attendus, force terrain `0.73`, écart de forme `−0.83`). Source : site de pronostics `vitibet` ; ses pourcentages de victoire ne sont pas repris ici, c'est une source externe de pronostics.
   - *Lecture critique* : l'indice voit Pisa devant malgré une forme moins bonne ; il ne voit pas les `7` absences de Sampdoria, qui ne sont pas dans les données de l'indice. La boussole est plus équilibrée, je la suis sur le score.
   - *Visuels liés* : [`Boussole des scores`](planches/06_pisa_vs_sampdoria_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/06_pisa_vs_sampdoria_07_indice_niveau.png)
4. **Double notation (`/ 10`)** :
   - **Note A — `Lisibilité du score et de l'issue` : `4.0 / 10`** (`1 - 1`, `1 - 0`, `0 - 1` et `2 - 1` sont presque à égalité).
   - **Note B — `Fiabilité de la prédiction causale (Sampdoria encaisse avant la pause)` : `7.0 / 10` — palier `Lisible sous réserve`** :
     1. *Cohérence Terrain du jour + `5` derniers matchs* : **`1.5 / 2`** (Sampdoria encaisse avant la pause dans `4` déplacements sur `8`, mais `8` buts au total : le signal est réel, pas systématique).
     2. *Effectifs et fraîcheur* : **`1.5 / 2`** (`Delli Carri` suspendu et six blessés : un trou d'effectif net, mais les postes précis ne sont pas vérifiés ici).
     3. *Alignement Tactique & Conditions* : **`1.5 / 2`** (Pisa sprinte à domicile ; Sampdoria encaisse tôt à l'extérieur ; `3.1 °C`, sans vent).
     4. *Sécurité Gardiens & Finition* : **`1.0 / 2`** (`Krastev` et `Vindahl Jensen` partagent la cage : pas de mesure claire de leur forme sur ce match).
     5. *Couverture des variantes & vitesse de validation* : **`1.5 / 2`** (`0 - 1`, `1 - 1`, `1 - 0` et `2 - 0` avant la pause passent ; un `0 - 0` à la pause casse la prédiction ; on sait tout à la `45e`).
   - **Condition `H-1`** : vérifier que `Delli Carri` est bien absent et qui joue à gauche de la défense de Sampdoria. Si Sampdoria aligne une défense au complet, la note descend sous `6.5`.

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
Pisa a le ballon et pousse, en particulier sur ses corners avant la pause ; Sampdoria, sans son défenseur suspendu, tient à peine la première demi-heure. Sampdoria encaisse le premier but avant la pause, soit `0 - 1` pour Pisa. Après la pause, Sampdoria pousse avec `Mezzotero` et `Insigne`, égalise, et le match se stabilise. Issue la plus probable : `1 - 1`, avec `0 - 1` et `2 - 1` très proches.

### 2. Conclusion logique
Le fait le plus solide est le profil de Sampdoria à l'extérieur : `8` buts encaissés avant la pause sur `8` déplacements, face à un Pisa qui marque tôt chez lui. Le vainqueur reste ouvert ; l'absence de `Delli Carri` et de six joueurs ajoute de l'incertitude sur le onze. Je préfère donc « Sampdoria encaisse avant la pause » à une prédiction sur l'issue. Les `5` visuels vont dans ce sens : `Mezzotero`, `Insigne` et `Mbabu` sont les mieux notés ([`Top notes`](players_to_watch/06_pisa_vs_sampdoria/1_top_rated.png)) ; `Mezzotero`, `Insigne` et `Mbabu` sont les plus en forme ([`Dynamique`](players_to_watch/06_pisa_vs_sampdoria/2_trending.png)) ; `Mezzotero` et `Tutino` marquent au-dessus de leurs occasions ([`Surperformance`](players_to_watch/06_pisa_vs_sampdoria/3_overperformers.png)) ; `Ferrari` et `Correia` en dessous ([`Sous-performance`](players_to_watch/06_pisa_vs_sampdoria/4_underperformers.png)) ; `Insigne`, `Tramoni` et `Mbabu` créent le plus ([`Créateurs`](players_to_watch/06_pisa_vs_sampdoria/5_chance_creators.png)). Leçon de l'index des erreurs (Cause n°12) : la première mi-temps d'une équipe qui encaisse tôt à l'extérieur ne se fond pas dans la moyenne de saison ; c'est un régime à relire à part.

### 3. Points de fragilité et angles morts
- **Sampdoria sans `Delli Carri` et six blessés** : son onze peut être très différent.
- **Pisa encaisse en fin de première mi-temps** à domicile : `4` buts encaissés entre la `31e` et la `45e` sur le terrain du jour.
- **Presse** : la collecte n'a ramené que des articles sur le classement PISA (éducation) ; à corriger avant la prochaine collecte.
- **Arbitre `null`**, onze officiels inconnus.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués dans ces conditions, Sampdoria encaisse avant la pause environ `5` fois ; au final, environ `4` nuls, `3` victoires de Pisa et `3` de Sampdoria.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : `0 - 1` à la pause, puis `1 - 1` au final.
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Victoire Sampdoria (0 - 1)`
   - **Score et issue finale** : `Match nul (1 - 1)` *(variantes `0 - 1`, `2 - 1`)*
   - **`MT / Fin`** : `2 / X`
   - **`1re MT / 2e MT` séparées** : `2 / X`
   - **Lisibilité du rythme inter-mi-temps** : `Moyenne (sensible à un but tardif de 1re MT)`
   - **Rythme corners (observation pure)** : total autour de `9.70` ; `MT / Fin` corners : `V1 / V1` (30 %), `V2 / V2` (28 %) ; `1re MT / 2e MT` corners : `V1 / V2` (29 %), `V2 / V2` (19 %)
3. **Prédiction causale la plus probable** : **Condition et cause** : Sampdoria a encaissé `8` buts avant la pause en `8` déplacements, avec six blessés et un suspendu, face à un Pisa qui marque tôt chez lui → **Conséquence** : **`Sampdoria encaisse avant la pause`**.
4. **Double notation (`/ 10`)** :
   - **Note A (`Lisibilité du score et de l'issue`)** : **`4.0 / 10`**
   - **Note B (`Fiabilité de la prédiction causale`)** : **`7.0 / 10` — `Lisible sous réserve`** (`1.5 + 1.5 + 1.5 + 1.0 + 1.5`)

`[Claude Haiku 5.5 — Claude Code]`
