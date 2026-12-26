# Reverse-analyse — Barnsley `1 - 1` Milton Keynes Dons

- **Compétition et coup d'envoi** : League One (match en retard, d'abord prévu le `03/10/2026` selon la fiche d'avant-match), mardi `15/12/2026`, `19:45` UTC, Oakwell, `8 113` spectateurs (Yorkshire Post, MK Citizen). Arbitre : Leigh Doughty (Yorkshire Post, MK Citizen).
- **Fiche d'avant-match** : Google Drive, document `11_barnsley_vs_mk_dons` (écrite le `14/12` vers `23:45` UTC, relue le `14/12` à `23:56` UTC ; onzes probables ; aucune reprise `H-1` trouvée). Les rangs, entraîneurs, chiffres de saison et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `16/12`) : Sky Sports (dépêche du `15/12`, buts et action de chacun, but refusé), Express & Star (`15/12`, `22:45` GMT : buts, occasions, propos de Stendel), Yorkshire Post (`15/12`, `22:04` GMT : buts avec minutes, occasions, onzes, remplacements avec minutes, remplaçants sans entrer), MK Citizen (deux articles du `15/12` : déroulé, cartons, remplacements, onzes ; propos de Warne), ESPN (page du `15/12` relevée à la `37e` : systèmes, onzes, bancs et statistiques arrêtées à la `37e`), soccerway et statshub (score final, recoupé). Les pages officielles de Barnsley et de MK Dons ne se sont pas chargées ; statshub ne donnait pas les valeurs des statistiques ; les pages Sporting Life trouvées portaient sur un match de `2022`.
- **Données manquantes** : tirs, tirs cadrés, buts attendus, possession, corners et fautes **du match entier** (seul un relevé ESPN arrêté à la `37e` a été lu par l'auteur ; totaux du match ajoutés au §1 depuis statz.ai lors de la relecture, source unique ; buts attendus toujours absents), minutes des cartons, grosses occasions, nombre d'arrêts. Les systèmes viennent de la page ESPN à la `37e` ; les changements de forme après la pause ne sont décrits par aucune source. Le remplacement de Barnett est noté à la `60e` (MK Citizen) ou à la `61e` (Yorkshire Post) : écart non résolu. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx barnsley_mk_dons_15_12.xlsx --out-md barnsley_mk_dons_15_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Barnsley devant) | `1 - 1` | Raté |
| Score final | `1 - 2` (central), variante `1 - 1` | `1 - 1` | Raté sur le central ; **variante exacte** |
| `MT / Fin` | `V1 / V2` | `X / X` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V2` (`1 - 0` puis `0 - 2`) | `X / X` (`1 - 1` puis `0 - 0`) | Raté |
| **Prédiction principale : MK Dons marque** | Note B `7,7 / 10` | but de Sanders à la `45+1e` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (score recalculé à chaque but) : `43'` Ben Hamed Touré pour Barnsley (`1 - 0`) : Yoganathan récupère un mauvais contrôle de Gilbey, part seul, attire Goode et laisse Touré frapper dans la lucarne (MK Citizen, Sky Sports) ; `45+1'` Jack Sanders pour MK Dons (`1 - 1`), reprise à bout portant sur un **corner de Ryan Wintle**, une finition « improvisée » selon le Yorkshire Post (Sky Sports, Express & Star). Vers la `27e` (MK Citizen), un but de Barnsley est refusé : une frappe basse de Yoganathan déviée par Touré, signalé hors-jeu.
- **Statistiques arrêtées à la `37e` (ESPN, Barnsley - MK Dons, score `0 - 0` à ce moment)** : possession `55 % - 45 %`, avantage Barnsley ; tirs `9 - 1`, avantage Barnsley, dont cadrés `1 - 0` et contrés `4 - 0` ; corners `2 - 0` ; hors-jeu `3 - 0` ; dégagements `10 - 22` ; fautes `4 - 3` ; arrêts `0 - 1`. Ces chiffres ne valent que pour les `37` premières minutes.
- **Match entier (statz.ai, copie du `19/12`, ajouté lors de la relecture Verrou 3 ; source unique, non recoupée)** : possession `51 % - 49 %` ; tirs `19 - 9`, avantage Barnsley ; tirs cadrés `2 - 2` ; corners `7 - 6` ; fautes `9 - 8` ; jaunes `2 - 2`. Les écarts avec le relevé ESPN de la `37e` viennent de deux sources différentes : aucune part par période n'en est tirée (non isolable au dossier).
- **Occasions décrites après la `37e` et en seconde mi-temps** : *Barnsley* : frappe de McGeehan après un contre détournée par Dennis (« au milieu de la première mi-temps » selon Express & Star : peut-être avant la `37e`, non tranché), frappe de Gale à bout portant contrée sur corner, tête manquée d'O'Riordan, frappe de Touré à côté, frappes de McGeehan et de Brownlie au-dessus en seconde mi-temps, frappe de Kirk contrée en fin de match (Yorkshire Post). *MK Dons* : Collins proche en seconde mi-temps (Sky Sports, Express & Star), occasions de Wintle et de Wiles, une reprise ratée de Fullah, entrant, présentée comme la plus nette (MK Citizen).
- **Discipline** : jaunes pour Smith et Okedina (Barnsley), Ekpiteta et Sanders (MK Dons), minutes non données (MK Citizen) ; le Yorkshire Post n'en mentionne aucun. `0` carton rouge trouvé. Fautes du match entier : non trouvées.

## 2. Composition et lecture d'entraîneur

- **Barnsley (Daniel Stendel, `4-2-3-1` selon ESPN à la `37e`)** : Slicker (gardien), Gale, O'Riordan, Okedina, Smith, McGeehan, Kelly (titulaires) ; Alker (titulaire sorti à la `74e`), Touré (titulaire sorti à la `79e`, buteur à la `43e`), Brownlie (titulaire sorti à la `79e`), Yoganathan (titulaire sorti à la `79e`). Entrants : Cleary (entrant à la `74e` pour Alker), Kirk (entrant à la `79e` pour Touré), Taylor (entrant à la `79e` pour Brownlie), Connell (entrant à la `79e` pour Yoganathan). Banc sans entrer : Ravenhill, Bland, Hudson (Yorkshire Post, MK Citizen, banc ESPN concordant). Poste de Smith non donné ; il est classé parmi les défenseurs dans l'ordre de la page ESPN (déduit).
- **Joueurs de Barnsley annoncés au pré-match** (onze probable de Sports Mole selon la fiche : Slicker ; Gale, Okedina, O'Riordan, Noslin ; McGeehan, Kelly ; Brownlie, Yoganathan, Cleary ; Touré) : Slicker, Gale, Okedina, O'Riordan, McGeehan, Kelly titulaires, conformes ; Brownlie, Yoganathan, Touré titulaires (sortis à la `79e`) ; **Noslin**, annoncé latéral gauche hors poste, absent des deux listes (**écart**) ; **Cleary**, annoncé titulaire, entrant à la `74e` pour Alker (**écart**) ; **Alker** (cité en Piste 36 comme entrant possible) titulaire ; **Smith**, non cité, titulaire ; **Kay**, « suspendu, très probable », absent des deux listes (conforme ; la suspension elle-même n'est pas confirmée par les sources lues) ; **Shepherd** et **Larkeche**, incertains, absents des deux listes ; **Connell**, absent du 12/12 sans raison connue, entrant à la `79e` pour Yoganathan ; **Kirk** (cité comme entrant possible) entrant à la `79e` pour Touré ; Richards, Adeyemo, Jalo (absents anciens) absents des deux listes, conformes.
- **MK Dons (Paul Warne, `3-1-4-2` selon ESPN à la `37e`)** : Dennis (gardien), Goode, Wintle, Wiles, Collins, Paterson (titulaires) ; Ekpiteta (titulaire sorti à la `46e`), Campbell (titulaire sorti à la `46e`), Barnett (titulaire sorti à la `60e` ou à la `61e`), Sanders (titulaire sorti à la `70e`, buteur à la `45+1e`), Gilbey (titulaire sorti à la `84e`). Entrants : Nelson (entrant à la `46e` pour Ekpiteta), Bramall (entrant à la `46e` pour Campbell), Gethin Jones (entrant à la `60e` ou `61e` pour Barnett), Fullah (entrant à la `70e` pour Sanders), Barlaser (entrant à la `84e` pour Gilbey). Banc sans entrer : Stacey, Crowley.
- **Joueurs de MK Dons annoncés au pré-match** (onze probable de Sports Mole : Dennis ; Ekpiteta, Goode, Sanders ; Barnett, Wintle, Crowley, Campbell ; Gilbey ; Collins, Paterson, en `3-4-1-2`) : Dennis, Goode, Wintle, Collins, Paterson titulaires, conformes ; Ekpiteta, Campbell (sortis à la `46e`), Barnett (sorti à la `60e`–`61e`), Sanders (sorti à la `70e`), Gilbey (sorti à la `84e`) titulaires ; **Crowley**, annoncé titulaire, banc sans entrer (**écart**) ; **Wiles**, non annoncé dans ce onze (le pack le prévoyait), titulaire ; **Gethin Jones** (prévu titulaire par le pack) entrant ; Nombe, Wilson, Hepburn-Murphy et MacGillivray (absents annoncés) absents des deux listes, conformes. Système : `3-1-4-2` à la `37e`, l'une des options annoncées ; le point « non tranché » de la fiche (Paterson titulaire ou non) est tranché : **Paterson titulaire avec Collins**.
- **Lecture d'entraîneur** (`Piste 35`) : Warne a fait, selon le MK Citizen, deux changements dans son onze (Paterson et Barnett titulaires à la place de Gethin Jones et Crowley), soit le dispositif de seconde mi-temps du `12/12`, comme Sports Mole l'annonçait ; il a de nouveau fait un double changement à la pause. Stendel a fait son premier changement à la `74e` (« à `16` minutes de la fin », Yorkshire Post), plus tard que la fourchette de la fiche (`64e`–`71e`).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Barnsley presse et domine l'entame** : à la `37e`, Barnsley a `9` tirs contre `1`, `55 %` du ballon et `3` hors-jeu (ESPN) ; Collins et Paterson courent après des ballons longs (MK Citizen). Un but de Barnsley est refusé pour hors-jeu vers la `27e`.
2. **Deux buts en trois minutes avant la pause** : Touré ouvre à la `43e` sur une erreur de contrôle de Gilbey exploitée par Yoganathan ; Sanders égalise à la `45+1e` sur un corner de Wintle. MK Dons, sans tir cadré à la `37e`, égalise par un coup de pied arrêté.
3. **Une seconde mi-temps sans but** : Warne remplace Ekpiteta et Campbell à la pause ; ses changements « freinent » Barnsley selon le MK Citizen, et le jeu devient haché ; Warne lui-même dit que son équipe était « ouverte à chaque attaque ». Barnsley a encore des frappes (McGeehan, Brownlie, Touré, Kirk), MK Dons une occasion de Collins et une reprise ratée de Fullah. Stendel ne change qu'à partir de la `74e`.

### 3.2 Ce qui a tenu

- **Le but de MK Dons par coup de pied arrêté** (Note B, section `3.C`, `Piste 1`) : la fiche écrivait que les coups de pied arrêtés de MK Dons, « portés par Wintle au tir et Goode, Sanders de la tête, présents », contre une défense de Barnsley qui a encaissé `10` de ses `33` buts ainsi et qui perd Kay, étaient « le mécanisme le plus net du match » et « un déclencheur qui ne dépend pas de la finition ». *Création*, à la `37e` : `1` tir pour MK Dons, `0` cadré ; la création de jeu courant était faible. *Conversion*, à part : le but vient précisément du déclencheur annoncé, un corner de Wintle repris par Sanders, sur un ballon qualifié d'improvisé. Les porteurs étaient présents ; Kay était absent des deux listes. Le rôle de l'absence de Kay dans ce corner (qui marquait Sanders) n'est pas décrit : non mesurable au dossier.
- **« Barnsley `1` »** (`Verrou 1`, partie Barnsley) : la fiche le fondait sur un pressing haut à domicile qui produit des buts avant la pause, porté par Cleary, Kelly et Yoganathan. *Création* : `9` tirs à la `37e`, un but refusé, puis d'autres frappes en seconde mi-temps. *Conversion*, à part : `1` but, sur `9` tirs à la `37e` dont `1` cadré (match entier : `19` tirs, `2` cadrés selon statz.ai) ; Touré marque, mais frappe aussi à côté après la pause ; la `Piste 21b` (« Barnsley convertit moins qu'il ne crée ») est conforme à la description. Le but vient d'une erreur de Gilbey exploitée par Yoganathan, présent ; Cleary, nommé comme porteur, n'est entré qu'à la `74e`.
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : `1 - 1` à la pause ; le but de Barnsley tombe à la `43e`, dans la tranche « entre la `31e` et la pause » que la fiche décrivait.
- **La correction de Warne à la pause** (`Pistes 19 et 25`) : double changement à la `46e`, comme annoncé.

### 3.3 Pourquoi `1 - 1` à la pause et pas `1 - 0`, et pourquoi pas `1 - 2`

- **La condition `(c)` de la fiche s'est réalisée sans reprise** : la fiche écrivait en section `5` bloc `4` : « (c) Paterson titulaire avec Collins (`3-4-1-2` de Sports Mole) : la pause `1 - 0` devient moins probable (MK Dons offensif dès l'entame), scores à revoir vers `1 - 1` à la pause ». Paterson a débuté avec Collins ; aucune reprise `H-1` n'a été trouvée, et la pause a fini à `1 - 1`. Le chemin n'est cependant pas celui écrit : MK Dons n'a pas été offensif dès l'entame (`1` tir à la `37e`), il a égalisé sur corner. La condition visait le bon score par une cause qui ne s'est pas produite.
- **« MK Dons marque surtout après la pause »** (`Verrou 2`, `Ligne 1`) : la fiche appuyait le moment du but sur la prudence d'entame de Warne à l'extérieur (`0` premier but avant la pause en `8` déplacements). La prudence était bien là (`1` tir à la `37e`) ; mais un coup de pied arrêté ne dépend pas de l'entame, et la fiche l'avait elle-même décrit comme un déclencheur indépendant. Placer ce déclencheur dans une seconde mi-temps venait d'une série de moments de buts sans lien avec lui.
- **La seconde mi-temps à `0 - 2` annoncée** (`Piste 19` volet « Barnsley mène à la pause ») : la condition ne s'est pas réalisée (`1 - 1` à la pause). Le scénario « Barnsley recule après l'heure » ne se vérifie pas non plus : Barnsley a continué à frapper (McGeehan, Brownlie, Touré, Kirk), et Warne dit que son équipe était ouverte. *Création* de MK Dons après la pause : Collins, Wiles, Wintle, Fullah, nombre de tirs absent. *Conversion* : `0`. La création de jeu courant de MK Dons est restée faible tout le match, ce que Warne reconnaît (« une mauvaise performance avec le ballon »).
- **Le moteur de création de MK Dons** (`Ligne 2`) : la fiche le plaçait dans le trio Wintle, Gilbey, Crowley derrière Collins. Crowley est resté sur le banc ; Gilbey a perdu le ballon qui amène le but de Barnsley. Le seul but de MK Dons vient de Wintle, mais sur corner, pas par la création.
- **Le côté gauche de Barnsley** (`Pistes 1, 22`, section `C`) : la fiche le voyait tenu par Noslin, ailier mis latéral, « point faible du jour ». Noslin est absent des deux listes ; Smith, non cité, a débuté (poste non donné). L'annonce ne peut pas être jugée sur ce côté.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le but de MK Dons sur coup de pied arrêté (porteurs nommés et présents), le but de Barnsley avant la pause, la correction de Warne à la pause, la pause à `1 - 1` par la condition `(c)` de la fiche, et le score final, variante de la fiche.
- **Part de hasard** : l'erreur de contrôle de Gilbey qui amène le but de Barnsley ; la reprise improvisée de Sanders ; le but refusé de Barnsley.
- **Non tranché** : les statistiques après la `37e`, le changement de forme de Warne à la pause, le poste de Smith, le rôle de l'absence de Kay sur le corner.

## 4. Ce que la note aurait dû dire

- **Note B `7,7 / 10` sur « MK Dons marque »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement arrive à la `45+1e` par le déclencheur que la fiche nommait (`+0,2` sur les coups de pied arrêtés), alors que la création de jeu courant de MK Dons était presque nulle avant la `37e` ; il ne dépend pas d'un fait tardif. Le retrait de `-0,4` (irrégularité : onzes probables, matchs blancs de MK Dons chez des mal classés en bloc bas, et « entame prudente de MK Dons qui repousse le but après la pause ») visait en partie le moment, pas l'événement : cette part n'avait pas d'objet pour un but sur coup de pied arrêté.
- **Note A `4,0 / 10`** : juste. La pause et le scénario ont manqué, le score final tombe sur la variante ; la lisibilité du déroulé était faible.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, partie Barnsley | Barnsley `1`, avant la pause, par son pressing | `1` but à la `43e` (Touré, sur erreur de Gilbey) | Juste |
| `Verrou 1`, partie MK Dons | MK Dons `2` (`1` en variante) | `1` but, sur corner ; création de jeu courant faible | Faux sur le nombre ; déclencheur juste |
| `Verrou 2` (scénario) | `1 - 0` à la pause, `0 - 2` en seconde mi-temps | `1 - 1` à la pause, `0 - 0` en seconde mi-temps | Faux |
| Section `5` bloc `4`, condition `(c)` | Paterson titulaire avec Collins : pause vers `1 - 1` | Paterson titulaire avec Collins ; pause `1 - 1` ; aucune reprise `H-1` trouvée | Condition réalisée, non appliquée ; score juste, cause annoncée (entame offensive) fausse |
| Section `5` bloc `4`, conditions `(a)`, `(b)`, `(d)` | Kay titulaire ; Collins absent ; Shepherd et Larkeche titulaires | Kay, Shepherd, Larkeche absents des deux listes ; Collins titulaire | Rien à juger : condition jamais réalisée (aucune des trois) |
| `Ligne 1` | MK Dons prudent avant la pause dehors ; Barnsley encaisse à chaque réception et marque | `1` tir de MK Dons à la `37e` ; Barnsley marque et encaisse | Juste |
| `Ligne 2` | forme de MK Dons portée par Wintle, Gilbey, Crowley | Crowley remplaçant sans entrer ; but sur corner de Wintle ; « mauvaise performance avec le ballon » (Warne) | Partiel (but sur coup de pied arrêté, pas par la création) |
| `Ligne 4` | MK Dons créera parce que Barnsley ne défend pas en bloc bas chez lui | Barnsley presse ; MK Dons a `1` tir à la `37e` et peu d'occasions ensuite | Trompeur (MK Dons crée peu aussi face à un bloc qui presse) |
| `Ligne 5` | Dennis poids nul ; Slicker sans tendance | Dennis détourne une frappe de McGeehan, loué par Warne sur les coups de pied arrêtés ; Slicker battu sur corner | Juste (le poids nul n'a rien coûté) |
| `Ligne 6` | seule absence structurante : Kay | Kay absent des deux listes ; but encaissé sur corner ; marquage non décrit | Rien à juger : non mesurable au dossier (marquage du corner absent) |
| Section `C`, coups de pied arrêtés | croisement le plus net du match : Wintle au tir, Goode et Sanders de la tête | corner de Wintle, but de Sanders à la `45+1e` | Juste |
| `Piste 1` | MK Dons obtient une grosse occasion ou un but côté gauche de Barnsley ou sur coup de pied arrêté | but sur corner | Juste |
| `Piste 22` | Noslin, ailier, latéral gauche : point faible du jour | Noslin absent des deux listes | Rien à juger : condition jamais réalisée (Noslin absent des deux listes) |
| Section `C`, duel à gauche de Barnsley | duel le plus déséquilibré : Noslin ou Larkeche contre le piston droit de MK Dons | Noslin et Larkeche absents des deux listes ; Smith titulaire, poste non donné | Rien à juger : condition jamais réalisée (ni Noslin ni Larkeche sur la feuille) |
| `Piste 19` volet « Barnsley mène à la pause » | recule après l'heure, l'adversaire renverse | `1 - 1` à la pause | Rien à juger : condition jamais réalisée (Barnsley pas devant à la pause) |
| `Piste 19` volet « MK Dons mené ou à égalité » | Warne change à la pause, seconde mi-temps souvent gagnée | à égalité à la pause : double changement à la `46e` ; seconde mi-temps `0 - 0` | Partiel (correction juste, aucun but) |
| `Piste 13` | tendances par mi-temps lues via la `Piste 19` | — | Rien à juger : annonce déjà jugée (`Piste 19`, ci-dessus) |
| `Piste 36` volet « à `0 - 0` ou mené, MK Dons à deux attaquants » | Paterson avec Collins | Paterson et Collins titulaires dès le coup d'envoi (`3-1-4-2`) | Juste |
| `Piste 36` volet « MK Dons mène » | garde son `3-1-4-2` | condition jamais réalisée (MK Dons jamais devant) | Rien à juger : condition jamais réalisée (MK Dons jamais devant) |
| `Piste 36` volet « Barnsley mené » | garde son `4-2-3-1`, ajoute Kirk ou Alker | condition jamais réalisée (Barnsley jamais mené) ; Kirk entré à `1 - 1` à la `79e` | Rien à juger : condition jamais réalisée (Barnsley jamais mené) |
| `Piste 21a` | plusieurs cartons pour Barnsley ; risque de penalty si Noslin défend en retard | `2` jaunes pour Barnsley (Smith, Okedina), `2` pour MK Dons (noms : MK Citizen ; nombre `2 - 2` recoupé par statz.ai) ; Noslin absent ; aucun penalty | Juste sur les cartons ; volet penalty : condition jamais réalisée |
| `Piste 21b` | Barnsley convertit moins qu'il ne crée ; Collins sans surrégime compté | `9` tirs, `1` cadré à la `37e`, `1` but ; Collins sans but | Juste |
| `Piste 25` | Warne corrige à la pause ; Stendel change tard | double changement de Warne à la `46e` ; premier changement de Stendel à la `74e` | Juste |
| `Piste 29` | `0 - 0` à la pause refusé ; Barnsley marque entre la `31e` et la pause | `1 - 1` à la pause ; but de Barnsley à la `43e` | Juste |
| `Piste 33` | Stendel pourrait reculer Cleary pour fermer sa gauche | Cleary remplaçant ; Barnsley presse et tire `9` fois avant la `37e` | Rien à juger : condition jamais réalisée (aucun repli observé, Cleary non titulaire) |
| `Piste 35` (lecture d'entraîneur, onzes probables) | onzes de Sports Mole ; système de MK Dons non tranché | MK Dons conforme sauf Wiles pour Crowley ; Barnsley sans Noslin ni Cleary, avec Alker et Smith | Partiel |
| `Piste 8` | météo sans effet ; arbitre renvoyé à la `Piste 21a` | — | Rien à juger : annonce déjà jugée (`Piste 21a`) ; météo sans effet prévu au pré-match |
| `Piste 32` | croisement à gauche, sans effet prévu au score | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 5` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 7` | corners non retenus comme prédiction | corners `2 - 0` à la `37e`, `7 - 6` sur le match (statz.ai) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | FA Cup et EFL Trophy comptés pour le calendrier seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 2, 6, 7, 11, 12, 16, 17, 18, 20, 23, 24, 30, 31, 34` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (moment d'un but sur coup de pied arrêté)** : quand la prédiction repose sur un déclencheur indépendant de la finition (coup de pied arrêté), la fiche ne le place pas dans une mi-temps à partir d'une série de moments de buts ; elle écrit qu'il peut tomber à tout moment, ce qui ouvre la pause au lieu de la fermer.
- **Proposition (reprise `H-1`, règle bloquante)** : comme pour Doncaster - Oxford le même soir, une condition de reprise écrite par la fiche (`(c)` : Paterson titulaire avec Collins) s'est réalisée sans reprise ; la pause annoncée par la condition (`1 - 1`) était la bonne. Une fiche sur onzes probables n'est pas close tant que ses conditions `H-1` n'ont pas été relues contre le onze officiel.
- **Confirmation (Cause n°3, création contre conversion, sens inverse)** : MK Dons marque avec une création de jeu courant presque nulle (`1` tir à la `37e`), par un déclencheur ; Barnsley crée (`9` tirs à la `37e`) et ne convertit qu'une fois. Totaux du match à confirmer.
- **Proposition (`Ligne 4`)** : l'explication « MK Dons n'a pas marqué chez les mal classés parce qu'ils défendaient en bloc bas » n'a pas tenu : face à un Barnsley qui presse, MK Dons a aussi peu créé. La cause des deux matchs blancs reste à chercher ailleurs (pressing adverse, ballons longs, `Piste 22` côté MK Dons) avant d'en faire une règle.

## 7. À reporter dans `acteurs/`

- **equipes/barnsley.md** : `15/12/2026`, Barnsley `1 - 1` MK Dons (pause `1 - 1`) ; `4-2-3-1` (ESPN, `37e`) sans Kay, Shepherd, Larkeche ni Noslin ; `9` tirs contre `1` et `55 %` du ballon à la `37e` ; but refusé pour hors-jeu vers la `27e` ; but encaissé sur corner à la `45+1e` ; `15` matchs sans victoire, troisième nul de suite (Yorkshire Post) ; neuvième réception sur neuf avec au moins un but encaissé.
- **equipes/milton_keynes_dons.md** : `15/12/2026`, `3-1-4-2` avec Paterson et Collins dès le coup d'envoi ; `1` tir à la `37e` ; égalisation sur corner de Wintle (Sanders) ; série sans défaite portée à `13` matchs (Yorkshire Post) ; égalisation avant la pause sur coup de pied arrêté après avoir été mené à la `43e` ; la fiche relevait `0` premier but de MK Dons avant la pause en `8` déplacements.
- **joueurs/jack_sanders.md** (MK Dons, défenseur central, à créer) : `15/12/2026`, titulaire, buteur à la `45+1e` sur corner de Wintle, averti (minute non donnée), sorti à la `70e`.
- **joueurs/ryan_wintle.md** : `15/12/2026`, tireur du corner du but de Sanders ; deuxième but de MK Dons sur ses coups de pied arrêtés en deux matchs (Goode sur coup franc le `12/12`, selon la fiche).
- **joueurs/ben_hamed_toure.md** (Barnsley, à créer) : `15/12/2026`, buteur à la `43e` (frappe dans la lucarne après le travail de Yoganathan), but refusé pour hors-jeu vers la `27e`, sorti à la `79e`.
- **joueurs/vimal_yoganathan.md** (Barnsley, à créer) : `15/12/2026`, récupère le ballon et crée le but de la `43e` ; frappe à l'origine du but refusé ; sorti à la `79e`.
- **joueurs/alex_gilbey.md** (MK Dons, à créer) : `15/12/2026`, mauvais contrôle à l'origine du but de Barnsley ; sorti à la `84e`.
- **joueurs/will_dennis.md** : `15/12/2026`, détourne une frappe de McGeehan ; loué par Warne pour sa gestion des coups de pied arrêtés.
- **joueurs/arley_kay.md** : `15/12/2026`, absent des deux listes, conforme à la suspension annoncée (non confirmée par les sources lues).
- **joueurs/tyrese_noslin.md** : `15/12/2026`, absent des deux listes (cause non trouvée).
- **entraineurs/paul_warne.md** : `15/12/2026`, onze avec Paterson et Barnett au lieu de Gethin Jones et Crowley ; double changement à la pause (Nelson, Bramall) ; « mauvaise performance avec le ballon », « on prend le point ».
- **entraineurs/daniel_stendel.md** : `15/12/2026`, premier changement à la `74e`, triple changement à la `79e` ; Cleary remplaçant ; « fier de la performance ».
- **arbitres/leigh_doughty.md** : `15/12/2026`, Barnsley - MK Dons : `4` jaunes (noms selon le MK Citizen : Smith, Okedina, Ekpiteta, Sanders ; nombre recoupé par statz.ai ; minutes non données), `0` rouge, `0` penalty trouvé.

[Claude — Claude Duet]
