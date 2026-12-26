# Session Handoff

## 🎯 Functional Outcome & Task Reality
- **Requested Task**: trouver comment rendre les notes plus fiables et les prédictions plus détaillées et plus sûres ; intégrer les `10` propositions validées par le mainteneur le `15/12/2026`, plus la règle P11 « cohérence fiche → score » demandée le même soir.
- **Functional Status**: SUCCESS (règles écrites et outil de bilan testé) ; l'efficacité des règles reste à mesurer sur les `100` prochaines prédictions.
- **Behavioral Proof**: `agregat_campagne.py --reverse reverse_analyse_mercredi_2026_12_09 --sans-carnet` produit la section « Bilan de calibration » (22 prédictions, réussite `64 %` pour `74 %` annoncés, Brier `0.253` contre `0.231`, pouvoir de tri `0.32`) et la comparaison aux réflexes (pause exacte `13.6 %` contre `31.8 %` pour `0 - 0`) ; fichier regénéré remis à l'état commité. `carnet_calibration.py` réécrit `carnet_calibration.md` (`215` prédictions).

## ⚡ Technical Diffs / Atomic Modifications
- **PR #2 mergée (`26/12/2026`) + réconciliation locale (`15/12` Drive / Claude Duet)** :
  - `methode/02_checklist_active.md` (Ligne 4 même profil), `methode/03_synthese_et_rendu.md` (`Note B` à `5` lignes, section `## 6` conditions, fourchettes + `3` scores probables, cohérence fiche → score, verrou de conversion, « la fiche savait », et capitalisation `11`–`16/12` synchronisée), `methode/04_pistes_a_prouver.md` (`Piste 37` verrou de conversion + `Piste 38` menace croisée CPA renumérotée), `methode/05_protocole_reverse_analyse.md` (bilan fixe, `vu_dans_fiche`), `methode/06_guide_coupons_marche.md` (`3` filtres d'entrée), `methode/07_index_erreurs_predictions.md` (`Cause n°21` « La fiche savait » + `Causes n°22` à `n°26` renumérotées sans doublon).
  - `evaluations/outils_reverse/scripts/carnet_calibration.py` & `agregat_campagne.py` (calibrage cumulé + corrections : `ht` absent non compté comme `0 - 0`, palier `< 6,0`, négations dans `type_evenement`, `frequence is not None`).
  - `evaluations/etude_calibration_2026_12_15/` (étude + données) et import Google Drive (`95` fichiers `evaluations/` du `11` au `16/12`, `acteurs/`). `[Gemini 4 Hydrogen (Medium) — Antigravity]` + `[Gemini Neon (Medium) — Antigravity]`

## 🛠️ Static Codebase Health
- **Verification Command Run**: `uv run ruff check evaluations/outils_reverse/scripts/carnet_calibration.py evaluations/outils_reverse/scripts/agregat_campagne.py`
- **Linter/Compiler Status**: seulement des `E501` (lignes longues), déjà présents dans `agregat_campagne.py` avant la modification (`11`).

## 🚧 Unfinished Work & Technical Failures
- Les résumés de lots n'ont pas encore de champ `vu_dans_fiche` : à ajouter par les prochaines reverses (`CONSIGNES_REVERSE_110.md` non modifiées).
- Les fiches déjà écrites des `15/12`, `16/12` et `17/12` ont été rédigées avant ces règles : ne pas les réécrire après coup ; les juger aussi selon les nouvelles règles en reverse, à titre de premier test.

## 👉 Handover Directives for the Next Agent
1. **Target File**: `methode/03_synthese_et_rendu.md` (Note B à `5` lignes, section `## 6`, fourchettes, cohérence fiche → score).
2. **Immediate Action**: appliquer ces règles à la prochaine campagne pré-match ; en reverse, remplir `vu_dans_fiche` et lancer `agregat_campagne.py` (verse au carnet).
3. **Verification Command**: `python3 evaluations/outils_reverse/scripts/carnet_calibration.py`

`[Claude Opus 5.5 — Claude Code]`
