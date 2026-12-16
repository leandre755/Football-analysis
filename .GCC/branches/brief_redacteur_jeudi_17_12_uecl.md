# Brief rédacteur de fiche pré-match — campagne jeudi `17/12/2026` — Ligue Conférence, 6e journée (UECL_Lot2 et UECL_Lot3)

Tu rédiges UNE fiche d'analyse pré-match complète en français dans le dépôt `/home/claude/football-analysis`. Écris uniquement le fichier de ta fiche (chemin donné dans la mission) ; ne modifie aucun autre fichier, jamais `acteurs/` (le coordinateur s'en charge) ni `methode/`, ni `.GCC/`. Pas de commit, pas de push. N'utilise aucun outil `mcp__hearthbot__`.

## 1. Lectures obligatoires avant rédaction (en entier)

1. `AGENTS.md` et `CLAUDE.md` à la racine.
2. `methode/02_checklist_active.md`, `methode/03_synthese_et_rendu.md`, `methode/04_pistes_a_prouver.md`, `methode/07_index_erreurs_predictions.md`, `methode/08_audit_5_derniers_matchs_dynamiques_et_tactique.md`, `methode/09_registre_ligues_eligibles.md`.
3. `acteurs/README.md` puis toutes les fiches de `acteurs/{equipes,joueurs,entraineurs,arbitres}/` qui correspondent aux deux équipes, aux deux entraîneurs, aux joueurs clés et à l'arbitre (cherche-les toi-même par nom avec grep ; si une fiche n'existe pas, écris-le, ne l'invente pas).
4. La fiche modèle de référence : `evaluations/dimanche_2026_11_29_avant_15h_prematch_v3/01_udinese_vs_fiorentina.md`.

## 2. Données du match

