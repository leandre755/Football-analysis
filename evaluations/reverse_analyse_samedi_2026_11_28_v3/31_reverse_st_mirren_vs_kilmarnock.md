# Reverse-analyse post-match (`31`) — St. Mirren `1 - 4` Kilmarnock (`1 - 1` MT)

- **Compétition** : Scottish Premiership (`15e` journée — samedi `28 novembre 2026`, `15 h 00` UTC, The Marbill Coaches Stadium)
- **Fiche pré-match scellée confrontée** : [`31_st_mirren_vs_kilmarnock.md`](../samedi_2026_11_28_prematch_v3/31_st_mirren_vs_kilmarnock.md)
- **Rappel de la prédiction `v3` avant coup d'envoi** :
  - **À la mi-temps** : `Avantage St. Mirren (1 - 0)` → **Réel : `Match nul (1 - 1)`** (`Tyreece John-Jules` `25e`, `Eseosa Sule` `42e`)
  - **Score final** : `Victoire St. Mirren (2 - 1)` → **Réel : `Victoire Kilmarnock (1 - 4)`** (`John-Jules` `61e`, `Joe Hugill` `63e`, `Cathal McCarthy` `68e`)
  - **Prédiction causale `TL;DR`** : *Kilmarnock encaisse au moins un but (St. Mirren marque au moins un but)* → **VALIDÉE à `100 %`** (`Eseosa Sule` `42e` !).

---

## 1. Autopsie chiffrée des deux périodes : `7` minutes fatales sur coups de pied arrêtés (`1.50` attendu sur CPA !)

| Indicateur vérifié (`St. Mirren` / `Kilmarnock`) | `1re` mi-temps (`1 - 1`) | `2e` mi-temps (`0 - 3`) | Total (`1 - 4`) |
|---|---|---|---|
| **Possession** | `59 %` / `41 %` | `66 %` / `34 %` | `62 %` / `38 %` |
| **Buts attendus** | `0.52` / `0.41` | `0.61` / **`1.97`** | `1.13` / **`2.39`** *(jeu : `0.87` / `0.89` ; **CPA : `0.26` / `1.50` !**)* |
| **Cadrés attendus** | — | — | `0.81` / `2.75` |
| **Grosses occasions franches** | `2` / `2` | **`0` / `4`** | `2` / `6` *(manquées : `1` / `3`)* |
| **Tirs totaux (dont cadrés)** | `5 (2)` / `5 (4)` | `9 (1)` / `11 (5)` | `14 (3)` / `16 (9)` *(surface : `13` / `13`)* |
| **Corners / Fautes / Jaunes** | `1` / `3` | `1` / `3` | `2` / `6` · Fautes : `10` / `19` · Jaunes : `2` / `2` |
| **Gardiens et hommes clés** | — | **`3` buts en `7` min (`61'`, `63'`, `68'`)** | **`Chapman` `5.6`**, **`D. John` `4.0`**, **`L. Jackson` `5.2`** / **`John-Jules` `8.8`**, **`Kiltie` `8.5`**, **`McCarthy` `8.5`** |

---

## 2. Diagnostic symétrique : pourquoi le `TL;DR` est passé sans trembler et comment Kilmarnock a renversé le match en `7` minutes

### A. Ce qui a fonctionné exactement comme prévu
1. **La sécurité du `TL;DR` (`Kilmarnock encaisse` au lieu de `Victoire St. Mirren`)** : nous avions refusé la victoire sèche de St. Mirren en soulignant son faible taux de victoires à Paisley (`29 %`) et la fragilité de `Jacob Chapman` (`-1.49`), pour verrouiller la prédiction sur le but local face à `Nico Mantl` (`9e` match de suite en encaissant pour Kilmarnock, but de notre attaquant ciblé **`Eseosa Sule` `42e`** sur passe de `Samuel Ramos` !).
2. **La prédiction exacte des créateurs de Kilmarnock (`methode/08`)** : nous avions relevé en `Piste 11` que **Kilmarnock créait `3` grosses occasions à chaque match (`15` en `5` journées !)** autour de **`Greg Kiltie` (`8.5`, passeur `25e`)**, **`Tyreece John-Jules` (`8.8`, doublé `25e`, `61e`)** et **`Joe Hugill` (`63e`)**.

### B. Pourquoi `1 - 4` au lieu de `2 - 1` (`3` ressorts précis en `2e` MT)
1. **L'explosion sur coups de pied arrêtés de Kilmarnock (`1.50` but attendu sur CPA contre `0.89` dans le jeu !)** : c'est la donnée la plus frappante du match — dans le jeu ouvert, les deux équipes sont à égalité parfaite (`0.87` contre `0.89` attendu !). Toute la différence vient des phases arrêtées (`Greg Kiltie`, `Cathal McCarthy` `8.5`), où la charnière recomposée de St. Mirren (`Louis Jackson` `5.2`, `Declan John` `4.0` catastrophique) et `Jacob Chapman` (`5.6`) ont pris l'eau ! **Notre nouveau capteur obligatoire *Partage Jeu courant / Coups de pied arrêtés* (adopté aujourd'hui) aurait immédiatement mis en lumière ce levier !**
2. **Effondrement mental en `7` minutes (`Piste 19` — `61e`, `63e`, `68e`)** : à `1 - 1` jusqu'à l'heure de jeu, St. Mirren encaisse deux buts en deux minutes (`61e`, `63e`) puis le quatrième cinq minutes plus tard (`68e`), s'effondrant complètement en `2e` période (`0` grosse occasion, `1` seul tir cadré malgré `66 %` de possession !).
3. **Contrecoup tactique de Kilmarnock (`4-1-4-1` compact à `38 %` de possession)** : en changeant de système (`4-1-4-1` avec `Tshibola` devant la défense au lieu du `4-4-2` ouvert qui avait pris `4` buts contre Aberdeen), `Neil McCann` a verrouillé la surface (`2` corners concédés seulement contre `8.3` de moyenne !).

---

## 3. Leçons méthodologiques extraites
- **Validation directe de notre nouveau capteur *Partage Jeu courant / Coups de pied arrêtés*** : dans le jeu ouvert ce match valait `1 - 1` (`0.87` vs `0.89`), les coups de pied arrêtés (`1.50` attendu pour Kilmarnock) ont fabriqué le `1 - 4` !
- **Nouvelle preuve `Piste 19` (effondrement sur double coup en `2` minutes : `61e`, `63e`, `68e`)** : même profil psychologique que `Dundee United` (`20e`, `21e`) et `Paderborn – Schalke` (`55e`, `57e`).
