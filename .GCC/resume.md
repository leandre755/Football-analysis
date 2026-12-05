# Session Handoff

## 🎯 Functional Outcome & Task Reality
- **Requested Task**: reverse-analyses des matchs terminés du vendredi `04/12/2026`, amélioration de la fiabilité des prédictions avec une note qui reflète l'irrégularité réelle, puis (« Oui, fais-le ») jugement critère par critère et piste par piste.
- **Functional Status**: `31/31` fiches et synthèse livrées ; critères et pistes jugés sur les `29` fiches de championnat. Le gain de la nouvelle `Note B` n'est pas démontré.
- **Behavioral Proof**: prédiction principale `19/29` (habituel 64 %) ; critères `60/28/26`, pistes `79/58/66` (juste / à affiner / trompeur). Détail : Runs 85-87 de `branches/test.md`.

## ⚡ Technical Diffs / Atomic Modifications
- **Branche**: `analysis/reverse-04-12-notation`, commitée et proposée en PR vers `main` le `05/12` à la demande du mainteneur (aucune image). Le diff contient aussi des changements antérieurs d'autres agents (`.GCC/`, `methode/01-07` : retrait des baisses automatiques ; signature des fiches `#02`/`#03`).
- **Bilans**: `evaluations/reverse_analyse_vendredi_2026_12_04/` (31 fiches, `SYNTHESE_REVERSE_ANALYSE_VENDREDI_04_12.md`, `data_postmatch/`). Les scripts qui les ont générés sont dans un dossier temporaire de session, hors dépôt : modifier les fichiers directement.
- **Méthode**: `methode/03`, `01`, `05`, `06`, `07`, `04` (observations du 04/12), `README.md`.
- **Outil**: `src/football_analysis/collectors/sport/reference_rates.py` + `tests/unit/test_reference_rates.py`.
- **Mémoire**: `acteurs/` enrichie le 04/12 puis corrigée le 05/12 (absents, arbitre).

## 🛠️ Static Codebase Health
- **Verification Command Run**: `.venv\Scripts\python.exe -m pytest tests/unit -q`.
- **Linter/Compiler Status**: `58 passed` ; aucun code modifié le 05/12.

## 🚧 Unfinished Work & Technical Failures
- **Réglé le `05/12`**: `methode/03` aligné sur la définition de la `Piste 22` ; variantes de score écrites seulement avec leur condition ; statistiques de production distinguées des caractéristiques de style (`methode/01`, `03`, `07`) ; philosophie « une enquête, pas une dissertation » écrite dans `methode/01`, `CLAUDE.md` et `AGENTS.md` (accord explicite, texte confirmé par le mainteneur).
- **À trancher par le mainteneur**: un événement très fréquent (`2` buts ou plus, 79 %) atteint presque `8/10` par la seule habitude et devient prioritaire en coupon.
- **Défauts connus (repris d'une passation précédente, non revérifiés)**: fichiers erronés du pack `#25` ; appels incorrects dans `one_shot_match.py` ; téléchargement historique par slug ; plantage du collecteur protégé quand `content["stats"]` est `None` ; géolocalisations erronées.
- **Autre défaut préexistant**: `acteurs/joueurs/bartosz_frankowski.md` est un arbitre mal rangé.
- **Limites**: aucune cote ni conseil de pari en Branche A ; ne pas ouvrir `evaluations/vendredi_2026_12_04_marche/`. Ne pas modifier `AGENTS.md`, `.GCC/PROTOCOL.md`, `match_stats_bundle/` ou `/NERURAL-BET`.

## 👉 Handover Directives for the Next Agent
1. **Target File**: `evaluations/reverse_analyse_vendredi_2026_12_04/SYNTHESE_REVERSE_ANALYSE_VENDREDI_04_12.md` (sections 6 et 10).
2. **Immediate Action**: préparer la prochaine campagne avec les 4 lignes de la Note B écrites avant les matchs, l'effet vérifiable de chaque piste et le statut exact des absents.
3. **Verification Command**: `.venv\Scripts\python.exe -m pytest tests/unit -q`, puis relecture indépendante après la dernière modification.

`[Claude Sonnet 5.5 — Claude Code]`
