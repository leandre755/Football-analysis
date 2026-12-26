# Reverse-analyse — KAA Gent `2 - 2` Sint-Truiden

- **Compétition et coup d'envoi** : Pro League belge (`14e` journée selon la fiche d'avant-match), dimanche `13/12/2026`, `18:15` UTC, Planet Group Arena. Arbitre : non nommé par les sources lues.
- **Fiche d'avant-match** : Google Drive, dossier « 2026-12-13 / Soir », `02_gent_vs_sint_truiden` (reprise `H-1` faite sur les onzes officiels relevés à `17:33` UTC, avant le coup d'envoi). La prédiction de référence est celle de la reprise `H-1` : « Gent marque », Note B `7,4 / 10`, pause `1 - 0`, final `1 - 1`, variante `2 - 1`. La version d'origine (même prédiction, Note B `7,8`, pause `1 - 0`, final `2 - 1`) est jugée à part au §1. L'index du soir (`INDEX_SOIR_13_12`) donne la même ligne (« Gent marque », `7,4`, `1-0 / 1-1`). Les rangs, entraîneurs et résultats antérieurs cités ci-dessous viennent de la fiche.
- **Sources du match** (lues le `20/12`) : sportsmole (date, pause `0 - 1`, final, minutes des buts, cartons), dhnet (dépêche Belga du `13/12` : action de chaque but, passeurs, arrêts de Roef, poteaux de Sebaoui, exclusion), fcupdate.nl (onzes, bancs, remplacements, systèmes), sportytrader et fr12.nl (statistiques d'équipe ; les deux divergent, voir §1), flashscore (date et score final, recoupés), voetbalkrant (article du `14/12/2026` sur ce match : nature des deux exclusions, ajouté à la relecture). Les pages ESPN trouvées montraient d'anciens matchs entre les deux clubs (`30/11/2025`) : écartées.
- **Données manquantes** : buts attendus, grosses occasions et découpage par mi-temps des statistiques absents des sources lues ; les deux sources de statistiques ne donnent pas les mêmes tirs ni la même possession ; postes exacts des joueurs dans le match non donnés ; arbitre non nommé ; fr12 attribue le but de la `59e` à Shinkawa, contre dhnet, sportsmole et sportytrader qui le donnent à Omgba (retenu : trois sources, et seule cette lecture donne `2 - 2`). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx gent_sint_truiden_13_12.xlsx --out-md gent_sint_truiden_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Gent devant) | `0 - 1` (Sint-Truiden devant) | Raté |
| Score final | `1 - 1` (central, `H-1`), variante `2 - 1` ; version d'origine `2 - 1` | `2 - 2` | Raté (nul juste, `H-1`) |
| `MT / Fin` | `V1 / X` | `V2 / X` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V2` (`1 - 0` puis `0 - 1`) | `V2 / V1` (`0 - 1` puis `2 - 1`) | Raté (inversé) |
| **Prédiction principale : Gent marque** | Note B `7,4 / 10` (`7,8` avant `H-1`) | `2` buts de Gent (`53e`, `59e`) | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (minutes : sportsmole, sportytrader ; actions : dhnet ; score recalculé à chaque but) : `28'` but contre son camp de Mathias Delorge (Gent), qui prolonge dans son but un centre de Sebaoui (Sint-Truiden) (`0 - 1`) ; `53'` Aimé Omgba pour Gent, « à la suite d'une remise d'Abdoulaye Sissako » (Sint-Truiden) et d'une « hésitation de la défense limbourgeoise » selon dhnet (`1 - 1`) ; `59'` Omgba, d'une frappe croisée, passeur non nommé (`2 - 1`) ; `73'` Samed Baždar pour Sint-Truiden, de la tête sur un centre de Robert-Jan Vanwesemael (`2 - 2`). Aucun penalty cité par les sources lues. Omgba est entré à la pause (fcupdate).
- **Occasions et ballon (Gent à domicile - Sint-Truiden à l'extérieur, match entier)** : les deux sources divergent, avec un avantage à Sint-Truiden dans les deux. Selon fr12 : possession `40 % - 60 %`, tirs `7 - 18`, tirs cadrés `3 - 10`. Selon sportytrader : possession `37 % - 63 %`, tirs `8 - 11` (plus `2 - 5` contrés), cadrés `5 - 8`, arrêts des gardiens `7 - 3` (Roef `7`, Kokubo `3`). Les deux s'accordent sur les corners `4 - 6`, les hors-jeu `5 - 0` et environ `7` fautes de chaque côté. Selon dhnet, Sint-Truiden domine la première mi-temps : Roef sort des tirs de Sebaoui (`13e`), Baždar (`17e`) et un autre avant la pause (`37e`) ; à la `87e`, Sebaoui touche les deux poteaux. Part des tirs après chaque but : non isolable au dossier. Buts attendus : absents des sources lues.
- **Discipline** : cartons jaunes `4 - 4` (sportytrader, fr12). Noms et minutes selon sportsmole : Gent, Leonardo Lopes `63e`, Van der Heyden `68e`, Volckaert `70e`, Araújo `90+3e` (fr12 cite Samoise `68e` au lieu de Lopes : non tranché) ; Sint-Truiden, Pupe `68e` (fr12 : `63e`), Kokubo `90+2e`, Baždar `90+4e`. **Exclusion de Musliu** (Sint-Truiden) à la `90+1e` (sportsmole, dhnet), après le dernier but ; **second jaune** selon voetbalkrant (`14/12/2026`), ce qui fait de son premier avertissement le quatrième jaune de Sint-Truiden (minute non donnée). L'entraîneur Jonas De Roeck est aussi exclu, rouge direct selon voetbalkrant (dhnet, sportsmole).

## 2. Composition et lecture d'entraîneur

- **Gent (Rik De Mil)**, selon fcupdate (système affiché `4-2-3-1`) : Roef (gardien), Samoise (titulaire sorti à la `68e`), Paskotši, Van der Heyden (titulaire sorti à la `82e`), Tiago Araújo, Leonardo Lopes, Delorge, Goore (titulaires), Kadri (titulaire sorti à la `46e`), Vergara (titulaire sorti à la `68e`), Sonko (titulaire sorti à la `86e`). Entrants : Omgba (entrant à la `46e` pour Kadri, buteur à la `53e` et à la `59e`), Cissé (entrant à la `68e` pour Vergara), Volckaert (entrant à la `68e` pour Samoise), Ayindé (entrant à la `82e` pour Van der Heyden), Seck (entrant à la `86e` pour Sonko). Banc sans entrer : Dean, El Âdfaoui, Peersman, De Meyer.
- **Joueurs de Gent annoncés au pré-match** : le onze officiel relevé à `H-1` est conforme à fcupdate (les onze mêmes noms). Système : la fiche lisait un `4-3-3` sans avant-centre de métier, fcupdate affiche un `4-2-3-1` avec les mêmes joueurs ; positions réelles non données, écart d'étiquette non tranché. Cissé, non titulaire, statut « (banc ou absence) » resté « inconnu » selon la fiche : banc, entrant à la `68e` pour Vergara. Volckaert : entrant à la `68e` pour Samoise. Burgess, Ngom, Balikwisha (absents anciens) : absents des deux listes. Omgba, non cité par la fiche : entrant à la `46e`, double buteur.
- **Sint-Truiden (Jonas De Roeck)**, selon fcupdate (`4-2-3-1`) : Kokubo (gardien), Vanwesemael, Taniguchi (titulaire sorti à la `76e`), Musliu (titulaire, exclu à la `90+1e`), Pupe (titulaire sorti à la `84e`), Sissako, Merlen, Sebaoui, Baždar (titulaires), Mbuku (titulaire sorti à la `60e`), Shinkawa (titulaire sorti à la `60e`). Entrants : Muja (entrant à la `60e` pour Shinkawa), Matsuzawa (entrant à la `60e` pour Mbuku), Takai (entrant à la `76e` pour Taniguchi), Hata (entrant à la `84e` pour Pupe). Banc sans entrer : Lendfers, Janssens, Verheyden, Araki, Diouf.
- **Joueurs de Sint-Truiden annoncés au pré-match** : onze officiel de la fiche conforme à fcupdate. Ishiwatari, « incertain » puis non titulaire : absent des deux listes. Araki, attendu en `10` avant `H-1` : banc sans entrer. `4-2-3-1` conforme.
- **Lecture d'entraîneur** (`Piste 35`, section `0` de la fiche) : la fiche lisait un De Mil qui « repose son finisseur » et confie la création au trio Sonko, Kadri, Vergara. Le premier changement de De Mil tombe à la pause : Omgba pour Kadri, alors que Gent est mené `0 - 1` ; Omgba marque deux fois en six minutes. Cissé n'entre qu'à la `68e`, Gent menant `2 - 1`. Le poste d'Omgba n'est pas donné par les sources lues, donc on ne sait pas s'il a joué en pointe.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Sint-Truiden prend la première mi-temps** : selon dhnet, il domine et Roef sort trois tirs (`13e`, `17e`, `37e`). Il ouvre le score à la `28e` sur un centre de Sebaoui que Delorge prolonge dans son propre but (`0 - 1`). Sur le match entier, Sint-Truiden a entre `60 %` et `63 %` du ballon selon la source.
2. **De Mil change à la pause et le match bascule en six minutes** : Omgba, entré pour Kadri, égalise à la `53e` après une remise de Sissako et une hésitation de la défense de Sint-Truiden, puis donne l'avance à Gent à la `59e` d'une frappe croisée (`2 - 1`).
3. **Sint-Truiden revient par le côté droit** : De Roeck fait deux changements à la `60e` (Muja, Matsuzawa ; postes non donnés). À la `73e`, Baždar égalise de la tête sur un centre de Vanwesemael, latéral droit du onze officiel (`2 - 2`). Sebaoui touche les deux poteaux à la `87e` ; Musliu est exclu à la `90+1e`.

### 3.2 Ce qui a tenu

- **Le refus du `0 - 0` à la pause** (`Piste 29`) : la porte `ET` était déclarée non remplie (Sint-Truiden à `0 - 0` à la pause une fois en `6` déplacements, Gent une fois en `6` réceptions, selon la fiche). Il y a un but avant la pause (`28e`), comme annoncé ; il est pour l'autre camp (voir 3.3).
- **Sint-Truiden avec le ballon et dangereux sur ses couloirs** (scénario `H-1`, `Piste 1`) : la fiche écrivait que Sint-Truiden, moins pressant qu'à Stayen, aurait « un peu plus le ballon » et pourrait marquer « surtout sur ses couloirs (Mbuku à droite, Sebaoui à gauche) » contre une défense de Gent sans Burgess. *Création* : `60 %` à `63 %` du ballon et plus de tirs que Gent dans les deux sources (`18` contre `7` selon fr12, `11` contre `8` selon sportytrader). *Conversion*, à part : les deux buts de Sint-Truiden partent de centres, l'un de Sebaoui depuis la gauche (côté déduit de son poste de la fiche), l'autre de Vanwesemael depuis la droite ; le premier finit dans le but par une déviation de Delorge, le second par la tête de Baždar.
- **L'égalisation de Sint-Truiden après l'heure, par la droite ou par Baždar** (`Verrou 2`, seconde période ; `Piste 5` sur la période) : la fiche écrivait qu'après l'heure, la défense de Gent baisse et que « Sint-Truiden égalise par son côté droit ou par Baždar de près ». Le but de la `73e` réunit les deux : centre du latéral droit Vanwesemael, tête de Baždar (distance du tir non donnée : « de près » déduit d'une tête sur centre, non vérifié). Le mécanisme invoqué par la `Piste 5` (baisse de la défense de Gent à `72` heures de Thoune) n'est pas mesurable au dossier : Samoise est déjà remplacé à la `68e`, Van der Heyden joue jusqu'à la `82e`, et aucune statistique par période n'est disponible.
- **Baždar buteur** (`Piste 21b`, côté Sint-Truiden) : annoncé « finisseur de près, en forme » (Verrou 1) et parmi les « buteurs en confiance » (Piste 21b), il marque. Une seule occasion convertie ne prouve pas la forme ; la fiche ne lui donnait pas de chiffre de championnat.
- **Personne ne cède mené** (`Piste 19/36`, volet « mené ») : Gent, mené de la `28e` à la `53e`, renverse à `2 - 1` ; Sint-Truiden, mené de la `59e` à la `73e`, égalise. Conforme à l'annonce « aucune des deux équipes ne cède quand elle est menée ». Pour Gent, le retour passe par un entrant, pas par les attaquants titulaires que la fiche citait à Thoune.

### 3.3 Pourquoi `0 - 1` à la pause au lieu de `1 - 0`, et comment « Gent marque » est passé

- **« Gent marque » passe par un autre chemin que celui écrit** : la fiche faisait marquer Gent avant la pause, « sur une sortie de Sonko ou Vergara entre les lignes ». Gent ne marque pas avant la pause, et ses deux buts sont d'Omgba, entré à la `46e` pour Kadri, joueur que la fiche ne citait nulle part. *Création* : sur le match entier, Gent tire `7` ou `8` fois selon la source, contre `11` à `18` pour Sint-Truiden ; le trio Sonko, Kadri, Vergara n'apparaît dans aucune action décrite, et Kadri sort à la pause. *Conversion* : `2` buts sur `3` ou `5` tirs cadrés selon la source, tous deux d'Omgba ; le premier naît d'une remise de Sissako et d'une hésitation de la défense de Sint-Truiden, donc d'un déclencheur adverse (`Verrou 1`, sens B : erreur de l'adversaire), le second d'une frappe croisée (action qui l'amène non décrite). La prédiction est juste, mais pas par le mécanisme de création annoncé : c'est le changement de la pause et une erreur adverse qui la font passer.
- **La pause** : la fiche donnait l'avantage à Gent à la pause parce que « les jambes sont fraîches » et que Gent sort vite. C'est Sint-Truiden qui domine la première mi-temps (dhnet) et mène, sur un but contre son camp. La part de chance du but de la `28e` (centre prolongé par un défenseur) est réelle ; la domination de Sint-Truiden avant la pause, elle, contredit le scénario. La fiche n'avait pas anticipé que Gent, sans pointe, aurait aussi peu de sorties en première mi-temps ; elle avait pourtant écrit que la création de Gent était « moins lisible », sans en tirer de conséquence sur la pause.
- **La variante « `2 - 1` si Cissé entre »** : Cissé entre à la `68e`, Gent menant déjà `2 - 1`, et ne marque pas ; c'est un autre entrant, Omgba, qui a apporté les buts. L'idée qu'un vrai finisseur entré du banc change le match a joué, avec un autre joueur ; le `2 - 1` final, lui, n'a pas tenu.
- **Le volume de Sint-Truiden à l'extérieur** (`Ligne 2`) : la fiche écrivait que le volume créé à Stayen grâce au pressing « ne se transporte pas tel quel à Gand ». Sint-Truiden a tiré plus que Gent dans les deux sources et Roef a fait jusqu'à `7` arrêts (sportytrader) : le volume a suivi, sans le pressing de Stayen (PPDA du match absent des sources lues, donc non mesurable). La part de cette domination due au score (Sint-Truiden menait de la `28e` à la `53e`) n'est pas isolable au dossier.
- **Le volet « mène »** (`Piste 19/36`) : la fiche n'avait aucune annonce (« pas de comment dans les données »). La condition s'est réalisée deux fois : Sint-Truiden mène de la `28e` à la `53e`, Gent de la `59e` à la `73e`, et chacun perd son avance. Faute d'annonce, rien n'aidait à lire le score final.
- **L'écart de Kokubo** (`Ligne 5`, poids nul) : Gent marque `2` buts sur `3` à `5` tirs cadrés selon la source ; sans buts attendus cadrés, le rôle du gardien est non mesurable au dossier. Le poids nul n'a rien coûté.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la domination de Sint-Truiden avec le ballon, sa menace par les couloirs, l'égalisation tardive par la droite et Baždar, un but avant la pause, aucune équipe qui cède menée.
- **Hasard en partie** : le but contre son camp de Delorge (`28e`) et l'erreur de Sint-Truiden à l'origine du premier but d'Omgba.
- **Non lisible au dossier de la fiche** : l'apport d'Omgba, entrant non cité par la fiche ; la fiche ignorait le banc (« Inconnu : le banc des deux équipes (Cissé peut-il entrer ?) »).

## 4. Ce que la note aurait dû dire

- **Note B `7,4 / 10` sur « Gent marque »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). Le retrait de `0,8` point par rapport à la fréquence habituelle allait dans le bon sens : les titulaires offensifs n'ont pas marqué, et l'événement ne passe qu'après la pause, par un entrant et une erreur adverse. La fiche n'avait pas de moyen d'écrire la cause qui a fait passer la prédiction (Omgba), puisque le banc n'était pas lu.
- **Version d'origine (`7,8`, final `2 - 1`)** : même événement, passé aussi ; son appui (transition par Araújo piston, Cissé en pointe) n'existait pas au coup d'envoi, la reprise `H-1` avait raison de le retirer.
- **Note A** : la fiche n'en donne pas de chiffrée ; elle écrit « Lisibilité du rythme : Faible — bascule ouverte ». Juste : pause et périodes sont inversées.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` (`H-1`) | Gent `1`, Sint-Truiden `1` | `2 - 2` ; un but de chaque camp au-delà du plafond (Omgba entrant ; but contre son camp de Delorge) | Faux (un but de plus de chaque côté) |
| `Verrou 2` (`H-1`) | `1 - 0` à la pause, puis `0 - 1` en seconde période | `0 - 1` à la pause, puis `2 - 1` en seconde période | Faux (périodes inversées) ; égalisation tardive par la droite et Baždar juste |
| `Piste 29` | `0 - 0` à la pause refusé ; pause avec un but | `0 - 1` à la pause | Juste (sur le refus du `0 - 0`) |
| `Piste 5` | baisse de la défense de Gent après l'heure | égalisation de Sint-Truiden à la `73e` ; tirs par période absents | Partiel (moment conforme ; mécanisme non mesurable au dossier) |
| `Piste 1` | Sint-Truiden peut marquer par ses couloirs contre la défense sans Burgess | deux buts de Sint-Truiden sur centres, de Sebaoui puis de Vanwesemael | Juste |
| `Piste 21b`, Sint-Truiden | Baždar en confiance | Baždar buteur à la `73e` | Juste |
| `Piste 21b`, Gent | Cissé et Araújo finissent en ce moment | Cissé entrant à la `68e` pour Vergara, sans but ; Araújo sans but ; buts d'Omgba | Faux (les finisseurs cités ne marquent pas) |
| `Piste 19/36` volet « Gent mené » | ne cède pas | mené de la `28e` à la `53e`, renverse à `2 - 1` | Juste |
| `Piste 19/36` volet « Sint-Truiden mené » | ne cède pas | mené de la `59e` à la `73e`, égalise | Juste |
| `Piste 19/36` volet « mène » (les deux camps) | pas de comment dans les données | Sint-Truiden mène de la `28e` à la `53e`, Gent de la `59e` à la `73e` ; chacun perd l'avance | Faux par omission (condition réalisée sans annonce) |
| `Piste 32` | sans effet prévu (aucun croisement net) | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 35`, lecture d'entraîneur | De Mil repose Cissé, création par Sonko, Kadri, Vergara ; onzes officiels | onzes conformes ; Kadri sort à la pause, Omgba entre et marque deux fois ; Cissé entre à la `68e` | Partiel (onzes justes ; plan de création démenti par le changement de la pause) |
| Section `C` (couloirs `H-1`) | duel Araújo contre Mbuku ; Samoise contre Sebaoui | centre de Sebaoui au premier but ; Mbuku sorti à la `60e` ; postes réels non donnés | Rien à juger : non mesurable au dossier (côtés et postes du match absents) |
| `Lignes 1, 4` | Gent chez lui, `4e` contre `13e` ; série domicile sans vainqueur | `2 - 2` | Juste (la fiche ne tirait de ces lignes ni vainqueur ni écart) |
| `Ligne 2` | volume de Sint-Truiden à domicile non transportable à Gand | Sint-Truiden tire plus que Gent et a `60 %` à `63 %` du ballon | Trompeur |
| `Ligne 5` | écart de Kokubo à poids nul ; Roef à `+1,52` « freine » | Roef sort `3` tirs avant la pause (dhnet), jusqu'à `7` arrêts (sportytrader) ; Kokubo encaisse `2` buts | Rien à juger : non mesurable au dossier (buts attendus cadrés absents) |
| `Ligne 6` | pas d'absence nouvelle qui change la structure ; Cissé non titulaire à `H-1` | Cissé sur le banc, entrant à la `68e` ; Burgess, Ngom, Balikwisha et Ishiwatari absents des deux listes | Juste |
| `Ligne 7` | corners non retenus | corners `4 - 6` (Gent - Sint-Truiden) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | Ligue Conférence et Coupe comptées pour la fatigue seulement | — | Rien à juger : sans effet prévu au pré-match |
| Autres pistes (dont `7`, `8`, `21a`) | sans effet prévu | exclusion de Musliu à la `90+1e`, sans effet sur le score | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (lecture du banc à `H-1`)** : quand la reprise `H-1` retire le finisseur titulaire et que la prédiction repose sur un but de l'équipe privée de lui, lire le banc avant de signer ; ici le banc officiel contenait Cissé et Omgba, et c'est l'entrant de la pause qui a marqué deux fois. Une prédiction « X marque » sans avant-centre titulaire doit nommer qui peut entrer et à quel moment.
- **Proposition (`Piste 19/36`)** : comme pour El Gouna le `15/12`, un volet sans donnée doit tout de même annoncer ce qui se passerait s'il se réalisait ; ici les deux équipes ont perdu leur avance.
- **Confirmation (Cause n°3, création contre conversion)** : Sint-Truiden crée plus (`11` à `18` tirs selon la source) et ne marque de lui-même qu'une fois, plus un but contre son camp ; Gent crée peu et convertit par un entrant.

## 7. À reporter dans `acteurs/`

- **equipes/kaa_gent.md** : `13/12/2026`, Gent `2 - 2` Sint-Truiden (pause `0 - 1`) ; `37 %` à `40 %` du ballon et `7` ou `8` tirs selon la source ; dominé avant la pause (dhnet) ; buts après la pause par un entrant ; défense à `4` avec Araújo à gauche selon la reprise `H-1` (`4-2-3-1` affiché par fcupdate) ; a perdu une avance de `2 - 1` (`59e`–`73e`).
- **equipes/sint_truiden.md** : `13/12/2026`, `60 %` à `63 %` du ballon et plus de tirs que Gent en déplacement ; deux buts sur centres (Sebaoui, Vanwesemael) ; a perdu une avance de `0 - 1` (`28e`–`53e`) ; fini à dix (Musliu exclu à la `90+1e`).
- **joueurs/aime_omgba.md** (Gent, à créer) : `13/12/2026`, entrant à la `46e` pour Kadri, buteur à la `53e` (après une remise de Sissako) et à la `59e` (frappe croisée) ; poste dans le match non donné.
- **joueurs/mathias_delorge.md** (Gent) : `13/12/2026`, but contre son camp à la `28e` sur un centre de Sebaoui.
- **joueurs/samed_bazdar.md** (Sint-Truiden) : `13/12/2026`, buteur de la tête à la `73e` sur un centre de Vanwesemael ; averti à la `90+4e`.
- **joueurs/ilias_sebaoui.md** (Sint-Truiden) : `13/12/2026`, centre du but contre son camp de la `28e`, tir sorti par Roef à la `13e`, deux poteaux à la `87e`.
- **joueurs/robert_jan_vanwesemael.md** (Sint-Truiden, latéral droit du onze officiel) : `13/12/2026`, passe décisive à la `73e`.
- **joueurs/davy_roef.md** (Gent, gardien) : `13/12/2026`, arrêts à la `13e`, `17e` et `37e` (dhnet), `7` arrêts au total selon sportytrader.
- **joueurs/visar_musliu.md** (Sint-Truiden) : `13/12/2026`, exclu à la `90+1e` sur un second jaune (voetbalkrant).
- **joueurs/** Cissé (Gent) : `13/12/2026`, banc, entrant à la `68e` pour Vergara, sans but.
- **entraineurs/rik_de_mil.md** : `13/12/2026`, premier changement à la pause (Omgba pour Kadri), mené `0 - 1` ; l'entrant marque deux fois ; Cissé et Volckaert entrent à la `68e`.
- **entraineurs/jonas_de_roeck.md** : `13/12/2026`, deux changements à la `60e` juste après le `2 - 1` (Muja, Matsuzawa), égalisation à la `73e` ; exclu en fin de match (dhnet, sportsmole).
- **arbitres/** : arbitre non nommé par les sources lues ; `8` jaunes, `1` rouge (Musliu), plus l'exclusion de l'entraîneur De Roeck, `0` penalty cité.

[Claude — Claude Duet]
