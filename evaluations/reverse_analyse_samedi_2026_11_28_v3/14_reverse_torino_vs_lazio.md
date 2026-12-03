# Reverse-analyse post-match (`14`) — Torino `1 - 2` Lazio (`0 - 2` MT)

- **Compétition** : Serie A (`13e` journée — samedi `28 novembre 2026`, `17 h 00` UTC, Stadio Olimpico Grande Torino)
- **Fiche pré-match scellée confrontée** : [`14_torino_vs_lazio.md`](../samedi_2026_11_28_prematch_v3/14_torino_vs_lazio.md) (`Note de lisibilité : 7.0 / 10 — Éligible coupon`)
- **Rappel de la prédiction `v3` avant coup d'envoi** :
  - **À la mi-temps** : `Match nul (0 - 0)` → **Réel : `Avantage Lazio (0 - 2)`** *(resté `0 - 0` jusqu'à la `42e`, puis `2` buts en `2` minutes : `42e`, `44e`)*
  - **Score final** : `Victoire Lazio (1 - 2)` → **Réel : `Victoire Lazio (1 - 2)` (SCORE FINAL EXACT !)** (`Provstgaard` `42e`, `Isaksen` `44e` ; `Ché Adams` `62e`)
  - **Prédiction causale `TL;DR`** : *Les deux équipes marquent (avec au moins un but inscrit en seconde mi-temps)* → **VALIDÉE à `100 %` avec SCORE FINAL EXACT (`1 - 2`) !**

---

## 1. Autopsie chiffrée des deux périodes

| Indicateur vérifié (`Torino` / `Lazio`) | `1re` mi-temps (`0 - 2`) | `2e` mi-temps (`1 - 0`) | Total (`1 - 2`) |
|---|---|---|---|
| **Possession** | `39 %` / `61 %` | `41 %` / `59 %` | `40 %` / `60 %` |
| **Buts attendus** | **`0.70` / `0.38`** | `0.37` / **`1.41`** | `1.07` / `1.79` *(jeu : `0.79` / `1.60` ; CPA : `0.28` / `0.18`)* |
| **Cadrés attendus** | `0.95` / **`2.13`** | **`1.01` / `0.18`** | `1.96` / `2.31` |
| **Grosses occasions franches** | **`2` / `1`** | **`0` / `3`** | `2` / `4` *(manquées : **`2` / `3`**)* |
| **Tirs totaux (dont cadrés)** | `7 (4)` / `6 (3)` | `5 (3)` / `14 (1)` | `12 (7)` / `20 (4)` *(surface : `7` / `12`)* |
| **Corners / Duels gagnés** | `2` / `4` · Duels : `17` / `32` | `1` / `4` · Duels : `37` / `33` | `3` / `8` · Duels : `54` / `65` |
| **Gardiens et hommes clés** | **`Mandas` `4` arrêts** | **`Pinamonti` rate `2` grosses occ. (`86'`, `89'`)** | **`Ché Adams` `7.7`**, `Gineitis` `7.8`, `Simeone` `5.6` / **`Zaccagni` `9.0` (`2` passes !)**, `Provstgaard` `8.3`, **`Mandas` `8.1` (`6` arrêts)**, `Isaksen` `8.0` |

---

## 2. Diagnostic symétrique : pourquoi le score exact `1 - 2` a tenu (`Cas A`) et pourquoi le `0 - 0` MT a sauté à la `42e`

### A. Pourquoi le `1 - 2` exact et le `TL;DR` ont tenu de bout en bout (`Cas A` du protocole)
1. **La correction majeure de la `v3` contre le `0 - 2` de la `v2` (`Cause n°1` + `Ligne 6`)** : nous avions interdit le `0` but turinois sur la foi des `83 %` de réceptions avec buts des deux côtés du Torino (`6 / 7` désormais !) et ciblé **`Ché Adams` (`7.7`, buteur `62e` sur corner de `Gvidas Gineitis` `7.8`)** pour briser la cage de `Mandas`, tout en annonçant l'impact immédiat du retour de **`Mattia Zaccagni` (`9.0`, homme du match, doublé de passes décisives `42e` et `44e`)** et **`Gustav Isaksen` (`8.0`, buteur `44e`)** face à une défense turinoise privée d'`Ardian Ismajli` (`Saúl Coco` `5.9`).
2. **Pourquoi le match s'est figé à `1 - 2` (et pas `2 - 2` ni `1 - 3`) — double validation directe de notre filtre symétrique *Occasions ≠ Buts* (`Sens A` et `Sens B`)** :
   - *Plafond du Torino à `1` but (`Sens A`)* : dès la `6e` minute, `Giovanni Simeone` (`5.6`) a la grosse occasion du `1 - 0` (`0.35` avant frappe → `0.86` cadré attendu), mais **`Christos Mandas` (`8.1`, `6` arrêts au total !)** confirme son statut de mur (`+6.10` avant match) et repousse les `2` grosses occasions turinoises de `1re` MT avant de céder uniquement sur la frappe chirurgicale d'`Adams` (`62e`, `0.079` → `0.678`).
   - *Plafond de la Lazio à `2` buts (`Sens A`)* : une fois `Zaccagni` sorti à la `70e`, la Lazio se procure `3` grosses occasions en seconde période (`1.41` attendu) mais son remplaçant **`Andrea Pinamonti` (`6.0`)** vendange deux énormes situations coup sur coup aux `86e` et `89e` minutes (`0` tir cadré sur `0.27` et `0.30` attendu !).

### B. Pourquoi `0 - 2` MT au lieu de `0 - 0` MT
1. **Un `0 - 0` tenu pendant `41` minutes avant deux éclairs de finition (`Sens B`)** : le verrou turinois a bien tenu jusqu'à la `42e` minute (`0.38` but attendu seulement pour la Lazio sur toute la `1re` période !), mais deux finitions chirurgicales servies par **`Mattia Zaccagni`** en `120` secondes — tête sur corner de `Provstgaard` (`42e`, `0.054` → `0.752`) puis frappe croisée d'`Isaksen` (`44e`, `0.149` → `0.917`) — ont transformé `0.38` attendu en `2` buts avant la pause !

---

## 3. Leçons méthodologiques extraites
- **Validation de la `Note de lisibilité` (`7.0 / 10` éligible coupon)** : le premier match du créneau de soirée noté `>= 7.0 / 10` tombe **score final exact (`1 - 2`)** et valide sa prédiction causale.
- **Double preuve du nouveau filtre *Occasions ≠ Buts*** : en `1re` MT, la Lazio marque `2` fois sur `0.38` attendu grâce au retour de sa star `Zaccagni` (`Sens B`), puis en `2e` MT elle reste à `0` but sur `1.41` attendu et `3` grosses occasions une fois `Zaccagni` sorti et `Pinamonti` entré (`Sens A`).
