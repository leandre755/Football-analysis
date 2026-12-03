# Reverse-analyse (`#20`) — Grimsby Town `2 - 1` Colchester United

- **Compétition & Date** : `League Two` (`18e` journée) — Mardi `01 décembre 2026`, coup d'envoi `19 h 45` UTC (`Blundell Park`, Cleethorpes).
- **Fiche figée avant coup d'envoi** : [`20_grimsby_town_vs_colchester_united_h1.md`](../mardi_2026_12_01_h1/20_grimsby_town_vs_colchester_united_h1.md) (`Note B = 7,5 / 10` validée à `19 h 10` UTC, `0` cote).
- **Sources brutes post-match** : [`final_results_24_mardi_2026_12_01.json`](data/final_results_24_mardi_2026_12_01.json) et [`events_remaining_8.json`](data/events_remaining_8.json).

---

## 1. Confrontation directe : Prédit (`H-1`) vs Réel (`FT`)

| Repère | Prédit (`H-1`, `19 h 10` UTC) | Réel (`FT`) | Verdict |
| :--- | :--- | :--- | :---: |
| **Mi-temps (`1re` MT)** | `Avantage Grimsby Town (1 - 0)` | **`0 - 1`** (`Ellis Iandolo 12e`) | **MANQUÉ (mi-temps inversée)** |
| **Score final (`90'`)** | **`Victoire de Grimsby Town (2 - 1)`** | **`2 - 1`** (`Josh Andrews 82e`, `Charles Vernam 90e`) | **SCORE EXACT (`2 - 1`)** |
| **`MT / Fin`** | `V1 / V1` | **`V2 / V1`** | **MANQUÉ** |
| **`1re MT / 2e MT` séparées** | `V1 / X` (`1 - 0` puis `1 - 1`) | **`V2 / V1`** (`0 - 1` puis `2 - 0`) | **MANQUÉ** |
| **Prédiction causale principale (`7,5 / 10`)** | **Victoire de Grimsby Town** *(+ `2+` buts et `6+` corners)* | **`2 - 1` · `2` buts marqués · `8 - 4` corners** | **100 % VALIDÉE (SCORE + BUTS + CORNERS)** |

- **Faits de match clés** : Possession **`61,8 %` – `38,2 %`** · Tirs **`17` (`4` cadrés) – `6` (`3` cadrés)** · Corners **`8 - 4`** · Fautes **`7 - 12`** · Cartons jaunes **`1 - 4`** (`Harvey Rodgers 73e` ; `Ellis Iandolo 16e`, `Paul Digby 54e`, `Jaden Williams 54e`, `Jack Payne 70e`) · Cartons rouges **`0 - 1` (`Ben Perry 74e`, seul carton rouge réel des `15` matchs `H-1`)** · Rafales côtières `54,4` km/h.

---

## 2. Dissection symétrique (`Cas A` sur le score exact `2 - 1`, le banc et les `8` corners + `Cas B` sur la `1re` MT renversée `0 - 1`)

### A. Pourquoi la victoire `2 - 1`, les `2` buts du banc et les `8 - 4` corners sont tombés pile sur le scénario causé
1. **Chef-d'œuvre de `Ligne 6` (impact du banc + faille visiteuse ciblée à `H-1`)** :
   - **Les deux remplaçants offensifs cités nommément à `H-1`** ont renversé le match : **`Josh Andrews`** (entré à la `66e`) a égalisé à la **`82e`**, puis **`Charles Vernam`** (entré à la `83e`) a inscrit le but de la victoire à la **`90e`** !
   - **La cible visiteuse la plus fragile du `H-1` a craqué sous l'arbitre le plus sévère aux rouges (`Piste 8` × `Piste 21a`)** : aligné dès le coup d'envoi avec `1` seule titularisation en `16` journées pour remplacer `Jack Payne` laissé sur le banc, **`Ben Perry`** a reçu un **carton rouge à la `74e` minute** sous **`Robert Massey-Ellis`** (`7` expulsions en `31` m. avant le match) — quatre minutes après l'avertissement de `Jack Payne` (`70e`, entré `69e`) et après ceux de `Paul Digby` (`54e`, lui aussi ciblé à `H-1`) et `Jaden Williams` (`54e`).
2. **Pourquoi les `8 - 4` corners ont explosé malgré des rafales à `54,4` km/h (miroir exact de la `Cause n°11`)** : contrairement à `#12 Plymouth` (`2 - 0` dès la `24e`) et `#17 Chesterfield` (`1 - 0` face à `0` tir), Grimsby a été **mené `0 - 1` de la `12e` à la `82e` minute**, ce qui l'a obligé à assiéger Blundell Park pendant `70` minutes (`61,8 %` de possession, `17` tirs, **`8 - 4` corners**).

### B. Pourquoi la `1re` mi-temps a basculé `0 - 1` malgré la domination territoriale de Grimsby
1. **Efficacité clinique de Colchester en début de match + mur `Thimothée Lo-Tutala`** : sur sa rare projection en `1re` mi-temps (`6` tirs au total sur tout le match), le latéral gauche **`Ellis Iandolo`** a ouvert le score dès la **`12e` minute**, offrant exactement le scénario de bloc bas (`38,2 %` de possession) espéré par `Danny Cowley`.
2. **Temps nécessaire pour fissurer le bloc** : `Thimothée Lo-Tutala` (`+3,43` avant le match) a tenu `81` minutes devant le siège local, confirmant pourquoi la `Note B` était prudemment plafonnée à **`7,5 / 10`** (`1,0 / 2` sur les gardiens) : sans l'expulsion de `Ben Perry` à la `74e` et la profondeur du banc de `David Artell` (`Andrews` + `Vernam`), le verrou visiteur aurait pu arracher un `0 - 1` ou un `1 - 1`.

---

## 3. Bilan des lignes et pistes appliquées

- **`Ligne 1` / `Ligne 2` / `Ligne 4`** : **confirmées** (`7e` match sans défaite pour Grimsby ; Colchester reste à `0` victoire et `0` cage inviolée en `9` déplacements, `7/9` à `2+` buts concédés).
- **`Ligne 5` (`Thimothée Lo-Tutala +3,43`)** : **confirmée** (maintient Colchester devant jusqu'à la `82e`, expliquant la retenue de la `Note B` à `7,5 / 10`).
- **`Ligne 6` (Banc de Grimsby + milieu recomposé de Colchester)** : **validation maximale** (`Josh Andrews` et `Charles Vernam` buteurs sortis du banc ; `Ben Perry` expulsé à la `74e` et `Paul Digby` averti à la `54e`).
- **`Ligne 7` (Corners)** : **confirmée (`8 - 4`)**, portée par l'urgence de `70` minutes à courir après le score (`Cause n°11` en positif).
- **`Piste 8` × `Piste 21a` (`Robert Massey-Ellis`)** : **validation d'école** (`5` jaunes dont `4` visiteurs + `1` rouge sur `Ben Perry` à la `74e`).

---

## 4. Enseignements concrets à retenir

1. **Un banc offensif vérifié à `H-1` (`Andrews`, `Vernam`) contre un bloc visiteur qui enchaîne `9/11` après `3 h 31` de route et perd un joueur par expulsion est un levier décisif de fin de match (`82e` et `90e`)**.
2. **La `Note B = 7,5 / 10` était parfaitement calibrée** : la victoire `2 - 1` était hautement probable sur la durée, mais le gardien adverse (`Lo-Tutala`) et la possibilité d'un but visiteur tôt (`12e`) rendaient l'issue tendue jusqu'à la `90e` — aucune sous-évaluation ici.
