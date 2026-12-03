# Execution Plan: Méthode Causale par Check-list Active et Reverse-Analyse

## 📋 Target Invariant & Pre-requisites
- **Target Invariant**:
  - La méthode repose sur une **Check-list Active** de **Principes causaux** prouvés ([`methode/02_checklist_active.md`](../../methode/02_checklist_active.md)), mesurés ligne par ligne de façon autonome avec un **poids logique qualitatif**, complétée en direct par les **Pistes à l'essai** ([`methode/04_pistes_a_prouver.md`](../../methode/04_pistes_a_prouver.md)) appliquées et tracées explicitement lorsqu'elles s'allument sur un match (mise à jour du `2026-11-26`).
  - **Visée d'exactitude et gouvernance des pistes (`2026-11-26`)** : chaque fiche à venir annonce le score et l'issue probables à la `1re mi-temps` comme au `score final` ([`methode/03_synthese_et_rendu.md`](../../methode/03_synthese_et_rendu.md)) ; la reverse-analyse ([`methode/05_protocole_reverse_analyse.md`](../../methode/05_protocole_reverse_analyse.md)) examine aussi bien *pourquoi un score exact a réussi sans échouer* que *pourquoi un écart même d'un seul but s'est produit et comment l'anticiper*. L'agent crée et promeut de façon autonome toute piste réunissant la **double preuve** (`comment/pourquoi + contre-exemples` + `5` à `10` matchs variés `< coup d'envoi`), mais demande obligatoirement l'accord du mainteneur avant de retirer une piste inutile ou nuisible.
  - **Double-Aveugle strict** (`0` cote courante dans l'analyse sportive), champs manquants conservés à `null`, et rendu final en français fluide ([`methode/03_synthese_et_rendu.md`](../../methode/03_synthese_et_rendu.md)).
  - Le dépôt `/NERURAL-BET` reste gelé tant que la méthode n'est pas validée de bout en bout sur matchs réels ici dans `/Football-analysis`.
- **Pre-requisites**:
  - Socle documentaire `README.md` + `methode/01`–`05` + `AGENTS.md` synchronisés.
  - Utilitaires de collecte `.xlsx` (`src/football_analysis/collectors/`) propres et isolés en Double-Aveugle (`tests/unit/`).

## 🛠️ Step-by-Step Sequence

### Step 1: Réorganisation propre autour de la Check-list Active (`4` Principes causaux v1.1)
- [x] **Action**: Archiver `dossier-maitre-prediction-football.md`, l'ancien `methode/` (`methode_entonnoir_v1_2/`), `evaluations/moteur_1_v1_2/` et `MatchIndexEngine` dans `archives/` ; supprimer `src/football_analysis/engine1/` et `tests/unit/test_engine1_*.py` ; rédiger `README.md` et `methode/01`–`05` (`Ligne 1` Domicile/Extérieur, `Ligne 2` Forme récente `6` matchs, `Ligne 3` Cloisonnement strict par compétition sans transfert de puissance, `Ligne 4` Pondération des buts marqués et encaissés selon la puissance et la forme de l'adversaire) ; aligner `AGENTS.md` et `.GCC/`.
- [x] **Verify**: `AGENTS.md` `current_workspace_check` (`4 XML roots valid`), `0` lien Markdown cassé, `ruff` + `pytest tests/unit -q` au vert sur les `4` suites des collecteurs.
- **Verification Proof**:
```text
OK: 2919 files, 4 XML roots valid
LINKS_OK: 7 files checked, 0 broken
ENGINE1_REFS: []
1 file already formatted
All checks passed! (ruff check tests src/football_analysis/collectors/core src/football_analysis/collectors/market)
....................                                                     [100%]
20 passed in 40.77s
```

### Step 2: Premier test terrain de la Check-list Active v1 (`3` lignes) sur matchs réels
- [x] **Action**: Appliquer uniquement les `3` lignes actives sur un nouveau lot de matchs réels en Double-Aveugle (`match_date < coup d'envoi`), en relevant les [`Pistes à prouver`](../../methode/04_pistes_a_prouver.md) sans influence sur la conclusion, et livrer des fiches en français fluide dans `evaluations/`.
- [x] **Verify**: Respect des `4` sorties de [`03_synthese_et_rendu.md`](../../methode/03_synthese_et_rendu.md), séparation stricte des pistes non prouvées (notées à part pour observation, sans aucune influence sur la conclusion), puis reverse-analyse honnête après les coups de sifflet finaux.
- **Verification Proof**:
```text
Lot exécuté le 2026-11-26 sur 3 matchs du 2026-11-25 (Sabah FK 1-4 Barcelone, Slavia Prague 0-1 Villarreal, Pisa 1-1 Modena) sous evaluations/test_checklist_v1_3_matchs/ :
- Étanchéité temporelle : 0 match >= target_kickoff_utc dans scratch/pre_kickoff_facts.json.
- Rédaction : 3 fiches + 1 synthèse comparative, 4 blocs obligatoires présents sur 3/3 fiches, 0 équation/symbole grec/terme de pari.
```

