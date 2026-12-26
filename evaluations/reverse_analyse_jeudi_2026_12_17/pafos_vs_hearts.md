# Reverse-analyse — Pafos FC `0 - 2` Heart of Midlothian

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` et dernière journée, jeudi `17/12/2026`, `20:00` UTC, Alphamega Stadium (Kolossi), `3 350` spectateurs (t-online). Arbitre : Juan Martínez Munuera, comme annoncé par la fiche (t-online).
- **Fiche d'avant-match** : `/mnt/project-files/analyses/2026-12-17/conference_league/07_pafos_fc_vs_heart_of_midlothia.md` (rédigée le `15/12`, compositions officielles `null`). **Aucune reprise `H-1` datée** trouvée (ni dans la fiche, ni dans `INDEX.md`, qui note « contrôle H-1 à faire ») : la version jugée est la version d'origine. Les rangs, entraîneurs, chiffres européens antérieurs et joueurs annoncés cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : t-online (fil du match, possession, passes, fautes, hors-jeu, corners, compositions, buts et passeur, cartons et remplacements avec minutes, arrêts et montants), statz.ai (tirs, tirs cadrés, possession, corners, fautes, cartons par équipe), Sky Sport Allemagne (score à la pause, buts, cartons, remplacements), Irish News (compte rendu de l'agence PA : action du penalty, occasions, conséquence au classement).
- **Données manquantes** : buts attendus, grosses occasions, découpage par mi-temps des statistiques, postes exacts (t-online signale une liste de joueurs en désordre, et les systèmes divergent : `4-2-3-1` et `4-4-1-1` chez t-online, `4-3-3` pour les deux chez statz.ai), auteur de la faute du penalty, bancs complets (remplaçants non entrés). Sky affiche la mention « après prolongation », incohérente avec une phase de ligue et avec le « fin du match `0 - 2` » de t-online : ignorée. Minute du carton de `Sema` : `5e` (t-online) ou `6e` (Sky) ; minute du premier changement écossais : `45e` (t-online) ou `46e` (Sky), lu « à la pause ». La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx pafos_hearts_17_12.xlsx --out-md pafos_hearts_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Pafos devant) | `0 - 1` (Hearts devant) | Raté |
| Score final | `1 - 1` (central), variantes `2 - 1` et `1 - 0` | `0 - 2` | Raté |
| `MT / Fin` | `V1 / X` | `V2 / V2` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V2` (`1 - 0` puis `0 - 1`) | `V2 / V2` (`0 - 1` puis `0 - 1`) | Raté en `1re` MT, juste en `2e` MT |
| **Prédiction principale : au moins `2` buts dans le match** | Note B `7,5 / 10` | `2` buts (le deuxième à la `86e`) | **RÉUSSITE** (sur le seuil, à la `86e`) |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (score recalculé à chaque but) : `7'` Cláudio Braga pour Hearts, sur **penalty** du pied droit (`0 - 1`). Selon Irish News (PA), le penalty est accordé après la VAR parce que `Stuart Findlay` a reçu un coup de coude au front **sur un coup de pied arrêté** à la `2e` ; t-online note la faute dans la surface à la `2e` et la vérification VAR à la `3e`. Le joueur de Pafos fautif n'est pas nommé. `86'` Rogers Mato pour Hearts (`0 - 2`), entrant à la `79e`, du pied droit dans les six mètres côté gauche, sur un centre d'Oisin McEntee, entrant à la pause (t-online, Irish News).
- **Faits sans but** : arrêts sur des tirs de `Kaboré` (`20e`, `47e`), `McPake` (`64e`, `77e`), `Altena` (`68e`, `71e`) et une tête de `Braga` (`74e`) pour Hearts ; arrêts sur des tirs de `Lelê` (`27e`, de loin selon PA) et `Brito` (`64e`) pour Pafos (t-online). Montants : `Braga` en angle fermé (`45+1e`, à `0 - 1`), tête de `McCart` à bout portant sur la barre (`49e`, à `0 - 1`). Occasion manquée d'`Anderson Silva` au premier poteau (PA, minute non donnée).
- **Occasions et ballon (Pafos à domicile - Hearts à l'extérieur, match entier)** : tirs `16 - 23`, avantage Hearts ; tirs cadrés `2 - 9`, avantage Hearts (statz.ai ; t-online ne les aligne pas clairement) ; possession `59,9 % - 40 %` (t-online ; statz.ai `60 % - 40 %`), avantage Pafos ; passes `492 - 326` (réussite `87,8 % - 78,22 %`) ; corners `4 - 5`, avantage Hearts ; hors-jeu `3 - 2`. Arrêts déduits des tirs cadrés, cohérents avec le relevé de t-online : `Majecki` `7` (`9` cadrés, `2` buts dont `1` penalty), `Reus` `2` (`2` cadrés, `0` but). Pafos est mené de la `7e` à la fin : part de sa possession due à l'état du score non isolable au dossier. Buts attendus et grosses occasions : absents des sources lues.
- **Discipline** : fautes `15 - 18` (Pafos - Hearts), Hearts en commet le plus ; cartons jaunes `4 - 3` : Pafos `Sema` (`5e` ou `6e`), `Lelê` (`48e`), `João Correia` (`53e`), `David Luiz` (`85e`) ; Hearts `Magnússon` (`9e`), `Borchgrevink` (`26e`), `McEntee` (`89e`). `0` carton rouge.

## 2. Composition et lecture d'entraîneur

- **Pafos (René Hake, `4-2-3-1` selon t-online, `4-3-3` selon statz.ai)** : titulaires (t-online) : Majecki (gardien) ; Mmaee, David Luiz, Goldar, Sema ; Domingos Quina, Lelê ; Biel (titulaire sorti à la `59e`), Alexandre Brito, Pêpê (titulaire sorti à la `59e`) ; João Correia (titulaire sorti à la `86e`). Entrants : Anderson Silva (entrant à la `59e` pour Biel, à `0 - 1`), Guga (entrant à la `59e` pour Pêpê, à `0 - 1`), Mammadov (entrant à la `86e` pour João Correia ; avant ou après le but de la `86e` : non tranché).
- **Joueurs de Pafos annoncés au pré-match** : Majecki, David Luiz (« sûrs » : titulaires, conformes) ; Goldar, Mmaee, Sema, Pêpê, Biel, Brito, João Correia, Lelê (dernier onze connu : titulaires ; postes exacts non donnés) ; **Anderson Silva**, pointe du dernier onze connu et du scénario (« avec `Anderson Silva` et `Lelê` en pointe ») (entrant à la `59e` pour Biel : **écart**) ; Bruno Felipe, Ioannou, Dragomir, Šunjić, « statut inconnu » (ni titulaires ni entrants ; banc non lu) ; Domingos Quina, entrant du `10/12` selon la fiche (titulaire : **écart**) ; Guga, entrant du `10/12` (entrant à la `59e`). Poste de `Biel` (ailier ou relayeur) : non tranché, les listes étant en désordre.
- **Heart of Midlothian (Wouter Vrancken, `4-4-1-1` selon t-online, `4-3-3` selon statz.ai, à quatre derrière dans les deux cas)** : titulaires (t-online) : Reus (gardien) ; Borchgrevink, McCart, Findlay, Mendy ; Magnússon (titulaire sorti à la pause), Kaboré (titulaire sorti à la `90+3e`), McPake (titulaire sorti à la `79e`), Kerjota (titulaire sorti à la `79e`) ; Cláudio Braga (buteur sur penalty) ; Altena. Entrants : McEntee (entrant à la pause pour Magnússon, à `0 - 1`, passeur à la `86e`), Guendouz (entrant à la `79e` pour Kerjota, à `0 - 1`), Mato (entrant à la `79e` pour McPake, à `0 - 1`, buteur à la `86e`), Wilson (entrant à la `90+3e` pour Kaboré, à `0 - 2`). Postes de `Mendy`, `Altena` et `Borchgrevink` dans le match : non donnés (t-online place `Mendy` dans la ligne de quatre et `Altena` en pointe, liste signalée en désordre).
- **Joueurs de Hearts annoncés au pré-match** : Reus, McCart, Cláudio Braga (« sûrs » : titulaires, conformes) ; Altena, Mendy, McPake, Kerjota, Findlay, Kaboré (titulaires, conformes au noyau annoncé) ; Fagan-Walcott, « revenu de blessure » (ni titulaire ni entrant ; banc non lu) ; Kabashi (ni titulaire ni entrant ; banc non lu) ; Borchgrevink, latéral droit de formation joué à gauche le `10/12` selon la fiche (titulaire, poste non donné) ; Kingsley, Milne, Calvin Miller, Halkett, Ageu, blessés annoncés (ni titulaires ni entrants ; banc non lu) ; Wilson, attaquant entrant annoncé (entrant à la `90+3e`) ; JJ Williams (ni titulaire ni entrant ; banc non lu) ; Guendouz (entrant à la `79e`) ; McEntee, buteur du `M-5` selon la fiche (entrant à la pause, passeur). Magnússon et Mato ne sont pas cités dans la fiche.
- **Lecture d'entraîneur** (`Pistes 35, 36`) : `Hake` fait ses premiers changements à la `59e`, dans sa fourchette annoncée (`46e`–`69e`). `Vrancken` change à la pause (`McEntee`), avant sa moyenne annoncée (`58e`), puis fait entrer ses attaquants à la `79e` (`Mato`, `Guendouz`), dans sa fourchette `54e`–`83e`, alors qu'il **mène** `0 - 1` : la fiche ne décrivait ces entrées que pour un Hearts mené. Hearts reste à quatre derrière : le repli à cinq évoqué ne s'est pas produit.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Un penalty sur coup de pied arrêté dès la `2e`** : coude reçu par `Findlay`, VAR, `Braga` transforme à la `7e`. Le score du match est fixé à `0 - 1` après sept minutes.
2. **Pafos a le ballon, Hearts les occasions** : sur le match entier, `59,9 %` du ballon pour Pafos mais `2` tirs cadrés, contre `9` pour Hearts ; `Majecki` fait `7` arrêts déduits, Hearts touche deux fois les montants (`45+1e`, `49e`). La part de cette répartition due au score (Pafos mené dès la `7e`) est non isolable au dossier.
3. **Le deuxième but vient du banc écossais** : `McEntee`, entré à la pause, centre ; `Mato`, entré à la `79e`, marque de près à la `86e`. Hearts se qualifie (`24e`, au nombre de buts marqués selon PA), Pafos est éliminé (déduit du calcul de la fiche : une défaite l'éliminait).

### 3.2 Ce qui a tenu

- **Le nombre minimal de buts** (`Note B`) : la fiche fondait « au moins `2` buts » sur deux défenses qui cèdent devant un adversaire du niveau du jour, freinées par deux attaques qui finissent mal et un `Majecki` en surplus. *Création*, sur le match entier : Hearts `23` tirs et `9` cadrés, Pafos `16` tirs et `2` cadrés. *Conversion*, à part : Hearts `2` buts, dont `1` penalty et `1` reprise dans les six mètres ; Pafos `0`. Le seuil est atteint à la `86e`, par un fait tardif : sans le but de `Mato`, le match finit à `1` but. La moitié du compte vient d'un penalty, déclencheur hors création.
- **La voie arrêtée et aérienne de Hearts** (`Piste 31`) : la fiche annonçait qu'un but écossais par ballon aérien ou arrêté était une voie réelle, Hearts marquant par ses défenseurs et `Majecki` captant peu les centres. Le penalty naît d'un coup de pied arrêté où `Findlay` (défenseur) est frappé ; `McCart` (défenseur) touche la barre de la tête ; le second but vient d'un centre repris dans les six mètres. Le mécanisme a produit l'essentiel du danger écossais.
- **`Majecki` en surplus** (`Ligne 5`) : `7` arrêts déduits sur `9` tirs cadrés, les deux buts encaissés étant un penalty et une reprise de près. Ses buts évités du jour sont non mesurables au dossier (buts attendus cadrés absents).
- **Pafos muet** (`Pistes 11, 12, 21b`) : `2` tirs cadrés sur `16`, `Lelê` muet (tir lointain arrêté à la `27e`), comme la fiche l'écrivait de son déficit (`-1,6`).

### 3.3 Pourquoi `0 - 1` à la pause au lieu de `1 - 0`, et `0 - 2` au lieu de `1 - 1`

- **Le penalty de la `2e` a renversé le scénario d'entame** (`Piste 29`, `Verrou 2`) : la fiche faisait pencher l'entame vers Pafos parce que Hearts, « fragile d'entame », avait été mené à la pause dans ses `3` déplacements, son pressing haut étant contourné. Le premier fait du match est un penalty pour Hearts, sur coup de pied arrêté. La fiche avait écrit la voie aérienne de Hearts (`Piste 31`) et un arbitre à `0,31` penalty par match, mais seulement comme variantes de fin de match (« un penalty ajouterait un but sans changer le scénario ») : elle ne les a pas reliées à l'entame. Une porte d'entame qui donne l'avantage à un camp doit nommer aussi les déclencheurs hors jeu courant de l'autre camp.
- **Pafos qui laisse le ballon, en bloc bas et en transition** (section `C`, scénario) : faux sur le match entier (`59,9 %` du ballon, `492` passes contre `326`). Mené dès la `7e`, Pafos n'avait plus de raison de rester bas ; la part du score dans cette possession est non isolable. Le plan de transition écrit (« si `Bruno Felipe` manque encore, Pafos crée surtout en transition », `Piste 30`) n'a pas pu exister : `Bruno Felipe` ni titulaire ni entrant (banc non lu), et l'équipe menée devait attaquer placé.
- **La pointe annoncée sur le banc** (`Ligne 6`, `Piste 35`) : le scénario sortait Pafos « par `Anderson Silva`, `Lelê` et le couloir droit ». `Anderson Silva`, buteur du `10/12`, est entré à la `59e` (occasion manquée au premier poteau selon PA). Le central chypriote à `1` but (`Verrou 1`, plancher `1`) s'appuyait sur une attaque qui n'a cadré que `2` tirs.
- **Le volet « Pafos mené » manquait** (`Pistes 16, 19, 34`) : la fiche n'avait écrit que « Pafos mène » (recule, comme à Mjällby) et « Hearts mené » (pousse après la pause). Le volet réalisé dès la `7e` est l'inverse : Pafos mené, Hearts menant. Sans annonce pour ce cas, la fiche n'avait rien sur ce que fait Hearts quand il mène à l'extérieur (ici : il continue de tirer, `23` tirs, et fait entrer ses attaquants à la `79e`).
- **Le but tardif de Hearts, dans un autre état du score** (`Verrou 2`, `Piste 13`, seconde période) : la fiche voyait Hearts, mené, égaliser dans le dernier quart d'heure après ses entrées offensives. `Mato` entre à la `79e` et marque à la `86e`, sur un centre d'un autre entrant : la `2e` mi-temps à `0 - 1` est exacte, mais Hearts menait déjà ; la condition du mécanisme écrit (Hearts mené qui pousse) ne s'est pas réalisée, le score de seconde période tombe juste par un autre chemin.
- **Hearts à cage inviolée dehors** (`Ligne 1`, `Ligne 4`) : la fiche écrivait que les deux défenses cèdent devant un adversaire du niveau du jour (Hearts `0` cage inviolée en `3` déplacements). Hearts n'encaisse pas ; Pafos ne cadre que `2` tirs. La cause écrite côté Hearts (pressing contourné en première période) n'a pas été mise à l'épreuve, Hearts menant dès la `7e` ; son pressing réel n'est pas mesurable au dossier.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le danger arrêté et aérien de Hearts, la finition faible de Pafos, `Majecki` très sollicité, un but écossais tardif après les entrées de `Vrancken`.
- **Lisible en partie** : le penalty de la `2e` (voie arrêtée de Hearts et arbitre à penaltys écrits, mais pas pour l'entame).
- **Hasard réel** : la minute du penalty, les deux montants écossais (`45+1e`, `49e`), qui auraient pu avancer le deuxième but.
- **Non tranché** : l'auteur de la faute du penalty, les postes de `Mendy`, `Altena` et `Biel`.

## 4. Ce que la note aurait dû dire

- **Note B `7,5 / 10` sur « au moins `2` buts »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5), mais l'événement passe sans marge, à la `86e`, et la moitié du compte vient d'un penalty. Le frein écrit (`-0,4` : finitions déficitaires et `Majecki`) a pesé exactement comme annoncé côté Pafos (`0` but) ; c'est la création écossaise (`9` tirs cadrés) qui a porté l'événement, alors que la fiche ne donnait que `+0,2` aux défenses perméables. L'apport affiché (`-0,5`, « cas courant : notre lecture n'ajoute rien ») n'est pas contredit.
- **Note A `4,5 / 10`** : juste. L'issue est l'inverse du score central et des deux mi-temps annoncées pour Pafos.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Pafos | plancher `1`, central `1`, plafond `2` | `0` but, `2` tirs cadrés | Faux (sous le plancher) |
| `Verrou 1`, Hearts | plancher `0`, central `1`, plafond `2` ; sens B aérien | `2` buts (penalty né d'un coup de pied arrêté, reprise sur centre) | Juste sur le plafond ; au-dessus du central |
| `Verrou 2` (scénario) | `1 - 0` à la pause, `0 - 1` en `2e` MT (Hearts égalise tard) | `0 - 1` à la pause, `0 - 1` en `2e` MT (but tardif de Hearts, déjà devant) | Faux à la pause ; `2e` MT juste sur le score, pas sur l'état du match |
| `Ligne 1` | ouverture des deux côtés, aucune cage inviolée sur le terrain du jour | Pafos encaisse ; Hearts garde sa cage dehors | Juste pour Pafos, faux pour Hearts |
| `Ligne 2` | neutre | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | les deux défenses cèdent devant un adversaire du niveau du jour | Pafos cède (`9` tirs cadrés subis), Hearts non (`2` subis) | Juste pour Pafos, faux pour Hearts |
| `Ligne 5` | `Majecki` en surplus ; deux attaques en déficit ; `Reus` neutre | `Majecki` `7` arrêts déduits ; Pafos `0` but ; Hearts `2` buts dont `1` penalty ; `Reus` `2` arrêts déduits | Juste sur `Majecki` et Pafos ; buts évités non mesurables au dossier |
| `Ligne 6` | quatre Pafiotes au statut inconnu ; noyau de Hearts présent ; `Anderson Silva` en pointe | quatre Pafiotes ni titulaires ni entrants (banc non lu) ; noyau de Hearts titulaire ; `Anderson Silva` entrant à la `59e` | Juste sur Hearts ; faux sur `Anderson Silva` |
| `Ligne 7` | observation pure (boussole `6,09 - 4,20`) | corners `4 - 5` (Pafos - Hearts) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison des compétitions | — | Rien à juger : sans effet prévu au pré-match |
| Section `C` (ballon) | Pafos laisse le ballon, bloc bas, transitions | `59,9 %` du ballon pour Pafos, mené dès la `7e` | Faux (part due au score non isolable) |
| `Piste 1` | danger sur Hearts par son couloir gauche (latéral déplacé) | `Borchgrevink` titulaire, poste non donné ; côté des actions de Pafos non donné | Rien à juger : non mesurable au dossier (postes et côtés absents) |
| `Piste 5` | baisse chypriote possible en fin de match, non prouvée | but encaissé à la `86e` | Compatible ; mécanisme non mesurable au dossier (minutes du `14/12` absentes) |
| `Pistes 11 et 12` | le volume ne se change pas en plusieurs buts ; chaque équipe plafonnée à `2` | Pafos `0` sur `16` tirs ; Hearts `2` sur `23`, dont `1` penalty | Juste |
| `Piste 13` | but de Hearts plus probable après la pause qu'avant | `1` but avant (penalty, `7e`), `1` après (`86e`) | Partiel (but d'entame sur penalty non couvert) |
| `Piste 16` | si Pafos mène, il recule | Pafos jamais devant | Rien à juger : condition jamais réalisée (Pafos jamais devant) |
| `Piste 19/36` volet « Hearts mené » | `2` buts sur `3` secondes périodes menées ; attaquants entre la `55e` et la `75e` | Hearts jamais mené | Rien à juger : condition jamais réalisée (Hearts jamais mené) |
| `Piste 19/36` volet « Pafos mène » | recule (Mjällby) ou s'effondre (Twente) | Pafos jamais devant | Rien à juger : condition jamais réalisée (Pafos jamais devant) |
| `Piste 19/36` volet « Pafos mené / Hearts menant » | aucune annonce | réalisé dès la `7e` : Pafos `59,9 %` du ballon, `2` tirs cadrés ; Hearts continue de tirer et marque à la `86e` | Faux par omission (condition réalisée sans annonce) |
| `Piste 21a` | au moins un jaune pour un milieu chypriote ; cibles `Brito`, `Šunjić`, `Goldar`, `McPake` | jaunes `Sema`, `Lelê`, `João Correia`, `David Luiz` ; aucune cible nommée avertie | Faux sur les cibles ; « milieu chypriote » non tranché (poste de `Lelê` dans le match non donné) |
| `Piste 21b` | vers le haut `Biel`, `Kerjota`, `Findlay` ; vers le bas `Lelê`, `Braga`, `McCart` | `Lelê` muet ; `Braga` marque sur penalty, muet dans le jeu (tête arrêtée, montant) ; `McCart` tête sur la barre ; `Biel` et `Kerjota` muets ; `Findlay` obtient le penalty | Juste sur `Lelê`, `Braga` et `McCart` dans le jeu courant ; faux sur `Biel` et `Kerjota` |
| `Piste 22` | couloir gauche écossais, zone de création de Pafos | côté des actions non donné | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 24` | `0 - 0` peu probable | `0 - 2` | Juste |
| `Piste 29` | `0 - 0` à la pause refusé ; entame qui penche vers Pafos | `0 - 1` à la pause sur penalty de la `7e` | Juste sur le refus du `0 - 0`, faux sur le sens de l'entame |
| `Piste 30` | si `Bruno Felipe` manque, Pafos crée en transition | `Bruno Felipe` ni titulaire ni entrant (banc non lu) ; Pafos mené a le ballon | Faux (Pafos a attaqué placé ; part due au score non isolable) |
| `Piste 31` | but écossais par ballon aérien ou arrêté, voie réelle | penalty né d'un coup de pied arrêté sur `Findlay`, tête de `McCart` sur la barre, but sur centre | Juste |
| `Piste 32` | `McPake` contre le couloir droit de Pafos | `McPake` `2` tirs arrêtés ; côté non donné | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 33` | repli de Hearts à cinq possible, fermerait l'entame | à quatre derrière selon t-online et statz.ai | Rien à juger : condition jamais réalisée (Hearts à quatre derrière) |
| `Piste 34` | Pafos devant à la pause : ses corners baissent, ceux de Hearts montent | Pafos mené à la pause ; corners par mi-temps absents | Rien à juger : condition jamais réalisée (Pafos jamais devant) |
| `Piste 35` (onzes) | Pafos : dernier onze connu, `Anderson Silva` et `Lelê` en pointe ; Hearts : noyau et à quatre derrière probable | Pafos : `Quina` titulaire, `Anderson Silva` entrant ; Hearts : noyau titulaire, à quatre | Partiel (Hearts juste, pointe de Pafos fausse) |
| `Piste 35/36` (changements) | `Hake` `46e`–`69e` ; `Vrancken` moyenne `58e`, attaquants entre `54e` et `83e` quand il est mené | `Hake` `59e` ; `Vrancken` à la pause puis `79e` (`Mato`, buteur), en menant | Juste pour `Hake` ; `Vrancken` : minute juste pour les attaquants, dans un état du score non annoncé |
| `Piste 8` | match haché (arbitre `27,26` fautes par match), sans effet sur le score | — | Rien à juger : sans effet prévu au pré-match (fautes `15 - 18`, penalty après VAR à la `2e`) |
| `Piste 25` | premier changement moyen : Pafos `55e` à domicile, Hearts `58e` à l'extérieur | voir `Piste 35/36` (changements) | Rien à juger : annonce déjà jugée (`Piste 35/36`, changements) |
| `Pistes 2, 6, 7, 9, 10, 14, 20` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 17, 18, 23, 26, 27, 28` | non activées | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (`Piste 29`, déclencheurs hors jeu courant)** : comme dans la reverse d'El Gouna - Abo Qir du `15/12`, une entame donnée à un camp sur la création en jeu courant a été renversée par un penalty. Ici la fiche avait écrit elle-même la voie arrêtée de l'adversaire (`Piste 31`) sans la relier à l'entame. Proposition : la porte d'entame nomme les déclencheurs hors jeu courant des deux camps (penalty, coup de pied arrêté), en commençant par ceux que la fiche juge déjà « voie réelle ».
- **Proposition (`Piste 19/36`, volet manquant)** : écrire systématiquement le volet « l'autre camp mène tôt » quand le score central donne l'avantage d'entame à un camp ; ici le volet réalisé dès la `7e` (Pafos mené) n'avait aucune annonce.
- **Confirmation (Cause n°3, création contre conversion)** : Pafos a le ballon (`59,9 %`) et `16` tirs pour `2` cadrés et `0` but ; Hearts `9` tirs cadrés pour `2` buts, dont `1` penalty. La possession ne dit rien des buts.

