# Reverse-analyse (`#07`) — Cambridge United `3 - 0` Leicester City

- **Compétition & Date** : `League One` (`17e` journée) — Mardi `01 décembre 2026`, coup d'envoi `19 h 45` UTC (`Cledara Abbey Stadium`, Cambridge).
- **Fiche figée avant coup d'envoi** : [`07_cambridge_united_vs_leicester_city_h1.md`](../mardi_2026_12_01_h1/07_cambridge_united_vs_leicester_city_h1.md) (promue de `7,5` à `8,0 / 10` à `19 h 10` UTC, `35` minutes avant le coup d'envoi, `0` cote).
- **Source brute post-match** : [`final_results_24_mardi_2026_12_01.json`](data/final_results_24_mardi_2026_12_01.json) + chronologie complète des événements officiels.

---

## 1. Confrontation directe : Prédit (`H-1`) vs Réel (`FT`)

| Repère | Prédit (`H-1`, `19 h 10` UTC) | Réel (`FT`) | Verdict |
| :--- | :--- | :--- | :---: |
| **Mi-temps (`1re` MT)** | `Match nul fermé (0 - 0)` | **`2 - 0`** (`Dominic Ball 13e`, `Gassan Ahadme 17e`) | **ÉCHEC NET (`2 - 0` vs `0 - 0`)** |
| **Score final (`90'`)** | `Victoire Leicester City (0 - 2) ou (1 - 2)` | **`3 - 0`** (`Zak Bradshaw 79e`) | **ÉCHEC SÉVÈRE (`3 - 0` vs `0 - 2`)** |
| **`MT / Fin`** | `X / V2` | **`V1 / V1`** | **MANQUÉ** |
| **`1re MT / 2e MT` séparées** | `X / V2` (`0 - 0` puis `0 - 2`) | **`V1 / V1`** (`2 - 0` puis `1 - 0`) | **MANQUÉ** |
| **Prédiction causale principale (`8,0 / 10`)** | **Au moins `1` but en `2e` MT ET Leicester ne perd pas** | **`1` but en `2e` MT (`79e`)**, mais défaite `3 - 0` de Leicester | **PARTIEL (`2e` MT validée, jambe Leicester ÉCHOUÉE)** |

- **Faits de match clés** : Possession **`23,8 %` – `76,2 %`** · Tirs **`14` (`5` cadrés) – `18` (`3` cadrés)** · Corners **`5 - 3`** · Fautes **`5 - 9` (`14` au total)** · Cartons jaunes **`1 - 1` (`2` au total)** · Cartons rouges `0 - 0`.

---

## 2. Dissection symétrique (`Cas A` sur le but en `2e` MT + `Cas B` sur le naufrage `3 - 0` de Leicester et la sur-notation `8,0 / 10`)

### A. Pourquoi la jambe « Au moins `1` but en `2e` mi-temps » a encore tenu (`17 / 17` pour Cambridge)
1. **Un mécanisme de seconde période indépendant du vainqueur (`Piste 13` + `Ligne 6`)** : que Cambridge soit mené ou devant, les entrées de seconde période (`Ben Knight` dès la `45e`, `Pelly-Ruddock Mpanzu` et `Shayne Lavery` à la `67e` côté Cambridge ; `Sammy Braybrooke` dès la `45e` côté Leicester) ouvrent systématiquement des espaces. Ici, Leicester s'est découvert en courant après le score et Cambridge a planté le `3 - 0` en transition (`Zak Bradshaw 79e`), portant la série à **`17 / 17` (`100 %`) de secondes périodes avec but** cette saison.

