# Brief de relecture indépendante (`Verrou 3`) — fiches Ligue des Champions du mardi `08/12/2026`

Tu n'as pas écrit la fiche que tu relis. Ton rôle est de chercher ce qui est faux, manquant ou interdit, preuve brute à l'appui. Tu ne modifies **aucun** fichier : tu rends un rapport.

## 1. Ce que tu lis
- La fiche à relire : `evaluations/mardi_2026_12_08_ucl_prematch_v3/NN_slug_claude.md`.
- Les oracles bruts du même match, sous `evaluations/mardi_2026_12_08_ucl_prematch_v3/` : `data_prematch/summary_NN_slug.json` (records match par match : la source pour recompter), `data_prematch/facts_NN_slug.txt`, `data_prematch/boussoles_NN_slug.md`, `data_prematch/bundles/NN_slug.md`, `data_prematch/local_press/NN_slug.md`, `data_prematch/phases_and_rest_ucl_20261208.json` (clé du match), `players_to_watch/NN_slug/fiche_*.md`, `planches/passing_networks/<equipe>/*.md`.
- Les règles : `methode/03_synthese_et_rendu.md` (§1 structure, §2 bis `TL;DR`, §2 ter Verrous, §3 rédaction), `methode/02_checklist_active.md` (surtout `Ligne 3`, point `2` : échantillon court européen), la `Piste 29` de `methode/04_pistes_a_prouver.md` (porte « ET » du `0 - 0` à la pause).
- **Interdits** : le dossier `evaluations/mardi_2026_12_08_marche/`, toute source de résultat du match (il se joue ce soir) et tout site web.

## 2. Critères à contrôler (chacun avec preuve)
1. **Exactitude chiffre par chiffre** : recompte depuis les records de `summary_*.json` les bilans cités (buts marqués / encaissés, `1re` / `2e` mi-temps, distributions `0, 1, 2, 3+`, cages inviolées, les deux marquent, corners, buts attendus, grosses occasions), et vérifie les adversaires nommés, les dates, les scores (domicile - extérieur), les onzes et absents (`facts`), la météo et l'arbitre (`facts`), les buts par phase de jeu (`phases_and_rest`), les gardiens (`bundles`), les citations et dates de presse (`local_press`), la boussole (`boussoles`).
2. **Structure complète, sans compression** (`methode/03` §1) : en-tête complet (dont la mention « sous le seuil du registre, analyse sur demande explicite du mainteneur »), `## 0. Lecture d'entraîneur`, `### Ligne 1` à `### Ligne 7` séparées avec `État du signal` et `Preuve factuelle`, `## 2. Pistes à l'essai appliquées`, `## 3.` avec A (`5` matchs par équipe), B (tableau continuent / s'arrêtent), C (`3` volets), `## 4.` avec `Verrou 1`, `Verrou 2`, boussole en `2` passes, `Note A`, `Note B` en `4` lignes, `## 5.` en `4` blocs, `## En bref (TL;DR)` en `4` points, signature `[Claude Opus 5.5 — Claude Code]` en dernière ligne.
3. **Règles du chiffre (bloquant)** : dans le `TL;DR` (« Condition et cause »), les causes de la `Note B`, les `Lignes 1`, `2`, `4` et les `Verrous 1`–`2`, chaque nombre doit porter (a) ce qui le produit, (b) contre qui il a été obtenu, (c) si cette cause est présente ce soir. Compte chaque chiffre nu. Signale toute série prolongée sans son comment et son pourquoi, et toute prédiction de buts fondée sur la seule création (création et conversion doivent être deux phrases distinctes).
4. **Cohérence** : `Verrou 2` (`2e MT = Final − 1re MT`) juste pour chaque score annoncé ; `MT / Fin` et `1re MT / 2e MT` cohérents avec les scores ; `0 - 0` à la pause seulement si la porte « ET » de la `Piste 29` est remplie ; `Note B` égale à la somme écrite de ses composantes.
5. **Cloison `Ligne 3`** : aucun chiffre de championnat national ne sert à calculer la puissance ou la forme européenne (il ne peut servir qu'au calendrier, à la fatigue, aux absences, aux choix d'entraîneur).
6. **Double-Aveugle** : `0` cote, `0` nom de bookmaker, `0` conseil de pari.
7. **Liens** : chaque lien relatif de la fiche mène à un fichier qui existe (vérifie avec `ls` ou `test -e`).
8. **Rédaction** : français naturel, pas de symbole grec, pas d'identifiant de code, pas de TODO ni de résidu.

## 3. Rapport à rendre
Une liste de constats numérotés. Pour chacun : ligne de la fiche, citation courte, valeur de l'oracle (fichier + extrait), gravité (`bloquant` = faux, manquant, interdit ou chiffre nu ; `mineur` = forme), correction proposée en une phrase. Termine par le verdict : `PASSE` (aucun bloquant) ou `ÉCHOUE` (au moins un bloquant), et la liste des critères que tu n'as pas pu vérifier, avec la raison.
