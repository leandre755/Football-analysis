# Fiabiliser l'analyse des matchs de coupe à élimination directe — propositions

*Document de propositions rédigé le 15/12/2026 et accepté en entier par le mainteneur le même jour (« je te laisse tout gérer »). Les règles `R1`–`R6` sont intégrées dans `methode/03`, les pistes `28a`/`28b`/`28c` et `40`–`44` dans `methode/04`, le tableau des règlements dans `methode/09` §1.D. Les pistes, numérotées `37` à `41` dans la première version, sont devenues `40` à `44` le `26/12/2026`, car `main` avait déjà des `Pistes 37` à `39`. Ce fichier garde le raisonnement complet ; en cas d'écart, les fichiers de `methode/` font foi.*

*Périmètre : matchs secs de coupe nationale, séries aller-retour (coupes nationales, coupes d'Europe, play-offs de championnat comme la Liguilla mexicaine) et phases de ligue des coupes d'Europe. La précision des notes en général est traitée dans un autre fil : ce document ne touche pas au calcul de la note, sauf pour dire comment une coupe pourrait un jour sortir du statut « hors coupon ».*

---

## En bref

1. **Ce qui marche déjà** : la `Piste 26` (écart de divisions, catégories de composition, gardien de coupe) et la `Piste 27` (fin de match sec) ont donné de bons événements principaux sur nos coupes reversées : `5 / 6` le `02/12`, et la plupart des matchs de FA Cup du `06/12` et du `07/12`.
2. **Ce qui casse, dans l'ordre** :
   - (a) **la composition** : la rotation de coupe n'a pas été prévue chez Luton et Plymouth (la `Piste 26` a été jugée trompeuse pour cette raison), et chez Como la version d'alerte de la fiche est sortie sans que la prédiction soit refaite ;
   - (b) **le règlement du tour** : sur `Cruz Azul – Toluca`, la fiche croyait qu'un succès par `1` but menait en prolongation et qu'il en fallait `2` pour passer, alors qu'en Liguilla le mieux classé passe en cas d'égalité au cumul, et Cruz Azul était `2e` contre `5e` pour Toluca ;
   - (c) **le périmètre de l'annonce** : nos reverses jugent tantôt à la `90e`, tantôt après prolongation (Barnet « gagne » sur un but à la `112e`, alors que c'était `0 - 0` à la `90e`) ;
   - (d) **l'aller-retour** : il n'est couvert que par trois phrases de la `Piste 28`, écrites pour la Coppa Italia.
3. **Ce que je propose** :
   - `6` règles de fiche, la principale étant un **bloc « Règlement et besoins »** obligatoire en en-tête ;
   - le **découpage de la `Piste 28`** en trois pistes (aller, retour, finale) ;
   - **`5` nouvelles pistes** (`40` à `44`) : fin de match selon le règlement, prolongation, rotation de coupe prévue par l'historique de l'entraîneur, enjeu de classement des dernières journées de phase de ligue, croisement aller → retour.
4. **Premier banc d'essai possible** : la dernière journée de phase de ligue de Ligue Conférence, jeudi `17/12/2026`, pour la piste sur l'enjeu de classement. Puis les coupes nationales de janvier et les doubles confrontations de février.

---

## 1. Ce que la méthode couvre déjà, et ce qui manque

### 1.1 Déjà couvert

| Sujet | Où | Ce que ça fait |
|---|---|---|
| Éligibilité des coupes nationales | `09` §1.D, `02` règle 3 | Les coupes nationales à `0`–`3` matchs passent par le protocole expérimental `Pistes 26–28`, **toujours hors coupon**. Les compétitions UEFA comptent leur historique toutes phases confondues (règle du `10/12`). |
| Écart de force entre divisions | `Piste 26` règle 1 | Échelle par l'« ascenseur » des promus et relégués : `0`, `1`, `2+` divisions d'écart. |
| Composition de coupe | `Piste 26` règle 2 | Partition en `Catégories 1 / 2a / 2b / 3`, audit du gardien de coupe, règle de priorité sur la perte d'un verrou vital. |
| Exploit de l'étage inférieur | `Piste 26` règle 3 | Loi des `3` réducteurs : onzes et gardiens, terrain et fraîcheur, fermeture axiale. |
| Fin de match sec | `Piste 27` | À égalité après la `65e`, l'outsider verrouille. Mené d'un but, l'équipe en retard se découvre et la fin devient binaire. |
| Aller-retour et finale | `Piste 28` | Trois idées : l'aller est prudent, le retour part du cumul, la finale neutralise le terrain (avec l'exception du « faux terrain neutre »). |
| Décompression au retour | `Piste 6` Cas B | `Aston Villa 3 - 2 PSG` : le PSG relâche dès que le cumul paraît plié. |
| Après une élimination | `Piste 17` | Contrecoup moral d'un favori éliminé. |
| États du score | `Pistes 19` et `36` | Mentalité et configuration à `0 - 0`, quand on mène, quand on est mené. |
| Lecture d'entraîneur | `Pistes 25` et `35`, section `0` des fiches | Prévoir la composition avant d'écrire la fiche. |

