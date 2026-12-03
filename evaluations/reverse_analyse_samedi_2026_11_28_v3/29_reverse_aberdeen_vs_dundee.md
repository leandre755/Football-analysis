# Reverse-analyse post-match (`29`) — Aberdeen `2 - 0` Dundee FC (`1 - 0` MT)

- **Compétition** : Scottish Premiership (`15e` journée — samedi `28 novembre 2026`, `15 h 00` UTC, Pittodrie Stadium)
- **Fiche pré-match scellée confrontée** : [`29_aberdeen_vs_dundee.md`](../samedi_2026_11_28_prematch_v3/29_aberdeen_vs_dundee.md)
- **Rappel de la prédiction `v3` avant coup d'envoi** :
  - **À la mi-temps** : `Avantage Aberdeen (1 - 0)` → **Réel : `Avantage Aberdeen (1 - 0)` (SCORE MT EXACT !)** (`Hicham Mahou` `43e`, passe `Briedl`)
  - **Score final** : `Victoire Aberdeen (2 - 1)` → **Réel : `Victoire Aberdeen (2 - 0)`** (`Kevin Nisbet` `51e`, malgré un penalty raté à la `23e`)
  - **Prédiction causale `TL;DR`** : *Les deux équipes marquent* → **ÉCHEC à un but côté Dundee FC** (seul échec `TL;DR` sur les `12` nouveaux matchs terminés, alors que `1 - 0` MT et `Victoire Aberdeen` sont tous deux exacts !).

---

## 1. Autopsie chiffrée des deux périodes

| Indicateur vérifié (`Aberdeen` / `Dundee FC`) | `1re` mi-temps (`1 - 0`) | `2e` mi-temps (`1 - 0`) | Total (`2 - 0`) |
|---|---|---|---|
| **Possession** | `66 %` / `34 %` | `39 %` / `61 %` | `51 %` / `49 %` |
| **Buts attendus** | `1.78` / `0.36` *(dont penalty raté `23e`)* | `1.01` / `0.36` | **`2.79` / `0.72`** *(jeu : `2.01` / `0.68` ; CPA : `0.00` / `0.03`)* |
| **Cadrés attendus** | — | — | `2.49` / **`1.00`** |
| **Grosses occasions franches** | `3` / **`2`** | `2` / **`0`** | `5` / `2` *(manquées : `3` / `2`)* |
| **Tirs totaux (dont cadrés)** | `8 (4)` / `4 (2)` | `5 (2)` / `5 (1)` | `13 (6)` / `9 (3)` *(surface : `9` / `6`)* |
| **Corners / Fautes / Jaunes** | `6` / `2` | `0` / `4` | `6` / `6` · Fautes : `14` / `14` · Jaunes : `2` / `2` |
| **Gardiens et hommes clés** | **Penalty raté `Nisbet` (`23e`)** | — | **`Marius Müller` `8.0` (`2` arrêts, `+1.00`)** / **`Owen Goodman` `7.8` (`4` arrêts)** |

---

## 2. Diagnostic symétrique : pourquoi le `1 - 0` MT et les `2` buts d'Aberdeen ont tenu, et pourquoi Dundee FC a bloqué à `0` but

### A. Ce qui a fonctionné exactement comme prévu (`1 - 0` MT exact + `Victoire Aberdeen` exacte)
1. **La rupture tactique de `Mario Frick` à Pittodrie (`Piste 7` + `methode/08`)** : comme démontré, le vieux taux de `71 %` de matchs muets à Pittodrie appartenait à `Stephen Robinson`. Pour sa première à domicile, le `4-3-1-2` d'Aberdeen a dominé la `1re` période (`66 %` de possession, `1.78` attendu, `6` corners, `1 - 0` à la `43e` par `Hicham Mahou` `8.5` sur passe d'`Alexander Briedl` `8.4`), puis `Kevin Nisbet` a scellé le `2 - 0` à la `51e` (prolongeant la série de **`12` journées sans cage inviolée de Dundee FC**), et **`Ross Hardie`** a effectivement sifflé son **`4e` penalty en `6` matchs** (`23e`, manqué par `Nisbet`) !

### B. Pourquoi Dundee FC est resté muet (`2 - 0` au lieu de `2 - 1` — les `3` causes exactes)
1. **Le rebond de `Marius Müller` (`8.0` de note, `+1.00` but évité sur les `2` grosses occasions de `1re` MT !)** : en `1re` mi-temps, Dundee FC a bien eu **`2` grosses occasions franches (`1.00` cadré attendu sur le match)**, mais `Marius Müller` — que nous attendions encore fébrile après son `-1.56` à Ibrox — a sorti le grand jeu (`Ligne 5` : rebond ponctuel d'un gardien neutre à `+0.15` sur la saison !).
2. **La bascule tactique d'Aberdeen à `2 - 0` dès la `51e` minute (`Piste 19` gestionnaire + fatigue `91` h)** : dès le `2 - 0` (`51e`), Aberdeen a volontairement laissé le ballon à Dundee (`39 %` de possession en `2e` MT, **`0` corner local en `2e` MT** contre `6` en `1re` !) pour fermer ses couloirs en bloc bas. Résultat : en `2e` MT, Dundee FC — qui n'avait que `91.2` h de repos dans les jambes et jouait en `5-3-2` défensif — n'a créé **`0` grosse occasion et `1` seul tir cadré (`0.36` attendu)** malgré `61 %` de possession stérile !
3. **Leçon sur le choix du `TL;DR`** : alors que la constante la plus robuste du match était **`Aberdeen marque / s'impose face à Dundee sans cage inviolée depuis 11 matchs`**, nous avons suspendu le `TL;DR` au but visiteur d'un Dundee en `5-3-2` qui restait sur `91.2` h de fatigue et n'avait marqué qu'`1` but par voyage.

---

## 3. Leçons méthodologiques extraites
- **Leçon `Ligne 5` (ne pas sur-extrapoler un seul mauvais match d'un gardien neutre)** : `Marius Müller` était neutre sur la saison (`+0.15`), pas en déficit chronique comme `Kristof` (`-3.93`) ou `Rushworth` (`-5.19`) ; son rebond à `8.0` est tout à fait normal.
- **Confirmation `Piste 15` (corners à `2 - 0`)** : Aberdeen passe de **`6` corners en `1re` MT** à **`0` corner en `2e` MT** dès qu'il mène `2 - 0` (`51e`), tandis que Dundee mené passe de `2` à `4` corners.
