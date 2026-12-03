# Reverse-analyse (`#24`) — York City `4 - 1` Shrewsbury Town

- **Compétition & Date** : `League Two` (`18e` journée) — Mardi `01 décembre 2026`, coup d'envoi `19 h 45` UTC (`LNER Community Stadium`, York).
- **Fiche figée avant coup d'envoi** : [`24_york_city_vs_shrewsbury_town_h1.md`](../mardi_2026_12_01_h1/24_york_city_vs_shrewsbury_town_h1.md) (`Note B = 7,5 / 10` validée à `19 h 10` UTC, `0` cote).
- **Sources brutes post-match** : [`final_results_24_mardi_2026_12_01.json`](data/final_results_24_mardi_2026_12_01.json) et [`events_remaining_8.json`](data/events_remaining_8.json).

---

## 1. Confrontation directe : Prédit (`H-1`) vs Réel (`FT`)

| Repère | Prédit (`H-1`, `19 h 10` UTC) | Réel (`FT`) | Verdict |
| :--- | :--- | :--- | :---: |
| **Mi-temps (`1re` MT)** | `Avantage York City (1 - 0)` | **`2 - 0`** (`Ollie Pearce 9e pen.`, `Josh Stones 43e`) | **ISSUE MT EXACTE (`+1` but)** |
| **Score final (`90'`)** | `Victoire de York City (2 - 0)` *(var. `2 - 1`)* | **`4 - 1`** (`Jay Turner-Cooke 67e csc`, `Isaac Fletcher 81e`, `Ryan Fallowfield 89e`) | **ISSUE EXACTE (`+2` buts locaux)** |
| **`MT / Fin`** | **`V1 / V1`** | **`V1 / V1`** | **EXACT** |
| **`1re MT / 2e MT` séparées** | **`V1 / V1`** (`1 - 0` puis `1 - 0`) | **`V1 / V1`** (`2 - 0` puis `2 - 1`) | **EXACT** |
| **Prédiction causale principale (`7,5 / 10`)** | **Victoire de York City** *(+ `2+` buts devant `Will Brook`)* | **`4 - 1` (`4` buts locaux, `V1 / V1`, `8 - 4` corners)** | **100 % VALIDÉE (TOUTES LIGNES)** |

- **Faits de match clés** : Possession **`59,2 %` – `40,8 %`** · Tirs **`11` (`4` cadrés) – `11` (`4` cadrés)** · Corners **`8 - 4`** · Fautes **`9 - 16`** · Cartons jaunes **`0 - 3`** (`Luca Hoole 49e`, `Michael Golding 66e`, `Isaac Fletcher 85e`) · Cartons rouges **`0 - 0`** · Temps sec (`0,0` mm, rafales modérées `47,9` km/h).

---

## 2. Dissection symétrique (`Cas A` sur le `4 - 1` et le double `V1 / V1` exacts + `Cas B` sur l'ampleur et la sous-évaluation potentielle)

### A. Pourquoi le scénario causal (`V1 / V1`, `2+` buts et victoire nette) a déroulé sans accroc
1. **L'alerte rouge `Ligne 5` sur `Will Brook` (`-6,94` / `-3,11`) a encore frappé de plein fouet** : la statistique de tirs est stupéfiante — **`11` tirs (`4` cadrés) partout**, mais **`4 - 1` au tableau d'affichage** ! Pendant qu'`Alfie McNally` (`+1,30`) n'a cédé qu'une seule fois (`Isaac Fletcher 81e`), `Will Brook` a concédé `3` buts sur `4` tirs cadrés (`Ollie Pearce 9e pen.`, `Josh Stones 43e`, `Ryan Fallowfield 89e`) plus le contre-son-camp de `Jay Turner-Cooke` (`67e`).
2. **Effondrement du onze figé à `10/11` sur `3` matchs (`Piste 5` + `Piste 25`)** : malgré ses déclarations publiques la veille, `Gavin Cowan` a reconduit `10/11` titulaires et encaisse un **`3e` revers lourd consécutif (`1 - 4`, `1 - 3`, `1 - 4`, soit `11` buts pris en `3` matchs !)**.
3. **Validation chirurgicale de `Piste 21b` et `Piste 21a`** :
   - **`Josh Stones`** (`+1,52` de qualité de frappe, `9/10` cadrés sans marquer avant le match) a logiquement débloqué son compteur (`43e`) devant un gardien en perdition.
   - **`Luca Hoole`** (`49e`), ciblé nommément sur le couloir gauche local face à `Harry Boyes` et `Ollie Pearce`, a bien pris son carton jaune.

### B. Pourquoi la note `7,5 / 10` était prudente — Audit de calibration bidirectionnelle (règle du `01/12/2026`)
- **Candidat sérieux à la sous-évaluation (`7,5 / 10` pour un `4 - 1` avec `MT/Fin = V1/V1` et `1re/2e MT = V1/V1` exacts)** : la fiche `H-1` a pénalisé la note (`1,5 / 2` sur les effectifs et `1,5 / 2` sur les gardiens/finition) à cause du forfait surprise d'`Oliver Banks` (`16/17`).
- **Mécanisme à retenir pour le calibrage** : lorsque l'équipe visiteuse cumule **simultanément** (1) un gardien en chute libre confirmé titulaire (`Will Brook -6,94`), (2) `0/8` cage inviolée dehors (`76 %` à `2+` encaissés), et (3) un onze figé à `10/11` sur `3` matchs après `7` buts pris en `2` matchs, **l'absence d'un seul milieu créateur local (`Oliver Banks`) ne suffit pas à ramener le match dans le ventre mou (`7,5`)** quand les finisseurs principaux (`Pearce`, `Stones`, `Grey`, `Boyes`) et le banc (`Newby`, `Hunt`) sont tous disponibles. Ce dossier rejoint `#08 Huddersfield` et `#17 Chesterfield` comme cas d'étude pour affiner les critères d'accès au palier `8,0–8,5 / 10`.

---

## 3. Bilan des lignes et pistes appliquées

- **`Ligne 5` (`Will Brook -6,94` vs `Alfie McNally +1,30`)** : **validation maximale** (`4 - 1` sur `4` cadrés partout !).
- **`Ligne 1` / `Ligne 2` / `Ligne 4`** : **confirmées** (`York` reste invaincu chez lui `6 - 3 - 0` et domine encore la `2e` MT `2 - 1` ; `Shrewsbury` tombe à `0/9` cage inviolée dehors et `7/9` déplacements à `2+` encaissés).
- **`Piste 5` + `Piste 25` (Onze figé `10/11` sur `3` matchs)** : **confirmation éclatante** (`11` buts concédés sur les `3` derniers matchs avec quasiment les mêmes joueurs).
- **`Piste 21b` (`Josh Stones +1,52`) & `Piste 21a` (`Luca Hoole`)** : **confirmées** (but `43e` pour `Stones`, carton jaune `49e` pour `Hoole`, `16` fautes visiteurs).

---

## 4. Enseignements concrets à retenir

1. **Un gardien à déficit extrême confirmé à `H-1` (`-6,94` / `-3,11`) derrière un onze figé `10/11` sur `3` matchs est un accélérateur majeur** qui compense largement la perte d'un seul titulaire créateur en face (`Oliver Banks`).
2. **Conserver `#24 York 4 - 1 Shrewsbury` avec `#08 Huddersfield` et `#17 Chesterfield` dans le lot de calibration bidirectionnelle** pour éviter de sous-noter à `7,5` les asymétries `H-1` aussi nettes.
