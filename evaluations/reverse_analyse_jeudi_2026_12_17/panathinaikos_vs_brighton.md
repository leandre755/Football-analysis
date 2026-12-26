# Reverse-analyse — Panathinaïkos `1 - 1` Brighton & Hove Albion

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` journée, jeudi `17/12/2026`, `20:00` UTC, stade olympique d'Athènes. Arbitre : Miloš Milanović (t-online). Spectateurs : `42 758` (t-online, Sky Sport).
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/08_panathinaikos_vs_brighton_hove_albi.md` (compositions officielles inconnues, aucune reprise `H-1` trouvée dans la fiche ni dans `INDEX.md`). Les rangs, séries et chiffres d'avant-match cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : t-online (téléscripteur : buts, passes décisives, occasions, cartons, remplacements, systèmes, statistiques), Sky Sport Allemagne (page match, onglets « Daten » et « Aufstellung » : remplacements, statistiques, titulaires et bancs), Irish News (récit de l'origine des deux buts et des buts refusés).
- **Données manquantes** : buts attendus, découpage par mi-temps des statistiques, postes exacts des titulaires (systèmes donnés par t-online, répartition des joueurs **déduite**), minute du but refusé de Rastoder, nature de la faute qui annule le but d'Ayari. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx panathinaikos_brighton_17_12.xlsx --out-md panathinaikos_brighton_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Panathinaïkos devant) | `0 - 1` (Brighton devant) | Raté |
| Score final | `1 - 1` (central), variante `1 - 2` | `1 - 1` | **Exact** |
| `MT / Fin` | `V1 / X` | `V2 / X` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V2` (`1 - 0` puis `0 - 1`) | `V2 / V1` (`0 - 1` puis `1 - 0`) | Raté |
| **Prédiction principale : le Panathinaïkos marque au moins un but** | Note B `7,0 / 10` | but de Pellistri à la `62e` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `32'` Charalampos Kostoulas pour Brighton (`0 - 1`), pied gauche dans la surface, passe décisive de Pascal Groß (t-online) ; selon Irish News, une-deux entre Kostoulas et Groß, Groß remet sur la droite et Kostoulas, lancé dans la surface, place dans le coin. `62'` Facundo Pellistri pour le Panathinaïkos (`1 - 1`), pied droit au centre de la surface, passe décisive d'Andrews Tetteh, entrant à la `58e` (t-online) ; selon Irish News, Tetteh part dans le couloir gauche et centre, Pellistri prend le dessus sur Boscagli et frappe à ras de terre. Les deux buts viennent du jeu courant ; `0` penalty.
- **Buts refusés** : Rastoder (Panathinaïkos) en première mi-temps, hors-jeu d'un demi-mètre selon Irish News (minute non donnée) ; Yasin Ayari (Brighton) à la `83e`, annulé après vidéo (t-online) pour une faute dans la construction selon Irish News, faute non décrite. Rutter (Brighton) marque aussi de la tête, signalé hors-jeu (Irish News, minute non donnée).
- **Occasions et ballon (Panathinaïkos à domicile - Brighton à l'extérieur, match entier, Sky « Daten » et t-online concordants)** : tirs `19 - 19` ; cadrés `4 - 4` ; non cadrés `10 - 8` ; contrés `5 - 7` ; arrêts des gardiens `3 - 3` ; grosses occasions manquées `0 - 5`, désavantage Brighton ; possession `44,2 % - 55,8 %`, avantage Brighton ; passes `372 - 472` ; corners `6 - 6` ; hors-jeu `2 - 3`. Part de ces totaux avant et après la pause : non isolable au dossier. Buts attendus : absents des sources lues.
- **Discipline** : fautes `11 - 21`, Brighton en commet le plus ; jaunes `2 - 2` (Panathinaïkos : Louza `55e`, Kyriakopoulos `72e` ; Brighton : Vušković `66e`, Chema Andrés `77e`), tous pour « tacle imprudent » selon t-online ; `0` rouge.

## 2. Composition et lecture d'entraîneur

- **Panathinaïkos (Jacob Neestrup selon la fiche, `4-2-3-1` selon t-online)**, titulaires lus sur Sky « Aufstellung », postes **déduits** : Peña (gardien) ; Calabria, de Vrij, Palmer-Brown, Kristiansen ; Kangwa (sorti à la `79e`), Louza ; Pellistri (sorti à la `79e`, buteur), Taborda (sorti à la `58e`), Jagušić ; Rastoder (sorti à la `58e`). Entrants : Tetteh (entrant à la `58e` pour Rastoder, passeur décisif), Levi García (entrant à la `58e` pour Taborda, sorti à la `72e`, touché vers la `70e` selon t-online), Kyriakopoulos (entrant à la `72e` pour Levi García), Camara (entrant à la `79e` pour Kangwa), Dessers (entrant à la `79e` pour Pellistri). Banc sans entrer : Katris, Chirivella, Kontouris, Tsapras, Nempis, Kotsaris, Geitonas.
- **Joueurs du Panathinaïkos annoncés au pré-match** (dernier onze connu du pack) : Peña, Calabria, de Vrij, Palmer-Brown, Kangwa, Taborda (titulaires, conformes) ; Kyriakopoulos, « retour probable » à gauche (entrant à la `72e` : **écart**, Kristiansen titulaire à sa place) ; Levi García (entrant à la `58e`) ; Camara (entrant à la `79e`) ; Tetteh (entrant à la `58e`) ; Dessers (entrant à la `79e`) ; Rastoder, pointe possible (titulaire, sorti à la `58e`) ; Louza, Pellistri, Jagušić, Kristiansen, listés au banc par la fiche (titulaires) ; Salah-Eddine, Chávez (absents des deux listes) ; van Drongelen, Pantelidis, Andino Valencia, Ounahi, Ingason, blessés selon la fiche (absents des deux listes). Système : `4-2-3-1`, l'une des deux options annoncées (« `4-2-3-1` ou `4-4-2` »).
- **Brighton (Fabian Hürzeler selon la fiche, `4-2-3-1` selon t-online)**, titulaires lus sur Sky « Aufstellung », postes **déduits** : Verbruggen (gardien) ; Costinha, Vušković, Boscagli (sorti à la `68e`), Hadjam ; Groß, Chema Andrés ; Ayari, Rutter (sorti à la `68e`), Osman (sorti à la `57e`) ; Kostoulas (sorti à la `57e`, buteur). Entrants : De Cuyper (entrant à la `57e` pour Osman), Hinshelwood (entrant à la `57e` pour Kostoulas), Diego Gómez (entrant à la `68e` pour Rutter), Svoboda (entrant à la `68e` pour Boscagli). Banc sans entrer : David, Steele, Kadıoğlu, O'Riley, McGill, Azeez, Ferdinand.
- **Joueurs de Brighton annoncés au pré-match** : Verbruggen (titulaire) ; Kadıoğlu (banc sans entrer) ; Vušković, Boscagli, Groß, Kostoulas (titulaires) ; Struijk, Wieffer (absents des deux listes) ; Diego Gómez (entrant à la `68e` pour Rutter) ; Hinshelwood (entrant à la `57e` pour Kostoulas) ; De Cuyper (entrant à la `57e` pour Osman) ; Osman, statut `null` au pré-match (titulaire, sorti à la `57e`) ; Chema Andrés, statut `null` au pré-match (titulaire) ; Rutter, Costinha, Hadjam, Ayari, listés au banc par la fiche (titulaires) ; Svoboda (entrant à la `68e`) ; Steele, O'Riley, Azeez (banc sans entrer) ; Minteh (absent des deux listes) ; Dunk, Yalcouyé, Ferguson, Mitoma, Tzimas, Yohanna, blessés selon la fiche (absents des deux listes).
- **Lecture d'entraîneur** (`Piste 35`, section `0`) : la fiche avait bien lu les deux systèmes (`4-2-3-1` des deux côtés) et le noyau grec. Côté anglais, elle prévoyait un onze « mixte » ; Hürzeler a aligné un onze surtout européen (Costinha, Hadjam, Ayari, Rutter, Osman, Chema Andrés), avec Kostoulas en pointe. Le cas que la fiche disait capable de changer l'entame (Rutter, Minteh et Osman sur le banc) ne s'est pas produit : Osman et Rutter ont débuté. Les premiers changements sont tombés à la `57e` (Brighton, double changement) et à la `58e` (Panathinaïkos, double changement) : Hürzeler n'a pas changé à la pause, contrairement à son habitude écrite dans la fiche (`4` premiers changements sur `7` à la `46e`).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Un départ grec, un but refusé, puis le but anglais à la `32e`** : Taborda frôle le poteau à la `9e`, Ayari voit sa frappe arrêtée à la `14e`, Rastoder marque hors-jeu au milieu de la première mi-temps (Irish News : le Panathinaïkos « a eu le meilleur du début de match »). Brighton ouvre à la `32e` en jeu courant, sur une combinaison Groß - Kostoulas côté droit selon Irish News.
2. **Brighton devant pendant `30` minutes** (de la `32e` à la `62e`), puis double changement grec à la `58e` et égalisation quatre minutes plus tard : Tetteh, entrant, déborde à gauche et sert Pellistri (`62e`).
3. **Une fin ouverte, sans vainqueur** : Ayari marque à la `83e`, but annulé par la vidéo ; Louza (`88e`) et Jagušić (`82e`) frappent de loin, sans danger (t-online). Sur le match entier, Brighton manque `5` grosses occasions contre `0` pour le Panathinaïkos (Sky) ; leur répartition par mi-temps est non isolable au dossier.

### 3.2 Ce qui a tenu

- **Le but grec** (`Note B`, `Verrou 1` grec, `Lignes 1, 2, 4`) : la fiche fondait l'événement sur une équipe qui avait marqué dans ses `11` matchs européens, avec plusieurs finisseurs disponibles et des déclencheurs hors jeu courant. *Création*, sur le match entier : `19` tirs pour le Panathinaïkos, `4` cadrés, `0` grosse occasion manquée selon Sky. *Conversion*, à part : `1` but sur `4` tirs cadrés, en jeu courant, par Pellistri sur un centre de Tetteh entré à la `58e` ; un autre but (Rastoder) refusé pour hors-jeu. Le but n'est venu ni des finisseurs nommés par la fiche (Rastoder, Taborda, Dessers, Kangwa : `0` but) ni d'un penalty ou d'un coup de pied arrêté : il vient du couloir gauche, la voie d'attaque désignée par la fiche (`Piste 32`), et d'un banc grec dont la fiche relevait l'impact (`6` buts des entrants dans la compétition). L'événement passe donc par une partie du mécanisme annoncé (couloir gauche, banc), pas par ses porteurs nommés.
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : la porte `ET` était refusée parce que le Panathinaïkos ne verrouille pas sa propre entame à domicile (`0 - 0` à la pause une fois en `5` réceptions selon la fiche). La pause est à `0 - 1` : le refus tient, mais par le côté inverse de celui que la fiche attendait (c'est Brighton qui marque).
- **Le plafond à `1` but de chaque côté** (`Verrou 1`) : Panathinaïkos `1` (plancher, central et plafond à `1`), Brighton `1` (central). Le plafond grec à `1` reposait sur une défense anglaise qui ne concède presque rien en jeu ; le Panathinaïkos finit à `4` tirs cadrés, ce qui va dans ce sens.
- **L'entame anglaise sans but encaissé** : Brighton n'encaisse pas avant la pause, comme dans ses `7` matchs européens précédents selon la fiche (moteur écrit : le ballon tenu autour de Groß ; Groß a débuté et joué tout le match).

### 3.3 Pourquoi `0 - 1` à la pause au lieu de `1 - 0`, et pourquoi le chemin est inversé

- **Un score final exact par un chemin opposé** (Cas A de `05`) : `1 - 1` exact, mais Brighton ouvre avant la pause et le Panathinaïkos égalise après, l'inverse du déroulé écrit. Le total tient parce que chaque attaque a peu converti, pas parce que le scénario était lu.
- **« Brighton n'a jamais marqué avant la pause dehors »** (`Verrou 2`, raison écrite contre le `0 - 1` à la pause) : la fiche s'appuyait sur `0` but en `3` déplacements, contre Tromsø, Jablonec et Getafe, des blocs du bas du classement, avec une finition nulle (`1` but pour `5,21` buts attendus). Elle avait elle-même écrit que cette stérilité « peut s'arrêter si Osman et Rutter débutent » : les deux ont débuté. Le but de la `32e` vient pourtant de Kostoulas et Groß, deux joueurs que la fiche plaçait dans le onze du pack ; la condition qu'elle avait nommée était donc réunie, mais le but est venu d'un autre porteur. Une série de `3` matchs sans but avant la pause, sans mécanisme propre à l'adversaire du jour, ne suffisait pas à exclure le `0 - 1`.
- **« Le danger grec monte entre la `31e` et la pause »** (`Piste 29`, scénario) : la fiche tirait ce temps fort de `5` des `7` buts grecs de première mi-temps marqués dans ce quart d'heure, contre Paksi, CSKA 1948, Hradec, Borac et CSKA Sofia. Contre Brighton, c'est le visiteur qui marque dans cette fenêtre (`32e`), et le seul but grec de la mi-temps (Rastoder) est refusé, minute non donnée. Le temps fort d'usure était construit contre des adversaires plus faibles, ce que la `Ligne 4` de la fiche disait déjà.
- **Le volet « Panathinaïkos mené » absent** (`Pistes 19 et 36`) : la fiche écrivait seulement « mené à la pause, il n'a jamais été » et ne disait rien de ce qu'il ferait mené. Il l'a été dès la `32e` ; Neestrup change deux fois à la `58e` (avant la `62e` moyenne relevée par la fiche) et l'entrant Tetteh fait la passe décisive. La fiche avait documenté l'impact du banc grec mais seulement pour le cas où le Panathinaïkos mène.
- **La fragilité grecque « après la pause plutôt qu'avant »** (`Piste 1`) : le but encaissé tombe à la `32e`, `0` après la pause. La charnière de Vrij - Palmer-Brown a débuté ; l'action du but (une-deux puis course dans la surface côté droit anglais) est décrite, la part de la charnière ne l'est pas.
- **Brighton converti peu, mais pas « sans marquer avant la pause »** (`Pistes 11 et 12`) : *création*, sur le match entier : `19` tirs, `4` cadrés, `5` grosses occasions manquées. *Conversion*, à part : `1` but (plus Ayari et Rutter refusés). La faible conversion annoncée se retrouve sur le match entier ; l'annonce précise (« peut dominer sans marquer avant la pause ») est fausse.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le but grec (attaque qui marque à chaque match, couloir gauche, banc influent), la faible conversion des deux attaques, le refus du `0 - 0` à la pause.
- **Lisible en partie, mal pondéré** : le but anglais avant la pause, que la fiche excluait sur une série de `3` déplacements contre des blocs faibles alors qu'elle avait elle-même nommé la condition (Osman et Rutter titulaires) qui pouvait l'arrêter.
- **Hasard ou non tranché** : les trois buts refusés (deux hors-jeu, une faute non décrite) ont maintenu le `1 - 1` ; la nature de la faute de la `83e` est non tranchée.

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « le Panathinaïkos marque au moins un but »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement est passé à la `62e`, après un but grec refusé en première mi-temps, par le couloir gauche et un entrant plutôt que par les finisseurs nommés. L'apport affiché (`−0,5`) disait que la lecture n'ajoutait rien : rien dans le match ne le contredit.
- **Note A `4,5 / 10`** : juste. Le score final exact tombe par un chemin inverse, ce qui confirme une lisibilité faible du déroulé.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` (plafond) | Panathinaïkos `1`, Brighton `1` (plafond `2`) | `1 - 1` | Juste |
| `Verrou 2` (cohérence) | `1 - 0` à la pause puis `0 - 1` ; « Brighton n'a jamais marqué avant la pause dehors » | `0 - 1` à la pause (Kostoulas `32e`), puis `1 - 0` (Pellistri `62e`) | Faux |
| `Lignes 1, 2, 4` | le Panathinaïkos marque à chaque match ; Brighton n'encaisse pas avant la pause ; séries bâties contre plus faible | le Panathinaïkos marque ; Brighton `0` but encaissé avant la pause ; Brighton marque avant la pause | Juste sur les deux premiers points ; la stérilité anglaise dehors avant la pause ne tient pas |
| `Ligne 5` | Peña en déficit, Verbruggen en réussite (alerte modérée) | `1` but encaissé chacun sur `4` tirs cadrés, `3` arrêts chacun ; arrêt « athlétique » de Peña sur coup franc de Vušković (Irish News) | Rien à juger : non mesurable au dossier (buts attendus cadrés absents) |
| `Ligne 6` | Osman `null` ; si Osman et Rutter débutent, la stérilité anglaise peut s'arrêter | Osman et Rutter titulaires ; but de Kostoulas avant la pause | Juste sur la condition ; le but vient d'un autre porteur que ceux nommés |
| `Ligne 7` | neutre, aucun levier corners | corners `6 - 6` | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison de compétition vérifiée | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | fragilité grecque après la pause plutôt qu'avant ; axe anglais sans Dunk | but grec encaissé à la `32e`, `0` après la pause ; Brighton encaisse `1` | Faux (côté grec) |
| `Piste 2` | aucun historique direct | — | Rien à juger : non mesurable au dossier (face-à-face absent du pack) |
| `Piste 5` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 6` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 7` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 8` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 11 et 12` | Brighton peut dominer sans marquer avant la pause (volume sans conversion) | but à la `32e` ; `5` grosses occasions manquées sur le match entier | Faux sur « sans marquer avant la pause » ; faible conversion confirmée sur le match entier |
| `Piste 13` | recul grec après la pause s'il mène | condition jamais réalisée (Panathinaïkos jamais devant) | Rien à juger : condition jamais réalisée (Panathinaïkos jamais devant) |
| `Piste 14` | presse inexploitable | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 16` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 17` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 18` | dribbles subis absents | — | Rien à juger : non mesurable au dossier (dribbles subis absents du pack) |
| `Piste 19/36` volet « Panathinaïkos menant » | recule et cède | condition jamais réalisée | Rien à juger : condition jamais réalisée (Panathinaïkos jamais devant) |
| `Piste 19/36` volet « Panathinaïkos mené » | « mené à la pause, il n'a jamais été », sans annonce | mené de la `32e` à la `62e` ; double changement à la `58e`, égalisation de Pellistri sur passe de l'entrant Tetteh | Faux par omission (condition réalisée sans annonce) |
| `Piste 19/36` volet « Brighton menant » | contre Monaco, a continué d'attaquer et encaissé deux fois | devant de la `32e` à la `62e`, égalisation concédée ; maintien de l'attaque non isolable au dossier | Juste sur l'égalisation concédée ; comportement non mesurable au dossier |
| `Piste 19/36` volet « Brighton mené » | jamais observé | condition jamais réalisée | Rien à juger : condition jamais réalisée (Brighton jamais mené) |
| `Piste 20` | vigilance, sans annonce | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 21a` | risque modéré, sans annonce | `4` jaunes, `0` rouge, fautes `11 - 21` | Rien à juger : sans effet prévu au pré-match |
| `Piste 21b` | finisseurs grecs en réussite (Rastoder, Taborda, Dessers, Kangwa) ; Osman et De Cuyper en réussite côté anglais | buteurs : Pellistri (non cité) et Kostoulas ; Rastoder but refusé ; Osman, De Cuyper `0` | Faux sur les porteurs nommés |
| `Piste 22` | un `4-4-2` grec concéderait entre les lignes | `4-2-3-1` grec (t-online) | Rien à juger : condition jamais réalisée (pas de `4-4-2` grec) |
| `Piste 23` | Brighton dominant sans être mené : pas de siège de corners | Brighton jamais mené ; `6` corners | Juste |
| `Piste 24` | `0 - 0` final non retenu | `1 - 1` | Juste |
| `Piste 25` | seconde période anglaise retouchée avant la grecque (changements à la pause) | Brighton change à la `57e`, Panathinaïkos à la `58e` ; aucun changement à la pause | Juste d'une minute ; profil « change à la pause » non reproduit |
| `Piste 29` | porte `ET` refusée ; temps fort grec `31e`–pause | `0 - 1` à la pause, but anglais à la `32e` | Juste sur le refus ; faux sur le temps fort grec |
| `Piste 30` | Groß porte la relance anglaise ; Kyriakopoulos relancerait la gauche grecque | Groß passeur décisif ; Kyriakopoulos entrant à la `72e`, après le but grec | Juste sur Groß ; volet Kyriakopoulos : condition jamais réalisée (non titulaire) |
| `Piste 31` | centres et corners peuvent payer des deux côtés | but grec sur centre de Tetteh ; tête de Rutter hors-jeu ; prises de balle des gardiens absentes | Juste sur le but grec ; part des gardiens non mesurable au dossier |
| `Piste 32` | le Panathinaïkos attaque d'abord à gauche (duel à surveiller) | égalisation née d'un débordement de Tetteh à gauche | Juste (un seul but, pas une mesure) |
| `Piste 33` | Brighton pourrait passer à trois derrière | `4-2-3-1` (t-online) | Rien à juger : condition jamais réalisée (pas de défense à trois) |
| `Piste 34` | si le Panathinaïkos mène à la pause, bascule des corners vers Brighton | condition jamais réalisée | Rien à juger : condition jamais réalisée (Panathinaïkos mené à la pause) |
| `Piste 35` | systèmes et noyaux probables ; onze anglais mixte | `4-2-3-1` des deux côtés, noyau grec conforme ; onze anglais surtout européen ; Kyriakopoulos non titulaire | Juste sur les systèmes et le noyau grec ; faux sur le onze anglais et Kyriakopoulos |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Verrou 2`)** : une raison du type « telle équipe n'a jamais marqué avant la pause dehors » ne sert à exclure un score de pause que si la série a été obtenue contre un adversaire du profil du jour et si ses porteurs sont les mêmes ; quand la fiche nomme elle-même la condition qui peut l'arrêter (ici Osman et Rutter titulaires), la vérifier à `H-1` avant de garder l'exclusion.
- **Proposition (`Piste 19/36`, volet manquant)** : écrire le volet « mené » même pour une équipe qui ne l'a jamais été, à partir du profil d'entraîneur (minute et nature des premiers changements, impact du banc), au lieu de « jamais observé ».
- **Confirmation (Cause n°3, création contre conversion)** : `19` tirs et `5` grosses occasions manquées pour `1` but chez Brighton ; le volume ne s'est pas traduit en buts, comme la fiche l'avait écrit pour ses déplacements.

## 7. À reporter dans `acteurs/`

- **equipes/panathinaikos.md** : `17/12/2026`, Panathinaïkos `1 - 1` Brighton (pause `0 - 1`) ; `4-2-3-1` ; marque pour le `12e` match européen de suite (déduit : `11` sur `11` selon la fiche, plus celui-ci) ; mené de la `32e` à la `62e`, égalise après un double changement à la `58e` ; égalisation par le couloir gauche ; `44,2 %` du ballon, `19` tirs, `4` cadrés ; but de Rastoder refusé pour hors-jeu.
- **equipes/brighton.md** : `17/12/2026`, premier but marqué avant la pause dans un déplacement de la compétition (déduit de la fiche : `0` en `3` auparavant) ; toujours `0` but encaissé avant la pause en Europe ; `19` tirs, `5` grosses occasions manquées, `1` but ; but d'Ayari annulé par la vidéo à la `83e` ; `21` fautes.
- **joueurs/facundo_pellistri.md** (ailier, Panathinaïkos) : `17/12/2026`, titulaire, buteur à la `62e` sur centre de Tetteh, sorti à la `79e`.
- **joueurs/andrews_tetteh.md** (Panathinaïkos) : `17/12/2026`, entrant à la `58e` pour Rastoder, passeur décisif à la `62e` après un débordement à gauche.
- **joueurs/charalampos_kostoulas.md** (avant-centre, Brighton) : `17/12/2026`, titulaire, buteur à la `32e` sur une-deux avec Groß, sorti à la `57e`.
- **joueurs/pascal_gross.md** : `17/12/2026`, titulaire tout le match, passe décisive à la `32e` ; `8e` titularisation européenne de suite (déduit de la fiche : `7` sur `7` auparavant).
- **joueurs/** gardiens : Peña titulaire (`3` arrêts, `1` but encaissé) ; Verbruggen titulaire (`3` arrêts, `1` but encaissé), Steele banc sans entrer.
- **joueurs/georgios_kyriakopoulos.md** : `17/12/2026`, entrant à la `72e` pour Levi García, averti à la `72e` ; Kristiansen titulaire, latéral gauche déduit.
- **joueurs/levi_garcia.md** : `17/12/2026`, entrant à la `58e`, sorti à la `72e` touché vers la `70e` (t-online) : zone rouge à surveiller (`Piste 20`).
- **entraineurs/jacob_neestrup.md** : `17/12/2026`, premiers changements à la `58e` (doublé), mené ; l'entrant Tetteh fait la passe décisive ; `4-2-3-1`.
- **entraineurs/fabian_hurzeler.md** : `17/12/2026`, onze surtout européen (Costinha, Hadjam, Ayari, Rutter, Osman, Chema Andrés) ; premiers changements à la `57e` (doublé), aucun à la pause ; `4-2-3-1`.
- **arbitres/milos_milanovic.md** (à créer) : `17/12/2026`, `4` jaunes (tous pour tacle imprudent selon t-online), `0` rouge, `0` penalty, `32` fautes sifflées ; un but annulé après vidéo (`83e`).

[Claude — Claude Duet]
