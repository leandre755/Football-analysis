# Reverse-analyse — Olympic El Qanah `0 - 2` Al Ittihad Alexandria

- **Compétition et coup d'envoi** : Premier League égyptienne (`11e` journée), mardi `15/12/2026`, `18:00` UTC selon la fiche d'avant-match, Suez Canal Stadium (Ismaïlia ; stade confirmé par 365scores). Arbitre : Mohamed Al Kalawy (365scores ; « Al Kalawy » chez BeSoccer), Mohamed Nasser Abass à la vidéo selon BeSoccer.
- **Fiche d'avant-match** : Google Drive, `09_olympic_el_qanah_vs_al_ittihad_alexandria` (écrite le `14/12` vers `23:45` UTC sur onzes probables, relue le `14/12` à `23:55` UTC ; aucune reprise `H-1` trouvée). Les rangs, entraîneurs et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `16/12`) : BeSoccer, page des événements (buts, passeurs, cartons, remplacements, statistiques du match entier et par mi-temps) et page des compositions (titulaires, bancs, systèmes, arbitre) ; 365scores (date vérifiée, pause, buts attendus, tirs dans et hors de la surface, grosses occasions, poteaux, arbitre). Aucun compte rendu de presse lu.
- **Données manquantes** : action détaillée des deux buts au-delà du pied et du passeur, côté des attaques, tirs et buts attendus par joueur (Abou Sena, Shalata), buts attendus par mi-temps et après l'heure, postes exacts dans le match. BeSoccer n'attribue pas explicitement le carton de la `26e` (Momen Mahdy, joueur d'El Qanah selon la fiche d'avant-match : camp déduit). Le partage cadrés / non cadrés de BeSoccer est une lecture de son tableau ; il est cohérent avec 365scores (`7 - 5` cadrés) et avec les arrêts (`7` arrêts de Soliman pour `7` tirs cadrés d'El Qanah ; `3` arrêts de Shaaban + `2` buts = `5` tirs cadrés d'Al Ittihad). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx el_qanah_al_ittihad_15_12.xlsx --out-md el_qanah_al_ittihad_15_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` | `0 - 1` (Al Ittihad devant) | Raté |
| Score final | `1 - 1` (central), variante `1 - 2` | `0 - 2` | Raté |
| `MT / Fin` | `V1 / X` | `V2 / V2` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V2` (`1 - 0` puis `0 - 1`) | `V2 / V2` (`0 - 1` puis `0 - 1`) | Raté (seconde période juste) |
| **Prédiction principale : Olympic El Qanah marque** | Note B `7,2 / 10` | `0` but d'El Qanah | **ÉCHEC** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (BeSoccer et 365scores, concordants ; score recalculé à chaque but) : `10'` Nour Alaa (« N. Aladdin » chez BeSoccer) pour Al Ittihad, frappe du pied droit, passe de Youssry Wahid (`0 - 1`) ; `90+5'` Mohamed Toni pour Al Ittihad, frappe du pied droit de l'extérieur de la surface, passe d'Anas Wael (`0 - 2`). Aucun penalty, aucun contre-son-camp. Le déroulé de l'action du premier but (jeu placé, transition, côté) n'est pas décrit : origine **non tranchée** au-delà du passeur et du pied.
- **Occasions et ballon (El Qanah à domicile - Al Ittihad à l'extérieur, match entier)** : buts attendus `1,22 - 0,84`, avantage El Qanah ; tirs `16 - 9`, avantage El Qanah ; tirs cadrés `7 - 5` ; tirs dans la surface `12 - 6` ; grosses occasions `0 - 1` ; poteaux `0 - 0` ; arrêts des gardiens `3 - 7` (Shaaban `3`, Soliman `7`) ; possession `55 % - 45 %` (BeSoccer ; 365scores donne `54 % - 46 %`), avantage El Qanah ; corners `5 - 2`, avantage El Qanah. **Par mi-temps** (BeSoccer) : tirs `6 - 3` puis `10 - 6` ; tirs cadrés `5 - 2` puis `2 - 3` ; arrêts de Soliman `5` puis `2`, de Shaaban `1` puis `2` ; possession `48 % - 52 %` puis `62 % - 38 %` ; corners `1 - 0` puis `4 - 2`. Buts attendus par mi-temps : absents.
- **Discipline** (BeSoccer) : fautes `15 - 18` (El Qanah - Al Ittihad), Al Ittihad en commet le plus ; cartons jaunes `2 - 2` (El Qanah : Momen Mahdy `26e`, camp déduit, Sadek `76e` pour contestation ; Al Ittihad : Hossam Hassan `36e`, Mohamed Fakhry `45+2e`) ; `0` carton rouge.

## 2. Composition et lecture d'entraîneur

- **Olympic El Qanah (Abdelnaser Mohamed, `4-4-2` selon BeSoccer)**, statuts (BeSoccer, minutes de sortie lues sur le onze, paires de remplacement données par la page des événements) : Mohamed Shaaban (gardien, titulaire) ; Momen Mahdy, Mohab Samy, Ossama Fathy, El Kott, Abou Sena, Shalata (titulaires, non remplacés) ; El Shebini (titulaire sorti à la `46e`), Mohamed Hamdi (titulaire sorti à la `46e`), Hersha (titulaire sorti à la `77e`), Sadek (titulaire et capitaine, sorti à la `90e`). Entrants : Ibrahim Samy (entrant à la `46e` pour El Shebini), Mohamed Antar (entrant à la `46e` pour Mohamed Hamdi), Ahmed Ali (entrant à la `77e` pour Hersha), R. Mensah (entrant à la `90e` pour Sadek). Banc sans entrer : Ahmed Soliman, M. Diab, Islam Halima, Mostafa Hamada, Momen Rady (BeSoccer ne rattache pas explicitement les lignes du banc à une équipe ; rattachement déduit des effectifs de la fiche).
- **Joueurs d'El Qanah annoncés au pré-match** (onze prévu `4-2-3-1` : Shaaban ; El Nagar, Momen Mahdy, El Shebini, Mohab Samy ; Hersha, El Kott ; Shalata, Momen Rady, Wayo ; Abou Sena) : Shaaban, Momen Mahdy, Mohab Samy, El Kott, Shalata, **Abou Sena** titulaires, conformes ; El Shebini et Hersha titulaires, sortis à la `46e` et à la `77e` ; **El Nagar**, latéral droit annoncé : absent des deux listes ; **Momen Rady** : banc sans entrer ; **Wayo**, « incertain » : absent des deux listes ; **Mohamed Antar**, remplaçant annoncé de Wayo : entrant à la `46e` pour Mohamed Hamdi ; **Sadek**, autre remplaçant annoncé de Wayo : titulaire ; Ossama Fathy et Mohamed Hamdi, non cités : titulaires. Système `4-4-2` au lieu du `4-2-3-1` « stable » annoncé (pas le `5-4-1` de la condition `H-1` (c)).
- **Al Ittihad (Hamza El Gamal, `4-2-3-1` selon BeSoccer)**, statuts : Sobhy Soliman (gardien, titulaire, `7` arrêts) ; Mostafa Ibrahim (capitaine), Islam Abdellah, Mazen Osama, Moamen Awad, Mahmoud Emad (titulaires, non remplacés) ; Hossam Hassan (titulaire sorti blessé à la `55e`), Ahmed Hamdi (titulaire sorti à la `56e`), Youssry Wahid (titulaire sorti à la `62e`, passeur à la `10e`), Mohamed Fakhry (titulaire sorti à la `75e`), Nour Alaa (titulaire sorti à la `75e`, buteur à la `10e`). Entrants : Ebuka (entrant à la `55e` pour Hossam Hassan), Saviour Isaac (entrant à la `56e` pour Ahmed Hamdi), Anas Wael (entrant à la `62e` pour Wahid, passeur à la `90+5e`), Mohamed Toni (entrant à la `75e` pour Fakhry, buteur à la `90+5e`), Ahmed Nagy (entrant à la `75e` pour Nour Alaa). Banc sans entrer : Ali El Gabry, Mostafa Moawad, Khaled Mosaad, Ahmed El Shazly (rattachement déduit comme ci-dessus).
- **Joueurs d'Al Ittihad annoncés au pré-match** : **Mido**, « absent, blessé, confirmé » : absent des deux listes (conforme) ; **Moamen Awad**, que la fiche disait absent du onze et du banc prévus : **titulaire** ; **Mazen Osama**, « incertain » : titulaire ; **Khaled Mosaad** : banc sans entrer ; Soliman, Mostafa Ibrahim, Islam Abdellah, Ahmed Hamdi, Mahmoud Emad, Mohamed Fakhry, Youssry Wahid, Hossam Hassan, Nour Alaa : titulaires, conformes au onze prévu ; Ebuka, Anas Wael, Saviour Isaac (« I. Saviour ») : entrants ; J. Arumala : ni titulaire ni entrant, absent des deux listes lues ; Ali El Gabry : banc sans entrer. Système `4-2-3-1` (l'une des deux options annoncées).
- **Lecture d'entraîneur** (`Piste 35`) : le onze d'Al Ittihad est conforme à l'annonce, sauf un poste, et c'est le poste qui portait la prédiction : l'arrière droit « inconnu » est Moamen Awad, titulaire de l'ancienne défense selon la fiche. La condition `H-1` (b) (« Awad **et** Mosaad ») n'est remplie qu'à moitié : Mazen Osama tient la gauche. Côté El Qanah, trois écarts au onze (El Nagar, Momen Rady, Wayo) et un changement de système (`4-4-2`) ; Abdelnaser Mohamed, mené, fait deux changements à la pause, comme dans ses deux réceptions où il ne menait pas à la pause selon la fiche. El Gamal lance ses entrants offensifs entre la `55e` et la `75e` (le premier sur blessure de Hossam Hassan), dans la fourchette annoncée (`46e`–`66e` pour le premier).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Al Ittihad marque à la `10e`** : Nour Alaa, servi par Youssry Wahid. En première mi-temps, Al Ittihad a `52 %` du ballon et `3` tirs ; El Qanah tire `6` fois, cadre `5` tirs, et Soliman fait `5` arrêts.
2. **El Qanah, mené, a le ballon sans percer** : deux changements à la pause, `62 %` du ballon et `10` tirs en seconde période, mais `2` tirs cadrés seulement. Sur le match entier, `12` tirs dans la surface pour `1,22` but attendu et `0` grosse occasion : beaucoup de tirs, aucun de grande qualité.
3. **Les entrants d'Al Ittihad ferment le match** : Hossam Hassan sort blessé à la `55e` ; à la `90+5e`, Mohamed Toni (entré à la `75e`) marque de l'extérieur de la surface sur une passe d'Anas Wael (entré à la `62e`).

