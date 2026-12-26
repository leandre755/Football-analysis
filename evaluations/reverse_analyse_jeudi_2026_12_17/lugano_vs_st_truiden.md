# Reverse-analyse — Lugano `2 - 0` St.Truiden

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` et dernière journée, jeudi `17/12/2026`, `20:00` UTC (`21:00` à Lugano), AIL Arena. Arbitre : Vasilis Fotias (t-online, blue News), celui qu'annonçait la fiche. `5 932` spectateurs (t-online, blue News).
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/04_lugano_vs_st_truiden.md` (composition officielle `null` à l'écriture, aucune reprise `H-1` datée trouvée dans le fichier ni dans `INDEX.md`). Les rangs (`7e` contre `2e`), entraîneurs, séries et chiffres antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026` vers `09:45` UTC, date `17/12/2026` vérifiée sur chaque page) : t-online (téléscripteur : pause, buts, passeur, but contre son camp, onzes et systèmes, remplacements, cartons, possession, tirs, cadrés, passes, duels, fautes, hors-jeu, corners, occasions minute par minute), Sky Sport Allemagne onglet « Daten » (possession, tirs, cadrés, non cadrés, contrés, grosses occasions manquées, corners, fautes, hors-jeu, cartons, arrêts, passes) et onglet « Aufstellung » (onzes, bancs complets, minutes), blue News (récit des deux buts, physionomie, blessés de Lugano, qualification de Lugano).
- **Données manquantes** : buts attendus (absents de toutes les sources lues) ; nombre total de grosses occasions (Sky ne donne que celles manquées) ; découpage par mi-temps des tirs, de la possession et des corners ; postes exacts des joueurs (la disposition de t-online est peu fiable : Karimov, auteur du centre du deuxième but, y figure dans la défense à trois et Zanotti en attaque ; la feuille de St.Truiden y est incohérente) ; côté des actions des deux buts ; classement final des deux équipes. Conflits entre sources : entrée de Cimignani (`45e` chez t-online, `46e` chez Sky), entrée d'Alioski (`59e` ou `60e`), jaune de Bislimi (`73e` ou `74e`), jaune de von Ballmoos (`90+2e` ou `90+3e`). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx lugano_st_truiden_17_12.xlsx --out-md lugano_st_truiden_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Lugano devant) | `2 - 0` | Raté (issue juste) |
| Score final | `1 - 1` (central), variante `1 - 2` | `2 - 0` | Raté |
| `MT / Fin` | `V1 / X` | `V1 / V1` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V2` (`1 - 0` puis `0 - 1`) | `V1 / X` (`2 - 0` puis `0 - 0`) | Raté |
| **Prédiction principale : St.Truiden marque au moins un but** | Note B `7,0 / 10` | `0` but de St.Truiden | **ÉCHEC** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `23'` Antonios Papadopoulos pour Lugano, frappe du droit de loin, déviée (blue News) dans le petit filet bas gauche, passe de Joel Bichsel (`1 - 0`) ; `28'` but contre son camp de Leo Kokubo, gardien de St.Truiden : selon blue News, il tente d'intercepter un centre de Bekhruz Karimov sous une forte pluie et le ballon lui glisse derrière la ligne (`2 - 0`). Pas de penalty. Côté des deux actions : non décrit.
- **Occasions et ballon (Lugano à domicile - St.Truiden à l'extérieur, match entier, Sky)** : possession `45 % - 55 %`, avantage St.Truiden ; tirs `17 - 13`, avantage Lugano (Lugano : `6` cadrés, `6` non cadrés, `5` contrés ; St.Truiden : `4` cadrés, `7` non cadrés, `2` contrés) ; grosses occasions manquées `3 - 1` ; arrêts `4 - 5` (von Ballmoos `4`, Kokubo `5`) ; corners `8 - 4`, avantage Lugano ; passes `419 - 520` (`84 %` contre `87,7 %`) ; duels gagnés `49,4 % - 50,6 %` (t-online). Part de ces totaux après le `2 - 0` de la `28e` : non isolable au dossier.
- **Occasions datées de St.Truiden** (t-online) : `2e` frappe de loin de Sebaoui arrêtée ; `62e` frappe de loin de Sebaoui arrêtée ; `67e` frappe de loin de Mbuku juste à côté ; `76e` frappe de loin de Merlen arrêtée. Aucune tentative de Baždar dans les occasions relevées. Selon blue News, St.Truiden était le meilleur avant le premier but, puis Lugano a pris le contrôle et manqué plusieurs occasions de creuser l'écart.
- **Discipline** : fautes `11 - 15` (Lugano - St.Truiden), St.Truiden en commet le plus ; jaunes `6 - 3` (Lugano : Zanotti `51e`, Bislimi `73e`/`74e`, Mai `75e`, Martim Marques `81e`, Steffen `82e` pour simulation, von Ballmoos `90+2e`/`90+3e` ; St.Truiden : Vanwesemael `50e`, Ishiwatari `80e`, Pupe `90+3e`) ; `0` rouge ; hors-jeu `4 - 0`.
- **Conséquence au classement** (blue News) : Lugano termine dans le top `8` et se qualifie directement pour les huitièmes ; rangs finaux non donnés par les sources lues.

## 2. Composition et lecture d'entraîneur

- **Lugano (Mattia Croci-Torti, `3-5-2` selon t-online)**, ordre de Sky, postes non fiables à la source : von Ballmoos (gardien, titulaire, tout le match, averti) ; Bichsel (titulaire, tout le match, passeur) ; Mai (titulaire, tout le match, averti) ; Papadopoulos (titulaire, tout le match, buteur) ; Bislimi (titulaire, tout le match, averti) ; Zanotti (titulaire, tout le match, averti) ; Karimov (titulaire sorti à la `45e`/`46e`, auteur du centre du deuxième but selon blue News) ; Dos Santos (titulaire sorti à la `59e`/`60e`) ; Moncada (titulaire sorti à la `75e`) ; Martim Marques (titulaire sorti à la `89e`, averti) ; Steffen (capitaine, titulaire sorti à la `89e`, averti). Entrants : Cimignani (entrant à la `45e`/`46e` pour Karimov), Alioski (entrant à la `59e`/`60e` pour Dos Santos), Ajeti (entrant à la `75e` pour Moncada), Kendouci (entrant à la `89e` pour Martim Marques), Kelvin (entrant à la `89e` pour Steffen). Banc sans entrer : Beckham Castro, Pihlström, Gebhardt, Raffa, Mina.
- **Joueurs de Lugano annoncés au pré-match** : `von Ballmoos`, gardien probable (Gebhardt dans le dernier onze connu) : **titulaire** ; `Gebhardt` : banc sans entrer ; défense à trois « probable » en Europe : **réalisée** (`3-5-2` selon t-online) ; `Bichsel`, l'une des trois options pour le troisième central : **titulaire** et passeur décisif ; `Mai`, `Papadopoulos`, `Bislimi`, `Zanotti`, `Dos Santos`, `Moncada`, `Karimov`, `Steffen`, `Martim Marques` : titulaires ; `Cimignani`, piston probable : **entrant à la `45e`/`46e`** ; `Ajeti`, titulaire « inconnu » : **entrant à la `75e`** ; `Kelvin` : entrant à la `89e` ; `Grgic`, statut « non tranché » : **blessé** selon blue News, absent des deux listes ; `Behrens`, `Delcroix` (blessés) : absents des deux listes ; `Cassano` : absent des deux listes.
- **St.Truiden (Jonas De Roeck, `4-2-3-1` selon t-online)**, ordre de Sky : Kokubo (gardien, titulaire, tout le match, but contre son camp) ; Hata, Takai, Musliu (capitaine), Sebaoui (titulaires, tout le match) ; Ishiwatari (titulaire, tout le match, averti à la `80e`) ; Vanwesemael (titulaire sorti à la `59e`, averti à la `50e`) ; Muja (titulaire sorti à la `59e`) ; Baždar (titulaire sorti à la `59e`) ; Shinkawa (titulaire sorti à la `72e`) ; Merlen (titulaire sorti à la `88e`). Entrants (paires de t-online) : Matsuzawa (entrant à la `59e` pour Baždar), Mbuku (entrant à la `59e` pour Muja), Pupe (entrant à la `59e` pour Vanwesemael, averti), Araki (entrant à la `72e` pour Shinkawa), Vandegaer (entrant à la `88e` pour Merlen). Banc sans entrer : Taniguchi, Sissako, Lendfers, Janssens, Benachour, Ngoy.
- **Joueurs de St.Truiden annoncés au pré-match** (dernier onze connu : Kokubo ; Vanwesemael, Taniguchi, Musliu, Pupe ; Merlen, Sissako ; Mbuku, Shinkawa, Sebaoui ; Baždar) : `Baždar`, `Sebaoui`, `Vanwesemael`, titulaires exigés par la condition `H-1` de la Note B : **titulaires tous les trois** (la condition est remplie) ; Baždar et Vanwesemael sortent ensemble à la `59e` ; `Ishiwatari`, « inconnu » : **titulaire** ; `Taniguchi` et `Sissako` : banc sans entrer ; `Pupe`, latéral gauche du dernier onze et « lanceur invisible » (`Piste 30`) : **entrant à la `59e`** ; `Mbuku` : **entrant à la `59e`** ; `Hata`, `Takai`, `Muja` (banc du dernier onze) : titulaires ; `Soèllé Soèllé` (blessé) : absent des deux listes ; `Lendfers` : banc sans entrer.
- **Lecture d'entraîneur** (`Piste 35`, `Piste 25`) : Croci-Torti, annoncé comme changeant « vers la `62e` et presque jamais à la pause », fait son premier changement à la pause (Cimignani pour Karimov). De Roeck change pour la première fois à la `59e`, dans la fourchette annoncée (`59e`–`79e`), en triple, mené `2 - 0`, en retirant son finisseur Baždar.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **St.Truiden mieux en entame** (blue News) : frappe de Sebaoui arrêtée dès la `2e` ; selon blue News, St.Truiden domine et pousse jusqu'au premier but.
2. **Deux buts luganais en cinq minutes** : `23e`, frappe lointaine de Papadopoulos, déviée ; `28e`, Kokubo dévie dans son but un centre de Karimov sous la pluie. `2 - 0` à la `28e`, score de la pause.
3. **St.Truiden tient le ballon sans percer** : `55 %` de possession sur le match entier, `13` tirs dont `4` cadrés, `1` grosse occasion manquée ; ses tirs relevés après la pause sont des frappes de loin (Sebaoui `62e`, Mbuku `67e`, Merlen `76e`). Part de la possession postérieure au `2 - 0` : non isolable au dossier.
4. **De Roeck change trois joueurs à la `59e`**, dont Baždar et Vanwesemael ; aucun entrant ne marque. Lugano manque plusieurs occasions de creuser l'écart (blue News ; `3` grosses occasions manquées selon Sky).

### 3.2 Ce qui a tenu

- **Lugano devant à la pause** (`Verrou 2`, `Ligne 1`, `Piste 29`, partie Lugano) : la fiche plaçait Lugano devant à la pause grâce à son entame haute (`5 : 0` en `1'-30'` à domicile selon la fiche, contre des adversaires plus faibles). Les deux buts tombent à la `23e` et à la `28e`, dans cette tranche. Le mécanisme d'entame dominante n'est pas confirmé : blue News écrit que St.Truiden était le meilleur avant le premier but, et les deux buts viennent d'une frappe déviée et d'une erreur du gardien. La direction tient, le comment écrit (domination d'entame) non.
- **L'alerte sur Kokubo** (`Ligne 5`) : la fiche jugeait que la cage presque inviolée de St.Truiden reposait sur un gardien en surplus de `+3,30` buts évités et non sur un verrou structurel. St.Truiden encaisse `2` buts, dont un contre son camp de Kokubo ; c'est la première fois qu'il encaisse dehors dans la compétition selon la fiche.
- **Une grosse occasion concédée par Lugano** (`Piste 1`) : `1` grosse occasion manquée par St.Truiden sur le match entier (Sky), conforme au seuil annoncé (« au moins une »).
- **L'avantage aux corners de Lugano** (`Ligne 7`, `Piste 23`) : `8 - 4` (Lugano - St.Truiden).
- **La gestion de De Roeck** (`Piste 25`) : premier changement à la `59e`, pas à la pause, et ses entrants ne marquent pas, comme sur ses `5` matchs relevés par la fiche.

### 3.3 Pourquoi `0` but de St.Truiden, et pourquoi `2 - 0` au lieu de `1 - 1`

- **La cause principale de la Note B ne s'est pas allumée** : la fiche fondait « St.Truiden marque » (`+0,4`) sur une défense luganaise qui concède « parce que ses pistons montent et que la seconde période la laisse ouverte » (`2,36`, `2,84`, `1,14` buts attendus concédés après le repos à Getafe, Jablonec et København selon la fiche), espaces que St.Truiden attaque en transition. Ce mécanisme suppose un Lugano qui pousse. Lugano mène `2 - 0` dès la `28e` : il n'a plus à pousser, et St.Truiden a le ballon (`55 %` sur le match entier). Une équipe de transition, menée, qui doit attaquer un bloc installé : c'est le scénario que la fiche n'avait pas écrit (volet « St.Truiden mené » noté « jamais réalisé » à la `Piste 19`, sans annonce). La fiche avait pourtant elle-même placé Lugano devant à la pause ; elle n'a pas déduit ce que ce score faisait aux espaces de St.Truiden.
- **Création et conversion de St.Truiden** : *création*, sur le match entier, `13` tirs, `4` cadrés, `1` grosse occasion manquée ; les tirs relevés par t-online sont surtout des frappes de loin (`2e`, `62e`, `67e`, `76e`), ce qui correspond à des attaques placées contre un bloc, pas à des transitions (déduit des descriptions ; buts attendus absents). *Conversion*, à part : `0` but ; von Ballmoos, jugé neutre par la fiche (`-0,05`), arrête les `4` tirs cadrés. Le finisseur désigné, Baždar (`Piste 21b`), n'a aucune tentative dans les occasions relevées et sort à la `59e`.
- **Le chemin du premier but n'était pas celui de la fiche** : la fiche voyait la meilleure aile luganaise (gauche) buter sur le côté le plus fermé de St.Truiden et refusait `2` buts pour Lugano en écrivant que « le gardien adverse n'a encaissé qu'`1` but en `5` matchs ». Le premier but est une frappe lointaine d'un défenseur, déviée ; le second, un centre de Karimov mal capté par Kokubo sous la pluie. Deux déclencheurs hors du jeu d'aile écrit : la frappe déviée tient du hasard ; l'erreur sur centre se rattache à deux données de la fiche qui n'avaient pas été reliées (voir les deux puces suivantes).
- **La pluie classée sans effet** (`Piste 8`) : la fiche relevait une pluie de `1,4` mm par heure sur pelouse mouillée et concluait « sans effet prévu sur la prédiction ». Selon blue News, le deuxième but naît d'un centre que Kokubo laisse glisser « sous une forte pluie ». Le lien est écrit par une seule source ; il reste possible, non établi.
- **Kokubo et les centres** (`Piste 31`) : la fiche notait que Kokubo « stoppe `0` à `20 %` des centres » et classait la piste sans effet parce qu'« aucune équipe ne vit des centres ». Le `2 - 0` vient d'un centre sur Kokubo. La donnée existait ; la conclusion « sans effet » ne l'a pas exploitée.
- **La seconde période luganaise n'a pas cédé** (`Piste 13`) : `0 - 0` après la pause. Les références de la fiche mêlaient des états de score différents (devant `3 - 1` à la pause à Getafe, `0 - 0` à Jablonec, `1 - 1` à København) ; seule Getafe montrait un Lugano devant qui concède après la pause. Le mécanisme (pistons usés après l'heure) n'est pas vérifiable sans découpage ; Croci-Torti a d'ailleurs changé un piston dès la pause (Karimov remplacé par Cimignani).
- **St.Truiden n'a pas laissé le ballon** (section `C`) : la fiche le voyait céder le ballon dans un bloc médian-bas ; il finit avec `55 %` du ballon. Part due au score : non isolable au dossier ; avant le premier but, blue News le décrit comme le meilleur.
- **Croci-Torti à la pause** (`Piste 25`) : premier changement à la `45e`/`46e`, contre l'habitude « presque jamais à la pause » relevée par la fiche (une seule fois, à Kauno). Ce qui l'a motivé n'est pas décrit : non tranché.
- **Les cartons** (`Pistes 8, 21a`) : arbitre annoncé « peu sévère » (`4,78` jaunes par match dans son championnat selon la fiche) ; `9` jaunes (`6 - 3`), au-dessus de cette moyenne. Parmi les joueurs nommés à la `Piste 21a`, Vanwesemael, Ishiwatari et Mai sont avertis, Sebaoui et Cimignani non.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Lugano devant à la pause ; la fragilité de la série de Kokubo ; l'avantage aux corners de Lugano.
- **Lisible mais non relié dans la fiche** : ce qu'un Lugano devant fait aux transitions de St.Truiden (la fiche écrivait elle-même ce score) ; la faiblesse de Kokubo sur les centres, classée sans effet.
- **Hasard** : la déviation de la frappe de Papadopoulos ; la pluie au moment du centre de Karimov (une source).
- **Non tranché** : le côté des actions, la qualité réelle des tirs de St.Truiden (buts attendus absents), le motif du changement de Croci-Torti à la pause et du triple changement de De Roeck.

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « St.Truiden marque au moins un but »** : l'échec reste compatible avec une note de `7,0`, qui laisse environ `3` échecs sur `10` ; un seul match ne recalibre pas une note (`05` §1.5). La cause positive à `+0,4` dépendait d'un état de score (Lugano qui pousse) que la fiche n'avait pas posé comme condition, alors que son propre scénario mettait Lugano devant à la pause : avec ce score écrit, la cause aurait dû être conditionnée (« si Lugano mène tôt, les transitions disparaissent ») et ne pas peser plein. L'apport affiché (`0`) restait la lecture honnête.
- **Note A `4,5 / 10`** : juste. L'issue de la pause est tombée, aucun score écrit n'est sorti ; lisibilité faible confirmée.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Lugano | plancher `0`, central `1`, plafond `2` | `2` buts, dont un contre son camp | Juste sur le plafond ; central dépassé |
| `Verrou 1`, St.Truiden | plancher `0`, central `1`, plafond `2` | `0` but | Faux (central) |
| `Verrou 2` (scénario) | `1 - 0` à la pause, `1 - 1` final, but de St.Truiden en transition après la pause | `2 - 0` à la pause, `0 - 0` en seconde période | Faux (issue de la pause juste) |
| `Piste 29` | entame luganaise dominante ; verrou de St.Truiden tenu par son gardien | buts à la `23e` et à la `28e` (frappe déviée, contre son camp de Kokubo) ; St.Truiden meilleur avant le premier but (blue News) | Partiel (buts dans la tranche annoncée ; domination d'entame contredite, verrou du gardien faux) |
| `Ligne 1` | signal modéré pour Lugano à domicile ; `0 - 0` à la pause refusé | Lugano gagne `2 - 0`, devant à la pause | Juste |
| `Ligne 2` | signal St.Truiden ; création luganaise en baisse | St.Truiden battu ; Lugano `17` tirs, `6` cadrés, `3` grosses occasions manquées | Faux |
| `Ligne 3` | cloison des compétitions | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | séries bâties contre plus faible, aucune ne se prolonge telle quelle | série de Lugano à domicile prolongée (`6e` victoire) ; cage extérieure de St.Truiden ouverte (`2` buts) | Partiel (juste sur St.Truiden, faux sur Lugano) |
| `Ligne 5` | alerte : cage de St.Truiden portée par Kokubo ; von Ballmoos neutre | `2` buts encaissés dont un contre son camp de Kokubo ; von Ballmoos `4` arrêts, cage inviolée | Juste sur Kokubo |
| `Ligne 6` | producteurs luganais présents ; Grgic et Ishiwatari inconnus | Moncada, Dos Santos, Bislimi titulaires, Ajeti et Cimignani entrants ; Grgic blessé ; Ishiwatari titulaire | Juste sur les producteurs ; inconnues levées sans effet |
| `Ligne 7` et `Piste 23` | avantage corners Lugano | corners `8 - 4` | Juste |
| `Piste 1` | Lugano concède au moins une grosse occasion | `1` grosse occasion manquée par St.Truiden | Juste |
| `Pistes 11 et 12` | Lugano crée moins contre un bloc qui recule | `17` tirs, `6` cadrés, `3` grosses occasions manquées ; St.Truiden `55 %` du ballon | Faux |
| `Piste 13`, Lugano | concède surtout après le repos (pistons usés) | `0` but encaissé après la pause, Lugano devant `2 - 0` | Faux |
| `Piste 13`, St.Truiden | garde son avance quand il mène | condition jamais réalisée (St.Truiden jamais devant) | Rien à juger : condition jamais réalisée (St.Truiden jamais devant) |
| `Piste 19/36` volet « St.Truiden mène » | recule et gère | condition jamais réalisée (St.Truiden jamais devant) | Rien à juger : condition jamais réalisée (St.Truiden jamais devant) |
| `Piste 19/36` volet « Lugano mené » | trop peu de matchs pour conclure | condition jamais réalisée (Lugano jamais mené) | Rien à juger : condition jamais réalisée (Lugano jamais mené) |
| `Piste 19/36` volet « St.Truiden mené » | jamais réalisé, sans annonce | réalisé dès la `23e` ; `55 %` du ballon, frappes de loin, `0` but | Faux par omission (condition réalisée sans annonce) |
| `Piste 36` volet « Lugano à égalité après l'heure » | laisse plus d'espace dans son dos | condition jamais réalisée (Lugano devant dès la `23e`) | Rien à juger : condition jamais réalisée (Lugano devant dès la `23e`) |
| `Piste 8` | pluie sans gêne, arbitre peu sévère, sans effet prévu | deuxième but sur un centre mal capté sous une forte pluie (blue News) ; `9` jaunes | Faux (pluie liée au deuxième but selon une source ; cartons au-dessus de la moyenne citée) |
| `Piste 21a` | Ishiwatari, Sebaoui, Vanwesemael, Mai, Cimignani exposés ; sans effet prévu | Vanwesemael, Ishiwatari, Mai avertis ; Sebaoui, Cimignani non | Partiel ; sans effet sur la prédiction |
| `Piste 21b`, St.Truiden | le but passe par Baždar | Baždar sans tentative relevée, sorti à la `59e` ; `0` but | Faux |
| `Piste 21b`, Lugano | finisseurs Moncada, Cimignani, Ajeti | buteur Papadopoulos (frappe déviée) et contre son camp | Faux |
| `Piste 22` | si Lugano joue à quatre, ses pistons disparaissent | `3-5-2` selon t-online | Rien à juger : condition jamais réalisée (Lugano à trois derrière) |
| `Piste 25` | Croci-Torti vers la `62e`, presque jamais à la pause ; De Roeck entre la `59e` et la `79e`, jamais à la pause, entrants sans but | Croci-Torti à la pause ; De Roeck à la `59e`, entrants sans but | Partiel (De Roeck juste, Croci-Torti faux) |
| `Piste 30` | lanceurs Bislimi, Vanwesemael, Pupe présents | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 31` | Kokubo capte peu de centres ; sans effet (aucune équipe ne vit des centres) | `2 - 0` sur un centre de Karimov dévié par Kokubo dans son but | Trompeur (donnée juste, classée sans effet) |
| `Piste 32` | menace la plus franche par la droite de St.Truiden (Vanwesemael, Sebaoui) | Vanwesemael sorti à la `59e` ; côtés des actions non décrits | Rien à juger : non mesurable au dossier (côtés des actions absents) |
| `Piste 34` | corners `V1 / V1` (`MT / Fin`) et `V1 / V1` (`1re / 2e MT`) | `8 - 4` sur le match ; découpage absent | Rien à juger : non mesurable au dossier (corners par mi-temps absents) |
| `Piste 35` (section `0`) | von Ballmoos, défense à trois, Dos Santos et Moncada devant ; St.Truiden avec Baždar, Mbuku, Shinkawa, sans changement de plan | von Ballmoos, `3-5-2`, Dos Santos et Moncada titulaires ; Mbuku entrant à la `59e`, Ishiwatari titulaire | Juste pour Lugano ; partiel pour St.Truiden |
| Section `C` | St.Truiden laisse le ballon dans un bloc médian-bas et sort vite | `55 %` du ballon pour St.Truiden ; tirs surtout de loin | Faux (sur le match entier ; part due au score non isolable) |
| `Piste 18` | dribbles subis absents du pack | — | Rien à juger : non mesurable au dossier (dribbles subis absents) |
| `Pistes 7, 9, 10, 16, 17, 24, 33` | non activées | — | Rien à juger : non activée au pré-match |
| `Pistes 2, 5, 6, 14, 20` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (Note B, cause dépendante du score)** : une cause qui repose sur une équipe qui pousse (espaces dans le dos des pistons, transitions adverses) doit s'écrire avec l'état de score qui l'allume ; si le scénario de la fiche place cette équipe devant tôt, la cause est conditionnée et pèse au plus à moitié.
- **Proposition (`Piste 19/36`, volet manquant)** : même leçon que pour El Gouna – Abo Qir (`15/12`) et Twente – Kairat (`17/12`) : un volet noté « jamais réalisé » doit annoncer ce qui se passerait s'il se réalisait, surtout quand le scénario central le rend probable (ici St.Truiden mené à la pause).
- **Proposition (`Pistes 8 et 31`, à croiser)** : pluie annoncée et gardien qui capte peu de centres se lisent ensemble ; quand les deux sont présents, la piste n'est pas classée « sans effet » d'office.

## 7. À reporter dans `acteurs/`

- **equipes/fc_lugano.md** (à créer) : `17/12/2026`, Lugano `2 - 0` St.Truiden (pause `2 - 0`) ; `3-5-2` avec von Ballmoos ; `6e` victoire en `6` réceptions européennes ; `45 %` du ballon, `17` tirs (`6` cadrés), `8` corners sur le match entier ; qualifié pour les huitièmes (blue News).
- **equipes/st_truiden.md** (à créer) : `17/12/2026`, premiers buts encaissés à l'extérieur dans la compétition selon la fiche ; menés dès la `23e`, `55 %` du ballon, `13` tirs (`4` cadrés), surtout de loin ; `0` but ; `4-2-3-1`.
- **joueurs/leo_kokubo.md** : `17/12/2026`, but contre son camp à la `28e` en voulant intercepter un centre de Karimov sous la pluie (blue News) ; `5` arrêts ; fin de la série relevée par la fiche (`1` but encaissé en `5` matchs).
- **joueurs/samed_bazdar.md** : `17/12/2026`, titulaire sorti à la `59e`, aucune tentative relevée par t-online.
- **joueurs/dereck_moncada.md** : `17/12/2026`, titulaire sorti à la `75e` ; frappe à côté après un contre à la `44e`.
- **joueurs/antonios_papadopoulos.md** (Lugano, à créer) : `17/12/2026`, but de loin (frappe déviée) à la `23e`, tout le match.
- **joueurs/joel_bichsel.md** (Lugano, à créer) : `17/12/2026`, titulaire, passeur du premier but ; poste dans le match non donné par les sources.
- **joueurs/david_von_ballmoos.md** (Lugano, à créer) : `17/12/2026`, titulaire en Europe comme sur les `11` matchs relevés par la fiche ; `4` arrêts, cage inviolée, averti en fin de match.
- **joueurs/bekhruz_karimov.md** (Lugano, à créer) : `17/12/2026`, auteur du centre du `2 - 0`, remplacé à la pause.
- **entraineurs/mattia_croci_torti.md** (à créer) : `17/12/2026`, `3-5-2` en Europe ; premier changement à la pause (Cimignani pour Karimov), en menant `2 - 0`.
- **entraineurs/jonas_de_roeck.md** (à créer) : `17/12/2026`, triple changement à la `59e` en étant mené `2 - 0` (Baždar, Muja, Vanwesemael sortis) ; entrants sans but.
- **arbitres/vasilis_fotias.md** (à créer) : `17/12/2026`, Lugano - St.Truiden, `9` jaunes (`6 - 3`, dont une simulation), `0` rouge, `26` fautes, `0` penalty.

[Claude — Claude Duet]
