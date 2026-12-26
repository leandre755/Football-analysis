# Reverse-analyse — Crystal Palace `2 - 1` Manchester United

- **Compétition et coup d'envoi** : Premier League (`15e` journée selon la fiche d'avant-match), dimanche `13/12/2026`, `19:00` UTC (flashscore affiche `20:00` heure d'Europe centrale), Selhurst Park. Arbitre : non trouvé.
- **Fiches d'avant-match** : (1) **fiche de référence** : Google Drive, dossier « Soir », `06_crystal_palace_vs_manchester_united_H1`, mise à jour `H-1` écrite sur les compositions lues à `18:02` UTC (onze de Palace officiel, onze de United lu sur deux sources secondaires), datée avant le coup d'envoi : « **Crystal Palace marque** », Note B `7,2`, pause `1 - 0`, fin `1 - 1`, variante `1 - 0`. (2) Fiche du matin : dossier « 2026-12-13 », `05_crystal_palace_vs_manchester_united`, dernière reprise vers `14:00` UTC (compositions probables) : « Les deux équipes marquent », Note B `6,0`, pause `1 - 0`, fin `1 - 1`, sans variante ; l'index du soir confirme le remplacement. Les deux fiches sont jugées ci-dessous, la fiche `H-1` d'abord. Les rangs, entraîneurs, onzes annoncés et chiffres d'avant-match cités viennent de ces fiches.
- **Sources du match** (lues le `20/12`) : Opta Analyst (buts, passeurs, minutes du deuxième et du troisième but, buts attendus, tirs, tirs cadrés, choc de têtes Heaven - Maguire), Sports Illustrated (onze et système de United, remplacements de United avec minutes, possession, buts attendus, tirs, cadrés, grosses occasions, fautes, corners), Al Jazeera du `13/12/2026` (minute du premier but, actions des buts, arrêts), readmanutd du `14/12/2026` (minutes des buts, remplacements de United, de Ligt hors du groupe), flashscore (actions des buts, rôle de Heaven et de Dalot, duels de Disasi, possession à l'heure de jeu), sportsdunia (titulaires et entrants de Palace sans minutes, avertissements de Kamada et Pino, sortie sur blessure de Mingueza, arrêts de Henderson, tirs de Mateta). Toutes datées du `13/12/2026` ou rendant compte de ce match. Une page de Sky Sport Allemagne trouvée à l'adresse de ce match montre en réalité le match du `30/11/2025` (Palace `1 - 2` United) : écartée.
- **Données manquantes** : minutes et paires des remplacements de Palace (seuls les noms des entrants sont connus : Lerma, Khalaili, McNeil) ; minute de la sortie sur blessure de Mingueza ; minutes des avertissements (Kamada, Pino ; ceux de United non trouvés) ; buts attendus cadrés ; découpage des statistiques par mi-temps ; arbitre ; raison de l'absence de de Ligt ; raison de l'absence de Cunha (« blessé » selon Al Jazeera, « écarté pour le retour de Tielemans » selon readmanutd : non tranché). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx palace_united_13_12.xlsx --out-md palace_united_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit (fiche `H-1`) | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Palace devant) | `1 - 0` | **Exact** |
| Score final | `1 - 1` (central), variante `1 - 0` | `2 - 1` | Raté (issue fausse : nul prévu, victoire de Palace) |
| `MT / Fin` | `V1 / X` | `V1 / V1` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V2` (`1 - 0` puis `0 - 1`) | `V1 / X` (`1 - 0` puis `1 - 1`) | Juste sur la `1re MT`, raté sur la `2e MT` |
| **Prédiction principale (`H-1`) : Crystal Palace marque** | Note B `7,2 / 10` | premier but à la `35e` (Mateta) | **RÉUSSITE** |
| Prédiction du matin : les deux équipes marquent | Note B `6,0 / 10` | Palace `2`, United `1` (Mbeumo `81e`) | Aurait passé |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

**En une ligne, la fiche du matin** : « les deux équipes marquent » aurait passé, avec un but de United tardif (`81e`), par Mbeumo, l'un des trois finisseurs qu'elle nommait, sur un centre de Rashford entré à la pause ; ses scores (`1 - 0` puis `1 - 1`) étaient les mêmes que ceux de la fiche `H-1`.

- **Buts** (Al Jazeera pour la `35e`, Opta Analyst et readmanutd pour la `59e` et la `81e` ; actions selon Al Jazeera, Opta Analyst et flashscore ; score recalculé à chaque but) :
  - `35'` Jean-Philippe Mateta pour Palace (`1 - 0`) : mouvement lancé par Wharton, Pino trouve Osorio, qui centre en retrait ; Mateta conclut à six mètres. Selon flashscore, Maguire n'est pas assez près pour gêner, Heaven, sur sa ligne, ne peut empêcher le but, et Dalot avait laissé de l'espace dans son dos. Jeu courant.
  - `59'` Mateta pour Palace (`2 - 0`) : Osorio poursuit Heaven, lui prend le ballon et sert Mateta en retrait. Erreur défensive. Heaven venait d'avoir un choc de têtes avec Maguire au début de la seconde période (Opta Analyst : « semblait sonné »).
  - `81'` Bryan Mbeumo pour United (`2 - 1`) : centre de Marcus Rashford, entré à la `46e`, Mbeumo pousse de près. Jeu courant.
  - Aucun penalty signalé.
- **Occasions et ballon (Palace à domicile - United à l'extérieur, match entier)** : possession `36 % - 64 %`, avantage United (`79 %` pour United à l'approche de l'heure de jeu selon flashscore, alors que Palace menait depuis la `35e`) ; tirs `9 - 25`, avantage United ; tirs cadrés `4 - 8`, avantage United ; buts attendus `1,83 - 3,01`, avantage United ; grosses occasions `4 - 3`, avantage Palace ; corners `0 - 10`, avantage United ; fautes `10 - 11`. Arrêts : Henderson `7` (sportsdunia ; cohérent avec `8` cadrés et `1` but de United) ; Lammens `2` (déduit : `4` cadrés, `2` buts). Mateta : `6` tirs, `2` buts. Part de ces totaux par mi-temps : non isolable au dossier.
- **Discipline** : avertissements de Kamada et Pino (Palace, minutes non données) ; ceux de United non trouvés ; `0` rouge signalé.

## 2. Composition et lecture d'entraîneur

- **Palace (Thomas Frank, `3-4-2-1` selon la feuille officielle relevée par la fiche `H-1`)** : Henderson (gardien), Disasi, Richards, Canvot, Wharton, Kamada (averti), Chilwell, Osorio (deux passes décisives), Pino (averti), Mateta (deux buts) : titulaires selon sportsdunia, conformes à la feuille officielle ; Mingueza : titulaire, sorti blessé (minute non donnée). Entrants : Lerma, Khalaili, McNeil (sportsdunia, minutes et joueurs remplacés non donnés ; Lerma entré « tard »). Qui a remplacé Mingueza : non tranché.
- **Joueurs de Palace annoncés** : onze officiel de la fiche `H-1` **conforme**. Strand Larsen (banc selon la fiche `H-1`) : banc sans entrer (déduit : absent des entrants de sportsdunia, liste non recoupée). Tomiyasu, Matthews, Timber, Hughes, Nketiah (banc selon la fiche `H-1`) : banc sans entrer (même réserve). Chilwell, « incertain » le matin : titulaire. Pino, de retour de suspension : titulaire, averti, à l'origine du premier but.
- **United (Mauricio Pochettino, `4-2-3-1` selon Sports Illustrated)** : Lammens (gardien), Maguire, Shaw, Fernandes, Mbeumo (buteur), Mount (titulaires) ; Zirkzee (titulaire sorti à la `46e`), Heaven (titulaire sorti à la `63e`), Tielemans (titulaire sorti à la `63e`), Andrey Santos (titulaire sorti à la `72e`), Dalot (titulaire sorti à la `87e`). Entrants : Rashford (entrant à la `46e` pour Zirkzee, passeur à la `81e`), Dorgu (entrant à la `63e` pour Heaven), Mainoo (entrant à la `63e` pour Tielemans), Lacey (entrant à la `72e` pour Andrey Santos), Diallo (entrant à la `87e` pour Dalot). Al Jazeera le donne aussi entrant côté United (Henderson repousse une de ses frappes).
- **Joueurs de United annoncés** : onze lu par la fiche `H-1` sur deux sources secondaires **conforme**. De Ligt : absent des deux listes (hors du groupe selon readmanutd, raison non donnée). Cunha : absent des deux listes (cause non tranchée, voir en-tête). Rashford, « au mieux remplaçant » : entrant à la `46e`, passeur décisif. Mainoo, « incertain (malade) » : entrant à la `63e`. Yoro, Martínez, Šeško, Baleba, Ugarte (absents selon la fiche) : absents des deux listes. Darlow, Amass, Armer, Mazraoui (banc selon la fiche `H-1`) : banc sans entrer (déduit : absents des remplacements de Sports Illustrated).
- **Lecture d'entraîneur** : la fiche `H-1` a lu les deux onzes justes. Pochettino change sa pointe à la pause (Zirkzee, que la fiche `H-1` donnait comme maillon faible de la conversion), puis sort Heaven juste après le deuxième but, à la `63e` (Sports Illustrated : retiré peu après le but, sans que la source dise si le choc de têtes en est la cause). C'est un entrant (Rashford) qui fait la passe du but de United.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **United a le ballon, Palace frappe la charnière** : sur le match entier, United a `64 %` du ballon et `25` tirs ; Palace marque à la `35e` sur un mouvement Wharton - Pino - Osorio - Mateta, dans l'espace laissé par Dalot et devant une charnière Maguire - Heaven mal placée (flashscore). Selon flashscore, Disasi gagne ses quatre duels contre Zirkzee en première période.
2. **Le deuxième but vient encore de Heaven** : choc de têtes avec Maguire en début de seconde période, puis ballon perdu face à Osorio à la `59e` (`2 - 0`). Heaven sort à la `63e`.
3. **United pousse, Henderson tient jusqu'à la `81e`** : United finit avec `3,01` buts attendus, `8` tirs cadrés et `10` corners contre `0` ; Henderson fait `7` arrêts (dont Tielemans, Dorgu, Lacey et Mount selon Al Jazeera). Mbeumo réduit l'écart à la `81e` sur un centre de Rashford. Part de la domination de United acquise pendant qu'il était mené (dès la `35e`) : non isolable au dossier ; selon flashscore, United avait déjà `79 %` de possession à l'approche de l'heure de jeu.

### 3.2 Ce qui a tenu

- **Palace marque** (fiche `H-1`, cause principale) : la fiche `H-1` fondait la prédiction sur une attaque de Palace titulaire et fraîche (Mateta, Pino, Osorio) contre la paire Maguire - Heaven, « troisième charnière » de United, sans match commencé ensemble. *Création*, sur le match entier : `9` tirs, `4` cadrés, `1,83` but attendu et `4` grosses occasions pour Palace, au-dessus du haut de la fourchette relevée sous Frank (`0,62` à `1,73`, contre des `7e` à `14e`). *Conversion*, à part : Mateta, avant-centre nommé, marque `2` fois sur `6` tirs, les deux fois servi par Osorio, nommé lui aussi ; les deux buts passent par une erreur ou un mauvais placement de la charnière désignée (Heaven sur sa ligne, puis dépossédé). Le mécanisme annoncé est celui du match.
- **Le score de la pause** (`Piste 29`, `Verrou 2`) : `1 - 0` exact, selon le régime « brèche à froid côté United » de la fiche du matin (charnière recomposée face à Mateta et Pino), repris en « brèche immédiate à H-1 » par la fiche `H-1`. Le but tombe à la `35e`, juste après les `30` premières minutes qui définissaient « à froid » dans la fiche du matin.
- **« Palace se crée au moins `2` vraies occasions »** (`Piste 1`) : `4` grosses occasions (Sports Illustrated).
- **« Les deux équipes se créent des situations »** (`Piste 7`) : `1,83` but attendu pour Palace, `3,01` pour United.
- **La conversion faible de United** (`Ligne 2`, variante `H-1`) : la fiche relevait `4` buts pour `6,00` attendus sous Pochettino et faisait de la pointe Zirkzee un frein. *Création* : `25` tirs, `8` cadrés, `3,01` buts attendus. *Conversion*, à part : `1` but, `0` pour Zirkzee, sorti à la pause ; le but vient de Mbeumo, sur un centre d'un entrant.
- **United, mené, pousse après la pause** (scénario des deux fiches) : constaté (domination du ballon, `10` corners, but à la `81e`), sans que la part due au score soit isolable.

### 3.3 Pourquoi `2 - 1` au lieu de `1 - 1`

- **Le deuxième but de Palace** (`Verrou 1`, scénario `H-1`) : la fiche `H-1` ne donnait qu'un but à Palace, en comptant sur Lammens (« au-dessus de la normale », `+1,16`) pour limiter la conversion. Lammens ne fait que `2` arrêts (déduit) ; le deuxième but naît d'une erreur de Heaven sonné, servi de près. Le frein « gardien » ne pouvait rien contre des buts de près sur erreur ; ce que la fiche avait bien vu (la fragilité de la charnière) a produit deux buts au lieu d'un. La fiche du matin donnait un plafond de `2` à Palace : ce plafond a tenu.
- **L'égalisation attendue n'est pas venue à temps** : les deux fiches voyaient United égaliser par Fernandes et Mbeumo contre « une défense de Palace qui concède dans chaque match sous Frank ». Palace concède bien beaucoup (`3,01` buts attendus, au-dessus de la fourchette `1,28`–`2,06`), mais United ne marque qu'une fois, à la `81e`. Henderson, que la fiche disait « proche de la normale » (`-0,49`), fait `7` arrêts ; sans buts attendus cadrés, sa part est non mesurable au dossier. La conversion faible de United, que la fiche `H-1` avait elle-même écrite comme variante (`1 - 0`), a tenu plus longtemps que l'égalisation centrale ne le supposait.
- **L'abandon de « les deux marquent » à `H-1`** : la fiche `H-1` l'a abandonnée parce que Cunha, « finisseur obligatoire nommé », manquait. Fernandes et Mbeumo, les deux autres finisseurs nommés, étaient alignés, et c'est Mbeumo qui marque, servi par un entrant. L'absence d'un finisseur sur trois affaiblissait la moitié « United marque » ; elle ne la supprimait pas. Ici, ce choix n'a rien coûté : l'événement retenu (Palace marque) avait la cause la plus forte et passe dès la `35e`, alors que le but de United n'arrive qu'à la `81e`.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Palace marque contre la charnière Maguire - Heaven (deux buts liés à cette charnière) ; United crée beaucoup et convertit peu ; `1 - 0` à la pause.
- **Part de hasard** : le choc de têtes Heaven - Maguire avant le deuxième but ; la série d'arrêts de Henderson (part non tranchée sans buts attendus cadrés).
- **Non tranché** : les remplacements de Palace (minutes, paires), la cause de l'absence de Cunha.

## 4. Ce que la note aurait dû dire

- **Note B `7,2 / 10` (fiche `H-1`) sur « Palace marque »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement arrive à la `35e`, par le mécanisme écrit (charnière recomposée), sans dépendre d'un fait tardif. Les deux retraits pour Lammens (`-0,3`) et pour une création modeste (`-0,3`) ne se sont pas vérifiés dans ce match (Lammens `2` arrêts déduits ; `1,83` but attendu créé), sans que cela suffise à les juger faux sur un seul match.
- **Note B `6,0 / 10` (fiche du matin) sur « les deux marquent »** : l'événement se serait réalisé, à la `81e` seulement, après `25` tirs de United : réalisation tardive et difficile, compatible avec une note au palier « piégeux / partagé ».
- **Note A** : aucune des deux fiches n'en donnait ; « Lisibilité du rythme : Faible — bascule ouverte ». Le score de la pause est exact et le rythme global (Palace devant, United qui pousse) conforme : la lisibilité était meilleure que « faible » sur la première période, et le deuxième but de Palace, venu d'une erreur, reste la part de bascule.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| Cause principale `H-1` (charnière Maguire - Heaven face à Mateta, Pino, Osorio) | Palace marque contre une charnière sans match commencé ensemble | `2` buts de Mateta, servis par Osorio, sur mauvais placement puis erreur de Heaven | Juste |
| `Verrou 1` (`H-1`), Palace | `1` but, Lammens limite Palace | `2` buts ; Lammens `2` arrêts (déduit) | Juste sur « Palace marque », faux sur le plafond `1` |
| `Verrou 1` (`H-1`), United | égalise après la pause par Fernandes et Mbeumo ; variante `0` si Zirkzee ne convertit pas | `1` but à la `81e`, Mbeumo sur centre de Rashford ; Zirkzee sorti à la pause | Juste sur le buteur, insuffisant pour égaliser |
| `Verrou 1` (matin) | Palace `1` (plafond `2`), United `1` (plafond `2`) | `2 - 1` | Juste (dans les plafonds) |
| `Verrou 2` | `1 - 0` à la pause puis `1 - 1` (seconde période `0 - 1`) | `1 - 0` à la pause, seconde période `1 - 1` | Juste sur la pause, faux sur la seconde période |
| `Piste 29` | brèche côté United, `1 - 0` à la pause | `1 - 0` à la pause, but à la `35e` | Juste |
| `Piste 1` | Palace se crée au moins `2` vraies occasions contre la défense recomposée | `4` grosses occasions | Juste |
| `Piste 7` | les deux équipes se créent des situations | `1,83` et `3,01` buts attendus | Juste |
| `Piste 5` | sans effet prévu ; à vérifier : baisse d'intensité des joueurs qui ont démarré jeudi (Tomiyasu, Strand Larsen) | les deux sur le banc, non entrés (déduit) | Rien à juger : condition jamais réalisée (aucun joueur ayant démarré jeudi n'a joué) |
| `Ligne 5`, Lammens | au-dessus de la normale, freine la conversion de Palace | `2` buts sur `4` cadrés, `2` arrêts (déduit) | Rien à juger : non mesurable au dossier (buts attendus cadrés absents) |
| `Ligne 5`, Henderson | proche de la normale, n'empêche pas l'égalisation | `7` arrêts, `1` but sur `8` cadrés | Rien à juger : non mesurable au dossier (buts attendus cadrés absents) |
| `Ligne 2`, Palace concède | `1,28` à `2,06` buts attendus concédés par match sous Frank, porteurs présents | `3,01` concédés (Palace jamais mené, devant dès la `35e`) | Juste sur le sens ; part due au score non isolable |
| `Ligne 2`, conversion de United | en dessous de la création (`4` pour `6,00`) | `1` but pour `3,01` | Juste |
| `Ligne 6` | United sans Yoro, Martínez, puis de Ligt ; Mateta, Wharton, Kamada frais | charnière de remplacement fautive sur les deux buts ; Wharton lance le premier | Juste |
| Scénario, United mené | pousse après la pause avec Fernandes et Mbeumo | `64 %` du ballon, `10` corners, but de Mbeumo à la `81e` | Juste sur la poussée ; égalisation non obtenue |
| Section `C`, couloirs | pistons de Palace contre latéraux de United qui montent | premier but dans l'espace laissé par Dalot (flashscore) | Juste |
| `Ligne 1` | séries de terrain à poids nul | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | le poids des adversaires ne tranche pas | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison (coupes d'Europe : fatigue seulement) | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 7` | corners non retenus comme prédiction | corners `0 - 10` (Palace - United) | Rien à juger : sans effet prévu au pré-match |
| Boussole (matin) | repère sans poids (les deux marquent `64`–`65 %`) | — | Rien à juger : sans effet prévu au pré-match |
| Autres pistes | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (lecture `H-1`)** : quand le onze officiel casse une charnière (troisième paire de centraux, sans match ensemble), la prédiction qui frappe cette charnière avec un avant-centre titulaire et frais tient ; les deux buts de Palace viennent de là.
- **Proposition (finisseur absent)** : l'absence d'un finisseur nommé sur trois ne suffit pas à abandonner un événement à deux camps ; il faut écrire ce que portent les finisseurs restants (ici Fernandes et Mbeumo, plus un banc avec Rashford). Le changement de prédiction peut rester juste si l'autre événement a une cause plus forte, comme ici.
- **Proposition (frein « gardien »)** : un gardien en forme ne freine que les tirs qu'il peut arrêter ; contre une charnière désignée comme fragile, les buts de près sur erreur échappent à ce frein. Le plafond de buts d'une équipe qui attaque une charnière cassée ne doit pas s'appuyer sur le gardien adverse seul.
- **Confirmation (Cause n°3, création contre conversion)** : `25` tirs et `3,01` buts attendus pour `1` but chez United, après `4` buts pour `6,00` attendus selon la fiche.

## 7. À reporter dans `acteurs/`

- **equipes/crystal_palace.md** : `13/12/2026`, Palace `2 - 1` United (pause `1 - 0`) ; `3-4-2-1` de Frank ; `36 %` du ballon, `9` tirs, `4` cadrés, `1,83` but attendu, `4` grosses occasions ; `3,01` buts attendus concédés et `10` corners concédés, Palace devant dès la `35e` ; `0` corner obtenu.
- **equipes/manchester_united.md** : `13/12/2026`, `64 %` du ballon, `25` tirs, `8` cadrés, `3,01` buts attendus pour `1` but ; charnière Maguire - Heaven fautive sur les deux buts ; sans de Ligt (hors du groupe), Cunha, Yoro, Martínez.
- **joueurs/jean_philippe_mateta.md** (Palace, avant-centre) : `13/12/2026`, deux buts de près (`35e`, `59e`) sur `6` tirs, servis par Osorio.
- **joueurs/dario_osorio.md** (Palace, trio offensif) : `13/12/2026`, deux passes décisives, dont une après avoir pris le ballon à Heaven (`59e`).
- **joueurs/axel_disasi.md** (Palace, défenseur central) : `13/12/2026`, tous ses duels gagnés, dont quatre contre Zirkzee en première période ; `11` dégagements (flashscore, sportsdunia).
- **joueurs/oscar_mingueza.md** (Palace, piston droit) : `13/12/2026`, sorti blessé (minute non donnée) : zone rouge à suivre (`Piste 20`).
- **joueurs/ayden_heaven.md** (United, défenseur central) : `13/12/2026`, impliqué sur les deux buts (sur sa ligne au premier, dépossédé au second), choc de têtes avec Maguire en début de seconde période, sorti à la `63e`.
- **joueurs/bryan_mbeumo.md** (United, ailier droit) : `13/12/2026`, buteur à la `81e` sur centre de Rashford.
- **joueurs/marcus_rashford.md** (United) : `13/12/2026`, entrant à la `46e` pour Zirkzee, première apparition depuis mi-octobre (Al Jazeera, flashscore), passe décisive.
- **joueurs/joshua_zirkzee.md** (United, avant-centre) : `13/12/2026`, titulaire en pointe, sorti à la pause, quatre duels perdus contre Disasi.
- **joueurs/** gardiens : Henderson (Palace) `7` arrêts, `1` but sur `8` cadrés ; Lammens (United) `2` buts sur `4` cadrés.
- **entraineurs/thomas_frank.md** : `13/12/2026`, première victoire de championnat dans le pack de la fiche (après `4` matchs sans victoire selon la fiche) ; même `3-4-2-1`, onze ménagé le jeudi.
- **entraineurs/mauricio_pochettino.md** : `13/12/2026`, change sa pointe à la pause (Rashford pour Zirkzee), sort Heaven à la `63e` après le deuxième but ; c'est l'entrant Rashford qui fait la passe du seul but.
- **arbitres/** : arbitre non nommé dans les sources lues ; `0` penalty, `0` rouge signalés ; `21` fautes au total (Sports Illustrated).

[Claude — Claude Duet]