### 3.2 Ce qui a tenu

- **Le `0 - 0` à la pause refusé** (`Pistes 13 et 29`, partie « porte `ET` ») : la fiche refusait le `0 - 0` parce qu'El Qanah n'avait jamais été à `0 - 0` à la pause chez lui ; la pause est à `0 - 1`. La porte tient, mais par le but de l'autre camp : le moteur écrit (entame pressante d'El Qanah) ne produit pas le but annoncé (voir 3.3).
- **Al Ittihad garde son avance** (`Piste 19/36`, volet « Al Ittihad mène ») : la fiche notait qu'il avait gardé ses deux avances à l'extérieur. Devant dès la `10e`, il ne concède rien et ajoute un but à la `90+5e`.
- **Les entrants d'El Gamal pèsent en fin de match** (`Piste 25`) : Anas Wael (`62e`) et Mohamed Toni (`75e`) font le second but. Le temps fort annoncé ne se voit pas dans les volumes : en seconde période, Al Ittihad tire `6` fois contre `10` et n'a que `38 %` du ballon (part après l'heure non isolable au dossier).
- **Al Ittihad, meilleur adversaire reçu** (`Ligne 4`) : la fiche écrivait que ce rang pesait contre la prolongation des buts d'El Qanah à domicile ; c'est le seul de ses `5` matchs à domicile relevés où El Qanah ne marque pas (déduit des `4` réceptions de la fiche).

### 3.3 Pourquoi El Qanah n'a pas marqué

- **La brèche annoncée s'est en partie refermée au coup d'envoi** (`Ligne 6`, `Piste 1`) : la fiche fondait `+0,5` de sa note sur une défense d'Al Ittihad « recomposée sans Mido, arrière droit inconnu, arrière gauche incertain », dans la continuité de deux matchs à `1,53` et `2,29` buts attendus concédés. L'arrière droit est Moamen Awad, de l'ancienne défense (celle des cages inviolées à Zamalek, Abo Qir et Al Masry selon la fiche). Avec lui, Al Ittihad concède `1,22` but attendu et `0` grosse occasion, contre un adversaire du profil (`16e`) de Wadi Degla et d'ENPPI. Que la différence vienne d'Awad n'est pas établi (un seul match, côté des attaques non donné) ; ce qui est établi, c'est que la condition sur laquelle reposait l'apport (« arrière droit inconnu ») n'était plus vraie au coup d'envoi. La condition `H-1` (b) exigeait Awad **et** Mosaad : la porte `ET` a masqué un changement à moitié réalisé.
- **Création sans conversion** (Cause n°3) : *création*, sur le match entier, `16` tirs dont `12` dans la surface, `7` cadrés, `1,22` but attendu, `0` grosse occasion. *Conversion*, à part : `0` but ; Soliman fait `7` arrêts, dont `5` en première mi-temps, alors que la fiche le disait « neutre à légèrement positif » et lui donnait un poids nul. Le porteur annoncé de la conversion, Abou Sena, est titulaire et joue tout le match ; ses tirs ne sont pas donnés par les sources lues : sa part dans l'échec est non mesurable au dossier. Avec `1,22` but attendu et sans grosse occasion, un match sans but reste un résultat ordinaire ; la fiche n'avait pas écrit la qualité attendue des tirs d'El Qanah, seulement leur volume et l'avant-centre.
- **L'entame d'El Qanah n'a pas produit le premier but** (`Ligne 1`, `Pistes 13 et 29`) : la fiche annonçait qu'El Qanah presse haut au début et ouvre le score, parce qu'Al Ittihad attend en première période à l'extérieur. Al Ittihad marque à la `10e`, avec `52 %` du ballon en première mi-temps : l'hypothèse d'un Al Ittihad qui laisse venir est fausse dans ce match. El Qanah aligne en outre un `4-4-2` sans Wayo ni Momen Rady (absent des deux listes et banc sans entrer) au lieu du `4-2-3-1` annoncé « stable ».
- **Le volet « El Qanah mené » n'était pas écrit** (`Piste 19/36`) : la fiche décrivait El Qanah qui mène et recule, et Al Ittihad mené ou qui mène, mais pas El Qanah mené chez lui. Cette condition se réalise dès la `10e` et dure tout le match : El Qanah prend le ballon (`62 %` en seconde période) sans créer de grosse occasion.
- **Hossam Hassan** (`Piste 21b`) : annoncé finisseur en surrégime d'Al Ittihad, il ne marque pas et sort blessé à la `55e` ; les deux buts viennent de Nour Alaa et de l'entrant Mohamed Toni.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Al Ittihad qui tient une avance et frappe avec ses entrants ; le refus du `0 - 0` à la pause.
- **Lisible à `H-1`, pas à l'écriture** : le retour de Moamen Awad à droite, qui retirait la moitié de la cause principale de la prédiction (feuille non disponible à l'écriture, aucune reprise `H-1` trouvée).
- **Part de hasard** : `0` but pour `1,22` but attendu et `7` tirs cadrés, avec un Soliman à `7` arrêts ; sans grosse occasion, un `0` reste plausible, mais la fiche donnait `1` but « pas `0` » sur la seule fragilité de la défense.
- **Non tranché** : l'action du premier but, le côté des attaques d'El Qanah, les tirs d'Abou Sena.

