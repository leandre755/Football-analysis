# Reverse-analyse (`#06`) — Pisa `2 - 0` Sampdoria

- **Compétition et coup d'envoi** : Serie B, vendredi `04/12/2026`, `19 h 30` UTC.
- **Fiche figée avant le coup d'envoi** : [`06_pisa_vs_sampdoria.md`](../vendredi_2026_12_04_prematch_v1/06_pisa_vs_sampdoria.md) (aucune note ni prédiction modifiée après le coup d'envoi).
- **Sources du match** : premier relevé du `05/12` (`resultats_vendredi_04_12.json`, match `5967187`, retiré avec les données brutes de la campagne et lisible dans l'historique du dépôt), puis [page publique FotMob](https://www.fotmob.com/match/5967187) relue le `06/12` (buts attendus révisés). Comptes rendus : [TMW, résumé](https://www.tuttomercatoweb.com/serie-b/pisa-passa-finale-ritrova-vittoria-2-0-sampdoria-2300514), [TMW, notes des joueurs](https://www.tuttomercatoweb.com/serie-b/pisa-sampdoria-2-0-pagelle-rao-scatenato-giornata-insigne-2300528). Déplacements de la Sampdoria relus mi-temps par mi-temps dans les données gardées avant la purge.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` | `0 - 0` | Raté |
| Score final | `1 - 1` | `2 - 0` | Raté |
| `MT / Fin` | `V2 / X` | `X / V1` | Raté |
| `1re MT / 2e MT` séparées | `V2 / X` (ses propres scores donnaient `V2 / V1`) | `X / V1` | Raté |
| **Prédiction principale : Sampdoria encaisse avant la pause** | Note B `7,0 / 10` | fréquence habituelle `50 %` | **ÉCHOUÉE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `83e` Mattéo Tramoni pour Pisa · `90e+3` Tommaso Marras pour Pisa.
- **Occasions (domicile - extérieur)** : buts attendus `1,62 - 0,46` (1re MT `0,39 - 0,26`, 2e MT `1,23 - 0,20`), tirs `21 - 10` dont cadrés `10 - 2`, ballons touchés dans la surface adverse `37 - 15`, arrêts des gardiens `2 - 8`.
- **Corners et discipline** : corners `13 - 6` (1re MT `7 - 3`, 2e MT `6 - 3`), cartons jaunes `4 - 1`, rouges `0 - 0`, fautes `11 - 7`.

## 2. Composition et lecture d'entraîneur (`Piste 35`)

- **Pise (`Bianco`, `4-2-3-1`)** : ses quatre premiers producteurs débutent (`Tramoni`, `Pittarello`, `Marras`, `Moreo`). `Zanon` commence sur le banc et `Scuffet` garde le but. `Bianco` change à la `63e` et à la `64e` : `Zanon` et surtout `Rao`, qui va débloquer le match.
- **Sampdoria (`D'Angelo`, `4-1-4-1`)** : `Delli Carri` suspendu, `Vindahl Jensen` absent ; `Krastev` garde le but. `Makoumbou`, présenté comme sûr (`12` titularisations sur `12`), commence sur le banc et n'entre qu'à la `70e`, avec `Karamoh` à la place d'`Insigne`. `Begić` sort à la pause (`Depaoli` entre).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Une première mi-temps fermée** : Pise a un peu plus le ballon (`54 %`) et `7` corners, mais ne crée presque rien (`0,39` but attendu, aucune grosse occasion). La Sampdoria est « ordonnée », laisse peu d'espaces et contre de temps en temps (TMW) ; sa seule grosse occasion du match tombe avant la pause. `0 - 0` à la pause.
2. **Après la pause, Pise accélère** : `21` ballons touchés dans la surface contre `9`, `6` tirs cadrés contre `0`. `Pittarello` est arrêté sur un contre à la `58e` (`0,33` but attendu) ; `Krastev` multiplie les arrêts (`8` sur le match).
3. **`64e`, l'entrée de `Rao`** : TMW écrit qu'il « fait sauter le match » par son énergie et ses appels ; c'est une de ses déviations qui lance l'action décisive.
4. **`83e`, `1 - 0`** : centre de `Correia`, reprise du droit de `Tramoni` (`0,29` but attendu).
5. **`90e+3`, `2 - 0`** : la Sampdoria, obligée d'attaquer, perd le ballon à la relance (`Ravanelli`) ; `Marras` conclut le contre (`0,15` but attendu).

### 3.2 Ce qui a manqué : « la Sampdoria encaisse avant la pause »

- **Le chiffre venait d'une autre Sampdoria.** La fiche s'appuyait sur `8` buts encaissés avant la pause en `8` déplacements. Relus un par un, `7` de ces `8` buts datent d'avant l'arrivée de `D'Angelo` le `24/10` : `1` à Cesena, `2` à Palerme, `4` à Avellino. Depuis qu'il est là, la Sampdoria n'avait encaissé qu'un but avant la pause en `4` déplacements (à Padoue). La fiche savait que `D'Angelo` était arrivé le `24/10`, mais ne l'a pas utilisé pour trier le chiffre (Cause n°16).
- **Le chiffre était aussi gonflé par un seul match** : `4` des `8` buts viennent du même soir à Avellino. Une moyenne de `1` but par match cachait en réalité `4` déplacements sur `8` sans encaisser avant la pause.
- **Ce que le match a montré** : la Sampdoria de `D'Angelo` se tient avant la pause, même amputée ; Pise, qui marque beaucoup sur corner (`8` de ses `22` buts), n'a rien tiré de ses `7` corners de première mi-temps.
- **Une erreur d'écriture en plus** : la fiche disait que la Sampdoria encaisserait la première, mais notait `0 - 1` à la pause, « victoire Sampdoria » et `2 / X`. Dans l'ordre domicile - extérieur, il fallait `1 - 0`.

### 3.3 Pourquoi Pise gagne quand même

- **La domination de Pise était réelle**, et elle s'est construite après la pause : `1,23` but attendu contre `0,20`, `10` tirs cadrés sur le match. Ce n'est pas la Sampdoria qui s'effondre, c'est Pise qui monte en pression, puis un remplaçant (`Rao`) qui casse le bloc.
- **Pourquoi si tard ?** Parce que `Krastev` tient longtemps (TMW souligne une série d'arrêts de haut niveau) et que Pise n'avait pas de grosse occasion avant la `58e`. Le second but est la suite logique d'une équipe menée qui se découvre à la `90e`.
- **Fin de match : la Sampdoria n'a plus rien** : `0` tir cadré après la pause ; `Insigne`, son meilleur producteur, est passé à côté (note `5` chez TMW) et sort à la `70e` ; les changements de `D'Angelo` n'ont rien changé.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le tri du chiffre par entraîneur (`7` des `8` buts avant `D'Angelo`) et par match (`4` à Avellino) ; un Pise qui monte en puissance chez lui.
- **Hasard** : la forme de `Krastev`, qui retarde le premier but jusqu'à la `83e` ; l'impact précis de `Rao`.

## 4. Ce que la note aurait dû dire

`50 %` habituels pour un visiteur qui encaisse avant la pause. La série (`8` buts encaissés avant la pause en `8` déplacements) ne suffisait pas à ajouter deux points : elle compte des buts, pas les matchs où il y en a eu un.

Point de départ avec la nouvelle règle, recalculé après le match avec les seuls chiffres d'avant-match : fréquence habituelle `50 %`, boussole neutre `59 %` (chance calculée avec les seuls buts attendus tirés des matchs passés, sans ajustement), milieu `54 %`.

## 5. Leçon

Un total de buts encaissés « avant la pause » se trie avant d'être cité : sous quel entraîneur, et combien de matchs il couvre vraiment (un `4 - 1` à lui seul fait la moitié du chiffre ici). Quand l'entraîneur a changé, seuls les matchs de l'entraîneur en place disent comment l'équipe défend aujourd'hui.

## 6. Critères et pistes, un par un

Jugé après le match : `3` justes, `0` à affiner, `3` trompeurs. Un verdict dit si l'annonce s'est vue ce soir-là, pas que la cause est prouvée.

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |
| Ligne 1 | Juste | `Pisa` gagne chez lui `2 - 0` ; le but encaissé en fin de 1re mi-temps n'arrive pas. |
| Ligne 4 | Juste | `Sampdoria` perd et ne cadre que `2` tirs. |
| Ligne 6 | Juste | `Sampdoria`, la plus amputée, perd (sans preuve que les absences en soient la cause). |
| Piste 13 | Trompeur | `Sampdoria` devait encaisser avant la pause et `Pisa` marquer tôt : `0 - 0` à la pause, premier but à la `83e`. |
| Piste 29 | Trompeur | Deux régimes d'entame ouverts annoncés : `0 - 0` à la pause. |
| Piste 34 | Trompeur | Boussole `4,52 - 5,18` (`9,70` au total) ; réel `13 - 6` (`19`). |

- **Rien à juger** (aucune annonce vérifiable, condition non réalisée ou donnée absente) : lignes 2, 3, 5, 7 ; pistes 1, 4, 5, 7, 8, 11, 12, 21b, 15, 17 (la piste vise la perte d'un objectif majeur ; un revers après quatre victoires n'en est pas un), 19, 20, 24.
- **Pistes 25 et 35** : voir la section `2`.

`[Claude Sonnet 5.5 — Claude Code]` (première version) · `[Claude Opus 5.5 — Claude Code]` (causes ajoutées le `06/12/2026`)
