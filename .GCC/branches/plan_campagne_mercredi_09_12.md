# Execution Plan: Campagne pré-match du mercredi 09/12/2026 (24 matchs)

## 📋 Target Invariant & Pre-requisites
- **Target Invariant** : chaque fiche est écrite uniquement depuis le pack scellé `evaluations/mercredi_2026_12_09_prematch_v3/` (aucun score live consulté), respecte la structure canonique non compressée de `methode/03`, et ne touche jamais `/NERURAL-BET`.
- **Pre-requisites** : pack extrait (2347 fichiers) ; règles `methode/02, 03, 04, 07, 09` et `acteurs/README.md` lues ; acteurs des équipes/joueurs/entraîneurs/arbitres lus avant chaque match et enrichis après.
- **Ordre de traitement** : par heure de coup d'envoi (17:45 UTC → 00:30 UTC), pour rester au plus près de la fenêtre pré-match réelle.

## 🛠️ Step-by-Step Sequence

### Step 1: Préparation du pack
- [ ] **Action**: vérifier la structure du pack (boussoles, facts, summaries, bundles, local_press, planches, passing_networks, players_to_watch pour les 24 matchs)
- [ ] **Verify**: comptage des fichiers par match = attendu
- **Verification Proof**:
```text
(à remplir)
```

### Step 2: Production des 5 fiches du pack par match (`fiches_pack/`)
- [ ] **Action**: extraire `NN_<match>_1_matchs_equipe.md` … `_5_impact_absences.md` depuis `data_prematch/bundles/NN_<match>.md`
- [ ] **Verify**: 5 fichiers non vides par match

### Step 3: Analyse fiche par fiche (ordre des coups d'envoi)
- [ ] **Action**: pour chaque match, lire boussoles + facts + summary + bundles + presse + planches + réseaux de passes + joueurs à surveiller + acteurs, puis écrire `NN_<match>.md` (structure canonique complète)
- [ ] **Verify**: relecture Verrous 1–3 + passe de contrôle du chiffre avant signature
- **Verification Proof** (avancement, `09/12/2026` soir) :
```text
fiches ecrites : 10_derby_county_vs_bristol_city, 11_lincoln_city_vs_stoke_city,
                 01_real_betis_vs_como, 02_slovan_bratislava_vs_shakhtar_donetsk
restantes      : 03..09 (UCL) puis 12..24 (championnats)
pack mis a jour : historique LDC fourni (5 matchs/equipe), 2487 fichiers extraits
```

### Step 4: Écriture mémoire `acteurs/`
- [ ] **Action**: ajouter les faits datés du 09/12 dans `equipes/`, `joueurs/`, `entraineurs/`, `arbitres/`

### Step 5: Synthèse de campagne + revue indépendante
- [ ] **Action**: `SYNTHESE_PREMATCH_MERCREDI_09_12_2026.md` + sous-agent non-auteur `Verrou 3`
- [ ] **Verify**: findings bloquants corrigés

### Step 6: Clôture GCC
- [ ] **Action**: mise à jour `.GCC/main.md`, `.GCC/resume.md`, `.GCC/branches/test.md`

## ⚠️ Mitigations & Edge Cases
- **Risk**: volume de 24 fiches complet dépasse la capacité d'une session.
- **Mitigation**: checkpoint après chaque vague (UCL, Championship, Serie B, reste), plan et `resume.md` mis à jour pour reprendre sans perte.
- **Risk**: matchs dont le coup d'envoi tombe pendant l'analyse.
- **Mitigation**: aucune donnée live consultée ; l'heure de production est notée honnêtement dans la fiche, le pack reste la seule source.
- **Risk**: accès acteurs trop volumineux (48 équipes + joueurs + arbitres).
- **Mitigation**: lecture ciblée par match (équipes, entraîneur, arbitre, joueurs clés cités), jamais de lecture bâclée des équipes concernées.
