# Execution Plan: Réanalyse pré-match v3 du Samedi 28/11/2026 (Ligue par Ligue, 25 matchs)

## 📋 Target Invariant & Pre-requisites
- **Target Invariant**:
  1. Les dossiers scellés `evaluations/weekend_2026_11_28_29_prematch/` (`v1`), `evaluations/weekend_2026_11_28_29_prematch_v2/` (`v2`) et le dépôt `/NERURAL-BET` restent `100 %` intacts (`0` fichier modifié).
  2. Toute fiche `v3` dans `evaluations/samedi_2026_11_28_prematch_v3/` est rédigée en Double-Aveugle strict (`0` cote, `0` vocabulaire de pari, `0` acronyme interdit) **uniquement après** génération et lecture visuelle des `3` planches PNG `prematch_visuals.py` + des `2` planches `pressure_curves.py`, **création de l'audit concret des `5` derniers matchs (`priorité maximale aux 2 plus récents`, décryptage des matchs suspects, tri explicite des dynamiques qui continuent vs qui s'arrêtent, et analyse tactique + duels `1`-contre-`1` selon `methode/08_audit_5_derniers_matchs_dynamiques_et_tactique.md`)**, collecte de la presse locale fraîche (`Piste 14`), vérification des groupes convoqués / arbitres / continuité des titulaires défensifs sur toute la saison (`Ligne 6`, `Piste 1` & `Piste 8`), contrôle du mirage défensif hors cadre (`Ligne 5`), des `18` pistes (`Pistes 1` à `18`), des **`3` verrous de `methode/03_synthese_et_rendu.md` (`pourquoi N buts et pas N-1/N+1`, `Score 2e MT = Score Final - Score MT`, et sous-agent de revue consacré à `100 %` à la consistance analytique et aux omissions — zéro plomberie fichiers/SHA qui reste gérée par script Python)** et des `8` pièges de `methode/07_index_erreurs_predictions.md`.
  3. Validation interactive avec le mainteneur à la fin de chaque championnat avant de passer au suivant.
- **Pre-requisites**: `.venv` Python `3.12`, `prematch_visuals.py`, `pressure_curves.py`, `local_press.py`, `methode/01..08`.

## 🛠️ Step-by-Step Sequence

### Step 1: La Liga (`4` matchs — `09` Betis–Rayo `13:00`, `10` Málaga–Athletic `15:15`, `11` Elche–Atlético `17:30`, `12` Real Madrid–Alavés `20:00`)
- [x] **Action**: Générer les `12` PNG `prematch_visuals.py` + `8` PNG `pressure_curves.py` sous `evaluations/samedi_2026_11_28_prematch_v3/planches/`, extraire les données complètes `< cutoff_utc` + presse espagnole + convoqués/arbitres, inspecter visuellement les `12` planches statistiques, rédiger `09..12_*.md` + `SYNTHESE_01_LALIGA_V3.md` et sceller leurs empreintes avant `13:00 UTC`.
- [x] **Verify**: Vérification visuelle des PNG, contrôle automatique des liens/termes interdits/horodatages et intégrité de `v1`, `v2` et `/NERURAL-BET`.
- **Verification Proof**:
```text
SEALED_UTC=2026-11-28T07:52:42.351340+00:00 | mds=5 | pngs=20 | bad_pngs=[] | bad_links=[] | bad_acrs=[]
NERURAL-BET git status --short : clean (0 modified files)
```

### Step 2: Serie A (`3` matchs — `13` Frosinone–Parme `14:00`, `14` Torino–Lazio `17:00`, `15` Inter–Genoa `19:45`)
- [x] **Action**: Générer `9` PNG statistiques + `6` PNG pression, presse italienne + convoqués/arbitres + audit des `12/12` feuilles défensives et des mi-temps, rédiger `13..15_*.md` + `SYNTHESE_02_SERIE_A_V3.md`.
- [x] **Verify**: Contrôle visuel + recalibrage `#15 Inter – Genoa` (`1-1` MT / `3-1` Fin) + script liens/termes/sceaux avant `14:00 UTC`.
- **Verification Proof**:
```text
RESEALED_UTC=2026-11-28T10:09:42.854197+00:00 | mds=4 | pngs=15 | bad_links=[] | bad_acr=[] | bad_odds=[] | missing_pistes={} | nb_dirty=''
```

### Step 3: Bundesliga (`5` matchs — `16` Hambourg–Bayern, `17` Mayence–Union, `18` Cologne–Elversberg, `19` Paderborn–Schalke `14:30`, `20` Stuttgart–Francfort `17:30`)
- [x] **Action**: Générer `15` PNG statistiques + `10` PNG pression, presse allemande + convoqués/arbitres + continuité saisonnière des titulaires défensifs/gardiens, rédiger `16..20_*.md` + `SYNTHESE_03_BUNDESLIGA_V3.md` avec Verrous `1` & `2` (`pourquoi N buts` + `Score Final - Score MT`).
- [x] **Verify**: Sous-agent de revue `100 %` consistance de l'analyse & omissions (`Verrou 3`, `2` passes `16642dca-9a8e-4895-b9ca-fd2d33c98a7f`) + oracle factuel (`37/37`) + script Python rapide pour liens/termes/sceaux avant `14:30 UTC`.
- **Verification Proof**:
```text
FACT_ORACLE_RESULT: checked=37 | errors=[]
SEALED_UTC=2026-11-28T11:45:10.055130+00:00 | mds=6 | pngs=25 | bad_pngs=[] | bad_links=[] | bad_acr=[] | bad_odds=[] | bad_greek=[] | missing_pistes={} | nb_dirty=''
INDEPENDENT_VERIFIER (16642dca-9a8e-4895-b9ca-fd2d33c98a7f, 2 passes): 5 analytical recalibrations + 3 factual micro-fixes applied & verified 1-to-1
```

