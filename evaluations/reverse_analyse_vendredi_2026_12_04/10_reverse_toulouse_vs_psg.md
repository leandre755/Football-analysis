# Reverse-analyse (`#10`) — Toulouse `0 - 2` Paris Saint-Germain

- **Compétition et coup d'envoi** : Ligue 1, vendredi `04/12/2026`, `19 h 45` UTC.
- **Fiche figée avant le coup d'envoi** : [`10_toulouse_vs_psg.md`](../vendredi_2026_12_04_prematch_v1/10_toulouse_vs_psg.md) (aucune note ni prédiction modifiée après le coup d'envoi).
- **Sources du match** : premier relevé du `05/12` (`resultats_vendredi_04_12.json`, match `5803016`, retiré avec les données brutes de la campagne et lisible dans l'historique du dépôt), puis [page publique FotMob](https://www.fotmob.com/match/5803016) relue le `06/12` (buts attendus révisés). Comptes rendus : [Maxifoot](https://www.maxifoot.fr/football/article-66763.htm), [Foot01](https://www.foot01.com/ligue1/le-psg-gagne-a-toulouse-et-senvole-au-classement), [Culture PSG](https://www.culturepsg.com/news/match/toulouse-psg-live-resume-buts-video-ligue-1-2026-2027-13e-journee/61775). Déplacements du PSG relus mi-temps par mi-temps dans les données gardées avant la purge.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `0 - 2` | Raté |
| Score final | `1 - 2` | `0 - 2` | Issue juste, score différent |
| `MT / Fin` | `X / V2` | `V2 / V2` | Raté |
| `1re MT / 2e MT` séparées | `X / V2` | `V2 / X` | Raté |
| **Prédiction principale : PSG marque après la pause** | Note B `7,5 / 10` | fréquence habituelle `52 %` | **ÉCHOUÉE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `15e` Mark McKenzie (contre son camp) pour Paris Saint-Germain · `30e` Ferrán Torres pour Paris Saint-Germain.
- **Occasions (domicile - extérieur)** : buts attendus `0,60 - 1,52` (1re MT `0,06 - 0,97`, 2e MT `0,54 - 0,55`), tirs `8 - 18` dont cadrés `2 - 5`, grosses occasions `2 - 2`, ballons touchés dans la surface adverse `29 - 31` (1re MT `2 - 21`, 2e MT `27 - 10`).
- **Corners et discipline** : corners `5 - 8` (1re MT `0 - 5`, 2e MT `5 - 3`), cartons jaunes `2 - 1`, rouges `0 - 1`, fautes `12 - 8`.

## 2. Composition et lecture d'entraîneur (`Piste 35`)

- **PSG (`Luis Enrique`, `4-2-3-1`)** : `Dembélé` débute, `Akliouche` commence sur le banc. `Hakimi`, `Pacho`, `Lucas Hernández` sont aussi sur le banc, `Fabián Ruiz` est absent : seules `6` des `11` certitudes débutent. `Zaïre-Emery` joue arrière droit. Surtout, `Nuno Mendes`, que la fiche déclarait blessé et comptait comme absent, débute et donne la passe du `0 - 2`. Devant, `Ferran Torres` (`6` buts et passes) en pointe, `Mayulu` et `Godts` autour de `Dembélé`.
- **Toulouse (`Askou`, `4-4-2`)** : ses `7` certitudes débutent, dont ses trois meilleurs producteurs (`Tengstedt`, `Cásseres`, `Jørgensen`).
- **La condition d'avant-match** (« si deux des trois manquent, la note descend ») ne s'est pas déclenchée : seul `Akliouche` manquait.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Un PSG écrasant avant la pause** : `69 %` du ballon, `21` ballons touchés dans la surface de Toulouse contre `2`, `11` tirs contre `2`. Toulouse ne sort pas de son camp.
2. **`15e`, `0 - 1`** : sur une action parisienne, le ballon de `Ferran Torres` est dévié par `McKenzie` dans son propre but ; le but lui est attribué après visionnage. Ce n'est pas un cadeau : c'est une attaque du PSG dans la surface qui finit au fond.
3. **`30e`, `0 - 2`** : centre de `Nuno Mendes`, reprise de près de `Ferran Torres` (`0,26` but attendu). Pause `0 - 2`.
4. **`64e`, le PSG à dix** : `Mayulu` prend deux jaunes en huit minutes (`56e`, `64e`). Toulouse prend le ballon (`56 %` après la pause, `27` ballons dans la surface contre `10`) et a deux des trois grosses occasions de la mi-temps, dont `Tengstedt` arrêté par `Safonov` à la `69e` (`0,37` but attendu).
5. **Le PSG gère** : `Luis Enrique` fait entrer `Lucas Hernández`, `Beraldo` et `Pacho` pour fermer ; `Akliouche` rate la seule vraie occasion parisienne d'après la pause (`79e`, `0,31`). Dixième victoire de suite en championnat.

### 3.2 Ce qui a manqué : « le PSG marque après la pause »

- **Les buts d'après la pause du PSG à l'extérieur dépendaient du score à la pause.** La fiche citait `13` buts à `3` après la pause à l'extérieur. Relus match par match, `9` de ces `13` buts viennent de déplacements où le PSG était mené ou à égalité à la pause (Rennes, Lille, Strasbourg, Marseille) et devait marquer. Quand il menait à la pause dehors, il n'avait plus marqué à Brest et une seule fois à Nice ; seul le `5 - 1` du Havre fait exception. Ce soir, à `0 - 2` dès la `30e`, le PSG n'avait plus de raison de forcer (Cause n°19 : une série n'est pas un mécanisme).
- **Le rouge de la `64e` a fini de fermer la porte** : à dix, le PSG ne pense plus qu'à défendre et ne tire que `7` fois en seconde mi-temps.
- **La fiche avait vu l'inverse du vrai scénario** : elle attendait un `0 - 0` à la pause face à un Toulouse en place. Le PSG au complet au milieu (`Vitinha`, `João Neves`) et `Nuno Mendes` présent ont écrasé la première mi-temps.

