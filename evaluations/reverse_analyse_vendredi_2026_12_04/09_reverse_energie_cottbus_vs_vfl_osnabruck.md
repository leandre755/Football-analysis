# Reverse-analyse (`#09`) — Energie Cottbus `2 - 1` VfL Osnabrück

- **Compétition et coup d'envoi** : 2. Bundesliga, vendredi `04/12/2026`, `17 h 30` UTC.
- **Fiche d'avant-match** : [`09_energie_cottbus_vs_vfl_osnabruck.md`](../vendredi_2026_12_04_prematch_v1/09_energie_cottbus_vs_vfl_osnabruck.md) (retouchée après le coup d'envoi ; le journal des retouches ne montre aucune note ni prédiction modifiée).
- **Sources du match** : premier relevé du `05/12` (`resultats_vendredi_04_12.json`, match `5881745`, retiré avec les données brutes de la campagne et lisible dans l'historique du dépôt), puis [page publique FotMob](https://www.fotmob.com/match/5881745) relue le `06/12`. Dépêches : [Volksstimme, côté Cottbus](https://www.volksstimme.de/panorama/cottbus-gewinnt-aufsteigerduell-gegen-osnabruck-4368340), [Volksstimme, côté Osnabrück](https://www.volksstimme.de/panorama/vfl-osnabruck-verliert-aufsteigerduell-in-cottbus-4368344). Onze et occasions des matchs d'Osnabrück relus dans les données gardées avant la purge.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` | `1 - 1` | Raté |
| Score final | `1 - 1` | `2 - 1` | Raté |
| `MT / Fin` | `V1 / X` | `X / V1` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V2` | `X / V1` | Raté |
| **Prédiction principale : Au moins 2 buts dans le match** | Note B `6,0 / 10` | fréquence habituelle `79 %` | **VALIDÉE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `10e` Daniel-Kofi Kyereh (penalty) pour VfL Osnabrück · `37e` Justin Butler pour Energie Cottbus · `60e` Christian Kinsombi pour Energie Cottbus.
- **Occasions (domicile - extérieur)** : buts attendus `1,98 - 2,60` (1re MT `1,22 - 1,47`, 2e MT `0,76 - 1,13`), tirs `20 - 17` dont cadrés `9 - 5`, grosses occasions `3 - 5`, ballons touchés dans la surface adverse `25 - 36`.
- **Corners et discipline** : corners `5 - 9` (1re MT `4 - 2`, 2e MT `1 - 7`), cartons jaunes `2 - 1`, rouges `0 - 0`, fautes `9 - 10`.

## 2. Composition et lecture d'entraîneur (`Piste 35`)

- **Cottbus (`Wollitz`, `3-4-2-1`)** : les certitudes débutent, dont `Ciğerci` et `Butler` (`7` buts et passes chacun, les deux meilleurs producteurs). `Bogdanov` (`3` buts en `2` titularisations) est en pointe. `Copado` et `Erlein`, titulaires habituels, manquent.
- **Osnabrück (`Timo Schultz`, `3-4-2-1`)** : `Kyereh`, recrue venue de Fribourg, débute pour le sixième match de suite ; `Meißner` (`4` buts) en pointe. `Faber` (`3` passes décisives) commence sur le banc.
- Les deux équipes jouent dans le même système, comme prévu.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **`10e`, `0 - 1` sur penalty** : `Kyereh` entre dans la surface et `Butler` le fait tomber ; `Kyereh` transforme. Le penalty prolonge un début de match où `Kyereh` fait tout : dans la foulée, il a encore deux grosses occasions (`12e` en contre, `0,49` but attendu ; `18e`, `0,16`). Osnabrück menace vraiment, ce n'est pas un penalty tombé de nulle part.
2. **Cottbus reprend le ballon** (`66 %` avant la pause) : `Bogdanov` voit sa tête à bout portant arrêtée par `Krumrey` à la `27e` (`0,79` but attendu), puis `Butler` égalise d'une frappe sèche à la `37e`. Pause `1 - 1`.
3. **`60e`, `2 - 1`** : `Ciğerci` lance `Kinsombi` en profondeur, qui bat `Krumrey`. Juste avant, `Boziaris` avait touché le poteau (`57e`). À la `70e`, un penalty pour Cottbus est annulé par l'arbitrage vidéo.
4. **Fin de match** : Osnabrück pousse (`7` corners après la pause, pression nettement de son côté après la `75e`), Cottbus défend « avec sacrifice » selon la dépêche et tient.

### 3.2 Ce qui a tenu : « au moins 2 buts dans le match »

- **La raison écrite a tenu : Cottbus encaisse chez lui.** Il avait encaissé dans ses `6` réceptions, et chacune avait eu au moins `2` buts. Ce soir encore il concède `2,60` buts attendus et `5` grosses occasions. Cottbus est une équipe qui a le ballon chez lui (`61 %` ce soir) et laisse des contres derrière : c'est sur un contre que `Kyereh` aurait pu faire `0 - 2` à la `12e`.
- **Les deux attaques avaient leurs producteurs** : `Ciğerci` (passe du `2 - 1`) et `Butler` (but du `1 - 1`) côté Cottbus, `Kyereh` côté Osnabrück. Quatre grosses occasions avant la pause : le `2` buts était déjà en route.
- **La panne d'Osnabrück, citée comme frein, n'en était pas une.** Osnabrück n'avait pas marqué en `4` matchs, mais il avait créé `1,27` but attendu contre Kaiserslautern et `0,97` à Wolfsburg : une panne de réussite plus qu'une panne de jeu, avec `Kyereh` titulaire dans tous ces matchs. La fiche l'a lue comme un frein sans regarder les occasions (Cause n°19 : une série n'est pas un mécanisme).

