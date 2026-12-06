# Reverse-analyse (`#07`) — Bayern München `1 - 0` Paderborn

- **Compétition et coup d'envoi** : Bundesliga, vendredi `04/12/2026`, `19 h 30` UTC.
- **Fiche figée avant le coup d'envoi** : [`07_bayern_munchen_vs_paderborn.md`](../vendredi_2026_12_04_prematch_v1/07_bayern_munchen_vs_paderborn.md) (aucune note ni prédiction modifiée après le coup d'envoi).
- **Sources du match** : premier relevé du `05/12` (`resultats_vendredi_04_12.json`, match `5881244`, retiré avec les données brutes de la campagne et lisible dans l'historique du dépôt), puis [page publique FotMob](https://www.fotmob.com/match/5881244) relue le `06/12` (buts attendus révisés). Comptes rendus : [Bundesliga](https://www.bundesliga.com/en/bundesliga/news/bayern-munich-paderborn-match-report-highlights-matchday-12-40281), [FC Bayern](https://fcbayern.com/de/news/spielberichte/2026/12/spielbericht-bundesliga-fc-bayern-sc-paderborn), [Bulinews](https://bulinews.com/bayern-reclaim-top-spot-after-olise-early-strike-and-ulreich-heroics-against-paderborn).

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` | `1 - 0` | **EXACT** |
| Score final | `3 - 0` | `1 - 0` | Issue juste, score différent |
| `MT / Fin` | `V1 / V1` | `V1 / V1` | Juste |
| `1re MT / 2e MT` séparées | `V1 / V1` | `V1 / X` | Raté |
| **Prédiction principale : Paderborn ne marque pas** | Note B `7,5 / 10` | fréquence habituelle `28 %` | **VALIDÉE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `11e` Michael Olise pour Bayern München.
- **Occasions (domicile - extérieur)** : buts attendus `2,89 - 2,37` (1re MT `1,44 - 0,60`, 2e MT `1,46 - 1,77`), tirs `23 - 18` dont cadrés `8 - 6`, grosses occasions `6 - 5` (dont `5` manquées de chaque côté), ballons touchés dans la surface adverse `31 - 33`. Les tirs cadrés de Paderborn ne valaient que `0,86` but attendu : beaucoup de ses occasions ont fini à côté.
- **Corners et discipline** : corners `7 - 4` (1re MT `2 - 1`, 2e MT `5 - 3`), cartons jaunes `2 - 1`, rouges `0 - 0`, fautes `6 - 7`.

## 2. Composition et lecture d'entraîneur (`Piste 35`)

- **Bayern (`Kompany`, `4-2-3-1`)** : le club annonce dix absents. Manquent notamment `Kane` (`12` buts et passes décisives en `9` titularisations), `Kimmich` (suspendu), `Upamecano`, `Saibari` et `Musiala` ; `Ulreich` garde le but. `Díaz` (`5` buts et passes en `5` titularisations) commence sur le banc et n'entre qu'à la `59e`. Devant, un onze très jeune : `Karl`, `Brown`, `Codjo-Evora` en pointe, `Bischof` et `Pavlović` au milieu, `Kim` et `Tah` en défense centrale. La condition d'avant-match disait que sans `Díaz` la note descendait sous `6,5` : elle n'a pas été appliquée.
- **Paderborn (`Kettemann`, `3-4-2-1`)** : `Tigges` (`5` buts et passes en `3` titularisations, dont les `8 - 1` contre Schalke) commence sur le banc et entre à la `59e` ; `Marino`, son meilleur buteur, débute.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **`11e`, `1 - 0`** : `Pavlović` intercepte une mauvaise passe de `Baack`, `Karl` sert `Olise`, qui conclut à `13` mètres (`0,53` but attendu). Le but naît d'une perte de balle de Paderborn dans son camp.
2. **Le reste de la première mi-temps** : le Bayern domine (`1,44` contre `0,60` but attendu) sans doubler la mise ; `Brown` est arrêté juste avant la pause.
3. **`46e` à `60e`, le Bayern rate le break** : `Olise` puis `Karl` deux fois (`53e`, `58e`) manquent ou voient leurs tirs arrêtés.
4. **À partir de la `59e`, Paderborn change le match** : `Tigges` entre et a la plus grosse occasion de la soirée à la `63e` (`0,63` but attendu, à côté). Après la `75e`, la pression passe nettement du côté de Paderborn ; `Philippe`, entré à la `78e`, est arrêté par `Ulreich` à la `82e` (`0,55`), `Tigges` encore sur corner à la `80e`.
5. **Fin `1 - 0`** : `Ulreich` (note `9,1`, `6` arrêts) est le joueur que toutes les sources mettent en avant.

### 3.2 Ce qui a tenu : « Paderborn ne marque pas »

- **La prédiction tient, mais pas pour la raison écrite.** La fiche s'appuyait sur un Paderborn qui ne marque pas à l'extérieur (`4` déplacements sur `5`) face à un Bayern dominateur. Le match montre l'inverse : Paderborn crée `2,37` buts attendus et `5` grosses occasions, autant que le Bayern. Il ne marque pas parce que ses tirs sont mal ajustés (`0,86` but attendu sur ses tirs cadrés) et parce qu'`Ulreich` arrête le reste. C'est une validation chanceuse (méthode/05, cas A).
- **Pourquoi Paderborn a pu créer autant** : le Bayern de ce soir n'était plus celui qui faisait la série. Sans `Kimmich` ni `Upamecano`, avec un milieu `Bischof`-`Pavlović` et une attaque de jeunes, il venait de faire `1 - 1` contre Köln et `0 - 0` à Hambourg en championnat. Le « Bayern domine à domicile » de la fiche reposait surtout sur des matchs joués avec `Kane` et les cadres absents ce soir (Cause n°16).
- **Ce que la fiche aurait pu lire** : Paderborn arrivait après un `8 - 1` contre Schalke, avec `Tigges` en forme sur le banc ; et sa série « ne marque pas dehors » venait de déplacements à Mayence, Dortmund, Mönchengladbach et Leverkusen, contre des équipes au complet.

### 3.3 Pourquoi pas `3 - 0`

- **Le Bayern a eu les occasions du `3 - 0`** (`6` grosses occasions, `2,89` buts attendus) mais les a manquées : `5` grosses occasions ratées, surtout par `Karl` et `Olise`. Sans `Kane`, personne n'était là pour finir ces actions ; `Codjo-Evora` en pointe ne tire presque pas.
- **Après l'heure de jeu, le Bayern recule** : la courbe de pression bascule vers Paderborn après la `75e`, et le Bayern finit en défendant son `1 - 0`.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la liste des absents du Bayern (dont `Kane`, `Kimmich`, `Upamecano`), `Díaz` sur le banc, et un Bayern qui venait de faire deux nuls de suite en championnat ; la condition écrite par la fiche elle-même.
- **Hasard** : la perte de balle de la `11e` qui donne le but ; le soir d'`Ulreich` ; les tirs à côté de `Tigges` et de Paderborn.

## 4. Ce que la note aurait dû dire

`28 %` habituels pour un visiteur qui ne marque pas. L'écart de niveau justifiait de monter, mais pas jusqu'à `7,5` : même la boussole d'avant-match restait sous `5` sur `10`.

Point de départ avec la nouvelle règle, recalculé après le match avec les seuls chiffres d'avant-match : fréquence habituelle `28 %`, boussole neutre `46 %` (chance calculée avec les seuls buts attendus tirés des matchs passés, sans ajustement), milieu `37 %`.

## 5. Leçon

Une prédiction validée n'est pas forcément bien fondée : il faut regarder ce que l'adversaire a créé. Ici, Paderborn a produit autant d'occasions que le Bayern, et seuls son manque de précision et `Ulreich` ont gardé la prédiction juste. Une condition écrite dans la fiche (« sans `Díaz`, la note descend ») doit être vérifiée au moment des compositions ; sinon la fiche reste « provisoire ».

## 6. Critères et pistes, un par un

Jugé après le match : `12` justes, `2` à affiner, `1` trompeur. Un verdict dit si l'annonce s'est vue ce soir-là, pas que la cause est prouvée.

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |
| Ligne 1 | Juste | `Bayern` marque et `Paderborn` non, malgré `2,37` buts attendus pour `Paderborn` (`Ulreich` noté `9,1`). |
| Ligne 2 | Juste | `Bayern` gagne. |
| Ligne 4 | Juste | `Bayern` gagne, mais d'un seul but et à occasions proches (`2,89 - 2,37`) : pas la domination suggérée. |
| Ligne 6 | Juste | `Bayern` gagne malgré ses absents. |
| Ligne 7 | Juste | `Bayern` devant aux corners (`7 - 4`). |
| Piste 1 | Juste | Défense reconstruite signalée : `Paderborn` obtient `4` grosses occasions après la pause. |
| Piste 3 | Juste | `Olise` reprend le rôle et marque ; `1` but pour `2,89` buts attendus sans `Kane`. |
| Piste 5 | Juste | Rotation annoncée et constatée (`Díaz` seulement à la `59e`). |
| Piste 8 | Trompeur | Arbitre annoncé plus siffleur que la moyenne : `13` fautes dans tout le match. |
| Piste 13 | Juste | `Bayern` marque avant la pause, `Paderborn` ne marque pas. |
| Piste 15 | Juste | `Bayern` obtient `7` corners. |
| Piste 19 | À affiner | `Paderborn`, mené à la pause, devait perdre la 2e mi-temps : elle finit `0 - 0`. |
| Piste 22 | Juste | `Bischof`, relais désigné sans `Kimmich`, est titulaire (note `8,6`). |
| Piste 29 | À affiner | But de `Bayern` avant la pause, mais à la `11e` et non en fin de mi-temps. |
| Piste 34 | Juste | Boussole `7,38 - 3,01` (`10,39` au total) ; réel `7 - 4` (`11`). |

- **Rien à juger** (aucune annonce vérifiable, condition non réalisée ou donnée absente) : lignes 3, 5 ; pistes 4, 11, 12, 21b, 17.
- **Pistes 25 et 35** : voir la section `2`.
- **Annoncés blessés mais présents sur la feuille de match** : `Ulrich` (entré ; « incertain ») ; `Batista Meier` (entré ; retour estimé début décembre) ; `Hoffmeier` (banc ; « quelques semaines »).

`[Claude Sonnet 5.5 — Claude Code]` (première version) · `[Claude Opus 5.5 — Claude Code]` (causes ajoutées le `06/12/2026`)
