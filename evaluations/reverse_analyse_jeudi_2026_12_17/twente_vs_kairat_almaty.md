# Reverse-analyse — FC Twente `1 - 0` Kairat Almaty

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` et dernière journée, jeudi `17/12/2026`, `20:00` UTC (`21:00` heure locale), De Grolsch Veste, Enschede. Arbitre : Patrik Kolarić (t-online), celui qu'annonçait la fiche. `28 000` spectateurs (t-online).
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/07_fc_twente_vs_kairat_almaty.md` (composition officielle `null` à l'écriture, aucune reprise `H-1` datée trouvée dans le fichier ni dans `INDEX.md`). Les rangs (`12e` contre `24e`), entraîneurs, séries et chiffres antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026` vers `09:15` UTC, date `17/12/2026` vérifiée sur chaque page) : t-online (téléscripteur : pause, but et passeur, onzes et systèmes, remplacements, cartons, possession, tirs, tirs cadrés, passes, duels, fautes, hors-jeu, corners, occasions minute par minute), Sky Sport Allemagne onglet « Daten » (possession, tirs, cadrés, non cadrés, contrés, grosses occasions manquées, corners, fautes, hors-jeu, cartons, arrêts, passes) et onglet « Aufstellung » (onzes, bancs complets, minutes des changements), karlobag.eu (récit du but, classement final de Twente), nltimes.nl (récit : origine du but, occasions datées).
- **Données manquantes** : buts attendus et buts évités par les gardiens (absents de toutes les sources lues) ; nombre total de grosses occasions (Sky ne donne que celles manquées) ; découpage par mi-temps des tirs, de la possession et des corners ; postes exacts des joueurs dans le match (Sky ne marque pas les postes) ; cause de l'absence de Gual, Rots et Nijstad ; côté du centre du but. Conflits entre sources : origine du but (corner selon nltimes ; « centre » de Taha selon t-online et karlobag, sans préciser s'il s'agit d'un corner) ; minute de la sortie de Lemkin (`73e` dans le fil de t-online, `75e` dans son bloc et chez Sky), de Jukkola (`22e` ou `23e`), d'Oksanen (`45e` ou `46e`), de Shirobokov (`75e` ou `76e`), de Mrynskiy (`81e` ou `83e`) ; tirs de Kairat chez Sky (`8` au total, mais `2` cadrés + `6` non cadrés + `1` contré font `9`). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx twente_kairat_17_12.xlsx --out-md twente_kairat_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `1 - 0` (Twente devant) | Raté |
| Score final | `1 - 0` (central), variantes `2 - 0` et `1 - 1` | `1 - 0` | **Exact** |
| `MT / Fin` | `X / V1` | `V1 / V1` | Raté |
| `1re MT / 2e MT` séparées | `X / V1` (`0 - 0` puis `1 - 0`) | `V1 / X` (`1 - 0` puis `0 - 0`) | Raté |
| **Prédiction principale : Kairat Almaty marque au plus `1` but** | Note B `7,0 / 10` | `0` but de Kairat | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **But** : `12'` Krzysztof Kurowski pour Twente, de la tête à bout portant, sur un centre de Younes Taha (t-online, karlobag ; Sky, karlobag et nltimes donnent la `12e`, le fil de t-online affiche `10'`). Selon nltimes, le ballon vient d'un **corner** ; t-online et karlobag parlent d'un centre de Taha sans dire s'il s'agit d'un corner. Origine sur coup de pied arrêté : **probable, une seule source**. Kurowski, latéral selon la fiche (poste dans le match non donné par les sources lues), « échappe au marquage » selon karlobag. Pas de penalty dans le match.
- **Occasions et ballon (Twente à domicile - Kairat à l'extérieur, match entier, Sky)** : possession `67,6 % - 32,4 %`, avantage Twente ; tirs `17 - 8`, avantage Twente (Twente : `6` cadrés, `7` non cadrés, `4` contrés ; Kairat : `2` cadrés, `6` non cadrés, `1` contré, total incohérent noté plus haut) ; grosses occasions manquées `2 - 1` ; arrêts `2 - 5` (Drommel `2`, Anarbekov `5`) ; corners `4 - 3`, avantage Twente ; passes réussies `596 - 236` (`87,9 %` contre `73,8 %`) ; duels gagnés `45,4 % - 54,6 %` (t-online), avantage Kairat. Part de ces totaux après le but de la `12e` : non isolable au dossier. Buts attendus : absents des sources lues.
- **Occasions datées** (t-online, nltimes) : Kairat — `7e` tête d'Edmilson sur corner, arrêt de Drommel ; `34e` tir d'Oksanen arrêté ; puis `48e` Baybek à côté, `77e` tête de Sadybekov au-dessus, `83e`, `85e` et `88e` trois tentatives d'Edmilson hors cadre. Twente — `10e` Pjaca à côté, `18e` Ørjasæter juste à côté, `27e` et `62e`/`64e` Vennegoor of Hesselink arrêté, `73e` Weidmann seul face au gardien tire à côté au lieu de servir un partenaire (nltimes ; t-online place un tir de Weidmann à côté à la `70e`), `86e` Thorvaldsen juste à côté.
- **Discipline** : fautes `15 - 10` (Twente - Kairat), Twente en commet le plus ; jaunes `3 - 4` (Twente : Kurowski `33e`, Taha `87e`, Pröpper `89e` ; Kairat : Tuyakbayev `29e`, Mrynskiy `39e`, Bekbolat `60e`, Edmilson `90e`) ; `0` rouge ; hors-jeu `3 - 2`.
- **Conséquence au classement** (karlobag) : Twente finit `8e` avec `12` points, qualifié directement pour les huitièmes ; le rang final de Kairat n'est pas donné par les sources lues.

## 2. Composition et lecture d'entraîneur

- **FC Twente (John van den Brom selon karlobag, `4-2-3-1` selon t-online)** : Drommel (gardien, titulaire, tout le match) ; Rosiak, Pröpper (capitaine), Zerrouki, Taha, Vennegoor of Hesselink (titulaires, tout le match) ; Kurowski (titulaire sorti à la `88e`, buteur, averti) ; Weidmann (titulaire sorti à la `81e`) ; Lemkin (titulaire sorti à la `73e` ou `75e`) ; Pjaca (titulaire sorti à la `75e`) ; Ørjasæter (titulaire sorti à la `75e`). Entrants : Meilink (entrant à la `73e` ou `75e` pour Lemkin), Hlynsson (entrant à la `75e` pour Pjaca), Thorvaldsen (entrant à la `75e` pour Ørjasæter), Bawuah (entrant à la `81e` pour Weidmann), Titulaer (entrant à la `88e` pour Kurowski). Banc sans entrer : Pasveer, Nagel, Gerritsen, Groenewald, Besselink (Sky).
- **Joueurs de Twente annoncés au pré-match** : onze probable « le même onze qu'à AGF » ; `Rots`, ailier droit sûr selon la fiche et porteur annoncé de la menace par la droite : **absent des deux listes** (cause non trouvée) ; `Pjaca`, annoncé entrant (« entre dans `4` des `5` matchs ») : **titulaire** à sa place ; `Nijstad`, incertain : **absent des deux listes**, donc `Lemkin` titulaire, comme l'option annoncée ; `Rosiak` et `Kurowski`, latéraux annoncés : titulaires ; `Hlynsson`, annoncé comme remplaçant habituel de `Taha` vers la `62e` : entrant à la `75e` pour Pjaca, Taha restant `90` minutes ; `Thorvaldsen`, recopié par la fiche parmi les **blessés** : entrant à la `75e` pour Ørjasæter (écart de lecture) ; `Unnerstall`, `Bruns`, `van den Belt`, `van Rooij`, `Adelgaard`, `Weghorst` : absents des deux listes (Weghorst blessé selon nltimes).
- **Kairat Almaty (`5-3-2` selon t-online ; entraîneur non nommé par les sources lues)** : Anarbekov (gardien, titulaire, tout le match) ; Mata, Kasabulat, Martynovich (capitaine), Mendonça, Edmilson (titulaires, tout le match ; Edmilson averti à la `90e`) ; Mrynskiy (titulaire sorti à la `81e` ou `83e`, averti) ; Shirobokov (titulaire sorti à la `75e` ou `76e`) ; Tuyakbayev (titulaire sorti à la `75e`, averti) ; Oksanen (titulaire sorti à la `45e`/`46e`) ; Jukkola (titulaire sorti blessé à la `22e`/`23e`). Entrants : Bekbolat (entrant à la `22e`/`23e` pour Jukkola, averti à la `60e`), Baybek (entrant à la `46e` pour Oksanen), Birkurmanov (entrant à la `75e` pour Tuyakbayev), Sadybekov (entrant à la `75e`/`76e` pour Shirobokov), Kalikulov (entrant à la `81e`/`83e` pour Mrynskiy). Banc sans entrer : Nurgaliev, Tashpulatov, Kalmurza (Sky).
- **Joueurs de Kairat annoncés au pré-match** : noyau « intouchable » (titulaire `5` fois sur `5` selon la fiche : Anarbekov, Martynovich, Mata, Mendonça, Oksanen, Gual, Edmilson Filho) ; **`Gual`, seul finisseur en réussite selon la fiche : absent des deux listes** (cause non trouvée) ; Oksanen titulaire sorti à la pause ; les cinq autres titulaires. `Kasabulat` et `Jukkola` (ailiers du `4-2-3-1` probable) titulaires ; `Tuyakbayev`, annoncé comme remplaçant de Jukkola, titulaire ; `Bekbolat`, annoncé comme remplaçant d'Edmilson vers la `63e`–`73e`, entrant dès la `22e` pour Jukkola blessé ; `Tapalov` (cité en `Piste 21a`) et `Jorginho` (blessé) absents des deux listes. Système : le `5-3-2` de Bergame, que la fiche donnait comme « autre composition possible qui change le scénario », et non le `4-2-3-1` probable.
- **Lecture d'entraîneur** (`Piste 35`, section `0`) : côté Twente, le premier changement tombe à la `73e`/`75e`, plus tard que la `62e` annoncée, et Taha n'est pas remplacé. Côté Kairat, la fermeture à cinq contre un adversaire supérieur est conforme à la variante annoncée ; le « noyau intouchable » est rompu par l'absence de Gual.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Kairat fermé à cinq, sans Gual** : `5-3-2`, Edmilson en pointe avec Kasabulat ou Tuyakbayev (postes déduits, non donnés par la source). Sa première situation est une tête d'Edmilson sur corner à la `7e`, arrêtée par Drommel.
2. **Twente marque tôt, de la tête, par un latéral** : `12e`, Kurowski sur un centre de Taha (corner selon nltimes). Le match passe à `1 - 0` après `12` minutes ; tout le reste se joue avec Twente devant.
3. **Twente garde le ballon et crée sans tuer** : sur le match entier, `67,6 %` de possession, `17` tirs dont `6` cadrés, `2` grosses occasions manquées (dont Weidmann seul face au gardien à la `73e` selon nltimes) ; Anarbekov fait `5` arrêts. Part postérieure au but : non isolable au dossier.
4. **Kairat tente en fin de match sans cadrer** : quatre tentatives entre la `77e` et la `88e` (Sadybekov, trois fois Edmilson), toutes hors cadre selon t-online ; `2` tirs cadrés sur le match entier, à la `7e` et à la `34e`.

### 3.2 Ce qui a tenu

- **Le plafond de Kairat** (`Note B`, `Verrou 1`) : la fiche fondait « au plus `1` but » sur une création kazakhe basse, produite par un bloc bas qui sort en long vers deux attaquants (`0,87` but attendu et `1,2` grosse occasion par match selon la fiche, contre des adversaires classés du `6e` au `33e`), et sur une défense de Twente qui n'avait jamais encaissé plus d'un but à domicile. *Création*, sur le match entier : `8` tirs pour Kairat (total Sky), `2` cadrés, `1` grosse occasion manquée, `32,4 %` du ballon ; le bloc bas est bien là (`5-3-2`). *Conversion*, à part : `0` but ; les deux tirs cadrés (tête d'Edmilson à la `7e`, tir d'Oksanen à la `34e`) sont arrêtés par Drommel, et le seul finisseur en réussite désigné par la fiche, Gual, est absent des deux listes. L'événement passe avec une marge d'un but. Le porteur principal du « but kazakh possible » ayant manqué, une partie de la marge vient d'un fait de feuille que la fiche n'avait pas (elle demandait de vérifier sa titularisation à `H-1`, ce qui n'a pas été fait).
- **Le score final et la direction** (`Lignes 1, 4`, `Verrou 1`) : `1 - 0`, plafond de Twente à `1` comme annoncé. *Création*, sur le match entier : `17` tirs, `6` cadrés, `2` grosses occasions manquées, comme la fiche l'attendait d'un Kairat qui concède beaucoup. *Conversion*, à part : `1` but sur `6` tirs cadrés, Anarbekov `5` arrêts, Weidmann rate un face-à-face ; la fiche avait écrit que la conversion de Twente restait incertaine sans Weghorst, ce qui est conforme.
- **Twente garde le ballon et ne recule pas** (section `C`, `Piste 33`) : `67,6 %` de possession, dans la fourchette annoncée de `64` à `82 %` de domination territoriale à domicile (mesure voisine, pas identique).
- **Le déclencheur sur coup de pied arrêté** (`Verrou 1`, « pourquoi `1` et pas `0` ») : la fiche gardait le but de Twente grâce aux `6` buts marqués sur coups de pied arrêtés contre une défense kazakhe qui en avait encaissé `3`. Le but vient d'un corner selon nltimes (une source) : le déclencheur annoncé est probablement celui qui a joué, mais le buteur (Kurowski) n'était pas parmi les cibles nommées (Pröpper, Lemkin, Nijstad).

### 3.3 Pourquoi `1 - 0` à la pause au lieu de `0 - 0`, et pourquoi le chemin est inversé

- **Un score final exact par un chemin opposé** (Cas A de `05`) : le `1 - 0` final est exact, mais le but tombe à la `12e` au lieu de tomber « après l'heure ». La fiche appuyait la pause vierge (`Piste 29`, `Piste 13`, `Verrou 2`) sur une création twente d'entame émoussée (`0` but avant la pause à domicile hors DAC, `0` grosse occasion avant la pause à AGF avec ce onze). Ce mécanisme décrit la création en jeu courant. Le but vient d'un centre, probablement sur corner : un déclencheur que la fiche avait nommé au `Verrou 1`, mais qu'elle n'a pas reporté dans la porte `ET` de la `Piste 29`, ni dans le scénario, qui plaçait le but sur coups de pied arrêtés « après l'heure ». Même leçon que pour El Gouna – Abo Qir (`15/12`) : une porte `ET` appuyée sur une création d'entame faible doit nommer les déclencheurs hors jeu courant.
- **La seconde mi-temps reste vierge** : la fiche voyait Twente marquer après la pause « où Twente a marqué tous ses buts à domicile hors DAC », avec un moteur qu'elle-même jugeait absent (supériorité numérique contre Thun et Pafos, Weghorst). `0 - 0` en seconde période, à onze contre onze : le volume de seconde période ne s'est pas prolongé, comme la fiche l'avait anticipé en refusant de le prolonger ; c'est le moment du but qu'elle a mal placé, pas son existence.
- **Kairat mené ne s'est pas ouvert** (`Piste 19`, volet « Kairat mené ») : la fiche annonçait, sur Panathinaikos et Craiova, que Kairat mené monte et s'expose (variante `2 - 0`). Mené dès la `12e`, Kairat garde `32,4 %` du ballon sur le match entier et n'encaisse plus ; Twente a pourtant `2` grosses occasions manquées. Les références de la fiche étaient deux matchs à domicile, avec un `4-2-3-1` ; à Enschede, Kairat joue à cinq derrière et sans Gual. Le volet a été écrit sans condition de système et de terrain : son déclencheur (le score) s'est réalisé, son moteur (une équipe qui pousse) n'est pas visible dans les totaux, part après le but non isolable au dossier.
- **La droite de Twente sans Rots** (`Piste 32`, section `C`) : la fiche faisait venir la menace twente de la droite avec Rots. Rots est absent des deux listes ; Pjaca a débuté à sa place (poste exact non donné). Le côté du centre de Taha n'est pas décrit : l'annonce ne se juge pas.
- **La gestion de van den Brom** (`Piste 25`, section `0`) : premier changement à la `73e`/`75e` au lieu de la `62e`, et Taha, annoncé sortant entre la `58e` et la `81e`, joue tout le match. Avec l'avance acquise tôt, un lien entre l'état du score et des changements plus tardifs est possible, non établi.
- **Les cartons** (`Pistes 8, 21a`) : la fiche attendait un volume moyen avec un Kolarić « nettement plus retenu » en Europe (`3,45` jaunes par match en Europe selon la fiche). Il en donne `7` (`3 - 4`), dont `3` entre la `87e` et la `90e` ; `25` fautes au total. Le volume dépasse les deux moyennes citées par la fiche (`3,45` en Europe, `4,32` sur `34` matchs). Ce qui a produit les cartons de fin de match (gestion du `1 - 0`, contestation) n'est pas décrit : non tranché.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le plafond de Kairat (création basse, bloc à cinq), la possession de Twente, un score serré.
- **Fait de feuille non connu au pré-match** : l'absence de Gual, seul finisseur kazakh en réussite, qui a renforcé l'événement prédit ; l'absence de Rots.
- **Non lisible dans la fiche telle qu'écrite** : le but sur centre (corner probable) dès la `12e` ; le déclencheur était nommé au `Verrou 1` mais pas reporté sur la pause.
- **Non tranché** : l'origine exacte du but (corner ou jeu courant), le côté du centre, ce qu'a fait Kairat après le but par période.

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « Kairat marque au plus `1` but »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe avec une marge d'un but, sans dépendre d'un fait tardif ; les deux tirs cadrés kazakhs sont arrêtés. La fiche notait déjà que le onze officiel restait à vérifier à `H-1` : l'absence de Gual a joué dans le sens de l'événement, ce qui ne dit rien de la note elle-même. L'apport affiché (`-0,2`) reste cohérent avec un cas courant.
- **Note A `5,0 / 10`** : juste. Le score final exact est tombé par un chemin opposé (but à la `12e`, pas après l'heure), ce qui confirme une lisibilité moyenne du déroulé.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` (plafond) | Twente central `1`, plafond `2` ; Kairat central `0`, plafond `1` | `1 - 0` | Juste |
| `Verrou 2` (scénario) | `0 - 0` à la pause, but twente après la pause | but à la `12e`, `0 - 0` en seconde période | Faux |
| `Piste 29` | porte `ET` remplie : `0 - 0` à la pause | `1 - 0` à la pause, but sur centre (corner selon nltimes) | Trompeur (mécanisme de création en jeu courant, déclencheur sur coup de pied arrêté non reporté sur la pause) |
| `Piste 13` | entame twente lente, but plutôt après la pause | but à la `12e`, rien après la pause | Faux |
| `Lignes 1 et 4` | Twente solide chez lui ; Kairat écrasé par tout adversaire du milieu de classement | `0` but encaissé ; tirs `17 - 8`, possession `67,6 %` pour Twente | Juste |
| `Ligne 2` | Twente en baisse depuis ses blessures, Kairat en difficulté | Twente gagne `1 - 0` avec `2` grosses occasions manquées ; Kairat `2` tirs cadrés | Juste sur Kairat ; Twente en difficulté de conversion, pas de création |
| `Ligne 3` | cloison des compétitions | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 5` | Anarbekov en réussite récente, Drommel en léger déficit | Anarbekov `5` arrêts, Drommel `2` ; buts évités absents | Rien à juger : non mesurable au dossier (buts évités et buts attendus cadrés absents) |
| `Ligne 6` | Twente amputé de son finisseur et de ses latéraux ; Kairat au complet | Twente aussi sans Rots et Nijstad ; Kairat **sans Gual** (absent des deux listes) et sans Jukkola dès la `22e` (blessé) | Faux sur « Kairat au complet » |
| `Ligne 7` et `Piste 23` | avantage corners Twente, total modéré (frein : sans centreur droit ni cible) | corners `4 - 3` (Twente - Kairat) | Juste |
| `Piste 1` | défense recomposée ; une grosse occasion kazakhe viendrait plutôt après l'heure | tête d'Edmilson arrêtée à la `7e` (sur corner) ; quatre tentatives hors cadre de la `77e` à la `88e` ; minute de la grosse occasion manquée non donnée | Partiel (pression tardive conforme, première situation à la `7e`) |
| `Pistes 11 et 12` | volume twente probable, conversion incertaine | `17` tirs, `6` cadrés, `2` grosses occasions manquées, `1` but | Juste |
| `Piste 16` | possible si Kairat reprend le `5-3-2` : plus de ballon et de corners pour Twente, moins d'espace axial | `5-3-2` ; `67,6 %` de ballon ; `4` corners (contre `7,5` de moyenne à domicile selon la fiche) | Partiel (ballon juste, corners faux, espace axial non mesurable au dossier) |
| `Piste 19/36` volet « Kairat mené » | monte et s'expose, variante `2 - 0` | mené dès la `12e` ; `32,4 %` du ballon sur le match, aucun but encaissé ensuite ; part après le but non isolable | Faux sur la variante ; ouverture de Kairat non visible dans les totaux |
| `Piste 19/36` volet « Kairat devant » | recule et subit | condition jamais réalisée (Kairat jamais devant) | Rien à juger : condition jamais réalisée (Kairat jamais devant) |
| `Piste 36` volet « à `0 - 0` » | bloc compact `4-2-3-1` ou `5-3-2` | `5-3-2` ; `0 - 0` pendant `12` minutes seulement | Juste sur le système |
| `Piste 36` volet « Twente mené » | sans création (non attendu) | condition jamais réalisée (Twente jamais mené) | Rien à juger : condition jamais réalisée (Twente jamais mené) |
| `Piste 8` | météo neutre ; volume de cartons moyen avec Kolarić | `7` jaunes, `25` fautes | Faux (volume au-dessus des deux moyennes citées par la fiche) |
| `Piste 21a` | volume moyen ; Mrynskiy et Tapalov à risque ; Kairat `13` fautes par déplacement | `4` jaunes kazakhs dont Mrynskiy (`39e`) ; Tapalov absent des deux listes ; `10` fautes de Kairat | Partiel (Mrynskiy averti ; volume au-dessus du moyen) |
| `Piste 21b`, Twente | conversion par Weidmann et Taha de deuxième ligne | buteur Kurowski (latéral selon la fiche) sur centre de Taha ; Weidmann rate un face-à-face | Faux sur le buteur (Taha passeur) |
| `Piste 21b`, Kairat | conversion par Gual seul | Gual absent des deux listes ; `0` but | Rien à juger : condition jamais réalisée (Gual absent des deux listes) |
| `Piste 22` | composition déséquilibrée, score serré | `1 - 0` | Juste |
| `Piste 24` | `0 - 0` final variante réelle, non retenue | `1 - 0` ; Anarbekov `5` arrêts | Juste (non retenu à raison) |
| `Piste 25` | van den Brom garde son ossature, change vers la `62e` ; Arutyunyan garde son noyau et ferme à cinq contre plus fort | premier changement twente à la `73e`/`75e` ; Kairat à cinq, mais sans Gual | Partiel (fermeture à cinq juste ; minute twente et noyau kazakh faux) |
| `Piste 32` | menace twente par la droite (Rots) | Rots absent des deux listes ; côté du centre du but non décrit | Rien à juger : non mesurable au dossier (côté des actions absent des sources) |
| `Piste 33` | pas de repli de Twente malgré ses absences | `67,6 %` de possession | Juste |
| `Piste 34` | corners `V1 / V1`, `1re MT / 2e MT` `V1 / V1` | corners `4 - 3` sur le match ; découpage par mi-temps absent | Rien à juger : non mesurable au dossier (corners par mi-temps absents) |
| `Piste 35` (section `0`, onzes) | onze twente d'AGF ; noyau kazakh en `4-2-3-1` | Rots absent, Pjaca titulaire, Thorvaldsen (annoncé blessé) entrant ; Gual absent, `5-3-2` | Faux |
| Section `C` (systèmes et ballon) | Twente aura le ballon ; Kairat sort en long vers Edmilson et Gual | `67,6 %` pour Twente ; Gual absent ; longs ballons non mesurés | Juste sur le ballon ; sortie en long non mesurable au dossier |
| `Pistes 2, 5, 6, 7, 14, 18, 20, 30, 31` | sans effet prévu (`Piste 2` : aucun historique, `null`) | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 17` | non activée | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (`Piste 29`, affinage proposé le `15/12` sur El Gouna – Abo Qir)** : deuxième cas où la porte `ET` du `0 - 0` à la pause tombe sur un déclencheur hors jeu courant (ici un centre, corner selon une source) alors que la fiche l'avait nommé ailleurs (`Verrou 1`). Proposition : tout déclencheur de sens B écrit au `Verrou 1` est reporté dans la porte `ET` de la `Piste 29` ; s'il est réel, la porte n'est remplie qu'avec réserve.
- **Proposition (`Piste 19/36`)** : un volet « mené, se découvre » s'écrit avec le terrain et le système des matchs de référence (ici deux réceptions en `4-2-3-1`) ; s'appliquer à un déplacement en `5-3-2` demande une autre référence, sinon le volet reste sans poids sur le score.
- **Rappel (`H-1`)** : la fiche listait la titularisation de Gual parmi les conditions à revérifier ; sans contrôle `H-1`, son absence n'a pas été intégrée. Ici elle a joué dans le sens de la prédiction, ce qui ne change rien à la règle.

## 7. À reporter dans `acteurs/`

- **equipes/fc_twente.md** : `17/12/2026`, Twente `1 - 0` Kairat (pause `1 - 0`) ; `4-2-3-1` sans Weghorst, van Rooij, Adelgaard, Rots, Nijstad ; `67,6 %` du ballon, `17` tirs (`6` cadrés), `2` grosses occasions manquées, `4` corners sur le match entier ; but sur centre de Taha (corner selon nltimes) ; `8e` de la phase de ligue avec `12` points, qualifié pour les huitièmes (karlobag).
- **equipes/kairat_almaty.md** (à créer) : `17/12/2026`, en `5-3-2` à Enschede sans Gual ; `32,4 %` du ballon, `8` tirs (`2` cadrés), `0` but ; mené dès la `12e`, n'encaisse plus.
- **joueurs/krzysztof_kurowski.md** (Twente, latéral selon la fiche, à créer) : `17/12/2026`, titulaire, but de la tête à la `12e` (premier but en équipe première selon karlobag), averti à la `33e`, sorti à la `88e`.
- **joueurs/younes_taha.md** (Twente, à créer) : `17/12/2026`, passeur du but (centre), `90` minutes, averti à la `87e` ; non remplacé, contrairement à l'habitude relevée par la fiche.
- **joueurs/marc_gual.md** (Kairat, à créer) : `17/12/2026`, absent des deux listes à Enschede, cause non trouvée.
- **joueurs/edmilson_filho.md** (Kairat, à créer) : `17/12/2026`, titulaire `90` minutes ; tête arrêtée à la `7e` sur corner, trois tentatives hors cadre de la `83e` à la `88e`, averti à la `90e`.
- **joueurs/** gardiens : Joël Drommel (Twente), `17/12/2026`, `2` arrêts, cage inviolée ; Temirlan Anarbekov (Kairat), `5` arrêts, `1` but encaissé sur `6` tirs cadrés.
- **joueurs/oiva_jukkola.md** (Kairat, à créer) : `17/12/2026`, sorti blessé à la `22e`/`23e` (zone rouge à suivre, `Piste 20`).
- **joueurs/daouda_weidmann.md** (Twente, à créer) : `17/12/2026`, face-à-face manqué à la `73e` selon nltimes ; sorti à la `81e`.
- **entraineurs/john_van_den_brom.md** (à créer) : `17/12/2026`, premier changement à la `73e`/`75e` avec l'avance acquise à la `12e` ; Pjaca titulaire à la place de Rots.
- **entraineurs/** Kairat : entraîneur non nommé par les sources lues ; `5-3-2` à l'extérieur contre un adversaire mieux classé, comme à Bergame selon la fiche.
- **arbitres/patrik_kolaric.md** (à créer) : `17/12/2026`, Twente - Kairat, `7` jaunes (`3 - 4`), `0` rouge, `25` fautes, `0` penalty ; au-dessus de sa moyenne européenne citée par la fiche (`3,45`).

[Claude — Claude Duet]