### 3.3 Pourquoi Toulouse ne marque pas

- **Avant la pause, il n'existe pas** (`0,06` but attendu, `2` ballons dans la surface du PSG).
- **Après, il pousse contre dix**, mais `Safonov` arrête `Tengstedt` et ses tirs restent faibles (`0,28` but attendu sur ses tirs cadrés). Toulouse encaissait chez lui après la pause ; ce soir c'était lui qui devait attaquer.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : que les buts d'après la pause du PSG venaient surtout de matchs où il devait revenir ; la présence de `Nuno Mendes` (une heure avant le match).
- **Hasard** : la déviation de `McKenzie` (l'action, elle, était parisienne), le second jaune de `Mayulu`.

## 4. Ce que la note aurait dû dire

`52 %` habituels pour un visiteur qui marque après la pause. `7,5` reposait sur un bilan de saison (`18` buts marqués contre `6` après la pause). Les fragilités listées n'envisageaient pas un `PSG` déjà devant à la pause.

Point de départ avec la nouvelle règle, recalculé après le match avec les seuls chiffres d'avant-match : fréquence habituelle `52 %`, boussole neutre `76 %` (chance calculée avec les seuls buts attendus tirés des matchs passés, sans ajustement), milieu `64 %`.

## 5. Leçon

Une série « marque après la pause » se relit avec le score à la pause : une équipe qui marque après la pause parce qu'elle était menée ne le fera pas forcément quand elle mène de deux buts. Avant d'annoncer un but en seconde mi-temps, il faut dire dans quel état de score la série s'est construite et ce qui arrive si le favori marque tôt.

## 6. Critères et pistes, un par un

Jugé après le match : `5` justes, `2` à affiner, `4` trompeurs. Un verdict dit si l'annonce s'est vue ce soir-là, pas que la cause est prouvée.

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |
| Ligne 1 | Trompeur | `PSG` devait marquer et `Toulouse` encaisser après la pause : les deux buts tombent avant (`15e`, `30e`). |
| Ligne 2 | Juste | `PSG` gagne. |
| Ligne 4 | Juste | `PSG` gagne. |
| Ligne 5 | Juste | `PSG` gagne. |
| Ligne 6 | Juste | `PSG` gagne ; mais `Nuno Mendes`, annoncé absent, est titulaire (note `8,1`). |
| Piste 1 | Trompeur | `Nuno Mendes`, annoncé absent, joue : cette partie était fausse. La défense du `PSG` était tout de même remaniée (`Hakimi` et `Pacho` sur le banc). |
| Piste 3 | Juste | `Torres`, désigné parmi les porteurs de l'attaque, marque. |
| Piste 8 | À affiner | Arbitre annoncé généreux en cartons : `3` jaunes et `1` rouge au tableau du match, ce rouge venant d'un second jaune à `Mayulu` (`64e`) ; rien d'exceptionnel. |
| Piste 13 | Trompeur | Même scénario après la pause que la ligne 1 : aucun but en 2e mi-temps. |
| Piste 29 | Trompeur | `Toulouse` « verrou frais » : mené `0 - 2` à la pause. |
| Piste 34 | À affiner | Boussole `3,77 - 5,23` (`9,00` au total) ; réel `5 - 8` (`13`). |

- **Rien à juger** (aucune annonce vérifiable, condition non réalisée ou donnée absente) : lignes 3, 7 ; pistes 4, 5, 11, 12, 21b, 19, 22.
- **Pistes 25 et 35** : voir la section `2`.
- **Annoncés blessés mais présents sur la feuille de match** : `Nuno Mendes` (titulaire ; « quelques semaines »).

`[Claude Sonnet 5.5 — Claude Code]` (première version) · `[Claude Opus 5.5 — Claude Code]` (causes ajoutées le `06/12/2026`)
