# Brief de rédaction — fiches pré-match Ligue des Champions, mardi `08/12/2026` (`6e` journée, coup d'envoi `20 h 00` UTC)

Brief d'entrée pour tout sous-agent rédacteur d'une fiche du dossier `evaluations/mardi_2026_12_08_ucl_prematch_v3/`. À lire en entier avant d'écrire. Il remplace, pour cette campagne, `brief_redacteur_fiches.md` (`06/12`), qui ne contient pas les règles du `07/12`.

## 0. Délai et collisions
- Coup d'envoi `20 h 00` UTC. La fiche doit être **écrite en entier avant `19 h 50` UTC** (vérifier l'heure avec `date -u`). Une fiche écrite après le coup d'envoi n'est plus une analyse pré-match.
- **Avant d'écrire**, vérifier que le fichier cible n'existe pas encore. S'il existe (un autre agent travaille dans ce dossier), ne rien écraser : s'arrêter et le signaler dans le rapport.
- **Nom de fichier (décision de `19 h 05` UTC)** : un autre agent (OpenCode) écrit en parallèle aux noms standards `NN_slug.md`. Chaque fiche de cette campagne s'écrit donc sous `NN_slug_claude.md`, dans le même dossier ; ne jamais écrire au nom standard ni lire la fiche de l'autre agent.
- N'écrire **que** le fichier de sa fiche. Ne toucher ni à `.GCC/`, ni à `acteurs/`, ni à `methode/`, ni aux autres fiches.

