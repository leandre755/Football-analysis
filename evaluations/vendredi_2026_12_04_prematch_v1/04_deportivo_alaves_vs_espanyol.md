# Analyse pré-match (04) — Deportivo Alavés vs Espanyol

- **Compétition** : LaLiga espagnole (`14e` journée). Contrôle d'éligibilité validé : `14` matchs joués par chaque équipe, dont `7` à domicile pour Alavés et `7` à l'extérieur pour Espanyol, au-dessus du minimum de `6` matchs et de `3` sur le terrain du jour.
- **Date et coup d'envoi** : vendredi `4 décembre 2026` à `20 h 00` UTC (`21 h 00` à Vitoria-Gasteiz).
- **Stade, météo et arbitre** :
  - *Enceinte et trajet* : Estadio de Mendizorroza, Vitoria-Gasteiz (`19 840` places, pelouse naturelle). Espanyol vient de Barcelone ; le trajet du club est `null` pour ce match.
  - *Météo horaire* : `2.5 °C` à `20 h` UTC, `0` millimètre de pluie, vent de `1.9` kilomètre par heure, rafales à `4.7` (fiche des faits du match). Soirée froide et sans vent.
  - *Arbitre* : `null` (non désigné dans nos données). Aucune statistique d'arbitre à reprendre.
- **État des groupes et compositions (`statut avant H-1`)** : composition officielle : `null`.
  - **Alavés (`Quique Sánchez Flores`, `9e` avec `19` points, `5-3-2` au dernier match)** : **six blessés** selon FotMob : `Ander Guevara`, `Carlos Protesoni`, `Lander Pinillos`, `Facundo Garcés`, `Hugo Novoa` et `Mikel Rodríguez`. La presse locale (`03/12`) publie le bilan médical de `Guevara`, sans précision de retour.
  - **Espanyol (`Eder Sarabia`, `11e` avec `16` points, `5-3-2` au dernier match)** : **trois blessés** : `Urko González`, `Álex Calatrava` et `Kike García`.
  - **Presse** : hors bilan médical, les articles du dossier sont des pronostics, des calendriers et des articles de fond ; nous ne les reprenons pas.
