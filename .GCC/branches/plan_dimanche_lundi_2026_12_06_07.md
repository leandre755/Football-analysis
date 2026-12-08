# Execution Plan: Campagne d'analyses dimanche 06/12/2026 et lundi 07/12/2026 (reste des matchs hors lot Gemini)

## 📋 Target Invariant & Pre-requisites
- **Target Invariant**: chaque fiche est écrite avant le coup d'envoi de son match, en Double-Aveugle (`0` cote), au format canonique non compressé de `methode/03_synthese_et_rendu.md` ; aucune analyse n'est déclarée finie sans mise à jour `acteurs/` et relecture indépendante.
- **Pre-requisites**: packs de collecte `evaluations/dimanche_2026_12_06_prematch_v3/{partie1_matchs_01_a_42,partie2_matchs_43_a_83}` et `evaluations/lundi_2026_12_07_prematch_v3` ; lecture obligatoire de `methode/{02,03,04,07,09}.md` et `acteurs/README.md`.

## 🗺️ Répartition du lot
- **Confié à Gemini (20 matchs, hors de mon périmètre)** : `02, 03, 07, 08, 09, 10, 15, 28, 32, 33, 34, 35, 41, 42, 43, 44, 45, 46, 47, 77` (dimanche).
- **Exclus méthode** : `16` Wellington Phoenix – Adelaide (5 matchs seulement, échantillon court) ; `72` Örgryte – Varberg (barrage suédois hors registre).
- **Mon périmètre dimanche (61 matchs)** : tous les autres numéros de `01` à `83`.
- **Mon périmètre lundi (15 matchs)** : `01` à `15` du pack lundi.

## 🛠️ Step-by-Step Sequence

### Step 1: Vague 00:00–00:30 (urgente) ✅
- [x] **Action**: `#21 Bucaramanga – Millonarios`, `#22 Deportivo Cali – América`, `#80 New England – Columbus` rédigés moi-même.
- **Verification Proof**: `evaluations/dimanche_2026_12_06_prematch_v3/{21_bucaramanga_vs_millonarios.md,22_deportivo_cali_vs_america_de_cali.md,80_new_england_revolution_vs_columbus_crew.md}` créés.

### Step 2: Vague 03:00–07:00 (9 matchs)
- [ ] **Action**: `56, 25, 26, 27, 52, 17, 53, 54, 55` — sous-agents rédacteurs en parallèle, relus par moi.
- [ ] **Verify**: relecture de chaque fiche contre le gabarit canonique + faits bruts.

### Step 3: Vague 10:30–12:30 (7 matchs)
- [ ] **Action**: `76, 62, 69, 11 (FA Cup), 04, 05, 06`.

### Step 4: Vague 13:00–13:45 (9 matchs)
- [ ] **Action**: `29, 36, 73, 78, 01, 18, 19, 57, 63`.

### Step 5: Vague 14:00–15:15 (7 matchs)
- [ ] **Action**: `48, 49, 70, 12, 30, 13, 37`.

### Step 6: Vague 15:30–16:30 (12 matchs)
- [ ] **Action**: `65, 66, 74, 75, 20, 58, 59, 60, 79, 50, 64, 71`.

### Step 7: Vague 17:00–18:30 (8 matchs)
- [ ] **Action**: `31, 81, 14 (FA Cup), 38, 39, 67, 61, 51`.

### Step 8: Vague 20:00–23:30 (6 matchs)
- [ ] **Action**: `40, 68, 82, 23, 24, 83`.

### Step 9: Lundi 07/12 (15 matchs)
- [ ] **Action**: `01` à `15` du pack lundi (dont `03` à `01:00` et `12` à `02:07`).

### Step 10: Clôture
- [ ] **Action**: synthèse de campagne, mise à jour `acteurs/`, relecture indépendante finale, mise à jour `.GCC/main.md` et `.GCC/resume.md`.

## ⚠️ Mitigations & Edge Cases
- **Risk**: volume de `76` fiches dépassant la capacité d'une session unique et risque de fiches compressées par les sous-agents.
- **Mitigation**: priorité chronologique aux coups d'envoi, gabarit de référence imposé (`21_bucaramanga_vs_millonarios.md`), relecture systématique par moi (jamais auto-validation), réécriture de toute fiche non conforme ; matchs à données insuffisantes écartés (zéro fiche créée).
- **Risk**: concurrence d'écriture sur `acteurs/` entre sous-agents.
- **Mitigation**: la mise à jour `acteurs/` est centralisée par le coordonnateur après relecture, jamais par les rédacteurs parallèles.

---
## Statut final (06/12/2026, 10 h 55 UTC)
- **Étapes 2 à 9 TERMINÉES** : les `76` fiches sont écrites (dimanche `61`, lundi `15`), revues indépendamment sur tous les lots, et toutes les corrections demandées ont été appliquées par les auteurs (lots A, E, F, G, lundi H, lundi I).
- **Étape 10 (clôture) en cours** : seconde passe `acteurs/` en cours d'exécution ; synthèses de campagne écrites (`SYNTHESE_PREMATCH_DIMANCHE_06_12.md`, `SYNTHESE_PREMATCH_LUNDI_07_12.md`) ; `.GCC/main.md` et `resume.md` mis à jour à la fin.
- Exclusions confirmées : `#16` Wellington (échantillon court), `#72` Örgryte – Varberg (barrage hors registre). Le `#12` lundi, écrit après coup d'envoi, est marqué comme document d'observation.