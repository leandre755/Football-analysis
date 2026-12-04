# Execution Plan: Campagne pré-match du vendredi 4 décembre 2026

## 📋 Target Invariant & Pre-requisites
- **Target Invariant**: livrer uniquement des analyses sportives pré-match scellées sans cotes, puis un relevé de cotes dans un dossier de marché séparé après le scellement de la Branche A.
- **Pre-requisites**: date fixée au 04/12/2026; registre local des compétitions éligibles; seuil de six matchs au total et trois sur le terrain du match pour les championnats; protocole expérimental `Pistes 26–28` pour les deux matchs de FA Cup; aucun dossier local du vendredi déjà présent.
- **Approches envisagées**: mélanger données et cotes dans une collecte unique; traiter les matchs un par un puis ouvrir la Branche B après scellement; livrer seulement des données brutes. Choix confirmé par le mainteneur : analyses pures puis cotes séparées.
- **Périmètre actualisé le 04/12/2026**: terminer les fiches #02 et #03 de FA Cup en analyse expérimentale hors coupon; auditer les fiches déjà écrites; après scellement de la Branche A, construire les coupons autorisés pour les matchs encore à venir, avec cotes réelles et contrôle H-1. Cette demande actuelle remplace la mention précédente « aucun coupon demandé ».

## 🛠️ Step-by-Step Sequence

### Step 1: Verrouiller le calendrier et l'éligibilité match par match
- [ ] **Action**: confirmer chaque horaire UTC, compétition, échantillon total et échantillon domicile/extérieur; distinguer les deux matchs de coupe expérimentaux.
- [ ] **Verify**: comparer le calendrier du 04/12/2026 aux compétitions du registre et consigner les compteurs réels disponibles avant le coup d'envoi.
- **Verification Proof**:
```text
STATUT : fait (Run 66).
31 lignes résolues sur le calendrier du 04/12 (31/31 RESOLU) ; 36 ligues contrôlées (36/36 OK), 29 rencontres du jour dans les ligues du registre, 0 rencontre dans la fenêtre 00 h–02 h UTC du 05/12 ; 2 matchs de FA Cup hors du contrôle (attendu).
Éligibilité (étape 2 du run précédent) : 29 championnats OK ; 2 FA Cup en COUPE_PROTOCOLE_EXPERIMENTAL.
Ajout hors liste : Marumo Gallants – Chippa United (Premier Soccer League, 17 h 30 UTC), ajouté après contrôle du registre.
```

### Step 2: Préparer les sources et données sportives
- [ ] **Action**: récupérer les paquets de statistiques, les cinq derniers matchs, la presse locale, météo, répartitions de jeu, compositions disponibles, arbitres, visuels et boussoles requises pour chaque match.
- [ ] **Verify**: vérifier présence, date, équipes, couverture des champs et valeurs nulles honnêtes; fournir au mainteneur toute commande exacte nécessaire si une source locale est inaccessible.
- **Verification Proof**:
```text
STATUT : partiel (Run 66, complété Run 67).
Obtenu : 62 pages équipe, 734 pages d'historique (0 échec), 31/31 visuels, probs_1x2 à 100 (31/31), index_source « Modèle calibré (55/32/13) » (31/31).
Obtenu (Run 67) : presse locale 31/31 (signaux de cote résiduels : 7 dans 5 matchs, à nettoyer), météo 31/31 (4 lieux géocodés faux, météo Open-Meteo écartée), compositions FotMob 31/31 (4 probables `predicted`, 26 derniers onze connus `lastStarting11`, 1 aucune).
Non collecté : arbitres, répartitions de jeu détaillées (hors kit).
Accès : pages publiques 200 ; route de recherche api/data/search/suggest 200 (rejouée le 03/12) ; api/data/* 401 (run précédent, non rejoué).
```

### Step 3: Auditer et capitaliser la mémoire des acteurs
- [ ] **Action**: lire les fiches existantes des équipes, joueurs clés, entraîneurs et arbitres; ajouter uniquement les faits réutilisables, datés et sourcés dans les quatre répertoires `acteurs/`.
- [ ] **Verify**: confirmer l'audit des quatre catégories et l'absence de cotes dans la mémoire des acteurs.
- **Verification Proof**:
```text
En attente.
```

### Step 4: Rédiger et sceller la Branche A
- [ ] **Action**: créer les 31 fiches complètes non compressées et une synthèse conforme à `03_synthese_et_rendu.md`; conserver les deux coupes en expérimentation et les cotes hors de ces fichiers.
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
- **Risque**: la campagne contient 31 matchs, ce qui dépasse un lot de vérification légère.
- **Mitigation**: traiter par lots séquentiels, sans exécutions lourdes concurrentes, et maintenir la Branche A étanche jusqu'à sa revue indépendante.

## État de session au 04/12/2026
- Fichiers d’analyse présents : `#01`, `#04` à `#31` ; fiches `#02` et `#03` à rédiger. Deux variantes de `#21` sont conservées sans écrasement.
- Le contrôle de clôture portait sur la présence des fichiers seulement ; conformité complète et retours de relecture en attente non vérifiés.
- Suite demandée : rédiger `#02` et `#03`, vérifier les 31 fiches, compléter acteurs/synthèse, obtenir la revue indépendante, sceller Branche A, puis créer les coupons admissibles après H-1. Les coupes restent interdites de coupon. Plan maintenu actif jusqu’à confirmation écrite du mainteneur.
`[GPT-6 — Codex]`


