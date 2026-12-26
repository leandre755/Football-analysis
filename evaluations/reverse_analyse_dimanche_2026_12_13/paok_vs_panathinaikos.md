# Reverse-analyse — PAOK `1 - 2` Panathinaikos

- **Compétition et coup d'envoi** : Super League grecque (`14e` journée selon BeSoccer et 365scores), dimanche `13/12/2026`, `17:30` UTC, stade de la Toumba. Arbitre : Rade Obrenović (Slovénie), selon Gazzetta, Onsports et 365scores. Entraîneurs : Alessio Lisci (PAOK) et Jacob Neestrup (Panathinaikos), selon BeSoccer.
- **Fiche d'avant-match** : Google Doc `16_paok_vs_panathinaikos`, dossier Drive « 2026-12-13 / Soir ». La prédiction de référence est la **lecture rapide figée, envoyée avant le coup d'envoi** : « les deux équipes marquent », Note B `5,0 / 10`, pause `0 - 0`, fin `1 - 1`. La fiche complète a été écrite vers `17:55` UTC, **après le coup d'envoi** (sans regarder le score, selon elle) ; elle conclut elle-même « Aucune prédiction causale suffisamment lisible » (Note B `5,0`, non engagée) et demande de compter le match comme **non engagé selon la méthode**, la prédiction figée étant jugée à part comme observation. L'INDEX du soir ne donne aucune reprise datée avant le coup d'envoi. Compositions de la fiche : **officielles** (in.gr et Gazzetta, vues vers `16:30`–`16:41` UTC). Les rangs, la forme et les chiffres d'avant-match cités ci-dessous viennent de la fiche.
- **Sources du match** (lues le `20/12/2026`) : Gazzetta (compte rendu du `13/12/2026`, `21:34` heure grecque : pause, buts et actions, exclusion, remplacements, systèmes, arbitre, tirs et possession arrêtés à la `70e`), Sport24 (compte rendu : actions des buts, exclusion confirmée par l'assistance vidéo, but refusé de la `39e`, occasions), Onsports (compte rendu : avertissements sans minute, occasions), 365scores (score à la pause, tirs, tirs cadrés, possession, corners, arbitre), BeSoccer (`/lineups` : onzes, systèmes, bancs non utilisés, entraîneurs). Date du `13/12/2026` vérifiée sur chaque page ; des pages ESPN, statshub, pao.gr et cnn.gr ouvertes renvoyaient à d'anciens PAOK – Panathinaikos (`2022`, `2025`) et ont été écartées.
- **Données manquantes** : buts attendus (absents de 365scores et des comptes rendus) ; arrêts des gardiens ; fautes ; minutes des avertissements ; découpage des statistiques par mi-temps et par période à `11` contre `11` ou `10` contre `11`. Minute du but de Banza : `9e` selon Gazzetta, Sport24 et Onsports, `25e` sur la page 365scores (dont la liste d'événements est mal lisible) : la `9e` est retenue. La presse grecque est translittérée par la lecture : « Mpaba / Mpamba », « Kamara » (PAOK) et « Michailidis » sont donnés tels quels ; « Livai Garcia » = Levi García, « Ediagbe » = Ndiaye, « Lousé » = Louchet, « Soretire » = Shoretire, « Giagousitis » = Jagušić, « Christiansen » = Kristiansen (correspondances **déduites** des onzes de la fiche et de BeSoccer). La collecte n'est donc **pas complète** au sens de `05`. Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx paok_panathinaikos_13_12.xlsx --out-md paok_panathinaikos_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` (repère figé, porte `ET` déclarée non remplie) | `1 - 1` | Raté |
| Score final | `1 - 1` (repère figé), variante `1 - 0` | `1 - 2` | Raté |
| `MT / Fin` | `X / X` | `X / V2` | Raté |
| `1re MT / 2e MT` séparées | `X / X` (`0 - 0` puis `1 - 1`) | `X / V2` (`1 - 1` puis `0 - 1`) | Raté |
| **Prédiction figée : les deux équipes marquent** | Note B `5,0 / 10` (non engagée selon la méthode) | Panathinaikos marque à la `7e`, PAOK à la `9e` | **RÉUSSITE** (observation) |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (score recalculé à chaque but) : `7'` Levi García pour Panathinaikos (`0 - 1`) : Kangwa part sur la gauche et sert dans la surface, García tire du gauche, ras de terre ; Gazzetta ajoute que le tir est dévié par Diego Costa. `9'` Banza pour PAOK (`1 - 1`) : Zafeiris récupère le ballon et le sert, frappe puissante (Onsports : depuis l'entrée de la surface). `56'` Taborda pour Panathinaikos (`1 - 2`) : tête sur un centre de Kyriakopoulos venu de la gauche (passe décisive selon Sport24, Onsports et 365scores). Aucun penalty. Un but de PAOK à la `39e` (talonnade de Ndiaye sur un coup de pied arrêté) est refusé après vérification : le ballon n'avait pas entièrement franchi la ligne, Peña l'ayant repoussé (Gazzetta, Sport24, Onsports).
- **Exclusion** : `25'` Hatzidiakos (PAOK), **rouge direct**, à `1 - 1`, pour avoir fauché Dessers, lancé seul vers le but dans le dos de la défense ; décision confirmée par l'assistance vidéo (Sport24). PAOK joue à `10` pendant au moins `65` minutes plus le temps additionnel.
- **Occasions et ballon (PAOK à domicile - Panathinaikos à l'extérieur, match entier, 365scores)** : possession `36 % - 64 %`, avantage Panathinaikos ; tirs `11 - 22`, avantage Panathinaikos ; tirs cadrés `3 - 4` ; corners `4 - 9`, avantage Panathinaikos. À la `70e`, Gazzetta donnait `8 - 16` tirs (équipes non nommées, ordre déduit) et la même possession. Buts attendus : absents des sources lues. Part de ces totaux produite à `11` contre `11` (`25` premières minutes) : non isolable au dossier.
- **Autres faits** : `74'` tête de de Vrij sur la barre (sur corner de Louza selon Onsports) ; `90'` frappe de Rastoder repoussée par Tsiftsis (Onsports). Avertissements (Onsports, sans minute) : Kamara, Palmer-Brown, Kangwa, Tetteh, Rastoder ; « Kamara » peut désigner le milieu de Panathinaikos ou l'entrant de PAOK (non tranché).

## 2. Composition et lecture d'entraîneur

- **PAOK (Alessio Lisci, `4-4-2` selon Gazzetta et BeSoccer)** : Tsiftsis (gardien, titulaire) ; Elustondo, Diego Costa, Hatzidiakos (titulaire exclu à la `25e`), Giannoulis (titulaire sorti à la `78e`) ; Živković (capitaine, titulaire), Santamaría (titulaire sorti à la `78e`), Louchet (titulaire sorti à la `60e`), Zafeiris (titulaire sorti à la `78e`, passeur du but de Banza) ; Banza (titulaire sorti à la `30e`, buteur), Ndiaye (titulaire). Entrants (paires Gazzetta, Onsports, Sport24) : Michailidis (entrant à la `30e` pour Banza), Taylor (entrant à la `60e` pour Louchet), « Mpaba / Mpamba » (entrant à la `78e` pour Giannoulis), « Kamara » (entrant à la `78e` pour Santamaría), Shoretire (entrant à la `78e` pour Zafeiris ; `79e` selon Sport24). Banc sans entrer (BeSoccer) : Balomenos, Monastirlis, Bataoulas, Kosidis, Ugrešić, Chatsidis, Mythou.
- **Joueurs de PAOK annoncés au pré-match** : le onze officiel de la fiche est le onze réel, aux onze mêmes noms ; Santamaría, Ndiaye et Diego Costa, « retours » : titulaires (Santamaría sorti à la `78e`). **Taylor**, absence ancienne selon la fiche : **entrant à la `60e` pour Louchet** (**écart de lecture**). Kenny, Jakić, Pelkas, Chalov, Meïté, Pavlenka, Abdi Ali (absences anciennes) : absents des deux listes. Shoretire (cité comme option à gauche) : entrant à la `78e` pour Zafeiris.
- **Panathinaikos (Jacob Neestrup, `4-4-2` selon Gazzetta et BeSoccer, avec Kamara et Kangwa au centre, García et Taborda à côté, Tetteh et Dessers devant)** : Peña (gardien, titulaire) ; Calabria, Palmer-Brown, de Vrij (capitaine), Kyriakopoulos (titulaires, match complet) ; Kamara (titulaire sorti à la `57e`), Kangwa (titulaire) ; Levi García (titulaire sorti à la `85e`, buteur), Taborda (titulaire sorti à la `69e`, buteur) ; Tetteh (titulaire), Dessers (titulaire sorti à la `69e`). Entrants : Louza (entrant à la `57e` pour Kamara ; `58e` selon Sport24), Rastoder (entrant à la `69e` pour Dessers ; `68e` selon Onsports), Jagušić (entrant à la `69e` pour Taborda ; `68e` selon Sport24 et Onsports), Kristiansen (entrant à la `85e` pour García). Banc sans entrer (BeSoccer ; attribution des bancs faite d'après les minutes d'entrée, déduite) : Chaves, Kotsaris, Katris, Salah-Eddine, Tsapras, Chirivella, Nempis, Pellistri.
- **Joueurs de Panathinaikos annoncés au pré-match** : le onze officiel de la fiche est le onze réel. **van Drongelen**, non titulaire (cause non donnée) : absent des deux listes (banc lu chez BeSoccer). **Salah-Eddine**, absence ancienne selon la fiche : banc sans entrer selon BeSoccer (**écart**, attribution du banc déduite). Andino Valencia, Ounahi, Ingason, Pantelidis : absents des deux listes.
- **Systèmes** : PAOK en `4-4-2`, l'une des deux lectures de la fiche (« `4-4-2` ou `4-2-3-1` ») ; Panathinaikos en `4-4-2` selon Gazzetta et BeSoccer, au lieu du `4-2-3-1` lu par la fiche (même onze, rôle de Tetteh plus haut).
- **Lecture d'entraîneur** (section `0`) : les deux onzes étaient connus et justes. Après l'exclusion, Lisci sort un attaquant, Banza (`30e`), pour Michailidis, dont le poste n'est pas donné par les sources lues ; un rééquilibrage défensif est probable, non établi. Mené à `10` après la `56e`, il fait entrer Taylor (`60e`) puis trois joueurs à la `78e`. Neestrup remplace Kamara à la `57e`, juste après le `1 - 2`, et ses deux attaquants de pointe, Dessers et Taborda, vers la `69e`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Deux buts en deux minutes** : Panathinaikos ouvre à la `7e` par le côté gauche (Kangwa, García ; tir dévié par Costa selon Gazzetta), PAOK égalise à la `9e` sur une récupération de Zafeiris conclue par Banza. La prédiction figée est acquise à la `9e`.
2. **Le match bascule à la `25e`** : Hatzidiakos fauche Dessers lancé vers le but, rouge direct, à `1 - 1`. PAOK sort Banza à la `30e`. Un but de PAOK sur ballon arrêté est refusé à la `39e` (ballon pas entièrement entré). Pause `1 - 1`.
3. **Panathinaikos à `11` contre `10` prend l'avantage** : à la `56e`, Taborda reprend de la tête un centre de Kyriakopoulos venu de la gauche. Sur le match entier, Panathinaikos a `64 %` du ballon, `22` tirs contre `11` et `9` corners contre `4` ; la part de cette domination postérieure à l'exclusion est non isolable au dossier. De Vrij touche la barre à la `74e`.

### 3.2 Ce qui a tenu

- **Les deux équipes marquent** (prédiction figée) : acquis à la `9e`, à `11` contre `11`, donc sans dépendre de l'exclusion. *PAOK* : la fiche (Note B, cause « PAOK marque ») appuyait le but de PAOK sur sa configuration Santamaría–Zafeiris, Živković, Banza–Ndiaye, présente au complet. *Création*, observée : le but vient d'une récupération de Zafeiris et d'une frappe de Banza, deux porteurs nommés par la fiche ; c'est une action de récupération, pas l'attaque par la droite annoncée. *Conversion*, à part : `1` but sur `3` tirs cadrés de PAOK sur le match entier, plus un but refusé à la `39e`. *Panathinaikos* : la fiche ne donnait aucun mécanisme lisible (« création dehors contre le haut de tableau illisible », poids `0`) ; le but de la `7e` est un tir dévié après une course de Kangwa, que la fiche ne prévoyait pas.
- **Le refus de la porte `0 - 0`** (`Piste 29`) : la fiche déclarait la porte `ET` non remplie et la mi-temps « faible, `0 - 0`, `1 - 0` et `0 - 1` proches ». Deux buts dans les `9` premières minutes : le refus tenait ; c'est le repère `0 - 0`, gardé faute de mieux, qui tombe.
- **« Un but tôt ouvre le match »** (`Piste 19/36`) : but à la `7e`, puis `3` buts au total et `33` tirs (`11 - 22`) sur le match ; l'exclusion de la `25e` est une seconde cause d'ouverture, que la fiche ne pouvait pas prévoir, et qui empêche d'attribuer le volume de la suite au seul but précoce.
- **Panathinaikos tient le ballon** (Lignes 2 et 4, « presse haut et tient le ballon contre presque tout le monde ») : `64 %` de possession et `22` tirs ; à `11` contre `10` pendant au moins `65` minutes, ce qui gonfle ces totaux d'une part non isolable au dossier.

### 3.3 Pourquoi `1 - 1` à la pause au lieu de `0 - 0`, et `1 - 2` au lieu de `1 - 1`

- **La pause** : le `0 - 0` était un repère de boussole, pas une condition remplie (la fiche le dit elle-même) ; le match a ouvert deux buts avant la `10e`, par deux actions (course de Kangwa à gauche, récupération de Zafeiris) qu'aucune ligne de la fiche ne décrivait.
- **Le score final** : le `1 - 1` final reposait sur deux équipes à `11` ; l'exclusion de Hatzidiakos à la `25e` sur une course de Dessers dans le dos de la défense de PAOK change la seconde période. La fiche ne lisait pas la charnière Hatzidiakos–Costa face à la profondeur de Dessers (aucune annonce de discipline ni de duel défensif de ce type) ; Piste 8 (arbitre) était « sans sens prévu », arbitre inconnu.
- **Le côté gauche de Panathinaikos** (`Piste 32`) : la fiche écrivait que Panathinaikos attaque « avec une menace plus forte à droite » (Calabria, Taborda), « face à Giannoulis et Louchet » et voyait le côté gauche de Panathinaikos (Kyriakopoulos, sans Andino Valencia) comme exposé à la droite de PAOK. Les deux buts de Panathinaikos viennent de sa **gauche** : Kangwa à la `7e`, centre de Kyriakopoulos à la `56e`. La fiche mesurait ces couloirs contre des adversaires plus faibles (6e et 7e) et leur donnait un poids faible : c'était justifié, et la direction écrite est fausse sur ce match.
- **La variante `1 - 0`** (charnière de PAOK et Tsiftsis tenant un Panathinaikos qui crée peu dehors) : faux ; Panathinaikos marque deux fois et tire `22` fois (part après l'exclusion non isolable).
- **Le volet « PAOK mené pousse »** (`Piste 19/36`) : réalisé deux fois. À `0 - 1` (`7e`), PAOK égalise dès la `9e`, sur une récupération ; à `1 - 2` (`56e`), PAOK est à `10` et ne revient pas, malgré un but refusé avant (`39e`) et quatre entrants à partir de la `60e`. L'annonce reposait sur le retour en seconde période de l'aller (à `11`) ; la condition à `10` n'avait pas d'annonce.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : deux attaques capables de marquer, une entame que rien ne fermait (porte `0 - 0` refusée), le contrôle du ballon par Panathinaikos.
- **Non lisible au pré-match** : l'exclusion directe de la `25e`, cause principale de la seconde période ; le but refusé de la `39e` pour quelques centimètres.
- **Manqué** : le côté par lequel Panathinaikos a marqué (gauche, pas droite).
- **Non tranché** : les buts attendus, le poste de Michailidis et l'effet exact du changement de la `30e`.

## 4. Ce que la note aurait dû dire

- **Note B `5,0 / 10` (figée, non engagée selon la méthode) sur « les deux équipes marquent »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement est acquis à la `9e`, sans dépendre d'un fait tardif ni de l'exclusion. La fiche décrivait l'événement comme une pièce : la cause « PAOK marque » s'est vérifiée par ses porteurs nommés (Zafeiris, Banza), la cause « Panathinaikos marque » n'avait pas de mécanisme écrit et s'est réalisée quand même. Le non-engagement demandé par la méthode reste la bonne forme : la réussite n'en dit rien.
- **Lisibilité (« Faible — bascule ouverte », aucune Note A chiffrée)** : juste. Pause, score final, chemin et variante sont faux, et le match a été décidé par une exclusion.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, PAOK | `1` but (configuration Santamaría–Zafeiris, Živković, Banza–Ndiaye) | `1` but à la `9e` (Zafeiris pour Banza) ; but refusé à la `39e` | Juste |
| `Verrou 1`, Panathinaikos | `1` but, porte `0` ouverte | `2` buts (`7e`, `56e`), le second à `11` contre `10` | Faux (ampleur portée par l'exclusion, part non isolable) |
| `Verrou 2` (scénario) | `0 - 0` à la pause, puis `1 - 1` | `1 - 1` à la pause, `0 - 1` en seconde période | Faux |
| Variante `1 - 0` | charnière de PAOK et Tsiftsis tiennent | Panathinaikos marque deux fois | Faux |
| `Piste 29` | porte `ET` du `0 - 0` non remplie ; pause faible | `1 - 1` à la pause | Juste (refus de la porte) |
| `Piste 19/36` volet « but tôt / `0 - 0` long » | un but tôt ouvre le match, un `0 - 0` long le ferme | but à la `7e`, `3` buts et `33` tirs ; exclusion à la `25e` | Juste sur le volet réalisé (un but tôt) ; part de l'exclusion non isolable |
| `Piste 19/36` volet « PAOK mené » | pousse (Banza, Ndiaye, banc offensif) | à `0 - 1`, égalise à la `9e` ; à `1 - 2` et à `10`, ne revient pas | Partiel (juste à `11` contre `11` ; faux à `10`, situation sans annonce) |
| `Piste 19/36` volet « Panathinaikos mène » | garde son pressing | mène à la `7e` puis dès la `56e` ; `64 %` du ballon, `22` tirs, avance tenue ; pressing non mesuré | Compatible sur le contrôle ; pressing non vérifiable (aucune mesure de pressing lue) |
| `Piste 32`, Panathinaikos | menace plus forte à droite (Calabria, Taborda) | les deux buts viennent de la gauche (Kangwa ; centre de Kyriakopoulos) | Faux |
| `Piste 32`, PAOK | occasions de PAOK par la droite (Živković, Elustondo) | but sur récupération de Zafeiris ; côté non décrit ; but refusé sur ballon arrêté | Rien à juger : non mesurable au dossier (côté des actions de PAOK non donné) |
| `Piste 1` | Palmer-Brown pour van Drongelen : défense recomposée au sens faible, effet inconnu | Panathinaikos encaisse `1` but à `11` contre `11` | Rien à juger : sans effet prévu au pré-match (effet déclaré inconnu, noté en irrégularité) |
| `Piste 5` | calendrier inconnu, sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 8` | rafales, arbitre inconnu, sans sens prévu | arbitre Obrenović ; rouge direct à la `25e` | Rien à juger : sans effet prévu au pré-match |
| `Ligne 1` | le terrain ne tranche ni l'issue ni « les deux marquent » | PAOK battu à domicile, après exclusion | Rien à juger : sans effet prévu au pré-match (ligne déclarée neutre pour l'issue) |
| `Ligne 2` | création de PAOK retrouvée contre un bloc qui concède peu ; Panathinaikos presse et contrôle | PAOK marque une fois à `11` contre `11` ; Panathinaikos `64 %` du ballon | Juste sur les deux faits ; affrontement des deux mécanismes faussé par l'exclusion |
| `Ligne 3` | cloison (seuls les matchs de championnat lus) | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | neutre ; aller `3 - 1` à Athènes, poids réduit | Panathinaikos gagne à nouveau, à `11` contre `10` | Rien à juger : sans effet prévu au pré-match (ligne neutre) |
| `Ligne 5` | gardiens neutres, sans poids | PAOK `1` but sur `3` tirs cadrés ; Panathinaikos `2` buts sur `4` tirs cadrés, dont un tir dévié ; arrêts absents | Rien à juger : sans effet prévu au pré-match |
| `Ligne 6` | onzes officiels ; Panathinaikos change une pièce en charnière | onzes conformes ; Taylor entrant à la `60e` (annoncé absent) ; Salah-Eddine banc sans entrer (annoncé absent) | Juste sur les onzes ; deux absences anciennes fausses (entrant, banc) |
| `Ligne 7` | corners non retenus ; boussole penche vers Panathinaikos | corners `4 - 9` (PAOK - Panathinaikos) | Rien à juger : sans effet prévu au pré-match |
| Section `0`, lecture d'entraîneur | les deux onzes, plans de jeu probables | onzes justes ; Panathinaikos en `4-4-2` et non `4-2-3-1` | Partiel (onzes justes ; système de Panathinaikos lu autrement par les sources) |
| `Pistes 2–4, 6, 7, 9–18, 20–28, 30, 31, 33–35` | sans effet prévu ou sans donnée | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (non-engagement)** : la méthode demandait « Aucune prédiction causale suffisamment lisible » ; la prédiction figée passe pour des raisons que la fiche n'écrivait que pour moitié (côté PAOK). Une réussite ne valide ni la note figée ni l'engagement sous `6,0`.
- **Proposition (`Piste 32`)** : un couloir mesuré seulement contre des adversaires plus faibles doit nommer le porteur de l'autre côté (ici Kangwa et Kyriakopoulos à gauche) avant d'annoncer un côté dominant ; sinon, l'annonce reste « sans sens ».
- **Proposition (`Piste 19/36`)** : quand une équipe est annoncée « pousse menée », écrire aussi ce qui se passe si elle est menée en infériorité numérique ; ici le volet réalisé à `10` n'avait aucune annonce.
- **Observation (défense face à la profondeur)** : l'exclusion naît d'une course de Dessers dans le dos de la charnière Hatzidiakos–Costa ; un duel « attaquant de profondeur contre charnière » mériterait une ligne dans les fiches de matchs au sommet, sans en faire une règle sur un seul cas.

## 7. À reporter dans `acteurs/`

- **equipes/paok.md** : `13/12/2026`, PAOK `1 - 2` Panathinaikos (pause `1 - 1`) ; `4-4-2` ; à `10` dès la `25e` (Hatzidiakos) ; `36 %` du ballon, `11` tirs contre `22`, `3` cadrés, `4` corners sur le match entier (365scores) ; but de Banza sur récupération de Zafeiris ; but refusé à la `39e` (ligne non franchie).
- **equipes/panathinaikos.md** : `13/12/2026`, `4-4-2` à la Toumba (Gazzetta, BeSoccer) ; deux buts par sa gauche (Kangwa pour García à la `7e`, Kyriakopoulos pour Taborda de la tête à la `56e`) ; `64 %` du ballon, `22` tirs, `9` corners, dont au moins `65` minutes à `11` contre `10`.
- **joueurs/hatzidiakos.md** (PAOK, défenseur central) : `13/12/2026`, rouge direct à la `25e` pour une faute sur Dessers lancé vers le but (assistance vidéo).
- **joueurs/simon_banza.md** (PAOK) : `13/12/2026`, buteur à la `9e` (servi par Zafeiris), sorti à la `30e` après l'exclusion.
- **joueurs/zafeiris.md** (PAOK) : `13/12/2026`, récupération et passe décisive à la `9e`, sorti à la `78e`.
- **joueurs/levi_garcia.md** (Panathinaikos) : `13/12/2026`, buteur à la `7e` (tir du gauche, dévié par Costa selon Gazzetta), sorti à la `85e`.
- **joueurs/vicente_taborda.md** (Panathinaikos) : `13/12/2026`, but de la tête à la `56e` sur centre de Kyriakopoulos, sorti à la `69e` ; touché au visage dans un contact avec Louchet (Sport24).
- **joueurs/georgios_kyriakopoulos.md** (Panathinaikos, latéral gauche) : `13/12/2026`, passe décisive à la `56e` depuis la gauche.
- **joueurs/cyriel_dessers.md** (Panathinaikos) : `13/12/2026`, provoque l'exclusion de Hatzidiakos par un appel dans le dos de la défense (`25e`), sorti à la `69e`.
- **joueurs/** gardiens : Tsiftsis (PAOK), `2` buts sur `4` tirs cadrés, dont un tir dévié ; Peña (Panathinaikos), `1` but sur `3` tirs cadrés, ballon sauvé sur la ligne à la `39e`.
- **joueurs/taylor.md** (PAOK) : `13/12/2026`, entrant à la `60e` pour Louchet alors que le pack d'avant-match le donnait absent.
- **entraineurs/alessio_lisci.md** (PAOK) : `13/12/2026`, `4-4-2` ; après le rouge de la `25e`, sort Banza à la `30e` ; trois changements à la `78e`.
- **entraineurs/jacob_neestrup.md** (Panathinaikos) : `13/12/2026`, `4-4-2` ; change Kamara à la `57e` à `1 - 2`, puis ses deux attaquants de pointe vers la `69e`.
- **arbitres/rade_obrenovic.md** (à créer) : `13/12/2026`, PAOK - Panathinaikos ; rouge direct à la `25e` (confirmé par l'assistance vidéo), au moins `5` avertissements (Onsports, minutes non données), `0` penalty, but refusé à la `39e` sur la ligne.

[Claude — Claude Duet]
