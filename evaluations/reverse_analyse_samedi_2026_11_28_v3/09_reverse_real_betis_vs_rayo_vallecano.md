# Reverse-analyse post-match (`09`) — Real Betis `0 - 1` Rayo Vallecano (`0 - 0` MT)

- **Compétition** : La Liga (`14e` journée — samedi `28 novembre 2026`, `13 h 00` UTC, Estadio La Cartuja)
- **Fiche pré-match scellée confrontée** : [`09_real_betis_vs_rayo_vallecano.md`](../samedi_2026_11_28_prematch_v3/09_real_betis_vs_rayo_vallecano.md) & [`09_audit_5_derniers_et_tactique_betis_rayo.md`](../samedi_2026_11_28_prematch_v3/09_audit_5_derniers_et_tactique_betis_rayo.md)
- **Rappel de la prédiction `v3` avant coup d'envoi** :
  - **À la mi-temps** : `Avantage Betis (1 - 0)` → **Réel : `0 - 0`**
  - **Score final** : `Victoire Betis (2 - 1)` → **Réel : `Victoire Rayo Vallecano (0 - 1)`** (`Jorge de Frutos` `72e`, passe décisive d'`Isi Palazón`)
  - **Prédiction causale `TL;DR`** : *Les deux équipes marquent (avec au moins un but inscrit en seconde mi-temps)* → **Échec à un but côté Betis** (le but du Rayo en seconde période par `De Frutos`/`Isi` est tombé exactement comme prévu, mais le Betis est resté muet à domicile pour la `1re` fois de la saison en `7` réceptions).

---

## 1. Autopsie chiffrée des deux périodes : pourquoi ce `0 - 1` n'a rien d'un hold-up aléatoire

| Indicateur vérifié | `1re` mi-temps (`0 - 0`) | `2e` mi-temps (`0 - 1`) | Total (`0 - 1`) |
|---|---|---|---|
| **Possession** (`Betis` / `Rayo`) | `49 %` / `51 %` | `62 %` / `38 %` | `55 %` / `45 %` |
| **Buts attendus** (`Betis` / `Rayo`) | `0.65` / `0.31` | **`0.13` / `0.48`** (`0.07` / `0.38` dans le jeu !) | `0.77` / `0.80` |
| **Grosses occasions franches** | `0` / `0` | **`0` / `2`** (`toutes deux créées par Isi Palazón`) | **`0` / `2`** |
| **Tirs totaux (dont dans la surface)** | `10 (7)` / `5 (3)` | **`4 (2)` / `7 (5)`** (`0` tir du Betis après la `66e` !) | `14 (9)` / `12 (8)` |
| **Tirs cadrés / Tirs contrés** | `3` (`4` contrés) / `0` (`1` contré) | `2` (`2` contrés) / `3` (`0` contré) | `5` (`6` contrés) / `3` (`1` contré) |
| **Corners** (`dont attendus sur CPA`) | `3` (`0.00`) / `0` (`0.00`) | `6` (`0.06`) / `2` (`0.10`) | `9` (`0.06`) / `2` (`0.10`) |

---

## 2. Diagnostic symétrique : ce que `methode/08` a vu juste vs les `4` causes exactes du `0` but du Betis

### A. Ce qui a fonctionné exactement comme prévu dans notre audit
1. **La fin de la disette du Rayo en seconde période (`72e`)** : notre tri des dynamiques avait classé les deux `0 - 1` du Rayo dans *Dynamiques qui S'ARRÊTENT* et ciblé `Jorge de Frutos` + `Isi Palazón` plutôt que `Sergio Camello`. Sur la pelouse :
   - **`Sergio Camello` a enchaîné un `6e` match consécutif sans marquer** malgré `5` tirs (`0.40` attendu, `1` grosse occasion manquée et un poteau à la `59e` !).
   - **`Isi Palazón` (`8.0`, `2` grosses occasions créées) a servi `Jorge de Frutos` (`72e`)**, auteur d'une frappe croisée chirurgicale dans la surface (`0.11` avant frappe → **`0.78` cadré attendu**) qui a logiquement transpercé le bouclier d'`Álvaro Vallés` (`+0.02` aujourd'hui).

### B. Pourquoi le Real Betis est resté à `0` but et `0` grosse occasion (`4` ressorts mécaniques cumulés)
1. **Cause n°1 (découverte majeure pour la `Piste 5` — *qui* exactement était fatigué de mardi à Bratislava ?)** :
   - En voyant `89.0` heures de repos depuis le voyage de mardi soir au Slovan Bratislava (`0 - 2`), notre fiche a supposé que la fatigue ouvrirait *la défense et le double pivot* du Betis en seconde période.
   - **L'ouverture de la feuille de match de mardi soir prouve exactement l'inverse !** À Bratislava, `Pellegrini` avait mis **toute sa défense et son meneur reculé au repos complet** (`Marc Bartra 0'`, `Natan 0'`, `Héctor Bellerín 0'`, `Júnior Firpo 0'`, `Pablo Fornals 0'`, `Marc Roca 45'`), mais avait **tiré sur ses `4` attaquants titulaires (`Abdessamad Ezzalzouli 87'`, `Antony 75'`, `Isco 63'`, `Juan Hernández 63'`)** !
   - Conséquence physique implacable à `13 h 00` UTC : la défense fraîche du Betis a tenu le choc (`0.80` attendu subi), **mais l'attaque du Betis s'est littéralement éteinte dès la `52e` minute** ! À la `63e` (`à 0 - 0`), `Pellegrini` a dû sortir simultanément `Antony` et `Juan Hernández` (`0 / 4` duel au sol gagné) pour lancer le jeune `José Antonio Morante` (`18` ans, `5.9`, `0` tir, `0` dribble) et `Troy Parrott` (`0` tir) tout en laissant `Rodrigo Riquelme` sur le banc. **Résultat : entre la `52e` et la `96e` minute (`44` minutes, dont `24` mené au score chez lui !), le Betis n'a tenté qu'UN SEUL tir (`66e`, frappe contrée de `25` m du stoppeur `Bartra` à `0.015` attendu) et `0` tir de la `66e` à la fin !**
2. **Cause n°2 (coup tactique `H-1` de `Beñat San José` non visible la veille — `Ligne 6`)** :
   - Au lieu d'aligner un défenseur central remplaçant fragile (`Mujaid Sadick` / `Kumbulla`) et `Pathé Ciss` au milieu comme supposé la veille, **`San José` a reculé `Pathé Ciss` en défense centrale à côté de `Florian Lejeune` et titularisé le jeune récupérateur `Gnangoro Bouare` (`86'`) devant eux** !
   - **`Pathé Ciss` (`8.1`, homme du match de champ)** a tout verrouillé : `3` tirs contrés, `7` dégagements (`4` de la tête), `3` interceptions, `0` dribble subi et `7 / 10` duels gagnés. Avec `Lejeune` (`2` contres, `6` dégagements), ils ont contré `6` des `14` tirs andalous et limité le Betis à **`0` grosse occasion sur `95` minutes (`0.055` attendu par tir)** !
3. **Cause n°3 (neutralisation totale des coups de pied arrêtés du Betis — `0.06` attendu sur `9` corners)** :
   - Le Betis avait débloqué Elche et Málaga grâce à `Marc Bartra` sur phases arrêtées ; aujourd'hui, malgré **`9` corners obtenus**, l'impact aérien de `Pathé Ciss` et `Lejeune` a réduit les `9` corners andalous à **`0.06` but attendu cumulé** (`2` têtes inoffensives à `0.017` et `0.043`).
4. **Cause n°4 (rebond d'`Emil Audero` sur les seules frappes cadrées d'`Isco`)** :
   - Seul créateur béticois tranchant en première période (`4` tirs, `5` dribbles réussis, `10 / 13` duels gagnés, **`0.79` cadré attendu à lui seul sur `0.24` avant frappe**), `Isco` est tombé sur un **`Emil Audero` impérial (`8.2`, `5 / 5` arrêts dont `3` plongeons, `+0.93` but évité)** aux `17e` (`0.304`), `40e` (`0.332`) et `50e` (`0.151`) minutes.

---

## 3. Leçons méthodologiques extraites et injectées immédiatement

1. **Affinage impératif de la `Piste 5` (`Fatigue < 96 h`) dans [`04_pistes_a_prouver.md`](../../methode/04_pistes_a_prouver.md)** : ne **jamais** imputer une fatigue européenne globale à toute une équipe sans relever **ligne par ligne les minutes jouées `3`–`4` jours plus tôt**. Lorsqu'un entraîneur a reposé toute sa ligne arrière (`0'`) mais a fait jouer `63'` à `87'` à ses `4` attaquants titulaires sans remplaçants créatifs (`Lo Celso`/`Ceballos` blessés), la fatigue de seconde période **ne provoque pas une ouverture défensive (`2 - 1`), elle provoque une panne sèche offensive (`0.07` attendu dans le jeu en `2e` MT, `0 - 1`)** !
2. **Mise à jour de [`07_index_erreurs_predictions.md`](../../methode/07_index_erreurs_predictions.md)** : enregistrement de ce `33e` match reverse-analysé sous la `Cause n°3` (volume de petits tirs sans grosse occasion `0 / 14`) croisée avec la `Piste 5` par ligne d'effectif.
