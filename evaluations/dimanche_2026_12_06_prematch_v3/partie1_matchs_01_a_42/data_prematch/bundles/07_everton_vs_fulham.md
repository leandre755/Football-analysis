# PRÉPARATION MATCH À VENIR — Everton vs Fulham (Premier League, Last N=5)

**Mode CLI :** `upcoming` | **Paramètres :** Cloisonnement: Premier League | --before: 2026-12-06T14:00:00Z  
**Garanties Architecturales :** Données factuelles complètes (zéro valeur manquante), séparation Double-Aveugle (zéro cote bookmaker, zéro pronostic), mur temporel `--before` strict, et zéro addition de grandeurs incompatibles.
## 1. Onglet `Matchs_Equipe`
| match_id | date_utc | competition | domicile_exterieur | adversaire | rang_adversaire | score_mt | score_fin | buts_jeu_courant | buts_cpa | buts_penalty | cartons_rouges | xG | xGA | npxG | PPDA | Field_Tilt_% | xT | passes_progressives | SCA | GCA | duels_aeriens_% | provenance |
| ---: | :--- | :--- | :--- | :--- | ---: | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham (Extérieur) | Aston Villa | 12 | 0-1 | 1-1 | 1 | 0 | 0 | 0 | 2.24 | 1.83 | 2.24 | 4.20 | 44.4 | 2.05 | 51 | 25 | 0 | 57.1 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/match/5795496) |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton (Extérieur) | Newcastle United | 11 | 0-0 | 1-0 | 1 | 0 | 0 | 0 | 2.34 | 1.29 | 2.34 | 8.96 | 46.6 | 2.46 | 59 | 32 | 2 | 65.8 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/match/5795503) |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton (Domicile) | Coventry City | 14 | 0-0 | 3-1 | 3 | 0 | 0 | 0 | 1.43 | 1.21 | 1.43 | 5.20 | 43.4 | 2.42 | 58 | 28 | 6 | 64.7 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/match/5795508) |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham (Domicile) | Newcastle United | 11 | 0-0 | 1-1 | 1 | 0 | 0 | 0 | 0.70 | 1.14 | 0.70 | 3.93 | 65.0 | 1.65 | 66 | 22 | 2 | 40.0 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/match/5795509) |
| 5795522 | 2026-11-21T12:30:00Z | Premier League | Fulham (Extérieur) | Manchester City | 2 | 1-0 | 1-1 | 1 | 0 | 0 | 0 | 0.74 | 1.87 | 0.74 | 4.94 | 44.9 | 1.36 | 44 | 9 | 2 | 55.2 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/match/5795522) |
| 5795517 | 2026-11-23T20:00:00Z | Premier League | Everton (Extérieur) | Brentford | 6 | 0-2 | 0-4 | 0 | 0 | 0 | 1 | 0.23 | 2.57 | 0.23 | 10.60 | 26.7 | 0.66 | 32 | 8 | 0 | 48.4 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/match/5795517) |
| 5795528 | 2026-11-29T12:00:00Z | Premier League | Everton (Domicile) | Liverpool | 3 | 1-1 | 1-1 | 1 | 0 | 0 | 0 | 0.71 | 1.59 | 0.71 | 7.60 | 32.4 | 1.50 | 59 | 27 | 0 | 48.0 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/match/5795528) |
| 5795529 | 2026-11-29T14:05:00Z | Premier League | Fulham (Domicile) | AFC Bournemouth | 8 | 1-1 | 1-2 | 0 | 0 | 1 | 0 | 1.60 | 1.85 | 0.81 | 6.76 | 49.2 | 1.54 | 73 | 16 | 2 | 59.4 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/match/5795529) |
| 5795536 | 2026-12-02T20:15:00Z | Premier League | Everton (Extérieur) | Aston Villa | 12 | 1-0 | 1-2 | 1 | 0 | 0 | 0 | 2.06 | 1.66 | 2.06 | 6.08 | 43.3 | 1.94 | 43 | 27 | 2 | 53.3 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/match/5795536) |
| 5795544 | 2026-12-03T20:00:00Z | Premier League | Fulham (Extérieur) | Tottenham Hotspur | 10 | 1-0 | 1-1 | 1 | 0 | 0 | 0 | 0.85 | 0.49 | 0.85 | 5.37 | 36.8 | 1.47 | 67 | 16 | 2 | 44.4 | FotMob SSR + Opta PerformFeeds F24 (https://www.fotmob.com/match/5795544) |
## 2. Onglet `Joueurs_Par_Match`
| match_id | date_utc | competition | equipe | joueur | titulaire_ou_banc | minutes | poste_exact | xG | npxG | PSxG_xGOT | buts | xA | xAG | passes_decisives | key_passes | SCA | GCA | xT | passes_progressives | courses_progressives | xGChain | xGBuildup | tacles_interceptions | recuperations | duels_aeriens_% | fautes_commises | fautes_subies | cartons_jaunes | cartons_rouges |
| ---: | :--- | :--- | :--- | :--- | :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Tom Cairney | Banc | 15 | milieu | 0.000 | 0.000 | 0.000 | 0 | 0.070 | 0.058 | 0 | 1 | 1 | 0 | 0.104 | 2 | 0 | 0.155 | 0.000 | 0 | 1 | 100.0 | 1 | 0 | 1 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Bernd Leno | Titulaire | 90 | gardien | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.038 | 3 | 0 | 0.939 | 0.939 | 0 | 5 | 0.0 | 0 | 0 | 0 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Timothy Castagne | Titulaire | 87 | latéral droit | 0.000 | 0.000 | 0.000 | 0 | 0.450 | 0.460 | 0 | 1 | 1 | 0 | 0.125 | 5 | 0 | 1.294 | 0.833 | 4 | 5 | 50.0 | 1 | 0 | 0 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Kenny Tete | Banc | 11 | défenseur | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 1 | 0 | 0.019 | 1 | 0 | 0.151 | 0.151 | 2 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Sander Berge | Titulaire | 90 | milieu défensif | 0.000 | 0.000 | 0.000 | 0 | 0.020 | 0.000 | 0 | 0 | 0 | 0 | 0.113 | 3 | 0 | 1.294 | 1.294 | 2 | 4 | 50.0 | 1 | 0 | 0 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Alex Iwobi | Titulaire | 75 | ailier gauche | 0.630 | 0.630 | 0.290 | 0 | 0.160 | 0.065 | 0 | 2 | 5 | 0 | 0.198 | 4 | 0 | 2.027 | 0.614 | 2 | 4 | 0.0 | 0 | 0 | 0 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Antonee Robinson | Titulaire | 90 | latéral gauche | 0.150 | 0.150 | 0.640 | 0 | 0.180 | 0.371 | 0 | 1 | 1 | 0 | 0.258 | 9 | 3 | 1.896 | 1.294 | 3 | 5 | 25.0 | 1 | 0 | 0 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Calvin Bassey | Titulaire | 90 | défenseur central | 0.090 | 0.090 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 0 | 0 | 0.146 | 9 | 1 | 1.236 | 0.784 | 2 | 2 | 50.0 | 1 | 2 | 1 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | David Affengruber | Titulaire | 90 | défenseur central | 0.190 | 0.190 | 0.550 | 0 | 0.020 | 0.000 | 0 | 0 | 2 | 0 | 0.070 | 2 | 0 | 1.896 | 1.135 | 7 | 5 | 75.0 | 1 | 0 | 1 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Oscar Bobb | Titulaire | 79 | ailier droit | 0.400 | 0.400 | 0.400 | 0 | 0.150 | 0.103 | 0 | 1 | 6 | 0 | 0.444 | 5 | 11 | 2.027 | 1.267 | 1 | 2 | 0.0 | 2 | 0 | 0 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Rodrigo Muniz | Banc | 3 | attaquant | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.000 | 0 | 0 | 0.000 | 0.000 | 0 | 0 | 0.0 | 0 | 1 | 0 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Shea Charles | Titulaire | 90 | milieu défensif | 0.510 | 0.510 | 0.000 | 0 | 0.020 | 0.028 | 0 | 1 | 2 | 0 | 0.096 | 6 | 3 | 1.289 | 0.675 | 1 | 7 | 100.0 | 1 | 1 | 0 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Hugo Larsson | Banc | 3 | milieu | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.000 | 0 | 0 | 0.000 | 0.000 | 0 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | César Palacios | Banc | 11 | attaquant | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.001 | 0 | 0 | 0.000 | 0.000 | 1 | 2 | 0.0 | 1 | 0 | 0 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Gonzalo García | Titulaire | 87 | avant-centre | 0.360 | 0.360 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 2 | 0 | 0.086 | 0 | 3 | 1.290 | 0.765 | 0 | 0 | 100.0 | 1 | 0 | 0 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Joshua King | Titulaire | 79 | milieu offensif | 0.000 | 0.000 | 0.000 | 0 | 0.200 | 0.085 | 0 | 1 | 4 | 0 | 0.353 | 2 | 4 | 1.240 | 1.086 | 3 | 2 | 33.3 | 1 | 2 | 0 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | James Tarkowski | Titulaire | 90 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.021 | 0 | 1 | 1 | 0 | 0.070 | 2 | 1 | 0.247 | 0.226 | 1 | 3 | 100.0 | 1 | 0 | 0 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Michael Keane | Banc | 8 | défenseur | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.012 | 0 | 0 | 0.000 | 0.000 | 0 | 1 | 0.0 | 0 | 0 | 0 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Jordan Pickford | Titulaire | 90 | gardien | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.078 | 10 | 0 | 0.258 | 0.258 | 0 | 13 | 0.0 | 0 | 0 | 0 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Vitaliy Mykolenko | Titulaire | 90 | latéral gauche | 0.000 | 0.000 | 0.000 | 0 | 0.040 | 0.000 | 0 | 0 | 1 | 0 | 0.230 | 5 | 1 | 0.581 | 0.581 | 0 | 4 | 66.7 | 0 | 1 | 0 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Kiernan Dewsbury-Hall | Titulaire | 90 | milieu offensif | 0.150 | 0.150 | 0.010 | 0 | 0.280 | 0.566 | 0 | 3 | 8 | 1 | 0.625 | 6 | 5 | 2.333 | 0.620 | 3 | 4 | 100.0 | 0 | 1 | 0 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | James Garner | Titulaire | 90 | milieu défensif | 0.210 | 0.210 | 0.000 | 0 | 0.100 | 0.085 | 0 | 1 | 4 | 0 | 0.074 | 1 | 2 | 1.132 | 0.801 | 3 | 5 | 0.0 | 1 | 2 | 0 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Hayden Hackney | Banc | 1 | milieu | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.010 | 0 | 0 | 0.000 | 0.000 | 0 | 0 | 0.0 | 0 | 1 | 0 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Jarrad Branthwaite | Titulaire | 82 | défenseur central | 0.070 | 0.070 | 0.540 | 0 | 0.080 | 0.202 | 0 | 1 | 2 | 0 | 0.089 | 6 | 2 | 1.641 | 1.373 | 2 | 5 | 78.6 | 1 | 1 | 0 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Brennan Johnson | Banc | 10 | milieu | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.010 | 0 | 0 | 0.000 | 0.000 | 0 | 0 | 0.0 | 0 | 1 | 1 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Jake O'Brien | Titulaire | 90 | latéral droit | 0.200 | 0.200 | 0.670 | 0 | 0.080 | 0.093 | 0 | 1 | 2 | 0 | 0.296 | 9 | 1 | 0.368 | 0.021 | 2 | 5 | 66.7 | 1 | 1 | 0 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Merlin Röhl | Titulaire | 90 | ailier droit | 0.050 | 0.050 | 0.000 | 0 | 0.020 | 0.000 | 0 | 0 | 2 | 0 | 0.115 | 3 | 1 | 0.584 | 0.536 | 1 | 5 | 0.0 | 1 | 1 | 0 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Thierno Barry | Titulaire | 80 | avant-centre | 1.290 | 1.290 | 1.000 | 1 | 0.210 | 0.133 | 0 | 2 | 3 | 0 | 0.366 | 1 | 1 | 1.663 | 0.239 | 1 | 1 | 50.0 | 3 | 3 | 0 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Tyrique George | Titulaire | 89 | ailier gauche | 0.120 | 0.120 | 0.160 | 0 | 0.110 | 0.066 | 0 | 1 | 5 | 1 | 0.356 | 10 | 4 | 1.870 | 0.788 | 2 | 4 | 100.0 | 1 | 0 | 1 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Harrison Armstrong | Titulaire | 90 | milieu défensif | 0.350 | 0.350 | 0.000 | 0 | 0.040 | 0.068 | 0 | 2 | 4 | 0 | 0.132 | 6 | 3 | 0.736 | 0.217 | 1 | 1 | 66.7 | 0 | 1 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | James Tarkowski | Titulaire | 90 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 1 | 0 | 0.041 | 4 | 0 | 0.756 | 0.756 | 1 | 1 | 66.7 | 0 | 0 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Michael Keane | Banc | 1 | défenseur | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.001 | 0 | 0 | 0.000 | 0.000 | 0 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Jordan Pickford | Titulaire | 90 | gardien | 0.000 | 0.000 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 0 | 0 | 0.088 | 8 | 0 | 0.461 | 0.461 | 0 | 11 | 100.0 | 0 | 0 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Vitaliy Mykolenko | Titulaire | 90 | latéral gauche | 0.140 | 0.140 | 0.260 | 0 | 0.190 | 0.265 | 1 | 2 | 3 | 1 | 0.535 | 10 | 4 | 1.179 | 0.755 | 3 | 7 | 75.0 | 0 | 2 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Kiernan Dewsbury-Hall | Titulaire | 90 | milieu offensif | 0.180 | 0.180 | 0.220 | 1 | 0.110 | 0.044 | 0 | 1 | 4 | 0 | 0.234 | 4 | 5 | 0.894 | 0.342 | 5 | 3 | 0.0 | 0 | 0 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | James Garner | Titulaire | 90 | milieu défensif | 0.000 | 0.000 | 0.000 | 0 | 0.050 | 0.000 | 0 | 0 | 1 | 1 | 0.303 | 4 | 0 | 1.175 | 1.175 | 4 | 3 | 0.0 | 1 | 0 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Hayden Hackney | Banc | 17 | milieu | 0.050 | 0.050 | 0.030 | 0 | 0.000 | 0.023 | 0 | 1 | 3 | 0 | 0.030 | 1 | 1 | 0.440 | 0.140 | 0 | 2 | 0.0 | 1 | 0 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Jarrad Branthwaite | Titulaire | 89 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.100 | 0.026 | 0 | 1 | 3 | 1 | 0.148 | 7 | 4 | 0.550 | 0.391 | 2 | 3 | 90.0 | 1 | 1 | 1 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Brennan Johnson | Banc | 17 | milieu | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.021 | 0 | 1 | 1 | 0 | 0.019 | 0 | 0 | 0.070 | 0.049 | 0 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Jake O'Brien | Banc | 17 | défenseur | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.020 | 2 | 0 | 0.140 | 0.140 | 1 | 1 | 100.0 | 0 | 0 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Charly Alcaraz | Banc | 1 | milieu | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.000 | 0 | 0 | 0.049 | 0.049 | 0 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Merlin Röhl | Titulaire | 73 | latéral droit | 0.000 | 0.000 | 0.000 | 0 | 0.120 | 0.080 | 0 | 2 | 2 | 0 | 0.108 | 4 | 3 | 0.606 | 0.527 | 3 | 4 | 75.0 | 1 | 0 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Tyler Dibling | Titulaire | 73 | ailier droit | 0.040 | 0.040 | 0.000 | 0 | 0.280 | 0.000 | 0 | 1 | 2 | 0 | 0.312 | 3 | 6 | 0.566 | 0.527 | 3 | 1 | 40.0 | 2 | 1 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Thierno Barry | Titulaire | 90 | avant-centre | 0.920 | 0.920 | 1.260 | 2 | 0.100 | 0.140 | 1 | 1 | 4 | 2 | 0.098 | 1 | 4 | 1.092 | 0.021 | 0 | 2 | 60.0 | 3 | 1 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Tyrique George | Titulaire | 89 | ailier gauche | 0.070 | 0.070 | 0.050 | 0 | 0.510 | 0.173 | 0 | 2 | 4 | 1 | 0.396 | 5 | 10 | 0.850 | 0.000 | 4 | 3 | 33.3 | 1 | 1 | 0 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Harrison Armstrong | Titulaire | 73 | milieu défensif | 0.040 | 0.040 | 0.280 | 0 | 0.010 | 0.000 | 0 | 0 | 0 | 0 | 0.091 | 5 | 2 | 0.448 | 0.407 | 4 | 5 | 0.0 | 0 | 0 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Bernd Leno | Titulaire | 90 | gardien | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.029 | 1 | 0 | 0.137 | 0.137 | 0 | 5 | 0.0 | 0 | 0 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Timothy Castagne | Titulaire | 77 | latéral droit | 0.090 | 0.090 | 0.170 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.066 | 7 | 0 | 0.183 | 0.091 | 0 | 5 | 50.0 | 1 | 1 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Kenny Tete | Banc | 13 | défenseur | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.009 | 1 | 0 | 0.000 | 0.000 | 1 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Sander Berge | Titulaire | 90 | milieu défensif | 0.060 | 0.060 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 0 | 0 | 0.126 | 7 | 2 | 0.151 | 0.095 | 4 | 10 | 50.0 | 0 | 0 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Alex Iwobi | Titulaire | 90 | ailier gauche | 0.000 | 0.000 | 0.000 | 0 | 0.180 | 0.222 | 0 | 4 | 7 | 1 | 0.352 | 12 | 1 | 0.576 | 0.256 | 0 | 3 | 0.0 | 0 | 0 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Antonee Robinson | Titulaire | 90 | latéral gauche | 0.000 | 0.000 | 0.000 | 0 | 0.080 | 0.000 | 0 | 0 | 1 | 0 | 0.266 | 12 | 0 | 0.336 | 0.336 | 2 | 4 | 0.0 | 0 | 2 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Ryan Sessegnon | Banc | 13 | défenseur | 0.030 | 0.030 | 0.040 | 0 | 0.000 | 0.000 | 0 | 0 | 1 | 0 | 0.035 | 0 | 1 | 0.035 | 0.000 | 2 | 2 | 0.0 | 0 | 0 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Calvin Bassey | Titulaire | 90 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 1 | 0 | 0.158 | 7 | 4 | 0.365 | 0.365 | 1 | 4 | 100.0 | 0 | 1 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | David Affengruber | Titulaire | 90 | défenseur central | 0.000 | 0.000 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 0 | 0 | 0.120 | 8 | 0 | 0.160 | 0.160 | 3 | 10 | 66.7 | 2 | 0 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Oscar Bobb | Titulaire | 77 | ailier droit | 0.090 | 0.090 | 0.110 | 0 | 0.040 | 0.000 | 0 | 0 | 2 | 0 | 0.204 | 7 | 9 | 0.263 | 0.091 | 2 | 2 | 0.0 | 1 | 0 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Rodrigo Muniz | Banc | 25 | attaquant | 0.150 | 0.150 | 0.870 | 1 | 0.000 | 0.000 | 0 | 0 | 3 | 0 | 0.001 | 0 | 0 | 0.313 | 0.127 | 0 | 1 | 25.0 | 2 | 4 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Shea Charles | Titulaire | 90 | milieu défensif | 0.000 | 0.000 | 0.000 | 0 | 0.050 | 0.025 | 0 | 1 | 4 | 1 | 0.129 | 1 | 2 | 0.394 | 0.369 | 1 | 5 | 100.0 | 0 | 1 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | César Palacios | Banc | 18 | attaquant | 0.040 | 0.040 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 1 | 0 | 0.017 | 0 | 2 | 0.137 | 0.092 | 0 | 2 | 0.0 | 1 | 0 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Gonzalo García | Titulaire | 65 | avant-centre | 0.080 | 0.080 | 0.000 | 0 | 0.010 | 0.055 | 0 | 1 | 1 | 0 | 0.019 | 1 | 0 | 0.238 | 0.036 | 1 | 1 | 0.0 | 2 | 2 | 0 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Joshua King | Titulaire | 72 | milieu offensif | 0.150 | 0.150 | 0.040 | 0 | 0.020 | 0.000 | 0 | 0 | 1 | 0 | 0.115 | 2 | 2 | 0.233 | 0.080 | 1 | 0 | 0.0 | 0 | 2 | 0 | 0 |
| 5795522 | 2026-11-21T12:30:00Z | Premier League | Fulham | Tom Cairney | Banc | 7 | milieu | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.004 | 0 | 0 | 0.000 | 0.000 | 0 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| 5795522 | 2026-11-21T12:30:00Z | Premier League | Fulham | Bernd Leno | Titulaire | 90 | gardien | 0.000 | 0.000 | 0.000 | 0 | 0.000 | 0.000 | 0 | 0 | 0 | 0 | 0.045 | 4 | 0 | 0.141 | 0.141 | 0 | 7 | 0.0 | 0 | 1 | 0 | 0 |
| 5795522 | 2026-11-21T12:30:00Z | Premier League | Fulham | Kenny Tete | Titulaire | 90 | latéral droit | 0.000 | 0.000 | 0.000 | 0 | 0.010 | 0.000 | 0 | 0 | 0 | 0 | 0.112 | 9 | 1 | 0.208 | 0.208 | 7 | 3 | 0.0 | 1 | 1 | 0 | 0 |
| 5795522 | 2026-11-21T12:30:00Z | Premier League | Fulham | Sander Berge | Titulaire | 90 | milieu central | 0.000 | 0.000 | 0.000 | 0 | 0.050 | 0.074 | 0 | 1 | 3 | 0 | 0.238 | 6 | 3 | 0.602 | 0.528 | 3 | 9 | 33.3 | 0 | 0 | 0 | 0 |
## 3. Onglet `Gardiens_Par_Match`
| match_id | date_utc | equipe | gardien | minutes | PSxG_plus_minus | crosses_stopped_% | OPA |
| ---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| 5795496 | 2026-10-31T20:00:00Z | Fulham | Bernd Leno | 90 | -0.380 | 0.0 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Everton | Jordan Pickford | 90 | 0.200 | 12.5 | 2 |
| 5795508 | 2026-11-06T20:00:00Z | Everton | Jordan Pickford | 90 | -0.260 | 15.4 | 1 |
| 5795509 | 2026-11-07T15:00:00Z | Fulham | Bernd Leno | 90 | 0.450 | 0.0 | 0 |
| 5795522 | 2026-11-21T12:30:00Z | Fulham | Bernd Leno | 90 | -0.540 | 5.9 | 0 |
| 5795517 | 2026-11-23T20:00:00Z | Everton | Jordan Pickford | 90 | -1.620 | 3.2 | 3 |
| 5795528 | 2026-11-29T12:00:00Z | Everton | Jordan Pickford | 90 | -0.750 | 6.7 | 1 |
| 5795529 | 2026-11-29T14:05:00Z | Fulham | Bernd Leno | 90 | 0.910 | 0.0 | 1 |
| 5795536 | 2026-12-02T20:15:00Z | Everton | Jordan Pickford | 90 | -0.520 | 22.7 | 2 |
| 5795544 | 2026-12-03T20:00:00Z | Fulham | Bernd Leno | 90 | -0.820 | 5.9 | 3 |
## 4. Onglet `Couloirs_Match`
| match_id | date_utc | competition | equipe | adversaire | couloir | pct_attaques | xT_genere | xT_concede | passes_progressives | centres |
| ---: | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Aston Villa | Gauche | 37.0 | 0.792 | 0.643 | 28 | 10 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Aston Villa | Axe | 22.0 | 0.349 | 0.319 | 5 | 0 |
| 5795496 | 2026-10-31T20:00:00Z | Premier League | Fulham | Aston Villa | Droite | 41.0 | 0.910 | 0.846 | 18 | 2 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Newcastle United | Gauche | 40.0 | 1.092 | 1.092 | 25 | 7 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Newcastle United | Axe | 24.0 | 0.550 | 0.479 | 16 | 0 |
| 5795503 | 2026-11-02T20:00:00Z | Premier League | Everton | Newcastle United | Droite | 36.0 | 0.820 | 0.451 | 18 | 11 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Coventry City | Gauche | 45.0 | 1.532 | 0.567 | 33 | 13 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Coventry City | Axe | 25.0 | 0.375 | 0.263 | 12 | 0 |
| 5795508 | 2026-11-06T20:00:00Z | Premier League | Everton | Coventry City | Droite | 30.0 | 0.517 | 0.838 | 13 | 6 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Newcastle United | Gauche | 33.0 | 0.749 | 0.321 | 27 | 5 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Newcastle United | Axe | 28.0 | 0.307 | 0.382 | 13 | 0 |
| 5795509 | 2026-11-07T15:00:00Z | Premier League | Fulham | Newcastle United | Droite | 39.0 | 0.591 | 0.601 | 26 | 6 |
| 5795522 | 2026-11-21T12:30:00Z | Premier League | Fulham | Manchester City | Gauche | 31.0 | 0.248 | 0.823 | 9 | 2 |
| 5795522 | 2026-11-21T12:30:00Z | Premier League | Fulham | Manchester City | Axe | 21.0 | 0.251 | 0.666 | 9 | 0 |
| 5795522 | 2026-11-21T12:30:00Z | Premier League | Fulham | Manchester City | Droite | 48.0 | 0.856 | 0.970 | 26 | 6 |
| 5795517 | 2026-11-23T20:00:00Z | Premier League | Everton | Brentford | Gauche | 31.0 | 0.383 | 1.800 | 12 | 5 |
| 5795517 | 2026-11-23T20:00:00Z | Premier League | Everton | Brentford | Axe | 26.0 | 0.138 | 1.090 | 11 | 0 |
| 5795517 | 2026-11-23T20:00:00Z | Premier League | Everton | Brentford | Droite | 43.0 | 0.133 | 0.958 | 9 | 1 |
| 5795528 | 2026-11-29T12:00:00Z | Premier League | Everton | Liverpool | Gauche | 37.0 | 0.651 | 0.745 | 24 | 5 |
| 5795528 | 2026-11-29T12:00:00Z | Premier League | Everton | Liverpool | Axe | 24.0 | 0.346 | 0.869 | 19 | 0 |
| 5795528 | 2026-11-29T12:00:00Z | Premier League | Everton | Liverpool | Droite | 39.0 | 0.505 | 0.833 | 16 | 8 |
| 5795529 | 2026-11-29T14:05:00Z | Premier League | Fulham | AFC Bournemouth | Gauche | 39.0 | 0.658 | 0.433 | 30 | 11 |
| 5795529 | 2026-11-29T14:05:00Z | Premier League | Fulham | AFC Bournemouth | Axe | 21.0 | 0.367 | 0.657 | 20 | 0 |
| 5795529 | 2026-11-29T14:05:00Z | Premier League | Fulham | AFC Bournemouth | Droite | 40.0 | 0.510 | 0.586 | 23 | 7 |
| 5795536 | 2026-12-02T20:15:00Z | Premier League | Everton | Aston Villa | Gauche | 54.0 | 1.217 | 0.772 | 23 | 12 |
| 5795536 | 2026-12-02T20:15:00Z | Premier League | Everton | Aston Villa | Axe | 18.0 | 0.304 | 0.417 | 10 | 0 |
| 5795536 | 2026-12-02T20:15:00Z | Premier League | Everton | Aston Villa | Droite | 28.0 | 0.418 | 0.643 | 10 | 6 |
| 5795544 | 2026-12-03T20:00:00Z | Premier League | Fulham | Tottenham Hotspur | Gauche | 41.0 | 0.800 | 0.449 | 34 | 5 |
| 5795544 | 2026-12-03T20:00:00Z | Premier League | Fulham | Tottenham Hotspur | Axe | 30.0 | 0.344 | 0.458 | 12 | 0 |
| 5795544 | 2026-12-03T20:00:00Z | Premier League | Fulham | Tottenham Hotspur | Droite | 29.0 | 0.324 | 0.622 | 21 | 5 |
## 5. Onglet `Impact_Absences`
| competition | equipe | joueur_cible | condition | nb_matchs | points/match | npxG | xGA | xT_Gauche | xT_Axe | xT_Droite | SCA | Field_Tilt_% | PPDA |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Premier League | Fulham | Antonee Robinson | Avec (Titulaire) | 3 | 1.00 | 1.26 | 1.15 | 0.780 | 0.333 | 0.608 | 21.0 | 48.7 | 4.50 |
| Premier League | Fulham | Antonee Robinson | Sans (Absent ou Banc) | 2 | 0.50 | 0.78 | 1.86 | 0.453 | 0.309 | 0.683 | 12.5 | 47.0 | 5.85 |
| Premier League | Fulham | Gonzalo García | Avec (Titulaire) | 3 | 0.67 | 1.25 | 1.61 | 0.733 | 0.341 | 0.670 | 21.0 | 52.9 | 4.96 |
| Premier League | Fulham | Gonzalo García | Sans (Absent ou Banc) | 2 | 1.00 | 0.79 | 1.18 | 0.524 | 0.297 | 0.590 | 12.5 | 40.8 | 5.16 |
| Premier League | Fulham | Kenny Tete | Avec (Titulaire) | 3 | 0.67 | 0.80 | 1.40 | 0.569 | 0.321 | 0.563 | 13.7 | 43.6 | 5.69 |
| Premier League | Fulham | Kenny Tete | Sans (Absent ou Banc) | 2 | 1.00 | 1.47 | 1.48 | 0.770 | 0.328 | 0.750 | 23.5 | 54.7 | 4.07 |
| Premier League | Fulham | Oscar Bobb | Avec (Titulaire) | 3 | 1.00 | 1.23 | 1.61 | 0.596 | 0.302 | 0.786 | 18.7 | 51.4 | 4.36 |
| Premier League | Fulham | Oscar Bobb | Sans (Absent ou Banc) | 2 | 0.50 | 0.83 | 1.17 | 0.729 | 0.355 | 0.417 | 16.0 | 43.0 | 6.06 |
| Premier League | Fulham | Rodrigo Muniz | Avec (Titulaire) | 3 | 0.67 | 0.80 | 1.40 | 0.569 | 0.321 | 0.563 | 13.7 | 43.6 | 5.69 |
| Premier League | Fulham | Rodrigo Muniz | Sans (Absent ou Banc) | 2 | 1.00 | 1.47 | 1.48 | 0.770 | 0.328 | 0.750 | 23.5 | 54.7 | 4.07 |
| Premier League | Fulham | Ryan Sessegnon | Avec (Titulaire) | 3 | 0.67 | 0.80 | 1.40 | 0.569 | 0.321 | 0.563 | 13.7 | 43.6 | 5.69 |
| Premier League | Fulham | Ryan Sessegnon | Sans (Absent ou Banc) | 2 | 1.00 | 1.47 | 1.48 | 0.770 | 0.328 | 0.750 | 23.5 | 54.7 | 4.07 |
| Premier League | Everton | Jake O'Brien | Avec (Titulaire) | 4 | 1.00 | 1.33 | 1.78 | 0.836 | 0.335 | 0.469 | 23.5 | 37.2 | 8.31 |
| Premier League | Everton | Jake O'Brien | Sans (Absent ou Banc) | 1 | 3.00 | 1.43 | 1.21 | 1.532 | 0.375 | 0.517 | 28.0 | 43.4 | 5.20 |
| Premier League | Everton | Merlin Röhl | Avec (Titulaire) | 4 | 1.50 | 1.51 | 1.68 | 1.056 | 0.342 | 0.472 | 23.8 | 40.0 | 7.71 |
| Premier League | Everton | Merlin Röhl | Sans (Absent ou Banc) | 1 | 1.00 | 0.71 | 1.59 | 0.651 | 0.346 | 0.505 | 27.0 | 32.4 | 7.60 |
| Premier League | Everton | Harrison Armstrong | Avec (Titulaire) | 3 | 2.00 | 1.33 | 1.69 | 1.002 | 0.354 | 0.490 | 22.7 | 38.9 | 8.25 |
| Premier League | Everton | Harrison Armstrong | Sans (Absent ou Banc) | 2 | 0.50 | 1.39 | 1.62 | 0.934 | 0.325 | 0.462 | 27.0 | 37.8 | 6.84 |
| Premier League | Everton | James Tarkowski | Avec (Titulaire) | 3 | 2.00 | 1.33 | 1.69 | 1.002 | 0.354 | 0.490 | 22.7 | 38.9 | 8.25 |
| Premier League | Everton | James Tarkowski | Sans (Absent ou Banc) | 2 | 0.50 | 1.39 | 1.62 | 0.934 | 0.325 | 0.462 | 27.0 | 37.8 | 6.84 |
| Premier League | Everton | Tyrique George | Avec (Titulaire) | 3 | 2.00 | 1.33 | 1.69 | 1.002 | 0.354 | 0.490 | 22.7 | 38.9 | 8.25 |
| Premier League | Everton | Tyrique George | Sans (Absent ou Banc) | 2 | 0.50 | 1.39 | 1.62 | 0.934 | 0.325 | 0.462 | 27.0 | 37.8 | 6.84 |
| Premier League | Everton | Hayden Hackney | Avec (Titulaire) | 2 | 0.50 | 1.39 | 1.62 | 0.934 | 0.325 | 0.462 | 27.0 | 37.8 | 6.84 |
| Premier League | Everton | Hayden Hackney | Sans (Absent ou Banc) | 3 | 2.00 | 1.33 | 1.69 | 1.002 | 0.354 | 0.490 | 22.7 | 38.9 | 8.25 |
