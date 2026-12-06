# Reverse-analyse (`#01`) — Sheffield United `1 - 1` West Ham United

- **Compétition et coup d'envoi** : Championship, vendredi `04/12/2026`, `20 h 00` UTC.
- **Fiche figée avant le coup d'envoi** : [`01_sheffield_united_vs_west_ham.md`](../vendredi_2026_12_04_prematch_v1/01_sheffield_united_vs_west_ham.md) (aucune note ni prédiction modifiée après le coup d'envoi).
- **Sources du match** :
  - Score, chiffres et compositions : premier relevé du `05/12` (`resultats_vendredi_04_12.json`, match `5836978`, retiré avec les données brutes de la campagne le `05/12` au soir et toujours lisible dans l'historique du dépôt).
  - Déroulé (chaque tir, changements, cartons, pression minute par minute) : [page publique FotMob du match](https://www.fotmob.com/match/5836978), relue le `05/12` à `13 h 32` UTC. FotMob a révisé ses buts attendus entre les deux relevés (`0,95 - 0,62` au premier) : les chiffres ci-dessous sont ceux de la seconde lecture.
  - Ce qui s'est passé sur le terrain et ce qu'en disent les entraîneurs, lu le `06/12` : [Sky Sports](https://www.skysports.com/football/news/13612822/sheffield-united-1-1-west-ham), [Goal](https://www.goal.com/en-in/news/sheffield-united-hold-west-ham-draw-controversy-chris-wilder-blasts-japhet-tanganga-red-card/blt9a04d14629ff0f0d), réactions de [Scott Parker](https://sports.yahoo.com/soccer/articles/more-clinical-parker-122620707.html) et de [Chris Wilder](https://sports.yahoo.com/soccer/articles/where-game-going-wilder-123033633.html) (BBC). Trois articles de la presse de Sheffield n'ont pas pu être lus (accès refusé).
- **Données d'avant-match relues** : les `36` matchs de Championship joués par les deux équipes avant le coup d'envoi (cache FotMob de la campagne, même remarque sur la purge).

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `1 - 0` | Raté |
| Score final | `1 - 2` | `1 - 1` | Raté |
| `MT / Fin` | `X / V2` | `V1 / X` | Raté |
| `1re MT / 2e MT` séparées | `X / V2` | `V1 / V2` | Raté |
| **Prédiction principale : West Ham marque en deuxième mi-temps** | Note B `7,0 / 10` | fréquence habituelle `52 %` | **VALIDÉE** (sur un but contesté, voir `3.2`) |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `12e` Patrick Bamford, de la tête à bout portant après une remise de Ben Brereton (position de hors-jeu probable) · `55e` Tomás Souček, sur un corner tiré par Arne Engels (ballon apparemment poussé du bras).
- **Occasions (domicile - extérieur)** : buts attendus `1,18 - 0,58` (1re MT `1,10 - 0,12`, 2e MT `0,08 - 0,46`), tirs `6 - 16` dont cadrés `3 - 3`, grosses occasions `2 - 1`, ballons touchés dans la surface adverse `11 - 30`, ballon `34 % - 66 %`.
- **Corners et discipline** : corners `1 - 7` (1re MT `0 - 3`, 2e MT `1 - 4`), cartons jaunes `2 - 4`, rouge `1 - 0` (`Japhet Tanganga`, `70e`), fautes `11 - 15`.
- **Changements** : `57e` Mukasa pour Kanté et Solomon pour Austbø (West Ham) · `64e` Cannon pour McCallum (Sheffield) et Castellanos pour Piroe (West Ham) · `78e` Riedewald pour Kitching et McGuinness pour Bamford · `88e` Norrington-Davies pour Brereton (Sheffield).

## 2. Composition et lecture d'entraîneur (`Piste 35`)

- **West Ham (`Parker`)** : `Bowen` est bien absent, comme la condition d'avant-match l'exigeait : blessé au mollet, il était sorti dès la `10e` contre Stoke le `28/11` et la presse l'annonce absent jusqu'à la fin de l'année (Sky) ou jusqu'à `12` semaines (Goal). `5` des `8` titulaires annoncés sûrs débutent : `Álvarez` n'est pas sur la feuille, `Mukasa` et `Castellanos` commencent sur le banc ; ni la source des compositions ni les articles lus n'en donnent la raison. `Parker` aligne `Piroe` seul devant, `Souček` juste derrière lui, et fait entrer `Mukasa`, `Solomon` puis `Castellanos` entre la `57e` et la `64e`. Effet : avant leur entrée, West Ham tire `4` fois en première mi-temps pour `0,12` but attendu malgré `65 %` du ballon ; `Parker` a lui-même jugé cette première mi-temps lente, passive et sans intention.
- **Sheffield (`Wilder`)** : `6` des `7` titulaires annoncés sûrs débutent. `McGuinness`, troisième défenseur central du `5-4-1` de QPR, retourne sur le banc ; `Tanganga`, titulaire `17` fois sur `18` (`16` fois dans l'axe, `1` fois arrière droit), est associé à `Kitching` (paire alignée `6` fois sur les `11` matchs en `4-4-2`, contre `3` fois avec `McGuinness`). `Choudhury`, rangé « milieu » par la fiche, joue arrière droit comme lors de ses `5` derniers matchs en `4-4-2`. Deux « probables » manquent : `Sydie Peck` est **suspendu** (5e carton jaune le `28/11` à QPR, visible dans nos données d'avant-match, alors que la fiche écrivait « aucune menace de suspension connue ») et `Romelle Donovan` n'est pas sur la feuille. `Wilder` parle de `8` blessés et `1` suspendu. Système : `4-4-2`, pas le `5-4-1` du match à QPR.
- **Décisions pendant le match** : à `1 - 1`, `Wilder` remplace son arrière gauche par un attaquant (`Cannon`, `64e`) : il joue la victoire. Après le rouge, il sort `Bamford` pour le défenseur central `McGuinness` et `Kitching` pour `Riedewald` (`78e`) : il protège le point. `Parker` joue la victoire dès la `57e` en faisant entrer trois joueurs offensifs, à la place du milieu défensif `Kanté`, du milieu offensif `Austbø` et de l'avant-centre `Piroe`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **West Ham a le ballon toute la soirée** (`65 %` avant la pause, `67 %` après). C'était lisible : West Ham avait eu `59 %` du ballon en moyenne lors de ses `9` déplacements (au moins `54 %` dans `7` d'entre eux), et Sheffield laisse souvent le ballon aux équipes de la première moitié du classement qu'il reçoit (`37 %` contre Wolves, `45 %` contre Birmingham, `46 %` contre Norwich ; `51 %` contre Southampton). Ce n'était pas seulement un choix : `Wilder` reconnaît que les siens ont perdu le ballon trop facilement avant la pause. Son plan était de rendre la soirée inconfortable à West Ham, pas de garder le ballon. La fiche écrivait le contraire (« Sheffield prend le ballon ») dans la même phrase que « bloc bas ».
2. **`12e`, `1 - 0`** : Brereton maintient un centre en jeu, Bamford le dévie de la tête à bout portant (`0,83` but attendu, l'occasion la plus nette du match). Les images montrent un hors-jeu probable, que `Wilder` lui-même juge possible ; le but tient faute d'arbitrage vidéo dans ce championnat (selon Sky Sports). À part cette action, Sheffield ne crée avant la pause que trois petits tirs (`0,08` à eux trois) et une occasion sur coup de pied arrêté à la `45e+3` (`Tanganga`, `0,20`, à côté). `Wilder` regrette de ne pas avoir mené `2 - 0` à la pause.
3. **Première mi-temps stérile de West Ham** : sans `Bowen`, avec `Piroe` seul devant et `Mukasa` et `Castellanos` sur le banc, West Ham ne se crée aucune occasion. Il tire `4` fois, tous les tirs partent de la surface (dont deux têtes de `Mavropanos` sur corner), pour `0,12` à eux quatre.
4. **De la `46e` à la `70e`, un match équilibré en moyenne** : la courbe de pression de FotMob oscille des deux côtés sans pencher. À la `55e`, West Ham égalise sur corner : `Engels` le tire, `Souček` pousse le ballon, apparemment du bras (`Wilder` l'affirme, et les ralentis montrent le bras gauche selon Sky ; `Parker` admet que cela compense le hors-jeu de `Bamford`).
5. **`57e`–`64e`, les deux entraîneurs jouent la victoire** : `Mukasa`, `Solomon` puis `Castellanos` entrent chez West Ham ; `Cannon` remplace un défenseur chez Sheffield.
6. **`70e`, rouge direct pour `Tanganga`**, capitaine de Sheffield, pour comportement violent, dans un accrochage avec `Castellanos`, entré six minutes plus tôt. Les récits divergent : visage contre visage et `Castellanos` qui s'écroule (Sky), ou charge après avoir été accroché (Goal). `Wilder` conteste et estime qu'un jaune pour chacun suffisait. Selon Goal, Tanganga devrait manquer le match suivant, à Millwall. À la `78e`, `Wilder` resserre (voir section `2`) : Sheffield défend sa surface à dix.
7. **De la `70e` à la fin, un siège sans grosse occasion** : West Ham tire `10` fois, aucune tentative ne vaut plus d'environ `0,06` but attendu (`0,38` à elles dix), et `Pablo` touche le poteau à la `72e`. Sur ses `12` tirs d'après la pause, `5` partent de l'extérieur de la surface et `5` sont contrés ; `5` de ses `22` centres trouvent un partenaire. `Parker` parle de quelques situations ouvertes gâchées par de mauvais choix et d'un manque de réalisme. Les chiffres disent plutôt que ces situations n'étaient pas de vraies occasions. Sheffield ne tire qu'une fois après la pause, sur un coup franc à la `90e+7`.

### 3.2 Ce qui a tenu : West Ham marque après la pause, mais pas comme la fiche l'annonçait

- **La fiche s'appuyait sur une série dont le moteur ne jouait pas ce soir** : « `13` buts après la pause en `9` déplacements ». Ces buts avaient été marqués avec `Bowen`, titulaire des `18` matchs de la saison et impliqué dans `5` des `13` (`2` buts, `3` passes décisives). Et `8` d'entre eux venaient de deux matchs (`6 - 0` à Lincoln, `21e` ; remontée de `0 - 3` à `3 - 3` à Cardiff, `19e`), `12` sur `13` contre des équipes classées `15e` ou plus bas. Ce soir : pas de `Bowen`, et un adversaire `11e`. C'est une habitude prise pour un mécanisme ([`Cause n°19`](../../methode/07_index_erreurs_predictions.md), et [`Cause n°16`](../../methode/07_index_erreurs_predictions.md) : la statistique devient caduque quand ses conditions changent).
- **Le scénario « sans Bowen » avait déjà été joué six jours plus tôt.** Contre Stoke le `28/11`, `Bowen` sort blessé à la `10e` ; West Ham joue `80` minutes sans lui et gagne `1 - 0` sur un seul but : un corner d'`Engels` repris par `Mavropanos` à la `71e`. La fiche résumait ce match en « fermé jusqu'à la deuxième mi-temps » sans voir la sortie de `Bowen`. C'était le meilleur indice d'avant-match : sans son créateur, West Ham ne marquait plus que sur coup de pied arrêté.
- **Le but est venu de cette cause-là : le corner.** C'est un trait durable de West Ham : `7` de ses `39` buts sur corner avant ce match, dont `5` pour `Mavropanos`. `Bowen` en avait tiré `3`, mais l'arme ne reposait pas seulement sur lui : `Engels` tirait aussi les corners (Stoke, puis ce soir), et les cibles (`Mavropanos`, `Souček`) étaient sur le terrain. La fiche citait cette force (`Piste 15`) sans la relier à la prédiction.
- **Part de chance, double** :
  - Sur les tirs, en partant de la valeur de chacun de ses `12` tirs d'après la pause, West Ham avait environ `37 %` de chances d'en mettre au moins un, sous la fréquence habituelle (`52 %`). FotMob compte pourtant le but de `Souček` comme une grosse occasion : sa propre mesure de l'occasion (`0,06`) et son étiquette ne disent pas la même chose.
  - Sur l'arbitrage, le but vient d'un ballon apparemment touché du bras, que l'arbitre aurait dû refuser. La prédiction est donc validée sur le papier, sur un but qui n'aurait sans doute pas dû compter, et un soir où le jeu annoncé (« West Ham accélère et marque ») n'a pas eu lieu.
- **Ce qui l'aurait rendue solide avant le match** : lire le match contre Stoke minute par minute, puis écrire comme cause « corners, cibles et tireur présents, face à un Sheffield qui défendra sa surface », au lieu de la série.

### 3.3 Raté n°1 — la pause : `0 - 0` annoncé, `1 - 0` réel

- **Plusieurs indices indépendants allaient vers un but de Sheffield avant la pause** : West Ham avait encaissé avant la pause dans `5` déplacements sur `9` ; Sheffield avait marqué `3` fois dans les `10` premières minutes chez lui (Bolton `4e`, Watford `5e` et `8e`) ; et la boussole ajustée de la fiche donnait Sheffield devant à la pause (`39 %`) plus souvent qu'une égalité (`36 %`).
- **Pourquoi la fiche a gardé `0 - 0`** : la case `0 - 0` (`25 %`) est le plus gros score isolé de la boussole, alors que l'ensemble des scores où Sheffield mène pèse plus lourd. C'est le piège décrit en [`Cause n°13`](../../methode/07_index_erreurs_predictions.md).
- **Comment le but est arrivé** : sur un centre, dans le jeu, avec un hors-jeu probable que personne n'a sifflé. Le score de la pause tient donc en partie à une erreur d'arbitrage. Les indices d'avant-match annonçaient cependant ce but, et Sheffield a eu une autre occasion nette avant le repos.
- **La variante « `1 - 0` pour Sheffield sur un corner »** : le score est arrivé, pas le chemin. Sheffield n'a obtenu aucun corner avant la pause.
- **Pourquoi pas `2 - 0`** : `Tanganga` rate une occasion à `0,20` à la `45e+3`. C'est de l'exécution, pas un indice d'avant-match.

### 3.4 Raté n°2 — `1 - 2` annoncé, `1 - 1` réel : pas de deuxième but pour West Ham

- **La fiche se contredisait elle-même** : son verrou des buts donnait `1` but à chaque équipe, soit `1 - 1`, qui est aussi le premier score cité par sa boussole. Le résumé a ensuite écrit `1 - 2` en suivant la série des `13` buts d'après la pause, sans nommer la cause du but en plus.
- **Ce qui a manqué sur le terrain : une occasion nette.** Après le rouge, le match devient une attaque contre une surface remplie : Sheffield à dix, un défenseur central à la place de `Bamford`, `20` dégagements et `5` tirs contrés après la pause. West Ham a le volume (`10` tirs après la `70e`) mais aucune tentative au-dessus d'environ `0,06`. Sans doute parce qu'il manquait le joueur qui crée dans le jeu : `Bowen` avait donné `4` passes décisives dans le jeu, en plus de `3` sur corner. Le match contre Stoke montrait déjà la même panne.
- **Le rouge vient d'un entrant** : l'expulsion naît d'un accrochage avec `Castellanos`, entré à la `64e`. Elle donne le ballon à West Ham sans lui donner d'espace. C'est un fait de match (et une décision contestée), pas un indice d'avant-match.
- **Ce qui était lisible avant le match** : la fiche notait elle-même l'absence de `Bowen` (`Ligne 6`, `Piste 3`) comme un frein, et le match contre Stoke montrait l'équipe sans lui. Il fallait en tirer `1` but pour West Ham, comme son verrou.

### 3.5 Raté n°3 — Sheffield, que les lignes `2` et `5` donnaient devant, ne fait plus rien après la pause

- **Ses buts d'après la pause venaient du bas du tableau** : à domicile, `7` de ses `8` buts après la pause avaient été marqués contre des équipes classées `15e` ou plus bas ; contre les `4` adversaires de la première moitié du classement reçus (Wolves, Birmingham, Southampton, Norwich), un seul, à la `90e` contre Southampton. West Ham est `10e` et lui prend le ballon.
- **Quand il mène à la pause, Sheffield marque rarement ensuite** : `2` fois sur `7` cette saison, contre Lincoln et Watford (`21e` et `20e`). La `Ligne 5` l'avait même vu à QPR (`1 - 0` à la pause, puis `1,14` but attendu pour QPR contre `0,13` après la pause).
- **Un effectif réduit** : `9` absents selon `Wilder`, dont `Peck` (suspendu), auteur de `6` buts comme `Bamford`, avec `2` buts en fin de match chez lui (`84e` contre Watford, `90e` contre Southampton). C'est le milieu qui arrive dans la surface quand Sheffield attaque à plusieurs. Effet probable, mais impossible à isoler sur un seul match.
- **Puis le rouge (`70e`) et la sortie de `Bamford` (`78e`) ont fermé la porte.**

### 3.6 Hasard ou lisible avant le match ?

- **Hasard (exécution et arbitrage)** : les deux buts contestés (hors-jeu probable de `Bamford`, main probable de `Souček`), l'occasion manquée de `Tanganga` à la `45e+3`, le poteau de `Pablo`, le rouge de la `70e` (décision discutée).
- **Lisible avant le match** :
  - qui aurait le ballon ;
  - un but de Sheffield avant la pause ;
  - le `1 - 1`, que donnait le verrou de la fiche ;
  - la panne de création de West Ham sans `Bowen`, déjà vue contre Stoke ;
  - la panne de Sheffield après la pause face à une équipe de la première moitié du classement ;
  - la suspension de `Peck` ;
  - l'arme du corner.

## 4. Ce que la note aurait dû dire

`52 %` habituels pour un visiteur qui marque après la pause. La ligne « cause » citait l'absence de `Bowen` à côté d'une prédiction de but, alors que la condition d'avant-match la traitait comme un frein (la note devait monter s'il revenait). Avec un frein et une série, rien ne justifiait de passer d'environ `5` sur `10` à `7`. La série elle-même ne tenait pas ce soir (`3.2` : faite avec `Bowen`, et surtout contre le bas du tableau). La seule cause présente qui poussait vers ce but était le corner, déjà décisif sans `Bowen` contre Stoke. Écrite, elle justifiait de rester près de la fréquence habituelle, pas de monter à `7`. La réussite de ce soir, obtenue sur un but contesté, ne doit pas servir à justifier la note après coup.

Point de départ avec la nouvelle règle, recalculé après le match avec les seuls chiffres d'avant-match : fréquence habituelle `52 %`, boussole neutre `62 %` (chance calculée avec les seuls buts attendus tirés des matchs passés, sans ajustement), milieu `57 %`.

## 5. Leçons

1. **Une série se lit avec qui l'a produite et contre qui** : « `13` buts après la pause » reposait sur `Bowen` et sur des adversaires du bas du tableau ; ce soir, ni l'un ni l'autre.
2. **Lire le dernier match minute par minute, pas seulement son score** : la sortie de `Bowen` à la `10e` contre Stoke montrait déjà West Ham sans lui, et le seul but venu d'un corner.
3. **Pour chaque cause, écrire dans quel sens elle pousse, et sur quelle phase de jeu** : l'absence du principal créateur fait baisser une prédiction de but dans le jeu, pas forcément sur corner, si les cibles et un tireur restent.
4. **Le score final suit le verrou des buts** : si le verrou donne `1` but à chaque équipe, le résumé n'écrit pas `1 - 2` sans nommer la cause du but en plus.
5. **Relire sur les feuilles de match les exemples qu'une piste cite** : la `Piste 19` citait deux matchs dont aucune deuxième mi-temps n'était perdue.
6. **Compter les cartons jaunes des cadres avant le match** : `Peck` avait pris son 5e jaune six jours plus tôt.
7. **Une prédiction validée sur une erreur d'arbitrage compte comme de la chance**, pas comme une preuve de la lecture.

## 6. Critères et pistes, un par un

Jugé après le match : `6` justes, `4` à affiner, `3` trompeurs. Un verdict dit si l'annonce s'est vue ce soir-là, pas que la cause est prouvée ; la colonne « Pourquoi » donne ce qui l'a produit.

| Repère | Verdict | Ce que le match a montré | Pourquoi |
| :--- | :---: | :--- | :--- |
| Ligne 1 | Juste | West Ham marque après la pause (`Souček`, `55e`) et Sheffield n'encaisse qu'une fois après le repos. | Le but vient d'un corner (et d'une main probable), pas de la série d'après la pause, qui ne tenait plus sans `Bowen` (`3.2`). |
| Ligne 2 | À affiner | La ligne penchait vers Sheffield, qui mène à la pause mais ne tire qu'une fois ensuite : nul. | Ses deux victoires à domicile de la série étaient contre Wrexham (`14e`) et Watford (`20e`) ; face à une équipe qui lui prend le ballon, Sheffield crée très peu (`3.5`). |
| Ligne 5 | À affiner | Penchait vers Sheffield ; nul `1 - 1`. | Ses propres preuves (le `3 - 2` à Preston au-dessus du jeu, QPR dominant après la pause) décrivaient un Sheffield qui marque tôt puis subit : c'est ce match (`0,08` contre `0,46` après la pause). L'étiquette contredisait les preuves. |
| Ligne 6 | À affiner | Sans `Bowen`, West Ham touche `30` ballons dans la surface pour `0,58` but attendu seulement, sans perdre. | L'absence a retiré la création dans le jeu (`10` tirs après la `70e`, aucun au-dessus d'environ `0,06`), pas le corner, comme contre Stoke ; et l'absence de `Peck` chez Sheffield n'avait pas été lue. |
| Ligne 7 | Juste | West Ham devant aux corners : `7` contre `1`. | West Ham a eu le ballon toute la soirée (`3` corners avant la pause, `4` après) ; Sheffield, qui perdait vite le ballon selon son entraîneur, n'en obtient qu'un. |
| Piste 3 | Juste | Sans `Bowen`, présenté comme son principal créateur, `West Ham` ne produit que `0,58` but attendu. | `Bowen` avait débuté les `18` matchs et pris part à `14` des `39` buts (`7` buts, `7` passes décisives). Sans lui, aucune occasion nette dans le jeu : après la pause, `5` tirs sur `12` de loin et `5` contrés. |
| Piste 8 | Trompeur | Arbitre annoncé clément : `6` jaunes et `1` rouge. | La fiche n'a lu que la moyenne d'`Allison` (`3,33` jaunes par match), pas celle des équipes : les matchs de Sheffield en comptaient `4,4` (`2,1` pour lui, `2,3` pour ses adversaires). L'état du match a fait le reste : `5` des `6` jaunes et le rouge tombent après la pause, dans un `1 - 1` disputé puis un siège à onze contre dix. |
| Piste 13 | À affiner | `West Ham` encaisse avant la pause puis marque après (juste) ; `Sheffield` marque tôt (`12e`) mais plus après la pause, contrairement à sa tendance annoncée. | La tendance d'après la pause de Sheffield venait du bas du tableau (`7` buts sur `8`) ; West Ham est `10e` et a le ballon. |
| Piste 15 | Juste | West Ham obtient `7` corners. | C'est même par là qu'il marque (corner d'`Engels`, but de `Souček`), comme contre Stoke ; le volume colle à sa moyenne à l'extérieur (`7,1`). |
| Piste 17 | Trompeur | West Ham était annoncé fragile : mené, il revient et domine la 2e mi-temps (`12` tirs à `1`). La piste vise la perte d'un objectif majeur, pas trois défaites en six matchs. | Mené à la pause cette saison, West Ham n'avait jamais perdu la deuxième mi-temps (`5` gagnées, `2` nulles sur `7`) : le contraire d'une équipe qui lâche. |
| Piste 19 | Trompeur | West Ham mené à la pause était censé perdre la 2e mi-temps : il la gagne `1 - 0`. | La fiche a lu les scores finaux à la place des deuxièmes mi-temps : à Portsmouth, la deuxième mi-temps finit `0 - 0` ; contre Preston, West Ham la gagne `1 - 0`. Lue juste, la piste annonçait ce qui est arrivé. |
| Piste 29 | Juste | Sheffield « sprinter d'entame » marque à la `12e`. | Deux indices se rejoignaient : Sheffield avait marqué `3` fois dans les `10` premières minutes chez lui, et West Ham encaisse avant la pause dans `5` déplacements sur `9`. Le but lui-même est un hors-jeu probable non sifflé. |
| Piste 34 | Juste | Boussole `4,2 - 5,7` (`9,9` au total) ; réel `1 - 7` (`8`). | L'écart vient de Sheffield, qui a eu peu le ballon toute la soirée (`34 %`) : `0` corner avant la pause, à onze et en menant, puis `1` seul après la pause. West Ham colle à sa moyenne. |

- **Rien à juger** (aucune annonce vérifiable, condition non réalisée ou donnée absente) : lignes 3, 4 ; pistes 1, 4, 5, 11, 12, 21b, 22.
- **Pistes 25 et 35** : voir la section `2`.
- **Erreurs de lecture de la fiche relevées en relisant les données d'avant-match** :
  - La `Ligne 4` cite « Bristol City (`17e`, `1 - 0`) » dans les déplacements de West Ham, qui n'a pas affronté Bristol City cette saison. Le `9e` déplacement est Watford (`1 - 1`), et les totaux de la fiche (`3` victoires, `4` nuls, `2` défaites, `19 : 13`) sont bien ceux qui incluent Watford.
  - La `Piste 21a` (« aucune menace de suspension connue ») était fausse pour `Peck`.
  - Le `M-1` de West Ham (Stoke) ne mentionne pas la sortie de `Bowen` à la `10e`.

`[Claude Sonnet 5.5 — Claude Code]` (première version) · `[Claude Opus 5.5 — Claude Code]` (causes ajoutées le `06/12/2026`, avec la presse d'après-match)
