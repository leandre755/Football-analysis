# Execution Plan: Coupon Branche B — Lundi 30 Novembre 2026

## 📋 Target Invariant & Pre-requisites
- **Target Invariant**: Frontière Double-Aveugle stricte — zéro cote/probabilité/conseil dans `evaluations/lundi_2026_11_30_prematch_v3/` (Branche A scellée, lecture seule), tout marché/coupon dans `evaluations/lundi_2026_11_30_marche/`. Zéro cote inventée, 100 % des cotes issues des fichiers relevés 1xBet.
- **Pre-requisites**: `methode/06_guide_coupons_marche.md` lu intégralement ; les `13` fiches `v3` scellées avant `H-1` ; collecteur `football_analysis.collectors.cli odds-1xbet` opérationnel (`.venv`).

## 🛠️ Step-by-Step Sequence

### Step 1: Relevé des cotes 1xBet des `4` matchs du soir
- [x] **Action**: collecte `1xBet` pour `catanzaro_avellino`, `espanyol_getafe`, `benfica_famalicao`, `casa_pia_braga` → `.xlsx` + génération de l'oracle `cotes_causales_lundi_2026_11_30.json` et du sous-marché corners `cotes_1xbet_sous_marche_corners.json`.
- [x] **Verify**: `status OK` sur les `4` classeurs, horodatage unique.
- **Verification Proof**:
```text
releve_utc = 2026-11-30T19:18:03Z (classeurs relus à 19:16 UTC, sous-marché corners à 19:18 UTC)
coups d'envoi : #10 19:30, #05 20:00, #12/#13 20:15 UTC → tout relevé STRICTEMENT avant coup d'envoi
source : 1xBet (API LineFeed, referer google.com) — chaîne de repli non nécessaire (1xBet a répondu)
```

### Step 2: Repasse H-1 (compositions probables via presse)
- [x] **Action**: recherche web des onzes probables des `4` matchs.
- [x] **Verify**: coherence avec les leviers des fiches ; notes inchangées.
- **Verification Proof**:
```text
#10 Catanzaro/Avellino : 3-5-2 confirmé des deux côtés (Russo/Cheddira titulaires, Iemmello en doute) → fiche validée
#05 Espanyol/Getafe    : Riedel (suspendu) et Djené (suspendu) absents, Getafe à 6 absents → fiche validée
#12 Benfica/Famalicão  : cadres reposés de retour, Prestianni en doute → POINT DE VIGILANCE conservé
#13 Casa Pia/Braga     : Casa Pia sans André Gomes, Braga au complet → fiche validée
Notes : 7.0 / 7.5 / 7.0 / 7.5 inchangées (toutes >= 7.0)
```

### Step 3: Rédaction du livrable `COUPONS_LUNDI_30_NOV_2026.md`
- [x] **Action**: `evaluations/lundi_2026_11_30_marche/COUPONS_LUNDI_30_NOV_2026.md` selon la structure §3 du guide `06`.
- [x] **Verify**: `4` sections obligatoires présentes (tableau, cote combinée + lien PNG, zéro répétition, matchs écartés, points H-1).
- **Verification Proof**:
```text
1 seul coupon (High-Risk, 4 paris) — pas de coupon Sûrs : seulement 2 matchs à 7.5/10 (minimum 3 requis)
sélections : #10 BTTS Oui 1.63 | #05 Under 2.5 1.64 | #12 Corners Over 10.0 1.76 | #13 BTTS Non 1.669
cote combinée citée : 7.8524
```