### Step 3: Campagnes d'application et de Reverse-Analyse (`5` à `10` matchs par Piste à l'essai)
- [ ] **Action**: Appliquer et auditer les pistes à l'essai (`Défense recomposée`, découpage du `Face-à-face`, `Contrôle des convoqués & absences du noyau`, `Court repos en 2 branches`, `Pistes 8–13`, etc.) sur `5` à `10` matchs réels variés tirés de **n'importe quel championnat** et sélectionnés avant coup d'envoi (`match_date < coup d'envoi`), en menant la reverse-analyse symétrique (pourquoi un exact tient / pourquoi un écart d'un but survient) ([`05_protocole_reverse_analyse.md`](../../methode/05_protocole_reverse_analyse.md)).
- [ ] **Verify**: Promotion autonome dans `02_checklist_active.md` uniquement lorsque la double preuve complète (`comment/pourquoi + contre-exemples` + `5`–`10` matchs `< coup d'envoi`) est réunie ; accord explicite du mainteneur requis avant tout retrait d'une piste inutile ou nuisible.
- **Verification Proof**:
```text
Lot du 2026-11-26 (a) — Reverse-analyse des 7 matchs LDC du soir (2026-11-25 20:00 UTC) sous evaluations/reverse_analyse_ldc_2026_11_25_soir/ :
- Verdicts aveugles scellés en SHA-256 avant post-match (6a2ca32061700082a18e06b5ae6dd7d404d33d7001114e6895eb55b9ebb9c459) + parité XI U1–U3 100 %.
- Résultats : 3/7 lectures justes (Atlético 2-0, Fenerbahçe 0-1, Sporting 2-2), 1/7 fragilité gardien pré-détectée (Brugge 0-3 Liverpool), 3/7 renversés par facteurs poids 0 (Lille 2-1 Bayern, Inter 2-0 Stuttgart, PSG 2-2 Roma).
- Jury contradictoire indépendant (Round 5) : J1=I'm amazed (0 defects) | J2=I'm amazed (0 defects) sur les 7 fiches, la synthèse et methode/04_pistes_a_prouver.md (10 pistes à poids 0, règle de conservation multi-championnats ajoutée en 05_protocole_reverse_analyse.md).

Lot du 2026-11-26 (b) — Campagne Double Preuve multi-championnats sur la Piste 4 (8 matchs sur 5 ligues européennes) sous evaluations/campagne_piste_4_scores_trompeurs/ :
- Filtrage aveugle sur 228 matchs antérieurs (< target_kickoff_utc), scellement SHA-256 pré-révélation (packets a3c5257a33eed68e39a0827ec77cf760ed8ce79b485aa5a5187d5e07fb1bbe8a ; verdicts dc03b4b923ebe21d1bdb6f03fa154314bff2c63177a7a883234b1d361c0638c3).
- Volet A (gardiens) : Parma 1-5 Roma et Marseille 2-3 Le Mans confirment la bascule sous gros volume, et 3/3 gardiens en déficit encaissent plus que prévu ; 3 contre-exemples (Villa 0-0, Schalke 0-0, Go Ahead 0-1) dégagent 3 frontières (grosses occasions adverses, cadrage, vérification du gardien titulaire).
- Volet B (finition offensive) : Telstar 1-3 Zwolle et Elversberg 0-1 Freiburg confirment la chute des petites attaques en surrégime, tandis que Roma, Marseille et Lazio (>= 3.25 BC/match) gardent leur rendement offensif.
- Auditeur indépendant (ed0aedea) : 4 écarts ponctuels détectés et corrigés avant clôture ; promotion de la Piste 4 en Ligne 5 de methode/02_checklist_active.md (5 lignes actives) validée par le mainteneur le 2026-11-26.
```

### Step 4: Passage au logiciel `/NERURAL-BET` (verrouillé jusqu'à validation de la méthode)
- [ ] **Action**: Une fois la Check-list et sa Synthèse jugées mûres et stables par le mainteneur sur matchs réels, traduire la méthode validée dans `/NERURAL-BET` via branches et Pull Requests.
- [ ] **Verify**: Approbation écrite du mainteneur pour archiver ce plan et démarrer `/NERURAL-BET`.
- **Verification Proof**:
```text
[Verrouillé tant que la méthode n'est pas validée dans /Football-analysis]
```

## ⚠️ Mitigations & Edge Cases
- **Risk**: Confondre l'effet du socle prouvé (`02_checklist_active.md`) et l'effet d'une piste à l'essai (`04_pistes_a_prouver.md`) lorsqu'on applique les pistes en direct.
  - **Mitigation**: Traçabilité obligatoire dans la synthèse (`03_synthese_et_rendu.md`) nommant explicitement toute piste à l'essai qui infléchit ou renverse le socle, afin de pouvoir valider ou écarter cette piste après match.
- **Risk**: Promouvoir trop vite un biais ou une impression issue d'un seul match maintenant que la promotion est autonome, ou retirer à tort une piste utile.
  - **Mitigation**: Porte de promotion exigeant `5` à `10` matchs variés (`< coup d'envoi`) + mécanisme + contre-exemples documentés avant toute promotion autonome ; demande d'accord obligatoire au mainteneur avant tout retrait vers `Pistes retirées`.
- **Risk**: Perdre l'historique utile de l'ancien `Moteur 1` (notamment l'écart UCL vs championnat d'Inter–Stuttgart).
  - **Mitigation**: Conservation intégrale dans `archives/` avec SHA-256 et rapports intacts.
