# ANALYSE DE MATCH — Kaiserslautern vs Freiburg

**Mode CLI :** `match` | **Paramètres :** 2026-12-02T17:00:00Z  
**Garanties Architecturales :** Zéro valeur inventée (`null` strict), séparation Double-Aveugle (zéro cote bookmaker), mur temporel `--before` strict, et zéro addition de grandeurs incompatibles.
## 1. Onglet `Matchs_Equipe`
| match_id | date_utc | competition | domicile_exterieur | adversaire | rang_adversaire | score_mt | score_fin | buts_jeu_courant | buts_cpa | buts_penalty | cartons_rouges | xG | xGA | npxG | PPDA | Field_Tilt_% | xT | passes_progressives | SCA | GCA | duels_aeriens_% | provenance |
| ---: | :--- | :--- | :--- | :--- | ---: | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern (Domicile) | Freiburg | null | 0-1 | 1-2 | 1 | 0 | 0 | 0 | 0.65 | 1.72 | 0.65 | 2.51 | 72.2 | 1.17 | 64 | 14 | 0 | 35.2 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/matches/kaiserslautern-vs-freiburg/2b40gg) |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg (Extérieur) | Kaiserslautern | null | 1-0 | 2-1 | 2 | 0 | 0 | 0 | 1.72 | 0.65 | 1.72 | 4.63 | 27.8 | 1.63 | 56 | 29 | 3 | 64.8 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/matches/kaiserslautern-vs-freiburg/2b40gg) |
## 2. Onglet `Joueurs_Par_Match`
| match_id | date_utc | competition | equipe | joueur | titulaire_ou_banc | minutes | poste_exact | xG | npxG | PSxG_xGOT | buts | xA | xAG | passes_decisives | key_passes | SCA | GCA | xT | passes_progressives | courses_progressives | xGChain | xGBuildup | tacles_interceptions | recuperations | duels_aeriens_% | fautes_commises | fautes_subies | cartons_jaunes | cartons_rouges |
| ---: | :--- | :--- | :--- | :--- | :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Matthias Ginter | Titulaire | 90 | défenseur central | 0.070 | 0.070 | 0.580 | 0 | 0.020 | 0.000 | 0 | 1 | 3 | 0 | 0.115 | 8 | 3 | 0.705 | 0.495 | 1 | 4 | 78.6 | 0 | 1 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Lukas Kübler | Banc | 1 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.000 | 0 | 0 | 0.000 | 0.000 | 0 | 0 | null | 0 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Vincenzo Grifo | Titulaire | 89 | ailier gauche | 0.070 | 0.070 | 0.000 | 0 | 0.790 | 0.927 | 2 | 5 | 7 | 2 | 0.328 | 7 | 2 | 1.492 | 0.134 | 1 | 6 | 0.0 | 0 | 1 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Marlon Ritter | Titulaire | 59 | milieu défensif | 0.040 | 0.040 | 0.000 | 0 | 0.030 | 0.000 | 0 | 0 | 0 | 0 | 0.096 | 5 | 0 | 0.038 | 0.000 | 4 | 4 | null | 0 | 1 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Lucas Höler | Titulaire | 64 | avant-centre | 0.090 | 0.090 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 1 | 0 | 0.005 | 0 | 0 | 0.537 | 0.447 | 0 | 3 | 56.2 | 0 | 1 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Jan Elvedi | Titulaire | 90 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.043 | 2 | 0 | 0.000 | 0.000 | 2 | 5 | 60.0 | 2 | 0 | 1 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Maximilian Eggestein | Titulaire | 90 | milieu défensif | 0.050 | 0.050 | 0.030 | 0 | 0.010 | 0.000 | 0 | 0 | 1 | 0 | 0.052 | 5 | 0 | 0.797 | 0.750 | 2 | 5 | 100.0 | 0 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Philipp Lienhart | Banc | 26 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.032 | 2 | 0 | 0.000 | 0.000 | 2 | 2 | 100.0 | 0 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Ivan Prtajin | Banc | 11 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 1 | 0 | 0.000 | 0 | 0 | 0.017 | 0.017 | 0 | 0 | 0.0 | 1 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Florian Müller | Titulaire | 90 | gardien | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.059 | 6 | 0 | 0.360 | 0.360 | 0 | 9 | null | 0 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Jacob Rasmussen | Titulaire | 90 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.130 | 0.066 | 0 | 1 | 2 | 0 | 0.167 | 14 | 0 | 0.158 | 0.092 | 3 | 5 | 54.5 | 1 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Jan-Niklas Beste | Banc | 45 | joueur de champ | 0.050 | 0.050 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.153 | 5 | 1 | 0.139 | 0.069 | 4 | 4 | null | 1 | 0 | 1 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Simon Asta | Titulaire | 59 | ailier droit | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 1 | 0 | 0.023 | 1 | 0 | 0.038 | 0.038 | 1 | 1 | 100.0 | 0 | 1 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Naatan Skyttä | Banc | 31 | joueur de champ | 0.090 | 0.090 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.014 | 1 | 2 | 0.092 | 0.000 | 1 | 1 | 100.0 | 0 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Julian Krahl | Titulaire | 90 | gardien | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.051 | 5 | 0 | 0.075 | 0.075 | 0 | 9 | 100.0 | 0 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Semih Şahin | Titulaire | 39 | milieu défensif | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.015 | 2 | 1 | 0.000 | 0.000 | 0 | 2 | null | 3 | 0 | 1 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Yuito Suzuki | Titulaire | 85 | milieu offensif | 1.000 | 1.000 | 0.920 | 1 | 0.010 | 0.050 | 0 | 1 | 6 | 1 | 0.192 | 1 | 3 | 1.485 | 0.273 | 1 | 5 | null | 0 | 3 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Igor Matanović | Banc | 26 | joueur de champ | 0.110 | 0.110 | 0.150 | 1 | 0.000 | 0.000 | 0 | 0 | 1 | 0 | 0.081 | 0 | 0 | 0.154 | 0.046 | 1 | 5 | 33.3 | 0 | 3 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Mário Sauer | Titulaire | 90 | milieu central | 0.070 | 0.070 | 0.000 | 0 | 0.010 | 0.017 | 0 | 1 | 2 | 0 | 0.073 | 3 | 0 | 0.121 | 0.038 | 1 | 3 | 0.0 | 0 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Yannik Engelhardt | Titulaire | 90 | milieu défensif | 0.070 | 0.070 | 0.000 | 0 | 0.220 | 0.221 | 0 | 2 | 4 | 0 | 0.076 | 5 | 1 | 0.730 | 0.181 | 2 | 5 | 66.7 | 0 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Paul Joly | Banc | 31 | joueur de champ | 0.050 | 0.050 | 0.000 | 0 | 0.020 | 0.284 | 0 | 1 | 2 | 0 | 0.056 | 3 | 0 | 0.486 | 0.141 | 2 | 2 | null | 0 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Philipp Treu | Titulaire | 90 | latéral droit | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 1 | 0 | 0.084 | 7 | 0 | 0.800 | 0.800 | 4 | 5 | 50.0 | 2 | 3 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Max Rosenfelder | Titulaire | 64 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.057 | 1 | 1 | 0.773 | 0.773 | 0 | 2 | 25.0 | 2 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Jordy Makengo | Titulaire | 90 | latéral gauche | 0.050 | 0.050 | 0.000 | 0 | 0.060 | 0.123 | 0 | 1 | 3 | 0 | 0.196 | 6 | 3 | 0.747 | 0.268 | 4 | 3 | null | 1 | 1 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Alex Murphy | Titulaire | 79 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 0 | 0 | 0.110 | 7 | 0 | 0.345 | 0.345 | 2 | 4 | 14.3 | 0 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Miloš Luković | Titulaire | 59 | second attaquant | 0.000 | 0.000 | 0.000 | 0 | 0.020 | 0.000 | 0 | 0 | 0 | 0 | 0.047 | 1 | 0 | 0.038 | 0.038 | 1 | 2 | 80.0 | 1 | 1 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Keisuke Goto | Banc | 5 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.021 | 0 | 1 | 1 | 0 | 0.006 | 0 | 0 | 0.021 | 0.000 | 0 | 1 | null | 0 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Cyriaque Irié | Titulaire | 45 | ailier droit | 0.160 | 0.160 | 0.100 | 0 | 0.090 | 0.021 | 0 | 1 | 1 | 0 | 0.195 | 3 | 3 | 0.559 | 0.381 | 1 | 4 | 100.0 | 1 | 1 | 1 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Ibrahim Kanaté | Titulaire | 90 | milieu central | 0.090 | 0.090 | 0.580 | 1 | 0.110 | 0.041 | 0 | 1 | 3 | 0 | 0.221 | 3 | 4 | 0.611 | 0.178 | 1 | 7 | 0.0 | 3 | 2 | 1 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Mika Haas | Titulaire | 90 | ailier gauche | 0.000 | 0.000 | 0.000 | 0 | 0.030 | 0.046 | 0 | 1 | 3 | 0 | 0.186 | 14 | 0 | 0.437 | 0.092 | 5 | 3 | 40.0 | 2 | 2 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Thierry Fidjeu-Tazemeta | Banc | 31 | joueur de champ | 0.330 | 0.330 | 0.140 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.026 | 0 | 1 | 0.345 | 0.000 | 0 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | David Schramm | Banc | 51 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.040 | 3 | 1 | 0.362 | 0.362 | 4 | 7 | 0.0 | 1 | 0 | 1 | 0 |
## 3. Onglet `Gardiens_Par_Match`
| match_id | date_utc | equipe | gardien | minutes | PSxG_plus_minus | crosses_stopped_% | OPA |
| ---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| 6545821 | 2026-12-02T17:00:00Z | Freiburg | Florian Müller | 90 | -0.280 | 11.5 | 1 |
| 6545821 | 2026-12-02T17:00:00Z | Kaiserslautern | Julian Krahl | 90 | -0.220 | 12.5 | 1 |
## 4. Onglet `Couloirs_Match`
| match_id | date_utc | competition | equipe | adversaire | couloir | pct_attaques | xT_genere | xT_concede | passes_progressives | centres |
| ---: | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Freiburg | Gauche | 48.0 | 0.733 | 0.422 | 35 | 15 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Freiburg | Axe | 26.0 | 0.208 | 0.522 | 14 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Kaiserslautern | Freiburg | Droite | 26.0 | 0.228 | 0.686 | 15 | 5 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Kaiserslautern | Gauche | 31.0 | 0.422 | 0.733 | 18 | 6 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Kaiserslautern | Axe | 35.0 | 0.522 | 0.208 | 9 | 0 |
| 6545821 | 2026-12-02T17:00:00Z | DFB Pokal | Freiburg | Kaiserslautern | Droite | 34.0 | 0.686 | 0.228 | 29 | 6 |
## 5. Onglet `Impact_Absences`
| competition | equipe | joueur_cible | condition | nb_matchs | points/match | npxG | xGA | xT_Gauche | xT_Axe | xT_Droite | SCA | Field_Tilt_% | PPDA |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