### 3.3 Pourquoi `2 - 1` et pas le `1 - 1` prévu

- **La fiche voyait Cottbus mener puis se faire rejoindre**, sur le modèle de ses matchs à domicile. Ce soir l'ordre s'inverse : c'est Osnabrück qui marque d'abord, et Cottbus qui revient puis passe devant. Cottbus restait sur huit matchs sans victoire ; menant, il s'est accroché au lieu de céder comme contre St. Pauli ou Bochum.
- **Le `2 - 2` était possible** : Osnabrück crée `1,13` but attendu après la pause et domine la fin, sans grosse occasion cadrée (`0,22` but attendu sur ses tirs cadrés après la pause).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : un Cottbus qui concède à domicile, un Osnabrück qui créait malgré sa panne, `Kyereh` titulaire.
- **Hasard** : l'ordre des buts (Osnabrück d'abord), le poteau de `Boziaris`, le penalty de Cottbus annulé à la `70e`.

## 4. Ce que la note aurait dû dire

`79 %` habituels. `6,0` est la plus basse des `29` notes de championnat, placée bien sous l'habitude sans cause qui le justifie.

Point de départ avec la nouvelle règle, recalculé après le match avec les seuls chiffres d'avant-match : fréquence habituelle `79 %`, boussole neutre `83 %` (chance calculée avec les seuls buts attendus tirés des matchs passés, sans ajustement), milieu `81 %`.

## 5. Leçon

Une « panne » de buts se vérifie avec les occasions : une équipe qui crée mais ne marque pas n'est pas une équipe qui ne marquera pas. Ici, la raison principale (Cottbus encaisse chez lui) était juste ; le frein (la panne d'Osnabrück) était un faux frein.

## 6. Critères et pistes, un par un

Jugé après le match : `3` justes, `0` à affiner, `6` trompeurs. Un verdict dit si l'annonce s'est vue ce soir-là, pas que la cause est prouvée.

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |
| Ligne 1 | Juste | Des buts à `Cottbus` (`3`) ; `Osnabrück` ne marque qu'un penalty, mais obtenu sur une percée de `Kyereh`, qui enchaîne deux autres grosses occasions. |
| Ligne 5 | Trompeur | L'attaque d'`Osnabrück` était dite réellement faible : `2,60` buts attendus et `5` grosses occasions, dont le penalty provoqué par `Kyereh`. |
| Ligne 7 | Trompeur | Penchait vers `Cottbus` aux corners : `5` contre `9`. |
| Piste 8 | Trompeur | Beaucoup de fautes annoncées : `19` seulement, avec `3` jaunes. |
| Piste 13 | Trompeur | `Cottbus` devait marquer tôt et s'effondrer tard : il encaisse tôt et gagne. |
| Piste 21a | Juste | Pas de croisement net annoncé : `3` jaunes. |
| Piste 22 | Juste | Le trio `Fabinski` – `Müller` – `Wiemann` débute. |
| Piste 29 | Trompeur | `Cottbus` devait souvent marquer le premier : c'est `Osnabrück`. |
| Piste 34 | Trompeur | Boussole `6,42 - 4,70` (`11,12` au total) ; réel `5 - 9` (`14`). |

- **Rien à juger** (aucune annonce vérifiable, condition non réalisée ou donnée absente) : lignes 2, 3, 4, 6 ; pistes 1, 11, 12, 21b, 14, 19, 23, 32.
- **Pistes 25 et 35** : voir la section `2`.

`[Claude Sonnet 5.5 — Claude Code]` (première version) · `[Claude Opus 5.5 — Claude Code]` (causes ajoutées le `06/12/2026`)