Tout est dans `evaluations/jeudi_2026_12_17_uecl_prematch_v3/<LOT>/` (`<LOT>` = `UECL_Lot2` ou `UECL_Lot3`, donné dans ta mission), préfixé par `<NN>_<slug>` :
- `MANIFEST_COLLECTE_2026-12-17_<Lot2|Lot3>_ConferenceLeague.md` (coup d'envoi UTC, éligibilité)
- `data_prematch/facts_<NN>_<slug>.txt`, `boussoles_<NN>_<slug>.md`, `summary_<NN>_<slug>.json` (interroge-le par petits scripts ciblés), `compos_matchs_precedents_<NN>_<slug>.md`, `phases_and_rest_2026-12-17_<Lot>_ConferenceLeague.json`
- `data_prematch/bundles/<NN>_<slug>.md` (pack 22 métriques, 5 onglets ; si le .md est tronqué, lis l'onglet complet dans le .xlsx)
- `data_prematch/local_press/<NN>_<slug>.md` (presse nettoyée ; ignore toute entrée `CONTENU_MARCHE_MASQUE`)
- `planches/<NN>_<slug>_01_faits_et_tendances.png` à `_05_pression_exterieur.png` : OBLIGATOIRE, ouvre-les avec l'outil Read (non versionnées, lie-les quand même par leur chemin relatif `<LOT>/planches/...`)
- `players_to_watch/<NN>_<slug>/fiche_1_top_rated.md` à `fiche_5_chance_creators.md`
- Absents de ce pack : réseaux de passes, planches `06`/`07`, `fiches_pack/`. Écris-le à `null` là où la structure les demande.

**Même compétition, journée précédente (`10/12/2026`, 5e journée)** : pour chaque équipe qui a joué en Ligue Conférence le `10/12`, lis sa fiche pré-match dans `evaluations/jeudi_2026_12_10_uel_uecl_prematch_v3/` et sa reverse dans `evaluations/reverse_analyse_jeudi_2026_12_10_uel_uecl/` (cherche par nom de club). C'est la même compétition (Ligne 3 respectée) : utilise le réel du `10/12` pour l'audit `M-1`, et les erreurs relevées par la reverse pour ne pas les répéter.

**Éligibilité** : la Ligue Conférence est une compétition éligible (registre 09, section C). Quand le manifeste marque « échantillon court » (moins de `6` matchs ou de `3` sur le terrain du jour), suis la décision du mainteneur du `10/12/2026` : analyse quand même, écris en tête « échantillon court assumé sur décision du mainteneur (`10/12/2026`) - lecture fragile » avec les comptes exacts, et tiens-en compte dans la Note B. N'importe jamais de chiffres de championnat pour boucher le trou (Ligne 3).

**Fin de phase de ligue** : c'est la dernière journée. Si le classement de la phase de ligue est dans le pack ou la presse, lis l'enjeu réel de chaque équipe (qualifiée, barrages, éliminée) comme une cause possible de plan de jeu ou de rotation, jamais comme une thèse de motivation gratuite (Ligne 3, réflexe 3) : il faut une preuve concrète (onze annoncé, déclaration de l'entraîneur, rotation du week-end).

## 3. Structure canonique obligatoire (non compressée)

Celle de `methode/03_synthese_et_rendu.md` et de la fiche modèle : en-tête complet (compétition + contrôle d'éligibilité, date UTC, stade + météo + arbitre, état des compositions, liens vers planches et fichiers du pack, mention Double-Aveugle) ; `## 0. Lecture d'entraîneur` ; `## 1. Check-list Active (7 Principes causaux prouvés)` avec 7 sous-sections `### Ligne 1` à `### Ligne 7` séparées ; `## 2. Pistes à l'essai appliquées` ; `## 3. Audit des 5 derniers matchs, tri des dynamiques et Analyse Tactique` (M-1/M-2 en priorité, tableau CONTINUENT vs S'ARRÊTENT, tactique en 3 volets dont le partage des buts par phase de jeu) ; `## 4. Garde-fou contre le lissage, Verrous 1 et 2, Boussole statistique et Note de lisibilité (/ 10)` (Verrou 1 test symétrique Occasions ≠ Buts, Verrou 2 Score 2e MT = Score Final − Score 1re MT, Note A et Note B avec ses 4 lignes) ; `## 5. Synthèse finale` (4 blocs) ; `## En bref (TL;DR)` avec les 4 points obligatoires ; signature finale exacte `[modèle non exposé — Claude Code]` tout en bas.

## 4. Règles de fond

- **Chaque chiffre avec sa cause** : (1) ce qui le produit, (2) contre qui il a été obtenu, (3) si cette cause et ce profil d'adversaire sont là ce soir. Sinon réécris ou retire le chiffre et retravaille la note ou le score qui reposait dessus. Une habitude n'est jamais un mécanisme (Cause n°19).
- **Création et conversion dans deux phrases distinctes** : une prédiction de but, un nombre de buts ou une note appuyés sur la seule création sont refusés.
- **La note mesure la facilité de réalisation et la fluidité du scénario actuel** ; quand les données changent, on change la prédiction, on ne baisse pas la note par réflexe.
- **Distributions** : croise buts marqués ET encaissés, par mi-temps, colonne Domicile pour le receveur et Extérieur pour le visiteur ; porte ET stricte pour le 0 - 0 à la pause (Piste 29).
- **Variantes de score** uniquement si une cause déjà écrite nomme le scénario alternatif.
- **Si la Note B reste sous 6.0**, écris « Aucune prédiction causale suffisamment lisible » et explique le conflit.
- **Compositions** : aucun onze officiel avant H-1. Le onze du pack est un dernier onze connu. Écris « composition officielle : null / statut avant H-1 » et liste les conditions H-1 à revérifier.
- **Double-Aveugle strict** : aucune cote, aucun bookmaker, aucun conseil de pari.
- **Score toujours domicile - extérieur**. Avant de signer, fais la passe de contrôle du chiffre de CLAUDE.md §3.
- Style : français naturel, paragraphes humains, chiffres entre accents graves, zéro jargon de code. Fiche complète, jamais condensée (viser 180 à 260 lignes).

## 5. Ce que tu renvoies au coordinateur (dernier message)

1. Le chemin de la fiche.
2. Une ligne : heure UTC | match | prédiction principale | Note B | score MT | score final.
3. Les faits datés réutilisables pour `acteurs/` (équipes, joueurs avec poste exact, entraîneurs, arbitre), en puces courtes, sans aucune cote.
