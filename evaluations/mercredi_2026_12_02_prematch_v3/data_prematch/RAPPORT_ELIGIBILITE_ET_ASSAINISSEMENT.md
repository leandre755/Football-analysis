# Rapport d'éligibilité et d'assainissement — Mercredi `02/12/2026`

## 1. Périmètre retenu (`17` matchs de championnats + `6` coupes nationales expérimentales)

### A. Championnats `100 %` éligibles (`17` matchs — seuil `>= 6` matchs totaux, `>= 3` sur le terrain du jour vérifié)

| # | Compétition | Affiche | Coup d'envoi (UTC) | Historique Dom / Ext |
|---:|---|---|---|---:|
| `01` | `Premier League` | `Chelsea vs Crystal Palace` | `2026-12-02T19:30:00Z` | `12` (`6` dom) / `12` (`6` ext) |
| `02` | `Premier League` | `Hull City vs Nottingham Forest` | `2026-12-02T19:30:00Z` | `12` (`6` dom) / `12` (`6` ext) |
| `03` | `Premier League` | `Liverpool vs Sunderland` | `2026-12-02T19:30:00Z` | `12` (`6` dom) / `12` (`6` ext) |
| `04` | `Premier League` | `Manchester City vs Leeds United` | `2026-12-02T19:30:00Z` | `12` (`6` dom) / `12` (`6` ext) |
| `05` | `Premier League` | `AFC Bournemouth vs Brighton & Hove Albion` | `2026-12-02T20:15:00Z` | `12` (`6` dom) / `12` (`6` ext) |
| `06` | `Premier League` | `Aston Villa vs Everton` | `2026-12-02T20:15:00Z` | `12` (`6` dom) / `12` (`6` ext) |
| `07` | `Premier League` | `Brentford vs Arsenal` | `2026-12-02T20:15:00Z` | `12` (`6` dom) / `12` (`6` ext) |
| `08` | `Premier League` | `Newcastle United vs Manchester United` | `2026-12-02T20:15:00Z` | `12` (`6` dom) / `12` (`6` ext) |
| `09` | `LaLiga` | `Real Sociedad vs Real Madrid` | `2026-12-02T18:00:00Z` | `14` (`7` dom) / `14` (`7` ext) |
| `10` | `LaLiga` | `Barcelona vs Atlético Madrid` | `2026-12-02T20:30:00Z` | `14` (`7` dom) / `14` (`7` ext) |
| `11` | `Premiership` (Écosse) | `Dundee FC vs Celtic` | `2026-12-02T19:45:00Z` | `>= 6` / `>= 3` |
| `12` | `Premiership` (Écosse) | `Falkirk vs Motherwell` | `2026-12-02T19:45:00Z` | `>= 6` / `>= 3` |
| `13` | `Premiership` (Écosse) | `Heart of Midlothian vs Aberdeen` | `2026-12-02T19:45:00Z` | `>= 6` / `>= 3` |
| `14` | `Premiership` (Écosse) | `Kilmarnock vs Hibernian` | `2026-12-02T19:45:00Z` | `>= 6` / `>= 3` |
| `15` | `Premiership` (Écosse) | `Rangers vs Dundee United` | `2026-12-02T19:45:00Z` | `>= 6` / `>= 3` |
| `16` | `Premiership` (Écosse) | `St. Johnstone vs St. Mirren` | `2026-12-02T19:45:00Z` | `>= 6` / `>= 3` |
| `17` | `Primera A` (Colombie) | `Once Caldas vs Independiente Medellín` | `2026-12-02T23:20:00Z` | `>= 6` / `>= 3` |

### B. Coupes nationales éligibles à titre expérimental (`6` matchs — Section 1.D, `Pistes 26–28`, hors coupon)
- `DFB-Pokal` (`4` matchs) : `Bayer Leverkusen vs RB Leipzig` (`17:00Z`), `Kaiserslautern vs Freiburg` (`17:00Z`), `Bochum vs Augsburg` (`19:45Z`), `Eintracht Frankfurt vs Borussia Dortmund` (`19:45Z`).
- `Coppa Italia` (`1` match) : `Como vs Cremonese` (`20:00Z`).
- `DBU Pokalen` (`1` match à venir) : `FC København vs FC Midtjylland` (`18:30Z`).

### C. Matchs écartés lors de l'assainissement
- **Déjà démarrés ou terminés avant `13:06 UTC`** : `América de Cali vs Millonarios` (`01:30Z`, terminé) et `Brabrand vs AGF` (`12:30Z`, en cours).
- **Compétitions exclues (`09_registre_ligues_eligibles.md` Section 2)** : `KNVB Cup` (`3` matchs), `AFC Champions League`, championnats du Chili, Paraguay, Bolivie et Amérique centrale.
- **`Copa del Rey` `2e` tour (`12` matchs)** : isolé car plusieurs clubs amateurs/régionaux (`Portugalete`, `Sant Andreu`, `Arosa SC`, `Sestao`, `Rayo Majadahonda`) ne disposent pas d'historique de championnat à `8/8` capteurs.

## 2. Contrôles d'assainissement exécutés (`0` défaut)
- **Double-Aveugle** : suppression récursive de toute clé liée aux cotes/paris dans `cache/` (`46` équipes, `287` matchs historiques) et passage de `sanitize_sport_text` sur `100 %` des synthèses et de la presse locale (`17` classeurs `.xlsx`, `0` fuite résiduelle).
- **Mur temporel & `Ligne 3`** : chaque match historique respecte strictement `match_dt < kickoff_utc` dans la même compétition.
- **Météo, trajets, boussole & visuels** : `mercredi_prematch_summary.json`, `mercredi_extra_summary.json` (météo horaire Open-Meteo au coup d'envoi, distances, boussole en `2` passes avec `FirstHalfProfile` et `HalftimeStateFeedback`), `press_summary.json`, ainsi que **`85` planches PNG** (`51` planches `prematch_visuals` + `34` courbes de pression).

## 3. Commande prête pour le mainteneur (`match_stats_bundle` — `10` matchs Big-5)

Si tu souhaites enrichir les `10` matchs de `Premier League` (`8`) et `LaLiga` (`2`) avec le pack tactique `22` indicateurs en `5` onglets (`match_stats_bundle`), voici les commandes prêtes à lancer localement :

```powershell
# Exemple pour Chelsea vs Crystal Palace (adapter équipe/date/compétition pour chaque affiche)
.venv\Scripts\python.exe src\football_analysis\collectors\sport\match_stats_bundle\football_match_stats_scraper.py --home "Chelsea" --away "Crystal Palace" --competition "Premier League" --before "2026-12-02T19:30:00Z" --out "evaluations\mercredi_2026_12_02_prematch_v3\data_prematch\bundle_01_chelsea_crystal_palace.xlsx"
```

*[Gemini 4 Hydrogen (Medium) — Antigravity]*
