# Reverse-analyse — FK Kauno Žalgiris `0 - 3` Freiburg

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` et dernière journée, jeudi `17/12/2026`, `20:00` UTC, stade S. Dariaus ir S. Girėno, Kaunas. Arbitre : Urs Schnyder (t-online ; c'est celui qu'annonçait la fiche d'avant-match), `3 524` spectateurs (t-online).
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/09_fk_kauno_zalgiris_vs_freiburg.md` (composition officielle `null`, aucune reprise `H-1` datée trouvée dans le dossier). Les rangs (`35e` contre `4e`), entraîneurs, chiffres de la phase de ligue et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026` vers `08:45` UTC) : t-online (téléscripteur : pause, buts et passeurs, onzes, remplacements, cartons, possession, tirs cadrés, passes, fautes, hors-jeu, corners), Sky Sport Allemagne onglet « Daten » (possession, tirs, tirs cadrés, grosses occasions manquées, corners, fautes, hors-jeu, cartons, arrêts, passes), soccerstats.com (buts et minutes, possession, corners, recoupés), bulinews (onzes confirmés et dispositions, blessure de Matanović, récit), karlobag.eu (récit : blessures, actions des buts, occasions lituaniennes, temps additionnel), Volksstimme (pause, buts, blessure du gardien).
- **Données manquantes** : buts attendus (t-online donne `0,09` et `0,19` « après la pause » sans dire quelle équipe a lequel : inutilisable) ; découpage par mi-temps des tirs et des corners ; bancs complets ; postes exacts des joueurs dans le match (les dispositions sont **déduites** de l'ordre des lignes chez bulinews ; t-online écrit `5-3-2` pour Kauno). Sources contradictoires : minute du but de Grifo (`45+5e` chez t-online, Sky, soccerstats, bulinews ; `45+6e` chez Volksstimme), minute de l'entrée de Kreković (`30e` chez t-online, `31e` chez karlobag), action du troisième but (passe de Yamamoto selon t-online, course en solitaire selon karlobag), arrêts des gardiens chez Sky (`1` pour Kauno, `2` pour Freiburg) incompatibles avec ses propres tirs cadrés (`1` pour Kauno, `3` pour Freiburg, qui a marqué `3` buts ; karlobag décrit aussi une tête d'Irié arrêtée à la `59e`). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx kauno_freiburg_17_12.xlsx --out-md kauno_freiburg_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (Freiburg devant) | `0 - 2` | Raté (issue juste) |
| Score final | `1 - 3` (central), variante `1 - 2` | `0 - 3` | Raté (issue juste) |
| `MT / Fin` | `V2 / V2` | `V2 / V2` | Juste |
| `1re MT / 2e MT` séparées | `V2 / V2` (`0 - 1` puis `1 - 2`) | `V2 / V2` (`0 - 2` puis `0 - 1`) | Juste |
| **Prédiction principale : Freiburg ne perd pas** | Note B `7,2 / 10` | victoire de Freiburg `0 - 3` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (score recalculé à chaque but) : `43'` Matthias Ginter (`0 - 1`), de la tête sur un coup franc de Vincenzo Grifo venu de la droite (t-online, Volksstimme, bulinews) ; `45+5'` Grifo (`0 - 2`), servi par une longue passe de Ginter, rentré de la gauche vers l'axe et frappe enroulée (t-online, karlobag, bulinews) ; `90+3'` Max Rosenfelder (`0 - 3`), à six mètres, passe de Rihito Yamamoto selon t-online, après une course en solitaire selon karlobag (action **non tranchée** entre les deux récits). Aucun penalty.
- **Le fait du match** : à la `7e`, le gardien lituanien Tomas Švedkauskas perd connaissance après un choc avec Cyriaque Irié sur un centre, est évacué sur civière et remplacé par Deividas Mikelionis (entrée à la `13e`) ; Motiejus Burba sort blessé vers la `30e`. Selon karlobag, ces deux arrêts ont valu `8` minutes de temps additionnel à la première mi-temps : le but du `0 - 2` tombe dans ce temps-là.
- **Occasions et ballon (Kauno à domicile - Freiburg à l'extérieur, match entier)** : possession `29 % - 71 %` (Sky, t-online, soccerstats), avantage Freiburg ; tirs `6 - 10` (Sky ; t-online, mise en page ambiguë, semble donner `3 - 10`), avantage Freiburg ; tirs cadrés `1 - 3` (Sky, t-online) ; grosses occasions manquées `1 - 0` (Sky) ; corners `2 - 7` (Sky, t-online, soccerstats), avantage Freiburg ; passes `290 - 707`, réussite `72,4 % - 89,7 %` (Sky). Occasions lituaniennes décrites par karlobag : frappe d'Edokpolor à côté (`52e`), occasion de Renan Oliveira après une erreur d'Engelhardt et frappe lointaine de Sirgėdas, toutes deux arrêtées par Backhaus (minutes non données). Buts attendus : absents (voir en-tête). Part de ces totaux après le `0 - 1` de la `43e` : non isolable au dossier.
- **Discipline** : fautes `10 - 11` (Kauno - Freiburg) ; hors-jeu `1 - 1` ; cartons jaunes `1 - 1` : Yuito Suzuki (Freiburg, `53e`), Renan Oliveira (Kauno, `89e`) ; `0` carton rouge (t-online, Sky).

## 2. Composition et lecture d'entraîneur

- **Kauno Žalgiris (Željko Sopić)**, onze confirmé par bulinews et t-online : Švedkauskas (gardien, titulaire sorti à la `13e`, blessé) ; Moutachy, Lekiatas, Tolordava, Hernández, Edokpolor (titulaires ; Edokpolor sorti à la `77e`) ; Burba (titulaire sorti à la `30e` selon t-online, `31e` selon karlobag, blessé), Karashima, Slivka, Kalik (titulaires ; Kalik sorti à la `77e`) ; Debeljuh (titulaire sorti à la `46e`). Disposition : `5-4-1` selon l'ordre des lignes de bulinews (déduit), `5-3-2` selon t-online ; dans les deux cas, cinq joueurs derrière. Entrants : Mikelionis (entrant à la `13e` pour Švedkauskas, capitaine selon bulinews), Kreković (entrant à la `30e` pour Burba), Renan Oliveira (entrant à la `46e` pour Debeljuh, averti à la `89e`), Konatar (entrant à la `77e` pour Edokpolor), Sirgėdas (entrant à la `77e` pour Kalik).
- **Joueurs de Kauno annoncés au pré-match** : Kastrati, « suspension probable » (ni titulaire ni entrant ; banc non lu, donc banc sans entrer ou absent des deux listes : non tranché) ; Moutachy, latéral droit probable (titulaire ; placé à droite de la ligne de cinq selon l'ordre de bulinews, déduit) ; Debeljuh, pointe probable (titulaire sorti à la `46e`, `0` but) ; Tolordava et Konatar, options au poste de latéral droit (Tolordava titulaire dans la ligne de cinq, poste exact non donné ; Konatar entrant à la `77e` pour Edokpolor) ; Renan, sur le banc du dernier onze connu (entrant à la `46e`). Schéma : le `5-4-1` que la fiche donnait comme possible (« comme à Lugano »), pas le `4-1-4-1` de son scénario.
- **Freiburg (Julian Schuster, `4-2-3-1` selon l'ordre de bulinews et t-online)** : Backhaus (gardien, titulaire) ; Treu (titulaire sorti à la `57e`), Ginter (titulaire, buteur et passeur), Rosenfelder (titulaire, buteur), Makengo (titulaire sorti à la `57e`) ; Eggestein, Engelhardt (titulaires) ; Irié (titulaire), Suzuki (titulaire sorti à la `57e`, averti à la `53e`), Grifo (titulaire sorti à la `77e`, buteur et passeur) ; Höler (titulaire sorti à la `67e`). Entrants : Kübler (entrant à la `57e` pour Treu), Günter (entrant à la `57e` pour Makengo), Goto (entrant à la `57e` pour Suzuki), Yamamoto (entrant à la `67e` pour Höler, passeur du `0 - 3` selon t-online), Beste (entrant à la `77e` pour Grifo).
- **Joueurs de Freiburg annoncés au pré-match** (« probable » : Backhaus, Kübler, Ginter, Eggestein, Grifo, Suzuki, Irié, Matanović) : Backhaus, Ginter, Eggestein, Grifo, Suzuki, Irié titulaires, conformes ; Kübler, entrant à la `57e` pour Treu (**écart** : annoncé titulaire) ; Matanović, absent (« légère blessure au pied » selon bulinews ; « angeschlagen » selon Volksstimme), **écart** ; Engelhardt, « suspension probable » (titulaire : **écart**, la fiche s'était trompée sur son statut) ; Scherhant et Muslija, blessés annoncés (ni titulaires ni entrants ; banc non lu) ; Beste, Höler, Treu, le dernier onze connu : Höler et Treu titulaires, Beste entrant à la `77e`. Freiburg a donc aligné un onze mêlé des deux compositions envisagées par la fiche, sans Matanović.
- **Lecture d'entraîneur** (`Pistes 25, 35`) : Schuster fait un triple changement à la `57e` (Kübler, Günter, Goto), dans la fenêtre annoncée (« vers la `58e`-`68e` ») ; Sopić, mené `0 - 2`, change à la pause (Renan pour Debeljuh), comme annoncé quand il est mené, mais avec un seul changement libre puisque deux avaient déjà été imposés par les blessures avant la `31e`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Un bloc lituanien à cinq qui tient `42` minutes** : Kauno aligne cinq joueurs derrière et laisse le ballon (`29 %` sur le match entier). Le `0 - 0` tient jusqu'à la `43e`, malgré la sortie du gardien titulaire dès la `7e` (remplaçant entré à la `13e`) et celle de Burba vers la `30e`.
2. **Deux buts allemands entre la `43e` et la `45+5e`** : le premier sur un coup de pied arrêté (coup franc de Grifo de la droite, tête de Ginter), le second sur une longue passe de Ginter pour Grifo, qui rentre de la gauche et enroule. Le second tombe dans les `8` minutes de temps additionnel nées des deux blessures (karlobag).
3. **Une seconde période gérée** : Freiburg change trois fois à la `57e`, Kauno ne cadre que `1` tir sur le match entier ; le `0 - 3` arrive à la `90+3e` par un défenseur central, Rosenfelder.

### 3.2 Ce qui a tenu

- **Freiburg ne perd pas** (`Lignes 1, 2, 4`, Note B) : la fiche le fondait sur l'écart de niveau et sur un bloc lituanien qui avait cédé au moins `3` buts contre chacun des quatre adversaires classés du `5e` au `17e` rang, avec le même entraîneur. *Création*, sur le match entier : Freiburg tire `10` fois contre `6`, garde `71 %` du ballon et obtient `7` corners contre `2`. *Conversion*, à part : `3` buts, dont un sur coup de pied arrêté (Ginter) et un sur une frappe de Grifo, son seul tir du match selon karlobag (statistique Opta rapportée), sans Matanović, le finisseur que la fiche citait en premier. Kauno concède `3` buts, comme contre chacun des quatre adversaires classés du `5e` au `17e` selon la fiche (`3` ou `4` à chaque fois) ; il était cette fois à cinq derrière, ce qui n'était pas la structure décrite par la fiche (voir 3.3).
- **Le plafond allemand** (`Verrou 1`, Freiburg : plancher `2`, centre `3`, plafond `3`) : `3` buts, au centre de la fourchette.
- **Kauno mené ne revient pas** (`Piste 19/36`, volet « Kauno mené ») : la fiche écrivait que Kauno « ne s'effondre pas toujours, mais ne revient jamais » une fois mené. Mené dès la `43e`, Kauno ne marque pas et ne cadre qu'un tir sur le match entier (part après la `43e` non isolable au dossier).
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : la porte `ET` était refusée parce que Kauno encaissait avant la pause contre le haut du tableau et que Freiburg n'avait connu aucune pause vierge en `7` matchs européens. Freiburg mène `0 - 2` à la pause. Le délai (`43e`) est traité en 3.3.
- **Les changements des deux entraîneurs** (`Piste 25`) : triple changement de Schuster à la `57e`, changement de Sopić à la pause une fois mené.
- **Le bloc bas à cinq** (`Piste 16`) : la fiche le donnait comme possible, avec pour effet « plus de centres et de corners allemands, sans fermer la `1re` MT ». Il est aligné ; Freiburg obtient `7` corners (la fiche relevait `7,7` par déplacement) et ouvre sur un coup de pied arrêté avant la pause.

### 3.3 Pourquoi `0 - 2` à la pause et `0 - 3` au lieu de `0 - 1` et `1 - 3`

- **Le but lituanien n'est pas venu** (`Verrou 1`, Kauno : centre `1`, sens B) : la fiche le fondait non sur la création (faible, `0,6` grosse occasion par match en première mi-temps selon elle) mais sur des déclencheurs : Debeljuh, « clinique et efficace sur corner », deux gardiens qui captent peu les centres, `0,41` penalty par match pour l'arbitre. Aucun ne s'est produit : Debeljuh sort à la `46e` sans but, Kauno n'obtient que `2` corners, aucun penalty n'est sifflé. *Création* lituanienne : `6` tirs, `1` cadré, `1` grosse occasion manquée selon Sky (occasion de Renan après une erreur d'Engelhardt, arrêtée par Backhaus, selon karlobag). *Conversion* : `0` but. Le sens B restait un ensemble de déclencheurs possibles, pas un moteur : la fiche avait raison de l'écrire comme une réserve, mais le centre à `1` but reposait entièrement sur lui. Un centre posé sur des déclencheurs hors jeu courant, sans création, aurait dû être `0` avec la variante `1`.
- **Le sprint d'entame allemand n'a pas eu lieu** (`Piste 29`, partie régime d'entame) : la fiche relevait que Freiburg avait marqué `4` de ses `5` buts de première mi-temps avant la `15e`, « indication, pas un mécanisme », et voyait Kauno fragile d'entame. Ici, `0 - 0` jusqu'à la `43e`. Ce qui a changé : Kauno a aligné cinq défenseurs au lieu du `4-1-4-1` à une seule sentinelle sur lequel la fiche fondait la fragilité d'entame (Brann, Brighton, Lugano) ; à Lugano déjà à cinq, selon la fiche, Kauno avait encaissé `3` buts avant la `32e`, donc le bloc à cinq n'explique pas seul le délai. Les deux blessures ont aussi coupé le jeu environ `8` minutes (karlobag). Le pourquoi précis du délai reste **non tranché** (tirs par période absents).
- **Le `0 - 2` à la pause écarté sur une habitude** (`Verrou 2`) : la fiche refusait un `0 - 2` à la pause parce que « Freiburg n'a jamais marqué `2` buts dans une première période européenne (`5` buts en `7` `1res` MT) ». C'est une série, pas un mécanisme ; elle tombe ici, et le second but arrive dans un temps additionnel de `8` minutes que personne ne pouvait prévoir. L'erreur porte sur la méthode (une série sans cause sert de plafond) plus que sur la lecture du match.
- **La répartition des buts allemands par mi-temps** (`Piste 13`) : la fiche voyait le temps fort de Freiburg après la `60e`, avec son banc. Freiburg marque `2` fois avant la pause et `1` seule fois après, à la `90+3e`, par Rosenfelder (titulaire) ; le passeur selon t-online, Yamamoto, est entré à la `67e`. Le banc a pesé sur le dernier but au plus (action non tranchée entre les deux récits).
- **Les statuts de joueurs** (`Piste 35`, `Ligne 6`) : Engelhardt annoncé suspendu probable et titulaire ; Matanović présenté comme présent et en grande forme (RTL cité par la fiche), absent sur blessure au pied ; Kübler entrant. Aucun de ces écarts n'a changé le sens du match : Freiburg marque `3` fois sans Matanović, par Ginter et Grifo, que la fiche citait (Ginter « buteur de la tête sur corner le `10/12` », Grifo `10` passes clés).
- **Le gardien lituanien** (`Ligne 5`, `Piste 31`) : la fiche lisait Švedkauskas (neutre, capte peu les centres). Il sort à la `7e`, blessé en sortant sur un centre ; c'est Mikelionis, gardien remplaçant non lu par la fiche, qui encaisse les `3` buts, dont une tête sur coup franc. Le croisement « gardien qui capte peu + équipe qui centre » ne se juge donc pas sur le gardien annoncé.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la victoire de Freiburg, ses `3` buts, sa domination du ballon et des corners, un Kauno qui ne revient pas une fois mené, le bloc à cinq de Sopić (donné comme possible), les fenêtres de changements des deux entraîneurs.
- **Hasard** : la blessure du gardien titulaire à la `7e` et les `8` minutes de temps additionnel dans lesquelles tombe le `0 - 2`.
- **Mal lu** : le centre lituanien à `1` but, posé sur des déclencheurs sans création ; le plafond « jamais `2` buts avant la pause » posé sur une série ; les statuts d'Engelhardt et de Matanović.
- **Non tranché** : l'action du `0 - 3`, le pourquoi du `0 - 0` jusqu'à la `43e`.

## 4. Ce que la note aurait dû dire

- **Note B `7,2 / 10` sur « Freiburg ne perd pas »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe avec trois buts de marge ; il n'est acquis à deux buts d'écart qu'à la `45+5e`, et le match est resté à `0 - 0` jusqu'à la `43e`. Le seul frein nommé (`-0,3` : un but lituanien sur balle arrêtée ou penalty et un Freiburg qui gaspille) ne s'est pas produit.
- **Note A `5,5 / 10`** : juste. La fiche écrivait que le sens était lisible et le score exact non ; le score final (`0 - 3`) ne figurait pas parmi les scores proches qu'elle citait (`1 - 2`, `1 - 3`, `0 - 2`), à un but de deux d'entre eux.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Lignes 1, 2, 4` | Freiburg supérieur ; Kauno cède `3` buts contre le haut du tableau | `0 - 3`, `71 %` du ballon, `10` tirs contre `6` | Juste |
| `Verrou 1`, Freiburg | plancher `2`, centre `3`, plafond `3` | `3` buts | Juste |
| `Verrou 1`, Kauno | plancher `0`, centre `1`, plafond `1` (sens B : Debeljuh, balle arrêtée, penalty) | `0` but ; `2` corners, `0` penalty, Debeljuh sorti à la `46e` | Faux sur le centre (déclencheurs non réalisés, création faible) ; dans la fourchette |
| `Verrou 2` | `0 - 1` à la pause puis `1 - 2` ; `0 - 2` à la pause refusé (jamais `2` buts en `1re` MT) | `0 - 2` à la pause, `0 - 1` en `2e` MT | Faux (refus posé sur une série) |
| `Piste 29` | `0 - 0` à la pause refusé ; avantage de Freiburg à la pause ; sprint d'entame allemand (indication) | `0 - 2` à la pause, premier but à la `43e` | Juste sur la pause ; faux sur l'entame |
| `Piste 13` | temps fort allemand de `2e` MT par le banc vers la `60e` | `2` buts avant la pause, `1` après (`90+3e`, passeur entrant selon t-online) | Faux sur la répartition ; rôle du banc non tranché |
| `Piste 16` | `5-4-1` possible : plus de centres et de corners allemands, `1re` MT non fermée | ligne de cinq alignée ; `7` corners allemands ; but sur coup franc à la `43e` | Juste (volet « moins de transitions » non mesurable au dossier) |
| `Piste 19/36` volet « Kauno mené » | ne revient jamais | mené dès la `43e`, `0` but, `1` tir cadré sur le match | Juste |
| `Piste 19/36` volet « Freiburg menant à la pause » | gère, l'adversaire ne presse pas | `0 - 1` en `2e` MT, `0` but encaissé | Juste |
| `Piste 19/36` volet « Freiburg mené » | non attendu | — | Rien à juger : condition jamais réalisée (Freiburg jamais mené) |
| `Piste 36`, à `0 - 0` et après | Kauno attend bas ; Freiburg menant laisse des contres en `2e` MT | `29 %` de ballon pour Kauno ; `0 - 3` à la `90+3e`, action non tranchée | Juste sur le bloc bas ; contres non tranchés |
| `Piste 25` | Schuster change vers la `60e` ; Sopić change à la pause quand il est mené | triple changement à la `57e` ; Renan entrant à la `46e` | Juste |
| `Piste 35`, onzes annoncés | Freiburg probable avec Kübler et Matanović ; Engelhardt suspension probable ; Kauno sans Kastrati, Moutachy latéral droit | Matanović absent, Kübler entrant, Engelhardt titulaire ; Kastrati ni titulaire ni entrant (banc non lu) ; Moutachy titulaire | Partiel |
| `Ligne 6` | producteurs allemands présents ; absence de Kastrati sans effet | Matanović absent ; Freiburg marque par Ginter et Grifo | Partiel (Matanović non prévu, sans effet sur le sens) |
| `Ligne 5` | gardiens neutres, poids nul | Švedkauskas sorti à la `7e` (remplacé à la `13e`) | Rien à juger : condition jamais réalisée (le gardien annoncé n'a joué que `13` minutes) |
| `Piste 31` | avantage à Freiburg sur les centres face à un gardien qui capte peu | tête de Ginter sur coup franc de Grifo ; gardien sur le terrain : Mikelionis, non lu au pré-match | Partiel (événement conforme, gardien différent) |
| `Piste 21b` | Grifo et Matanović nets ; Debeljuh clinique | Grifo buteur ; Matanović absent ; Debeljuh `0` but, sorti à la `46e` | Partiel |
| `Piste 30` | Freiburg relance par Ginter, aucune coupure | longue passe de Ginter sur le `0 - 2` | Juste |
| `Piste 22` | le milieu lituanien à une sentinelle cède entre les lignes | Kauno à cinq derrière, pas en `4-1-4-1` | Rien à juger : condition jamais réalisée (`4-1-4-1` à une sentinelle non aligné) |
| `Piste 5` | pas de chute physique allemande avant la `70e` | tirs par période absents | Rien à juger : non mesurable au dossier (tirs et buts attendus par période absents) |
| `Piste 18` | risque de pertes basses lituaniennes sous le pressing | pertes de balle absentes des sources | Rien à juger : non mesurable au dossier (pertes de balle absentes) |
| `Pistes 23, 34` | corners allemands en recul en `2e` MT si Freiburg mène | corners `2 - 7` sur le match ; découpage par mi-temps absent | Rien à juger : non mesurable au dossier (corners par mi-temps absents) |
| `Piste 33` | repli lituanien possible par le `5-4-1` | — | Rien à juger : annonce déjà jugée (Piste 16) |
| `Piste 6` | rotation allemande lourde moins probable | — | Rien à juger : annonce déjà jugée (Piste 35) |
| `Piste 8` | penalty possible comme déclencheur, sans annonce ; météo sans effet | `0` penalty | Rien à juger : sans effet prévu au pré-match |
| `Ligne 7` | corners non retenus comme prédiction | corners `2 - 7` (Kauno - Freiburg) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison des compétitions | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 7, 17` | non activées | — | Rien à juger : non activée au pré-match |
| `Pistes 1, 2, 11, 12, 14, 20, 21a, 24, 32` | sans effet prévu (`Piste 2` : jamais affrontés, `null`) | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Verrou 1`, sens B)** : quand le but d'une équipe repose uniquement sur des déclencheurs hors jeu courant (balle arrêtée, penalty, gardien adverse), sans création qui les soutienne, le centre de sa fourchette est `0` et le but devient la variante ; les déclencheurs ne font pas un centre.
- **Confirmation (habitude contre mécanisme, `03` §3)** : « jamais `2` buts en première mi-temps européenne » a servi de plafond à la pause sans cause écrite ; il tombe ici. Une série sans mécanisme ne plafonne pas un score.
- **Proposition (`Piste 29`)** : le régime d'entame d'un favori (« marque avant la `15e` ») se relit selon le schéma adverse ; un bloc à cinq annoncé comme possible doit être joint à la porte avec son effet sur l'entame (ici : tenu jusqu'à la `43e`).
- **Point de collecte** : la suspension au `3e` avertissement d'Engelhardt était donnée « probable » sans source ; il a débuté. Un statut disciplinaire non confirmé ne doit pas peser dans la composition probable.

## 7. À reporter dans `acteurs/`

- **equipes/kauno_zalgiris.md** (à créer) : `17/12/2026`, Kauno `0 - 3` Freiburg (pause `0 - 2`) ; cinq défenseurs alignés (`5-4-1` déduit de bulinews, `5-3-2` selon t-online) contre le `4e` de la phase de ligue ; `0 - 0` tenu jusqu'à la `43e` ; `29 %` du ballon, `6` tirs dont `1` cadré, `2` corners sur le match entier ; deux blessés avant la `31e` (gardien, Burba).
- **equipes/sc_freiburg.md** (à créer) : `17/12/2026`, `0 - 3` à Kaunas sans Matanović ; `4-2-3-1` ; `71 %` du ballon, `10` tirs, `7` corners ; deux buts entre la `43e` et la `45+5e` ; ouverture sur coup franc (Grifo pour Ginter) ; aucun but encaissé.
- **joueurs/matthias_ginter.md** : `17/12/2026`, buteur de la tête à la `43e` sur coup franc de Grifo venu de la droite (deuxième but de la tête sur balle arrêtée en deux matchs européens, après le corner du `10/12` selon la fiche d'avant-match) ; passeur du `0 - 2` par une longue passe.
- **joueurs/vincenzo_grifo.md** (à créer) : `17/12/2026`, titulaire (sorti à la `77e`), passeur à la `43e` sur coup franc, buteur à la `45+5e` (rentré de la gauche, frappe enroulée), un seul tir selon karlobag (Opta rapporté).
- **joueurs/igor_matanovic.md** : `17/12/2026`, absent, légère blessure au pied (bulinews).
- **joueurs/yannik_engelhardt.md** (à créer) : `17/12/2026`, titulaire malgré `3` jaunes relevés en phase de ligue par la fiche d'avant-match (pas suspendu) ; erreur à l'origine de l'occasion de Renan (karlobag).
- **joueurs/max_rosenfelder.md** (à créer) : `17/12/2026`, défenseur central titulaire, buteur à la `90+3e` (action non tranchée).
- **joueurs/** gardiens : Kauno, Tomas Švedkauskas sorti blessé (perte de connaissance après un choc avec Irié sur un centre, `7e`), remplacé à la `13e` par Deividas Mikelionis ; Freiburg, Backhaus titulaire, `0` but encaissé.
- **joueurs/motiejus_burba.md** : `17/12/2026`, titulaire sorti blessé vers la `30e`.
- **joueurs/lirim_kastrati.md** : `17/12/2026`, ni titulaire ni entrant (banc non lu) ; suspension non confirmée par une source lue.
- **entraineurs/zeljko_sopic.md** (à créer) : `17/12/2026`, ligne de cinq contre le `4e` (comme à Lugano selon la fiche d'avant-match) ; mené `0 - 2`, Renan pour Debeljuh à la pause ; deux changements forcés avant la `31e`.
- **entraineurs/julian_schuster.md** (à créer) : `17/12/2026`, triple changement à la `57e` à `0 - 2` ; onze mêlé du socle européen (Grifo, Irié, Suzuki) et du dernier onze de Bundesliga (Höler, Treu).
- **arbitres/urs_schnyder.md** (à créer) : `17/12/2026`, Kauno - Freiburg ; `2` jaunes, `0` rouge, `0` penalty, `21` fautes au total (Sky).

[Claude — Claude Duet]
