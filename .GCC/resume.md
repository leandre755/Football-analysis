# Session Handoff

## 🎯 Functional Outcome & Task Reality
- **Requested Task**: demande du mainteneur (`26/12/2026`, `17 h 14` UTC) : une demande de fusion qui ajoute au dépôt les fiches et reverses du canal Claude Duet copiées sur Drive (campagnes du `13/12` au `27/12`), rangées logiquement ; faire les reverses manquantes ; mettre à jour `methode/03`, `methode/04`, `methode/07` et ce fichier après les reverses.
- **Functional Status**: SUCCESS, sauf la reverse de Crystal Palace – Arsenal (`27/12`), match pas encore joué au moment du travail.
- **Behavioral Proof**: `agregat_campagne.py --reverse evaluations/reverse_analyse_samedi_2026_12_26 --label "samedi 26/12"` : `5` matchs, `2 / 5` prédictions réussies, `3 / 5` pauses exactes, `0 / 5` score final exact, Cause n°21 `2` ; `verser_registre_au_carnet.py` : `60` prédictions du canal versées (`13/12` : `18 / 19`, `15/12` : `10 / 13`, `16/12` : `4 / 5`, `17/12` : `18 / 23`) ; carnet de calibration à `280` prédictions, `72 %` de réussite pour `71 %` annoncés, pouvoir de tri `0,46`.

