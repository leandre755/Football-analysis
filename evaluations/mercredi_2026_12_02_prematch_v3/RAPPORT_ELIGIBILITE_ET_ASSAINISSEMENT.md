# Rapport d'Éligibilité et d'Assainissement Pré-Match — Mercredi 02/12/2026

> **Statut** : Scellé avant `H-1` · Double-Aveugle intégral (`0` cote, `0` conseil de pari, `match_date < kickoff_utc`)

## 1. Périmètre officiel retenu (`methode/09_registre_ligues_eligibles.md`)

- **`17` matchs de championnats `100 %` éligibles** (tous au-dessus du seuil minimal `>= 6` matchs disputés au total et `>= 3` sur le terrain du jour dans la même compétition) :
  - **`Premier League` (`8` matchs, `12` joués / `6` sur le lieu)** : `#01 Chelsea vs Crystal Palace` (`19:30 UTC`), `#02 Hull City vs Nottingham Forest` (`19:30 UTC`), `#03 Liverpool vs Sunderland` (`19:30 UTC`), `#04 Manchester City vs Leeds United` (`19:30 UTC`), `#05 AFC Bournemouth vs Brighton & Hove Albion` (`20:15 UTC`), `#06 Aston Villa vs Everton` (`20:15 UTC`), `#07 Brentford vs Arsenal` (`20:15 UTC`), `#08 Newcastle United vs Manchester United` (`20:15 UTC`).
  - **`LaLiga` (`2` matchs, `14` joués / `7–8` sur le lieu)** : `#09 Real Sociedad vs Real Madrid` (`18:00 UTC`), `#10 Barcelona vs Atlético Madrid` (`20:30 UTC`).
  - **`Premiership` Écosse (`6` matchs, `14–15` joués / `7` sur le lieu)** : `#11 Dundee FC vs Celtic`, `#12 Falkirk vs Motherwell`, `#13 Heart of Midlothian vs Aberdeen`, `#14 Kilmarnock vs Hibernian`, `#15 Rangers vs Dundee United`, `#16 St. Johnstone vs St. Mirren` (`19:45 UTC`).
  - **`Primera A` Colombie (`1` match, `24–25` joués / `12–13` sur le lieu)** : `#17 Once Caldas vs Independiente Medellín` (`23:20 UTC`).
- **`6` matchs de coupes nationales expérimentales isolés** (`coupes_experimentales/C01..C06`, Section 1.D, `Pistes 26–28`, **strictement hors sélection**) :
  - `DFB-Pokal` (`4` matchs) : `C01 Bayer Leverkusen vs RB Leipzig` (`17:00 UTC`), `C02 Kaiserslautern vs Freiburg` (`17:00 UTC`), `C04 Bochum vs Augsburg` (`19:45 UTC`), `C05 Eintracht Frankfurt vs Borussia Dortmund` (`19:45 UTC`).
  - `DBU Pokalen` (`1` match) : `C03 FC København vs FC Midtjylland` (`18:30 UTC`).
  - `Coppa Italia` (`1` match) : `C06 Como vs Cremonese` (`20:00 UTC`).

## 2. Anomalies préexistantes détectées et réparées (`0` résidu)

1. **Redirection de fragments d'URL FotMob SSR (`87 / 287` matchs historiques corrompus en cache, soit `30,3 %`)** :
   - *Cause racine* : l'appel de `/matches/<slug>#<matchId>` ne transmet pas `#<matchId>` au serveur HTTP ; dès que deux clubs partagent un slug (match retour à venir en `LaLiga` / `Premier League`, quadruple confrontation en `Premiership` écossaise, cuadrangulares en `Primera A`), FotMob SSR renvoyait la rencontre future non jouée (`finished: False`, `0 - 0`).
   - *Correction appliquée et vérifiée* : re-téléchargement intégral des `87` fichiers via l'URL canonique `https://www.fotmob.com/match/<matchId>`, purge récursive de toute clé liée aux cotes/paris, contrôle `general.matchId == <id>` et `finished == True` (`0 / 287` écart résiduel), puis régénération complète des `85` planches `v7` dans `planches/`, des `17` lots `players_to_watch` (`85` PNG + `85` MD) et des `17` packs tactiques à `22` métriques (`data_prematch/bundles/*.{xlsx,md}`) avec cloisonnement strict `Ligne 3`.
2. **Flux `xgstat` incomplet sur la `LaLiga` (`#09`, `#10`)** :
   - *Cause racine* : contribution attendue à `0,0` et buts des `5` derniers matchs à `0` sur les fiches joueurs `xgstat` de Liga.
   - *Correction appliquée et vérifiée* : régénération des fiches `players_to_watch` de `#09` et `#10` directement depuis FotMob (`/match/<id>`, `< kickoff_utc`).