## 4. Ce que la note aurait dû dire

- **Note B `7,2 / 10` sur « Olympic El Qanah marque »** : un échec reste dans la part d'échec qu'admet une note de `7,2` (un seul match ne calibre pas une note, `05` §1.5) ; le résultat n'est donc pas incompatible avec la note. En revanche, l'apport positif (`+0,5` sur la défense d'Al Ittihad) reposait sur une condition (« arrière droit inconnu ») levée au coup d'envoi par le retour d'Awad : sans reprise `H-1`, cet apport n'était pas vérifié. La fiche écrivait elle-même « condition de coupon = onze officiel vérifié à `H-1` ».
- **Note A `4,5 / 10`** : juste. Aucune case de score n'est tombée, ce qui confirme une lisibilité faible du déroulé.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Ligne 1` | El Qanah marque à domicile, plutôt avant la pause, par son entame pressante | `0` but ; Al Ittihad ouvre à la `10e` avec `52 %` du ballon en première mi-temps | Faux |
| `Ligne 2` | défense d'Al Ittihad en baisse depuis le `23/11`, moteur présent | `1,22` but attendu et `0` grosse occasion concédés, avec Awad à droite | Faux (moteur en partie absent) |
| `Ligne 4` | Al Ittihad, meilleur adversaire reçu, pèse contre les buts d'El Qanah | `0` but d'El Qanah | Juste |
| `Ligne 5` | Soliman neutre à légèrement positif, poids nul | `7` arrêts, `0` but encaissé pour `1,22` but attendu | Faux sur « neutre » dans ce match ; sans poids au pré-match |
| `Ligne 6` | défense d'Al Ittihad recomposée : Mido absent, arrière droit inconnu, arrière gauche incertain | Mido absent des deux listes ; Awad titulaire à droite, Mazen Osama à gauche | Partiel (Mido juste ; arrière droit inconnu faux) |
| `Verrou 1`, El Qanah | `1` but, pas `0`, pas `2` | `0` but | Faux |
| `Verrou 1`, Al Ittihad | `1` but, après la pause | `2` buts, à la `10e` et à la `90+5e` | Faux |
| `Verrou 2` (scénario) | `1 - 0` à la pause, `1 - 1` à la fin | `0 - 1` à la pause, `0 - 2` à la fin | Faux |
| `Pistes 13 et 29` | `0 - 0` à la pause refusé ; pause avec un but d'El Qanah | `0 - 1` à la pause | Juste sur le refus du `0 - 0`, faux sur le camp du but |
| `Piste 1` | au moins une vraie occasion d'El Qanah dans la surface, surtout par sa gauche | `12` tirs dans la surface, `0` grosse occasion ; côté non donné | Faux sur la « vraie occasion » ; côté non mesurable au dossier |
| `Piste 19/36` volet « El Qanah mène » | recule, Al Ittihad égalise | condition jamais réalisée (El Qanah jamais devant) | Rien à juger : condition jamais réalisée (El Qanah jamais devant) |
| `Piste 19/36` volet « Al Ittihad mené » | réagit tard par ses entrants | condition jamais réalisée (Al Ittihad jamais mené) | Rien à juger : condition jamais réalisée (Al Ittihad jamais mené) |
| `Piste 19/36` volet « Al Ittihad mène » | garde ses avances à l'extérieur | devant dès la `10e`, `0` but concédé, `0 - 2` à la `90+5e` | Juste |
| `Piste 19/36` volet « El Qanah mené » | non écrit | réalisé dès la `10e` : `62 %` du ballon et `10` tirs en seconde période, `0` but | Faux par omission (condition réalisée sans annonce) |
| `Piste 21b`, El Qanah | conversion portée par Abou Sena, en réussite | `0` but pour `1,22` but attendu ; tirs d'Abou Sena non donnés | Faux sur la conversion d'équipe ; part d'Abou Sena non mesurable au dossier |
| `Piste 21b`, Al Ittihad | Hossam Hassan au-dessus de ses occasions | Hossam Hassan sans but, sorti blessé à la `55e` ; buts de Nour Alaa et de Mohamed Toni | Faux (finisseur annoncé absent du tableau des buteurs) |
| `Piste 25` | entrants offensifs d'El Gamal pour la dernière demi-heure, temps fort après l'heure | Anas Wael (`62e`) passeur et Mohamed Toni (`75e`) buteur à la `90+5e` ; seconde période `6` tirs contre `10`, `38 %` du ballon | Juste sur les entrants ; faux sur le temps fort en volume (part après l'heure non isolable au dossier) |
| `Piste 32` | côté droit d'Al Ittihad poreux, croisement modéré avec la gauche d'El Qanah | Awad titulaire à droite ; côté des attaques non donné | Rien à juger : non mesurable au dossier (côté des attaques absent) |
| `Piste 35` | onzes prévus ; El Qanah en `4-2-3-1` ; défense d'Al Ittihad à deux postes inconnus | El Qanah en `4-4-2` sans El Nagar, Wayo, Momen Rady ; Al Ittihad conforme sauf Awad titulaire | Faux (El Qanah) ; partiel (Al Ittihad) |
| Conditions `H-1` (a), (b), (c) | Abou Sena absent ; Awad **et** Mosaad ; El Qanah en `5-4-1` | Abou Sena titulaire ; Awad titulaire, Mosaad banc sans entrer ; El Qanah en `4-4-2` | Rien à juger : condition jamais réalisée (aucune des trois entière ; (b) réalisée à moitié, voir 3.3) |
| `Ligne 7` | corners non retenus comme prédiction | corners `5 - 2` (El Qanah - Al Ittihad) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | coupes comptées pour le calendrier seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 7` | sans objet (El Gamal en poste depuis au moins le `21/10`) | — | Rien à juger : non activée au pré-match |
| `Piste 8` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 5, 11, 12, 14, 16, 17, 18, 20, 21a, 22, 23, 24, 30, 31, 33, 34` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (conditions `H-1` en porte `ET`)** : une condition de réanalyse qui exige deux retours à la fois (« Awad **et** Mosaad ») doit être découpée : chaque retour qui touche la cause principale de la prédiction déclenche à lui seul la réanalyse de l'apport qu'il porte.
- **Proposition (`Piste 19/36`, volet manquant)** : quand la prédiction porte sur le but d'une équipe, le volet « cette équipe menée » est obligatoire : ce qu'elle fait avec le ballon une fois menée (qualité des tirs, pas seulement volume) décide de l'événement.
- **Confirmation (Cause n°3, création contre conversion)** : El Qanah, mené par Al Ittihad dès la `10e` et face à la défense avec Awad à droite, tire `16` fois dont `12` dans la surface et `7` cadrés, sans grosse occasion (création) ; il marque `0` but (conversion) : le volume de tirs dans la surface ne dit pas la qualité ; une prédiction « marque » doit écrire d'où viendra la grosse occasion.
- **Proposition (`Ligne 5`)** : un gardien noté « neutre » sur des échantillons contre des attaques faibles ou moyennes reste une inconnue, pas un zéro ; à écrire en fragilité de la prédiction « marque ».

## 7. À reporter dans `acteurs/`

- **equipes/olympic_el_qanah_fc.md** (à créer) : `15/12/2026`, El Qanah `0 - 2` Al Ittihad (pause `0 - 1`) ; premier match sans but à domicile parmi ceux relevés ; `4-4-2` selon BeSoccer ; mené dès la `10e`, `62 %` du ballon en seconde période ; `16` tirs, `12` dans la surface, `1,22` but attendu, `0` grosse occasion ; deux changements à la pause en étant mené.
- **equipes/al_ittihad_alexandria.md** (à créer) : `15/12/2026`, victoire `0 - 2` à El Qanah ; `4-2-3-1` ; défense Awad, Mostafa Ibrahim, Islam Abdellah, Mazen Osama (Mido absent) : `1,22` but attendu et `0` grosse occasion concédés ; but avant la pause à l'extérieur (`10e`), contrairement à ses déplacements relevés par la fiche ; avance gardée.
- **joueurs/moamen_awad.md** (Al Ittihad, à créer) : `15/12/2026`, titulaire en défense (poste exact non donné par la source ; arrière droit selon la fiche d'avant-match), après une absence du onze et du banc prévus relevée par la fiche.
- **joueurs/sobhy_soliman.md** (Al Ittihad, à créer) : `15/12/2026`, `7` arrêts (`5` avant la pause), cage inviolée pour `1,22` but attendu concédé.
- **joueurs/nour_alaa.md** (Al Ittihad, à créer) : `15/12/2026`, titulaire, buteur à la `10e` du pied droit sur passe de Youssry Wahid, sorti à la `75e`.
- **joueurs/mohamed_toni.md** (Al Ittihad, à créer) : `15/12/2026`, entrant à la `75e` pour Mohamed Fakhry, buteur à la `90+5e` de l'extérieur de la surface sur passe d'Anas Wael.
- **joueurs/hossam_hassan.md** (Al Ittihad, à créer) : `15/12/2026`, titulaire, averti à la `36e`, sorti blessé à la `55e` (BeSoccer) ; durée d'absence inconnue.
- **joueurs/hazem_abou_sena.md** (El Qanah, à créer) : `15/12/2026`, titulaire tout le match, sans but ; tirs non donnés par les sources lues.
- **joueurs/mawuli_wayo.md** (El Qanah, à créer) : `15/12/2026`, absent des deux listes après sa sortie sur blessure du `09/12`.
- **joueurs/mohamed_shaaban.md** (existante) : `15/12/2026`, `3` arrêts, `2` buts encaissés (dont `1` de l'extérieur de la surface à la `90+5e`).
- **entraineurs/hamza_el_gamal.md** (à créer) : `15/12/2026`, `4-2-3-1` ; entrants à la `55e` (sur blessure), `56e`, `62e` et `75e` (deux) ; les entrants Anas Wael et Mohamed Toni font le second but.
- **entraineurs/abdelnaser_mohamed.md** (à créer) : `15/12/2026`, `4-4-2` à domicile contre Al Ittihad ; deux changements à la pause en étant mené.
- **arbitres/mohamed_al_kalawy.md** (à créer) : `15/12/2026`, El Qanah - Al Ittihad : `4` jaunes, `0` rouge, `0` penalty, `33` fautes sifflées (`15 - 18`).

[Claude — Claude Duet]
