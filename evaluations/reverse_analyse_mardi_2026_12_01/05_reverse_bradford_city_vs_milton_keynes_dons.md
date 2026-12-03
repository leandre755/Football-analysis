# Reverse-analyse (`#05`) — Bradford City `1 - 1` Milton Keynes Dons

- **Compétition & Date** : `League One` (`17e` journée) — Mardi `01 décembre 2026`, coup d'envoi `19 h 45` UTC (`Mbanq Valley Parade`, Bradford).
- **Fiche figée avant coup d'envoi** : [`05_bradford_city_vs_milton_keynes_dons_h1.md`](../mardi_2026_12_01_h1/05_bradford_city_vs_milton_keynes_dons_h1.md) (vérifiée à `19 h 10` UTC, `35` minutes avant le coup d'envoi, `0` cote).
- **Source brute post-match** : [`final_results_24_mardi_2026_12_01.json`](data/final_results_24_mardi_2026_12_01.json) + chronologie complète des événements officiels.

---

## 1. Confrontation directe : Prédit (`H-1`) vs Réel (`FT`)

| Repère | Prédit (`H-1`, `19 h 10` UTC) | Réel (`FT`) | Verdict |
| :--- | :--- | :--- | :---: |
| **Mi-temps (`1re` MT)** | `Match nul fermé (0 - 0)` | **`1 - 1`** (`Craig MacGillivray` csc `20e`, `Aaron Collins 45'+6'`) | **ISSUE `X` EXACTE** *(écart buts `1 - 1` vs `0 - 0`)* |
| **Score final (`90'`)** | `Victoire Bradford City (2 - 1)` *(variante `1 - 0`)* | **`1 - 1`** (`0 - 0` en `2e` MT) | **ÉCART (`1 - 1` vs `2 - 1`)** |
| **`MT / Fin`** | `X / V1` | **`X / X`** | **MANQUÉ** |
| **`1re MT / 2e MT` séparées** | `X / V1` (`0 - 0` puis `2 - 1`) | **`X / X`** (`1 - 1` puis `0 - 0`) | **MANQUÉ** |
| **Prédiction causale principale (`7,0 / 10`)** | **Bradford City obtient au moins `6` corners** *(couplé à `Bradford marque en 2e MT`)* | **`8` corners pour Bradford** (`8 - 7`), mais `0` but en `2e` MT | **LEVIER CORNERS 100 % VALIDÉ (`8`)** *(jambe `2e` MT manquée)* |

- **Faits de match clés** : Possession `52,0 %` – `48,0 %` · Tirs `8` (`3` cadrés) – `14` (`4` cadrés) · Corners **`8 - 7`** · Fautes **`5 - 10` (`15` au total)** · Cartons jaunes **`0 - 2` (`2` au total)** · Cartons rouges `0 - 0` · Rafales soutenues (`56,2` km/h).

---

## 2. Dissection symétrique (`Cas A` sur les `8` corners validés + `Cas B` sur le `0 - 0` en `2e` MT)

### A. Pourquoi le levier corners (`8` corners pour Bradford) a parfaitement tenu (`Ligne 7` + contraste `Cause n°11`)
1. **La bonne condition positive était présente** : à l'opposé de `#12 Plymouth`, la fiche `H-1` avait explicitement identifié le frein offensif empêchant Bradford de plier tôt (forfait hors feuille d'`Antoni Sarcevic` + gardien `MacGillivray` moins exposé que `Will Dennis`).
2. **Le scénario accroché a alimenté les couloirs jusqu'au bout** : l'égalisation d'`Aaron Collins` juste avant la pause (`45'+6'`) a figé le score à **`1 - 1`** pendant toute la seconde période, obligeant `Ibou Touray` (frais) et `Josh Neufville` à multiplier les centres sous rafales (`56,2` km/h) → **`8` corners obtenus** par Bradford (`7,6` de moyenne maison confirmée), et **`15` corners au total (`8 - 7`)**.
3. **Arbitre tolérant confirmé (`Piste 8` — `Scott Oldham`)** : seulement **`15` fautes (`5 - 10`)** et **`2` cartons jaunes (`0 - 2`)**, `0` carton rouge.

### B. Pourquoi Bradford n'a pas marqué en `2e` mi-temps (`0 - 0` après la pause, `8` tirs seulement contre `14` pour MK Dons)
1. **Perte axiale d'`Antoni Sarcevic` (`13/13` tit., `7,26`) sous-estimée (`Ligne 6`)** : sans son lien offensif titulaire, Bradford n'a pas inscrit **un seul but dans le jeu courant** (son unique but vient d'un **contre-son-camp du gardien `Craig MacGillivray` à la `20e`** !) et n'a tenté que **`8` tirs** (`3` cadrés) sur `90` minutes.
2. **Coaching proactif inhabituel de `Paul Warne` neutralisant la `Piste 5` (`Piste 25`)** : nous avions compté sur l'usure des `10` joueurs de champ figés de MK Dons en partant du principe que `Paul Warne` « utilise tardivement son banc ». Or, ce soir, il a réagi **très tôt** (`Ben Wiles` dès la `15e`, `Sebastian Stacey` dès la `45e`, puis un **triple changement dès la `61e`** : `Barlaser`, `Gethin Jones`, `Curtis Nelson`), rafraîchissant tout son bloc avant l'heure de jeu et permettant à MK Dons de finir avec **`14` tirs contre `8`**.

---

## 3. Bilan des lignes et pistes appliquées

- **`Ligne 7` (Corners — bon exemple positif de la `Cause n°11`)** : **100 % confirmée (`8` corners)** — pistons titulaires (`Touray` frais + `Neufville`) + frein devant le but (`Sarcevic` absent) + match serré (`1 - 1`) = volume de corners fiable même par rafales (`56,2` km/h) pour l'équipe à domicile.
- **`Ligne 5` (Gardien remplaçant)** : `Craig MacGillivray` (négatif à `-1,15`) commet un but contre son camp dès la `20e` minute mais verrouille ensuite la `2e` période (`3` tirs cadrés locaux seulement).
- **`Ligne 6` (`Antoni Sarcevic` hors feuille)** : perte créative axiale plus lourde que prévu (`8` tirs locaux au total, `0` but marqué en `2e` MT).
- **`Piste 5` × `Piste 25` (`Paul Warne`)** : la fraîcheur injectée par `5` changements entre la `15e` et la `61e` minute a totalement neutralisé la chute physique attendue chez MK Dons.
- **`Piste 8` (`Scott Oldham`)** : **confirmée** (`15` fautes, `2` jaunes, `0` rouge).

---

## 4. Enseignement concret à retenir

- **Ne jamais tenir pour acquis qu'un entraîneur au onze figé (`10/10`) va attendre la `75e` pour faire entrer son banc (`Piste 25`)** : quand `Paul Warne` dispose de `Barlaser`, `Wiles`, `Jones` et `Nelson` sur le banc et les lance entre la `15e` et la `61e`, l'usure de `2e` mi-temps disparaît — en revanche, le **levier corners à domicile (`Ligne 7`)** reste intact tant que le score demeure accroché (`1 - 1`).
