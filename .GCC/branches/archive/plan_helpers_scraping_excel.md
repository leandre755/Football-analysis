# Execution Plan: Helpers de scraping et export Excel (`scrapling` + `openpyxl`)

## 📋 Target Invariant & Pre-requisites
- **Target Invariant**:
  - Travailler exclusivement dans `c:\Users\OmniM\Code\Football-analysis` sans lire ni modifier `c:\Users\OmniM\Code\NERURAL-BET`, `AGENTS.md`, `.GCC/PROTOCOL.md`, `dossier-maitre-prediction-football.md` ni `methode/*.md`.
  - Respecter le cloisonnement physique Double Aveugle : `collectors/sport/` et `collectors/core/` n'importent jamais `collectors/market/`, tout texte presse est purgé des cotes via `odds_sanitizer`, et `odds_1xbet.py` écrit un classeur `.xlsx` séparé.
  - Zéro contournement anti-bot ou paywall (`StealthyFetcher`, `solve_cloudflare`, proxy) : détection honnête des blocages (`BLOCKED_ANTI_BOT`, `MAINTENANCE_UPSTREAM`) + mode repli `--local-file`.
  - Toute donnée manquante reste `null` (`None`, cellule Excel vide) avec provenance explicite sur `00_Metadonnees`.
- **Pre-requisites**:
  - Environnement `.venv` Python `3.12` (`uv`) avec `scrapling[fetchers]==0.5.1`, `openpyxl==3.1.5`, `pytest==9.2.0`, `ruff==0.17.6` et package `football-analysis` installé en mode éditable (`-e .`).

## 🛠️ Step-by-Step Sequence

### Step 1: Configuration GCC, `pyproject.toml` et environnement Python 3.12
- [x] **Action**: Créer `.gitignore`, `pyproject.toml`, `.venv` (Python 3.12) et installer `scrapling[fetchers]`, `openpyxl`, `pytest`, `ruff` et `-e .`.
- [x] **Verify**: `.venv\Scripts\python.exe -c "import scrapling, openpyxl, pytest, ruff; print('ENV_OK')"`
- **Verification Proof**:
```text
Using CPython 3.12.15 interpreter at: C:\Users\OmniM\AppData\Roaming\uv\python\cpython-3.12-windows-x86_64-none\python.exe
Installed scrapling==0.5.1, openpyxl==3.1.5, pytest==9.2.0, ruff==0.17.6, football-analysis==0.1.0 (-e .)
ENV_OK 0.5.1 3.1.5
```

### Step 2: Infrastructure Core (`src/football_analysis/collectors/core/`)
- [x] **Action**: Implémenter `models.py`, `http_client.py`, `odds_sanitizer.py`, `excel_writer.py`.
- [x] **Verify**: Tests unitaires isolation AST, sanitisation cotes (décimales, fractionnelles, américaines), détection blocage/maintenance et préservation `None`.
- **Verification Proof**:
```text
tests/unit/test_core_and_isolation.py (4/4 PASSED) + tests/unit/test_audit_regressions.py (7/7 PASSED)
Zero market imports across 17 files in core/ and sport/; null_cells_count=2 verified via openpyxl.
```

### Step 3: Helpers sportifs, presse et environnement (`src/football_analysis/collectors/sport/`)
- [x] **Action**: Implémenter `statsbomb.py`, `statsbomb_metrics.py`, `whoscored.py`, `transfermarkt.py`, `understat.py`, `understat_parser.py`, `fbref.py`, `the_athletic.py`, `local_press_registry.py`, `local_press.py`, `geo_resolver.py`, `club_environment.py`.
- [x] **Verify**: Exécution E2E sur noms d'équipes/joueurs réels et repli `--local-file` avec inspection `xlsx_read.py`.
- **Verification Proof**:
```text
tests/integration/test_live_helpers_e2e.py (4/4 PASSED) + tests/unit/test_parsers_and_market_math.py (5/5 PASSED)
Club_Stade_Altitude: Marseille=8m vs Madrid=714m; Atalanta -> Bergamo (hl=it); Transfermarkt OM 25 joueurs; StatsBomb Arsenal 2 matchs (3.81 xG); FBref & Understat détectent BLOCKED_ANTI_BOT / MAINTENANCE_UPSTREAM et parsent --local-file.
```

