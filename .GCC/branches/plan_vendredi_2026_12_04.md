# Execution Plan: Campagne pré-match du vendredi 4 décembre 2026

## 📋 Target Invariant & Pre-requisites
- **Target Invariant**: livrer uniquement des analyses sportives pré-match scellées sans cotes, puis un relevé de cotes dans un dossier de marché séparé après le scellement de la Branche A.
- **Pre-requisites**: date fixée au 04/12/2026; registre local des compétitions éligibles; seuil de six matchs au total et trois sur le terrain du match pour les championnats; protocole expérimental `Pistes 26–28` pour les deux matchs de FA Cup; aucun dossier local du vendredi déjà présent.
- **Approches envisagées**: mélanger données et cotes dans une collecte unique; traiter les matchs un par un puis ouvrir la Branche B après scellement; livrer seulement des données brutes. Choix confirmé par le mainteneur : analyses pures puis cotes séparées.
- **Périmètre**: 28 matchs de championnat et deux matchs de FA Cup expérimentaux; aucun coupon demandé.

## 🛠️ Step-by-Step Sequence

### Step 1: Verrouiller le calendrier et l'éligibilité match par match
- [ ] **Action**: confirmer chaque horaire UTC, compétition, échantillon total et échantillon domicile/extérieur; distinguer les deux matchs de coupe expérimentaux.
- [ ] **Verify**: comparer le calendrier du 04/12/2026 aux compétitions du registre et consigner les compteurs réels disponibles avant le coup d'envoi.
- **Verification Proof**:
```text
En attente.
```

### Step 2: Préparer les sources et données sportives
- [ ] **Action**: récupérer les paquets de statistiques, les cinq derniers matchs, la presse locale, météo, répartitions de jeu, compositions disponibles, arbitres, visuels et boussoles requises pour chaque match.
- [ ] **Verify**: vérifier présence, date, équipes, couverture des champs et valeurs nulles honnêtes; fournir au mainteneur toute commande exacte nécessaire si une source locale est inaccessible.
- **Verification Proof**:
```text
En attente.
```

### Step 3: Auditer et capitaliser la mémoire des acteurs
- [ ] **Action**: lire les fiches existantes des équipes, joueurs clés, entraîneurs et arbitres; ajouter uniquement les faits réutilisables, datés et sourcés dans les quatre répertoires `acteurs/`.
- [ ] **Verify**: confirmer l'audit des quatre catégories et l'absence de cotes dans la mémoire des acteurs.
- **Verification Proof**:
```text
En attente.
```

### Step 4: Rédiger et sceller la Branche A
- [ ] **Action**: créer les 30 fiches complètes non compressées et une synthèse conforme à `03_synthese_et_rendu.md`; conserver les deux coupes en expérimentation et les cotes hors de ces fichiers.
- [ ] **Verify**: contrôler sept lignes séparées, pistes appliquées, audits M-1..M-5, tactique, verrous, boussole en deux passes, synthèse et TL;DR pour chaque fiche.
- **Verification Proof**:
```text
En attente.
```

### Step 5: Passer la revue indépendante Verrou 3
- [ ] **Action**: soumettre les livrables et oracles bruts à un agent indépendant non auteur après la dernière modification.
- [ ] **Verify**: corriger tous les écarts signalés puis obtenir une revue PASS après la dernière correction.
- **Verification Proof**:
```text
En attente.
```

### Step 6: Sceller la Branche A avant les marchés
- [ ] **Action**: consigner le manifeste de scellement de la Branche A et mettre à jour les journaux GCC.
- [ ] **Verify**: vérifier qu'aucune donnée de marché ni cote ne se trouve dans les fiches ou les acteurs.
- **Verification Proof**:
```text
En attente.
```

### Step 7: Récupérer les cotes dans la Branche B
- [ ] **Action**: après scellement seulement, collecter les cotes disponibles publiquement, d'abord auprès de la source prioritaire du guide, puis selon sa chaîne de repli; conserver source, horodatage UTC et `null` pour les marchés absents.
- [ ] **Verify**: ouvrir le fichier de cotes et contrôler les matchs, marchés, types numériques, horaires, sources et absences; ne pas créer de coupons sans demande.
- **Verification Proof**:
```text
En attente.
```

## ⚠️ Mitigations & Edge Cases
- **Risque**: une source peut ne pas exposer les statistiques complètes ou la cote d'un marché.
- **Mitigation**: ne rien inventer; laisser la valeur à `null`, noter la source indisponible et transmettre au mainteneur la commande locale exacte lorsqu'un collecteur du dépôt doit être lancé.
- **Risque**: horaires de matchs modifiés ou dates locales différentes de la date UTC.
- **Mitigation**: utiliser l'heure UTC comme référence et revalider avant le scellement.
- **Risque**: la campagne contient 30 matchs, ce qui dépasse un lot de vérification légère.
- **Mitigation**: traiter par lots séquentiels, sans exécutions lourdes concurrentes, et maintenir la Branche A étanche jusqu'à sa revue indépendante.
