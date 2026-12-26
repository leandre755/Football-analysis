# Reverse-analyse — Vitória de Guimarães `2 - 1` Alverca

- **Compétition et coup d'envoi** : Liga Portugal (`14e` journée), dimanche `13/12/2026`, `18:00` UTC, Estádio D. Afonso Henriques. Arbitre : António Nobre (365scores ; conforme à la fiche). Entraîneurs : **Álvaro Pacheco** (Guimarães, premier match, selon BeSoccer, A Bola et Flashscore) et Sérgio Ferreira (Alverca, selon BeSoccer et A Bola).
- **Fiche d'avant-match** : Google Doc `01_guimaraes_vs_alverca`, dossier Drive « 2026-12-13 / Soir » ; écrite vers `16:50` UTC, relue à `16:54` UTC (note `6,5` → `6,3`), puis **mise à jour `H-1` vers `17:35` UTC** avec les onzes officiels (Flashscore, `17:20` UTC). La version de référence est cette mise à jour, datée **avant** le coup d'envoi : « **3 buts ou moins dans le match** », Note B `6,3 / 10`, pause `0 - 1`, fin `1 - 1`. La version d'origine (avant relecture) portait la même prédiction et les mêmes scores, avec une note de `6,5`. L'INDEX du soir donne la même ligne (« 3 buts ou moins », `6,3`, `0-1 / 1-1`). Les rangs, chiffres et citations d'avant-match ci-dessous viennent de la fiche.
- **Sources du match** (lues le `20/12/2026`) : 365scores (pause, buts, passes décisives, buts attendus, tirs, tirs cadrés, possession, corners, cartons, arbitre), BeSoccer (`/lineups` : onzes, systèmes, remplacements, avertissements sans minute, bancs, entraîneurs), A Bola (compte rendu du `13/12/2026`, `20:34` : actions des buts, changement de système d'Alverca à la pause, citations des deux entraîneurs), Flashscore (compte rendu : actions des buts, premier tir de Guimarães en seconde période à la `80e`), DNoticias (`09/12/2026` : nomination de Pacheco et départ de Margarido officialisé le lundi `07/12`). Date du `13/12/2026` vérifiée sur chaque page ; les pages ESPN proposées par la recherche renvoyaient à d'anciens Guimarães – Alverca et n'ont pas été utilisées.
- **Données manquantes** : fautes (365scores affiche des totaux de saison) ; minutes des avertissements sauf Isaac James ; arrêts des gardiens ; grosses occasions ; découpage par mi-temps des tirs, des buts attendus et de la possession. Passe décisive du but d'Alverca : Chiquinho selon 365scores, alors qu'A Bola et Flashscore décrivent une reprise de Dawda Camara après un tir de Matheus França sur le poteau (non tranché). Paires des remplacements de la `76e` de Guimarães (Alan, Jakupović pour Ndoye, Samu) : non tranchées (BeSoccer ne les lie pas ; A Bola dit seulement que Samu sort « à un quart d'heure de la fin »). La collecte n'est donc **pas complète** au sens de `05`. Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx guimaraes_alverca_13_12.xlsx --out-md guimaraes_alverca_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (Alverca devant), variante `0 - 0` | `2 - 0` (Guimarães devant) | Raté |
| Score final | `1 - 1` | `2 - 1` | Raté |
| `MT / Fin` | `V2 / X` | `V1 / V1` | Raté |
| `1re MT / 2e MT` séparées | `V2 / V1` (`0 - 1` puis `1 - 0`) | `V1 / V2` (`2 - 0` puis `0 - 1`) | Raté (inversé) |
| **Prédiction principale : 3 buts ou moins dans le match** | Note B `6,3 / 10` | `3` buts | **RÉUSSITE** (marge nulle) |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (score recalculé à chaque but) : `10'` Gonçalo Nogueira pour Guimarães (`1 - 0`), frappe de loin du pied droit **déviée par Julián Martínez**, qui trompe Matheus Mendes (A Bola, Flashscore). `37'` Samu pour Guimarães (`2 - 0`) : Gustavo Silva récupère le ballon à droite et lance l'action (A Bola), Gonçalo Nogueira sert Samu d'une passe en une touche (Flashscore ; passe décisive confirmée par 365scores). `52'` Dawda Camara pour Alverca (`2 - 1`), de près, après un tir de Matheus França sur le poteau ; Flashscore précise qu'un pied de Strata le remet en jeu. `0` penalty mentionné.
- **Occasions et ballon (Guimarães à domicile - Alverca à l'extérieur, match entier, 365scores)** : buts attendus `0,71 - 1,37`, avantage Alverca ; tirs `9 - 12`, avantage Alverca ; tirs cadrés `4 - 4` ; possession `44 % - 56 %`, avantage Alverca ; corners `5 - 3`, avantage Guimarães. Selon Flashscore, le premier tir de Guimarães en seconde période arrive à la `80e`. Part de ces totaux par mi-temps : non isolable au dossier.
- **Discipline** : avertissements (BeSoccer, sans minute) : Borevković, Samu, Ndoye (Guimarães) ; Sergi Gómez, Isaac James (Alverca), ce dernier à la `90+6e` selon 365scores. **Carton rouge** à Matija Mitrović (Guimarães) à la `90+7e` (365scores, BeSoccer), à `2 - 1` : BeSoccer le place sur le banc sans marque d'entrée (joueur non entré, **déduit**), sans effet sur le jeu.

## 2. Composition et lecture d'entraîneur

- **Guimarães (Álvaro Pacheco, `4-2-3-1` selon BeSoccer)** : Zych (gardien, titulaire) ; Strata, Borevković, Sidibé, Tomás Rodrigues (titulaires) ; Doucet, Gonçalo Nogueira (titulaires, Nogueira buteur et passeur) ; Gustavo Silva (titulaire), Samu (capitaine, titulaire sorti à la `76e`, buteur), Oumar Camara (titulaire sorti à la `66e`) ; Ndoye (titulaire sorti à la `76e`). Entrants : Miguel Nogueira (entrant à la `66e` pour Oumar Camara) ; Alan et Jakupović (entrants à la `76e` pour Ndoye et Samu, paires non tranchées). Banc sans entrer (BeSoccer) : Castillo, Balieiro, Maga, Kebdani, Mosquera, Rivas, Telmo Arcanjo, Andersson ; Mitrović (banc, exclu à la `90+7e`).
- **Joueurs de Guimarães annoncés au pré-match** : le onze officiel de la mise à jour `H-1` est le onze réel, aux onze mêmes noms. **Jakupović**, hors du onze, attendu comme entrant (« fait entrer son banc (Jakupović s'il y est) ») : entrant à la `76e` (pour Ndoye ou Samu, non tranché). **Telmo Arcanjo**, prévu par FotMob : banc sans entrer. **Beni** : absent des deux listes. **João Mendes, Francisco Dias, Gui** (absents) : absents des deux listes. **Furtado** (gardien remplacé par Zych) : absent des deux listes.
- **Alverca (Sérgio Ferreira, `3-4-3` selon BeSoccer, puis défense à deux centraux à la pause selon A Bola et Flashscore)** : Matheus Mendes (gardien, titulaire) ; Sergi Gómez (capitaine), Julián Martínez (titulaire sorti à la `46e`), Baseya ; Davy Gui, Ian Luccas (titulaire sorti à la `61e`), Isaac James, Spencer (titulaire sorti à la `76e`) ; Chiquinho (titulaire sorti à la `84e`), Dawda Camara (titulaire, buteur), Figueiredo (titulaire sorti à la `46e`). Entrants : Matheus França (entrant à la `46e` pour Julián Martínez), Vidigal (entrant à la `46e` pour Figueiredo), Rayan Lucas (entrant à la `61e` pour Ian Luccas), Tamarit (entrant à la `76e` pour Spencer), Vivaldo Semedo (entrant à la `84e` pour Chiquinho ; « Vivaldo » chez BeSoccer). Banc sans entrer : Jhonatan, Bojang, Chissumba, Jemide, Kassari, Vasco Moreira, Merheg. Les paires viennent de l'ordre BeSoccer (attribution par minute) et, pour la `46e`, d'A Bola.
- **Joueurs d'Alverca annoncés au pré-match** : le onze officiel de la mise à jour `H-1` est le onze réel. **Vidigal** et **Vivaldo Semedo**, hors du onze : entrants (à la `46e` pour Figueiredo, à la `84e` pour Chiquinho). **Meupiyou, Sabit Abdulai** (absents anciens) : absents des deux listes. Entraîneur « non confirmé » par la fiche : Sérgio Ferreira.
- **Lecture d'entraîneur** (section `0`, `Piste 35`) : **erreur majeure sur l'entraîneur de Guimarães**. La fiche range « Margarido sur le banc » parmi le « sûr » et appuie sa Ligne 1 sur « un trait de style de Guimarães, porté par son entraîneur », Margarido, avec une citation du `05/12`. Or le départ de Margarido est officialisé le lundi `07/12`, et Pacheco est nommé le `09/12` (DNoticias), soit quatre jours avant le match ; ce match est son premier. L'information était publique avant le coup d'envoi ; elle a été manquée parce que la fiche s'appuyait sur une presse du pack datée des `04` et `05/12`. Les onzes, eux, étaient justes ; Pacheco avait dit le `12/12` qu'il ne changerait « pas beaucoup de choses » contre Alverca (titre d'A Bola lu dans la recherche, article non ouvert).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Guimarães marque deux fois avant la pause avec peu d'occasions** : un tir de loin dévié à la `10e`, puis une récupération haute de Gustavo Silva à droite conclue par Samu à la `37e`. Sur le match entier, Guimarães ne produit que `0,71` but attendu sur `9` tirs : les deux buts valent plus que la qualité moyenne de ses tirs, le premier passant par une déviation.
2. **Alverca a le ballon sans percer en première période** : selon Ferreira (A Bola), son équipe « avait la possession mais sans intention » ; Pacheco parle d'une première mi-temps « de haute intensité » qui n'a pas laissé de temps à Alverca. Possession du match entier `44 % - 56 %` (Guimarães - Alverca) ; part de la première mi-temps non isolable au dossier.
3. **Alverca change à la pause et revient** : entrée de Matheus França et de Vidigal, abandon de la défense à trois ; à la `52e`, França frappe sur le poteau, Camara reprend (`2 - 1`). A Bola décrit une vague de pressing « très forte » d'Alverca ; Guimarães ne tire plus avant la `80e` (Flashscore). Alverca finit avec `12` tirs et `1,37` but attendu, Guimarães tient le `2 - 1`.

### 3.2 Ce qui a tenu

- **Le total de buts** (prédiction principale) : `3` buts, exactement le plafond. *Création*, match entier : `0,71 + 1,37 = 2,08` buts attendus, `21` tirs au total, `8` cadrés. *Conversion*, à part : Guimarães marque `2` buts pour `0,71` but attendu (dont un tir dévié), Alverca `1` pour `1,37`. Le plafond tient parce que la création totale est restée modérée ; le partage des buts entre les deux équipes est l'inverse du scénario.
- **Le refus de prolonger les deux tendances de finition** (`Piste 11 / 21b`, Ligne 2) : la fiche avait retiré tout poids à la « panne » de Guimarães et à la « réussite » d'Alverca, faute de comment écrit. Les deux se sont inversées sur ce match (Guimarães au-dessus de sa création, Alverca en dessous) : ne pas les prolonger était juste.
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : deux buts avant la pause ; le refus tenait. Le côté annoncé (Alverca qui marque avant la pause) est faux (voir 3.3).
- **Alverca marque une fois, pas zéro** (`Verrou 1`, « pas `0` : Alverca n'a été muet dehors que contre Porto et Benfica ») : `1` but. Le comment écrit au `H-1` (« il vient d'un centre de Spencer ou d'une course de Camara ») est en partie retrouvé par le buteur (Camara), mais le but naît d'un rebond sur le poteau après le tir d'un entrant de la pause, sous un autre système (défense à deux centraux), ce que la fiche n'avait pas lu.
- **Les onzes** (`Ligne 6`, mise à jour `H-1`) : conformes des deux côtés.

### 3.3 Pourquoi `2 - 0` à la pause au lieu de `0 - 1`, et pourquoi le scénario est inversé

- **Le moteur de Guimarães avait changé de porteur** (`Ligne 1`, section `0`, `Piste 35`) : la fiche lisait un « trait de style » de Guimarães, « porté par son entraîneur » (pressing haut, ballon dans le camp adverse, Margarido). Margarido était parti depuis le `07/12`. Avec Pacheco, Guimarães n'a pas eu le ballon (`44 %`) mais a pressé fort en première période, selon les deux entraîneurs, et marqué sur une récupération haute (Gustavo Silva, `37e`). La règle de la méthode qui dit qu'un nouvel entraîneur peut faire disparaître un trait de style s'appliquait, et la `Piste 7` (nouvel entraîneur) aurait dû être activée : la fiche l'a classée « sans effet prévu » parce qu'elle ne voyait pas le changement.
- **« Guimarães a le ballon »** (scénario, Ligne 1, Section `C`) : faux sur le match entier (`44 %`). La part de la possession d'Alverca due à l'état du score (mené `0 - 2` dès la `37e`) est non isolable au dossier ; Ferreira dit qu'Alverca avait déjà le ballon en première période.
- **Le but d'Alverca avant la pause** (`Piste 29`, `Verrou 2`) : la fiche le fondait sur une série (Alverca marque avant la pause dans ses `3` déplacements hors podium) dont elle disait elle-même : « Le moteur de cette série n'est pas visible dans le pack ». Une série sans moteur a servi à placer un score de pause : c'est ce score qui tombe.
- **Le plafond de Guimarães à `1`** (`Verrou 1`) : écrit « faute de finisseur prouvé » ; Guimarães marque deux fois, par deux milieux (Gonçalo Nogueira, Samu), sur un tir dévié et sur une récupération haute, avec `0,71` but attendu au total. La fiche avait relevé « aucun but sur coup de pied arrêté » et une finition de jeu courant faible ; elle n'avait pas nommé les déclencheurs hors création pure (déviation, récupération haute), ni les milieux comme finisseurs.
- **Le changement d'Alverca à la pause** : aucune annonce ne couvrait un changement de système d'Alverca ; c'est lui qui précède le but de la `52e` et la poussée de la seconde période (`Piste 19` n'avait de volet que pour « Guimarães mené », jamais réalisé ; aucun volet « Guimarães mène »).
- **La marge nulle** : à `2 - 1` dès la `52e`, avec Alverca qui pousse (A Bola : il « a failli égaliser ») et Guimarães qui s'est approché d'un troisième but (Tomás Rodrigues, Gustavo Silva), un quatrième but aurait fait tomber la prédiction ; il n'est pas venu.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : un total de buts contenu (création modérée des deux côtés) ; les onzes.
- **Lisible et manqué** : le changement d'entraîneur de Guimarães, public depuis le `07/12` et le `09/12`.
- **Hasard en partie** : le premier but sur un tir dévié ; le but d'Alverca sur un rebond de poteau.
- **Non tranché** : le côté de l'action du but d'Alverca (le duel Spencer – Tomás Rodrigues n'est pas décrit) ; la répartition de la possession par mi-temps.

## 4. Ce que la note aurait dû dire

- **Note B `6,3 / 10` sur « 3 buts ou moins »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe avec une marge nulle et dépend de l'absence de quatrième but dans les `38` dernières minutes, temps additionnel non compté. Ses causes écrites reposaient en partie sur un entraîneur parti : la note restait proche de la fréquence habituelle (apport `-0,5`, « notre lecture n'ajoute rien »), ce qui limitait le dommage. Avec le changement d'entraîneur vu, l'irrégularité aurait dû être plus forte (Piste 7, trait de style non garanti).
- **Lisibilité (« Faible — bascule ouverte », aucune Note A chiffrée)** : juste. Pause, score final, chemin et ordre des buts sont tous faux.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Guimarães | `1` but, pas `2`, faute de finisseur prouvé | `2` buts (Gonçalo Nogueira, tir dévié ; Samu sur récupération haute), `0,71` but attendu | Faux |
| `Verrou 1`, Alverca | `1` but, pas `2`, pas `0` | `1` but (Camara, `52e`) | Juste sur le compte ; mécanisme (Spencer ou course de Camara) en partie : buteur Camara, but sur rebond de poteau après le changement de système |
| `Verrou 2` (scénario) | `0 - 1` à la pause, puis `1 - 1` | `2 - 0` à la pause, `0 - 1` en seconde période | Faux (inversé) |
| Variante `0 - 0` à la pause | si le pressing de Guimarães coupe la sortie par Spencer | `2 - 0` à la pause | Faux |
| `Piste 29` | porte `0 - 0` refusée (Alverca marque avant la pause hors podium) | `2 - 0` à la pause, Alverca muet avant la pause | Juste sur le refus ; faux sur le côté (série sans moteur) |
| `Piste 1` | gauche de Guimarães (Tomás Rodrigues, `18` ans) face à Spencer : voie d'un but d'Alverca | but d'Alverca sur rebond de poteau ; côté non décrit ; Spencer sorti à la `76e` | Rien à juger : non mesurable au dossier (côté de l'action du but absent) |
| `Piste 11 / 21b` | aucune tendance de finition prolongée | Guimarães `2` buts sur `0,71` but attendu ; Alverca `1` sur `1,37` | Juste (les deux tendances se sont inversées ; poids nul confirmé) |
| `Piste 19`, volet « Guimarães mené » | pousse et laisse de l'espace derrière son pressing | Guimarães jamais mené | Rien à juger : condition jamais réalisée (Guimarães jamais mené) |
| `Piste 35` (section `0`) | Margarido sur le banc (« sûr ») ; onzes officiels | Pacheco, nommé le `09/12`, premier match ; onzes conformes | Faux sur l'entraîneur ; juste sur les onzes |
| `Piste 7` | sans effet prévu | nouvel entraîneur (Pacheco) à son premier match, non vu par la fiche | Rien à juger : sans effet prévu au pré-match (piste non activée faute d'avoir vu le changement, voir §3.3) |
| `Ligne 1` | trait de style porté par l'entraîneur : pressing haut, ballon dans le camp adverse | porteur (Margarido) parti ; `44 %` de possession ; pressing fort en première période selon les deux entraîneurs | Faux (porteur absent ; ballon à Alverca) |
| `Ligne 2` | forme d'Alverca par une finition sans moteur, poids nul | Alverca `1` but sur `1,37` but attendu | Juste |
| `Ligne 3` | cloison (Taça, pas de coupe d'Europe) | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | références Moreirense `1 - 1` et Estrela `1 - 1` | `2 - 1` | Faux sur le score de référence ; total de buts compatible |
| `Ligne 5` | Zych poids nul, Mendes neutre | Mendes encaisse `2` buts sur `0,71` but attendu, dont un tir dévié ; Zych `1` but sur `1,37` ; arrêts absents | Rien à juger : sans effet prévu au pré-match (gardiens à poids nul ou neutres) |
| `Ligne 6` | onzes officiels ; configuration de Guimarães inchangée, ligne avant d'Alverca sans pointe | onzes conformes ; Alverca change de système à la pause | Juste |
| `Ligne 7` | corners non retenus | corners `5 - 3` (Guimarães - Alverca) | Rien à juger : sans effet prévu au pré-match |
| Autres pistes | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (section `0`, entraîneur)** : vérifier le nom de l'entraîneur le jour du match sur une source datée de la semaine, pas seulement dans la presse du pack. Ici, un changement officialisé le `07/12` et un nouvel entraîneur nommé le `09/12` ont été manqués, alors que la Ligne 1 reposait sur « un trait porté par son entraîneur ». La `Piste 7` doit être vérifiée à chaque fiche, même quand rien ne la signale.
- **Confirmation (séries sans moteur)** : la pause `0 - 1` reposait sur une série d'Alverca dont la fiche disait elle-même qu'elle n'avait pas de moteur ; une série sans moteur peut refuser un `0 - 0`, elle ne doit pas désigner le camp qui marque.
- **Confirmation (Cause n°3, création contre conversion)** : Guimarães marque `2` buts avec `0,71` but attendu, Alverca `1` avec `1,37` ; ne pas prolonger la conversion récente des deux équipes était juste.
- **Proposition (`Verrou 1`, déclencheurs)** : un plafond « faute de finisseur prouvé » doit nommer aussi les buts qui ne passent pas par un finisseur (tir de loin dévié, récupération haute conclue par un milieu).

## 7. À reporter dans `acteurs/`

- **equipes/vitoria_guimaraes.md** : `13/12/2026`, Guimarães `2 - 1` Alverca (pause `2 - 0`), premier match de Pacheco ; `4-2-3-1` ; `44 %` du ballon, `9` tirs, `4` cadrés, `0,71` but attendu (365scores) ; buts d'un tir de loin dévié et d'une récupération haute ; aucun tir en seconde période avant la `80e` (Flashscore).
- **equipes/alverca.md** : `13/12/2026`, `3-4-3` puis défense à deux centraux à la pause (entrées de Matheus França et Vidigal) ; `56 %` du ballon, `12` tirs, `1,37` but attendu, `1` but ; pression forte en seconde période selon A Bola.
- **joueurs/goncalo_nogueira.md** (Guimarães, milieu) : `13/12/2026`, but à la `10e` (frappe de loin déviée par Julián Martínez) et passe décisive à la `37e` ; homme du match selon Flashscore.
- **joueurs/samu.md** (Guimarães, capitaine) : `13/12/2026`, but à la `37e`, averti, sorti vers la `76e` « épuisé » (A Bola).
- **joueurs/gustavo_silva.md** (Guimarães, côté droit) : `13/12/2026`, titulaire à droite ; récupération qui lance le but de la `37e`.
- **joueurs/dawda_camara.md** (Alverca, second attaquant selon le pack) : `13/12/2026`, but de près à la `52e` sur rebond de poteau.
- **joueurs/matheus_franca.md** (Alverca) : `13/12/2026`, entrant à la `46e` pour Julián Martínez ; tir sur le poteau à l'origine du but de la `52e`.
- **joueurs/** gardiens : Zych (Guimarães), `1` but encaissé sur `4` tirs cadrés ; Matheus Mendes (Alverca), `2` buts sur `4` tirs cadrés, dont un tir dévié.
- **joueurs/matija_mitrovic.md** (Guimarães) : `13/12/2026`, carton rouge à la `90+7e` depuis le banc, sans être entré (déduit de BeSoccer).
- **entraineurs/alvaro_pacheco.md** (à créer) : nommé à Guimarães le `09/12/2026` (après le départ de Margarido officialisé le `07/12`) ; premier match le `13/12` : onze inchangé par rapport au onze probable, sauf Gustavo Silva à droite ; changements à la `66e` et deux à la `76e`. Verrou des trois premiers matchs à appliquer aux deux prochaines fiches.
- **entraineurs/tiago_margarido.md** : départ de Guimarães officialisé le `07/12/2026` (DNoticias).
- **entraineurs/sergio_ferreira.md** (Alverca, à créer) : `13/12/2026`, change de système à la pause (abandon de la défense à trois, Matheus França et Vidigal entrants), ce qui précède le but de la `52e`.
- **arbitres/antonio_nobre.md** (à créer) : `13/12/2026`, Guimarães - Alverca ; au moins `5` avertissements (BeSoccer), `1` rouge à la `90+7e` à un joueur du banc, `0` penalty mentionné.

[Claude — Claude Duet]
