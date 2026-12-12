# Brief rédacteur de fiche pré-match — campagne jeudi `10/12/2026`

Tu rédiges UNE fiche d'analyse pré-match complète en français dans le dépôt `C:\Users\OmniM\Code\Football-analysis`. Écris uniquement le fichier de ta fiche (chemin donné dans la mission) ; ne modifie aucun autre fichier, et surtout jamais `acteurs/` (le coordinateur s'en charge) ni `methode/`.

## 1. Lectures obligatoires avant rédaction

1. `AGENTS.md` à la racine.
2. `methode\02_checklist_active.md`, `methode\03_synthese_et_rendu.md`, `methode\04_pistes_a_prouver.md`, `methode\07_index_erreurs_predictions.md`, `methode\08_audit_5_derniers_matchs_dynamiques_et_tactique.md`, `methode\09_registre_ligues_eligibles.md`.
3. `acteurs\README.md` puis UNIQUEMENT les fiches `acteurs\` listées dans ta mission (si une fiche n'existe pas, écris-le, ne l'invente pas).
4. La fiche modèle de référence : `evaluations\dimanche_2026_11_29_avant_15h_prematch_v3\01_udinese_vs_fiorentina.md`.

## 2. Données du match

Tout est dans `evaluations\jeudi_2026_12_10_prematch_v3\`, préfixé par `<NN>_<slug>` :
- `data_prematch\facts_<NN>_<slug>.txt` (saisons complètes des 2 équipes, onze connu, météo, arbitre, profil 1re MT)
- `data_prematch\boussoles_<NN>_<slug>.md` (boussole 2 passes + corners)
- `data_prematch\summary_<NN>_<slug>.json` (détail par match ; interroge-le par scripts ciblés plutôt que de tout lire)
- `data_prematch\bundles\<NN>_<slug>.md` (pack 22 métriques, 5 onglets ; les 5 fiches sont déjà dans `fiches_pack\`)
- `data_prematch\local_press\<NN>_<slug>.md` (presse locale)
- `planches\<NN>_<slug>_01_faits_et_tendances.png` à `_05_pression_exterieur.png` : OBLIGATOIRE, ouvre les 5 images avec le tool read
- `planches\<NN>_<slug>_06_boussole_scores.png` et `_07_indice_niveau.png` : les 2 planches visuelles à lier aussi en pilules cliquables
- `planches\passing_networks\<equipe>\` : lis au moins `moyenne_6_matchs.md` et `M-1`/`M-2` des deux équipes
- `players_to_watch\<NN>_<slug>\fiche_1_top_rated.md` à `fiche_5_chance_creators.md` (5 fiches)

## 3. Structure canonique obligatoire (non compressée)

En-tête complet (compétition + contrôle d'éligibilité, date UTC, stade + trajet + météo horaire + arbitre, état des groupes/compositions, liens vers les 7 planches, les 5 fiches du pack, les 5 fiches Joueurs à surveiller et les réseaux de passes, mention Double-Aveugle) ; `## 0. Lecture d'entraîneur` ; `## 1. Check-list Active (7 Principes causaux prouvés)` avec 7 sous-sections `### Ligne 1` à `### Ligne 7` séparées (État du signal + Preuve factuelle chacune) ; `## 2. Pistes à l'essai appliquées` ; `## 3. Audit des 5 derniers matchs, tri des dynamiques et Analyse Tactique` (A décryptage M-1/M-2 en priorité, B tableau CONTINUENT vs S'ARRÊTENT, C tactique en 3 volets dont partage exact des buts par phase de jeu) ; `## 4. Garde-fou contre le lissage, Verrous 1 et 2, Boussole statistique et Note de lisibilité (/ 10)` (Verrou 1 avec test symétrique Occasions ≠ Buts, Verrou 2 avec Score 2e MT = Score Final − Score 1re MT, Boussole 2 passes, Note A et Note B avec ses 4 lignes) ; `## 5. Synthèse finale` (Scénario probable, Conclusion logique, Points de fragilité et angles morts, Estimation de bon sens sur 10 matchs) ; `## En bref (TL;DR)` avec les 4 points obligatoires ; signature finale `[SubQ Savant 1.4 Free — OpenCode]` tout en bas.

## 4. Règles de fond

- **Chaque chiffre avec sa cause** : ce qui le produit, contre qui il a été obtenu, et si cette cause est encore là ce soir. Une série nue est interdite ; une habitude n'est pas un mécanisme (Cause n°19) : écris son moteur et la condition qui la ferait cesser.
- **Sépare création et conversion** : une prédiction de but appuyée sur la seule création est refusée.
- **Distributions** : croise buts marqués ET encaissés, par mi-temps, dans la colonne Domicile pour le receveur et Extérieur pour le visiteur ; n'efface jamais le but adverse sans preuve ; porte ET stricte pour le 0 - 0 à la pause.
- **Variantes de score** : uniquement si une cause déjà écrite dans la fiche nomme le scénario alternatif ; sinon un seul score. Interdiction des variantes « loterie » (« si le match s'emballe »).
- **Le scénario d'abord, la note ensuite** : pas d'effet fixé d'avance.
- **Si la Note B reste sous 6.0 après analyse honnête**, écris « Aucune prédiction causale suffisamment lisible » et explique le conflit ; n'invente jamais une prédiction.
- **Compositions** : à cette heure (avant H-1), il n'y a AUCUN onze officiel. Le bloc lineup du pack peut être un dernier onze connu (lastStarting11), pas la composition du jour. Écris « composition officielle : null / statut avant H-1 », analyse les équipes attendues (Piste 35) et liste les conditions H-1 à revérifier. En Saudi Pro League et en Premier League égyptienne, le onze officiel n'arrive quasiment qu'au coup d'envoi.
- **Double-Aveugle strict** : aucune cote, aucun bookmaker, aucun conseil de pari ; n'ouvre jamais de dossier/fichier de marché.
- **Score toujours domicile - extérieur**, à la pause comme à la fin.
- Style : français naturel et fluide, paragraphes humains, chiffres de preuve entre accents graves, zéro jargon de code, zéro symbole grec. Fiche complète et sérieuse, jamais condensée (viser 180 à 260 lignes).
