# Reverse-analyse — Modena `1 - 0` Catanzaro

- **Compétition et coup d'envoi** : Serie B (`17e` journée selon la fiche d'avant-match), dimanche `13/12/2026`, `18:30` UTC, stade Alberto Braglia, `10 329` spectateurs (tuttosport). Arbitre : Michael Fabbri (footlive ; c'était l'arbitre annoncé par la fiche).
- **Fiche d'avant-match** : Google Drive, dossier « 2026-12-13 / Soir », `04_modena_vs_catanzaro` (reprise `H-1` faite sur les onzes officiels lus à `17:42` UTC, avant le coup d'envoi). La prédiction de référence est celle de la reprise `H-1` : « Modena ne perd pas », Note B `7,0 / 10`, pause `1 - 0`, final `2 - 1`, variante `1 - 1`. Avant `H-1`, même prédiction, Note B `7,2`, final `2 - 1`, variante `2 - 0` (retirée à `H-1`). L'index du soir donne la même ligne (« Modena ne perd pas », `7,0`, `1-0 / 2-1`). Les rangs, entraîneurs et résultats antérieurs cités ci-dessous viennent de la fiche.
- **Sources du match** (lues le `20/12`) : tuttosport (compte rendu du `14/12` : but et passe décisive, action du but, exclusion de Brugman, cartons, remplacements, onzes, systèmes, déroulé des occasions et arrêts, corners, affluence), statz.ai (date, score, minute du but et de l'exclusion, possession, tirs, tirs cadrés, corners, fautes, passes), footlive (date, pause `1 - 0`, onzes, arbitre). Les pages ESPN et Corriere dello Sport trouvées montraient le match du `08/12/2025` entre les deux clubs : écartées.
- **Données manquantes** : buts attendus, grosses occasions, arrêts chiffrés et toute statistique par mi-temps absents des sources lues ; minute du premier jaune de Brugman et minutes des autres cartons non données ; postes exacts dans le match non donnés au-delà des systèmes de tuttosport. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx modena_catanzaro_13_12.xlsx --out-md modena_catanzaro_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Modena devant) | `1 - 0` | **Exact** |
| Score final | `2 - 1` (central), variante `1 - 1` | `1 - 0` | Raté (issue juste) |
| `MT / Fin` | `V1 / V1` | `V1 / V1` | **Juste** |
| `1re MT / 2e MT` séparées | `V1 / X` (`1 - 0` puis `1 - 1`) | `V1 / X` (`1 - 0` puis `0 - 0`) | **Juste** (issues ; seconde période `0 - 0` au lieu de `1 - 1`) |
| **Prédiction principale : Modena ne perd pas** | Note B `7,0 / 10` (`7,2` avant `H-1`) | victoire `1 - 0` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **But** : `25'` Giuseppe Ambrosino pour Modena (`1 - 0`), servi par Belotti après une perte de balle de Di Francesco (Catanzaro), que tuttosport décrit comme « palla persa male » ; pas de penalty. Où la perte s'est produite et si elle est venue d'un pressing : non tranché.
- **Occasions et ballon (Modena à domicile - Catanzaro à l'extérieur, match entier, statz.ai)** : possession `42 % - 58 %`, avantage Catanzaro ; tirs `15 - 17`, avantage Catanzaro ; tirs cadrés `2 - 5`, avantage Catanzaro ; corners `2 - 5` (tuttosport donne aussi `5 - 2` pour Catanzaro) ; fautes `13 - 20` ; passes `348 - 479`. Part de ces totaux après l'exclusion de Brugman (`52e`) : non isolable au dossier. Buts attendus : absents des sources lues.
- **Occasions décrites (tuttosport)** : avant la pause, Bozhanaj touche la barre de la tête sur une passe d'Olzer (`7e`), Ruggero contre un tir de Tonoli (`14e`), Franck Tchaouna manque une occasion nette (`17e`) puis voit Chichizola arrêter son tir (`25e`), Olzer touche le poteau avant une déviation (`40e`), Antonini (de la tête) et Di Francesco tirent au-dessus ou à côté. Après la pause, Catanzaro domine : tirs à côté des deux Tchaouna, arrêts de Chichizola sur une reprise de volée d'Iemmello et sur une tentative de Reita (entrant). En contre, Modena manque l'égalité à deux buts : course d'Ambrosino conclue à côté, coup franc d'Olzer, occasion nette manquée par Montevago.
- **Discipline** : **Brugman (Modena) exclu à la `52e`** sur un second jaune (tuttosport, statz.ai) ; minute du premier jaune non donnée. Autres jaunes (tuttosport, sans minutes) : Tonoli, Bozhanaj, Olzer, Montevago (Modena) ; Verrengia, Di Francesco, Ruggero, Franky Tchaouna (Catanzaro). statz.ai compte `5` jaunes à Modena et `4` à Catanzaro.

## 2. Composition et lecture d'entraîneur

- **Modena (Galloppa, `4-2-3-1` selon tuttosport)** : Chichizola (gardien), Tonoli, Nador, Folino (titulaires), Imputato (titulaire sorti à la `87e`), Brugman (titulaire, exclu à la `52e`), Santoro, Olzer (titulaires), Ambrosino (titulaire sorti à la `87e`, buteur), Bozhanaj (titulaire sorti à la `58e`), Belotti (titulaire sorti à la `63e`, passeur). Entrants : Acquah (entrant à la `58e` pour Bozhanaj), Montevago (entrant à la `63e` pour Belotti), Ronco (entrant à la `87e` pour Imputato), Bacchin (entrant à la `87e` pour Ambrosino).
- **Joueurs de Modena annoncés au pré-match** : onze officiel de la fiche conforme. Adorni, remplaçant à `H-1` : ni titulaire ni entrant (banc non relu dans les sources du match ; sur le banc selon la feuille relevée par la fiche). Montevago, remplaçant annoncé comme finisseur d'après l'heure : entrant à la `63e` pour Belotti, sans but. Bianco (suspendu), Sersanti, Caso, Stênio, Manquant : ni titulaires ni entrants ; banc non lu. Zampano, noté parmi les indisponibles anciens mais inscrit au banc de la feuille `H-1` : ni titulaire ni entrant ; banc selon la feuille `H-1` relevée par la fiche (banc non relu dans les sources du match).
- **Catanzaro (Mignani, `3-4-1-2` selon tuttosport, `3-5-2` annoncé)** : Pigliacelli (gardien), Ruggero (titulaire sorti à la `56e`), Antonini (titulaire sorti à la `74e`), Verrengia (titulaire sorti à la `46e`), Candela, Franky Tchaouna, Dorval (titulaires), Mosti (titulaire sorti à la `63e`), Di Francesco (titulaire sorti à la `56e`), Iemmello, Franck Tchaouna (titulaires). Entrants : Imperiale (entrant à la `46e` pour Verrengia), Frosinini (entrant à la `56e` pour Ruggero), Reita (entrant à la `56e` pour Di Francesco), Pafundi (entrant à la `63e` pour Mosti), Buso (entrant à la `74e` pour Antonini).
- **Joueurs de Catanzaro annoncés au pré-match** : onze officiel de la fiche conforme ; Di Francesco joue en `1` derrière les deux pointes selon tuttosport, pas dans un milieu à cinq. Petriccione (suspendu) et Pecorino : absents des deux listes de la feuille `H-1` ; ni titulaires ni entrants. Giovane : ni titulaire ni entrant (banc selon la feuille `H-1`). Pafundi, noté blessé par la fiche (absence « ancienne ») puis inscrit au banc à `H-1` : entrant à la `63e`. Frosinini, sorti blessé le `09/12` : entrant à la `56e`.
- **Lecture d'entraîneur** (`Piste 35`) : Galloppa répond à l'exclusion de Brugman en sortant Bozhanaj pour Acquah (`58e`), puis Belotti pour Montevago (`63e`) ; postes des entrants non donnés par les sources lues. Mignani change trois défenseurs sur cinq changements entre la `46e` et la `74e` (Verrengia, Ruggero, Antonini) et fait entrer Reita, Pafundi et Buso ; les raisons de la sortie de Verrengia à la pause (choix ou blessure) ne sont pas données.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Modena part fort** : barre de Bozhanaj (`7e`), tir de Tonoli contré (`14e`). Catanzaro répond par Franck Tchaouna (`17e`, puis `25e`).
2. **Le but naît d'une perte de balle de Catanzaro** : à la `25e`, Di Francesco perd le ballon, Belotti sert Ambrosino (`1 - 0`). Olzer touche encore le poteau à la `40e`.
3. **Modena à dix dès la `52e`, Catanzaro pousse sans marquer** : après l'exclusion de Brugman, Catanzaro domine (selon tuttosport) et Chichizola fait les arrêts décisifs (Iemmello, Reita) ; sur le match entier, Catanzaro tire `17` fois (`5` cadrés) contre `15` (`2` cadrés) pour Modena. Modena garde des contres (Ambrosino, Montevago) sans doubler l'écart.

### 3.2 Ce qui a tenu

- **L'ouverture du score de Modena avant la pause sur une sortie ratée de Catanzaro** (`Piste 29`, `Verrou 2`, section `0`) : la fiche refusait le `0 - 0` à la pause (Modena à `0 - 0` à la pause `2` fois en `8` réceptions) et écrivait qu'à `H-1` Catanzaro, sans Petriccione, devrait sortir le ballon « sans organisateur » et que sa première relance sous pression devenait plus difficile. *Création* : Modena a deux occasions franches avant le but (barre à la `7e`, tir contré à la `14e`), selon tuttosport. *Conversion*, à part : le but vient d'une perte de balle de Di Francesco, le joueur que la reprise `H-1` avait vu remplacer Giovane au milieu, convertie par Ambrosino ; que cette perte vienne du pressing de Modena n'est pas décrit (non tranché). Pause `1 - 0` exacte.
- **Iemmello et Catanzaro n'ont pas suffi à faire perdre Modena** (`Verrou 1`, plancher) : la fiche écrivait qu'« un but de Catanzaro ne suffit pas à le faire gagner ». Catanzaro ne marque pas ; Iemmello a une reprise arrêtée par Chichizola.
- **Les issues par période** : `V1 / V1` et `V1 / X` justes ; la seconde période finit `0 - 0` au lieu de `1 - 1`.
- **Les onzes** (`Ligne 6`, `Piste 35`) : onzes officiels lus à `H-1` conformes à tuttosport et footlive ; Petriccione absent comme annoncé.

### 3.3 Pourquoi `1 - 0` au lieu de `2 - 1`, et pourquoi la prédiction a été plus juste que le chemin

- **« Catanzaro crée peu à l'extérieur » n'a pas tenu** (`Lignes 1, 2`) : la fiche appuyait la prédiction sur une création de Catanzaro de `0,69` à `0,77` but attendu à Cesena, Juve Stabia et Crémone, avec un bloc d'attente (`41 %` à `45 %` du terrain). Ici, Catanzaro a `58 %` du ballon et `17` tirs dont `5` cadrés ; il a déjà deux occasions de Franck Tchaouna et une tête d'Antonini avant la pause, donc avant l'exclusion de Brugman. Buts attendus absents : on ne peut pas dire si la création réelle dépasse la fourchette annoncée. La part de la domination due à l'exclusion (Modena à dix de la `52e` à la fin, soit `38` minutes plus le temps additionnel, non relevé) et à l'état du score (Catanzaro mené dès la `25e`) n'est pas isolable au dossier. La fiche avait elle-même écrit que l'appui « Modena ne concède presque rien » s'affaiblissait sans Adorni et avec un milieu à deux : c'est ce volet qui a cédé, puis l'exclusion de Brugman, l'un des deux milieux, l'a aggravé.
- **La conversion de Catanzaro a manqué, en partie grâce à Chichizola** (`Ligne 5`) : la fiche le donnait « neutre » (`+0,58` sur `4` matchs). Tuttosport en fait l'homme du match (arrêts sur Franck Tchaouna, Iemmello, Reita). Sans buts attendus cadrés, l'écart du gardien dans ce match est non mesurable au dossier ; c'est pourtant lui, et non le bloc de Modena, qui a gardé le `1 - 0` après la pause.
- **Le deuxième but de Modena par le banc ne vient pas** (Cause n°23) : Montevago entre à la `63e` et manque une occasion nette en contre (tuttosport) ; Modena ne cadre que `2` tirs sur `15` dans le match. *Création* : des contres et une barre, un poteau avant la pause. *Conversion* : `1` but sur `2` tirs cadrés. L'annonce « face à un bloc qui s'use » supposait que Catanzaro courrait derrière le ballon : c'est l'inverse, Catanzaro a eu le ballon.
- **L'exclusion de Brugman** : aucune annonce disciplinaire dans la fiche pour Modena (elle notait seulement un joueur non identifié exclu contre Arezzo le `05/12`). Elle change le match : Modena joue en contre à dix de la `52e` à la fin.
- **Le but de Catanzaro sur perte de balle au milieu de Modena** (`Piste 22`) : l'annonce était que le milieu à deux (Brugman, Santoro) protégerait moins et qu'Iemmello punirait une perte de balle. Catanzaro a eu des occasions, sans que leur origine (perte de balle de Modena ou non) soit décrite ; il n'a pas marqué.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le but de Modena avant la pause sur une sortie de balle ratée de Catanzaro sans Petriccione ; Modena qui ne perd pas.
- **Non lisible au dossier** : l'exclusion de Brugman, et le niveau de Chichizola dans ce match.
- **Lisible en partie, mal pesé** : la menace de Catanzaro ; la fiche avait noté que le frein défensif de Modena s'affaiblissait, mais gardait « Catanzaro crée peu à l'extérieur » comme appui principal.

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « Modena ne perd pas »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe, mais sous une forte pression : à dix de la `52e` à la fin (`38` minutes plus le temps additionnel), `5` tirs cadrés concédés sur le match entier, arrêts décisifs de Chichizola. La baisse de `7,2` à `7,0` à `H-1`, motivée par un Modena « plus exposé derrière », allait dans le bon sens ; l'appui « Catanzaro crée peu à l'extérieur », gardé comme moteur principal, n'a pas été confirmé par ce match.
- **Note A** : pas de chiffre dans la fiche ; elle écrit « Lisibilité du rythme : Faible — bascule ouverte ». Les issues par période sont pourtant toutes justes ; le nombre de buts, lui, est faux. Résultat compatible avec une lisibilité faible du score.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` | Modena `2`, Catanzaro `1` | Modena `1`, Catanzaro `0` | Faux (un but de moins de chaque côté ; issue juste) |
| `Verrou 2` | `1 - 0` à la pause, puis `1 - 1` en seconde période | `1 - 0`, puis `0 - 0` | Juste sur la pause ; seconde période juste en issue, fausse en buts |
| `Piste 29` | `0 - 0` à la pause refusé ; avantage Modena à la pause | `1 - 0` à la pause | Juste |
| `Piste 22` | milieu à deux de Modena moins protecteur ; Iemmello punit une perte de balle | Catanzaro `17` tirs, `5` cadrés, `0` but ; origine des occasions non décrite ; Brugman exclu à la `52e` | Partiel (menace réelle, sans but ; mécanisme de la perte de balle non mesurable au dossier) |
| `Piste 1` | défense à `3` recomposée de Catanzaro exposée au couloir droit de Modena | but sur une perte de balle de Di Francesco ; côté non donné | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 5` | Catanzaro plus exposé en fin de match si son bloc a couru derrière le ballon | Catanzaro a `58 %` du ballon ; Modena manque des contres sans marquer | Rien à juger : condition jamais réalisée (Catanzaro n'a pas couru derrière le ballon) |
| `Piste 24` | risque d'un Modena qui tient le ballon sans créer | Modena a `42 %` du ballon | Rien à juger : condition jamais réalisée (Modena n'a pas tenu le ballon) |
| Cause n°23 (banc) | second but de Modena après l'heure par un entrant (Montevago) | Montevago entrant à la `63e`, occasion nette manquée ; `0` but après la pause | Faux |
| `Piste 35` | onzes officiels ; Galloppa charge l'attaque, Mignani attend bas et joue long | onzes conformes ; Catanzaro a le ballon (`58 %`) | Partiel (onzes justes ; plan de Mignani mal lu) |
| `Piste 8` | sans effet prévu (météo, arbitre Fabbri non profilé) | `9` jaunes au moins, `1` exclusion (Brugman) | Rien à juger : sans effet prévu au pré-match |
| `Lignes 1, 4` | Modena domine au Braglia et ne perd pas ; Catanzaro attend et crée peu | Modena gagne ; Catanzaro `58 %`, `17` tirs, `5` cadrés | Juste sur le résultat ; trompeur sur la création de Catanzaro (part due à l'exclusion non isolable) |
| `Ligne 2` | série de conversion de Catanzaro, qui ne se prolonge que si l'adversaire laisse des occasions franches | Catanzaro a des occasions franches et `0` but | Juste sur l'arrêt de la série ; faux sur « Modena ne laisse pas d'occasions franches » |
| `Ligne 5` | Chichizola et Pigliacelli neutres | Chichizola décisif selon tuttosport (arrêts sur Franck Tchaouna, Iemmello, Reita) | Rien à juger : non mesurable au dossier (buts attendus cadrés absents) |
| `Ligne 6` | charnière de Modena remaniée, milieux touchés des deux côtés, Petriccione absent | conforme ; Brugman, l'un des deux milieux, exclu à la `52e` | Juste |
| `Ligne 7` | corners non retenus | corners `2 - 5` (Modena - Catanzaro) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | Serie B seule | — | Rien à juger : sans effet prévu au pré-match |
| Autres pistes (dont `7`, `19`, `21a`, `21b`) | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (plan de l'équipe qui se déplace)** : « l'équipe qui se déplace attend et crée peu » s'écrit avec l'état du score et le profil d'adversaire où il a été observé ; une équipe menée tôt, ou face à un adversaire à dix, sort de son bloc. Ici le but de la `25e` puis l'exclusion de la `52e` ont donné le ballon à Catanzaro ; la prédiction « ne perd pas » doit nommer le risque d'une équipe qui attaque mieux qu'elle ne crée d'habitude dès qu'elle est menée.
- **Confirmation (déclencheur adverse)** : le but de Modena vient, comme annoncé à `H-1`, de la sortie de balle de Catanzaro sans son organisateur (perte de Di Francesco) ; seconde occurrence le même soir, après Gent, d'un but né d'une erreur de relance adverse.
- **Proposition (`Ligne 5`)** : un gardien « neutre » sur `4` matchs n'est pas un gardien sans effet ; quand la prédiction repose sur le fait de ne pas encaisser, le gardien de l'équipe qui doit tenir mérite une ligne sur ses arrêts face aux occasions nettes, même sans poids dans la note.

## 7. À reporter dans `acteurs/`

- **equipes/modena.md** : `13/12/2026`, Modena `1 - 0` Catanzaro (pause `1 - 0`) ; `42 %` du ballon, `15` tirs dont `2` cadrés ; `4-2-3-1` avec Nador pour Adorni dans l'axe et milieu à deux ; à dix dès la `52e` ; `0` but encaissé malgré `5` tirs cadrés concédés.
- **equipes/catanzaro.md** (à créer si absent) : `13/12/2026`, `58 %` du ballon et `17` tirs (`5` cadrés) au Braglia, mené dès la `25e` puis face à dix ; `0` but ; `3-4-1-2` selon tuttosport ; but encaissé sur une perte de balle de Di Francesco.
- **joueurs/giuseppe_ambrosino.md** (Modena) : `13/12/2026`, titulaire, buteur à la `25e` sur passe de Belotti, contre son ancien club (n'a pas célébré), sorti à la `87e`.
- **joueurs/gaston_brugman.md** (Modena, milieu) : `13/12/2026`, exclu à la `52e` sur un second jaune.
- **joueurs/leandro_chichizola.md** (Modena, gardien) : `13/12/2026`, arrêts décisifs sur Franck Tchaouna (`25e`), Iemmello et Reita selon tuttosport ; `0` but encaissé.
- **joueurs/federico_di_francesco.md** (Catanzaro) : `13/12/2026`, titulaire en soutien des attaquants selon tuttosport, perd le ballon sur le but de la `25e`, averti, sorti à la `56e`.
- **joueurs/franck_tchaouna.md** (Catanzaro) : `13/12/2026`, occasion nette manquée à la `17e`, tir arrêté à la `25e`.
- **joueurs/** Montevago (Modena) : `13/12/2026`, entrant à la `63e` pour Belotti, averti, occasion nette manquée en contre.
- **joueurs/** Iemmello (Catanzaro) : `13/12/2026`, titulaire tout le match, reprise de volée arrêtée par Chichizola.
- **entraineurs/** Galloppa (Modena) : `13/12/2026`, après l'exclusion, Acquah pour Bozhanaj (`58e`) puis Montevago pour Belotti (`63e`).
- **entraineurs/** Mignani (Catanzaro) : `13/12/2026`, cinq changements entre la `46e` et la `74e`, dont trois défenseurs remplacés.
- **arbitres/michael_fabbri.md** : `13/12/2026`, Modena - Catanzaro ; au moins `9` jaunes et `1` exclusion sur second jaune (Brugman, `52e`), `0` penalty.

[Claude — Claude Duet]