### Step 4: Vérification chiffrée par script (règle 5 du guide `06`)
- [x] **Action**: `C:\Users\OmniM\AppData\Local\Temp\opencode\verify_coupon_lundi.py`
- [x] **Verify**: `29` contrôles, `0` échec.
- **Verification Proof**:
```text
[PASS] 4 paris extraits du Markdown -- obtenus=4
[PASS] #10/#05/#12/#13 cote Markdown == cote oracle == cote du fichier releve
       (catanzaro_avellino.xlsx BTTS/Oui=1.63 ; espanyol_getafe.xlsx Over/Under/Under 2.5=1.64 ;
        JSON corners 'Over 10'=1.76 ; casa_pia_braga.xlsx BTTS/Non=1.669)
[PASS] Produit combiné cité == produit exact -- cite=7.8524 calcule=7.8524 (brut=7.852364608)
[PASS] Seuil cote >= 1.60 -- min=1.63
[PASS] Notes >= 7.0 -- [7.0, 7.5, 7.0, 7.5] ; 4 paris dans la fourchette 4-10
[PASS] Aucun match en double ['10','05','12','13'] ; aucune selection en double
[PASS] Aucune fiche Branche A modifiee apres le releve -- 0 octet bouge
       (14 fiches SHA-256 tronqués horodatés 08:44–16:02 UTC, tous antérieurs au relevé 19:18 UTC)
RESULTAT : TOUS LES CONTROLES SONT PASSES (0 echec)
```

### Step 5: Visuel PNG `1600 px` + contrôle automatique de troncature
- [x] **Action**: `make_coupon_png.py` → `coupon_1_high_risk_lundi_30_nov.png`
- [x] **Verify**: assertions de largeur/hauteur de texte dans le script + lecture visuelle de l'image.
- **Verification Proof**:
```text
1er essai : AssertionError tableau trop large : 1720 (limite 1520) → colonnes resserrées (56/80/330/370/100/330/254 = 1520)
2e essai : PNG 1600x962 mais texte TRONQUÉ dans "Risque principal" (constaté à l'ouverture visuelle)
          → textes resserrés + row_h 150→190 + assertions automatiques (multiline_textbbox)
3e essai : OK 1600x1122, 0 débordement, lecture visuelle : aucun texte tronqué ni superposé
```

### Step 6: Revue indépendante Verrou 3 (sous-agent non-auteur)
- [x] **Action**: sous-agent `ses_dd207daa7ffep2SJn4B5Yu0eQW` — audit `1-to-1`, cohérence causale, sections guide, frontière Double-Aveugle, français, PNG.
- [x] **Verify**: verdict `PASS` requis avant annonce de fin.
- **Verification Proof**:
```text
1er passage : FAIL (3 bloquantes A1/A2/A3 + 7 mineures M1-M7)
  A1 diffide Antonini invente → supprime
  A2 80%/67% mal attribues → corrige
  A3 Braga au complet faux → corrige
Corrections appliquees + PNG regenere + verification 29/29 PASS
2e passage : PASS (0 anomalie restante, bloquante ou mineure)
  Cotes 4/4 identiques a l'oracle, produit 7.8524 exact, seuil 1.60, 0 doublon
  PNG 1600x1122 lisible, 0 troncature ni superposition
  Francais : aucune coquille, italianisme ni jargon brut
```

## ⚠️ Mitigations & Edge Cases
- **Risk**: `1xBet` indisponible au moment du relevé.
- **Mitigation**: chaîne de repli du guide `06` (`Unibet`/`Bwin` via FotMob, `Pinnacle`, `Bet365`, `22Bet`/`Melbet`) — non déclenchée, `1xBet` a répondu.
- **Risk**: match commencé au moment du relevé → cote invalide en pré-match.
- **Mitigation**: relevé figé à `19:18:03` UTC ; les `7` matchs `16:00`–`18:00` UTC et leurs cotes sont écartés d'office et listés dans la section « Matchs volontairement écartés ».
- **Risk**: ligne corners `Over 10.0` exactement sur la limite.
- **Mitigation**: `Over 9.5 = 1.59 < 1.60` (sous le seuil) donc non retenu ; risque honnêtement documenté dans la fiche du coupon.
- **Risk**: Prestianni en doute → production de corners Benfica abaissée.
- **Mitigation**: point de contrôle `H-1` explicite pour retirer la ligne `#12` si rotations offensives confirmées.
