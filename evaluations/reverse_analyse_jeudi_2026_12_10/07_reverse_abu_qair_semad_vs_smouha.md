# Reverse-analyse (`#07`) — Abu Qair Semad `1 - 0` Smouha

- **Compétition et coup d'envoi** : Premier League égyptienne, jeudi `10/12/2026`, `18 h 00` UTC.
- **Fiche d'avant-match** : [`07_abu_qair_semad_vs_smouha.md`](../jeudi_2026_12_10_prematch_v3/07_abu_qair_semad_vs_smouha.md).
- **Sources du match** : [page publique FotMob](https://www.fotmob.com/match/5996780) relue le `12/12` (déroulé, statistiques par mi-temps, compositions et remplacements du dossier reverse).
- **Double-Aveugle** : `0` cote dans cette fiche.

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `0 - 0` | Réussi |
| Score final | `0 - 1` (variantes `0 - 0`, `1 - 0` ou `1 - 1`) | `1 - 0` | Raté pour le score central, variante `1 - 0` réalisée |
| `MT / Fin` | `X / V2` | `X / V1` | Raté (mi-temps juste, vainqueur inversé) |
| `1re MT / 2e MT` séparées | `X / V2` | `X / V1` (`2e` MT `1 - 0`) | Raté |
| **Prédiction principale : au plus `2` buts dans le match** | Note B `6,5 / 10` | `1` but (`1 - 0`) | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **But** : `50'` P. Tweneboah (Abu Qair Semad).
- **Occasions (domicile - extérieur)** : buts attendus `1,20 - 1,19` (`1re` MT `0,17 - 0,42`, `2e` MT `1,03 - 0,77`), tirs `10 - 17` dont cadrés `3 - 3`, grosses occasions `2 - 0` dont manquées `1 - 0`, possession `37 % - 63 %`, ballons touchés dans la surface adverse `12 - 27`. La création en volume est visiteuse (`17` tirs, `27` touches dans la surface) mais sans aucune grosse occasion. La conversion est locale, mais sur une origine arrêtée précise : à la `50e`, le brut liste deux tirs locaux `ThrowInSetPiece` — `Ahmed Fayez` sur le poteau (`0,3701` attendu) puis `P. Tweneboah` buteur (`0,9229` attendu) — qui sont les `2` grosses occasions locales de la seconde période (l'action au-delà de l'origine de la touche arrêtée n'y est pas décrite et reste non tranchée). Smouha ne cadre que `3` tirs sur `17` et ne produit que `0,23` cadré attendu au total.
- **Corners et discipline** : corners `3 - 6` (`1re` MT `0 - 3`, `2e` MT `3 - 3`), cartons jaunes `4 - 0`, rouges `0 - 0`, fautes `18 - 6`.

## 2. Composition et lecture d'entraîneur

- **Abu Qair Semad (`Haitham Shaaban`, `4-5-1`)** : `Mohamed Shika` débute dans les buts alors que la fiche le donnait suspendu et annonçait la reconduction probable de `Mahmoud Gennesh` ; `Gennesh` est sur le banc et n'entre pas. Le reste du champ est conforme à l'effectif intact annoncé : `P. Tweneboah` est titulaire et marque à la `50e`, avant de sortir à la `78e`. `Omar Ibrahim` sort dès la pause (`46e`, remplacé par `Ahmed Khaled`).
- **Smouha (`Ahmed Abdelaziz`, `4-1-4-1`)** : les trois suspensions annoncées se confirment sur la feuille — ni `Samir Fekri`, ni `Pape Badji`, ni `Attidjikou Samadou` ne figurent dans le onze ni sur le banc du dossier. `Ahmed Mayhoub` garde les buts comme prévu, `Fady Farid` et `Makarona` débutent, et `Hesham Balaha` sort dès la pause (`46e`, remplacé par `Marwan Hamdi`). Smouha ne change plus ensuite qu'à la `77e` et à la `78e`.
- **Lecture d'entraîneur (Piste 35)** : les deux entraîneurs étaient non renseignés avant le match (`coach: null` des deux côtés dans la section `0`), donc aucune lecture d'entraîneur n'était possible avant le coup d'envoi au-delà des plans par défaut. Sur le terrain, Smouha tient le ballon (`63 %`) sans convertir son absence de créateurs en occasion nette ; Abu Qair, qui devait sortir du bloc par nécessité, marque tôt en seconde période (`50e`) et tient ensuite sa cage inviolée malgré `12` tirs visiteurs après la pause.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Une première période fermée des deux côtés** : `0 - 0` à la pause comme annoncé, avec `0,17 - 0,42` but attendu, `4 - 5` tirs et aucun corner local. Smouha tient le ballon (`65 %`) sans occasion franche ; Abu Qair ne tire qu'une fois cadrée avant la pause.
2. **Le seul but tombe dès le retour des vestiaires, sur touche arrêtée** : `Tweneboah` marque à la `50e` pour Abu Qair, sur une seconde période locale à `1,03` but attendu dont `1,14` cadré attendu. Au brut, ce but suit à la même minute un tir `ThrowInSetPiece` d'`Ahmed Fayez` sur le poteau (`0,3701` attendu), le sien valant `0,9229` attendu : ces deux tirs de touche arrêtée sont les `2` grosses occasions locales de la période (action au-delà de l'origine de la touche non décrite, donc non tranchée), et non le produit d'un volume de jeu courant de la période.
3. **Smouha pousse sans occasion nette** : `12` tirs après la pause pour `0,77` but attendu et seulement `2` cadrés, aucune grosse occasion sur tout le match. Abu Qair tient le `1 - 0` jusqu'au bout malgré `18` fautes commises et `4` cartons jaunes.

### 3.2 Ce qui a tenu

- **Le plafond de `2` buts et le `0 - 0` à la pause** : les deux équipes n'avaient marqué qu'`1` but avant la pause à elles deux sur leurs `9` matchs (`0` pour Abu Qair, `1` pour Smouha) et Smouha n'avait rien encaissé avant la pause ; la pause se termine bien à `0 - 0`, et le seul but du match tombe après le repos, comme `8` des `9` buts marqués par les deux équipes avant ce soir.
- **L'effet des trois absences de Smouha (`Ligne 6`, `Piste 22`)** : privés de leur créateur (`Fekri`), de leur finisseur (`Badji`) et de leur relais (`Samadou`), les visiteurs produisent du volume (`17` tirs, `63 %` de possession) mais aucune grosse occasion et aucun but, alors qu'ils comptaient `4` buts marqués dehors avant ce match. Le sens « Smouha amputé donc stérile » se vérifie dans la conversion, pas dans le volume.
- **La variante `1 - 0` écrite dans la fiche** : « si Abu Qir ouvre enfin le score sur ses grosses occasions, Smouha n'a jamais gagné un match où il a encaissé ». Abu Qair ouvre le score à la `50e` sur sa grosse occasion convertie de seconde période — la séquence `ThrowInSetPiece` du brut (`Fayez` sur le poteau puis `Tweneboah` buteur, action au-delà de la touche non décrite et donc non tranchée) — et Smouha ne marque ensuite aucun but : la condition de score de la variante se réalise, par cette origine arrêtée précise.

### 3.3 Pourquoi `1 - 0` au bout, pas `0 - 1` après un `0 - 0`

- **Smouha ne marque pas parce que son volume ne devient jamais une occasion nette.** Sans ses trois producteurs confirmés hors feuille, les visiteurs touchent la surface adverse `27` fois et tirent `17` fois, mais pour `0` grosse occasion et `0,23` seul cadré attendu au total : leurs `12` tirs de seconde période ne valent que `0,19` cadré attendu. La création existe en occupation, la conversion est nulle faute de situations franches, ce qui est exactement le mécanisme « attaque de remplacement stérile » de la variante `0 - 0`, prolongé ici jusqu'à l'exclusion du but visiteur dans la variante `1 - 0`.
- **Abu Qair marque parce que sa seconde période produit enfin des occasions nettes.** Avant la pause, les locaux ne valent que `0,17` but attendu ; après le repos, leurs `2` grosses occasions — `1,14` cadré attendu sur la période — sont les deux tirs `ThrowInSetPiece` de la `50e` au brut (`Ahmed Fayez` sur le poteau, puis `Tweneboah` buteur sur `0,9229` attendu ; action au-delà de l'origine de la touche non décrite, donc non tranchée), et non deux occasions de jeu courant produites par la période. Le buteur n'est pas l'un des finisseurs en déficit cités avant le match (`Ali Hussein`, titulaire ce soir sans marquer), mais le mécanisme annoncé — Abu Qair enfin capable de marquer sur ses grosses occasions contre un visiteur qui n'a jamais gagné en encaissant — se réalise.
- **Le gardien local tient le score contre le volume visiteur.** `Mohamed Shika`, annoncé suspendu avant le match mais titulaire ce soir, garde sa cage inviolée sur `3` tirs cadrés visiteurs et `0,23` cadré attendu au total. Ce n'est pas un grand soir d'arrêts massifs — les tirs visiteurs sont peu cadrés — mais c'est la condition qui manquait à la variante `1 - 0` pour tenir jusqu'au bout après l'ouverture du score.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : les trois suspensions de Smouha confirmées sur la feuille, la pondération des victoires visiteuses contre le bas de tableau (`13e`, `15e`, `20e`), le `0 - 0` à la pause des deux équipes en première mi-temps, et la variante `1 - 0` conditionnée à une ouverture du score locale étaient tous écrits avant le coup d'envoi. La fiche avait aussi noté que Smouha n'a jamais gagné un match où il a encaissé.
- **Hasard partiel** : `Shika` titulaire alors qu'il était annoncé suspendu, et le buteur `Tweneboah` plutôt que les finisseurs en déficit cités, sont des faits de feuille et d'exécution du soir. La conversion d'Abu Qair à la `50e` relève d'une séquence de touche arrêtée (`ThrowInSetPiece` : `Fayez` sur le poteau à `0,3701` attendu, puis `Tweneboah` buteur à `0,9229`, action au-delà de l'origine non décrite et donc non tranchée) autant que de la finition du moment, et non d'une première grosse occasion de jeu courant produite par la période.

## 4. Ce que la note aurait dû dire

La Note B `6,5 / 10` sur « au plus `2` buts » était honnête et bien placée : palier « Piégeux / partagé » dans la fiche, elle se réalise avec un seul but pour `2,39` attendus cumulés, dont `1,20` local porté par une seconde période à deux grosses occasions. La Note A `4,5` disait aussi que le score exact et le vainqueur étaient peu lisibles. Le seul reproche porte sur le choix central : mettre Smouha en tête (`0 - 1`) alors que la fiche documentait à la fois ses trois absences majeures, ses victoires contre le bas de tableau seulement et sa stérilité de première mi-temps en `M-1` (`1` tir, `0,02` attendu) revenait à sous-pondérer sa propre variante `1 - 0`. Avec ces trois faits, le vainqueur central aurait dû rester ouvert, sans retirer au plafond de buts sa solidité.

## 5. Leçon

Quand une équipe privée de ses trois producteurs conserve le volume (`17` tirs) mais perd toute occasion nette (`0` grosse occasion), le volume ne doit plus porter le but visiteur central : la variante où l'adversaire ouvre le score sur une séquence précise — ici les deux tirs `ThrowInSetPiece` de la `50e` (`Fayez` sur le poteau, puis `Tweneboah` buteur ; action au-delà de l'origine de la touche non décrite, donc non tranchée) — et tient ensuite le score devient le scénario à mettre en tête, sans la présenter comme une conversion de jeu courant.

## 6. Critères et pistes, un par un

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |
| Ligne 1 | À affiner | Total pauvre en buts comme annoncés des deux terrains, mais le but tombe du côté local (`Tweneboah` à la `50e`) alors que le croisement penchait vers le visiteur. |
| Ligne 2 | À affiner | La forme visiteuse (`11` points en `6`) ne se traduit pas contre le `19e` à domicile : Smouha perd sans marquer, Abu Qair gagne son deuxième match de la saison sur sa seule grosse occasion convertie — le tir `ThrowInSetPiece` de `Tweneboah` à la `50e` (`0,9229` attendu, après le tir sur le poteau du même type de `Fayez` à la même minute ; action au-delà de la touche non tranchée). |
| Ligne 5 | À affiner | Les deux attaques restent sous leurs occasions cumulées de saison, mais Abu Qair convertit ce soir (`1,19` cadré attendu pour `1` but) pendant que Smouha reste à `0,23` cadré attendu sur `17` tirs. |
| Ligne 6 | À affiner | Les trois cadres de Smouha sont bien hors feuille et l'équipe ne marque pas ; en revanche `Mohamed Shika`, annoncé suspendu, débute dans les buts d'Abu Qair et garde sa cage inviolée. |
| Ligne 7 | Trompeur | Corners `3 - 6` au total, avec avantage visiteur en première période (`0 - 3`) puis égalité en seconde (`3 - 3`) — et non avantage visiteur dans les deux périodes —, alors que l'avantage domicile (`5,30 - 4,59` attendus) était annoncé. |
| Pistes 11 et 12 | Juste | Le plafond de buts est servi par les deux profils « occasions sans conversion » : Smouha tire `17` fois sans grosse occasion, Abu Qair ne marque qu'une fois sur ses `2` grosses occasions de seconde période. |
| Piste 13 | Juste | Aucun but avant la pause des deux côtés et seul but après le repos (`50e`) : la répartition des buts marqués par période annoncée se réalise exactement. |
| Piste 19 | À affiner | Smouha ne mène jamais, donc son profil de gestion en avance n'est pas testé ; Abu Qair mène à la `50e` et tient sa cage inviolée jusqu'au bout, sans concéder de retour visiteur. |
| Piste 21b | À affiner | Les moteurs annoncés de Smouha (`Fady Farid`, `Makarona` titulaires) ne marquent pas ; côté Abu Qair, ce n'est pas `Ali Hussein` (en déficit, titulaire) qui marque, mais `Tweneboah` à la `50e`. |
| Piste 22 | À affiner | Seule la stérilité de Smouha déséquilibrée par ses trois sorties de titulaires se vérifie (aucune grosse occasion malgré `63 %` de possession) : le mécanisme annoncé — une relance prévisible que des récupérations hautes d'Abu Qair exploiteraient vers un `0 - 0` ou un `0 - 1` — n'est pas décrit au dossier, et le vainqueur est inversé (`1 - 0` local à la `50e` sur la séquence `ThrowInSetPiece` ci-dessus). |
| Piste 24 | À affiner | Le `0 - 0` final, plausible mais non verrouillé, ne se réalise pas à cause du but local de la `50e` ; à la pause, le verrouillage annoncé tient bien (`0 - 0`). |
| Piste 29 | Juste | Régime « Verrou frais » des deux côtés, porte « ET » satisfaite : `0 - 0` à la pause, sans aucun but encaissé par Smouha ni marqué par Abu Qair avant le repos. |
| Piste 30 | Juste | Sans `Samadou`, intermédiaire de progression de Smouha, les visiteurs ne produisent aucune grosse occasion malgré `63 %` de possession ; Abu Qair garde ses relais (`Ramez Milad`, `Ahmed Dahesh` titulaires) et marque en seconde période. |
| Piste 33 | À affiner | Le bloc visiteur remanié reste compact en première période (`0 - 0`, `1` tir cadré local) et ne concède qu'un but en seconde période, sans jamais ouvrir le jeu pour égaliser. |
| Piste 34 | Trompeur | Corners annoncés en `MT / Fin` `V1 / V1` : réel `3 - 6` au total et `0 - 3` en première période, sans accélération locale après le `0 - 0`. |

- **Rien à juger** (aucune annonce vérifiable, condition non réalisée ou donnée absente) : lignes 3 et 4 ; pistes 1, 2, 5, 6, 7, 8, 14, 16, 17, 18, 20, 21a, 23, 25, 31, 32 et 36. La piste 36 ne s'allume que si Smouha mène, ce qui n'arrive jamais ; la piste 31 était écrite sans effet net faute de certitude sur les centres produits.
- **Piste 35** : voir la section `2`.

[Muse Ember 1.1 Free — OpenCode]