- **Planches visuelles et fiches obligatoires inspectées avant rédaction** :
  - Statistiques et faits : [`Faits et tendances`](planches/04_deportivo_alav_s_vs_espanyol_01_faits_et_tendances.png) · [`Statistiques Alavés (domicile)`](planches/04_deportivo_alav_s_vs_espanyol_02_stats_domicile.png) · [`Statistiques Espanyol (extérieur)`](planches/04_deportivo_alav_s_vs_espanyol_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Alavés`](planches/04_deportivo_alav_s_vs_espanyol_04_pression_domicile.png) · [`Pression Espanyol`](planches/04_deportivo_alav_s_vs_espanyol_05_pression_exterieur.png)
  - Boussole et indice : [`Boussole des scores`](planches/04_deportivo_alaves_vs_espanyol_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/04_deportivo_alaves_vs_espanyol_07_indice_niveau.png)
  - Réseaux de passes : moyenne sur `6` matchs [`Alavés`](planches/passing_networks/deportivo_alav_s/moyenne_6_matchs.png) · [`Espanyol`](planches/passing_networks/espanyol/moyenne_6_matchs.png)
  - Joueurs à surveiller (`5` visuels) : [`Top notes`](players_to_watch/04_deportivo_alav_s_vs_espanyol/1_top_rated.png) · [`Dynamique`](players_to_watch/04_deportivo_alav_s_vs_espanyol/2_trending.png) · [`Surperformance`](players_to_watch/04_deportivo_alav_s_vs_espanyol/3_overperformers.png) · [`Sous-performance`](players_to_watch/04_deportivo_alav_s_vs_espanyol/4_underperformers.png) · [`Créateurs`](players_to_watch/04_deportivo_alav_s_vs_espanyol/5_chance_creators.png)
    - *Fiches texte des visuels* : [`1`](players_to_watch/04_deportivo_alav_s_vs_espanyol/fiche_1_top_rated.md) · [`2`](players_to_watch/04_deportivo_alav_s_vs_espanyol/fiche_2_trending.md) · [`3`](players_to_watch/04_deportivo_alav_s_vs_espanyol/fiche_3_overperformers.md) · [`4`](players_to_watch/04_deportivo_alav_s_vs_espanyol/fiche_4_underperformers.md) · [`5`](players_to_watch/04_deportivo_alav_s_vs_espanyol/fiche_5_chance_creators.md)
  - Dossier tactique : [`Dossier tactique (5 onglets)`](data_prematch/bundles/04_deportivo_alav_s_vs_espanyol.md) · Dossier chiffré : [`dossier`](data_prematch/dossiers/04_deportivo_alaves_vs_espanyol.md) · Presse : [`articles résumés`](data_prematch/local_press/04_deportivo_alav_s_vs_espanyol.md)
- **Garantie Double-Aveugle** : analyse sportive pure (`0` cote, `0` référence au marché, `0` conseil de pari).

---

## 0. Lecture d'entraîneur

- **Calendrier** : Alavés a battu le Real Madrid `2 - 1` le `28/11` (`6` jours de repos) ; Espanyol a fait `0 - 0` contre Getafe le `30/11` (`4` jours) et a gagné `1 - 0` à Athletic le `20/11`. Alavés a joué la Coupe du Roi le `01/12` (`2 - 0` à Gimnástica, presse non reprise) ; Espanyol n'a pas de coupe dans nos données (`null`). Pour les collecter : `football_match_stats_scraper.py --mode team --team "Deportivo Alavés" --all-competitions --last-n 8 --before 2026-12-04T20:00:00Z`, puis la même commande avec `--team "Espanyol"`.
- **Ce que chacun gagne ou risque** : Alavés (`9e`, `19` points) est à `3` points de la `6e` place (Real Sociedad, `22`) ; il doit gagner pour rester dans le haut du ventre du classement. Espanyol (`11e`, `16` points) est à `2` points de la `9e` place... et à `3` points de la zone du `12e` (Osasuna, `16`) — il est dans la zone sans enjeu immédiat, mais sans marge.
- **Alavés (`Quique Sánchez Flores`)** : `5-3-2` et `3-5-2` selon les matchs ; il change tôt à domicile (vers la `45e` à `60e`, selon les matchs). Ses remplaçants ont marqué `1` but à domicile, contre `1` pour les remplaçants adverses.
  - *Sûr, sauf blessure inconnue* : `Antonio Sivera` (gardien), `Nahuel Tenaglia`, `Ville Koski` et `Jonny Otto` (défenseurs), `Pablo Ibáñez` et `Antonio Blanco` (milieux), `Denis Suárez` (meneur, `1` but), `Toni Martínez` et `Lucas Boyé` (attaquants, `Boyé` le plus en forme : `+0.4`). *Probable* : `Ángel Pérez`, `Abderrahman Rebbach`.
  - *Inconnu* : six absents, dont `Guevara` (milieu) et `Pinillos` ; leurs remplaçants directs ne sont pas identifiés dans nos données.
- **Espanyol (`Eder Sarabia`)** : `5-3-2` la plupart du temps, `3-4-3` et `4-4-2` ailleurs. Ses remplaçants ont marqué `0` but à l'extérieur, contre `0` pour les remplaçants adverses.
  - *Sûr, sauf blessure inconnue* : `Ángel Fortuño` (gardien, très bien noté), `Clemens Riedel`, `Leandro Cabrera` et `Quilindschy Hartman` (défenseurs), `Omar El Hilali` et `Alejandro Santiago` (milieux), `Pol Lozano` et `Edu Expósito` (milieux créateurs), `Tyrhys Dolan` et `Roberto Fernández` (attaquants). *Probable* : `Rafel Bauzà`, `Pere Milla`.
  - *Inconnu* : trois absents, dont deux attaquants (`Urko González`, `Kike García`) : la pointe de référence n'est pas identifiée dans nos données.
- **Prédiction simple de comparaison** : pour Alavés, le onze du `30/11` moins les blessés ; pour Espanyol, le onze du `20/11` moins les blessés.

---

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Signal fort : Espanyol marque un but à l'extérieur, presque toujours un seul`
- **Preuve factuelle** :
  - **Alavés à domicile (`7` matchs)** : `4` victoires, `1` nul, `2` défaites, `14` buts pour `7` contre ; cage inviolée dans `2` matchs sur `7`. **Première mi-temps** : `2` victoires, `4` nuls, `1` défaite, `5 : 3`, `0 - 0` à la pause dans `2` matchs. **Deuxième mi-temps** : `9 : 4`.
  - **Espanyol à l'extérieur (`7` matchs)** : `3` victoires, `1` nul, `3` défaites, `8` buts pour `7` contre ; **il a marqué exactement un but dans `6` déplacements sur `7`**, et deux buts dans un seul. **Première mi-temps** : `2` victoires, `4` nuls, `1` défaite, `4 : 3`, `0 - 0` à la pause dans `3` matchs. **Deuxième mi-temps** : `4 : 4`.
  - **Saison (`14` matchs chacun)** : Alavés `5-4-5`, `20 : 19` ; Espanyol `4-4-6`, `14 : 14`, **`1` but marqué dans `9` matchs sur `14`**.

### Ligne 2 — Forme récente (`6` derniers matchs)
- **État du signal** : `Signal équilibré`
- **Preuve factuelle** :
  - *Alavés* : `2` victoires, `2` nuls, `2` défaites (`1.33` point par match) : Celta `1 - 2` (défaite), Málaga `1 - 1`, Barcelona `1 - 6` (défaite), Sevilla `0 - 0`, Deportivo A Coruña `3 - 1`, Real Madrid `2 - 1`.
  - *Espanyol* : `2` victoires, `2` nuls, `2` défaites (`1.33` point par match) : Atlético `0 - 1` (défaite), Racing `1 - 2` (défaite), Villarreal `1 - 0`, Deportivo A Coruña `0 - 0`, Athletic `1 - 0`, Getafe `0 - 0`.

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : uniquement la LaLiga `2026/27`. La Coupe du Roi d'Alavés (`Anaitasuna 6 - 1`, `10/11`, `Gimnástica 2 - 0`, `01/12`) n'est pas comptée.

### Ligne 4 — Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal en faveur d'Alavés`
- **Preuve factuelle** :
  - *Série domicile d'Alavés (`7` matchs)* : Getafe (`17e`, `3 - 0`), Villarreal (`10e`, `1 - 0`), Osasuna (`12e`, `5 - 2`), Valencia (`16e`, `0 - 1`), Atlético Madrid (`3e`, `1 - 2`), Málaga (`20e`, `1 - 1`), Deportivo A Coruña (`13e`, `3 - 1`). Alavés n'a pas gagné contre l'Atlético (`3e`) et a perdu contre Valencia. Match de référence : **Villarreal (`10e`, `1 - 0`)**, l'adversaire de rang le plus proche d'Espanyol (`11e`).
  - *Série extérieure d'Espanyol (`7` matchs)* : Real Sociedad (`6e`, `1 - 2`), Osasuna (`12e`, `2 - 0`), Rayo Vallecano (`14e`, `1 - 2`), Málaga (`20e`, `1 - 1`), Racing Santander (`7e`, `1 - 2`), Villarreal (`10e`, `1 - 0`), Athletic Club (`8e`, `1 - 0`). Match de référence : **Athletic Club (`8e`, `1 - 0`)**, l'adversaire de rang le plus proche d'Alavés (`9e`).
  - *Confrontation de la saison* : aucune.

### Ligne 5 — Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Signal en faveur d'Espanyol pour la limitation des occasions`
- **Preuve factuelle** :
  - *Alavés* : la victoire `3 - 1` contre Deportivo A Coruña est au-dessus du jeu (`2.45` contre `0.29` buts attendus pour Alavés au total de la rencontre) ; la défaite `1 - 6` à Barcelone est sévère (`1.8` contre `2.3` buts attendus pour Barcelone à la pause). `Mariano Díaz` marque au-dessus de ses occasions (`+1.4`), `Denis Suárez` aussi (`+1.0`).
  - *Espanyol* : la victoire `1 - 0` à Athletic est méritée (`0.71` but attendu pour Athletic, `0.18` pour Espanyol) ; la défaite `1 - 2` à Racing est sévère (`0.63` contre `0.20` buts attendus pour Racing à la pause). `Rafel Bauzà` marque en dessous de ses occasions (`−0.8`).

### Ligne 6 — Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Signal en défaveur d'Alavés`
- **Preuve factuelle** : six blessés chez Alavés, trois chez Espanyol. L'effectif d'Alavés est plus amputé. Onze officiel inconnu des deux côtés.

### Ligne 7 — Production de corners
- **État du signal** : `Signal neutre`
- **Preuve factuelle** : Alavés obtient `4.4` corners à domicile (`1.7` avant la pause, `2.7` après) et en concède `4.6`. Espanyol en obtient `3.3` à l'extérieur et en concède `6.6`. Boussole corners : `5.78 - 4.11` (total `9.89`), Alavés devant dans les deux mi-temps.

---

## 2. Pistes à l'essai appliquées

- **Piste 1 — Défense recomposée** : Alavés joue sans six joueurs dont deux milieux (`Guevara`, `Pinillos`) et `Garcés` ; la défense est à vérifier.
- **Piste 3 — Absence d'un joueur irremplaçable** : `Urko González` et `Kike García` absents chez Espanyol ; la pointe de référence n'est pas identifiée.
- **Piste 4 — Scores trompeurs** : la victoire `3 - 1` d'Alavés contre Deportivo A Coruña est au-dessus du jeu ; la défaite `1 - 2` d'Espanyol à Racing est sévère.
- **Piste 5 — Enchaînement de matchs** : Alavés a joué le `01/12` en coupe (`3` jours après le Real Madrid du `28/11`) ; Espanyol a joué Getafe le `30/11` (`4` jours). Alavés est plus sollicité.
- **Piste 8 — Météo et arbitre** : `2.5 °C`, sans vent ni pluie. Arbitre `null`. Aucun effet mesuré.
- **Piste 11, 12 et 21b — Finition** : `Mariano Díaz` (`+1.4`) et `Denis Suárez` (`+1.0`) au-dessus de leurs occasions ; `Rebbach` (`−0.5`) et `Bauzà` (`−0.8`) en dessous.
- **Piste 13 — Mécanismes par mi-temps** : Alavés, à domicile, marque surtout après la pause (`9 : 4` en deuxième mi-temps sur ses `7` matchs à domicile) ; Espanyol, à l'extérieur, a `4` buts en première mi-temps et `4` en deuxième.
- **Piste 15 — Corners** : Alavés obtient `4.4` corners par match et marque sur corner (`1` but sur `30` tirs de ce type) ; Espanyol en concède `6.6` à l'extérieur.
- **Piste 19 — Mentalité selon le score** : le dossier contient les mi-temps selon le score ; sur les `5` derniers matchs, Espanyol n'a encaissé aucun but avant la pause et a marqué après la pause dans `2` d'entre eux. Les chiffres détaillés par score de mi-temps ne sont pas repris ici.
- **Piste 22 — Associations stables** : association peu mesurée dans nos données ; à vérifier dans le réseau de passes des planches.
- **Piste 25 et Piste 35 — Profil des entraîneurs** : `Sánchez Flores` alterne `5-3-2` et `3-5-2` ; `Sarabia` garde son `5-3-2`. Voir la section `0`.
- **Piste 29 — Régime de 1re mi-temps** :
  - *Alavés « usure avant la pause (`31'`-`45+'`) »* : `3` de ses `5` buts de première mi-temps à domicile tombent entre la `31e` et la fin de la première mi-temps.
  - *Espanyol « équilibré »* : `0 - 0` à la pause dans `3` matchs sur `7` à l'extérieur.
- **Piste 34 — Corners (observation)** : total `9.89`.
- **Pistes non déclenchées** : `2` (aucune confrontation récente), `6` (enjeu sportif normal), `7` (aucun nouvel entraîneur), `9` et `10` (pas un match européen), `14` (presse sans information de jeu), `16` (pas de `5-4-1` attendu), `17` (pas de défaite brutale récente), `18` (aucun verrouillage `1`-contre-`1` net), `20` et `21a` (aucune charge ni menace de suspension connue), `23` (pas de domination stérile attendue), `24` (un `0 - 0` final est possible, mais `Espanyol` marque presque toujours un but à l'extérieur), `26` à `28` (pas une coupe), `30` à `33` (rien de précis dans les données, sauf la pointe absente cité en Piste 3).

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Alavés (`2` victoires, `2` nuls, `2` défaites sur les `6` derniers)
1. **`M-1` (`28/11`, Ext. à Real Madrid, victoire `2 - 1`, `1 - 0` MT)** : `2` buts pour Alavés sur la rencontre, dont le second après la pause.
2. **`M-2` (`21/11`, Dom. vs Deportivo A Coruña, victoire `3 - 1`, `1 - 1` MT)** : `2.45` buts attendus pour Alavés au total, `0.29` pour Deportivo ; but encaissé à la mi-temps.
3. **`M-3` (`06/11`, Ext. à Sevilla, nul `0 - 0`, `0 - 0` MT)** : match fermé.
4. **`M-4` (`31/10`, Ext. à Barcelone, défaite `1 - 6`, `0 - 4` MT)** : quatre buts encaissés avant la pause.
5. **`M-5` (`23/10`, Dom. vs Málaga, nul `1 - 1`, `0 - 1` MT)** : mené à la pause, égalisation après.

#### Espanyol (`2` victoires, `2` nuls, `2` défaites sur les `6` derniers)
1. **`M-1` (`30/11`, Dom. vs Getafe, nul `0 - 0`, `0 - 0` MT)** : match fermé, aucun but des deux côtés.
2. **`M-2` (`20/11`, Ext. à Athletic, victoire `1 - 0`, `0 - 0` MT)** : but après la pause ; `0.71` but attendu pour Athletic, `0.18` pour Espanyol.
3. **`M-3` (`07/11`, Dom. vs Deportivo A Coruña, nul `0 - 0`, `0 - 0` MT)** : match fermé.
4. **`M-4` (`30/10`, Ext. à Villarreal, victoire `1 - 0`, `0 - 0` MT)** : but après la pause, un seul but de la rencontre.
5. **`M-5` (`24/10`, Ext. à Racing, défaite `1 - 2`, `0 - 0` MT)** : `0.20` but attendu pour Espanyol, `1.64` pour Racing sur la rencontre ; égalité à la pause, deux buts de Racing après.

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui | Dynamiques qui S'ARRÊTENT aujourd'hui |
|---|---|
| **Espanyol marque un but à l'extérieur** (`6` déplacements sur `7` avec exactement un but). | **La réussite de `Mariano Díaz` et `Denis Suárez`**, au-dessus de leurs occasions. |
| **Alavés est plus fort à domicile après la pause** (`9 : 4` en deuxième mi-temps). | **La série de nuls d'Alavés** (`2` nuls sur ses `6` derniers) : une victoire nette reste possible. |

### C. Analyse Tactique (`Systèmes, duels 1-contre-1 et partage des buts par phase de jeu`)
1. **Confrontation des structures (`5-3-2` vs `5-3-2`)** : deux équipes à cinq derrière, qui marquent peu. Alavés passe plus (`>` passes, réseau de passes dans les planches) ; Espanyol défend bas.
2. **Duels `1`-contre-`1` sur les ailes** : `Denis Suárez` et `Lucas Boyé` côté Alavés ; côté Espanyol, `Tyrhys Dolan` et `Roberto Fernández` ; les postes précis sont à confirmer dans le dossier tactique.
3. **Partage exact des buts par phase de jeu (`14` matchs)** :
   - *Alavés* : en attaque (`15` buts dans le jeu courant, `3` en contre, `1` sur corner, `1` penalty) ; en défense (`16` buts dans le jeu courant, `2` en contre, `1` sur corner, `1` but contre son camp).
   - *Espanyol* : en attaque (`7` buts dans le jeu courant, `4` en contre, `2` sur coup de pied arrêté) ; en défense (`9` buts dans le jeu courant, `4` en contre, `2` sur coup de pied arrêté, `1` sur corner).

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et Double notation (`/ 10`)

1. **Verrou `1` — Plancher et plafond de buts** :
   - **Alavés (`1` but, plancher `0`)** : il a marqué dans `6` matchs sur `7` à domicile ; Espanyol encaisse dans `4` déplacements sur `7`.
   - **Espanyol (`1` but, plancher `1`)** : il a marqué dans `7` déplacements sur `7` ; Alavés a encaissé dans `5` matchs sur `7` à domicile.
   - *Pourquoi ce nombre de buts et pas un de plus ou de moins* : pourquoi pas `2` pour Espanyol ? Il l'a fait `1` fois sur `7` à l'extérieur (`2 - 1` au Real Madrid), et la boussole place `2` buts à `14 %`. Pourquoi pas `0` ? Il a marqué dans `7` déplacements sur `7`. Pour Alavés, pourquoi pas `2` ? Il l'a fait `2` fois sur `7` à domicile, mais a aussi encaissé `2` buts ou plus dans `2` matchs sur `7`. Pourquoi pas `0` ? Il a marqué dans `6` matchs sur `7` à domicile.
   - *Occasions et buts* : Alavés crée `2.3` grosses occasions par match à domicile et en concède `1.0` ; Espanyol en crée `1.3` à l'extérieur et en concède `2.1`. Espanyol crée peu, mais marque presque toujours un but : c'est un plancher, pas un volume.
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin** : `0 - 0` à la pause puis `1 - 0` au final, soit une deuxième mi-temps `1 - 0` pour Alavés. Cela colle : Alavés marque surtout après la pause à domicile (`9 : 4` sur la saison), Espanyol reste limité à un but. La boussole ajustée met `0 - 0` à `40 %` à la pause et `V1 / V1` (`25 %`) en tête des combinaisons `MT / Fin`.
3. **Confrontation avec la boussole (`2` passes)** :
   - *Passe `1` (neutre)* : `0.57 - 0.46` à la pause (`31 / 46 / 23`, `0 - 0` `37 %`), `1.50 - 1.02` au final (`48 / 26 / 26`, les deux marquent `47 %`, `3+` buts `46 %`).
   - *Passe `2` (ajustée)* : `0.48 - 0.47` à la pause (`26 / 48 / 26`, `0 - 0` `40 %`), `1.39 - 1.05` au final (`44 / 27 / 29`, les deux marquent `47 %`, `3+` buts `44 %`). Scores cités : `1 - 0`, `1 - 1`, `0 - 0`, `2 - 0`, `0 - 1`.
   - *Indice d'écart de niveau* : `+0.43` pour Alavés (`1.33 - 1.12` buts attendus, force terrain `0.86`, écart de forme `−0.50`). Source : modèle calibré interne `(55/32/13)` de la collecte ; le site de pronostics n'est pas utilisé pour ce match.
   - *Lecture critique* : la boussole est prudente, ce que les faits confirment. Je retiens le `1 - 0` pour Alavés, sans certitude, et la limite à un but d'Espanyol comme prédiction causale.
   - *Visuels liés* : [`Boussole des scores`](planches/04_deportivo_alaves_vs_espanyol_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/04_deportivo_alaves_vs_espanyol_07_indice_niveau.png)
4. **Double notation (`/ 10`)** :
   - **Note A — `Lisibilité du score et de l'issue` : `3.5 / 10`** (`1 - 0`, `1 - 1`, `0 - 0` et `2 - 0` sont presque à égalité).
   - **Note B — `Fiabilité de la prédiction causale (Espanyol marque au plus un but)` : `8.0 / 10` — palier `Prédiction limpide`** :
     1. *Cohérence Terrain du jour + `5` derniers matchs* : **`2.0 / 2`** (Espanyol marque exactement un but dans `6` déplacements sur `7`, et deux buts une seule fois).
     2. *Effectifs et fraîcheur* : **`1.0 / 2`** (six absents chez Alavés, trois chez Espanyol ; Alavés a joué la coupe le `01/12`).
     3. *Alignement Tactique & Conditions* : **`2.0 / 2`** (Alavés concède `1.0` grosse occasion par match à domicile ; `2.5 °C`, sans vent).
     4. *Sécurité Gardiens & Finition* : **`1.5 / 2`** (`Fortuño` très bien noté ; `Sivera` fiable) ; deux attaquants absents chez Espanyol.
     5. *Couverture des variantes & vitesse de validation* : **`1.5 / 2`** (`0 - 0`, `1 - 0`, `0 - 1`, `1 - 1` passent ; un `2 - 0` pour Espanyol casse la prédiction ; on sait tout à la `90e`).
   - **Condition `H-1`** : vérifier qu'Espanyol n'aligne pas de nouvel attaquant de référence, et que `Boyé` et `Pérez` sont titulaires côté Alavés. Si Espanyol aligne `Milla` seul en pointe, la note reste à `8.0` ; si Alavés en aligne deux de moins, elle descend à `7.5`.

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
Alavés, privé de six joueurs, presse peu ; Espanyol défend bas en `5-3-2` et attend. Pause `0 - 0`. Après la pause, Alavés pousse à domicile et marque un but, souvent sur une action de ses ailiers ou un corner ; Espanyol répond peu et reste à un but. Issue la plus probable : `1 - 0` pour Alavés, avec `1 - 1` et `2 - 0` proches.

### 2. Conclusion logique
Le fait le plus solide est la régularité d'Espanyol à l'extérieur : il marque exactement un but dans `6` déplacements sur `7`, et sa production offensive est faible (`1.3` grosse occasion par match). Face à un Alavés qui concède peu de grosses occasions à domicile, ce signal tient. Le vainqueur reste ouvert ; l'effectif amputé d'Alavés pèse. Je préfère donc « Espanyol marque au plus un but » à une prédiction sur l'issue. Les `5` visuels vont dans ce sens : `Fortuño`, `Boyé` et `Suárez` sont les mieux notés ([`Top notes`](players_to_watch/04_deportivo_alav_s_vs_espanyol/1_top_rated.png)) ; `Boyé`, `Pérez` et `Suárez` sont les plus en forme ([`Dynamique`](players_to_watch/04_deportivo_alav_s_vs_espanyol/2_trending.png)) ; `Díaz` et `Suárez` marquent au-dessus de leurs occasions ([`Surperformance`](players_to_watch/04_deportivo_alav_s_vs_espanyol/3_overperformers.png)) ; `Bauzà` et `Rebbach` en dessous ([`Sous-performance`](players_to_watch/04_deportivo_alav_s_vs_espanyol/4_underperformers.png)) ; `Suárez`, `Milla` et `Expósito` créent le plus ([`Créateurs`](players_to_watch/04_deportivo_alav_s_vs_espanyol/5_chance_creators.png)). Leçon de l'index des erreurs (Cause n°12) : une équipe qui marque toujours exactement un but à l'extérieur n'est pas un hasard ; il faut lire le plafond, pas la moyenne.

### 3. Points de fragilité et angles morts
- **Un second but d'Espanyol** sur un coup de pied arrêté ou une erreur casserait la prédiction.
- **Six absents chez Alavés** : la défense et le milieu peuvent être débordés.
- **Arbitre `null`** et onzes officiels inconnus.
- **Lignes `M-1` à `M-3` d'Espanyol à reconfirmer** dans le dossier avant publication (voir section `3`).

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués dans ces conditions, Espanyol marque au plus un but environ `8` fois ; au final, Alavés gagne environ `4` fois, `3` nuls et Espanyol `3` fois.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : `0 - 0` à la pause, puis `1 - 0` au final.
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Égalité (0 - 0)`
   - **Score et issue finale** : `Victoire Alavés (1 - 0)` *(variantes `1 - 1`, `2 - 0`)*
   - **`MT / Fin`** : `X / 1`
   - **`1re MT / 2e MT` séparées** : `X / 1`
   - **Lisibilité du rythme inter-mi-temps** : `Faible — bascule ouverte (indicatif)`
   - **Rythme corners (observation pure)** : total autour de `9.89` ; `MT / Fin` corners : `V1 / V1` (39 %), `V2 / V2` (19 %) ; `1re MT / 2e MT` corners : `V1 / V1` (28 %), `V2 / V1` (20 %)
3. **Prédiction causale la plus probable** : **Condition et cause** : Espanyol marque exactement un but dans `6` déplacements sur `7`, avec une production faible (`1.3` grosse occasion par match), face à un Alavés qui concède peu de grosses occasions à domicile (`1.0`) → **Conséquence** : **`Espanyol marque au plus un but`**.
4. **Double notation (`/ 10`)** :
   - **Note A (`Lisibilité du score et de l'issue`)** : **`3.5 / 10`**
   - **Note B (`Fiabilité de la prédiction causale`)** : **`8.0 / 10` — `Prédiction limpide`** (`2.0 + 1.0 + 2.0 + 1.5 + 1.5`)

`[Claude Haiku 5.5 — Claude Code]`