## ⚡ Technical Diffs / Atomic Modifications
- **PR #2 mergée (`26/12/2026`) + réconciliation locale (`15/12` Drive / Claude Duet)** :
  - `methode/02_checklist_active.md` (Ligne 4 même profil), `methode/03_synthese_et_rendu.md` (`Note B` à `5` lignes, section `## 6` conditions, fourchettes + `3` scores probables, cohérence fiche → score, verrou de conversion, « la fiche savait », et capitalisation `11`–`16/12` synchronisée), `methode/04_pistes_a_prouver.md` (`Piste 37` verrou de conversion + `Piste 38` menace croisée CPA renumérotée), `methode/05_protocole_reverse_analyse.md` (bilan fixe, `vu_dans_fiche`), `methode/06_guide_coupons_marche.md` (`3` filtres d'entrée), `methode/07_index_erreurs_predictions.md` (`Cause n°21` « La fiche savait » + `Causes n°22` à `n°26` renumérotées sans doublon).
  - `evaluations/outils_reverse/scripts/carnet_calibration.py` & `agregat_campagne.py` (calibrage cumulé + corrections : `ht` absent non compté comme `0 - 0`, palier `< 6,0`, négations dans `type_evenement`, `frequence is not None`).
  - `evaluations/etude_calibration_2026_12_15/` (étude + données) et import Google Drive (`95` fichiers `evaluations/` du `11` au `16/12`, `acteurs/`). `[Gemini 4 Hydrogen (Medium) — Antigravity]` + `[Gemini Neon (Medium) — Antigravity]`
- **File**: `evaluations/reverse_analyse_samedi_2026_12_26/` (nouveau) — `5` reverses complètes (`01` à `05`), `SYNTHESE_REVERSE_ANALYSE_SAMEDI_26_12.md`, `_resume_batch_samedi26.json`, `data_previsions/` (prédictions et agrégat), `data_resultats/` (scores).
- **File**: dossiers importés du canal, recopiés sans réécriture, chacun avec un `README.md` : `reverse_analyse_dimanche_2026_12_13/` (`21`), `reverse_analyse_mardi_2026_12_15/` (`14`), `reverse_analyse_mercredi_2026_12_16/` (`5`), (la fiche mixte analyses + coupon du `16/12` n'est pas recopiée : `main` l'a déjà dans `mercredi_2026_12_16_prematch_v3/`), `jeudi_2026_12_17_prematch_v3/` (INDEX + `5` championnats + `18` Ligue Conférence), `reverse_analyse_jeudi_2026_12_17/` (`23`), `samedi_2026_12_26_prematch_v3/` (`5`, liens réécrits en chemins relatifs du dépôt), `samedi_2026_12_26_marche/` (coupon), `dimanche_2026_12_27_prematch_v3/` (`1`).
- **File**: `evaluations/SUIVI_DES_REVERSES.md` (copie à jour du registre du canal, qui remplace l'ancienne copie de `main` où tout était « en attente » ; lignes de coupon retirées, ajouts du `26/12`, table de correspondance des chemins).
- **Fusion avec `main` (`8c25b4b`)** : conflits résolus en gardant les deux côtés (`04`, `07`, `test.md`, `resume.md`) ; la piste du partage du ballon devient la `Piste 39`, car `main` a déjà une `Piste 38` (menace croisée sur coups de pied arrêtés) ; dossier `mercredi_2026_12_16_marche/` retiré (doublon) ; liens des `README` vers les fiches d'avant-match des `13/12` et `15/12` arrivées dans `main`.
- **File**: `evaluations/outils_reverse/scripts/verser_registre_au_carnet.py` (nouveau) ; `agregat_campagne.py` : correction du compte Cause n°21 (un `vu_dans_fiche` « non » comptait comme « oui ») ; `carnet_calibration.json|md` regénérés.
- **File**: `methode/03_synthese_et_rendu.md` — Ligne 4 (match de référence choisi aussi sur le partage du ballon) ; §3 : « qui aura le ballon dans le match analysé », voies de but adverses hors de la cause choisie, une phrase de risque par moitié pour « les deux équipes marquent », mesure de la section `## 6` à l'`H-1`.
- **File**: `methode/04_pistes_a_prouver.md` — `Piste 39` créée (partage du ballon inversé) ; observations du `26/12` sous les `Pistes 16`, `17`, `19` ; suivi de la `Piste 37`.
- **File**: `methode/07_index_erreurs_predictions.md` — Cause n°10 (point 5, partage du ballon), Cause n°19 (cas du `26/12`), Cause n°21 (mesure du `26/12`), répertoire (campagnes du canal et du `26/12`).
- **File**: `acteurs/` — `39` fiches (`12` créées, `27` enrichies) : équipes, joueurs, entraîneurs et un arbitre des `5` matchs du `26/12`.

## 🛠️ Static Codebase Health
- **Verification Command Run**: `uv run ruff check evaluations/outils_reverse/scripts/verser_registre_au_carnet.py evaluations/outils_reverse/scripts/agregat_campagne.py`
- **Linter/Compiler Status**: seulement des `E501` (lignes longues) déjà présents dans `agregat_campagne.py` ; nouveau script propre.

## 🚧 Unfinished Work & Technical Failures
- Reverse de Crystal Palace – Arsenal (`27/12`) à faire après le match (registre : « en attente »).
- Collecte des `5` matchs du `26/12` incomplète au sens de `05` (buts attendus absents, statistiques arrêtées à la `74e` et à la `42e` pour deux matchs, aucun chiffre d'ensemble pour Cardiff – Millwall) : commande locale du collecteur dans chaque fiche.

## 👉 Handover Directives for the Next Agent
1. **Target File**: `evaluations/dimanche_2026_12_27_prematch_v3/01_crystal_palace_vs_arsenal.md`
2. **Immediate Action**: après le match, écrire `evaluations/reverse_analyse_dimanche_2026_12_27/01_reverse_crystal_palace_vs_arsenal.md`, son résumé de lot et lancer `agregat_campagne.py` ; à la prochaine campagne, remplir la section `## 6` à l'`H-1` et appliquer la règle « qui aura le ballon » (`03` §3, `Piste 38`).
3. **Verification Command**: `python3 evaluations/outils_reverse/scripts/carnet_calibration.py`
4. **Ensuite (priorité 2, volet coupes)** : dans `evaluations/coupes/registre_validation.md` (une ligne par match, chaque manche d'un aller-retour sur sa propre ligne), reprendre les play-offs de championnat déjà reversés (paire de Liguilla `Monterrey – Chivas` du `04/12` et `Guadalajara – Monterrey` du `07/12`, demi-finales MLS `80`–`83` du `06/12`, `Rosario Central – Boca Juniors` du `07/12`, et la manche retour `Midtjylland – Copenhague`) ; puis appliquer `R1`–`R6` et la `Piste 43` aux dernières journées de phase de ligue de Ligue des Champions et de Ligue Europa (janvier `2027`), et consigner chaque match de coupe reversé dans le registre. Vérification : `grep -n "R1" methode/03_synthese_et_rendu.md | head`.
   *(Consignes fusionnées le `26/12/2026` : une seule liste de reprise, la reverse de Crystal Palace – Arsenal d'abord.)* [modèle non exposé — Claude Code]

[modèle non exposé — Claude Code (Claude Duet)]

---

## Volet coupes à élimination directe (branche `claude/project-thread-aphkdu`, fusionnée avec `main` le `26/12/2026`)

- **Requested Task**: fiabiliser l'analyse des matchs de coupe à élimination directe (match sec, aller-retour, phase de ligue), demande du mainteneur du `15/12/2026`, propositions acceptées en entier.
- **Functional Status**: SUCCESS (intégration méthode) — validation terrain à venir.
- **Behavioral Proof**: registre rétroactif `evaluations/coupes/registre_validation.md` (`14` fiches rejugées sur la `90e` : `13` de coupe nationale et `Cruz Azul – Toluca`, `10` réussies) ; relecture indépendante Verrou 3 en `5` tours (plafond), chaque tour corrigé et consigné dans `.GCC/branches/test.md` ; les corrections du tour 5 (`1` bloquant, `7` mineurs) ne sont pas re-relues par un tour vierge : pas de zéro défaut final revendiqué.

### ⚡ Technical Diffs / Atomic Modifications
- **File**: `methode/03_synthese_et_rendu.md` — **Scope**: nouvelle sous-section « Règles propres aux matchs à élimination directe (`R1` à `R6`) », statut coupon clarifié (éligibilité inchangée), TL;DR §2 bis (annonces sur la `90e`, `null — observation restreinte`), liste des pistes de la structure canonique.
- **File**: `methode/04_pistes_a_prouver.md` — **Scope**: `Piste 28` découpée en `28a`/`28b`/`28c` ; `Pistes 40` à `44` ajoutées ; précisions sur `26` et `27`.
- **File**: `methode/05_protocole_reverse_analyse.md` — **Scope**: point `6` (juger sur la `90e`, deux lignes règlement/composition, registre, paires aller-retour).
- **File**: `methode/09_registre_ligues_eligibles.md` — **Scope**: tableau des règlements vérifiés le `15/12/2026` en §1.D, renvois `40–44`.
- **File**: `evaluations/coupes/` — **Scope**: `registre_validation.md` et `PROPOSITIONS_COUPES_15_12_2026.md` (nouveaux).
- **File**: reverses `13`, `14`, `56` du `06/12`, `acteurs/` (Wilshere, Cleverley, Cruz Azul), `.GCC/branches/brief_redacteur_coupes.md` — **Scope**: notes de correction et obligations nouvelles.

### 🛠️ Static Codebase Health
- **Verification Command Run**: aucune modification de code ; vérification des liens relatifs par le relecteur Verrou 3.
- **Linter/Compiler Status**: sans objet.

### 🚧 Unfinished Work & Technical Failures
- Règlement de la `DBU Pokalen` (critère d'égalité, but à l'extérieur) non confirmé : la page générale de Wikipédia décrit un format plus ancien. But à l'extérieur en demi-finale de `Coppa Italia` non précisé par la source retenue.
- Date du retour `Midtjylland 3 - 0 Copenhague` (Flashscore) à relire sur la page du match avant de compter ce cas.
- Seuils de sortie du hors coupon : proposés, à confirmer par le mainteneur.

### 👉 Handover Directives for the Next Agent
- Fusionnées dans la liste de reprise principale plus haut (point `4`), le `26/12/2026`.

### Reprise de l'objectif précédent (reverse des `110` matchs)
- Campagnes closes : voir l'historique de `main.md`. Restent possibles : purge des caches des campagnes closes au zéro défaut (sur demande du mainteneur), capitalisation des pistes dans `methode/04` (observations datées, aucune promotion sans Double Preuve).

[modèle non exposé — Claude Code]
