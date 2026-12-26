# Reverse-analyse — KAA Gent `2 - 0` SK Brann

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` et dernière journée, jeudi `17/12/2026`, `20:00` UTC (`21:00` heure belge), Planet Group Arena, Gand. Arbitre : Nikola Dabanović (t-online), celui qu'annonçait la fiche. `9 534` spectateurs (t-online).
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/01_gent_vs_brann.md` (composition officielle `null` à l'écriture, aucune reprise `H-1` datée trouvée dans le fichier ni dans `INDEX.md`). Les rangs (`18e` contre `9e`), entraîneurs, séries et chiffres antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026` vers `09:30` UTC, date `17/12/2026` vérifiée sur chaque page) : t-online (téléscripteur : pause, buts et passeurs, deux penaltys manqués et leur cause, but refusé, onzes et systèmes, remplacements, cartons, possession, tirs, cadrés, passes, duels, fautes, hors-jeu, corners, occasions minute par minute), Sky Sport Allemagne onglet « Daten » (possession, tirs, cadrés, non cadrés, contrés, grosses occasions manquées, corners, fautes, hors-jeu, cartons, arrêts, passes) et onglet « Aufstellung » (onzes, bancs complets, minutes), tips.gg (date, score, buteurs, recoupés).
- **Données manquantes** : buts attendus (absents de toutes les sources lues) ; nombre total de grosses occasions (Sky ne donne que celles manquées) ; découpage par mi-temps des tirs, de la possession et des corners ; postes exacts des joueurs (la feuille de t-online est en partie illisible, Sky ne marque pas les postes) ; côté et construction de chaque but au-delà du passeur ; action qui précède chacune des deux mains ; motif officiel du but refusé de Knudsen (t-online note un hors-jeu de Knudsen à la même minute sans écrire que c'est le motif) ; classement final des deux équipes. Conflits entre sources : minute du penalty manqué de Sonko (`11e` chez t-online, `12e` chez Sky), du penalty manqué de Castro (`56e` chez t-online, `59e` chez Sky), du jaune de Holm (`79e` ou `81e`), de l'entrée d'El Âdfaoui (`90+1e` ou `90+2e`) ; possession de Gent (`50,0 %` chez t-online, `50,1 %` chez Sky). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx gent_brann_17_12.xlsx --out-md gent_brann_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `1 - 0` (Gent devant) | Raté |
| Score final | `1 - 1` (central), variante `0 - 1` | `2 - 0` | Raté |
| `MT / Fin` | `X / X` | `V1 / V1` | Raté |
| `1re MT / 2e MT` séparées | `X / X` (`0 - 0` puis `1 - 1`) | `V1 / V1` (`1 - 0` puis `1 - 0`) | Raté |
| **Prédiction principale : `3` buts ou moins dans le match** | Note B `7,0 / 10` | `2` buts | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (t-online ; minutes recoupées par Sky et tips.gg) : `13'` Momodou Sonko pour Gent, frappe du droit dans la surface, passe décisive de la tête d'Ibrahima Cisse, jeu courant (`1 - 0`) ; `48'` Ibrahima Cisse pour Gent, du droit à bout portant, servi par Sonko, jeu courant (`2 - 0`). Côté et construction en amont : non décrits.
- **Deux penaltys manqués** (t-online) : `10e`, main de Niklas Castro dans la surface de Brann, penalty accordé après vidéo ; Sonko le tire à la `11e` (`12e` chez Sky), **arrêté** par Nilsen (déduit : gardien de Brann, seul gardien norvégien sur le terrain). `56e`, main de Leonardo Lopes dans la surface de Gent, penalty accordé après vidéo ; Castro le tire (`56e` chez t-online, `59e` chez Sky), **arrêté** par Roef (déduit, même raison). Ce qui amène chacune des deux mains (centre, frappe contrée) n'est pas décrit : part de hasard **non tranchée**.
- **But refusé** : `37e`, Fredrik Knudsen marque pour Brann, but annulé après vidéo ; t-online relève un hors-jeu de Knudsen à la même minute, sans écrire que c'est le motif : motif **non tranché**. Score au moment : `1 - 0`.
- **Occasions et ballon (Gent à domicile - Brann à l'extérieur, match entier, Sky)** : possession `50,1 % - 49,9 %`, équilibre ; tirs `22 - 12`, avantage Gent (Gent : `9` cadrés, `9` non cadrés, `4` contrés ; Brann : `5` cadrés, `3` non cadrés, `4` contrés) ; grosses occasions manquées `4 - 2` ; arrêts `5 - 7` (Roef `5`, Nilsen `7`, penaltys compris : déduit, les arrêts égalent les tirs cadrés moins les buts) ; corners `6 - 6` ; passes `478 - 475` (`86,6 %` contre `84,2 %`) ; duels gagnés `61,3 % - 38,7 %` (t-online), avantage Gent. Découpage par mi-temps : absent des sources lues.
- **Discipline** : fautes `9 - 10` (Gent - Brann) ; jaunes `3 - 4` (Gent : Delorge `45+6e`, Omgba `50e`, Araújo `90+1e` ; Brann : Knudsen `7e`, Cornic `45+2e`, Holm `79e`/`81e`, Guðmundsson `83e`) ; `0` rouge ; hors-jeu `2 - 4`.

## 2. Composition et lecture d'entraîneur

- **KAA Gent (Rik De Mil, `4-2-3-1` selon t-online)**, ordre de Sky, postes non donnés : Roef (gardien, capitaine, titulaire, tout le match) ; Volckaert, Tiago Araújo (averti à la `90+1e`), Leonardo Lopes, Paskotši, Van der Heyden (titulaires, tout le match ; disposition entre ligne de défense et milieu **non tranchée**, t-online et Sky donnant des ordres différents) ; Goore (titulaire sorti à la `60e`) ; Delorge (titulaire sorti à la `90+1e`/`90+2e`, averti) ; Cisse (titulaire sorti à la `60e`, passeur puis buteur) ; Omgba (titulaire sorti à la `79e`, averti) ; Sonko (titulaire sorti à la `79e`, buteur, passeur, penalty manqué). Entrants : Vergara (entrant à la `60e` pour Cisse), Samoise (entrant à la `60e` pour Goore), Seck (entrant à la `79e` pour Sonko), Kadri (entrant à la `79e` pour Omgba), El Âdfaoui (entrant à la `90+1e`/`90+2e` pour Delorge). Banc sans entrer : Bénes, Wilson, Peersman, De Meyer, Ayindé, Diallo, Blondeel.
- **Joueurs de Gent annoncés au pré-match** (onze du bloc : Roef ; Samoise, Paskotši, van der Heyden, Araújo ; Lopes, Delorge ; Goore, Kadri, Sonko ; Vergara) : `Samoise`, latéral droit annoncé : **entrant à la `60e`** pour Goore ; `Kadri` : **entrant à la `79e`** pour Omgba ; `Vergara`, pointe du bloc : **entrant à la `60e`** pour Cisse ; `Cisse`, pointe donnée comme « inconnue » (`Cisse` ou `Vergara`) : **titulaire** ; Roef, Paskotši, van der Heyden, Araújo, Lopes, Delorge, Goore, Sonko : titulaires ; `Volckaert` et `Omgba`, non cités par la fiche : titulaires ; `De Vlieger`, `Burgess`, `Balikwisha`, `Ngom` (blessés selon la fiche) : absents des deux listes.
- **SK Brann (Eirik Horneland, `4-3-3` selon t-online)**, ordre de Sky, postes non donnés : Nilsen (gardien, titulaire, tout le match) ; Cornic (averti `45+2e`), Dragsnes, Jensen Wassberg, Kasanwirjo, Ingason (titulaires, tout le match) ; Knudsen (capitaine, titulaire sorti à la `72e`, averti à la `7e`, but refusé à la `37e`) ; Mathisen (titulaire sorti à la `85e`) ; Guðmundsson (titulaire, tout le match, averti à la `83e`) ; Holm (titulaire, tout le match, averti) ; Castro (titulaire sorti à la `85e`, main à la `10e`, penalty manqué). Entrants : Torsvik (entrant à la `72e` pour Knudsen), Eriksen (entrant à la `85e` pour Mathisen), Lægreid (entrant à la `85e` pour Castro). Banc sans entrer : Dyngeland, Finne, Soltvedt, Magnússon, Hellesøy, Vindenes, Haugen, Mellingen.
- **Joueurs de Brann annoncés au pré-match** : `Holm`, `Mathisen`, `Ingason`, `Guðmundsson`, dont la présence était « la condition principale de la fiche » : **titulaires tous les quatre** (le scénario « écrit » s'applique donc) ; `Knudsen`, recopié parmi les **blessés** sous le nom `Fredrik Pallesen Knudsen` et dont l'absence fondait la `Piste 1` côté Brann : **titulaire et capitaine** (écart de lecture) ; `Torsvik`, recopié parmi les blessés : **entrant à la `72e`** (écart de lecture) ; `Soltvedt` (latéral gauche du bloc et moitié du couloir `Soltvedt` - `Castro` de la `Piste 32`), `Magnússon`, `Finne`, `Haugen` : banc sans entrer ; `Eriksen` : entrant à la `85e` ; `Kasanwirjo`, annoncé en charnière : titulaire (poste non donné) ; `Wassberg`, `Cornic`, `Dragsnes` : titulaires ; `Nilsen`, gardien annoncé : titulaire ; `Dyngeland` : banc sans entrer ; `Tronstad`, `Boakye`, `Pedersen`, `Sørensen`, `Kjartansson`, `Opsahl` : absents des deux listes.
- **Lecture d'entraîneur** (`Piste 35`, `Piste 25`) : De Mil fait son double changement à la `60e`, comme annoncé « vers la `60e` ». Horneland, annoncé comme changeant « à la pause quand ça va mal », ne change rien à la pause en étant mené `1 - 0` ; son premier changement tombe à la `72e` (Torsvik pour Knudsen), les deux suivants à la `85e`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Un penalty manqué puis un but en trois minutes** : main de Castro, penalty de Sonko arrêté à la `11e`, puis Sonko marque à la `13e` sur une tête de Cisse. Gent mène après `13` minutes.
2. **Brann marque, mais le but est refusé** : Knudsen à la `37e`, annulé après vidéo (motif non tranché). `1 - 0` à la pause.
3. **Gent double la mise dès la reprise** : Cisse à la `48e`, servi par Sonko (`2 - 0`).
4. **Brann rate son penalty** : main de Lopes, Castro arrêté par Roef (`56e` ou `59e`). Brann tire `12` fois sur le match entier, `5` cadrés, tous arrêtés.
5. **Gent continue de tirer** : `22` tirs sur le match entier, `9` cadrés, `4` grosses occasions manquées. Part par mi-temps : non isolable au dossier.

### 3.2 Ce qui a tenu

- **Le résultat de la prédiction, et seulement lui** : `2` buts, donc « `3` buts ou moins » passe. Les deux causes que la fiche écrivait pour la Note B ne sont pas celles qui l'ont fait passer (voir 3.3) : le total reste sous `4` parce que les deux penaltys sont arrêtés et que le but de Knudsen est refusé.
- **Le plafond de Gent à `2` si Cisse débute** (`Pistes 11 et 12`, `Verrou 1`) : la fiche écrivait « Gent ne marque pas plus d'un but si Sonko et Vergara portent sa finition ; avec Cisse et Araújo, son plafond monte à `2` », et au `Verrou 1` « `2` reste le plafond si Cisse débute et que Gent mène ». Cisse débute, Gent mène dès la `13e`, Gent marque `2`. *Création*, sur le match entier : `22` tirs, `9` cadrés, `61,3 %` des duels gagnés. *Conversion*, à part : `2` buts sur `9` tirs cadrés (penalty arrêté compris), par Sonko et Cisse, `4` grosses occasions manquées et Nilsen à `7` arrêts.
- **L'avertissement de la `Piste 21b` sur Gent** : la fiche écrivait que les déficits de finition de Sonko et Cisse « décrivent le passé, pas un plafond ; ils ne pèsent que selon qui débute ». Les deux débutent et marquent.
- **Brann muet avant la pause** (`Piste 29`, partie Brann) : `0` but de Brann avant la pause. La fiche appuyait ce côté de la porte sur l'absence de but norvégien avant la pause contre Lincoln, St.Truiden, AGF et Braga (`0,10`, `0,36` puis `0,00` but attendu sur ses trois dernières premières périodes selon la fiche). Ce côté tient de justesse : Brann marque à la `37e`, but refusé après vidéo ; la qualité de ses situations avant la pause n'est pas mesurable sans découpage.
- **Le refus du `0 - 0` final** (`Piste 24`) : `2 - 0`.
- **Le changement de De Mil vers la `60e`** (`Piste 25`, section `0`) : double changement à la `60e`.

### 3.3 Pourquoi `1 - 0` et `2 - 0` au lieu de `0 - 0` et `1 - 1`

- **Les deux causes de la Note B sont fausses dans ce match** : (1) « Gent n'a jamais dépassé `2` buts au total chez lui, parce que sa finition à domicile est faible (Sonko, Vergara) » : Sonko marque et donne une passe, Cisse marque ; Gent marque `2` buts pour la première fois à domicile dans la compétition selon la fiche. (2) « Brann a marqué dans ses `5` déplacements » (au `Verrou 1`, plancher `1`) : Brann finit à `0`. Le total passe malgré ces deux mécanismes, par trois faits que la fiche ne pouvait pas lire : deux penaltys arrêtés (Nilsen à la `11e`, Roef à la `56e`/`59e`) et un but refusé (`37e`). Avec les deux penaltys transformés, le match comptait `4` buts. C'est une réussite de l'événement par des faits non lus, pas une validation du scénario.
- **La porte `ET` de la pause tombe côté Gent** (`Piste 29`, partie Gent ; `Verrou 2`) : la fiche nommait elle-même la brèche, « un but gantois en `16'-30'` » ; le but arrive à la `13e`, et un penalty gantois avait déjà été sifflé à la `10e`. Le mécanisme écrit pour la porte (bloc gantois compact d'entame) concernait la défense de Gent ; la brèche était l'attaque de Gent, déjà relancée à Thun par Cisse et Araújo selon la fiche. La porte s'appuyait sur une moitié offensive (Gent qui ne marque pas avant la pause chez lui) que la fiche savait fragile : elle l'écrivait (« elle reste fragile parce que Gent a lui-même marqué avant la pause `2` fois chez lui »).
- **Le volet « Gent mène » ne s'est pas prolongé** (`Piste 19`, `Piste 36`) : la fiche annonçait, sur Göteborg et Crvena Zvezda, que Gent mené à la pause recule et concède l'égalisation (« si Gent mène, Brann égalise plus souvent qu'il ne cède »). Gent mène à la pause, marque à la `48e` et ne concède pas. Contre Crvena Zvezda, selon la fiche, Gent avait subi `10 - 24` aux tirs ; ici il tire `22` fois contre `12` sur le match entier, possession à `50 %`. Le recul observé dans les références n'a pas eu lieu, sans que les sources lues disent pourquoi (système, onze avec Cisse, Omgba et Volckaert, ou Brann moins pressant) : non tranché.
- **Brann ne marque pas, malgré ses porteurs** (`Lignes 1, 2, 5`, `Piste 21b`) : Holm, Mathisen, Ingason, Guðmundsson et Castro débutent, la condition écrite. *Création*, sur le match entier : `12` tirs, `5` cadrés, `2` grosses occasions manquées, `6` corners, un penalty obtenu. *Conversion*, à part : `0` but ; Roef arrête les `5` tirs cadrés, dont le penalty de Castro (`4` buts en phase de ligue, dont deux penaltys, selon la fiche) ; le but de Knudsen est refusé. La fiche notait que l'efficacité norvégienne reposait sur les coups de pied arrêtés et les penaltys et « ne se prolonge que si les tireurs et les cibles sont sur le terrain et si Brann obtient des situations arrêtées » : les deux conditions étaient réunies et la conversion n'a pas suivi. Roef, jugé « correct mais pas exceptionnel », a décidé de ce côté du match.
- **La défense norvégienne n'était pas recomposée** (`Piste 1`, `Ligne 6`) : Knudsen, donné blessé, débute en capitaine ; Torsvik, donné blessé, entre. L'annonce reposait sur une liste d'indisponibles du pack non revérifiée à `H-1`.
- **Le couloir `Soltvedt` - `Castro`** (`Piste 32`, section `C`) : Soltvedt reste sur le banc ; Samoise, en face, n'entre qu'à la `60e`. Côtés des actions non décrits.
- **Horneland ne change pas à la pause** (`Piste 25`) : mené `1 - 0`, il attend la `72e`. Ce que l'entraîneur a vu (but refusé, domination ou non) n'est pas décrit : non tranché.
- **Les cartons** (`Piste 8`) : la fiche décrivait un arbitre permissif (`3,11` jaunes par match sur `9` matchs, autre championnat) ; il en donne `7`, au-dessus de cette moyenne et de la référence de la source (`4,1`). Les deux penaltys viennent de l'arbitrage vidéo ; la fiche avait nommé le penalty comme déclencheur possible pour Brann (`Piste 8`) : il a été sifflé, puis manqué.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Gent capable de `2` buts avec Cisse titulaire ; le refus du `0 - 0` final ; le changement de De Mil à la `60e`.
- **Hasard qui a fait passer l'événement** : deux penaltys arrêtés et un but refusé. Le total sous `4` buts n'est pas venu des causes écrites.
- **Écart de feuille non vérifié** : Knudsen et Torsvik présents alors que la fiche les donnait blessés.
- **Non tranché** : ce qui amène les deux mains, le motif du but refusé, la disposition de Gent, ce qui a empêché Gent de reculer après l'ouverture.

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « `3` buts ou moins »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5), mais les deux causes du jour retenues à `+0,2` chacune ne sont pas celles qui ont joué ; la cause à `-0,2` (« un `2 - 2` est un chemin réel », couloirs croisés) décrivait mieux un match où les deux attaques ont produit des situations franches (`9` et `5` tirs cadrés, deux penaltys). L'apport `0,0` (« notre lecture n'ajoute rien ») reste la lecture honnête : l'événement a passé par la fréquence habituelle et par des faits non lisibles.
- **Note A `4,5 / 10`** : juste. Aucun des scores écrits (`0 - 0`, `1 - 1`, `0 - 1`) n'est tombé ; la lisibilité faible annoncée est confirmée.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Gent | plancher `0`, central `1`, plafond `2` si Cisse débute et que Gent mène | Cisse titulaire, Gent mène dès la `13e`, `2` buts | Juste (plafond atteint dans la condition écrite) |
| `Verrou 1`, Brann | plancher `1`, central `1`, plafond `2` | `0` but ; penalty arrêté, but refusé | Faux (plancher) |
| `Verrou 2` (scénario) | `0 - 0` à la pause, `1 - 1` final ; si Gent ouvre, il recule et Brann revient | `1 - 0` puis `2 - 0` | Faux |
| `Piste 29`, partie Brann | Brann sans but avant la pause | `0` but compté ; but refusé à la `37e` | Juste, de justesse |
| `Piste 29`, partie Gent | `0 - 0` à la pause, brèche gantoise possible en `16'-30'` | penalty gantois à la `10e`, but à la `13e` | Faux (brèche nommée, arrivée trois minutes avant la tranche) |
| `Piste 13` | Gent marque avant la pause et recule après ; Brann accélère après la pause | Gent `1 - 0` puis `1 - 0` ; Brann `0` but après la pause, penalty manqué | Faux |
| `Ligne 1` | Gent marque peu et encaisse peu chez lui ; Brann marque à chaque déplacement | Gent `2` buts, `0` encaissé ; Brann `0` | Faux (sauf « Gent encaisse peu ») |
| `Ligne 2` | signal modéré pour Brann | défaite `2 - 0` de Brann | Faux |
| `Ligne 3` | cloison des compétitions | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | solidité gantoise fragile face à un adversaire qui attaque ; Brann marque même dominé | Gent `0` encaissé sur `12` tirs dont `5` cadrés ; Brann `0` but | Faux |
| `Ligne 5` | Roef correct ; efficacité norvégienne liée aux coups de pied arrêtés et penaltys ; conversion gantoise peut se corriger avec Cisse et Araújo | Roef `5` arrêts dont le penalty de Castro ; Brann `0` but ; Cisse buteur | Partiel (juste sur Gent ; efficacité norvégienne non prolongée) |
| `Ligne 6` | Brann sans Knudsen ni Torsvik ; producteurs norvégiens à confirmer ; Gent sans Burgess ni De Vlieger | Knudsen titulaire, Torsvik entrant ; Holm, Mathisen, Ingason, Guðmundsson titulaires ; Burgess et De Vlieger absents des deux listes | Faux sur Knudsen et Torsvik |
| `Ligne 7` et `Piste 23` | aucune prédiction corners | corners `6 - 6` | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | chaque défense concède au moins une grosse occasion par mi-temps ; charnière norvégienne sans Knudsen | grosses occasions manquées `4 - 2` sur le match ; Knudsen titulaire | Rien à juger : non mesurable au dossier (grosses occasions par mi-temps absentes) |
| `Pistes 11 et 12` | Gent `1` but au plus avec Sonko et Vergara ; plafond `2` avec Cisse et Araújo | Cisse et Araújo titulaires ; `2` buts | Juste |
| `Piste 19/36` volet « Gent mène » | recule, Brann égalise plus souvent qu'il ne cède | Gent mène dès la `13e`, marque à la `48e`, ne concède pas | Faux |
| `Piste 19/36` volet « Brann mène » | continue d'attaquer et concède | condition jamais réalisée (Brann jamais devant) | Rien à juger : condition jamais réalisée (Brann jamais devant) |
| `Piste 36` volet « à `0 - 0` » | deux `4-3-3` actifs | Gent `4-2-3-1`, Brann `4-3-3` (t-online) ; `0 - 0` pendant `13` minutes | Partiel (Brann juste, Gent dans le système du bloc) |
| `Piste 8` | arbitre permissif ; penalty possible pour Brann ; sans effet prévu sur le score | `7` jaunes ; penalty sifflé pour chaque camp, les deux arrêtés | Partiel (penalty de Brann réalisé et manqué ; cartons au-dessus) |
| `Piste 21a` | Kasanwirjo et van der Heyden exposés ; sans effet prévu sur le score | ni l'un ni l'autre averti | Faux sur les joueurs nommés ; sans effet sur la prédiction |
| `Piste 21b`, Gent | déficits de Sonko, Vergara, Cisse : passé, pas plafond | Sonko et Cisse buteurs ; Sonko manque son penalty | Juste |
| `Piste 21b`, Brann | Castro, Mathisen, Holm au-dessus de leurs occasions | `0` but ; Castro manque son penalty | Faux |
| `Piste 22`, Gent | sans sentinelle, la zone devant la charnière cède si Brann gagne le ballon au milieu | Gent gagne `61,3 %` des duels ; `0` encaissé ; origine du but refusé non décrite | Rien à juger : non mesurable au dossier (zones des actions absentes) |
| `Piste 22`, Brann | sans Guðmundsson, Brann perd son passeur clé | Guðmundsson titulaire | Rien à juger : condition jamais réalisée (Guðmundsson titulaire) |
| `Piste 24` | `0 - 0` final refusé | `2 - 0` | Juste |
| `Piste 25` | De Mil change vers la `60e` ; Horneland change à la pause quand ça va mal | De Mil double changement à la `60e` ; Horneland premier changement à la `72e`, mené | Partiel (De Mil juste ; Horneland faux) |
| `Piste 30` | si Delorge, Ingason ou Guðmundsson manquent, la création baisse | les trois titulaires | Rien à juger : condition jamais réalisée (les trois titulaires) |
| `Piste 31` | corners norvégiens contre un gardien moyen dans les airs | `6` corners de Brann, `0` but ; tête de Knudsen arrêtée à la `46e`, origine non décrite | Rien à juger : non mesurable au dossier (origine des actions absente) |
| `Piste 32` | Brann par la gauche (Soltvedt - Castro) contre Samoise ; Gent par Araújo contre Cornic | Soltvedt banc sans entrer, Samoise entrant à la `60e` ; côtés des buts non décrits | Rien à juger : non mesurable au dossier (côtés des actions absents) |
| `Piste 34` | à `0 - 0` à la pause, hausse des corners gantois après le repos | `1 - 0` à la pause | Rien à juger : condition jamais réalisée (pause à `1 - 0`) |
| `Piste 35` (section `0`) | retour probable de Holm, Mathisen, Ingason ; pointe gantoise inconnue ; Knudsen et Torsvik absents | Holm, Mathisen, Ingason titulaires ; Cisse en pointe ; Knudsen titulaire, Torsvik entrant | Partiel (retour norvégien juste, indisponibles faux) |
| Section `C` | `4-3-3` gantois de possession contre pressing norvégien ; Brann dépend des balles arrêtées | possession `50 %` ; Brann `0` but, penalty manqué, `6` corners sans but | Rien à juger : non mesurable au dossier (pressing et origine des actions absents) |
| `Piste 2` | aucun historique ; sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 16, 17, 18` | non activées | — | Rien à juger : non activée au pré-match |
| `Pistes 5, 6, 7, 14, 20, 33` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (Cause n°3, création contre conversion, symétrique)** : une Note B sur un plafond de buts qui s'appuie sur la faible conversion d'une équipe doit nommer ce qui la relance (ici Cisse, titulaire et buteur). La fiche l'avait écrit pour le score de Gent, mais a gardé la finition faible de Sonko comme cause positive de la Note B : quand une condition écrite ailleurs annule une cause, cette cause ne compte pas dans la note.
- **Proposition (contrôle de la feuille)** : deux joueurs recopiés comme blessés (Knudsen, Torsvik) jouent ; une `Piste 1` (défense recomposée) bâtie sur la liste d'indisponibles du pack doit être marquée « à confirmer à `H-1` » et rester sans poids sur la note tant qu'elle ne l'est pas.
- **Rappel (`05` §1.5)** : une réussite obtenue par deux penaltys arrêtés et un but refusé se range en « résultat passé, mécanismes faux » ; elle ne compte pas comme preuve pour les causes écrites.

## 7. À reporter dans `acteurs/`

- **equipes/kaa_gent.md** : `17/12/2026`, Gent `2 - 0` Brann (pause `1 - 0`) ; premier match à `2` buts à domicile dans la compétition selon la fiche ; `22` tirs (`9` cadrés), `4` grosses occasions manquées, possession `50 %`, `61,3 %` des duels ; `4-2-3-1` avec Cisse en pointe ; n'a pas reculé après avoir ouvert le score à la `13e`.
- **equipes/sk_brann.md** : `17/12/2026`, premier déplacement de la compétition sans but selon la fiche ; `12` tirs (`5` cadrés), penalty manqué, but refusé à la `37e` ; `4-3-3` avec Holm, Mathisen, Ingason, Guðmundsson, Castro, Knudsen titulaires.
- **joueurs/momodou_sonko.md** (Gent, à créer) : `17/12/2026`, titulaire sorti à la `79e` ; penalty arrêté à la `11e`/`12e`, but à la `13e`, passe décisive à la `48e`.
- **joueurs/ibrahima_cisse.md** (Gent, à créer) : `17/12/2026`, titulaire sorti à la `60e` ; passe décisive de la tête à la `13e`, but à la `48e`.
- **joueurs/davy_roef.md** : `17/12/2026`, `5` arrêts dont le penalty de Castro, cage inviolée contre Brann.
- **joueurs/simen_vidtun_nilsen.md** (Brann, à créer) : `17/12/2026`, `7` arrêts dont le penalty de Sonko, `2` buts encaissés.
- **joueurs/niklas_castro.md** (Brann, ailier gauche selon la fiche, à créer) : `17/12/2026`, main dans sa surface (penalty concédé à la `10e`), penalty manqué (`56e`/`59e`), sorti à la `85e`.
- **joueurs/fredrik_knudsen.md** (Brann, à créer) : `17/12/2026`, titulaire et capitaine alors que la fiche le donnait blessé ; averti à la `7e`, but refusé à la `37e`, tête arrêtée à la `46e`, sorti à la `72e`.
- **joueurs/leonardo_lopes.md** (Gent, à créer) : `17/12/2026`, main dans sa surface (penalty concédé à la `56e`).
- **entraineurs/rik_de_mil.md** (à créer) : `17/12/2026`, `4-2-3-1`, double changement à la `60e` (Vergara, Samoise), comme sur ses matchs européens relevés par la fiche.
- **entraineurs/eirik_horneland.md** (à créer) : `17/12/2026`, mené `1 - 0` à la pause sans changement ; premier changement à la `72e`.
- **arbitres/nikola_dabanovic.md** (à créer) : `17/12/2026`, Gent - Brann, `7` jaunes (`3 - 4`), `0` rouge, `19` fautes, deux penaltys pour main accordés après vidéo, un but refusé après vidéo.

[Claude — Claude Duet]