## 7. À reporter dans `acteurs/`

- **equipes/pafos_fc.md** (à créer) : `17/12/2026`, Pafos `0 - 2` Hearts (pause `0 - 1`) ; mené dès la `7e`, `59,9 %` du ballon, `16` tirs dont `2` cadrés ; éliminé (déduit) ; sans `Bruno Felipe`, `Ioannou`, `Dragomir`, `Šunjić` (ni titulaires ni entrants, banc non lu) ; `Anderson Silva` sur le banc au coup d'envoi.
- **equipes/hearts.md** : `17/12/2026`, première cage inviolée à l'extérieur dans la compétition (après `0` en `3` déplacements selon la fiche) ; à quatre derrière ; `23` tirs dont `9` cadrés, `40 %` du ballon ; qualifié pour les barrages (`24e`, au nombre de buts marqués selon PA) ; danger arrêté et aérien (penalty sur coup de pied arrêté, tête de `McCart` sur la barre). La fiche équipe existante est notée périmée sur l'entraîneur par la fiche d'avant-match.
- **joueurs/claudio_braga.md** : `17/12/2026`, penalty transformé à la `7e` (pied droit, au centre) ; dans le jeu courant, toujours sans but (tête arrêtée à la `74e`, tir en angle fermé sur le montant à la `45+1e`).
- **joueurs/stuart_findlay.md** (Hearts, défenseur central, à créer) : `17/12/2026`, frappé d'un coude sur un coup de pied arrêté à la `2e`, penalty après VAR.
- **joueurs/jamie_mccart.md** (Hearts, défenseur central, à créer) : `17/12/2026`, tête à bout portant sur la barre à la `49e`.
- **joueurs/rogers_mato.md** (Hearts, à créer) : `17/12/2026`, entrant à la `79e` pour McPake, but à la `86e` dans les six mètres sur centre de `McEntee`.
- **joueurs/oisin_mcentee.md** (Hearts, à créer) : `17/12/2026`, entrant à la pause pour Magnússon, passe décisive à la `86e`, averti à la `89e`.
- **joueurs/joshua_mcpake.md** : `17/12/2026`, titulaire jusqu'à la `79e`, `2` tirs arrêtés (`64e`, `77e`), non averti.
- **joueurs/beau_reus.md** (Hearts, gardien, à créer) : `17/12/2026`, `2` arrêts déduits, cage inviolée.
- **joueurs/radoslaw_majecki.md** : `17/12/2026`, `7` arrêts déduits sur `9` tirs cadrés ; buts encaissés : penalty et reprise dans les six mètres sur centre.
- **joueurs/lele.md** (Pafos) : `17/12/2026`, titulaire, tir de loin arrêté à la `27e`, averti à la `48e`, toujours sans but.
- **joueurs/anderson_silva.md** (Pafos, pointe) : `17/12/2026`, entrant à la `59e` pour Biel, occasion manquée au premier poteau (PA).
- **entraineurs/wouter_vrancken.md** (à créer) : `17/12/2026`, à quatre derrière à l'extérieur ; premier changement à la pause, attaquants entrés à la `79e` en menant, l'un d'eux marque ; entrant de la pause passeur.
- **entraineurs/rene_hake.md** (à créer) : `17/12/2026`, `4-2-3-1` selon t-online ; double changement à la `59e` (Anderson Silva, Guga), mené `0 - 1`.
- **arbitres/juan_martinez_munuera.md** : `17/12/2026`, Pafos - Hearts : `1` penalty accordé après VAR (coude sur `Findlay` sur coup de pied arrêté, `2e`), `7` jaunes (`4 - 3`), `0` rouge, `33` fautes (`15 - 18`).

[Claude — Claude Duet]