## 1. Lectures obligatoires, en entier, avant d'écrire
1. `methode/02_checklist_active.md` (les `7` Lignes actives).
2. `methode/03_synthese_et_rendu.md` (structure canonique §1, `TL;DR` §2 bis, Verrous §2 ter, règles de rédaction §3, Note A / Note B).
3. `methode/04_pistes_a_prouver.md` (toutes les pistes actives).
4. `methode/07_index_erreurs_predictions.md` (causes d'erreur à ne pas reproduire, surtout les Causes n°3, n°5, n°13, n°16, n°19).
5. `methode/08_audit_5_derniers_matchs_dynamiques_et_tactique.md` et `methode/09_registre_ligues_eligibles.md`.
6. `acteurs/README.md`, puis **chaque fiche existante** de `acteurs/{equipes,joueurs,entraineurs,arbitres}/` qui correspond aux deux équipes, aux deux entraîneurs, à l'arbitre et aux joueurs clés du match (chercher avec `ls acteurs/<dossier>/ | grep -i <nom>`).
7. Gabarit de référence : `evaluations/dimanche_2026_11_29_avant_15h_prematch_v3/01_udinese_vs_fiorentina.md` (structure seulement, jamais ses chiffres).

## 2. Données du match `NN_slug` (toutes sous `evaluations/mardi_2026_12_08_ucl_prematch_v3/`)
- `data_prematch/facts_NN_slug.txt` : onzes attendus, absents, météo, stade, arbitre, séries.
- `data_prematch/summary_NN_slug.json` : records match par match (source principale des bilans à recompter).
- `data_prematch/boussoles_NN_slug.md` : boussole `2` passes + corners.
- `data_prematch/bundles/NN_slug.md` : pack tactique `22` métriques (`Matchs_Equipe`, `Joueurs_Par_Match`, `Gardiens_Par_Match`, `Couloirs_Match`, `Impact_Absences`).
- `data_prematch/local_press/NN_slug.md` : presse locale nettoyée et datée.
- `data_prematch/phases_and_rest_ucl_20261208.json` : heures de repos, dernier match toutes compétitions, buts par phase de jeu (jeu courant, coups de pied arrêtés, penaltys, contre son camp).
- `data_prematch/club_env_NN_slug.xlsx` (facultatif, lisible avec `.venv/Scripts/python.exe` et `openpyxl`).
- `planches/NN_slug_01..05_*.png` (à regarder avec l'outil de lecture d'images), `planches/passing_networks/<equipe>/M-1..M-5.md` et `moyenne_6_matchs.md`, `players_to_watch/NN_slug/fiche_1..5_*.md`.
- Les planches `planches/NN_slug_06_boussole_scores.png` et `planches/NN_slug_07_indice_niveau.png` sont régénérées par le coordinateur : les citer dans l'en-tête sous ces chemins exacts, la boussole se lit dans le `.md` texte.

**Interdits** : le dossier `evaluations/mardi_2026_12_08_marche/` et toute cote, tout nom de bookmaker, tout conseil de pari (Double-Aveugle). Les données des autres matchs du dossier.

## 3. Éligibilité : échantillon court demandé par le mainteneur
Chaque équipe n'a que `5` matchs européens (`2` ou `3` sur le terrain du jour), sous le seuil `>= 6` / `>= 3` de `methode/09` et de `methode/02` (début de fichier). Le mainteneur a **explicitement demandé** l'analyse des `9` matchs. Appliquer donc `methode/02`, `Ligne 3`, point `2` : travailler **uniquement** sur ces matchs européens, marquer l'échantillon **partiel et fragile**, ne jamais importer les chiffres du championnat domestique pour calculer la puissance ou la forme européenne. Le championnat domestique ne sert qu'au calendrier, à la fatigue, aux absences, aux choix d'entraîneur et aux onzes (`## 0` et `Ligne 6`). L'écrire dans l'en-tête : « sous le seuil du registre, analyse sur demande explicite du mainteneur ». La fragilité de l'échantillon doit peser dans la ligne « irrégularité » de la `Note B`.

## 4. Structure canonique obligatoire (`methode/03` §1, aucune compression)
0. En-tête complet : compétition + contrôle d'éligibilité (ci-dessus), date et coup d'envoi UTC, stade + météo au coup d'envoi + profil complet de l'arbitre, état des groupes et compositions (`statut avant H-1`, sources datées, sûr / probable / inconnu), liens vers les `7` planches, les réseaux de passes, les `5` fiches « Joueurs à surveiller », mention Double-Aveugle.
1. `## 0. Lecture d'entraîneur` (`Piste 35`) : calendrier, état des joueurs, gestion du temps de jeu, composition et plan prédits.
2. `## 1. Check-list Active (7 Principes causaux prouvés)` : `### Ligne 1` à `### Ligne 7`, chacune avec `État du signal` et `Preuve factuelle` complète (Ligne 1 : buts marqués et encaissés séparés `1re` / `2e` mi-temps, distributions `0, 1, 2, 3+` ; Ligne 2 : forme sur l'échantillon européen, `M-1` / `M-2` décortiqués ; Ligne 3 : cloison ; Ligne 4 : **chaque** adversaire nommé avec son niveau, match de référence, résultats `4+` neutralisés ; Ligne 5 : gardiens, buts évités, scores trompeurs ; Ligne 6 : absents et statut exact ; Ligne 7 : corners obtenus / concédés, boussole corners).
3. `## 2. Pistes à l'essai appliquées` : chaque piste appliquée dit ce qu'elle annonce de vérifiable ce soir, sinon « sans effet prévu ».
4. `## 3. Audit des 5 derniers matchs, tri des dynamiques et Analyse Tactique` : A. décryptage des `5` matchs de chaque équipe ; B. tableau `Dynamiques qui CONTINUENT` / `Dynamiques qui S'ARRÊTENT` ; C. systèmes, duels `1 contre 1` sur les ailes (poste réel `ailier` ou `latéral`), partage exact des buts par phase de jeu en attaque **et** en défense.
5. `## 4. Garde-fou contre le lissage, Verrous 1 et 2, Boussole statistique et Note de lisibilité (/ 10)` : `Verrou 1` (plancher / plafond par équipe, test « occasions ≠ buts » dans les deux sens, pourquoi `N` buts et pas `N-1` ou `N+1`), `Verrou 2` (`2e MT = Final − 1re MT`), boussole en `2` passes avec issue à la pause et lecture critique de l'écart, `Note A` et `Note B` avec ses `4` lignes (départ mesuré, causes du jour pesées, irrégularité, chance estimée et apport).
6. `## 5. Synthèse finale` en `4` blocs (scénario ; conclusion logique avec mention des visuels « Joueurs à surveiller » ; fragilités et angles morts ; estimation de bon sens sur `10` matchs).
7. `## En bref (TL;DR)` : les `4` points de `methode/03` §2 bis, puis la signature tout en bas : `[Claude Opus 5.5 — Claude Code]`.

## 5. Règles de fond non négociables (dont celles du `07/12/2026`)
- **Chaque chiffre porte sa cause** : à côté de chaque nombre, écrire (1) ce qui le produit (système, style, choix d'entraîneur, joueurs alignés), (2) contre qui il a été obtenu (niveau ou profil de l'adversaire, valeurs aberrantes retirées), (3) si cette cause et ce profil d'adversaire sont là ce soir. Sinon le chiffre est retiré, et le score ou la note qui s'appuyait dessus est retravaillé.
- **Aucun chiffre prolongé sans son comment et son pourquoi** : une série de résultats (buts, mi-temps, victoires, cages inviolées) ne se prolonge que si la configuration et le type d'adversaire qui l'ont produite sont là ce soir ; un trait de style se prolonge seulement si ses porteurs (tireur de coups de pied arrêtés, entraîneur, joueurs) sont alignés.
- **Séparer création et conversion** : deux phrases distinctes. Création = tirs, grosses occasions, buts attendus, corners, possession. Conversion = qui finit ce soir (buteurs alignés et leur finition tir par tir, `Piste 21b`), qualité réelle des occasions, gardien adverse et sa forme. Une prédiction de but, un nombre de buts ou une note fondés sur la seule création sont refusés.
- **`0 - 0` à la pause** : seulement si la porte stricte « ET » de la `Piste 29` est remplie (une probabilité de boussole n'est pas une condition remplie).
- **Avant de signer**, relire le `TL;DR` (« Condition et cause »), les causes de la `Note B`, `Lignes 1`, `2`, `4` et `Verrous 1`–`2` : tout chiffre qui n'a pas ses trois éléments est réécrit ou supprimé. Un relecteur indépendant compte chaque chiffre nu comme défaut bloquant.
- Ne jamais inventer : donnée absente = `null` honnête. Scores toujours écrits domicile - extérieur.
- Français naturel, pas de symboles grecs, pas d'identifiants de code ; « buts attendus » plutôt que « xG ».
- Relire la fiche entière avant de la déclarer finie (cohérence `Verrou 2`, zéro TODO, zéro résidu).

## 6. Rapport final à rendre au coordinateur (court)
1. Chemin de la fiche, nombre de lignes, heure UTC de fin d'écriture (`date -u`).
2. Points `2`, `3` et `4` du `TL;DR` recopiés tels quels.
3. **Proposition d'écriture pour `acteurs/`** (le coordinateur écrit lui-même) : pour chacun des `4` dossiers (`equipes`, `joueurs`, `entraineurs`, `arbitres`), le fichier cible (existant ou à créer), les faits datés `08/12/2026` réutilisables (`0` cote), en distinguant trait durable et tendance passagère, avec leur fichier source. Postes exacts (`ailier` ou `latéral`), gardiens, finition tir par tir, zones rouges de blessure, cartons, seuils de l'arbitre.
4. Données manquantes (`null`) et doutes restants.
