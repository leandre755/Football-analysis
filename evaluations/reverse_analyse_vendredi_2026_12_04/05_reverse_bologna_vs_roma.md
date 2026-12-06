# Reverse-analyse (`#05`) — Bologna `1 - 0` Roma

- **Compétition et coup d'envoi** : Serie A, vendredi `04/12/2026`, `19 h 45` UTC.
- **Fiche figée avant le coup d'envoi** : [`05_bologna_vs_roma.md`](../vendredi_2026_12_04_prematch_v1/05_bologna_vs_roma.md) (aucune note ni prédiction modifiée après le coup d'envoi).
- **Sources du match** : premier relevé du `05/12` (`resultats_vendredi_04_12.json`, match `5749771`, retiré avec les données brutes de la campagne et lisible dans l'historique du dépôt), puis [page publique FotMob](https://www.fotmob.com/match/5749771) relue le `06/12` (buts attendus révisés). Comptes rendus : [Flashscore](https://www.flashscore.co.uk/news/football-serie-a-roma-suffer-first-loss-of-serie-a-season-to-bologna-after-malen-misses-penalty/p2RWGFa3/), [TMW](https://www.tuttomercatoweb.com/serie-a/pobega-segna-malen-sbaglia-rigore-ko-roma-gode-bologna-1-0-2300521), [TMW sur le penalty](https://www.tuttomercatoweb.com/serie-a/ibra-lautaro-tocca-malen-17-rigore-parato-skorupski-2-2300511), [TMW sur Wesley](https://www.tuttomercatoweb.com/serie-a/gasperini-perde-lotta-scudetto-2027-lesione-wesley-2300985). Buteurs et passeurs des `13` matchs de Rome relus dans les données gardées avant la purge.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` | `1 - 0` | Raté |
| Score final | `1 - 2` | `1 - 0` | Raté |
| `MT / Fin` | `V2 / V2` | `V1 / V1` | Raté |
| `1re MT / 2e MT` séparées | `V2 / V2` (ses propres scores donnaient `V2 / X`) | `V1 / X` | Raté |
| **Prédiction principale : Roma marque avant la pause** | Note B `7,5 / 10` | fréquence habituelle `43 %` | **ÉCHOUÉE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `44e` Tommaso Pobega pour Bologna.
- **Occasions (domicile - extérieur)** : buts attendus `0,90 - 2,65` (1re MT `0,69 - 0,79`, 2e MT `0,22 - 1,86`, dont `0,79` pour le penalty de `Malen`), tirs `13 - 21` dont cadrés `7 - 4`, grosses occasions `2 - 5` (toutes manquées), ballons touchés dans la surface adverse `23 - 48` (2e MT `7 - 31`).
- **Corners et discipline** : corners `3 - 10` (1re MT `2 - 3`, 2e MT `1 - 7`), cartons jaunes `1 - 5`, rouges `0 - 0`, fautes `14 - 19`.

## 2. Composition et lecture d'entraîneur (`Piste 35`)

- **Rome (`Gasperini`, `3-4-2-1`)** : `Malen` et `Soulé` commencent sur le banc, ensemble, pour la première fois de la saison ; `Castro` (`2` titularisations avant ce soir) débute en pointe, avec `Dybala` et `Mora` derrière lui. `Koné`, `Hermoso` et `N'Dicka` sont aussi sur le banc. Aucun compte rendu lu ne donne la raison ; la fiche notait seulement que Rome jouait la Ligue des champions quatre jours plus tard (`08/12`), sans en tirer de rotation probable. La fiche avait elle-même écrit que sans `Malen` la note devait descendre à `6,5` : la condition s'est réalisée, la note n'a pas bougé.
- **Bologne (`Palladino`, `3-4-2-1`)** : toutes ses certitudes débutent. `Miranda`, annoncé indisponible, est sur le banc et entre dès la `31e` ; `Theate` sort à la pause en boitant.
- **Blessure** : `Wesley`, piston gauche de Rome et passeur régulier, sort à la `14e` (déchirure de l'adducteur, au moins trois semaines selon TMW).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Une première mi-temps équilibrée** (`0,69` contre `0,79` but attendu, `16` ballons dans la surface contre `17`). La meilleure occasion de Rome arrive tôt : `Wesley` élimine `Ferguson` et sert `Castro`, qui tire à côté à deux pas du but (`0,43` but attendu). Puis `Wesley` se blesse.
2. **`44e`, `1 - 0`** : coup franc de `Ferguson`, la défense de Rome repousse mal, `Pobega` reprend du gauche à l'entrée de la surface (`0,07` but attendu). Un but de second ballon sur coup de pied arrêté.
3. **`46e`, Rome change de visage** : `Gasperini` fait entrer `Malen` et `Soulé`. Rome touche `31` ballons dans la surface après la pause contre `17` avant ; `Soulé` tire dans les trois minutes.
4. **Vers la `53e`, le penalty** : `Malen` attire `Casale` dans la faute dans la surface. L'action est créée par `Malen` lui-même, quelques minutes après son entrée : c'est une vraie occasion. `Skorupski` arrête le tir (son `17e` penalty arrêté sur `78` en carrière selon TMW).
5. **La fin** : Rome assiège (`70 %` de possession, `7` corners contre `1`), des occasions manquées après la pause (`Koulierakis` de la tête, `N'Dicka`, `Pisilli`, `Lulli`), `Skorupski` repousse encore `Malen`. Bologne défend bas et tient.

### 3.2 Ce qui a manqué : « Rome marque avant la pause »

- **La série « Rome marque avant la pause » avait des auteurs, et ils étaient sur le banc.** Rome avait marqué avant la pause dans `9` matchs sur `13` ; sur ses `19` buts de première mi-temps, `11` portaient la marque de `Malen` ou de `Soulé` (but ou passe décisive), dont `8` pour `Malen`. Jamais encore les deux n'avaient commencé ensemble sur le banc. La cause du chiffre (les deux joueurs qui le fabriquaient) n'était pas là ce soir (Cause n°16).
- **La meilleure occasion est venue quand même, puis Rome a perdu son passeur gauche** : le chiffre n'était pas mort à `100 %`, `Castro` a eu la balle du `1 - 0` à la `9e`. Mais `Wesley` (`5` passes décisives) sort à la `14e`, et le reste de la mi-temps est équilibré.
- **Le but de Bologne** vient d'un second ballon sur coup franc, à la `44e` : pas d'un temps fort, d'une remise mal dégagée.

### 3.3 Après la pause : pourquoi Rome ne marque pas

- **La domination annoncée arrive au moment où `Malen` et `Soulé` entrent**, ce qui confirme qui la portait. Rome crée `1,86` but attendu après la pause, dont un penalty provoqué par `Malen` : ce n'est pas un cadeau, c'est son action qui l'a obtenu.
- **Ce qui manque, c'est la finition et le gardien d'en face** : penalty arrêté, grosses occasions manquées, tirs de la tête et de près au-dessus. `Skorupski` (note `9,2`) fait le match de sa vie, et il est un arrêteur de penalties reconnu (`17` sur `78`).
- **Bologne s'adapte** : il recule, laisse le ballon (`30 %` après la pause) et ne tire plus que `4` fois. La fiche annonçait un Bologne fragile s'il menait à la pause ; il a tenu en se repliant devant un gardien en état de grâce.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le banc de `Malen` et `Soulé`, connu une heure avant le coup d'envoi, retirait la cause de la série de buts avant la pause ; la fiche avait même écrit la condition.
- **Hasard** : le tir manqué de `Castro` à la `9e`, la blessure de `Wesley`, le second ballon de la `44e`, le penalty arrêté et la soirée de `Skorupski`.

## 4. Ce que la note aurait dû dire

`43 %` habituels pour un visiteur qui marque avant la pause. `7,5` montait de plus de trois points sur une série (`9` matchs sur `13`), et le onze réel retirait une des raisons de monter.

Point de départ avec la nouvelle règle, recalculé après le match avec les seuls chiffres d'avant-match : fréquence habituelle `43 %`, boussole neutre `62 %` (chance calculée avec les seuls buts attendus tirés des matchs passés, sans ajustement), milieu `52 %`.

## 5. Leçon

Une série d'équipe se lit avec ses auteurs : avant d'annoncer « Rome marque avant la pause », il faut savoir qui marque ces buts et vérifier qu'il joue. Une condition écrite dans la fiche (« sans `Malen`, la note descend ») ne sert que si quelqu'un la vérifie au moment des compositions ; sinon la fiche doit rester marquée « provisoire ».

## 6. Critères et pistes, un par un

Jugé après le match : `1` juste, `3` à affiner, `8` trompeurs. Un verdict dit si l'annonce s'est vue ce soir-là, pas que la cause est prouvée.

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |
| Ligne 1 | Trompeur | `Rome` devait marquer avant la pause : sans `Malen` ni `Soulé`, auteurs de `11` de ses `19` buts de première mi-temps, il n'y arrive pas. |
| Ligne 2 | Trompeur | Penchait vers `Rome`, qui perd malgré `2,65` buts attendus contre `0,90`. |
| Ligne 4 | Trompeur | Même penchant, même défaite. |
| Ligne 5 | Trompeur | Penchait vers `Rome` : défaite ; `Skorupski` (note `9,2`) arrête le penalty provoqué par `Malen` et repousse le reste. |
| Ligne 6 | Trompeur | Penchait vers `Rome`, mais c'est `Rome` qui laisse ses deux meilleurs producteurs sur le banc ; `Miranda`, annoncé indisponible, entre à la `31e`. |
| Piste 1 | Trompeur | Défense gauche annoncée à reconstruire sans `Miranda`, présent sur le banc ; `Bologne` n'encaisse pas. |
| Piste 5 | À affiner | Avantage de fraîcheur annoncé à `Bologne` : il subit après la pause (`4` tirs contre `13`), face aux deux attaquants frais de `Rome`. |
| Piste 8 | Juste | Match haché annoncé : `33` fautes et `6` jaunes. |
| Piste 13 | À affiner | `Rome` ne marque pas entre la `16e` et la `45e` ; `Bologne` n'encaisse pas, comme sa tendance le suggérait. |
| Piste 19 | Trompeur | `Bologne` menant à la pause était annoncé fragile : il tient jusqu'au bout en se repliant. |
| Piste 29 | Trompeur | Entame franche annoncée pour `Rome` : une seule grosse occasion (`9e`), puis menée à la pause. |
| Piste 34 | À affiner | Boussole `4,89 - 5,51` (`10,40` au total) ; réel `3 - 10` (`13`), dont `7 - 1` après la pause quand `Rome` assiège. |

- **Rien à juger** (aucune annonce vérifiable, condition non réalisée ou donnée absente) : lignes 3, 7 ; pistes 3, 4, 11, 12, 21b, 15, 22.
- **Pistes 25 et 35** : voir la section `2`.
- **Annoncés blessés mais présents sur la feuille de match** : `Miranda` (entré ; « incertain ») ; `Gollini` (banc ; « incertain »).

`[Claude Sonnet 5.5 — Claude Code]` (première version) · `[Claude Opus 5.5 — Claude Code]` (causes ajoutées le `06/12/2026`)
