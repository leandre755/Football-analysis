# Brief de rédaction des fiches pré-match (v3) — campagne dimanche 06/12 et lundi 07/12/2026

Brief d'entrée pour tout sous-agent rédacteur de fiche pré-match dans ce workspace. À lire intégralement avant d'écrire.

## 1. Lectures obligatoires avant d'écrire (dans cet ordre)
1. `methode/02_checklist_active.md` (les `7` Lignes actives)
2. `methode/03_synthese_et_rendu.md` (structure canonique de fiche, Verrous `1`-`2`-`3`, Notes `A`/`B`, `TL;DR`, paliers)
3. `methode/04_pistes_a_prouver.md` (pistes à l'essai)
4. `methode/07_index_erreurs_predictions.md` (causes d'erreur à ne pas reproduire)
5. `methode/09_registre_ligues_eligibles.md`
6. `acteurs/README.md` puis les fiches existantes de `acteurs/{equipes,joueurs,entraineurs,arbitres}/` correspondant aux équipes des matchs confiés.
7. Gabarit de référence : `evaluations/dimanche_2026_12_06_prematch_v3/21_bucaramanga_vs_millonarios.md`.

## 2. Données d'un match
Dossier `partie1_matchs_01_a_42` (matchs `#01`–`#42`) ou `partie2_matchs_43_a_83` (matchs `#43`–`#83`) du pack du jour, ou pack `lundi_2026_12_07_prematch_v3` pour le lundi :
- `data_prematch/facts_NN_slug.txt` (boussoles d'équipe, onze attendus, météo, stade, arbitre, série des `8` matchs)
- `data_prematch/boussoles_NN_slug.md` (boussole `2` passes + corners)
- `data_prematch/bundles/NN_slug.md` (pack tactique `22` métriques : `Matchs_Equipe`, `Joueurs_Par_Match`, `Gardiens_Par_Match`, `Couloirs_Match`, `Impact_Absences`)
- `data_prematch/local_press/NN_slug.md` (presse locale sanitisée)
- `planches/NN_slug_01..05_*.png` et `players_to_watch/NN_slug/fiche_1..5_*.md`

**Ne jamais ouvrir les dossiers `marche/`** (cotes interdites en Branche A). Ne pas lire les données des matchs non confiés.

## 3. Structure canonique obligatoire de chaque fiche (cf. `methode/03` §1)
0. En-tête : `# Analyse pré-match (NN) — Équipe A vs Équipe B` ; Compétition + contrôle d'éligibilité ; Date et coup d'envoi UTC ; Stade + météo horaire au coup d'envoi + profil arbitre s'il existe (sinon `null`) ; État des groupes et compositions (`statut avant H-1`, sources datées, sûr/probable/inconnu) ; liens vers les `5` planches PNG et les `5` fiches `players_to_watch` ; mention Double-Aveugle.
1. `## 0. Lecture d'entraîneur` : calendrier, état des joueurs, gestion du temps de jeu, prédiction de composition et de plan (`Piste 35`).
2. `## 1. Check-list Active (7 Principes causaux prouvés)` : `### Ligne 1` à `### Ligne 7`, chacune avec `État du signal` + `Preuve factuelle` détaillée :
   - `Ligne 1` : buts marqués ET encaissés, séparés `1re`/`2e` mi-temps, distributions `0,1,2,3+`, bilan global de saison ;
   - `Ligne 2` : `6` derniers matchs, `M-1`/`M-2` décortiqués ;
   - `Ligne 3` : cloisonnement ;
   - `Ligne 4` : énumérer TOUS les matchs de la série en nommant chaque adversaire (rang `null` si absent), match de référence, résultats `4+` neutralisés ;
   - `Ligne 5` : bilans gardiens (PSxG+/-), surrégime ;
   - `Ligne 6` : blessés/suspendus/incertains avec statut exact ;
   - `Ligne 7` : corners obtenus/concédés, boussole corners, frein au scénario, vent si `>= 50` km/h.
3. `## 2. Pistes à l'essai appliquées` : passer en revue les pistes de `methode/04` applicables ; une piste appliquée dit ce qu'elle annonce de vérifiable sur le terrain, sinon « sans effet prévu ».
4. `## 3. Audit des 5 derniers matchs, tri des dynamiques et Analyse Tactique` : A. décryptage des `5` derniers de chaque équipe (`M-1`/`M-2` en priorité, enquête sur tout score suspect) ; B. tableau `Dynamiques qui CONTINUENT` vs `Dynamiques qui S'ARRÊTENT` ; C. Analyse Tactique `3` volets (systèmes, duels `1v1` sur ailes avec poste réel, partage exact des buts par phase de jeu : jeu courant / CPA / penalty / CSC).
5. `## 4. Garde-fou contre le lissage, Verrous 1 et 2, Boussole statistique et Note de lisibilité (/ 10)` : `Verrou 1` (plancher/plafond de buts par équipe + test symétrique « Occasions ≠ Buts » dans les `2` sens + `pourquoi N buts et pas N-1 ou N+1`), `Verrou 2` (`Score 2e MT implicite = Score Final − Score 1re MT`, cohérence chronologique), Boussole en `2` passes (neutre + ajustée, avec `Issue pause (1 / N / 2)` et lecture critique de l'écart), puis `Note A (/ 10)` et `Note B (/ 10)` avec les `4` lignes : point de départ mesuré (fréquence habituelle + boussole), causes du jour (mécanismes pesés), irrégularité, résultat (`Chance estimée : X / 10`, `Apport de notre lecture : X − départ`).
6. `## 5. Synthèse finale` : `4` blocs (`1. Scénario probable du match`, `2. Conclusion logique` (avec mention des visuels « Joueurs à surveiller »), `3. Points de fragilité et angles morts`, `4. Estimation de bon sens sur 10 matchs`).
7. `## En bref (TL;DR)` : `4` points obligatoires (scénario ; scores et issues par mi-temps avec `MT / Fin`, `1re MT / 2e MT`, lisibilité du rythme, rythme corners si `Ligne 7` active ; prédiction causale la plus probable au format `Condition et cause` → `Conséquence la plus probable (prédiction précise)` ; double notation), puis signature finale exacte : `[modèle non exposé — OpenCode]`.

## 4. Règles de fond non négociables
- Double-Aveugle strict : jamais de cote, de bookmaker ni de conseil de pari.
- Chaque chiffre est écrit avec ce qui le produit (configuration, style, entraîneur, joueurs) et la vérification que cette cause tient encore ; un chiffre nu sans cause est interdit.
- Ne jamais inventer une donnée : absence = `null` honnête. Pas de variations conditionnelles inventées.
- Scores toujours écrits domicile - extérieur.
- Français naturel, pas de symboles grecs, pas d'identifiants de code ; écrire « buts attendus » plutôt que xG.
- Ne modifier AUCUN autre fichier que les fiches demandées ; ne toucher ni à `.GCC/` ni à `acteurs/`.
- Relire intégralement chaque fiche avant de la déclarer finie (cohérence `Verrou 2`, zéro TODO, zéro résidu).
