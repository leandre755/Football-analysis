# Reverse-analyse (`#09`) — Mansfield Town `0 - 2` Stockport County

- **Compétition & Date** : `League One` — Mardi `01 décembre 2026`, coup d'envoi `19 h 45` UTC (`One Call Stadium`, Mansfield).
- **Fiche figée avant coup d'envoi** : [`09_mansfield_town_vs_stockport_county_h1.md`](../mardi_2026_12_01_h1/09_mansfield_town_vs_stockport_county_h1.md) (vérifiée à `19 h 10` UTC, `35` minutes avant le coup d'envoi, `0` cote).
- **Sources brutes post-match** : [`final_results_24_mardi_2026_12_01.json`](data/final_results_24_mardi_2026_12_01.json) et [`events_remaining_8.json`](data/events_remaining_8.json).

---

## 1. Confrontation directe : Prédit (`H-1`) vs Réel (`FT`)

| Repère | Prédit (`H-1`, `19 h 10` UTC) | Réel (`FT`) | Verdict |
| :--- | :--- | :--- | :---: |
| **Mi-temps (`1re` MT)** | `Match nul fermé à la pause (0 - 0)` | **`0 - 0`** | **SCORE EXACT (`0 - 0`)** |
| **Score final (`90'`)** | `Courte victoire Stockport (0 - 1)` *(variantes `TL;DR` `0 - 0` / `1 - 1` ; `0 - 2` évoqué au Verrou 1)* | **`0 - 2`** (`Kyle Wootton 65e`, `Lewis Fiorini 85e`) | **ÉCART D'UN BUT (`85e`)** |
| **`MT / Fin`** | `X / V2` | **`X / V2`** | **EXACT** |
| **`1re MT / 2e MT` séparées** | `X / V2` (`0 - 0` puis `0 - 1`) | **`X / V2`** (`0 - 0` puis `0 - 2`) | **EXACT** |
| **Prédiction causale principale (`7,5 / 10`)** | **Fort volume de corners Stockport (`5`–`6+` et avantage)** *(couplé à `1re` MT `< 1,5`)* | **`2` corners seulement (`4 - 2` Mansfield)** ; `1re` MT `0 - 0` | **ÉCHEC CORNERS (`Cause n°11`)** *(jambe `1re` MT validée)* |

- **Faits de match clés** : Possession `53,9 %` – `46,1 %` · Tirs `8` (`3` cadrés) – `7` (`3` cadrés) · Corners **`4 - 2`** · Fautes **`9 - 16` (`25` au total)** · Cartons jaunes **`0 - 2` (`2` au total)** · Cartons rouges `0 - 0` · Rafales **`58,7` km/h**.

---

## 2. Dissection symétrique (`Cas A` sur le scénario `X / V2` parfait + `Cas B` sur l'échec corners `4 - 2`)

### A. Pourquoi le rythme `0 - 0` MT → `0 - 2` Fin (`X / V2` et `1re/2e X / V2` exacts) a fonctionné au millimètre
1. **`1re` mi-temps totalement cadenassée (`0 - 0` exact)** : exactement comme lu à `H-1`, Mansfield sans `Michael Smith` ni avant-centre pur (`5` changements pour densifier le milieu) a fermé l'axe sous rafales (`58,7` km/h), produisant une première période sans but (`0 - 0`).
2. **Bascule chirurgicale de Stockport en `2e` mi-temps (`0 - 2`)** : fidèle à sa signature extérieure (`2e` MT forte), Stockport ouvre le score à la `65e` par **`Kyle Wootton`**, puis `Jim McNulty` verrouille avec un triple changement immédiat (`66e–67e` : `Dacres-Cogley`, `Mandron`, `Ben Osborn`) avant que l'entrant **`Lewis Fiorini` (`82e`)** ne tue le match trois minutes plus tard (`85e`, `0 - 2`), offrant une `5e` cage inviolée extérieure en `9` voyages.
3. **Arbitre `Sunny Sukhvir Gill` (`3,00` jaunes, `0` rouge) confirmé (`Piste 8`)** : `2` cartons jaunes seulement (`Mamadou Jobe 52e`, `Kyron Gordon 90'+4'`), `0` carton rouge.

### B. Pourquoi le levier corners Stockport a totalement échoué (`2` corners contre `5`–`6+` attendus — `Cause n°11`)
1. **L'erreur de lecture sur les rafales de vent (`58,7`–`61,6` km/h)** : dans la fiche `H-1`, nous avions noté les rafales comme *génératrices de déviations en corner* alors qu'en réalité, **un vent violent `>= 50` km/h pour une équipe à l'extérieur détruit la précision du jeu sur les ailes** (confirmé le même soir par `#06 Wigan` à `0` corner sous `54,7` km/h).
2. **Zéro siège territorial (`46,1 %` de ballon et `7` tirs seulement)** : Mansfield n'a pas reculé dans sa surface comme un bloc passif ; il a tenu le ballon (`53,9 %`, `4` corners) et Stockport a été ultra-clinique (`2` buts sur `3` tirs cadrés et `7` tirs au total) sans jamais être mené ni obligé d'assiéger les couloirs. **Preuve que le vrai levier solide de ce match était le scénario `1re` MT fermée / `X2` ou `Stockport en 2e MT`, pas les corners.**

---

## 3. Bilan des lignes et pistes appliquées

- **`Ligne 1`, `Ligne 2`, `Ligne 6` (`Smith`/`Knoyle` absents) et `Piste 13` (`0 - 0` MT → `2e` MT Stockport)** : **100 % confirmées** (`X / V2` exact).
- **`Ligne 7` × `Piste 23` × `Cause n°11`** : **échec fondateur** qui a directement motivé l'interdiction bloquante des corners extérieurs sous rafales `>= 50` km/h.
- **`Piste 8` (`Sunny Sukhvir Gill`)** : **confirmée** (`2` jaunes, `0` rouge).

---

## 4. Enseignement concret à retenir

- **Sous rafales `>= 50` km/h, ne jamais traduire un vent violent en « plus de corners » pour le visiteur (`Cause n°11`)** : le vent dérègle les renversements et centres aériens (`2` corners seulement malgré `8,4` de moyenne récente). Lorsque toute la fiche crie « `0 - 0` MT puis avantage visiteur en `2e` MT », garder le levier sur le **rythme des mi-temps** plutôt que d'aller chercher des corners exposés au vent.
