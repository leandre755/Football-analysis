# Execution Plan: Reverse-analyses manquantes — 110 matchs (01/12 au 10/12/2026)

## 📋 Target Invariant & Pre-requisites
- **Target Invariant**: chaque fiche pré-match des campagnes ci-dessous reçoit une fiche reverse-analyse dédiée, symétrique (réussites exactes ET écarts d'un but), en Double-Aveugle strict (`0` cote, `0` conseil de pari), avec collecte complète avant rédaction (score MT/fin, buts attendus avant/après frappe si disponibles, tirs, grosses occasions, corners, cartons, possession, arrêts, compositions réelles et tous les changements avec minutes) — [`05_protocole_reverse_analyse.md`](../../methode/05_protocole_reverse_analyse.md), règles bloquantes du `10/12/2026`. Aucune fiche pré-match n'est réécrite ; aucune donnée absente n'est inventée (`null` honnête).
- **Pre-requisites**: lectures obligatoires faites le `12/12/2026` : [`02_checklist_active.md`](../../methode/02_checklist_active.md), [`03_synthese_et_rendu.md`](../../methode/03_synthese_et_rendu.md) (en entier), [`04_pistes_a_prouver.md`](../../methode/04_pistes_a_prouver.md) (en entier), [`05_protocole_reverse_analyse.md`](../../methode/05_protocole_reverse_analyse.md), [`07_index_erreurs_predictions.md`](../../methode/07_index_erreurs_predictions.md) (en entier), [`08_audit_5_derniers_matchs_dynamiques_et_tactique.md`](../../methode/08_audit_5_derniers_matchs_dynamiques_et_tactique.md), [`09_registre_ligues_eligibles.md`](../../methode/09_registre_ligues_eligibles.md), [`acteurs/README.md`](../../acteurs/README.md). Pages SSR publiques FotMob (`200` vérifié le `12/12/2026` sur le match `5795544`, jamais l'API matchDetails en `401`). Périmètre validé par le mainteneur le `12/12/2026` : option « 88 + refaire mercredi 9 ».

## 🛠️ Step-by-Step Sequence

### Step 0: Inventaire figé du périmètre (110 matchs)
- [x] **Action**: recenser les fiches pré-match sans fiche reverse dédiée, paires d'équipes croisées sur tous les dossiers `reverse_analyse_*/` (les faux manquants par noms raccourcis — samedi 28/11, Ligue des Champions du 08/12 — vérifiés à la main).
- **Verify**: comptage par campagne ci-dessous ; mercredi 09/12 = refonte match par match (l'ancien document regroupé « fade » du `10/12` reste en archive dans son dossier, non réécrit).
- **Verification Proof**:
```text
mardi_2026_12_01 (complément) : 9 fiches sans reverse (01,10,14,16,18,19,21,22,23 — les « écartés » <7,0/10)
jeudi_2026_12_03 : 4 | lundi_2026_12_07 : 15 | mardi_2026_12_08 championnats : 17
mercredi_2026_12_09 : 22 fiches (refonte) | jeudi_2026_12_10 : 8 | jeudi_2026_12_10 UEL/UECL : 35
TOTAL = 110
```

### Step 1: Collecte après-match complète (outil généralisé)
- [x] **Action**: `evaluations/outils_reverse/scripts/reverse_collecte.py --prematch <dir> --reverse <dir> [--manifest-glob ...]` : résolution des Match ID (manifeste du pack, sinon recherche publique par paires d'équipes filtrée sur date + domicile/extérieur + terminé), téléchargement SSR avec cache, extraction compacte (score MT via l'événement mi-temps, buts/cartons/remplacements avec minutes, formations, entraîneurs, titulaires, banc entrants, statistiques `All/1re MT/2e MT`, carte des tirs) dans `<reverse>/data_resultats/`.
- [x] **Verify**: rapport de couverture par campagne (collectés `X/N`, échecs listés nommément `null`) ; contrôle croisé que l'équipe à domicile et la date du match collecté correspondent à la fiche pré-match ; pour le mercredi 09/12, confrontation au tableau de l'ancien document regroupé.
- **Verification Proof**:
```text
jeudi_03/12 : 4/4 collectés (recherche) | mardi_01/12 complément : 9/9 (recherche)
lundi_07/12 : 15/15 (manifeste) | mardi_08/12 championnats : 17/17 dont Orlando–Stellenbosch REPORTÉ (null honnête)
mercredi_09/12 : 22/22 (manifeste) | jeudi_10/12 : 8/8 (manifeste) | UEL/UECL : 35/35 (33 manifeste + 2 manuels vérifiés)
Dossiers : 110. Bug MT=FT détecté (double événement Half 45e/90e) et FIXED, re-vérifié.
Anomalies : mercredi 09/12 #23/#24 réels 2-2 et 2-0 (l'ancien document regroupé affichait 0-0) ; #03 Arsenal–Real MT 2-4 (6 buts tous en 1re MT).
Journal : .GCC/branches/test.md, entrée du 12/12/2026. [Muse Ember 1.1 Free — OpenCode]
```

### Step 2: Extraction des prédictions et dossiers par match
- [x] **Action**: `reverse_collecte.py --dossiers` : prédit figé depuis le `TL;DR` de chaque fiche (événement prédit, scores MT/fin annoncés, `MT / Fin`, `1re MT / 2e MT`, Notes A et B, pistes déclarées) croisé au réel collecté → `<reverse>/dossiers/<slug>_dossier_reverse.md`.
- [x] **Verify**: `0` dossier avec score prédit/réel inventé ; les fiches « Aucune prédiction causale suffisamment lisible » gardent leur scénario indicatif jugé séparément (règle `05` §1.1).
- **Verification Proof**:
```text
Prédictions extraites : 110/110 fiches. Champs manquants au parsing sur quelques fiches du 10/12
(1re/2e MT ou MT/Fin selon le libellé) : la fiche pré-match lue par l'auteur du lot fait foi.
Audit : 0 FT/HT null hors Orlando Pirates–Stellenbosch (reporté). [Muse Ember 1.1 Free — OpenCode]
```

### Step 3: Rédaction des fiches reverse par lots (sous-agents auteurs, max 2–3 en parallèle)
- [ ] **Action**: consignes communes calquées sur `evaluations/reverse_analyse_dimanche_2026_12_06/CONSIGNES_BATCH.md` (format en 6 sections, diagnostic symétrique, chaque chiffre avec sa cause, penaltys lus par l'action quand la source la décrit sinon « non tranché », séparation création/conversion, `0` marché) ; chaque lot écrit ses fiches + `_resume_batch<N>.json` ; signature modèle/harnais réelle de l'auteur en bas de chaque fiche.
- [ ] **Verify**: relecture du coordinateur sur chaque fiche (cohérence dossier ↔ fiche, chiffres du dossier uniquement) avant synthèse.
- **Verification Proof**:
```text
[à remplir]
```

### Step 4: Synthèses de campagne + contrôles techniques par script
- [ ] **Action**: synthèse par campagne (bilan par palier de Note B vs chance annoncée et fréquence habituelle, scores exacts MT/fin, `MT / Fin`, `1re / 2e MT`, causes dominantes) ; contrôle script local (structure, liens, `0` cote/bookmaker, présence des sections) — jamais de sous-agent pour la plomberie.
- [ ] **Verify**: script vert sur les 110 fiches + 7 synthèses.
- **Verification Proof**:
```text
[à remplir]
```

### Step 5: Verrou 3 — relecture indépendante en boucle jusqu'à zéro défaut
- [ ] **Action**: par campagne, relecteur NEUF non auteur recevant uniquement livrables + dossiers oracles + critères `03` §2 ter (7 questions, dont chiffres nus et création≠conversion bloquants en reverse) ; corrections par le coordinateur/auteurs, puis NOUVEAU relecteur neuf, jusqu'à un tour complet `AUCUN DÉFAUT` ; historique des tours dans `.GCC/branches/test.md`.
- [ ] **Verify**: dernier tour de chaque campagne rendu sans défaut, consigné.
- **Verification Proof**:
```text
[à remplir]
```

### Step 6: Capitalisation centrale
- [ ] **Action**: `methode/07_index_erreurs_predictions.md` (compteurs et campagnes `17` à `23`, exemples datés), observations datées dans `methode/04_pistes_a_prouver.md` (aucune promotion sans Double Preuve, aucun retrait sans accord du mainteneur), mémoire `acteurs/` sur les 4 dossiers depuis les résumés de lots (faits datés, `0` cote), décisions consignées dans `.GCC/main.md` avec signatures `[<modèle> — <harnais>]`.
- [ ] **Verify**: audit `acteurs/` : chaque fait nouveau daté et sourcé par une fiche reverse ; `0` fiche acteur vide créée.
- **Verification Proof**:
```text
[à remplir]
```

### Step 7: Clôture GCC
- [ ] **Action**: `.GCC/resume.md` réécrit (handoff), statut du plan dans `.GCC/main.md`, plan conservé actif jusqu'à approbation écrite du mainteneur ; purge des caches SSR temporaires seulement après validation des synthèses.
- [ ] **Purge par campagne (rappel du mainteneur, `12/12/2026`)** : dès qu'une campagne est close (reverse livrées + dernier tour Verrou 3 sans défaut + synthèse), supprimer ses données brutes — `cache_ssr/` des dossiers reverse et, côté pré-match, `data_prematch/`, `data_postmatch/`, `data_h1/`, `data/`, `planches/`, `players_to_watch/`, caches de collecte et autres fichiers bruts (`.xlsx`, `.json` bruts de pack, `.png`, `.txt`, `.zip`) — en gardant fiches `.md`, scripts, manifestes et les oracles compacts reverse (`data_resultats/`, `dossiers/`, résumés JSON). Ne jamais purger avant la clôture de la campagne.
- [ ] **Verify**: liens du plan et des synthèses vérifiés ; aucun dossier `_marche` ouvert en Branche A.
- **Verification Proof**:
```text
[à remplir]
```

## ⚠️ Mitigations & Edge Cases
- **Risk**: Match ID introuvable ou ambigu (homonymes, Sunday League, noms tronqués des slugs) → **Mitigation**: triple filtre (date du coup d'envoi de la fiche, domicile/extérieur, statut terminé) ; tout match non résolu de façon certaine reste `null` dans le rapport et dans sa fiche (« métriques non récupérées »), jamais rapproché au jugé.
- **Risk**: structure SSR FotMob différente selon les ligues (ex. matchs 23/24 du mercredi 09/12 déjà en `n/e` dans l'ancien relevé) → **Mitigation**: champs absents = `null` explicite, verdicts de composition seulement sur titulaires collectés.
- **Risk**: fiche pré-match bloquée/honnête sans prédiction (ex. `03_ararat_armenia_vs_nec_nijmegen`, effectif du club receveur `null`) → **Mitigation**: reverse jugée sur l'absence de prédiction elle-même et sur le scénario indicatif s'il existe, sans inventer a posteriori une prédiction.
- **Risk**: noms de fichiers UEL/UECL numérotés en double (`01` à `18` dans les deux coupes) → **Mitigation**: clé = slug complet du fichier, jamais le seul numéro.
- **Risk**: mémoire vive insuffisante / concurrence → **Mitigation**: lots séquentiels, 2–3 sous-agents légers au plus, caches disque.