### B. Pourquoi notre lecture `Leicester ne perd pas` et la `Note B = 8,0 / 10` ont explosé (`3 - 0` avec `76,2 %` de ballon !)
1. **Double coup précoce dans le premier quart d'heure (`13e` `Ball`, `17e` `Ahadme`) contre le bloc haut de `Russell Martin`** : nous avons cru que le `4-2-3-1` sans `Ben Knight` ni `Shayne Lavery` allait brider Cambridge en `1re` MT (`0,28` attendu local sur notre boussole !). En réalité, la possession extrême de Leicester (`76,2 %`) a laissé des espaces directs en transition et sur ballons arrêtés : Cambridge a frappé deux fois en `4` minutes, et **`Alex McCarthy` (`+2,62` avant match) a encaissé `3` buts sur `5` tirs cadrés** (`Ligne 5` : fin brutale d'un surrégime gardien).
2. **Le piège parfait `Cause n°3` + `Piste 16` (possession stérile × attaquant en panne)** : une fois devant `2 - 0` dès la `17e`, `Neil Harris` a refermé son bloc bas avec **`23,8 %` de ballon seulement**. Exactement comme lors du `1 - 1` à Blackpool (`77 %` de ballon, `30` tirs pour `1` but), Leicester (porté par un **`Emil Riis` à `-2,04` de finition**) a tourné autour du bloc sans pénétrer : **`18` tirs mais seulement `3` tirs cadrés et `3` corners (`5 - 3` pour Cambridge)** ! Même les `5` entrées visiteuses (`Braybrooke 45e`, `Doyle 45e`, `Joseph 65e`, `Watson 72e`, `Chaplin 72e`) n'ont rien changé.
3. **Cas d'école de sur-évaluation (`recalibrage causal bidirectionnel`)** : nous avons commis **deux erreurs de notation** en montant la fiche à `8,0 / 10` :
   - **Combiner deux événements dans une même prédiction** (*« `1+` but en `2e` MT **ET** Leicester ne perd pas »*) : la note `8,0 / 10` reflétait la solidité du `1+` but en `2e` MT (`16/16`), pas la non-défaite d'un Leicester à l'extérieur dont l'avant-centre était à `-2,04` et qui n'avait gagné que `2` déplacements hors `Bromley` (`23e`).
   - **Sur-noter `Sécurité Gardiens & Finition` (`1,5 / 2`)** en comptant sur le surrégime d'`Alex McCarthy` (`+2,62`) pour effacer le gâchis d'`Emil Riis` (`-2,04`).

---

## 3. Bilan des lignes et pistes appliquées

- **`Piste 13` (but en `2e` MT à Cambridge)** : **100 % confirmée (`17 / 17`)** — mécanisme indépendant du vainqueur.
- **`Ligne 5` (surrégime gardien `Alex McCarthy` + finition négative `Emil Riis`)** : **mal lue à l'envers** — un gardien en surrégime (`+2,62`) n'est pas une assurance-vie, et un avant-centre à `-2,04` bloque une équipe de possession face à un bloc bas (`3` tirs cadrés sur `18`).
- **`Piste 16` + `Cause n°3` (bloc bas à `23,8 %` contre possession stérile à `76,2 %`)** : **confirmation spectaculaire** — Cambridge marque `3` fois avec moins d'un quart du ballon, tandis que Leicester tombe aussi à `3` corners (`Piste 23`).
- **`Piste 8` (`Isaac Searle`)** : **frontière de non-activation confirmée** (`14` fautes seulement, `2` jaunes, `0` rouge malgré ses `3` rouges en `10` matchs).

---

## 4. Enseignements concrets à retenir (recalibrage bidirectionnel)

- **Ne jamais greffer une deuxième jambe fragile (`favori extérieur ne perd pas`) sur un levier solide (`1+ but en 2e MT`) pour accorder `8,0 / 10`** : chaque prédiction `>= 8,0 / 10` doit porter sur **un seul mécanisme autonome**.
- **Équipe de possession extrême (`75 %+` sous `Russell Martin`) avec un avant-centre en déficit de finition (`-2,04`)** : ne jamais la traiter comme un favori « sûr » à l'extérieur — si l'adversaire marque tôt et ferme en bloc bas, sa possession devient stérile (`3` tirs cadrés sur `18`, `3` corners seulement).