### 1.2 Ce qui manque (avec les cas qui le prouvent)

**Manque 1 — Le règlement du tour n'est pas un capteur obligatoire.**
La `Piste 27` dit seulement « règlement à vérifier ». Résultat : sur `Cruz Azul 2 - 0 Toluca` (Liguilla, demi-finale retour, `06/12`), la fiche a écrit que Cruz Azul devait gagner par `1` but « pour arracher la prolongation » et par `2` pour passer. Or, en quarts et en demies de Liguilla, il n'y a ni prolongation ni tirs au but : **le mieux classé de la saison régulière passe en cas d'égalité au cumul** ([TUDN](https://www.tudn.com/futbol/liga-mx/cual-es-el-criterio-de-desempate-en-los-cuartos-de-final-del-apertura-2026-de-liga-mx)), et Cruz Azul était `2e` contre `5e` pour Toluca ([TUDN](https://www.tudn.com/futbol/liga-mx/liguilla-liga-mx-asi-se-jugaran-las-semifinales-del-apertura-2026)). Toute la logique d'incitation était inversée :
- dès le `1 - 0` de la `56e`, Cruz Azul était qualifié ;
- c'est Toluca qui devait attaquer, et il avait commencé avec `Vega` et `Paulinho` sur le banc.

La reverse a jugé la `Piste 28` « juste » sans voir l'erreur de règlement.

Les règles changent aussi d'une coupe à l'autre, et parfois d'un tour à l'autre dans la même coupe : tirs au but directs à la `90e`, prolongation puis tirs au but, avantage au mieux classé (voir le tableau du §3.1). Une fin de match se joue différemment selon ce qui arrive en cas d'égalité.

**Manque 2 — On ne dit pas sur quelle durée porte l'annonce.**
Les reverses sont incohérentes entre elles :
- `C06 Como – Cremonese` est jugée « sur `90'` » ;
- `Plymouth Parkway 0 - 1 Barnet` est jugée « RÉUSSIE (victoire `0 - 1` en prolongation) », alors que c'était `0 - 0` à la `90e` ;
- `Crewe – Plymouth` compare le `1 - 1` annoncé au `3 - 2` après prolongation, alors que le score à la `90e` était `2 - 2` ;
- `C01 Leverkusen – Leipzig` est jugée à la `90e` (`3 - 3`, puis `4 - 5` après prolongation).

Sans règle écrite, une même fiche peut réussir ou échouer selon le juge. La `90e` plus les arrêts de jeu est la durée de référence d'un match ; la prolongation est un temps à part, qui ne se joue que dans certains cas.

**Manque 3 — La rotation de coupe est devinée, pas prévue.**
C'est la première cause d'échec de nos fiches de coupe :
- **`Fylde 2 - 4 Luton`** : la fiche annonçait `11/11` titulaires. Il y a eu `5` changements, dont la sentinelle `Walsh` et le buteur `Wells`. La `Piste 26` est jugée trompeuse.
- **`Crewe 3 - 2 Plymouth`** : la fiche attendait `Cooper` dans les cages, c'est `Storer` qui a gardé, avec `5` changements en comptant le gardien. Piste jugée trompeuse.
- **`Como 0 - 2 Cremonese`** : `Paz`, `Douvikas`, `Da Cunha`, `Perrone` et `Butez` étaient sur le banc, à `66` h de Monza.

Dans ces trois cas, l'indice existait avant le match : le calendrier et la façon dont l'entraîneur avait géré les tours précédents. La méthode n'oblige pas encore à relever cet historique ni à écrire **deux compositions possibles avec le scénario de chacune**.

**Manque 4 — L'aller-retour n'a pas de mécanique propre.**
La `Piste 28` ne parle que des demi-finales de Coppa Italia. Rien n'est prévu sur :
- l'ordre domicile/extérieur ;
- le fait que chaque but **change qui doit faire quoi** pendant le retour (un « état de qualification », plus parlant que l'état du score) ;
- la gestion de l'aller selon qui reçoit au retour ;
- la rotation entre les deux manches ;
- ce que l'aller apprend pour le retour.

Cas utiles :
- **`Copenhague 0 - 2 Midtjylland`** (aller DBU, `02/12`) : `0 - 0` à la pause, `2` buts au total. Seul cas validé de la `Piste 28` pour le plafond de buts ; ambigu pour la gestion de l'aller (voir `Piste 28a`).
- Le retour, gagné `3 - 0` par Midtjylland selon [Flashscore](https://www.flashscore.com.ng/news/soccer-betano-pokalen-midtjylland-thrash-fc-copenhagen-again-to-reach-danish-cup-semi-finals/K2MWghp4/) (`5 - 0` au cumul), avec `2` buts sur coups de pied arrêtés avant la demi-heure, a vu Copenhague obligé d'attaquer et puni tôt. L'article ne donne pas la date : ce retour reste à relire sur la page du match avant d'être compté.

**Manque 5 — Les clubs sans données ne sont pas encadrés.**
Sur `Salisbury`, `Fylde`, `Guiseley` ou `Plymouth Parkway`, on n'avait ni onze, ni buts attendus, ni entraîneur. On a quand même produit des scores à la pause et des scores finals : `0 - 0` à la pause annoncé pour Guiseley, `0 - 3` réel. La fiche de Guiseley contredisait d'ailleurs sa propre `Piste 26`, qui annonçait un écrasement dès la `1re` période. Il manque une règle qui dise **ce qu'on a le droit d'annoncer** quand un côté est aveugle.

**Manque 6 — Les dernières journées de phase de ligue n'ont pas de capteur d'enjeu.**
La `Piste 6` parle d'enjeu en général. Mais en phase de ligue européenne (`36` équipes), les dernières journées créent des enjeux très précis :
- les places `1–8` donnent l'accès direct aux huitièmes ;
- les places `9–16` donnent une place de tête de série en barrage, avec le retour à domicile ;
- les places `17–24` donnent le barrage sans tête de série ;
- à partir de la `25e` place, c'est l'élimination.

Ces règles sont détaillées par [Vavel](https://www.vavel.com/en/international-football/2026/11/19/1279797-champions-league-knockout-play-off-rules-seeding-draw-pairs-explained.html) et par [Wikipédia pour la Ligue Conférence](https://en.wikipedia.org/wiki/2026%E2%80%9327_UEFA_Conference_League). Les matchs se jouent à la même heure, et le classement en direct peut changer les besoins d'une équipe pendant le match. La synthèse européenne du `10/12` ne cite aucun mécanisme de ce type, et la Ligue Conférence joue sa **dernière journée jeudi `17/12/2026`**.

**Manque 7 — Aucun chemin de sortie du « hors coupon ».**
La règle dit « hors coupon jusqu'à promotion », mais sans dire ce qui prouverait qu'un format est devenu fiable. Tous les matchs du protocole expérimental (coupes nationales, matchs sous le seuil d'historique) restent donc bloqués ensemble, alors qu'un match sec entre clubs pros et un match sec contre un club amateur n'ont pas du tout la même difficulté.

---

## 2. Les mécanismes propres aux matchs à élimination (comment et pourquoi, sur le terrain)

*Chaque mécanisme est écrit comme une cause qui produit un effet visible sur le terrain, avec ce qui l'allume et ce qui l'éteint. Aucun n'est prouvé : ils servent de base aux pistes du §4.*

### 2.1 Match sec

1. **Ce qui arrive à égalité règle la fin de match.**
   - Avec des **tirs au but directs à la `90e`** (Coupe de la Ligue anglaise jusqu'aux quarts, Coppa Italia jusqu'aux quarts), l'outsider a une porte de sortie à `90` minutes. À `0 - 0` vers la `70e`, il a intérêt à fermer encore plus, et le favori n'a que `20` minutes pour forcer : siège, corners, tirs de loin.
   - Avec une **prolongation de `30` minutes**, le favori sait qu'il a du temps et un banc plus profond. Il prend moins de risques à la `80e`, et le but décisif glisse souvent dans la prolongation, quand les jambes de l'outsider lâchent. Exemple de glissement après la `90e` : la `112e` de Barnet, dont la cause est surtout le défaut de finition d'un siège (voir `Piste 40`) ; à Crewe (`101e`), c'est au contraire l'outsider qui gagne la prolongation contre Plymouth à dix (`Piste 41`).
   - *Ce qui l'éteint* : un but tôt dans le match.
2. **L'écart de division et le terrain imposé.** En Copa del Rey et en DFB-Pokal, l'équipe de division inférieure reçoit. Cela veut dire petit stade plein, pelouse parfois moins bonne et voyage pour le favori. Cela s'ajoute à la `Piste 26` mais n'est pas la même chose : le terrain est un réducteur que le tirage impose, pas un mérite de l'équipe qui reçoit.
3. **La rotation se décide sur le calendrier et sur l'enjeu du championnat, pas sur le prestige de la coupe.** Un entraîneur qui joue sa place en championnat dans `72` heures fait tourner. Un club sans objectif en championnat aligne ses titulaires. La meilleure prévision reste ce qu'il a fait aux tours précédents, dans une situation semblable.
4. **L'outsider réduit le nombre d'événements.** Sur `90` minutes, moins il y a d'actions, plus le hasard pèse : le bloc bas et les fautes tactiques servent cette stratégie. Le favori doit donc **convertir** ce qu'il crée. La règle création / conversion compte encore plus ici. Exemple : `3,11` buts attendus et `20` corners pour un seul but de Barnet.

### 2.2 Aller-retour

5. **Le retour ne commence pas à `0 - 0`, il commence à l'état de qualification.** Ce qui compte n'est pas le score du match mais « qui est qualifié en ce moment, et que doit faire l'autre ». Chaque but peut inverser ce statut. C'est la bascule à suivre, plus que le score lui-même : à `1 - 0` pour Cruz Azul, Toluca passait d'« en gestion » à « obligé d'attaquer ».
6. **Le critère d'égalité fixe qui doit attaquer.**
   - Sans règle du but à l'extérieur (UEFA, Coupe de la Ligue anglaise ; Coppa Italia à vérifier), une égalité au cumul envoie en prolongation : les deux équipes peuvent attendre.
   - Avec l'avantage au mieux classé (Liguilla), l'équipe avantagée n'a besoin de rien de plus qu'une égalité, et toute la pression est sur l'autre.
7. **L'aller se joue en pensant au retour.** L'équipe qui reçoit au retour cherche d'abord à « rester en vie » à l'aller : elle prend moins de risques en fin de match et accepte un petit écart. L'équipe la plus forte peut au contraire chercher à « tuer » la série tout de suite.
   - Ce qui le fait savoir : l'ordre des manches (l'équipe tête de série reçoit au retour en UEFA ; en Coppa Italia, c'est le numéro du tableau qui décide) et les déclarations de l'entraîneur.
8. **Retour avec un gros écart (`+2` ou plus).**
   - Le meneur fait tourner avant le match (`Piste 6`, étape 1) ou relâche pendant (`Piste 6`, Cas B).
   - L'équipe menée attaque dès la `1re` minute. Si elle encaisse en premier, elle s'effondre souvent : elle a besoin d'un but de plus et ouvre encore davantage (Copenhague `0 - 3`). Si elle marque tôt, le match se tend.
   - Les deux branches sont opposées : la fiche doit les écrire toutes les deux.
9. **Ce qui se passe entre les deux manches.** Le délai (`3` jours ou `3` semaines), le match de championnat entre les deux, les blessures et les cartons de l'aller, et l'adaptation tactique de l'entraîneur qui a vu le plan adverse. L'aller est la meilleure source d'information sur le retour, à condition d'en lire les causes et pas seulement le score : un `2 - 0` né de deux coups de pied arrêtés ne dit pas la même chose qu'un `2 - 0` né de dix grosses occasions.
10. **La prolongation du retour.** Fatigue cumulée sur deux matchs, changement supplémentaire autorisé, peur de perdre plus forte que l'envie de gagner. Ce sont des buts tardifs sur erreurs physiques, ou un verrouillage total vers les tirs au but.

### 2.3 Phase de ligue européenne

11. **L'enjeu de classement des deux dernières journées.** Quatre situations très différentes :
    - (a) déjà qualifié pour le top `8` : rotation ou relâchement ;
    - (b) à une frontière de tranche (`8e`/`9e`, `16e`/`17e` pour la tête de série en barrage, ou `24e`/`25e` ; frontière `16e`/`17e` ajoutée le `26/12/2026`) : prise de risque, surtout en `2e` période si le classement en direct est défavorable ;
    - (c) déjà éliminé : relâchement, ou fierté à domicile ;
    - (d) un nul arrange les deux équipes : match fermé.

    Le classement en direct (matchs à la même heure) peut faire passer une équipe de (a) à (b) pendant le match.
12. **Des adversaires de niveaux très différents en `6` ou `8` matchs.** En phase de ligue, `6` matchs peuvent mêler le top `10` européen et des clubs de petits championnats. La `Ligne 4` (pondération par l'adversaire) y pèse plus lourd qu'en championnat : une série de victoires contre des adversaires faibles ne dit rien sur un choc à venir.

### 2.4 Play-offs de championnat (Liguilla, barrages)

13. **Même mécanique que l'aller-retour, avec le critère propre au championnat.** Avantage au mieux classé en Liguilla, prolongation seulement en finale. Ces séries doivent passer par le même bloc « Règlement et besoins ».

---

## 3. Règles proposées pour toute fiche de coupe

### R1 — Bloc « Règlement et besoins » obligatoire en en-tête (fiche non signable sans lui)

Pour chaque match à élimination, l'en-tête contient un bloc à `7` lignes, chacune sourcée et datée :

1. **Format du tour** : match sec, aller, retour, finale sur terrain neutre ou « faux neutre », ou journée de phase de ligue.
2. **Si égalité** : tirs au but directs, ou prolongation de `2 × 15` minutes puis tirs au but, ou avantage au mieux classé (avec le classement des deux équipes), ou match à rejouer.
3. **But à l'extérieur** : compte ou ne compte pas.
4. **Qui reçoit et pourquoi** : division inférieure, numéro du tableau, tête de série ou tirage.
5. **Pour un retour** : score de l'aller, cumul, et **ce dont chaque équipe a besoin à la `90e`** (exemple : « A passe avec un nul ou une victoire ; B doit gagner par `2` buts, ou par `1` but pour aller en prolongation »).
6. **Pour un aller** : date et lieu du retour.
7. **Pour une journée de phase de ligue** : classement, points, et ce que chaque équipe vise (top `8`, `9–16`, `17–24`, éviter la `25e` place), avec les autres matchs qui comptent pour elle.

*Règles vérifiées le `15/12/2026` (à revérifier dans chaque fiche, car elles changent d'une saison à l'autre) :*

| Compétition | Tours en match sec | Si égalité à la `90e` | Aller-retour | Source |
|---|---|---|---|---|
| Coupe de la Ligue anglaise | jusqu'aux quarts | **tirs au but directs**, sans prolongation | demies en aller-retour (prolongation puis tirs au but au retour) | [Vavel](https://www.vavel.com/en/football/2026/11/29/1279864-fa-cup-and-carabao-cup-rules-no-replays-extra-time-penalties-explained.html) |
| FA Cup | tous les tours, demies à Wembley | prolongation puis tirs au but, **plus de match à rejouer** dès le `1er` tour principal | aucune | [Vavel](https://www.vavel.com/en/football/2026/11/29/1279864-fa-cup-and-carabao-cup-rules-no-replays-extra-time-penalties-explained.html) |
| Coppa Italia | jusqu'aux quarts | **tirs au but directs** | demies en aller-retour (but à l'extérieur à vérifier), prolongation au retour | [Calcio e Finanza](https://www.calcioefinanza.it/2025/12/04/ci-sono-supplementari-coppa-italia/) (règlement de la Lega Serie A valable jusqu'en `2026/27`) |
| Copa del Rey | jusqu'aux quarts, **la division inférieure reçoit** | prolongation puis tirs au but | demies en aller-retour | [Wikipédia 2025-26](https://en.wikipedia.org/wiki/2025%E2%80%9326_Copa_del_Rey) (format de la saison précédente, à confirmer pour 2026-27) |
| Liguilla (Liga MX) | — | quarts et demies : **le mieux classé passe**, sans prolongation ; finale : prolongation puis tirs au but | quarts, demies et finale | [TUDN](https://www.tudn.com/futbol/liga-mx/cual-es-el-criterio-de-desempate-en-los-cuartos-de-final-del-apertura-2026-de-liga-mx) |
| Coupes UEFA (élimination) | finale | — | barrages, huitièmes, quarts et demies ; **sans but à l'extérieur** ; prolongation puis tirs au but ; les `9–16` reçoivent au retour des barrages, le top `8` reçoit au retour des huitièmes | [Vavel](https://www.vavel.com/en/international-football/2026/11/19/1279797-champions-league-knockout-play-off-rules-seeding-draw-pairs-explained.html) |
| DFB-Pokal | tous les tours, un club de 3. Liga ou amateur reçoit face à un pro | prolongation puis tirs au but | aucun | [Wikipédia 2026-27](https://en.wikipedia.org/wiki/2026%E2%80%9327_DFB-Pokal) (vérifié après l'accord) |
| DBU Pokalen | premiers tours | à vérifier par fiche | quarts en aller-retour en 2026-27 (fiches du 02/12 et du 03/12) ; la page générale de Wikipédia décrit un format plus ancien | — |

### R2 — Périmètre de l'annonce : la `90e` plus les arrêts de jeu

- Toutes les annonces (événement principal, score à la pause, score final, buts, corners, cartons) portent sur la **`90e` plus les arrêts de jeu**.
- La prolongation et les tirs au but s'écrivent dans un **bloc séparé « Si égalité à la `90e` »**. Ce bloc dit qui a l'avantage en prolongation (banc, fraîcheur), qui est le plus solide aux tirs au but (gardien), et **qui passe**.
- La reverse juge l'annonce sur la `90e` et la qualification à part. Les reverses de Barnet et de Crewe seraient à corriger sur ce point si tu veux un historique propre.

### R3 — Écrire le scénario par états de qualification

Dans la Synthèse finale, le scénario d'un retour (ou d'un match sec à égalité tardive) se déroule par **états de qualification** : « à `0 - 0`, A est qualifié, donc… ; si B marque, B passe en prolongation ou en tête, donc A doit… ». Les `Pistes 19` et `36` s'appliquent alors à ces états, et non au seul score.

### R4 — Prévision de la composition de coupe en deux versions

La section `0` (lecture d'entraîneur) d'une fiche de coupe contient un **tableau de l'historique de coupe de chaque entraîneur cette saison** :
- nombre de changements par rapport au dernier match de championnat ;
- gardien aligné ;
- heures depuis le match d'avant et jusqu'au match d'après ;
- enjeu de ces deux matchs.

Elle en tire **deux compositions** (« probable » et « autre possibilité ») avec la catégorie de la `Piste 26` pour chacune, et dit **ce que chaque version change au scénario**. Au contrôle `H-1`, si c'est l'autre version qui sort, la prédiction est refaite (règle du mainteneur : la prédiction change, la note ne descend pas automatiquement).

### R5 — Règle des clubs sans données (observation restreinte)

Quand une équipe n'a ni buts attendus ni composition exploitable (ligue absente du registre `09`, club amateur), la fiche passe en **observation restreinte** :
- **autorisé** : un événement qui repose sur l'équipe documentée et sur l'écart de divisions (exemple : « le pro marque », « le pro mène à la pause » si la `Piste 26` annonce un écrasement précoce) ;
- **interdit** : score exact, « les deux équipes marquent », partage des corners, tout ce qui suppose de connaître le côté aveugle ;
- la fiche dit en une phrase pourquoi.

Cela évite les contradictions internes comme sur Guiseley, où la `Piste 26` annonçait un écrasement et le scénario un `0 - 0` à la pause.

### R6 — Une reverse de coupe juge aussi la règle du tour et la composition

La reverse d'un match de coupe ajoute deux lignes à son tableau « prédit contre réel » :
- **règlement et besoins** : bien lus, ou mal lus ;
- **composition** : version probable sortie, autre version sortie, ou ni l'une ni l'autre.

C'est ce qui permettra de compter, format par format, d'où viennent les échecs.

---

## 4. Pistes à l'essai proposées

*Rédigées dans le format de `methode/04` : constat de départ, mécanisme, quoi observer avant match, ce qu'elle annonce de vérifiable, frontières, suite à donner. Toutes à poids `0` jusqu'à la Double Preuve (mécanisme clair, contre-exemples, `5` à `10` matchs variés avant le coup d'envoi).*

### Découpage de la `Piste 28` en trois pistes

La `Piste 28` mélange trois situations qui n'ont pas la même mécanique. Je propose de la découper, comme la `Piste 2` le prévoit déjà pour elle-même :

- **`28a` — Manche aller.** L'équipe qui reçoit au retour gère l'aller pour rester en vie ; la plus forte peut au contraire chercher à tuer la série. *À observer* : ordre des manches, écart de force, déclarations, composition (rotation avant un match de championnat). *Annonce vérifiable* : pour l'équipe qui reçoit au retour, moins de prise de risque en fin de match quand l'écart est de `0` ou `1` but (peu de joueurs offensifs ajoutés après la `70e`, peu de tirs dans les `20` dernières minutes). *Cas de départ* : `Copenhague 0 - 2 Midtjylland` (validé pour le plafond de buts ; jugé ambigu pour la gestion dans `methode/04`, qui fait foi). *Contre-exemple à chercher* : un aller ouvert entre deux équipes offensives.
- **`28b` — Match retour : le cumul comme point de départ.** Reprend le point 2 de l'ancienne `28` et ajoute le **critère d'égalité** (R1), les **états de qualification** (R3), et les deux branches du retour avec gros écart (§2.2 point 8). *Cas de départ* : `Cruz Azul 2 - 0 Toluca` (relu avec le bon règlement), Midtjylland–Copenhague retour (date à vérifier), `Aston Villa 3 - 2 PSG` (référence). *Annonce vérifiable* : l'équipe qui doit marquer a plus de tirs et de corners en `1re` mi-temps que sa moyenne ; si elle encaisse en premier, l'écart final dépasse l'écart prévu.
- **`28c` — Finale sur terrain neutre ou « faux neutre ».** Le point 3 de l'ancienne `28`, sans changement.

### Piste 40 — Fin de match sec selon le règlement : tirs au but directs contre prolongation

- **Constat de départ** : la `Piste 27` décrit la fin de match sec sans distinguer ce qui arrive à égalité. Or la Coupe de la Ligue anglaise et la Coppa Italia (jusqu'aux quarts) vont aux tirs au but dès la `90e`, alors que la FA Cup, la Copa del Rey et les retours européens passent par `30` minutes de prolongation.
- **Mécanisme** :
  - avec tirs au but directs, l'outsider à égalité a une issue à portée : il verrouille encore plus, et le favori force tout dans les `20` dernières minutes (corners et tirs de loin en hausse, plus de grosses occasions en toute fin de match) ;
  - avec prolongation, le favori garde son calme et le but décisif glisse plus souvent après la `90e`.
- **Quoi observer avant match** : règlement (R1), profondeur du banc offensif du favori, fraîcheur des deux équipes, solidité du gardien de l'outsider.
- **Annonce vérifiable** : à égalité à la `70e`, plus de corners du favori entre la `70e` et la `90e` avec tirs au but directs qu'avec prolongation ; avec prolongation, plus de matchs encore à égalité à la `90e`.
- **Frontières** : un but avant la `60e` éteint la piste. Elle ne vaut qu'entre deux équipes dont l'une est nettement plus forte.
- **Suite à donner** : compter sur tous les matchs secs du registre, avec le minutage des buts et des corners.

### Piste 41 — La prolongation : banc, fraîcheur et peur de perdre

- **Constat de départ** : nos coupes reversées ont plusieurs décisions après la `90e` (Barnet à la `112e`, Crewe à la `101e`, Leverkusen–Leipzig `3 - 3` puis `4 - 5`). Aucune piste ne dit qui gagne la prolongation.
- **Mécanisme** : en prolongation, ce qui compte est la qualité des derniers entrants, l'état physique (repos des `10` derniers jours, minutes jouées par les titulaires) et le gardien. L'équipe de division inférieure, souvent semi-professionnelle, perd en vitesse de course.
- **Quoi observer** : changements restants, banc offensif (`Ligne 6`), heures de repos (`Piste 5`), statut professionnel ou non.
- **Annonce vérifiable** : dans le bloc « Si égalité à la `90e` » (R2), qui marque le premier en prolongation, ou qui passe aux tirs au but.
- **Frontières** : la piste ne joue que si le match va en prolongation : elle ne doit jamais changer l'annonce à la `90e`.

### Piste 42 — Rotation de coupe prévue par l'historique de l'entraîneur

- **Constat de départ** : Luton et Plymouth ont fait tourner alors que les fiches attendaient leur onze habituel ; Como a fait tourner comme dans la version d'alerte de sa fiche, mais la prédiction n'a pas été refaite (§1.2, Manque 3).
- **Mécanisme** : un entraîneur répète ses choix. Il garde le même gardien de coupe, fait tourner le même nombre de joueurs avant un match de championnat important, et ménage les mêmes cadres. Le calendrier (match d'après dans moins de `96` heures, enjeu du championnat) dit quand il le fera.
- **Quoi observer** : le tableau d'historique de R4, le classement en championnat (lutte pour le maintien, pour le titre, ou rien à jouer), les déclarations d'avant-match.
- **Annonce vérifiable** : le nombre de changements à `± 2` près, et le gardien. C'est ce que la reverse compte (R6).
- **Frontières** : un nouvel entraîneur n'a pas d'historique (`Piste 7`) : la fiche le dit et présente les deux versions à égalité.
- **Suite à donner** : à consigner dans `acteurs/entraineurs/` (gardien de coupe, nombre de changements, contexte), pour que la prévision s'améliore à chaque tour.

### Piste 43 — Enjeu de classement aux deux dernières journées de phase de ligue européenne

- **Constat de départ** : la Ligue Conférence finit sa phase de ligue le `17/12/2026`. Les autres coupes d'Europe finissent la leur en janvier. Aucune fiche européenne du `10/12` n'a mesuré l'enjeu comptable.
- **Mécanisme** : les quatre situations du §2.3 point 11. Ce qui produit l'effet sur le terrain, c'est la composition (rotation des équipes déjà fixées) et la prise de risque en `2e` période selon le classement en direct.
- **Quoi observer** : classement, points, différence de buts, adversaires des concurrents à la même heure, ce que chaque place rapporte (huitième direct, tête de série en barrage, élimination), et le prochain match de championnat de chaque équipe.
- **Annonce vérifiable** :
  - (a) une équipe déjà fixée dans sa tranche aligne au moins `3` changements par rapport à son dernier match européen ;
  - (b) une équipe à la frontière qui est menée ou à égalité à l'heure de jeu tire plus en `2e` période que sa moyenne ;
  - (c) un match où le nul arrange les deux équipes reste sous sa moyenne de buts.
- **Frontières** : une équipe sans banc (`Piste 6`, modération) ne peut pas faire tourner ; un club pour qui l'Europe est l'objectif de la saison joue même déjà qualifié.
- **Suite à donner** : la journée du `17/12` donne d'un coup jusqu'à `18` matchs à observer ; les dernières journées de Ligue des Champions et de Ligue Europa en janvier en donnent d'autres.

### Piste 44 — Lire l'aller pour prévoir le retour (causes, pas score)

- **Constat de départ** : nos fiches de retour reprennent le score de l'aller sans dire comment il est né.
- **Mécanisme** : un écart à l'aller né de coups de pied arrêtés, d'un carton rouge ou d'un gardien en surrégime (`Ligne 5`) ne se reproduit pas forcément ; un écart né d'une vraie domination de jeu (grosses occasions, territoire) a plus de chances de se répéter. Les blessures, les suspensions et l'adaptation tactique entre les deux manches changent les forces.
- **Quoi observer** : la fiche ou la reverse de l'aller (ou ses statistiques), buts par phase de jeu, gardiens, cartons, joueurs sortis blessés, délai entre les manches.
- **Annonce vérifiable** : dans la fiche du retour, une ligne « ce qui tient de l'aller » et une ligne « ce qui ne tient plus », jugées en reverse.

---

## 5. Ce que la fiche de coupe doit contenir en plus de la fiche normale

1. **En-tête** : le bloc « Règlement et besoins » (R1), sourcé et daté.
2. **Section `0`** : le tableau d'historique de coupe des deux entraîneurs et les deux compositions possibles (R4, `Piste 42`).
3. **Section `1` (`Lignes 1` à `7`)** :
   - `Ligne 1` : dire si le terrain vient d'un mérite ou du tirage (la division inférieure qui reçoit) ;
   - `Ligne 3` : rappeler que la coupe a son propre échantillon ;
   - `Ligne 4` : pondérer plus fort en phase de ligue.
4. **Section `2` (pistes)** : `26`, `27`, `28a/b/c` selon le format, et `40` à `44` quand elles s'appliquent.
5. **Pour un retour** : un paragraphe « Ce que l'aller nous apprend » (`Piste 44`).
6. **Section `5` (Synthèse)** : le scénario par états de qualification (R3), puis le bloc « Si égalité à la `90e` » (R2).
7. **En bref (TL;DR)** : la mention « annonces sur la `90e` plus les arrêts de jeu » et, pour un club aveugle, « observation restreinte » (R5).
8. **Reverse** : les deux lignes « règlement et besoins » et « composition » (R6).

---

## 6. Comment valider sur les prochains matchs

**Comptage par format, pas en bloc.** On tient le registre [`registre_validation.md`](registre_validation.md) avec une ligne par match de coupe : format (sec entre pros, sec avec écart de `2+` divisions, aller, retour, journée de phase de ligue), règlement, événement à la `90e` réussi ou non, composition lue ou non, pistes appliquées et verdict.

**Double Preuve par piste** : pour chaque piste du §4, il faut :
- `5` à `10` matchs variés analysés **avant** le coup d'envoi ;
- au moins un contre-exemple expliqué ;
- le mécanisme vu sur le terrain (pas seulement le résultat).

La promotion vers `02` reste autonome selon ta règle ; un retrait passe par toi.

**Sortie du « hors coupon », format par format.** À toi de fixer les seuils. Je propose qu'un format puisse sortir du protocole expérimental quand il réunit tout à la fois :
- `10` fiches reversées ;
- la composition bien prévue dans au moins `7` cas sur `10` ;
- le règlement juste dans `10` cas sur `10` ;
- des réussites par palier de note pas moins bonnes que celles du championnat sur la même période.

Le calcul de la note lui-même reste dans l'autre fil.

**Calendrier d'essai** :

| Quand | Matchs | Ce qu'on teste |
|---|---|---|
| Tout de suite, sans analyse préalable | Les `7` coupes du mardi `15/12` (`5` Copa del Rey, `1` Coppa Italia, `1` Coupe de la Ligue anglaise) | Seulement R1 et `Piste 42` en **test à l'aveugle partiel** : écrire le règlement et la composition prévue à partir des données d'avant-match du pack, puis comparer. On ne juge pas de prédiction de score, puisqu'aucune n'a été faite avant le match. |
| Jeudi `17/12` | Dernière journée de Ligue Conférence | `Piste 43` (enjeu de classement), R1 point 7 |
| Janvier 2027 | Coupes nationales (Copa del Rey, Coppa Italia, FA Cup), demies aller-retour de la Coupe de la Ligue anglaise, dernières journées de Ligue des Champions et Ligue Europa | R1 à R6, `Pistes 40` à `44`, `28a/b` |
| Février 2027 | Barrages européens en aller-retour | `28a`, `28b`, `44` sur des paires complètes |

---

## 7. Ce que j'intégrerais au dépôt si tu dis oui

- `methode/04` : découpage de la `Piste 28` en `28a/b/c`, ajout des `Pistes 40` à `44`.
- `methode/03` : règles R1 à R6 dans la structure canonique et le TL;DR (synchronisation obligatoire dans le même tour, selon ta règle).
- `methode/09` §1.D : renvoi vers R1 et tableau des règlements, avec une ligne pour les play-offs de championnat (Liguilla).
- `methode/05` : les deux lignes de reverse de R6 et la règle de la `90e`.
- `.GCC/branches/brief_redacteur_coupes.md` : mis à jour avec les nouvelles obligations.
- `.GCC/main.md` : la décision journalisée.
- Une note de correction sur la reverse `Cruz Azul – Toluca` (règlement mal lu), et sur les reverses de Barnet et Crewe (jugées après prolongation), si tu veux corriger l'historique.

Je ne touche pas aux fichiers du fil qui travaille sur les notes.

---

*Sources externes consultées le `15/12/2026` : [TUDN — critère de départage de la Liguilla](https://www.tudn.com/futbol/liga-mx/cual-es-el-criterio-de-desempate-en-los-cuartos-de-final-del-apertura-2026-de-liga-mx), [TUDN — demi-finales Apertura 2026](https://www.tudn.com/futbol/liga-mx/liguilla-liga-mx-asi-se-jugaran-las-semifinales-del-apertura-2026), [Vavel — FA Cup et Coupe de la Ligue](https://www.vavel.com/en/football/2026/11/29/1279864-fa-cup-and-carabao-cup-rules-no-replays-extra-time-penalties-explained.html), [Vavel — barrages de Ligue des Champions](https://www.vavel.com/en/international-football/2026/11/19/1279797-champions-league-knockout-play-off-rules-seeding-draw-pairs-explained.html), [Wikipédia — Ligue Conférence 2026-27](https://en.wikipedia.org/wiki/2026%E2%80%9327_UEFA_Conference_League), [Wikipédia — Copa del Rey 2025-26](https://en.wikipedia.org/wiki/2025%E2%80%9326_Copa_del_Rey), [Calcio e Finanza — règlement de la Coppa Italia](https://www.calcioefinanza.it/2025/12/04/ci-sono-supplementari-coppa-italia/), [Flashscore — Midtjylland–Copenhague retour](https://www.flashscore.com.ng/news/soccer-betano-pokalen-midtjylland-thrash-fc-copenhagen-again-to-reach-danish-cup-semi-finals/K2MWghp4/).*
