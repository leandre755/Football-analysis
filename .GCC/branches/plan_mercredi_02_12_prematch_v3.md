# Execution Plan: Campagne d'analyse pré-match v3 du Mercredi 02/12/2026

## 📋 Target Invariant & Pre-requisites
- **Target Invariant**: Étanchéité totale Double-Aveugle (`0` cote, `0` conseil de pari, `match_date < kickoff_utc`), cloisonnement strict par compétition (`Ligne 3`), format canonique non compressé (`methode/03_synthese_et_rendu.md`), séparation stricte entre les `17` matchs de championnats éligibles et les `6` matchs de coupes nationales expérimentales (`Pistes 26–28`, hors coupon), mise à jour des `4` sous-dossiers `acteurs/`, relecture indépendante `Verrou 3` sur un modèle différent de l'auteur (`Model="pro"` vs `Gemini 4 Carbon (Medium)`), et gel intégral de `/NERURAL-BET` ainsi que de `src/football_analysis/collectors/sport/match_stats_bundle/`.
- **Pre-requisites**: Données assainies et `85` planches PNG `v7` du `Run 55` disponibles dans `evaluations/mercredi_2026_12_02_prematch_v3/` ; lecture préalable complète exécutée sur `methode/01`–`04`, `07`–`09`, `acteurs/README.md` et les fiches `acteurs/` existantes.

## 🛠️ Step-by-Step Sequence

### Step 1: Extraction complète `players_to_watch` (`85` PNG + `85` MD), `match_stats_bundle` (`17` packs `.xlsx`/`.md`) et dossiers de preuves vérifiés (`17` championnats + `6` coupes)
- [ ] **Action**: Exécuter un script d'orchestration séquentiel (`GOOGLE_AGENT_SANDBOX=1`, zéro contournement anti-bot) générant `players_to_watch.py` (`--provider auto`), `football_match_stats_scraper.py` (`--mode upcoming --last-n 16 --before <kickoff_utc>`) et les dossiers JSON consolidés vérifiés sur le cache brut (`Ligne 3` stricte), ainsi que la collecte assainie `< kickoff_utc` des `6` coupes nationales expérimentales.
- [ ] **Verify**: Contrôler la présence des `85` PNG + `85` MD `players_to_watch`, des `17` packs `.xlsx`/`.md` `match_stats_bundle`, et `0` fuite de cotes.
- **Verification Proof**:
```text
[Pending execution]
```

### Step 2: Rédaction non compressée de la Vague 1 prioritaire (`#09`, `#10` LaLiga + `#01`–`#04` Premier League `19:30Z`)
- [ ] **Action**: Inspecter les planches visuelles et rédiger `09_real_sociedad_vs_real_madrid.md` (`18:00Z`), `10_barcelona_vs_atletico_madrid.md`, et `01` à `04` (`Premier League` `19:30Z`) selon le gabarit intégral `03_synthese_et_rendu.md`.
- [ ] **Verify**: Contrôle automatique de structure (`7` Lignes séparées, Pistes `1–32`, Audit `M-1..M-5` + Tactique + Phases de jeu, `Verrous 1–2` + Boussole `2` passes + `Notes A/B`, Synthèse `4` blocs, `TL;DR`, `0` acronyme banni, `0` cote, `100 %` liens valides).
- **Verification Proof**:
```text
[Pending execution]
```

### Step 3: Rédaction non compressée de la Vague 2 (`#05`–`#08` Premier League `20:15Z`, `#11`–`#16` Premiership Écosse `19:45Z`, `#17` Primera A `23:20Z`) + `SYNTHESE_PREMATCH_17_MATCHS_MERCREDI_02_12_V3.md`
- [ ] **Action**: Inspecter les planches visuelles et rédiger les fiches `05` à `08` et `11` à `17`, ainsi que la synthèse comparative globale des `17` matchs de championnats avec contrôle anti-lissage et signature modèle/harnais.
- [ ] **Verify**: Contrôle automatique complet sur les `17` fiches + synthèse.
- **Verification Proof**:
```text
[Pending execution]
```

### Step 4: Rédaction séparée du volet expérimental des `6` coupes nationales (`coupes_experimentales/C01..C06` + synthèse dédiée, strictement hors coupon)
- [ ] **Action**: Générer les visuels/données pré-match `< kickoff_utc` des `6` matchs de coupes nationales (`DFB-Pokal` `4`, `Coppa Italia` `1`, `DBU Pokalen` `1`, priorité `17:00Z` pour `C01`/`C02`) et rédiger les `6` fiches expérimentales appliquant `Pistes 26–28` hors coupon.
- [ ] **Verify**: Contrôle automatique de séparation, d'absence de cotes/acronymes et d'horodatage `< kickoff_utc`.
- **Verification Proof**:
```text
[Pending execution]
```

### Step 5: Capitalisation complète dans `acteurs/{equipes,joueurs,entraineurs,arbitres}/`
- [ ] **Action**: Mettre à jour et créer les fiches datées et sourcées dans les `4` sous-dossiers `acteurs/` (postes exacts `ailier` vs `latéral`, gardiens `Ligne 5` & `Piste 31`, finisseurs `Piste 21b`, lanceurs `Piste 30`, couloirs `Piste 32`, profils comportementaux `Piste 25`, arbitres `Piste 8` / `21a`).
- [ ] **Verify**: Contrôle `0` cote, présence des mises à jour dans chacun des `4` sous-dossiers et respect du modèle `acteurs/README.md`.
- **Verification Proof**:
```text
[Pending execution]
```

### Step 6: Revue indépendante `Verrou 3` sur modèle distinct (`Model="pro"`) et clôture GCC (`Protocoles D & E`)
- [ ] **Action**: Lancer les sous-agents indépendants de revue `Verrou 3` (`Model="pro"`, `100 %` consistance analytique et exactitude `1-pour-1` face aux oracles bruts), corriger `100 %` des écarts détectés jusqu'à `APPROVE` unanime (`0` défaut), puis journaliser dans `.GCC/branches/test.md`, `.GCC/main.md` et `.GCC/resume.md`.
- [ ] **Verify**: `0` défaut ouvert en passe finale `Verrou 3` + script d'intégrité globale `ALL_CHECKS_PASSED`.
- **Verification Proof**:
```text
[Pending execution]
```

## ⚠️ Mitigations & Edge Cases
- **Risk**: Coups d'envoi précoces à `17:00 UTC` (`DFB-Pokal` `C01`/`C02`) et `18:00 UTC` (`LaLiga` `#09 Real Sociedad vs Real Madrid`).
- **Mitigation**: Priorisation chronologique stricte de `#09` et `C01`/`C02` afin de sceller toutes les fiches avant `16:45 UTC`.
- **Risk**: Pollution inter-compétitions dans l'onglet `Matchs_Equipe` de `match_stats_bundle` lorsqu'une rencontre d'`EFL Cup` partage une fenêtre récente.
- **Mitigation**: Filtrage explicite sur `competition == <ligue du jour>` lors de l'extraction des dossiers de vérité terrain (`Ligne 3`), sans jamais modifier le code protégé de `match_stats_bundle/`.
- **Risk**: Surcharge matérielle (`i7-6600U`, `15,9 Go` RAM).
- **Mitigation**: Collecte réseau séquentielle légère (`urllib` / `Fetcher` HTTP pur sans navigateur lourd) et concurrence plafonnée à `2–3` sous-agents maximum par vague.
