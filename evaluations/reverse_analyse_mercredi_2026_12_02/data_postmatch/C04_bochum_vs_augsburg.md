# ANALYSE DE MATCH — Bochum vs Augsburg

**Mode CLI :** `match` | **Paramètres :** 2026-12-02T19:45:00Z  
**Garanties Architecturales :** Zéro valeur inventée (`null` strict), séparation Double-Aveugle (zéro cote bookmaker), mur temporel `--before` strict, et zéro addition de grandeurs incompatibles.
## 1. Onglet `Matchs_Equipe`
| match_id | date_utc | competition | domicile_exterieur | adversaire | rang_adversaire | score_mt | score_fin | buts_jeu_courant | buts_cpa | buts_penalty | cartons_rouges | xG | xGA | npxG | PPDA | Field_Tilt_% | xT | passes_progressives | SCA | GCA | duels_aeriens_% | provenance |
| ---: | :--- | :--- | :--- | :--- | ---: | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum (Domicile) | Augsburg | null | 1-0 | 1-2 | 1 | 0 | 0 | 0 | 0.77 | 1.58 | 0.77 | 4.65 | 42.7 | 0.97 | 57 | 13 | 2 | 48.9 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/matches/augsburg-vs-bochum/2rw09e) |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg (Extérieur) | Bochum | null | 0-1 | 2-1 | 1 | 0 | 1 | 0 | 1.58 | 0.77 | 0.79 | 1.95 | 57.3 | 1.87 | 71 | 28 | 4 | 51.1 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/matches/augsburg-vs-bochum/2rw09e) |
## 2. Onglet `Joueurs_Par_Match`
| match_id | date_utc | competition | equipe | joueur | titulaire_ou_banc | minutes | poste_exact | xG | npxG | PSxG_xGOT | buts | xA | xAG | passes_decisives | key_passes | SCA | GCA | xT | passes_progressives | courses_progressives | xGChain | xGBuildup | tacles_interceptions | recuperations | duels_aeriens_% | fautes_commises | fautes_subies | cartons_jaunes | cartons_rouges |
| ---: | :--- | :--- | :--- | :--- | :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Michael Gregoritsch | Titulaire | 67 | second attaquant | 0.150 | 0.150 | 0.600 | 1 | 0.140 | 0.000 | 0 | 0 | 0 | 0 | 0.201 | 2 | 0 | 0.283 | 0.029 | 0 | 4 | 66.7 | 0 | 1 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Timo Horn | Titulaire | 90 | gardien | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.081 | 9 | 0 | 0.029 | 0.029 | 0 | 8 | null | 0 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Philipp Hofmann | Banc | 26 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.011 | 0 | 0 | 0.032 | 0.032 | 0 | 0 | 66.7 | 1 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Sean Klaiber | Titulaire | 90 | latéral droit | 0.000 | 0.000 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 1 | 0 | 0.075 | 8 | 0 | 0.083 | 0.083 | 3 | 9 | 100.0 | 2 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Maximilian Wittek | Titulaire | 90 | latéral gauche | 0.030 | 0.030 | 0.000 | 0 | 0.030 | 0.000 | 0 | 0 | 0 | 0 | 0.200 | 16 | 2 | 0.033 | 0.000 | 4 | 2 | 50.0 | 2 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Marius Wolf | Banc | 1 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.025 | 2 | 0 | 0.000 | 0.000 | 0 | 0 | null | 0 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Koji Miyoshi | Titulaire | 90 | ailier droit | 0.580 | 0.580 | 0.880 | 1 | 0.340 | 0.000 | 0 | 0 | 4 | 1 | 0.116 | 4 | 0 | 0.725 | 0.145 | 1 | 4 | 0.0 | 3 | 1 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Gerrit Holtmann | Titulaire | 89 | ailier gauche | 0.100 | 0.100 | 0.000 | 0 | 0.010 | 0.580 | 1 | 1 | 1 | 1 | 0.077 | 2 | 4 | 0.682 | 0.000 | 3 | 6 | 50.0 | 0 | 3 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Alexis Claude-Maurice | Banc | 45 | joueur de champ | 0.100 | 0.100 | 0.020 | 0 | 0.040 | 0.148 | 0 | 2 | 3 | 0 | 0.087 | 2 | 2 | 0.251 | 0.000 | 1 | 0 | 0.0 | 0 | 2 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Yannik Keitel | Titulaire | 90 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 2 | 0 | 0.070 | 2 | 5 | 0.396 | 0.396 | 7 | 5 | 100.0 | 1 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Berkan Taz | Titulaire | 64 | milieu offensif | 0.000 | 0.000 | 0.000 | 0 | 0.020 | 0.069 | 0 | 2 | 2 | 0 | 0.080 | 2 | 1 | 0.650 | 0.580 | 0 | 2 | 0.0 | 0 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Philipp Strompf | Banc | 26 | joueur de champ | 0.030 | 0.030 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.014 | 2 | 0 | 0.029 | 0.000 | 0 | 0 | null | 0 | 1 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Finn Dahmen | Titulaire | 90 | gardien | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.039 | 3 | 0 | 0.352 | 0.352 | 0 | 5 | null | 0 | 0 | 1 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Michael Steinwender | Titulaire | 90 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 1 | 0 | 0.052 | 4 | 2 | 0.050 | 0.050 | 0 | 2 | 66.7 | 1 | 0 | 1 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Enis Çokaj | Banc | 26 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.040 | 0.029 | 0 | 1 | 1 | 0 | 0.041 | 1 | 0 | 0.062 | 0.032 | 1 | 2 | 100.0 | 0 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Young-Woo Seol | Titulaire | 89 | ailier droit | 0.000 | 0.000 | 0.000 | 0 | 0.040 | 0.000 | 0 | 0 | 3 | 1 | 0.145 | 5 | 2 | 1.279 | 1.279 | 1 | 3 | 100.0 | 3 | 1 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Fabian Rieder | Titulaire | 90 | milieu défensif | 0.950 | 0.160 | 0.630 | 1 | 0.080 | 0.029 | 0 | 1 | 2 | 1 | 0.290 | 8 | 4 | 1.334 | 0.356 | 3 | 7 | 50.0 | 0 | 1 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Christian Rasmussen | Titulaire | 75 | avant-centre | 0.000 | 0.000 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 2 | 0 | 0.049 | 1 | 3 | 0.102 | 0.102 | 1 | 3 | 16.7 | 0 | 2 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Robin Fellhauer | Titulaire | 90 | milieu défensif | 0.030 | 0.030 | 0.000 | 0 | 0.050 | 0.165 | 0 | 3 | 5 | 0 | 0.135 | 11 | 1 | 0.701 | 0.507 | 5 | 6 | 40.0 | 0 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Jarne Steuckers | Banc | 1 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.000 | 0 | 0 | 0.000 | 0.000 | 1 | 0 | null | 0 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Calvin Brackelmann | Titulaire | 45 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 0 | 0 | 0.080 | 7 | 1 | 0.332 | 0.332 | 1 | 3 | 0.0 | 2 | 0 | 1 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Anton Kade | Titulaire | 89 | milieu central | 0.280 | 0.280 | 0.000 | 0 | 0.120 | 0.000 | 0 | 0 | 3 | 0 | 0.046 | 3 | 2 | 0.583 | 0.206 | 3 | 3 | 33.3 | 0 | 2 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Arijon Ibrahimović | Titulaire | 45 | milieu central | 0.020 | 0.020 | 0.000 | 0 | 0.520 | 0.060 | 0 | 1 | 1 | 0 | 0.161 | 3 | 1 | 0.106 | 0.029 | 0 | 4 | 0.0 | 0 | 1 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Rodrigo Ribeiro | Banc | 23 | joueur de champ | 0.030 | 0.030 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 1 | 0 | 0.000 | 0 | 0 | 0.032 | 0.000 | 1 | 1 | null | 0 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Yiğit Karademir | Titulaire | 64 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 1 | 0 | 0.048 | 4 | 2 | 0.052 | 0.052 | 4 | 2 | 100.0 | 0 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Mansour Ouro-Tagba | Banc | 15 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.000 | 0 | 0 | 0.000 | 0.000 | 1 | 1 | null | 0 | 0 | 1 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Mats Pannewig | Titulaire | 64 | milieu défensif | 0.020 | 0.020 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.028 | 1 | 0 | 0.021 | 0.000 | 3 | 6 | 28.6 | 2 | 0 | 1 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Juma Bah | Titulaire | 90 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 1 | 0 | 0.077 | 6 | 2 | 0.493 | 0.493 | 5 | 2 | 85.7 | 2 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Hennes Behrens | Titulaire | 90 | ailier gauche | 0.000 | 0.000 | 0.000 | 0 | 0.300 | 0.193 | 1 | 2 | 5 | 1 | 0.455 | 13 | 1 | 0.612 | 0.416 | 5 | 3 | 0.0 | 0 | 2 | 1 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Uchenna Ogundu | Banc | 1 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.000 | 0 | 0 | 0.000 | 0.000 | 0 | 0 | null | 0 | 0 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Tim Schnitzer | Banc | 45 | joueur de champ | 0.010 | 0.010 | 0.000 | 0 | 0.010 | 0.045 | 0 | 1 | 2 | 1 | 0.060 | 4 | 1 | 0.389 | 0.148 | 3 | 2 | 33.3 | 0 | 1 | 0 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Tom Meyer | Titulaire | 90 | milieu défensif | 0.000 | 0.000 | 0.000 | 0 | 0.070 | 0.000 | 0 | 0 | 0 | 0 | 0.099 | 3 | 0 | 0.032 | 0.032 | 4 | 3 | 44.4 | 0 | 0 | 0 | 0 |
## 3. Onglet `Gardiens_Par_Match`
| match_id | date_utc | equipe | gardien | minutes | PSxG_plus_minus | crosses_stopped_% | OPA |
| ---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| 6545823 | 2026-12-02T19:45:00Z | Bochum | Timo Horn | 90 | -0.750 | 5.3 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | Augsburg | Finn Dahmen | 90 | -0.120 | 12.5 | 0 |
## 4. Onglet `Couloirs_Match`
| match_id | date_utc | competition | equipe | adversaire | couloir | pct_attaques | xT_genere | xT_concede | passes_progressives | centres |
| ---: | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Augsburg | Gauche | 40.0 | 0.383 | 0.856 | 25 | 3 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Augsburg | Axe | 30.0 | 0.345 | 0.459 | 14 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Bochum | Augsburg | Droite | 30.0 | 0.242 | 0.557 | 18 | 3 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Bochum | Gauche | 35.0 | 0.856 | 0.383 | 29 | 12 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Bochum | Axe | 28.0 | 0.459 | 0.345 | 14 | 0 |
| 6545823 | 2026-12-02T19:45:00Z | DFB Pokal | Augsburg | Bochum | Droite | 37.0 | 0.557 | 0.242 | 28 | 4 |
## 5. Onglet `Impact_Absences`
| competition | equipe | joueur_cible | condition | nb_matchs | points/match | npxG | xGA | xT_Gauche | xT_Axe | xT_Droite | SCA | Field_Tilt_% | PPDA |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
