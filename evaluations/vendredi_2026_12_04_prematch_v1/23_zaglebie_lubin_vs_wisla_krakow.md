# Analyse pré-match (23) — Zagłębie Lubin vs Wisła Kraków

- **Compétition** : Ekstraklasa polonaise (`16e` journée). Contrôle d'éligibilité validé : `16` matchs joués par chaque équipe, dont `8` à domicile pour Zagłębie et `8` à l'extérieur pour Wisła, au-dessus du minimum de `6` matchs et de `3` sur le terrain du jour.
- **Date et coup d'envoi** : vendredi `4 décembre 2026` à `19 h 30` UTC (`20 h 30` à Lubin).
- **Stade, météo et arbitre** :
  - *Enceinte et trajet* : KGHM Zagłębie Arena, Lubin (`16 068` places, pelouse naturelle). Wisła vient de Cracovie, à environ `4` heures de route ; détail du trajet `null` (fichier d'environnement absent pour ce match).
  - *Météo horaire* : `−1.8 °C` à `19 h` UTC, `0` millimètre de pluie, vent de `4.0` kilomètres par heure, rafales à `7.9`. Soirée très froide et calme.
  - *Arbitre* : `Bartosz Frankowski`, selon la presse de Wisła (`02/12`). Ses statistiques ne sont pas dans nos données (`null`) ; aucune dérive à reprendre.
- **État des groupes et compositions (`statut avant H-1`)** : composition officielle : `null`.
  - **Zagłębie (`Leszek Ojrzynski`, `7e` avec `26` points, `5-4-1` au dernier match)** : `Marcel Reguła` (son meilleur joueur sur les derniers matchs) est **blessé**, comme `Michał Nalepa`, `Pawel Kosmalski` et `Jasmin Burić`.
  - **Wisła (`Mariusz Jop`, `6e` avec `26` points, `4-2-3-1`)** : `James Igbekeme`, `Jérémy Guillemenot` et `Karol Tokarczyk` sont **blessés**.
  - **Presse** : la presse du dossier contient des articles de pronostics et de cotes de paris. Nous ne les utilisons pas. Des articles du `27/11` et du `30/11` signalent les difficultés de Zagłębie (défaite à Widzew qui le fait sortir de la zone de relégation, inquiétudes financières du club). Aucune information d'absence nouvelle.
- **Planches visuelles et fiches obligatoires inspectées avant rédaction** :
  - Statistiques et faits : [`Faits et tendances`](planches/23_zag_bie_lubin_vs_wis_a_krak_w_01_faits_et_tendances.png) · [`Statistiques Zagłębie (domicile)`](planches/23_zag_bie_lubin_vs_wis_a_krak_w_02_stats_domicile.png) · [`Statistiques Wisła (extérieur)`](planches/23_zag_bie_lubin_vs_wis_a_krak_w_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Zagłębie`](planches/23_zag_bie_lubin_vs_wis_a_krak_w_04_pression_domicile.png) · [`Pression Wisła`](planches/23_zag_bie_lubin_vs_wis_a_krak_w_05_pression_exterieur.png)
  - Boussole et indice : [`Boussole des scores`](planches/23_zaglebie_lubin_vs_wisla_krakow_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/23_zaglebie_lubin_vs_wisla_krakow_07_indice_niveau.png)
  - Réseaux de passes : moyenne sur `6` matchs [`Zagłębie`](planches/passing_networks/zag_bie_lubin/moyenne_6_matchs.png) · [`Wisła`](planches/passing_networks/wis_a_krak_w/moyenne_6_matchs.png)
  - Joueurs à surveiller (`5` visuels) : [`Top notes`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/1_top_rated.png) · [`Dynamique`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/2_trending.png) · [`Surperformance`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/3_overperformers.png) · [`Sous-performance`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/4_underperformers.png) · [`Créateurs`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/5_chance_creators.png)
    - *Fiches texte des visuels* : [`1`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/fiche_1_top_rated.md) · [`2`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/fiche_2_trending.md) · [`3`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/fiche_3_overperformers.md) · [`4`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/fiche_4_underperformers.md) · [`5`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/fiche_5_chance_creators.md)
  - Dossier tactique : [`Dossier tactique (5 onglets)`](data_prematch/bundles/23_zag_bie_lubin_vs_wis_a_krak_w.md) · Dossier chiffré : [`dossier`](data_prematch/dossiers/23_zagebie_lubin_vs_wisa_krakow.md) · Presse : [`articles résumés`](data_prematch/local_press/23_zag_bie_lubin_vs_wis_a_krak_w.md)
- **Garantie Double-Aveugle** : analyse sportive pure (`0` cote, `0` référence au marché, `0` conseil de pari). Les articles de cotes et de pronostics du dossier de presse ne sont pas repris.

---

## 0. Lecture d'entraîneur

- **Calendrier** : Zagłębie a joué à Widzew le `28/11` (`6` jours de repos) ; Wisła a joué à Motor Lublin le `28/11` (`6` jours). Pas de coupe nationale dans nos données (`null`). Pour les collecter : `football_match_stats_scraper.py --mode team --team "Zagłębie Lubin" --all-competitions --last-n 8 --before 2026-12-04T19:30:00Z`, puis la même commande avec `--team "Wisła Kraków"`. Ensuite, Zagłębie reçoit Piast le `14/12` et Wisła reçoit GKS Katowice le `13/12`.
- **Ce que chacun gagne ou risque** : Zagłębie (`7e`, `26` points) est à `1` point de la `6e` place et à égalité de points avec Wisła. Wisła (`6e`, `26` points) est à `9` points du leader Lech (`35`). Les deux équipes jouent le milieu de tableau.
- **Zagłębie (`Ojrzynski`)** : `5-4-1` dans la majorité de ses matchs récents ; `3-4-3` et `3-4-2-1` ailleurs.
  - *Sûr, sauf blessure inconnue* : `Zlatan Alomerović` (gardien), `Igor Orlikowski`, `Aleks Ławniczak` et `Josip Ćorluka` (défenseurs), `Filip Kocaba` et `Sebastian Kerk` (milieux, `Kerk` buteur sur penalty contre Jagiellonia), `Damian Dąbrowski`, `Jakub Sypek` et `Levente Szabó` (attaquants). *Probable* : `Jakub Kolan` (milieu, but à `Górnik`) et `David Čolina`.
  - *Inconnu* : `Reguła` blessé (meilleur visuel de Zagłębie sur les derniers matchs) : son remplaçant à la pointe n'est pas identifié.
- **Wisła (`Jop`)** : `4-2-3-1` sur la plupart de ses matchs récents (`4-4-1-1` et `4-5-1` aussi en cours de saison). Ses changements ne sont pas documentés ici de façon exploitable.
  - *Sûr, sauf blessure inconnue* : `Marcel Łubik` (gardien), `Raoul Giger` et `Alan Uryga` (défenseurs), `Kacper Duda` et `Frederico Duarte` (milieux, `Duarte` créateur le plus régulier de Wisła), `Ángel Rodado` (attaquant, buteur régulier mais en dessous de ses occasions), `Julius Ertlthaler`. *Probable* : `Marc Carbó`, `Darijo Grujčić`, `Jakub Krzyżanowski`.
  - *Inconnu* : `Igbekeme` et `Tokarczyk` blessés : leur poste n'est pas précisé dans nos données et n'est pas inventé ici.
- **Prédiction simple de comparaison** : pour Zagłębie, le onze du `28/11` moins `Reguła` ; pour Wisła, le onze du `28/11` sans changement connu.

---

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Signal fort : Zagłębie n'encaisse pas chez lui, Wisła encaisse avant la pause loin de chez lui`
- **Preuve factuelle** :
  - **Zagłębie à domicile (`8` matchs)** : `6` victoires, `1` nul, `1` défaite, `10` buts pour `4` contre ; **cage inviolée dans `5` réceptions sur `8`**. **Première mi-temps** : `3` victoires, `3` nuls, `2` défaites, `3 : 2`, `0 - 0` à la pause dans `3` réceptions. **Deuxième mi-temps** : `7 : 2`.
  - **Wisła à l'extérieur (`8` matchs)** : `0` victoire, `4` nuls, `4` défaites, `8` buts pour `14` contre ; il a marqué dans `5` déplacements sur `8`. **Première mi-temps** : `0` victoire, `4` nuls, `4` défaites, `3 : 7`, **but encaissé avant la pause dans `5` déplacements sur `8`**, et `0` premier but marqué sur `8` déplacements (il a encaissé le premier but dans `5`). **Deuxième mi-temps** : `5 : 7`.
  - **Saison (`16` matchs chacun)** : Zagłębie `7-5-4`, `20 : 19`, `7` buts marqués et `9` encaissés entre la `76e` et la fin ; Wisła `7-5-4`, `23 : 20`, `9 : 9` avant la pause.

### Ligne 2 — Forme récente (`6` derniers matchs)
- **État du signal** : `Signal en faveur de Zagłębie`
- **Preuve factuelle** :
  - *Zagłębie* : `3` victoires, `2` nuls, `1` défaite (`1.83` point par match) : Jagiellonia `1 - 0`, Motor `2 - 2`, Korona `1 - 0`, Lech `2 - 2`, Górnik `2 - 0`, Widzew `0 - 2`.
  - *Wisła* : `2` victoires, `3` nuls, `1` défaite (`1.50` point par match) : Widzew `0 - 0`, Raków `2 - 1`, Lech `1 - 3`, Cracovia `2 - 1`, Radomiak `0 - 0`, Motor `1 - 1`.

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : uniquement l'Ekstraklasa `2026/27`. Aucune coupe nationale n'est comptée (`null`).

### Ligne 4 — Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal équilibré`
- **Preuve factuelle** :
  - *Série domicile de Zagłębie (`8` matchs)* : Piast (`4e`, `2 - 0`), Śląsk (`17e`, `2 - 1`), Pogoń (`5e`, `0 - 0`), GKS Katowice (`8e`, `2 - 1`), Płock (`15e`, `0 - 2`), Jagiellonia (`9e`, `1 - 0`), Korona (`12e`, `1 - 0`), Górnik (`2e`, `2 - 0`). Il a gagné `6` fois sur `8` et n'a pas perdu contre les équipes du bas du tableau reçues, sauf Płock (`15e`). Match de référence : **Pogoń (`5e`, `0 - 0`)**, l'adversaire de rang le plus proche de Wisła (`6e`).
  - *Série extérieure de Wisła (`8` matchs)* : Piast (`4e`, `3 - 4`), Górnik (`2e`, `1 - 2`), Pogoń (`5e`, `2 - 2`), Korona (`12e`, `1 - 1`), Legia (`3e`, `0 - 2`), Widzew (`13e`, `0 - 0`), Lech (`1er`, `1 - 3`), Radomiak (`16e`, `0 - 0`). Il n'a gagné dans aucun déplacement. Match de référence : **Pogoń (`5e`, `2 - 2`)**, l'adversaire de rang le plus proche de Zagłębie (`7e`).
  - *Confrontation de la saison* : aucune (rencontre directe absente de nos données).

### Ligne 5 — Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Signal en faveur de Zagłębie`
- **Preuve factuelle** :
  - *Zagłębie* : la victoire `2 - 0` contre Górnik est méritée (`1.51` contre `0.17` buts attendus) ; la défaite `0 - 2` à Widzew est plus serrée que le score (`1.89` contre `1.94` buts attendus au total). `Reguła` marque au-dessus de ses occasions (`+1.0`).
  - *Wisła* : le `2 - 1` contre Raków est flatteur pour Wisła (`1.04` contre `2.02` buts attendus au total). `Rodado` marque nettement moins que ses occasions (`−1.8`) ; `Duarte` crée au-dessus de la moyenne (`+0.9`).

### Ligne 6 — Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Signal en défaveur de Zagłębie pour l'attaque, neutre pour la défense`
- **Preuve factuelle** : `Reguła` blessé, trois autres absents chez Zagłębie (`Nalepa`, `Kosmalski`, `Burić`). Chez Wisła, trois blessés (`Igbekeme`, `Guillemenot`, `Tokarczyk`). Onze officiel inconnu des deux côtés.

### Ligne 7 — Production de corners
- **État du signal** : `Signal neutre`
- **Preuve factuelle** : Zagłębie obtient `4.8` corners à domicile et en concède `4.9`. Wisła en obtient `4.9` à l'extérieur et en concède `4.6`. Boussole corners : `4.82 - 5.13` (total `9.95`). Zagłębie marque sur corner (`4` buts sur `33` tirs) et ne concède qu'un but sur corner pour `43` tirs adverses de ce type.

---

## 2. Pistes à l'essai appliquées

- **Piste 1 — Défense recomposée** : Zagłębie joue sans `Reguła`, `Nalepa` et `Kosmalski` ; la défense est reconstruite, sans conséquence claire pour le but encaissé.
- **Piste 3 — Absence d'un joueur irremplaçable** : `Reguła`, le meilleur visuel de Zagłębie, est absent : sa finition récente disparaît.
- **Piste 4 — Scores trompeurs** : le `2 - 1` de Wisła contre Raków cache un match en faveur de Raków (`1.04` contre `2.02` buts attendus) ; la victoire `2 - 0` de Zagłębie contre Górnik est méritée.
- **Piste 5 — Enchaînement de matchs** : `6` jours de repos chacun ; pas de fatigue attendue.
- **Piste 8 — Météo et arbitre** : `−1.8 °C`, sans vent ni pluie ; arbitre `Frankowski` sans statistique disponible (`null`). Aucun effet net.
- **Piste 11, 12 et 21b — Finition** : `Reguła` (`+1.0`) et `Kolan` au-dessus de leurs occasions ; `Rodado` (`−1.8`) et `Sypek` (`−0.9`) en dessous.
- **Piste 13 — Mécanismes par mi-temps** : Wisła encaisse avant la pause à l'extérieur (`5` déplacements sur `8`), dont `5` buts entre la `16e` et la `30e` ; il marque peu avant la pause (`3` buts sur `8` déplacements, aucun premier but).
- **Piste 19 — Mentalité selon le score** : sur la saison, Zagłębie, mené à la pause (`4` matchs), a gagné `2` fois, fait `1` nul et perdu `1` (`5 : 2` après la pause) ; Zagłębie à `0 - 0` à la pause (`5` matchs) n'a perdu aucune deuxième mi-temps (`2` victoires, `3` nuls, `4 : 1`). Wisła à `0 - 0` à la pause (`7` matchs) : `3` victoires, `3` nuls, `1` défaite (`8 : 6`).
- **Piste 22 — Associations stables** : association peu mesurée dans nos données ; à vérifier dans le réseau de passes des planches.
- **Piste 25 et Piste 35 — Profil des entraîneurs** : `Ojrzynski` alterne `5-4-1` et `3-4-3` ; `Jop` garde son `4-2-3-1` malgré les absences. Voir la section `0`.
- **Piste 29 — Régime de 1re mi-temps** :
  - *Zagłębie « équilibré »* : `0 - 0` à la pause dans `3` réceptions sur `8` à domicile.
  - *Wisła « fragile d'entame (cède tôt) »* : `5` buts encaissés entre la `16e` et la `30e` sur ses `8` déplacements.
- **Piste 34 — Corners (observation)** : total `9.95`.
- **Pistes non déclenchées** : `2` (aucune confrontation récente dans nos données), `6` (enjeu sportif normal), `7` (aucun nouvel entraîneur), `9` et `10` (pas un match européen), `14` (la presse ne dit rien de plus que les blessures ; les difficultés financières de Zagłębie ne sont pas des faits de match), `16` (pas de `5-4-1` attendu chez Wisła), `17` (pas de défaite brutale récente), `18` (aucun verrouillage `1`-contre-`1` net), `20` et `21a` (aucune charge ni menace de suspension connue), `23` (pas de domination stérile attendue), `24` (un `0 - 0` final est possible : Zagłębie a gardé sa cage inviolée `5` fois sur `8` à domicile), `26` à `28` (pas une coupe), `30`, `31` et `33` (rien de précis).

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Zagłębie (`3` victoires, `2` nuls, `1` défaite)
1. **`M-1` (`28/11`, Ext. à Widzew, défaite `0 - 2`, `0 - 2` MT)** : buts encaissés à la `2e` et à la `35e` ; `1.43` but attendu pour Widzew avant la pause ; `1` corner pour `3` adverses.
2. **`M-2` (`21/11`, Dom. vs Górnik, victoire `2 - 0`, `1 - 0` MT)** : `Kolan` (`45+6`), `Dąbrowski` à l'origine ; `Janicki` expulsé à la `48e` côté adverse ; `Khlan` rate un penalty (`36e`).
3. **`M-3` (`08/11`, Ext. à Lech, nul `2 - 2`, `1 - 0` MT)** : `Reguła` buteur à `45+1` et `56e` ; Lech marque sur penalty (`52e`) et en fin de match (`90+4`).
4. **`M-4` (`02/11`, Dom. vs Korona, victoire `1 - 0`, `1 - 0` MT)** : but contre son camp de `Mosór` (`4e`) ; Zagłębie jouait sans `Čolina` et `Grzybek`, suspendus.
5. **`M-5` (`23/10`, Ext. à Motor, nul `2 - 2`, `1 - 0` MT)** : buts de `Kerk` (`45+1`) et `Reguła` (`48e`) ; Motor égalise (`74e`, `87e`).

#### Wisła (`2` victoires, `3` nuls, `1` défaite)
1. **`M-1` (`28/11`, Dom. vs Motor, nul `1 - 1`, `0 - 0` MT)** : but de `Youan` (`79e`), égalisation de Motor (`83e`) ; un expulsé côté adverse (`90e`).
2. **`M-2` (`21/11`, Ext. à Radomiak, nul `0 - 0`, `0 - 0` MT)** : `12` tirs contre `4` dans la première mi-temps, `0` but des deux côtés.
3. **`M-3` (`06/11`, Dom. vs Cracovia, victoire `2 - 1`, `2 - 1` MT)** : buts de `Carbó` (`9e`) et `Božić` (`45+2`) ; Cracovia marque à la `20e` (`Hasić`).
4. **`M-4` (`31/10`, Ext. à Lech, défaite `1 - 3`, `0 - 0` MT)** : aucun but avant la pause ; Lech marque à la `54e`, la `57e` et la `64e`, Wisła répond à la `56e` (`Krzyżanowski`).
5. **`M-5` (`24/10`, Dom. vs Raków, victoire `2 - 1`, `0 - 0` MT)** : but de `Ertlthaler` (`53e`), penalty de Raków (`84e`), but de `Duda` (`90+10`).

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui | Dynamiques qui S'ARRÊTENT aujourd'hui |
|---|---|
| **Zagłębie garde sa cage inviolée à domicile** (`5` matchs sur `8`). | **La finition de Zagłębie** : `Reguła`, son meilleur buteur récent, est blessé. |
| **Wisła encaisse avant la pause à l'extérieur** (`5` déplacements sur `8`). | **La série de nuls de Wisła** (`3` nuls sur ses `6` derniers) : une victoire ou une défaite nette reste possible. |
| **Wisła ne marque pas avant la pause à l'extérieur** (`0` but en `8` déplacements). | |

### C. Analyse Tactique (`Systèmes, duels 1-contre-1 et partage des buts par phase de jeu`)
1. **Confrontation des structures (`5-4-1` vs `4-2-3-1`)** : Zagłębie défend à cinq et contre ; Wisła construit davantage et a un peu plus le ballon. Chiffres de passes à consulter dans les planches du réseau de passes (`planches/passing_networks/`).
2. **Duels `1`-contre-`1` sur les ailes** : Zagłębie attaque à `Kocaba` et `Sypek` ; Wisła défend à quatre derrière, ses pistons sont exposés aux centres de Zagłębie (`Zagłębie` marque `4` buts sur corner sur la saison).
3. **Partage exact des buts par phase de jeu (`16` matchs)** :
   - *Zagłębie* : en attaque (`20` buts), `10` dans le jeu courant, `4` sur corner, `2` sur touche, `2` sur coup de pied arrêté, `1` sur penalty, `1` but contre son propre camp (`liste « pour »`) ; en défense (`19` buts), `10` dans le jeu courant, `5` sur penalty, `2` en contre, `1` sur touche, `1` sur corner.
   - *Wisła* : en attaque (`23` buts), `16` dans le jeu courant, `2` sur touche, `2` sur coup de pied arrêté, `1` sur penalty, `1` but contre son propre camp (`liste « pour »`) ; en défense (`20` buts), `10` dans le jeu courant, `2` sur penalty, `2` sur touche, `2` sur coup de pied arrêté, `1` en contre, `1` sur corner, `1` sur coup franc.

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et Double notation (`/ 10`)

1. **Verrou `1` — Plancher et plafond de buts** :
   - **Zagłębie (`1` but, plancher `0`)** : il a marqué dans `6` réceptions sur `8` ; Wisła a encaissé dans `6` déplacements sur `8`.
   - **Wisła (`0` but, plancher `0`)** : il a marqué dans `5` déplacements sur `8` ; Zagłębie a gardé sa cage inviolée dans `5` matchs sur `8` à domicile.
   - *Pourquoi ce nombre de buts et pas un de plus ou de moins* : pourquoi `2` pour Zagłębie ? Il l'a fait `4` fois sur `8` à domicile (`2 - 1` contre Śląsk, `2 - 1` contre Katowice, `2 - 0` contre Piast et `2 - 0` contre Górnik), c'est sa variante principale. Pourquoi pas `0` ? Il garde sa cage inviolée dans `5` matchs sur `8` à domicile : le `0` est une vraie possibilité. Pour Wisła, pourquoi pas `2` ? Il l'a fait dans `1` seul déplacement sur `8` (`3 - 4` à Piast, `2 - 2` à Pogoń), et Zagłębie encaisse peu chez lui. Pourquoi pas `0` ? Il a marqué dans `5` déplacements sur `8`, mais avec `1` but au plus à chaque fois loin de chez lui.
   - *Occasions et buts* : Zagłębie crée `2.4` grosses occasions par match à domicile et en concède `1.8` ; Wisła en crée `3.5` à l'extérieur et en concède `2.1`. Le volume de Wisła est réel ; son efficacité loin de chez lui est en dessous (`Rodado`, `−1.8`).
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin** : `1 - 0` à la pause puis `2 - 1` au final, soit une deuxième mi-temps `1 - 1`. Cela colle : Wisła encaisse avant la pause, Zagłębie gère son avance à domicile (`7 : 2` en deuxième mi-temps sur la saison). La boussole ajustée met `V1 / V1` (`24 %`) en tête des combinaisons `MT / Fin` et `V2 / V2` (`17 %`) en deuxième, ce qui confirme ce scénario d'un Zagłębie devant.
3. **Confrontation avec la boussole (`2` passes)** :
   - *Passe `1` (neutre)* : `0.68 - 0.46` à la pause (`35 / 43 / 22`, `0 - 0` `34 %`), `1.47 - 1.11` au final (`45 / 26 / 29`, les deux marquent `49 %`, `3+` buts `47 %`).
   - *Passe `2` (ajustée)* : `0.67 - 0.54` à la pause (`33 / 42 / 25`, `0 - 0` `31 %`), `1.50 - 1.21` au final (`43 / 26 / 31`, les deux marquent `54 %`, `3+` buts `50 %`). Scores cités : `1 - 1`, `1 - 0`, `0 - 1`, `2 - 1`, `0 - 0`.
   - *Indice d'écart de niveau* : `+0.83` pour Zagłębie (`1.38 - 0.96` buts attendus, force terrain `1.50`, écart de forme `+0.33`). Source : modèle calibré interne `(55/32/13)` de la collecte ; le site de pronostics n'est pas utilisé pour ce match.
   - *Lecture critique* : la boussole est prudente ; les faits sont plus nets sur la mi-temps (Wisła encaisse avant la pause dans `5` déplacements sur `8`). Je retiens la boussole pour le score final et les faits pour la première mi-temps.
   - *Visuels liés* : [`Boussole des scores`](planches/23_zaglebie_lubin_vs_wisla_krakow_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/23_zaglebie_lubin_vs_wisla_krakow_07_indice_niveau.png)
4. **Double notation (`/ 10`)** :
   - **Note A — `Lisibilité du score et de l'issue` : `4.0 / 10`** (`1 - 1`, `1 - 0`, `2 - 1` et `0 - 1` sont presque à égalité).
   - **Note B — `Fiabilité de la prédiction causale (Wisła encaisse avant la pause)` : `7.0 / 10` — palier `Lisible sous réserve`** :
     1. *Cohérence Terrain du jour + `5` derniers matchs* : **`1.5 / 2`** (Wisła encaisse avant la pause dans `5` déplacements sur `8`, soit `62 %` : le signal est réel, pas systématique).
     2. *Effectifs et fraîcheur* : **`1.5 / 2`** (`Reguła` et trois autres absents chez Zagłębie ; trois blessés chez Wisła ; `6` jours de repos chacun).
     3. *Alignement Tactique & Conditions* : **`2.0 / 2`** (Zagłębie garde sa cage inviolée à domicile, Wisła encaisse tôt à l'extérieur ; `−1.8 °C`, sans vent).
     4. *Sécurité Gardiens & Finition* : **`1.0 / 2`** (`Alomerović` stable à Lubin ; `Łubik` moins connu de nos données ; `Rodado` rate beaucoup).
     5. *Couverture des variantes & vitesse de validation* : **`1.0 / 2`** (`0 - 1`, `1 - 1`, `2 - 1` passent ; un `1 - 0` pour Wisła à la pause casse la prédiction ; on sait tout à la `45e`).
   - **Condition `H-1`** : vérifier que `Reguła` est bien absent et que Wisła n'a pas de finisseur de retour. Si Zagłębie aligne son attaquant de référence, la note reste à `7.0`.

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
Zagłębie, à `5-4-1`, défend bas et attend ; Wisła a le ballon mais peine à finir. Wisła encaisse avant la pause sur une action de contre ou un coup de pied arrêté : `1 - 0` pour Zagłębie à la mi-temps. Après la pause, Zagłębie gère son avance comme il le fait à domicile ; Wisła pousse et marque une fois, sans suffisamment d'occasions pour égaliser. Issue la plus probable : `2 - 1` pour Zagłębie, avec `1 - 1` et `1 - 0` très proches.

### 2. Conclusion logique
Le fait le plus solide est la première mi-temps de Wisła à l'extérieur : aucun premier but marqué sur `8` déplacements, et un but encaissé avant la pause dans `5` d'entre eux. Face à une équipe qui gère à domicile (`5` cages inviolées sur `8`), ce signal tient. Le vainqueur n'est pas établi par la boussole, et l'absence de `Reguła` pèse sur l'attaque de Zagłębie. Je préfère donc « Wisła encaisse avant la pause » à une prédiction sur l'issue. Les `5` visuels vont dans ce sens : `Reguła`, `Duarte` et `Alomerović` sont les mieux notés ([`Top notes`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/1_top_rated.png)) ; `Reguła`, `Duarte` et `Ertlthaler` sont les plus en forme ([`Dynamique`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/2_trending.png)) ; `Reguła`, `Kolan` et `Kerk` marquent au-dessus de leurs occasions ([`Surperformance`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/3_overperformers.png)) ; `Rodado`, `Sypek` et `Kocaba` en dessous ([`Sous-performance`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/4_underperformers.png)) ; `Duarte`, `Ertlthaler` et `Rodado` créent le plus ([`Créateurs`](players_to_watch/23_zag_bie_lubin_vs_wis_a_krak_w/5_chance_creators.png)). Leçon de l'index des erreurs (Cause n°13) : le « 0 - 0 fréquent » n'est pas une loi ; ici, le signal est la première demi-heure de Wisła, pas un `0 - 0` attendu.

### 3. Points de fragilité et angles morts
- **Zagłębie sans `Reguła`** : sa finition récente disparaît ; le volume offensif reste à mesurer.
- **Un but de Wisła sur un corner ou une erreur** avant la pause casserait la prédiction ; Zagłębie concède `4.9` corners par match à domicile.
- **Arbitre sans statistiques** (`null`).
- **Presse** : articles de cotes et de pronostics non utilisés ; aucune information d'absence nouvelle.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués dans ces conditions, Wisła encaisse avant la pause environ `6` fois ; au final, Zagłębie gagne environ `4` fois, `3` nuls et Wisła `3` fois.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : `1 - 0` à la pause, puis `2 - 1` au final.
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Victoire Zagłębie (1 - 0)`
   - **Score et issue finale** : `Victoire Zagłębie (2 - 1)` *(variantes `1 - 1`, `1 - 0`)*
   - **`MT / Fin`** : `1 / 1`
   - **`1re MT / 2e MT` séparées** : `1 / 1`
   - **Lisibilité du rythme inter-mi-temps** : `Faible — bascule ouverte (indicatif)`
   - **Rythme corners (observation pure)** : total autour de `9.95` ; `MT / Fin` corners : `V1 / V1` (32 %), `V2 / V2` (30 %) ; `1re MT / 2e MT` corners : `V1 / V2` (24 %), `V2 / V2` (19 %)
3. **Prédiction causale la plus probable** : **Condition et cause** : Wisła n'a jamais marqué le premier but sur ses `8` déplacements et a encaissé avant la pause dans `5` d'entre eux, face à un Zagłębie qui garde sa cage inviolée à domicile (`5` matchs sur `8`) → **Conséquence** : **`Wisła encaisse avant la pause`**.
4. **Double notation (`/ 10`)** :
   - **Note A (`Lisibilité du score et de l'issue`)** : **`4.0 / 10`**
   - **Note B (`Fiabilité de la prédiction causale`)** : **`7.0 / 10` — `Lisible sous réserve`** (`1.5 + 1.5 + 2.0 + 1.0 + 1.0`)

`[Claude Haiku 5.5 — Claude Code]`