### Step 4: Helper marché isolé `1xBet` et CLI unifiée
- [x] **Action**: Implémenter `src/football_analysis/collectors/market/odds_1xbet.py`, `odds_1xbet_parser.py`, `odds_1xbet_math.py` et `src/football_analysis/collectors/cli.py`.
- [x] **Verify**: Calculs d'*overround* (`1X2`, `2-way`, `Handicap -0.5/+0.5`, `Double Chance` sans somme `1/DC`) et exécution CLI directe sans `PYTHONPATH`.
- **Verification Proof**:
```text
.\.venv\Scripts\python.exe -m football_analysis.collectors.cli odds-1xbet --match "Olympique de Marseille vs RC Lens" --date "2026-11-28" --local-file tests\fixtures\odds_1xbet_match_sample.json
1X2 net probs sum = 1.000000 (overround 1.056414); Double Chance overround = null; Handicap -0.5/+0.5 overround_paire = 1.053361 (0.513158 + 0.486842 = 1.000000).
```

### Step 5: Suite de tests, audit `antibug` / vérificateur indépendant et qualité statique
- [x] **Action**: Créer fixtures sous `tests/fixtures/`, tests unitaires + régressions + E2E, auditer via `antibug` (`102ba95b`) + vérificateur à froid (`6b9d3747`), corriger les `10` défauts trouvés et re-vérifier.
- [x] **Verify**: `.venv\Scripts\python.exe -m ruff check . ; .venv\Scripts\python.exe -m ruff format --check . ; .venv\Scripts\python.exe -m pytest -q`
- **Verification Proof**:
```text
All checks passed! (ruff check .)
45 files already formatted (ruff format --check .)
STRUCTURE_AUDIT_OK: 29 files in src/ & tests/, max 240 lines (< 250), 0 long functions (>100), 0 inline suppressions.
20 passed in 64.94s (0:01:04) (vérificateur indépendant 6b9d3747 sans PYTHONPATH)
```

### Step 6: Ajout de `fotmob.py` live et extraction texte complet/citations dans `local_press.py` (`fbref.py` et `the_athletic.py` intacts)
- [x] **Action**: Créer `fotmob.py`, `fotmob_parser.py`, `fotmob_player_parser.py`, `local_press_article.py`, `local_press_feeds.py`, mettre à jour `local_press.py` et `cli.py`, ajouter `3` fixtures et les tests unitaires/E2E associés, puis corriger les `7` défauts remontés par l'audit `antibug` (`6c2b6b9d`).
- [x] **Verify**: `.\.venv\Scripts\python.exe -m ruff format --check . ; .\.venv\Scripts\python.exe -m ruff check . ; .\.venv\Scripts\python.exe -m pytest -v` + contrôle CLI live (`Olympique de Marseille`, `Bukayo Saka`, `OM vs RC Lens`).
- **Verification Proof**:
```text
51 files already formatted
All checks passed! (ruff check .)
FILES: 35 MAX_LINES: 240 BAD_FILES: [] BAD_FUNCS: [] SUPPS: []
25 passed in 61.63s (0:01:01)
FOTMOB_OM_SHEETS: {'Stats_Equipe': 28, 'Top_Joueurs_Stats': 41, 'Effectif_FotMob': 21, 'Matchs_Recents': 13, 'Historique_Coach': 10}
FOTMOB_SAKA_SHEETS: {'Profil_et_Blessure': 17, 'Stats_Saison': 60, 'Matchs_Recents_Joueur': 15}
LP_MIRROR: {'home_articles': 3, 'home_full_text_count': 3, 'away_articles': 3, 'away_full_text_count': 2} (Le Parisien marqué PAYWALL_OR_BLOCKED sur 403, Le Phocéen 629 mots, Ouest-France 712/713 mots, RMC Sport 687 mots)
LEFTOVER_XLSX: []
```

## ⚠️ Mitigations & Edge Cases
- **Risk**: `FBref` (HTTP 403 Cloudflare) et `Understat` (HTTP 200 maintenance serveur) ne livrent pas leurs pages publiques en ligne.
  - **Mitigation**: Détection explicite `BLOCKED_ANTI_BOT` / `MAINTENANCE_UPSTREAM` sans fabrication de `0`, et support complet `--local-file`.
- **Risk**: Homonymes de stades ou de villes (`Atalanta` vs `Atlanta`, `Stade Vélodrome` Marseille vs Kinshasa) et *rate-limit* HTTP `403` ponctuel sur `WhoScored`.
  - **Mitigation**: Résolution en chaîne Wikipédia (`prop=coordinates`) + Nominatim inversé (`Accept-Language: en`), relance polie sur HTTP `502`/`504`, et statut `BLOCKED_ANTI_BOT` propre sur `WhoScored`.
