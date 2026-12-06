# Reverse-analyse (`#24`) — Dynamo Makhachkala `1 - 2` Krylya Sovetov Samara

- **Compétition et coup d'envoi** : Premier League russe, vendredi `04/12/2026`, `16 h 30` UTC.
- **Fiche figée avant le coup d'envoi** : [`24_dynamo_makhachkala_vs_krylya_sovetov.md`](../vendredi_2026_12_04_prematch_v1/24_dynamo_makhachkala_vs_krylya_sovetov.md) (aucune note ni prédiction modifiée après le coup d'envoi).
- **Sources du match** : premier relevé du `05/12` (`resultats_vendredi_04_12.json`, match `5847249`, retiré avec les données brutes de la campagne et lisible dans l'historique du dépôt), puis [page publique FotMob](https://www.fotmob.com/match/5847249) relue le `06/12`. Comptes rendus : [Sportmail, récit](https://sportmail.ru/news/football-rus-premier/72993991/), [Sportmail, réaction d'Evseev](https://sportmail.ru/news/football-rus-premier/72993995/).

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `1 - 1` | Issue juste, score différent |
| Score final | `1 - 1` | `1 - 2` | Raté |
| `MT / Fin` | `X / X` | `X / V2` | Raté |
| `1re MT / 2e MT` séparées | `X / X` | `X / V2` | Raté |
| **Prédiction principale : Dynamo Makhachkala ne mène pas à la pause** | Note B `7,5 / 10` | fréquence habituelle `66 %` | **VALIDÉE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `6e` Miro pour Dynamo Makhachkala · `24e` Kirill Stolbov pour Krylya Sovetov Samara · `77e` Mihajlo Banjac pour Krylya Sovetov Samara.
- **Occasions (domicile - extérieur)** : buts attendus `0,96 - 1,38` (1re MT `0,86 - 0,46`, 2e MT `0,10 - 0,93`), tirs `10 - 10` dont cadrés `4 - 4`, grosses occasions `2 - 2`, ballons touchés dans la surface adverse `22 - 17` (1re MT `17 - 7`, 2e MT `5 - 10`).
- **Corners et discipline** : corners `7 - 3` (1re MT `4 - 2`, 2e MT `3 - 1`), cartons jaunes `3 - 4`, rouges `0 - 0`, fautes `12 - 16`.

## 2. Composition et lecture d'entraîneur (`Piste 35`)

- **Dynamo Makhatchkala (`Evseev`, `4-2-3-1`)** : `Alarcón` et `Apshatsev` suspendus, comme prévu. `Agalarov`, son meilleur buteur (`5` buts), commence sur le banc ; `Miro` joue en pointe. Les certitudes de la fiche débutent.
- **Krylia Sovetov (`Bulatov`, `4-2-3-1`)** : `Pesyakov`, `Chernov` et `Bozhin` débutent, la condition est remplie. Manquent `Vityugov` et `Chesnokov` (suspendus), `Oleynikov` et `Kramarič`. `Bozhin` sort à la `44e` ; `Banjac` entre à la `65e`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **`6e`, `1 - 0`** : centre du latéral `Makhamadzhonov`, tête de `Miro` (`0,09` but attendu). `Miro` avait déjà eu une grosse occasion dès la `1re` minute.
2. **`24e`, `1 - 1`** : `Stolbov` égalise (`0,10`). Dynamo garde l'avantage du jeu avant la pause (`0,86` contre `0,46` but attendu, `17` ballons dans la surface contre `7`). Pause `1 - 1`.
3. **Après la pause, Krylia prend la main** : selon `Evseev`, Krylia « s'est réorganisé » à la pause. Dynamo ne crée plus rien (`0,10` but attendu), Krylia manque une grosse occasion (`Rahmanović`, `56e`) et domine sans marquer jusqu'à la `77e`.
4. **`77e`, `1 - 2`** : `Banjac`, entré à la `65e`, marque après une grosse erreur de sortie du gardien `Timur Magomedov`.
5. **Les changements de Dynamo** (`46e`, `64e`, `69e`, `80e`) n'apportent rien : `Evseev` reconnaît avoir « fait entrer les mauvais joueurs ».

### 3.2 Ce qui a tenu : « Dynamo Makhatchkala ne mène pas à la pause »

- **La raison écrite n'a pas tenu, la conclusion si.** La fiche voyait un Dynamo qui n'avait jamais mené à la pause chez lui (`1` but avant la pause en `7` réceptions) et resterait bas, sans `Alarcón` ni `Apshatsev`. Or Dynamo marque à la `6e` et domine la mi-temps. C'est l'égalisation de `Stolbov` à la `24e` qui sauve la prédiction.
- **Pourquoi Dynamo a pu marquer tôt** : il ne restait pas bas ce soir ; ses latéraux montaient (but sur centre de `Makhamadzhonov`), face à une défense de Krylia privée de `Vityugov` et `Chesnokov`. La série « ne mène jamais à la pause » était une habitude faite de `0 - 0` (`3` des `7` réceptions), pas un mécanisme (Cause n°19).

### 3.3 Pourquoi `1 - 2` et pas le `1 - 1` prévu

- **Krylia a mieux géré la seconde mi-temps** : il se réorganise à la pause, Dynamo s'éteint, et le remplaçant `Banjac` marque.
- **Le but décisif vient d'une erreur du gardien** de Dynamo (note `4,9`) : Krylia, qui dominait mais avait manqué sa grosse occasion de la `56e`, marque sur cette erreur.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : peu de choses ; le banc de `Agalarov` et un Dynamo qui s'éteint souvent après la pause (il avait perdu la seconde mi-temps dans `7` de ses `10` matchs à égalité à la pause).
- **Hasard** : le but tôt de `Miro`, l'égalisation de `Stolbov`, l'erreur de sortie du gardien.

## 4. Ce que la note aurait dû dire

Réussite obtenue par un autre chemin que celui décrit. Avec `66 %` environ de chance habituelle, la note `7,5` n'était pas justifiée par le « jamais mené à la pause chez lui ».

Point de départ avec la nouvelle règle, recalculé après le match avec les seuls chiffres d'avant-match : fréquence habituelle `66 %`, boussole neutre `77 %` (chance calculée avec les seuls buts attendus tirés des matchs passés, sans ajustement), milieu `71 %`.

## 5. Leçon

Une prédiction peut tenir alors que sa raison est démentie : ici, Dynamo mène dès la `6e` et n'est rattrapé qu'à la `24e`. Une série « ne mène jamais à la pause » faite de `0 - 0` ne dit pas qu'une équipe ne marquera pas tôt ; il faut regarder si elle crée avant la pause.

## 6. Critères et pistes, un par un

Jugé après le match : `5` justes, `3` à affiner, `3` trompeurs. Un verdict dit si l'annonce s'est vue ce soir-là, pas que la cause est prouvée.

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |
| Ligne 1 | À affiner | `Krylya` gagne, mais `Dynamo` ouvre le score à la `6e`, ce qu'il n'avait jamais fait chez lui en 1re mi-temps. |
| Ligne 4 | Juste | `Krylya` gagne. |
| Ligne 5 | À affiner | Attaque de `Dynamo` en panne : `0,10` but attendu après la pause, mais un but tôt. |
| Ligne 6 | Juste | `Dynamo`, à recomposer, perd. |
| Piste 1 | Juste | Défense recomposée de `Dynamo` : `2` buts encaissés. |
| Piste 13 | Trompeur | Les deux devaient marquer surtout après la pause : `1 - 1` dès la `24e`. |
| Piste 16 | À affiner | Bloc à cinq évoqué pour `Dynamo` : il joue en `4-2-3-1`. |
| Piste 22 | Juste | La paire centrale de `Krylya` débute ; `Dynamo` joue sans `Alarcón`, comme prévu. |
| Piste 24 | Trompeur | `0 - 0` donné score de pause le plus probable : `1 - 1`. |
| Piste 29 | Trompeur | `Dynamo` et `Krylya` devaient céder en fin de 1re mi-temps : aucun but entre la `31e` et la pause. |
| Piste 34 | Juste | Boussole `4,41 - 4,18` (`8,59` au total) ; réel `7 - 3` (`10`). |

- **Rien à juger** (aucune annonce vérifiable, condition non réalisée ou donnée absente) : lignes 2, 3, 7 ; pistes 5, 7, 8, 11, 12, 21b, 14, 19, 21a, 33.
- **Pistes 25 et 35** : voir la section `2`.
- **Annoncés blessés mais présents sur la feuille de match** : `Sandrachuk` (banc ; retour estimé mi-décembre).

`[Claude Sonnet 5.5 — Claude Code]` (première version) · `[Claude Opus 5.5 — Claude Code]` (causes ajoutées le `06/12/2026`)