### Step 4: Premier League (`3` matchs — `01` Man Utd–Brentford, `02` Leeds–Coventry `15:00`, `03` Ipswich–Aston Villa `17:30`)
- [x] **Action**: Générer `9` PNG statistiques + `6` PNG pression, presse anglaise + convoqués/arbitres + continuité des titulaires, rédiger `01..03_*.md` + `SYNTHESE_04_PREMIER_LEAGUE_V3.md` avec Verrous `1` & `2` *(directive mainteneur `12:41 UTC` : protocole `methode/08` appliqué à partir des prochaines prédictions — Étapes `5` Écosse et `6` Ligue 1)*.
- [x] **Verify**: Sous-agent de revue `100 %` consistance de l'analyse & omissions (`a582931b-fcce-4c1b-9d6c-97154620b7cd`) + recalibrage `#01` (`Manchester United encaisse au moins un but`) + oracle factuel (`21/21`) + scellement avant `15:00 UTC`.
- **Verification Proof**:
```text
FACT_ORACLE_RESULT: checked=21 | errors=[]
SEALED_UTC=2026-11-28T12:47 UTC | mds=4 | pngs=15 | bad_pngs=[] | bad_links=[] | bad_acr=[] | bad_odds=[] | bad_greek=[] | missing_pistes={} | nb_dirty=''
```

### Step 5: Scottish Premiership (`5` matchs — `28` Rangers–Falkirk, `29` Aberdeen–Dundee, `30` Dundee Utd–St Johnstone, `31` St Mirren–Kilmarnock `15:00`, `32` Motherwell–Hibernian `17:45`)
- [x] **Action**: Générer `15` PNG statistiques + `10` PNG pression, presse écossaise + convoqués/arbitres + continuité des titulaires, **fiche/section des `5` derniers matchs (`priorité aux 2 plus récents`, matchs suspects, dynamiques, tactique selon `methode/08`)**, rédiger `28..32_*.md` + `SYNTHESE_05_SCOTTISH_PREMIERSHIP_V3.md` avec Verrous `1` & `2`.
- [x] **Verify**: Sous-agent de revue `100 %` consistance de l'analyse, des dynamiques, de la tactique & des omissions (`a119cd2c-1e4c-4e69-8839-caf0477cf687`, `Verrou 3`) + recalibrage `#30` (`1-0` MT / `1-1` Fin) et micro-corrections factuelles + oracle (`55/55`) + scellement avant `15:00 UTC`.
- **Verification Proof**:
```text
FACT_ORACLE_RESULT: checked=55 | errors=[]
SEALED_UTC=2026-11-28T13:36:25.981421+00:00 | mds=6 | pngs=25 | bad_pngs=[] | bad_links=[] | bad_acr=[] | bad_odds=[] | bad_greek=[] | missing_pistes={} | nb_dirty=''
RESIDUE_HITS= []
```

### Step 6: Ligue 1 (`5` matchs — `04` Angers–Lens `16:15`, `05` PSG–Lorient, `06` Le Mans–Lille, `07` Nice–Troyes, `08` Le Havre–Strasbourg `19:45`)
- [x] **Action**: Générer `15` PNG statistiques + `10` PNG pression, presse française régionale + groupes convoqués/arbitres + météo horaire GPS + partage jeu courant/CPA + `H-1` officiel `#04`, **audit complet `methode/08` (`M-1..M-5`, matchs suspects, dynamiques, tactique)**, `Piste 5` ligne par ligne et **`Note de lisibilité (/ 10)`**, rédiger `04..08_*.md` + `SYNTHESE_06_LIGUE_1_V3.md` + `SYNTHESE_SAMEDI_25_MATCHS_V3.md` avec Verrous `1` & `2`.
- [x] **Verify**: Sous-agent indépendant `100 %` consistance analytique (`a6bab307-35a3-40d1-80b9-4c5906becab2`, `Verrou 3` — rabotage sévère de `#07` et `#05` à `7.5 / 10` sous réserve `H-1` + corrections factuelles/tactiques) + oracle factuel (`80/80`) + scellement avant `16:15 UTC`.
- **Verification Proof**:
```text
FACT_ORACLE_RESULT: checked=80 | errors=[]
UTC=2026-11-28T16:04:22.877184+00:00 | mds=7 | pngs=25 | bad_pngs=[] | bad_links=[] | bad_acr=[] | bad_odds=[] | bad_greek=[] | bad_plumb=[] | missing_sections={} | nb_dirty=''
SEALED_OK -> evaluations/samedi_2026_11_28_prematch_v3/seal_step6_ligue1.json (32 files) at 2026-11-28T16:04:22.877184+00:00
INDEPENDENT_ANALYTICAL_VERIFIER (a6bab307-35a3-40d1-80b9-4c5906becab2): 2 readability trims (#07 8.5->7.5, #05 8.0->7.5) + factual/tactical fixes verified 1-to-1
```

## ⚠️ Mitigations & Edge Cases
- **Risk**: Homonymes d'équipes sur FotMob ou confusion entre Coupe nationale/Europe et Championnat (`Ligne 3`).
- **Mitigation**: Résolution par ID FotMob vérifié sur le calendrier `28/11/2026` et verrouillage explicite du nom de compétition dans `generate_prematch_visuals_triplet`.
- **Risk**: Absence des onzes officiels `H-1` tôt le matin (`07:40 UTC`).
- **Mitigation**: Extraction des **groupes convoqués officiels (`convocatorias`)**, conférences de presse de veille/jour J, blessés/suspendus confirmés et compositions probables de la presse locale, en signalant honnêtement l'état pré-`H-1` dans chaque fiche.
