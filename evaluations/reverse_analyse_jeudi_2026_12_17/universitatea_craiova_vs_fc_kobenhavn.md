# Reverse-analyse — Universitatea Craiova `0 - 3` FC København

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` et dernière journée, jeudi `17/12/2026`, `20:00` UTC, stade Ion Oblemenco (`23 616` spectateurs selon Sky Sport Allemagne).
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/09_universitatea_crai_vs_fc_kbenhavn.md` (composition officielle `null` à l'écriture ; la fiche demandait un contrôle `H-1` : « si deux d'entre eux manquent ou si `Ramaj` débute, réanalyser » ; aucune reprise `H-1` trouvée dans les fichiers du canal). Les rangs, entraîneurs, séries et chiffres antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : Sky Sport Allemagne (score à la pause et final, buteurs et minutes, remplacements, cartons), TUDN (onzes de départ, banc de Craiova, remplacements de Craiova, possession, corners), blog etoto.pl (pause, buteurs et passeurs, buts attendus, tirs, tirs cadrés, possession, corners, cartons), *ProSport* (chronique de Cătălin Mureșanu : action de chaque but, déroulé ; article sur Robert), foot-africa.com (action des buts, classement de København). uefa.com (page compositions) n'a renvoyé qu'une coquille sans données ; statz.ai n'avait que l'avant-match.
- **Données manquantes** : fautes, arrêts comptés par une source (ceux ci-dessous sont **déduits** des tirs cadrés et des buts), découpage par mi-temps des tirs et de la possession, arbitre (aucune source lue ne le nomme : celui de la fiche, Damian Sylwestrzak, n'est pas confirmé), système de København, banc de København. Trois conflits entre sources : corners `0 - 3` (TUDN) ou `3 - 3` (etoto) ; tirs de Craiova `11` ou `12` (etoto, deux passages) ; l'averti danois de la `34e`, Robert Silva (Sky Sport Allemagne, et *ProSport* qui le dit averti en première mi-temps) ou Elyounoussi (etoto) : retenu Robert Silva, deux sources contre une. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx craiova_kobenhavn_17_12.xlsx --out-md craiova_kobenhavn_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `2 - 0` (Craiova devant) | `0 - 1` (København devant) | Raté |
| Score final | `2 - 1` (central), variante `2 - 0` | `0 - 3` | Raté |
| `MT / Fin` | `V1 / V1` | `V2 / V2` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V2` (`2 - 0` puis `0 - 1`) | `V2 / V2` (`0 - 1` puis `0 - 2`) | Raté sur la `1re`, juste sur la `2e` (issue seulement) |
| **Prédiction principale : Craiova marque au moins un but** | Note B `7,8 / 10` | `0` but, `0` tir cadré | **ÉCHEC** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (Sky Sport Allemagne, etoto ; score recalculé à chaque but) :
  - `26'` **Thapelo Maseko** pour København (`0 - 1`) : rentrée de touche danoise, passe en une touche, centre ou frappe de Meling vers le second poteau, Popescu repousse et Maseko reprend de la tête, Rus intervenant en retard (*ProSport* ; foot-africa parle d'une tête sur le rebond d'une tentative de Meling à bout portant).
  - `50'` **Robert Silva** pour København (`0 - 2`), passe de William Clem (etoto, foot-africa) : il sort du piège du hors-jeu, entre dans la surface, élimine Matei puis contourne Stevanović (*ProSport*, qui ne le nomme pas mais décrit le Sud-Américain épargné d'un second jaune juste avant).
  - `71'` **Mohamed Elyounoussi** pour København (`0 - 3`), passe de Felix Beijmo (etoto, foot-africa) : ballon long depuis la moitié danoise dans le couloir entre les centraux roumains, Elyounoussi se défait du marquage de Crețu (*ProSport*).
  - Aucune source lue ne signale de penalty ni de but contre son camp.
- **Occasions et ballon (Craiova à domicile - København à l'extérieur, match entier)** : buts attendus `0,73 - 1,8`, avantage København ; tirs `11 - 10` (etoto ; `12` pour Craiova dans un autre passage du même article) ; tirs cadrés `0 - 5`, avantage København ; possession `52 % - 48 %` (etoto ; TUDN `52,6 % - 47,4 %`), légèrement à Craiova ; corners `0 - 3` (TUDN) ou `3 - 3` (etoto), non tranché. Arrêts déduits : Popescu `2` (`5` cadrés moins `3` buts ; dont la parade du `0 - 1`, *ProSport*), Ramaj `0` (aucun tir cadré roumain). Seules occasions roumaines décrites : une reprise de Băluță sur coup de pied arrêté dans les six mètres en première mi-temps, dégagée, et une frappe à côté d'Al Hamlawi en seconde mi-temps (*ProSport*).
- **Discipline** : cartons jaunes `3 - 2` (Craiova : Mora `45e`, Rus `66e`, Băluță `78e` ; København : Robert Silva `34e`, Maseko `58e`, selon Sky Sport Allemagne) ; `0` carton rouge. Fautes : absentes des sources lues.

## 2. Composition et lecture d'entraîneur

- **Craiova (Filipe Coelho, `3-4-3` selon TUDN)**, titulaires selon TUDN, minutes selon TUDN et Sky Sport Allemagne : Laurențiu Popescu (gardien, titulaire) ; Crețu, Nikola Stevanović (titulaires) ; Adrian Rus (titulaire, averti à la `66e`) ; Carlos Mora (titulaire sorti à la `65e`, averti à la `45e`) ; Tudor Băluță (titulaire, averti à la `78e`) ; Alexandru Cicâldău (titulaire sorti à la `79e`) ; Nicușor Bancu (titulaire) ; David Matei (titulaire sorti à la `58e`) ; Assad Al Hamlawi (titulaire sorti à la `65e`) ; Ștefan Baiaram (titulaire sorti à la `79e`). Entrants : Monday Etim (entrant à la `58e` pour Matei), Samuel Teles (entrant à la `65e` pour Mora), Simon Elisor (entrant à la `65e` pour Al Hamlawi), João Lameira (entrant à la `79e` pour Cicâldău), Luca Băsceanu (entrant à la `79e` pour Baiaram). Banc sans entrer (TUDN) : Maxim, Sava, Tavares, Webster, Nsimba.
- **Joueurs de Craiova annoncés au pré-match** : Romanchuk (absent des deux listes, suspendu selon la fiche) ; Isenko (absent des deux listes) ; Screciu (absent des deux listes) ; Rus, annoncé probable dans la ligne à trois (titulaire, conforme) ; Popescu, Stevanović, Bancu, Băluță, Cicâldău, Mora, Baiaram, Al Hamlawi (titulaires, conformes) ; Elisor et Matei, annoncés comme les remplaçants habituels des deux attaquants (Elisor entrant à la `65e` pour Al Hamlawi, conforme ; Matei **titulaire**, sorti à la `58e`, écart) ; Teles (entrant à la `65e`) ; Etim, titulaire à Kairat selon la fiche (entrant à la `58e`). Le troisième central inconnu de la fiche est Crețu.
- **København (Bo Svensson, système absent des sources lues)**, titulaires selon TUDN : Diant Ramaj (gardien, titulaire) ; Felix Beijmo (titulaire, passeur décisif à la `71e`) ; Junnosuke Suzuki (titulaire) ; Birger Meling (titulaire sorti à la `31e`, blessé selon foot-africa) ; Rodrigo Huescas (titulaire) ; Madsen (titulaire) ; William Clem (titulaire sorti à la `72e`, passeur décisif à la `50e`) ; Robert Silva (titulaire sorti à la `72e`, buteur, averti à la `34e`) ; Thapelo Maseko (titulaire sorti à la `67e`, buteur, averti à la `58e`) ; Mohamed Elyounoussi (titulaire, buteur) ; Viktor Daðason (titulaire). Entrants : Marcos López (entrant à la `31e` pour Meling), Marvin Nasnas (entrant à la `67e` pour Maseko), Alex Král (entrant à la `72e` pour Robert Silva), Thomas Delaney (entrant à la `72e` pour Clem). Banc de København : non lu. TUDN place quatre défenseurs en tête de liste (Beijmo, Suzuki, Meling, Huescas) ; l'ordre de la liste ne garantit pas le système : défense à quatre **déduite**, non tranchée.
- **Joueurs de København annoncés au pré-match** : **Ramaj, annoncé blessé, titulaire** ; Rúnarsson, gardien attendu (ni titulaire ni entrant ; banc non lu) ; Sørensen et Mattsson, blessés selon la fiche (ni titulaires ni entrants ; banc non lu) ; Cornelius, incertain (ni titulaire ni entrant ; banc non lu) ; Delaney (entrant à la `72e` pour Clem) ; Suzuki et Beijmo, cités pour la défense (titulaires) ; Markgráf (ni titulaire ni entrant ; banc non lu) ; López (entrant à la `31e` pour Meling) ; Clem (titulaire) ; Král (entrant à la `72e`) ; Elyounoussi, Robert, Maseko (titulaires, buteurs) ; Daðason, avant-centre attendu sans Cornelius (titulaire, sans but) ; Huescas, cité comme latéral droit possible (titulaire). Meling et Madsen, titulaires, ne figuraient pas dans la fiche.
- **Lecture d'entraîneur** (`Piste 35`, section `0`) : côté Craiova, le socle annoncé débute, avec Matei en plus (à la place d'un des titulaires habituels, poste exact non donné par la source) et Crețu en troisième central. Coelho sort Al Hamlawi à la `65e` et Baiaram à la `79e`, dans la fourchette annoncée (`62e`-`84e`), alors que Craiova est menée `0 - 2` puis `0 - 3`. Côté København, la lecture tombe sur son point d'appui principal : le gardien n°1, annoncé blessé, joue ; la condition `H-1` écrite par la fiche (« si `Ramaj` débute, réanalyser ») était remplie et n'a pas été traitée. Le premier changement danois (`31e`) est forcé par la blessure de Meling selon foot-africa.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **København prend le match dès l'entame** : *ProSport* écrit que les Danois « ne iau la fotbal din startul meciului » et que Craiova cède vite sa moitié de terrain ; but de Maseko à la `26e` sur une action partie d'une rentrée de touche. Craiova ne cadre aucun tir en première mi-temps (`0` cadré sur le match entier, etoto).
2. **Craiova revient avec plus d'intention, København double la mise à la `50e`** : Robert Silva sort du piège du hors-jeu et élimine deux défenseurs (*ProSport*).
3. **Le `0 - 3` sur un ballon long à la `71e`**, dans le couloir entre les centraux roumains, alors que Craiova est menée de deux buts. Sur le match entier : buts attendus `0,73 - 1,8`, tirs cadrés `0 - 5`, possession quasi égale (`52 % - 48 %`) ; part de chaque période non isolable au dossier.

### 3.2 Ce qui a tenu

- **Les sorties des attaquants de Coelho** (`Piste 25`) : Al Hamlawi à la `65e`, Baiaram à la `79e`, comme annoncé (`62e`-`84e`) ; Elisor entre pour Al Hamlawi. La fiche liait ces sorties à une Craiova qui gère en menant : le calendrier tient, la condition (Craiova devant) non.
- **Un match à cartons sans penalty** (`Piste 8`) : la fiche annonçait des cartons au-dessus de la moyenne et un penalty peu probable ; réel, `5` jaunes et `0` penalty. L'arbitre n'est confirmé par aucune source lue, donc le lien avec le profil de Sylwestrzak n'est pas établi.
- **Pas de `0 - 0` à la pause** (`Piste 29`, porte `ET`) : refus juste, mais par le mauvais camp : c'est København qui marque avant la pause, pas Craiova.

### 3.3 Pourquoi `0 - 1` et `0 - 3` au lieu de `2 - 0` et `2 - 1`

- **La première cause de la note n'existait pas au coup d'envoi** (`Ligne 5`, `Note B`) : la cause la plus forte (`+0,4`) était le gardien n°2 danois, Rúnarsson, « qui a concédé plus que la qualité des tirs cadrés ». Ramaj, annoncé blessé, est titulaire. La fiche avait elle-même écrit la condition (« si `Ramaj` débute, réanalyser ») ; sans contrôle `H-1`, la prédiction est restée appuyée sur une cause absente. Dans le match, la question du gardien ne s'est même pas posée : Craiova ne cadre aucun tir.
- **Craiova n'a pas créé, et c'est le match de référence de la fiche qui le disait** (`Ligne 4`, `Pistes 13, 29, 36`) : *création*, sur le match entier : `11` ou `12` tirs, `0` cadré, `0,73` but attendu, deux occasions décrites (Băluță sur coup de pied arrêté, Al Hamlawi à côté). *Conversion*, à part : `0` but, aucun tir cadré à convertir ; la finition au-dessus de leurs situations prêtée à Baiaram et Al Hamlawi (`Piste 21b`) n'a pas eu de matière. La fiche avait choisi Getafe, « adversaire organisé d'un championnat plus fort, comme København », comme match de référence, et y notait « `0` tir cadré en `1re` mi-temps » et `0,85` but attendu. Elle a pourtant placé deux buts roumains avant la pause en s'appuyant sur les trois `2 - 0` à la pause obtenus contre Escaldes (`32e`), Egnatia (`17e`) et Kairat (`24e`), et écrit que København « ne ferme pas ses entames de la même façon ». Le pressing d'entame annoncé ne s'est pas vu : *ProSport* décrit l'inverse. Ce qui aurait permis de le voir : le seul adversaire organisé reçu avait déjà privé Craiova de tirs cadrés ; ce match de référence devait fixer le plancher roumain, pas seulement retirer `0,3`.
- **La ligne à trois roumaine remaniée a cédé** (`Piste 1`, `Ligne 6`) : la fiche lisait la recomposition des deux côtés mais n'en tirait d'effet que contre København ; côté Craiova, elle ne voyait qu'une relance « un peu moins propre » (`Piste 30`). Sans Romanchuk, Crețu entre dans la ligne : Rus est en retard sur la tête du `0 - 1`, Matei et Stevanović sont éliminés sur le `0 - 2`, et le `0 - 3` passe entre les centraux, Elyounoussi se défaisant de Crețu (*ProSport*). Un défenseur nouveau dans une ligne à trois qui défend avec des pistons hauts (mots de la fiche) méritait un effet sur le plafond danois.
- **L'attaque danoise n'était pas en crise sur ce match** (`Pistes 11, 12, 14, 21b`) : la fiche voyait København sans finisseur en réussite hors Cornelius (absent du onze), avec Elyounoussi muet depuis `8` matchs. *Création* danoise : `10` tirs, `5` cadrés, `1,8` but attendu. *Conversion* : `3` buts par trois joueurs différents (Maseko, Robert Silva, Elyounoussi), aucun par Daðason, le gaspilleur désigné. Les trois buts naissent de défaillances défensives roumaines décrites (retard, élimination, ballon long entre les centraux) plus que d'un finisseur en surrégime : la crise de finition était réelle pour les buts sur peu d'occasions, mais les occasions ont été plus nettes que prévu.
- **Les balles arrêtées danoises n'ont pas été la voie** (section `C`, `Verrou 1` sens B) : la fiche voyait dans les balles arrêtées et les penaltys la voie de but danoise la plus solide. Les buts sont venus d'une rentrée de touche suivie d'un centre, d'un appel dans la profondeur et d'un ballon long : jeu courant, sauf la touche initiale du premier.
- **Le volet « Craiova menée » n'était pas écrit** (`Piste 19/36`) : la fiche n'écrivait que les volets « København mené » et « Craiova mène ». Menée dès la `26e`, Craiova n'a pas cadré un tir en `64` minutes de retard (de la `26e` à la `90e`, temps additionnel non compté).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la présence de Ramaj (condition `H-1` écrite par la fiche, non traitée), le risque d'une Craiova sans tir cadré contre un adversaire organisé (match de référence Getafe), la fragilité d'une ligne à trois recomposée.
- **Lisible en partie** : un match à cartons, la sortie des attaquants roumains après l'heure.
- **Hasard** : rien de décisif dans les sources lues ; aucun but sur penalty, rouge ou but contre son camp.
- **Non tranché** : le système danois, le poste de Matei, le nombre de corners.

## 4. Ce que la note aurait dû dire

- **Note B `7,8 / 10` sur « Craiova marque au moins un but »** : résultat contraire à la note ; un seul match ne la recalibre pas (`05` §1.5). Mais sa cause principale (`+0,4`, le gardien n°2 danois) était absente au coup d'envoi : sans elle, la fiche elle-même tombait à `7,4` (`7,8` moins `0,4`) ; le palier où tombe ce `7,4` n'est pas donné par la fiche (non tranché), et la condition `H-1` écrite imposait de réanalyser. Le `−0,3` du match de référence Getafe décrivait le scénario réel ; il était sous-pesé.
- **Note A `5,0 / 10`** : trop haute. La fiche jugeait la direction lisible (Craiova ne perd pas, marque) ; la direction est inversée et les deux plafonds sont faux.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Craiova | plancher `1`, central `2`, plafond `2` | `0` but, `0` tir cadré | Faux (sous le plancher) |
| `Verrou 1`, København | plancher `0`, central `1`, plafond `1` (sens B : balles arrêtées, penaltys) | `3` buts, aucun sur penalty | Faux (plafond dépassé) |
| `Verrou 2` | `2 - 0` à la pause, `2 - 1` à la fin | `0 - 1` à la pause, `0 - 3` à la fin | Faux |
| `Ligne 1` | avantage modéré à domicile | `0 - 3`, buts attendus `0,73 - 1,8` | Faux |
| `Ligne 2` | Craiova en forme ; København encaisse à chaque match de phase | København ne prend aucun but | Faux |
| `Ligne 3` | cloison de compétition vérifiée | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | match de référence Getafe (`0` tir cadré roumain avant la pause) ; København encaisse | `0` tir cadré roumain sur le match entier | Partiel (référence juste, son poids non tiré ; volet København faux) |
| `Ligne 5` | alerte sur Rúnarsson, gardien n°2 en déficit | Ramaj titulaire, `0` tir cadré roumain à arrêter | Rien à juger : condition jamais réalisée (Rúnarsson n'a pas débuté) |
| `Ligne 6` | Romanchuk suspendu ; Ramaj et Sørensen absents ; Cornelius incertain | Romanchuk et Sørensen absents des onzes, Cornelius ni titulaire ni entrant (banc non lu) ; **Ramaj titulaire** | Faux sur le point d'appui (le gardien danois) |
| `Ligne 7` | corners danois en observation | corners `0 - 3` ou `3 - 3` selon la source | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | le premier but roumain vient d'une erreur de couverture danoise ou de Rúnarsson | Craiova ne marque pas ; la ligne roumaine recomposée cède sur les trois buts | Faux |
| `Piste 2` | aucun face-à-face au pack | — | Rien à juger : non activée au pré-match |
| `Piste 5` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 6` | Craiova attaque d'entrée pour la qualification directe | København prend le match dès l'entame (*ProSport*) ; Craiova termine `15e` | Faux |
| `Piste 7` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 8` | cartons au-dessus de la moyenne, penalty peu probable ; météo neutre | `5` jaunes, `0` penalty ; arbitre et météo non confirmés par les sources lues | Juste sur les faits ; lien avec l'arbitre non mesurable au dossier |
| `Pistes 11 et 12` | København crée peu dehors, crise de finition sans Cornelius | `10` tirs, `5` cadrés, `1,8` but attendu, `3` buts sans Cornelius | Faux |
| `Piste 13` | Craiova marque tôt si le trio débute | trio titulaire, `0` tir cadré | Faux |
| `Piste 14` | København en crise documentée, sans bascule | København gagne `0 - 3` | Faux |
| `Pistes 16, 17, 18` | non activées | — | Rien à juger : non activée au pré-match |
| `Piste 19/36` volet « København mené » | pousse après la pause et peut marquer | condition jamais réalisée (København jamais mené) | Rien à juger : condition jamais réalisée (København jamais mené) |
| `Piste 19/36` volet « Craiova mène » | gère plus qu'elle n'écrase, recule et laisse le ballon | condition jamais réalisée (Craiova jamais devant) | Rien à juger : condition jamais réalisée (Craiova jamais devant) |
| `Piste 19/36` volet « Craiova menée » | non écrit | réalisé dès la `26e` ; `0` tir cadré roumain sur le match entier | Faux par omission (condition réalisée sans annonce) |
| `Piste 36`, Craiova à `0 - 0` | presse haut | Craiova cède sa moitié de terrain dès l'entame (*ProSport*) | Faux |
| `Piste 20` | Cornelius sort d'une blessure | ni titulaire ni entrant ; banc non lu | Rien à juger : sans effet prévu au pré-match |
| `Piste 21a` | carton danois en défense si Markgráf ou Delaney débute | Markgráf ni titulaire ni entrant (banc non lu) ; Delaney entrant à la `72e` ; jaunes danois à deux attaquants | Rien à juger : condition jamais réalisée (ni Markgráf ni Delaney titulaire) |
| `Piste 21b`, Craiova | Baiaram et Al Hamlawi cadrent au-dessus de leurs situations | `0` tir cadré roumain | Faux |
| `Piste 21b`, København | seul Cornelius en réussite ; Daðason gaspilleur | buts de Maseko, Robert Silva, Elyounoussi ; Daðason sans but | Faux (sauf Daðason) |
| `Piste 22` | si København joue à trois sans Sørensen, sa droite reste la faille | système danois absent des sources lues | Rien à juger : non mesurable au dossier (système danois absent) |
| `Piste 23` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 24` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 25` | Coelho sort ses attaquants entre la `62e` et la `84e` ; Svensson change à la `46e` s'il est mené | Al Hamlawi `65e`, Baiaram `79e` ; København jamais mené | Juste pour Coelho ; volet Svensson : condition jamais réalisée |
| `Piste 29` | Craiova sprinteur d'entame, København fragile d'entame ; `0 - 0` à la pause refusé | `0 - 1` à la pause, but danois à la `26e` | Faux sur le régime d'entame ; refus du `0 - 0` juste |
| `Piste 30` | relance roumaine un peu moins propre sans Romanchuk, sans effet sur l'attaque par la gauche | données de relance et de couloir absentes | Rien à juger : non mesurable au dossier (relance et couloirs absents) |
| `Piste 31` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 32` | danger roumain par Bancu-Baiaram | Bancu et Baiaram titulaires ; `0` tir cadré roumain ; côté des tirs absent | Faux sur le résultat ; couloir non mesurable au dossier |
| `Piste 33` | Svensson peut fermer à cinq | système danois absent ; quatre défenseurs en tête de la liste TUDN (déduit) | Rien à juger : non mesurable au dossier (système danois absent) |
| `Piste 34` | repère corners, observation | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 35` | onzes probables, Rúnarsson dans les buts | Ramaj titulaire ; Matei et Crețu titulaires côté Craiova | Faux |
| Section `C`, partage par phase de jeu | voie danoise la plus solide : balles arrêtées et penaltys | `0 - 1` après une rentrée de touche, `0 - 2` et `0 - 3` en jeu courant | Faux |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (garde-fou `H-1`)** : quand la plus forte cause positive de la Note B dépend d'un joueur incertain (ici le gardien adverse) et que la fiche écrit elle-même « si X débute, réanalyser », la prédiction ne peut pas être livrée sans le contrôle `H-1` ; à défaut, la note est calculée sans cette cause.
- **Proposition (Cause n°9 et `Piste 29`, affinage)** : un régime « sprinteur d'entame » construit contre des adversaires du `17e` au `32e` ne s'étend pas à un adversaire organisé si le seul match de référence de ce profil (Getafe) a donné `0` tir cadré avant la pause ; ce match fixe le plancher, pas un simple retrait de `0,3`.
- **Proposition (`Piste 1`)** : une défense recomposée se juge des deux côtés avec effet sur le score ; une ligne à trois qui perd un titulaire pour un joueur peu associé (Crețu) monte le plafond adverse.
- **Confirmation (Cause n°3, création contre conversion)** : la conversion prêtée aux finisseurs roumains n'a pas eu de matière (`0` tir cadré) ; une conversion au-dessus des situations ne remplace pas une création absente.

## 7. À reporter dans `acteurs/`

- **equipes/universitatea_craiova.md** (à créer) : `17/12/2026`, Craiova `0 - 3` København (pause `0 - 1`) ; `3-4-3` avec Crețu, Stevanović, Rus derrière ; `0` tir cadré sur `11` ou `12` tirs, `0,73` but attendu, `52 %` du ballon ; termine `15e` de la phase de ligue (*ProSport*) ; deuxième adversaire organisé reçu sans tir cadré avant la pause, après Getafe selon la fiche.
- **equipes/fc_kobenhavn.md** (à créer) : `17/12/2026`, victoire `0 - 3` à Craiova, `10` tirs, `5` cadrés, `1,8` but attendu ; trois buts de trois joueurs, dont deux sur appels dans la profondeur ; termine avec `11` points (foot-africa).
- **joueurs/diant_ramaj.md** (København, gardien, à créer) : `17/12/2026`, titulaire alors qu'annoncé blessé par le pack d'avant-match ; `0` tir cadré subi.
- **joueurs/adrian_rus.md**, **joueurs/cretu.md** (Craiova, défenseurs centraux, à créer) : `17/12/2026`, Rus en retard sur la tête du `0 - 1`, averti à la `66e` ; Crețu, titulaire à la place de Romanchuk, battu par Elyounoussi sur le `0 - 3` (*ProSport*).
- **joueurs/thapelo_maseko.md**, **joueurs/robert_silva.md**, **joueurs/mohamed_elyounoussi.md** (København, à créer) : `17/12/2026`, buteurs aux `26e`, `50e` et `71e` ; Robert Silva et Maseko avertis (`34e`, `58e`) ; Elyounoussi met fin à une série sans but que la fiche chiffrait à `8` matchs.
- **joueurs/birger_meling.md** (København, à créer) : `17/12/2026`, titulaire, auteur de l'action du `0 - 1`, sorti blessé à la `31e` selon foot-africa.
- **joueurs/david_matei.md** (Craiova, à créer) : `17/12/2026`, titulaire (rôle habituel d'entrant selon la fiche), éliminé sur le `0 - 2`, sorti à la `58e`.
- **entraineurs/filipe_coelho.md** (à créer) : `17/12/2026`, sorties d'Al Hamlawi (`65e`) et Baiaram (`79e`) même mené `0 - 2` puis `0 - 3`.
- **entraineurs/bo_svensson.md** (à créer) : `17/12/2026`, Ramaj titulaire, Daðason en pointe sans Cornelius ; premier changement forcé à la `31e`.
- **arbitres/** : arbitre non nommé par les sources lues ; `5` jaunes, `0` rouge, `0` penalty.

[Claude — Claude Duet]
