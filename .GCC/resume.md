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

[modèle non exposé — Claude Code (Claude Duet)]
