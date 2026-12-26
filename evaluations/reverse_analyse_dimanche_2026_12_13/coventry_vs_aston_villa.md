# Reverse-analyse — Coventry City `0 - 6` Aston Villa

- **Compétition et coup d'envoi** : Premier League (`15e` journée selon la fiche d'avant-match), dimanche `13/12/2026`, `16:30` UTC (Sky Sport Allemagne affiche `17:30` heure allemande), Coventry Building Society Arena. Arbitre : non trouvé.
- **Fiche d'avant-match** : Google Drive, dossier « 2026-12-13 », `04_coventry_vs_aston_villa`, écrite le `13/12` vers `06:00` UTC, corrigée à `06:50`, **reprise vers `13:45` UTC** avec des **compositions probables** (officielles attendues vers `15:30`). La reprise est datée avant le coup d'envoi : c'est la version de référence. L'index du jour (reprise de `13h30`) confirme : « Villa marque », Note B `7,0`, pause / fin `1 - 1 / 1 - 2` remplacés par `0 - 0 / 1 - 2`. Aucune reprise `H-1` trouvée (ni dans ce dossier, ni dans l'index du soir). Match hors pack selon la fiche. Les rangs, entraîneurs, onzes probables et chiffres d'avant-match cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : Sky Sport Allemagne (score, pause, buts et minutes, cartons, remplacements), Fox Sports (onzes de départ et systèmes : `3-4-2-1` pour Coventry, `4-2-3-1` pour Villa ; cartons), Sports Mole (onzes et bancs officiels, avec une coquille : Harwood-Bellis écrit deux fois côté Villa), Irish News et LBC du `13/12/2026` (récit des buts, tirs cadrés de Coventry, but refusé), readastonvilla du `15/12/2026` (possession, tirs, tirs cadrés, buts attendus cités du Birmingham Mail et de My Old Man Said, duels aériens), flashscore (blessure de Goretzka), depor (minutes des buts, recoupées). Toutes datées du `13/12/2026` ou rendant compte de ce match.
- **Données manquantes** : corners, fautes, hors-jeu et total des tirs de Villa (absents des sources lues) ; découpage des statistiques par mi-temps ; arbitre ; postes exacts des joueurs dans le match ; minute du dernier but : `89e` (Sky Sport Allemagne, depor) ou `88e` (readastonvilla), retenue `89e`. Les buts attendus diffèrent selon la source citée par readastonvilla (`0,87 - 3,30` ou `1,00 - 3,39`, Coventry - Villa). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx coventry_villa_13_12.xlsx --out-md coventry_villa_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` (reprise de `13:45`) ; `1 - 1` dans la version du matin | `0 - 2` (Villa devant) | Raté |
| Score final | `1 - 2`, sans variante | `0 - 6` | Raté (issue juste) |
| `MT / Fin` | `X / V2` | `V2 / V2` | Raté |
| `1re MT / 2e MT` séparées | `X / V2` (`0 - 0` puis `1 - 2`) | `V2 / V2` (`0 - 2` puis `0 - 4`) | Raté sur la `1re MT`, juste sur la `2e MT` |
| **Prédiction principale : Villa marque** | Note B `7,0 / 10` | premier but à la `13e` (Jackson) | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (Sky Sport Allemagne pour les minutes ; Irish News, LBC et readastonvilla pour les actions ; score recalculé à chaque but) :
  - `13'` Nicolas Jackson (`0 - 1`) : passe en profondeur de McGinn qui coupe la défense, Jackson bat Rushworth au premier poteau. Jeu courant.
  - `18'` Johan Manzambi (`0 - 2`) : **corner** de McGinn, prolongé par João Gomes, reprise de volée de Manzambi au second poteau. Coup de pied arrêté.
  - `49'` Jackson (`0 - 3`) : dégagement manqué de Bobby Thomas, le ballon tombe sur Manzambi qui centre en retrait, Jackson pousse de près. Erreur défensive.
  - `78'` Alysson (`0 - 4`), entrant à la `75e` : frappe de près sous Rushworth ; passeur et action non décrits.
  - `80'` Alysson (`0 - 5`) : il contre le dégagement d'Ethan Pinnock et marque. Erreur défensive.
  - `89'` Jackson (`0 - 6`) : centre d'Emiliano Buendía, entrant à la `56e`, Jackson conclut. Jeu courant.
  - Un but de Mbaye est refusé après vérification vidéo pour un hors-jeu de Jackson, placé dans la ligne de vue de Rushworth (Irish News, LBC ; minute non donnée).
  - Aucun penalty signalé dans les sources lues.
- **Occasions et ballon (Coventry à domicile - Villa à l'extérieur, match entier)** : possession `54 % - 46 %`, avantage Coventry ; tirs `14` pour Coventry, total de Villa non trouvé ; tirs cadrés `0 - 8`, avantage Villa ; buts attendus `0,87 - 3,30` (Birmingham Mail) ou `1,00 - 3,39` (My Old Man Said), avantage Villa ; duels aériens `15 - 23`, avantage Villa. Arrêts : Suzuki `0` (déduit : `0` tir cadré de Coventry) ; Rushworth `2` (déduit : `8` cadrés, `6` buts, si les `8` comptent les buts). Jackson marque `3` buts sur `4` tirs cadrés (readastonvilla). Part de la possession acquise pendant que Villa menait (dès la `13e`) : non isolable au dossier.
- **Discipline** : cartons jaunes `2 - 2` (Coventry : van Ewijk `40e`, Hamer `68e` ; Villa : Manzambi `51e`, Lindelöf `52e`) ; `0` rouge. Fautes : non trouvées.
- **Fait de match** : Goretzka sort blessé dès la `7e`, remplacé par João Gomes (flashscore pour la blessure, Sky Sport Allemagne pour la minute).

## 2. Composition et lecture d'entraîneur

- **Coventry (Frank Lampard, `3-4-2-1` selon Fox Sports ; Sports Mole parle d'un retour à trois défenseurs)** : Rushworth (gardien), Thomas, Pinnock, Mfuni, van Ewijk (averti), Rudoni (titulaires) ; Dasilva (titulaire sorti à la `65e`), Hamer (titulaire, averti à la `68e` ; absent de la liste des sortants, donc sur le terrain jusqu'au bout, déduit), Sakamoto (titulaire sorti à la `73e`), Torp (titulaire sorti à la `73e`), Thomas-Asante (titulaire sorti à la `73e`). Entrants : Mason-Clark (entrant à la `65e` pour Dasilva), Gboho (entrant à la `73e` pour Sakamoto), Yirenkyi (entrant à la `73e` pour Torp), Cherif (entrant à la `73e` pour Thomas-Asante). Banc sans entrer : Bentley, Grimes, Onyeka, Latibeaudiere, Amenda (Sports Mole). Rattachement des remplacements aux équipes déduit des noms (Sky Sport Allemagne ne les sépare pas).
- **Joueurs de Coventry annoncés au pré-match** (onze probable `4-2-3-1`, « confirmé » par quatre sources selon la fiche) : Rushworth, van Ewijk, Thomas, Pinnock, Mfuni, Torp, Rudoni, Sakamoto, Thomas-Asante titulaires, conformes ; **Grimes**, annoncé titulaire : banc sans entrer ; **Gboho**, annoncé titulaire : entrant à la `73e` pour Sakamoto ; **Dasilva et Hamer**, non annoncés : titulaires. Amenda, « disponible, peut-être sur le banc » : banc sans entrer. Yirenkyi, disponible : entrant à la `73e` pour Torp. Awoniyi, Haji Wright, Eccles, Woolfenden (absents selon la fiche) : absents des deux listes. **Système faux** : trois défenseurs dès le coup d'envoi au lieu d'une défense à quatre.
- **Villa (Unai Emery, `4-2-3-1` selon Fox Sports)** : Suzuki (gardien), Harwood-Bellis, Maatsen, Kamara, McGinn, Jackson (titulaires) ; Goretzka (titulaire sorti blessé à la `7e`), Manzambi (titulaire sorti à la `56e`, buteur, averti), Lindelöf (titulaire sorti à la `57e`, averti), Mings (titulaire sorti à la `75e`), Mbaye (titulaire sorti à la `75e`). Entrants : João Gomes (entrant à la `7e` pour Goretzka), Buendía (entrant à la `56e` pour Manzambi, passeur à la `89e`), Cash (entrant à la `57e` pour Lindelöf), Pau Torres (entrant à la `75e` pour Mings), Alysson (entrant à la `75e` pour Mbaye, deux buts). Banc sans entrer : Bizot, Barkley, Wan-Bissaka, Madjo (Sports Mole).
- **Joueurs de Villa annoncés au pré-match** : Suzuki, Lindelöf, Maatsen, Kamara, McGinn, Manzambi, Jackson titulaires, conformes ; Goretzka (« Goretzka ou João Gomes ») titulaire, sorti blessé à la `7e` ; João Gomes entrant à la `7e` ; **Cash**, annoncé titulaire : entrant à la `57e` pour Lindelöf ; **Pau Torres**, annoncé titulaire : entrant à la `75e` pour Mings ; **Mings**, donné apte : titulaire ; **Harwood-Bellis**, non cité : titulaire ; Alysson (annoncé titulaire dans `3` onzes probables sur `4`) : entrant à la `75e` ; Mbaye (option de thefalse9) : titulaire ; Buendía (option) : entrant à la `56e` ; Madjo (remplaçant buteur cité par la fiche) : banc sans entrer ; Ruggeri : absent des deux listes de Sports Mole ; Onana (absent selon la fiche) : absent des deux listes. Sports Mole titre sur des « décisions surprises » d'Emery.
- **Lecture d'entraîneur** : la fiche n'avait que des compositions probables. Côté Coventry, l'écart touche le système entier : la fiche avait elle-même relevé l'hypothèse d'un passage à trois défenseurs (`Piste 36`), mais seulement en réaction à un contrôle précoce de Villa ; Lampard l'a choisi d'entrée. Côté Villa, la défense est en partie changée (Harwood-Bellis et Mings au lieu de Cash et Pau Torres) et Mbaye débute.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Coventry commence mieux, Villa marque sur son premier tir cadré** (Irish News) : passe de McGinn dans le dos de la défense, Jackson à la `13e`. Puis corner à la `18e` (`0 - 2`).
2. **Coventry a le ballon mais ne cadre jamais** : `54 %` de possession et `14` tirs sur le match entier, `0` tir cadré. La meilleure occasion décrite est une volée de Rudoni à côté dans le temps additionnel de la première période ; Sakamoto tire au-dessus après une mauvaise passe de Lindelöf. Selon Irish News, Villa profite de l'espace laissé derrière la défense de Coventry et va vite de l'arrière vers l'avant.
3. **Deux erreurs de relance de Coventry et le banc d'Emery font l'ampleur** : `0 - 3` à la `49e` sur un dégagement manqué de Thomas ; Alysson, entré à la `75e`, marque à la `78e` puis à la `80e` sur un dégagement de Pinnock contré ; Buendía, entré à la `56e`, sert Jackson à la `89e`.

### 3.2 Ce qui a tenu

- **Villa marque** (`Lignes 1, 5, 6`, Note B) : *création*, sur le match entier, `8` tirs cadrés et `3,30` ou `3,39` buts attendus pour Villa, au-dessus des `1,59` par match de ses `5` derniers matchs relevés par la fiche, contre une défense que la fiche disait perméable chez elle. *Conversion*, à part : Jackson, désigné comme finisseur (`6` buts en `33` tirs selon la fiche), marque `3` fois sur `4` tirs cadrés ; Alysson, l'autre buteur nommé, marque `2` fois. Le premier but à la `13e` règle la prédiction sans dépendre d'un fait tardif. Les porteurs nommés sont ceux qui ont marqué.
- **Le banc d'Emery** (`Piste 25`, trait Emery) : la fiche annonçait « si Villa marque, au moins un but vient après les changements d'Emery », porteurs nommés : Madjo, Mbaye, Alysson. Trois buts viennent d'entrants ou après leurs entrées : Alysson (`78e`, `80e`, entré à la `75e`) et la passe de Buendía (`89e`, entré à la `56e`). João Gomes, entré à la `7e` sur blessure, prolonge le corner du deuxième but. Mbaye a débuté (la fiche le prévoyait possible). Juste.
- **Coventry revient peu au score** (`Piste 25`, trait Lampard) : mené dès la `13e`, Coventry ne marque pas. Le constat tient ; il n'avait pas de poids sur la prédiction.
- **Le refus de l'équilibre au score final** : la fiche ne voyait pas Coventry gagner ni faire nul ; l'issue `V2` est juste.

### 3.3 Pourquoi `0 - 2` à la pause au lieu de `0 - 0`, et `0 - 6` au lieu de `1 - 2`

- **La prémisse de la lecture était fausse : Coventry n'a pas laissé le ballon et n'a pas joué à quatre** (`Ligne 1`, section `C`) : toute la lecture reposait sur « Coventry (`14e`) joue direct et laisse le ballon (`39,5 %`) » (TL;DR de la fiche), avec, selon sa `Ligne 1`, la « même défense à quatre » que celle annoncée pour le match. Coventry a eu `54 %` du ballon et a aligné trois défenseurs. Que Coventry ait encaissé chez lui est juste ; le mécanisme écrit (laisser le ballon) n'est pas celui du match. Celui qu'écrit Irish News : de l'espace derrière la défense, exploité par des passes rapides vers l'avant (premier but), et des relances manquées (troisième et cinquième buts). Une part de la possession de Coventry est venue après l'ouverture du score : non isolable au dossier.
- **Le seul repère sur le système à trois défenseurs avait été écarté** (`Ligne 1`, Coventry à domicile) : la fiche écartait les défaites contre Hull (`0 - 1`) et Brighton (`0 - 5`) parce qu'elles avaient été obtenues « dans un autre système » (`3-4-2-1`, selon la fiche) qui, selon elle, ne disait rien du Coventry du match. C'est pourtant ce `3-4-2-1` que Lampard a remis. Le `0 - 5` contre Brighton avait suivi une expulsion (écart légitime) ; mais la raison de l'écart (le système) est tombée dès que le onze officiel est sorti. Ce match ne prouve pas que le `3-4-2-1` de Coventry produit des défaites lourdes (`3` matchs, dont un à dix contre onze) ; il montre qu'une lecture écrite sur onze probable doit dire ce qu'elle devient si le système change.
- **Le `0 - 0` à la pause** (`Verrou 2`) : la fiche écrivait elle-même qu'« aucune donnée ne dit qui marque avant la pause », et avait retiré tous les découpages par mi-temps. Le `0 - 0` n'était donc qu'un choix par défaut, sans mécanisme : il tombe à la `13e`, sur le premier tir cadré de Villa.
- **« Coventry `1` »** (`Verrou 1`, `Ligne 5`) : la fiche donnait un but à Coventry par Rudoni ou sur un deuxième ballon, en s'appuyant sur `1,53` but attendu créé par match. *Création* réelle : `14` tirs et `0,87` ou `1,00` but attendu, mais `0` tir cadré. *Conversion* : nulle ; les deux finisseurs nommés (Rudoni, Thomas-Asante) ne cadrent rien selon les sources (Rudoni tire à côté). Avec le changement de système et un milieu modifié (Hamer et Dasilva au lieu de Grimes et Gboho), le plan « long ballon vers Rudoni et deuxième ballon » n'était plus celui de la fiche ; Villa gagne `23` duels aériens sur `38` (`15 - 23`).
- **« Villa `2` », sans écart large** (`Verrou 1`) : la fiche plafonnait Villa à `2`, sans boussole, en neutralisant le `0 - 4` de Villa à Brighton et le `0 - 5` de Coventry contre Brighton. L'ampleur réelle vient de trois sources que la fiche ne pesait pas ensemble : un système défensif différent, deux erreurs de relance, et un banc qui marque trois fois en fin de match. Les deux erreurs de relance sont une part de hasard ; l'espace dans le dos de la défense et le banc ne le sont pas.
- **La blessure de Goretzka à la `7e`** : imprévisible ; son remplaçant (João Gomes, l'autre option de la fiche) participe au deuxième but. Sans effet défavorable pour Villa.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Villa marque, par Jackson et le banc d'Emery (Alysson).
- **Lisible seulement avec les compositions officielles** : le retour de Coventry à trois défenseurs, qui retirait le mécanisme « laisse le ballon, défense à quatre » et redonnait du sens aux matchs écartés du début de saison.
- **Part de hasard** : les deux relances manquées (Thomas `49e`, Pinnock `80e`), la blessure de Goretzka ; le but refusé à Mbaye a, lui, évité un septième but.
- **Non tranché** : l'action du premier but d'Alysson (`78e`).

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « Villa marque »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement arrive à la `13e`, porté par le finisseur nommé. La fiche affichait un apport de `-0,2` (« cas courant, notre lecture n'ajoute rien ») : la lecture des porteurs (Jackson, banc d'Emery) a tenu, celle du mécanisme côté Coventry non.
- **Note A** : la fiche n'en donnait pas ; elle écrivait « Lisibilité du rythme : Faible — bascule ouverte ». Le mot « faible » était juste, mais la fiche a quand même signé un score central précis (`1 - 2`) « sans variante », alors qu'elle n'avait ni pack, ni boussole, ni compositions officielles. Avec une lisibilité faible, la variante d'écart large n'aurait pas dû être exclue.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Villa | Villa `2` (sans écart large) | `6` buts | Juste sur « Villa marque », faux sur le plafond |
| `Verrou 1`, Coventry | Coventry `1` (Rudoni ou deuxième ballon) | `0` but, `0` tir cadré | Faux |
| `Verrou 2` (scénario) | `0 - 0` à la pause, Villa marque après les changements, Coventry répond une fois | Villa mène `0 - 2` dès la `18e`, `0 - 6` à la fin | Faux |
| `Ligne 1` | Coventry concède chez lui parce qu'il laisse le ballon, défense à quatre annoncée pour le match ; porteurs des buts de Villa présents | Coventry encaisse `6` buts avec `54 %` du ballon et trois défenseurs ; buts de Jackson et Alysson | Partiel (constat et porteurs justes ; mécanisme faux) |
| `Ligne 5`, création | Villa `1,59` but attendu créé par match ; Coventry en concède `1,94` ; Coventry crée `1,53` | Villa `3,30` ou `3,39` ; Coventry `0,87` ou `1,00`, `0` cadré | Juste pour Villa ; faux pour Coventry |
| `Ligne 5`, conversion | Jackson et Alysson portent la conversion de Villa ; Rudoni et Thomas-Asante seuls finisseurs de Coventry | Jackson `3` buts sur `4` cadrés, Alysson `2` ; Coventry `0` cadré | Juste |
| `Ligne 5`, gardiens | Rushworth et Suzuki non mesurés | — | Rien à juger : non activée au pré-match |
| `Ligne 6` | Villa ne perd qu'Onana, buteurs et remplaçants buteurs disponibles ; banc offensif de Coventry court | Alysson entrant buteur deux fois, Buendía entrant passeur ; entrants de Coventry sans but | Juste |
| `Piste 25`, trait Emery | si Villa marque, au moins un but vient après ses changements (Madjo, Mbaye, Alysson) | `3` buts après les entrées (Alysson `78e`, `80e` ; Jackson `89e` sur centre de Buendía) | Juste |
| `Piste 25`, trait Lampard | Coventry revient peu au score | mené dès la `13e`, `0` but | Juste (sans poids sur la prédiction) |
| `Piste 36` | si Villa contrôle tôt, Lampard peut passer à trois défenseurs et retarder le but de Villa | trois défenseurs dès le coup d'envoi ; Villa marque à la `13e` | Faux (système d'entrée, pas réaction ; aucun effet retardateur) |
| `Piste 5` | non tranché, sans effet prévu | Goretzka blessé à la `7e` (cause non donnée) | Rien à juger : sans effet prévu au pré-match |
| `Piste 13` | découpages par mi-temps retirés, ne porte plus rien | — | Rien à juger : non activée au pré-match |
| Section `C`, duels (Rudoni - Kamara, Sakamoto - Maatsen) | duels clés | Rudoni volée à côté ; Sakamoto tir au-dessus ; postes réels non donnés | Rien à juger : non mesurable au dossier (postes et duels absents des sources) |
| Section `0`, onzes probables | Coventry `4-2-3-1` « confirmé » ; Villa avec Cash, Pau Torres, Alysson ou Buendía | Coventry `3-4-2-1` avec Dasilva et Hamer ; Villa avec Harwood-Bellis, Mings, Mbaye | Faux |
| `Ligne 2` | séries de résultats à poids zéro | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | match de référence à poids zéro | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison (Ligue des champions : fatigue seulement) | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 7` | corners non mesurés | corners non trouvés | Rien à juger : sans effet prévu au pré-match |
| Autres pistes | sans effet prévu ou non mesurables sans pack | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (onzes probables)** : quand une fiche est signée sur onze probable et que le mécanisme central dépend du système (« défense à quatre, laisse le ballon »), elle doit écrire en une ligne ce que devient la lecture si le système change, et rouvrir les matchs écartés pour raison de système quand le système écarté revient. Ici, le `3-4-2-1` remis par Lampard était exactement celui des deux réceptions écartées.
- **Proposition (`Piste 36`)** : une hypothèse de presse sur un changement de système se lit dans les deux sens : comme réaction en cours de match, mais aussi comme choix possible d'entrée. Si elle se réalise d'entrée, elle n'est plus une adaptation au score.
- **Proposition (`Verrou 1`, lisibilité faible)** : sans pack, sans boussole et sans compositions officielles, un plafond de buts serré « sans variante » n'est pas tenable ; la fiche doit garder une variante d'écart quand l'adversaire a déjà concédé `3` buts ou plus (Coventry, selon la fiche, lors de ses `4` derniers déplacements ; à domicile, ce match).
- **Confirmation (Cause n°3, création contre conversion)** : Coventry tire `14` fois avec `54 %` du ballon pour `0` tir cadré ; le volume ne dit rien des buts.

## 7. À reporter dans `acteurs/`

- **equipes/coventry_city.md** : `13/12/2026`, Coventry `0 - 6` Villa (pause `0 - 2`) ; `3-4-2-1` (Fox Sports), retour à trois défenseurs ; `54 %` du ballon, `14` tirs, `0` cadré, `0,87` ou `1,00` but attendu ; buts encaissés : passe dans le dos de la défense, corner, deux relances manquées (Thomas, Pinnock) ; fin d'une série de trois victoires à domicile (LBC) ; plus lourde défaite de la saison (LBC).
- **equipes/aston_villa.md** : `13/12/2026`, victoire `0 - 6` à Coventry, première victoire à l'extérieur depuis le `17/10` (LBC) ; `8` tirs cadrés, `3,30` ou `3,39` buts attendus ; `46 %` du ballon ; trois buts liés aux entrants d'Emery.
- **joueurs/nicolas_jackson.md** (Villa, attaquant) : `13/12/2026`, triplé (`13e`, `49e`, `89e`) sur `4` tirs cadrés ; premier but en cinq matchs (Irish News).
- **joueurs/alysson.md** (Villa) : `13/12/2026`, entrant à la `75e` pour Mbaye, deux buts (`78e`, `80e`).
- **joueurs/johan_manzambi.md** (Villa) : `13/12/2026`, buteur sur corner (`18e`), passeur à la `49e`, averti, sorti à la `56e`.
- **joueurs/john_mcginn.md** (Villa) : `13/12/2026`, passe décisive à la `13e`, tireur du corner du deuxième but.
- **joueurs/emiliano_buendia.md** (Villa) : `13/12/2026`, entrant à la `56e`, passeur à la `89e`.
- **joueurs/leon_goretzka.md** (Villa) : `13/12/2026`, sorti blessé à la `7e` (nature non donnée) : zone rouge à suivre (`Piste 20`).
- **joueurs/bobby_thomas.md** et **joueurs/ethan_pinnock.md** (Coventry, défenseurs centraux de la ligne à trois) : `13/12/2026`, relance manquée de Thomas sur le `0 - 3`, dégagement de Pinnock contré sur le `0 - 5`.
- **joueurs/** gardiens : Rushworth (Coventry), `6` buts encaissés sur `8` tirs cadrés ; Suzuki (Villa), `0` tir cadré subi.
- **entraineurs/frank_lampard.md** : `13/12/2026`, revient à trois défenseurs (`3-4-2-1`) contre Villa, avec Dasilva et Hamer titulaires, Grimes au banc ; triple changement à la `73e`, à `0 - 3`.
- **entraineurs/unai_emery.md** : `13/12/2026`, onze inattendu (Harwood-Bellis, Mings, Mbaye) ; ses entrants (Buendía `56e`, Alysson `75e`) produisent trois buts ; égale sa plus large victoire à Villa (LBC).
- **arbitres/** : arbitre non nommé dans les sources lues ; `4` jaunes, `0` rouge, `0` penalty signalé ; un but refusé par l'arbitrage vidéo.

[Claude — Claude Duet]
