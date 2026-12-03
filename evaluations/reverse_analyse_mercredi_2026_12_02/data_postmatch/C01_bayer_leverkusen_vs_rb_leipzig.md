# ANALYSE DE MATCH — Bayer Leverkusen vs RB Leipzig

**Mode CLI :** `match` | **Paramètres :** 2026-12-02T17:00:00Z  
**Garanties Architecturales :** Zéro valeur inventée (`null` strict), séparation Double-Aveugle (zéro cote bookmaker), mur temporel `--before` strict, et zéro addition de grandeurs incompatibles.
## 1. Onglet `Matchs_Equipe`
| match_id | date_utc | competition | domicile_exterieur | adversaire | rang_adversaire | score_mt | score_fin | buts_jeu_courant | buts_cpa | buts_penalty | cartons_rouges | xG | xGA | npxG | PPDA | Field_Tilt_% | xT | passes_progressives | SCA | GCA | duels_aeriens_% | provenance |
| ---: | :--- | :--- | :--- | :--- | ---: | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen (Domicile) | RB Leipzig | null | 1-2 | 4-5 | 4 | 0 | 0 | 1 | 1.87 | 1.52 | 1.87 | 4.50 | 59.3 | 2.87 | 104 | 39 | 8 | 18.2 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/matches/bayer-leverkusen-vs-rb-leipzig/803a6n9) |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig (Extérieur) | Bayer Leverkusen | null | 2-1 | 5-4 | 5 | 0 | 0 | 1 | 1.52 | 1.87 | 1.52 | 5.90 | 40.7 | 2.33 | 78 | 35 | 10 | 81.8 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/matches/bayer-leverkusen-vs-rb-leipzig/803a6n9) |
## 2. Onglet `Joueurs_Par_Match`
| match_id | date_utc | competition | equipe | joueur | titulaire_ou_banc | minutes | poste_exact | xG | npxG | PSxG_xGOT | buts | xA | xAG | passes_decisives | key_passes | SCA | GCA | xT | passes_progressives | courses_progressives | xGChain | xGBuildup | tacles_interceptions | recuperations | duels_aeriens_% | fautes_commises | fautes_subies | cartons_jaunes | cartons_rouges |
| ---: | :--- | :--- | :--- | :--- | :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Ørjan Håskjold Nyland | Titulaire | 120 | gardien | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.039 | 4 | 0 | 0.147 | 0.147 | 0 | 6 | null | 0 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Janis Blaswich | Titulaire | 120 | gardien | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.036 | 2 | 0 | 0.923 | 0.923 | 0 | 11 | null | 0 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Willi Orbán | Titulaire | 120 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 1 | 0 | 0.090 | 6 | 1 | 0.994 | 0.994 | 6 | 4 | 100.0 | 0 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Jonas Hofmann | Banc | 7 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 1 | 0 | 0.023 | 1 | 1 | 0.023 | 0.023 | 0 | 1 | null | 0 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Patrik Schick | Titulaire | 120 | avant-centre | 0.330 | 0.330 | 0.260 | 1 | 0.020 | 0.000 | 0 | 0 | 1 | 0 | 0.015 | 2 | 0 | 1.120 | 0.741 | 3 | 1 | 16.7 | 0 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Aleix García | Titulaire | 120 | milieu défensif | 0.020 | 0.020 | 0.000 | 0 | 0.460 | 0.565 | 1 | 3 | 8 | 1 | 0.422 | 7 | 0 | 1.637 | 0.979 | 5 | 4 | 50.0 | 1 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Benjamin Henrichs | Banc | 33 | joueur de champ | 0.140 | 0.140 | 0.750 | 1 | 0.010 | 0.000 | 0 | 0 | 1 | 0 | 0.022 | 1 | 0 | 0.380 | 0.242 | 2 | 3 | 100.0 | 1 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Christopher Nkunku | Banc | 33 | joueur de champ | 0.120 | 0.120 | 0.640 | 1 | 0.270 | 0.000 | 0 | 0 | 0 | 0 | 0.109 | 4 | 0 | 0.242 | 0.124 | 1 | 2 | 50.0 | 1 | 1 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Christoph Baumgartner | Titulaire | 87 | milieu offensif | 0.390 | 0.390 | 0.000 | 0 | 0.010 | 0.000 | 0 | 1 | 1 | 0 | 0.229 | 2 | 1 | 0.532 | 0.040 | 0 | 2 | 20.0 | 1 | 1 | 1 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Edmond Tapsoba | Titulaire | 120 | défenseur central | 0.060 | 0.060 | 0.000 | 0 | 0.030 | 0.066 | 0 | 1 | 3 | 1 | 0.199 | 10 | 4 | 1.759 | 1.601 | 2 | 4 | 11.1 | 2 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | David Raum | Titulaire | 120 | latéral gauche | 0.000 | 0.000 | 0.000 | 0 | 0.320 | 0.291 | 2 | 6 | 8 | 2 | 0.499 | 11 | 3 | 0.768 | 0.369 | 5 | 4 | 100.0 | 0 | 2 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Facundo Medina | Titulaire | 120 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.020 | 0.000 | 0 | 0 | 0 | 0 | 0.211 | 18 | 3 | 1.738 | 1.738 | 1 | 2 | 0.0 | 2 | 1 | 1 | 1 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Nathan Tella | Banc | 47 | joueur de champ | 0.020 | 0.020 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 0 | 0 | 0.034 | 3 | 0 | 0.531 | 0.507 | 1 | 3 | 25.0 | 2 | 0 | 1 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Ridle Baku | Titulaire | 120 | latéral droit | 0.030 | 0.030 | 0.000 | 0 | 0.030 | 0.124 | 0 | 1 | 2 | 1 | 0.219 | 16 | 3 | 0.527 | 0.256 | 6 | 5 | null | 1 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Moussa Diaby | Titulaire | 73 | ailier droit | 0.020 | 0.020 | 0.000 | 0 | 0.230 | 0.390 | 1 | 3 | 4 | 1 | 0.483 | 4 | 4 | 0.916 | 0.505 | 0 | 5 | null | 0 | 0 | 1 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Miguel Gutiérrez | Titulaire | 113 | latéral gauche | 0.020 | 0.020 | 0.000 | 0 | 0.020 | 0.017 | 0 | 1 | 3 | 0 | 0.142 | 8 | 0 | 0.953 | 0.885 | 1 | 6 | null | 3 | 2 | 1 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Jarell Quansah | Titulaire | 63 | latéral droit | 0.140 | 0.140 | 0.890 | 1 | 0.040 | 0.000 | 0 | 0 | 1 | 1 | 0.130 | 11 | 0 | 0.512 | 0.310 | 4 | 2 | 33.3 | 1 | 1 | 1 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Malik Tillman | Banc | 30 | joueur de champ | 0.390 | 0.390 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 0 | 0 | 0.039 | 1 | 0 | 0.474 | 0.080 | 2 | 1 | null | 0 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Rocco Reitz | Banc | 49 | joueur de champ | 0.140 | 0.140 | 0.170 | 1 | 0.010 | 0.000 | 0 | 0 | 1 | 1 | 0.044 | 0 | 1 | 0.274 | 0.138 | 0 | 2 | 50.0 | 0 | 1 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Equi Fernández | Titulaire | 105 | milieu défensif | 0.240 | 0.240 | 0.000 | 0 | 0.120 | 0.320 | 1 | 2 | 3 | 1 | 0.375 | 8 | 4 | 1.698 | 0.959 | 4 | 10 | 33.3 | 1 | 1 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Antonio Nusa | Titulaire | 87 | ailier gauche | 0.060 | 0.060 | 0.040 | 1 | 0.090 | 0.258 | 1 | 3 | 6 | 2 | 0.297 | 5 | 11 | 0.675 | 0.296 | 1 | 4 | 100.0 | 0 | 2 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Maxime Estève | Banc | 15 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.000 | 0 | 0 | 0.119 | 0.119 | 0 | 0 | 100.0 | 0 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Castello Lukeba | Titulaire | 105 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.020 | 0.000 | 0 | 0 | 1 | 0 | 0.114 | 15 | 2 | 0.617 | 0.617 | 5 | 4 | 100.0 | 0 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Neil El Aynaoui | Titulaire | 71 | milieu défensif | 0.040 | 0.040 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 0 | 0 | 0.028 | 1 | 2 | 0.659 | 0.565 | 3 | 1 | 100.0 | 0 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Ezechiel Banzuzi | Titulaire | 120 | milieu défensif | 0.060 | 0.060 | 0.460 | 1 | 0.010 | 0.111 | 0 | 1 | 3 | 0 | 0.076 | 1 | 0 | 0.627 | 0.563 | 6 | 6 | 100.0 | 3 | 0 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Rômulo | Banc | 49 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.020 | 0.000 | 0 | 0 | 0 | 0 | 0.052 | 0 | 1 | 0.163 | 0.163 | 0 | 0 | 100.0 | 1 | 1 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Afonso Moreira | Titulaire | 90 | ailier gauche | 0.090 | 0.090 | 0.000 | 0 | 0.030 | 0.033 | 0 | 1 | 7 | 1 | 0.206 | 7 | 6 | 1.326 | 0.666 | 0 | 3 | null | 0 | 3 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Guéla Doué | Banc | 57 | joueur de champ | 0.000 | 0.000 | 0.000 | 0 | 0.030 | 0.057 | 1 | 2 | 3 | 1 | 0.325 | 13 | 3 | 0.890 | 0.834 | 3 | 2 | 0.0 | 1 | 1 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Brajan Gruda | Titulaire | 120 | ailier droit | 0.160 | 0.160 | 0.000 | 0 | 0.550 | 0.564 | 1 | 5 | 9 | 3 | 0.407 | 10 | 6 | 1.186 | 0.351 | 1 | 5 | null | 3 | 3 | 0 | 1 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Ibrahim Maza | Titulaire | 120 | milieu offensif | 0.470 | 0.470 | 0.420 | 1 | 0.070 | 0.051 | 0 | 2 | 4 | 0 | 0.219 | 8 | 5 | 1.663 | 0.947 | 3 | 2 | 0.0 | 2 | 2 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Tidiam Gomis | Titulaire | 71 | avant-centre | 0.380 | 0.380 | 0.070 | 0 | 0.030 | 0.000 | 0 | 0 | 2 | 1 | 0.100 | 2 | 3 | 0.788 | 0.408 | 1 | 2 | 100.0 | 0 | 2 | 0 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | Christian Kofane | Banc | 15 | joueur de champ | 0.060 | 0.060 | 0.380 | 1 | 0.000 | 0.000 | 0 | 0 | 1 | 1 | 0.008 | 1 | 0 | 0.080 | 0.023 | 0 | 0 | 0.0 | 0 | 0 | 0 | 0 |
## 3. Onglet `Gardiens_Par_Match`
| match_id | date_utc | equipe | gardien | minutes | PSxG_plus_minus | crosses_stopped_% | OPA |
| ---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| 6545818 | 2026-12-02T17:00:00Z | RB Leipzig | Ørjan Håskjold Nyland | 120 | -2.050 | 2.9 | 3 |
| 6545818 | 2026-12-02T17:00:00Z | Bayer Leverkusen | Janis Blaswich | 120 | -2.880 | 0.0 | 0 |
## 4. Onglet `Couloirs_Match`
| match_id | date_utc | competition | equipe | adversaire | couloir | pct_attaques | xT_genere | xT_concede | passes_progressives | centres |
| ---: | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | RB Leipzig | Gauche | 35.0 | 0.609 | 0.750 | 38 | 11 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | RB Leipzig | Axe | 24.0 | 0.641 | 0.632 | 14 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | Bayer Leverkusen | RB Leipzig | Droite | 41.0 | 1.617 | 0.944 | 52 | 14 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Bayer Leverkusen | Gauche | 39.0 | 0.750 | 0.609 | 30 | 5 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Bayer Leverkusen | Axe | 25.0 | 0.632 | 0.641 | 18 | 0 |
| 6545818 | 2026-12-02T17:00:00Z | DFB Pokal | RB Leipzig | Bayer Leverkusen | Droite | 36.0 | 0.944 | 1.617 | 30 | 7 |
## 5. Onglet `Impact_Absences`
| competition | equipe | joueur_cible | condition | nb_matchs | points/match | npxG | xGA | xT_Gauche | xT_Axe | xT_Droite | SCA | Field_Tilt_% | PPDA |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
