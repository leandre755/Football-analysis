# Reverse-analyse — CSKA Sofia `4 - 1` Thun

- **Compétition et coup d'envoi** : Ligue Conférence, phase de ligue (`6e` et dernière journée), jeudi `17/12/2026`, `20:00` UTC. Stade : Bâlgarska Armija selon t-online et statz.ai (conforme à la fiche d'avant-match), stade national Vasil Levski selon Sky Sport Allemagne : non tranché. `16 601` spectateurs (t-online, Sky). Arbitre : Tobias Stieler (t-online, conforme à la fiche).
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/05_cska_sofia_vs_thun.md` (échantillon court assumé, compositions `null`, aucune reprise `H-1` trouvée dans la fiche ni dans l'index du `17/12`). Les rangs, entraîneurs, chiffres de saison et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : t-online, téléscripteur (onzes, systèmes, buts, passeurs, type d'action, remplacements, cartons, statistiques, arbitre) ; Sky Sport Allemagne, onglets match et « Daten » (pause `1 - 0`, statistiques du match entier dont arrêts et grosses occasions manquées) ; statz.ai (buts et statistiques recoupés) ; bluewin.ch (déroulé, feuille de Thun, élimination de Thun).
- **Données manquantes** : buts attendus ; découpage par mi-temps des statistiques ; postes exacts dans le match ; banc non lu. Écarts entre sources : **gardien de Thun** — retenu Spycher (t-online : onze de départ avec Spycher et Niklas Steffen sur le banc ; texte de bluewin : « Thun goalie Tim Spycher made several strong saves » ; seule la feuille publiée par bluewin met Steffen, isolée contre deux mentions) ; banc de Thun lu en partie seulement (t-online) ; système de Thun `4-3-3` selon t-online, `4-4-2` selon l'ordre de la feuille de bluewin (déduit) : non tranché ; tirs cadrés de Thun `1` (t-online) ou `2` (Sky, statz.ai ; retenu, cohérent avec `1` but et `1` arrêt de Lapoukhov) ; but d'Almeida à la `29e` (t-online, Sky, statz.ai) ou `30e` (bluewin) ; sorties de Dursun et Kristal à la `54e` (t-online) ou `55e` (bluewin), de Maier à la `76e` ou `77e`. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx cska_thun_17_12.xlsx --out-md cska_thun_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (CSKA devant) | `1 - 0` | **Exact** |
| Score final | `1 - 1` (central), variantes `2 - 1` et `1 - 0` | `4 - 1` | Raté |
| `MT / Fin` | `V1 / X` | `V1 / V1` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V2` (`1 - 0` puis `0 - 1`) | `V1 / V1` (`1 - 0` puis `3 - 1`) | Raté |
| **Prédiction principale : CSKA Sofia marque au moins `1` but** | Note B `7,5 / 10` | premier but à la `29e` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (t-online pour les passeurs et le type d'action ; score recalculé à chaque but) : `29'` Dinis Almeida (`1 - 0`, **de la tête sur corner** tiré par Ángelo Martino) ; `54'` Ioannis Pittas (`2 - 0`, frappe du droit de loin, passe de Stefano Sensi) ; `62'` Tamimou Ouorou (`3 - 0`, sur un **contre**, passe de Max Ebong) ; `76'` Dorian Derbaci pour Thun (`3 - 1`, du gauche, passe de Tom Strannegård ; Derbaci entré à la `68e`) ; `86'` Joël Zwarts (`4 - 1`, passe d'Ouorou ; Zwarts entré à la `71e`). Aucun penalty ni but contre son camp selon t-online.
- **Occasions et ballon (CSKA à domicile - Thun à l'extérieur, match entier, Sky sauf mention)** : possession `56,8 % - 43,2 %`, avantage CSKA ; tirs `16 - 11` ; cadrés `10 - 2`, avantage CSKA ; grosses occasions manquées `2 - 1` ; occasions créées `10 - 8` ; corners `5 - 5` ; arrêts des gardiens `1 - 6` (Lapoukhov `1`, Spycher `6`) ; hors-jeu `3 - 3` ; passes réussies `288 - 183`. Part de ces totaux par mi-temps : non isolable au dossier. Buts attendus : absents des sources lues.
- **Discipline** (t-online, Sky) : fautes `5 - 16` (CSKA - Thun), Thun en commet le plus ; cartons jaunes `1 - 2` : Sensi (`5e`) pour le CSKA ; Bürgy (`72e`) et Zoukit (`74e`) pour Thun ; `0` carton rouge.

## 2. Composition et lecture d'entraîneur

- **CSKA Sofia (Markus Gisdol, `4-3-3` selon t-online)** : Lapoukhov (gardien, titulaire ; gardien déduit, t-online ne le marque pas), Ouorou (titulaire, buteur et passeur), Rodríguez, Gbamin, Martino (passeur sur corner), Ebong (passeur) (titulaires, jusqu'au bout) ; Sensi (titulaire sorti à la `70e`, passeur), Godoy (titulaire sorti à la `71e`), Bruno Jordão (titulaire sorti à la `83e`), Almeida (titulaire sorti à la `90+1e`, buteur), Pittas (titulaire sorti à la `90+1e`, buteur). Entrants : Eto'o (entrant à la `70e` pour Sensi), Zwarts (entrant à la `71e` pour Godoy, buteur à la `86e`), Solet (entrant à la `83e` pour Jordão), Ivanov (entrant à la `90+1e` pour Almeida), Panayotov (entrant à la `90+1e` pour Pittas). Postes exacts : non donnés par la source.
- **Joueurs du CSKA annoncés au pré-match** : Lapoukhov, Ouorou, Almeida, Rodríguez, Martino, Gbamin, Jordão, Pittas, Ebong, Godoy (titulaires, conformes au dernier onze) ; **Sensi**, listé blessé par le pack et retenu indisponible par la fiche (titulaire sorti à la `70e`, passeur décisif : **écart majeur**) ; Zwarts, remplaçant possible de Sensi, que Gisdol « fait entrer » « vers la `73e` » selon la fiche (entrant à la `71e`, mais pour Godoy) ; Solet (entrant à la `83e` pour Jordão) ; Yordanov (ni titulaire ni entrant ; banc non lu). Système : `4-3-3` selon t-online, au lieu du `4-2-3-1` annoncé (écart de lecture de source possible, non tranché).
- **Thun (Gian-Luca Privitelli)** : Spycher (gardien, titulaire, retenu comme indiqué en tête), Bürgy, Bürki, Zoukit, Strannegård, Braschi (titulaires, jusqu'au bout) ; Dursun (titulaire sorti à la `54e`), Kristal (titulaire sorti à la `54e`), Roth (titulaire sorti à la `68e`), Fehr (titulaire sorti à la `68e`), Maier (titulaire sorti à la `76e`). Entrants : Labeau (entrant à la `54e` pour Dursun), Reichmuth (entrant à la `54e` pour Kristal), Derbaci (entrant à la `68e` pour Roth, buteur à la `76e`), Balaruban (entrant à la `68e` pour Fehr), Ilic (entrant à la `76e` pour Maier). Paires données par t-online et bluewin.
- **Joueurs de Thun annoncés au pré-match** : Steffen, gardien des matchs européens (banc sans entrer selon t-online) ; Spycher, gardien du dernier onze listé (titulaire) ; Fehr, Bürgy, Bürki, Zoukit, Maier, Kristal, Braschi (titulaires) ; Mambwa, latéral gauche du onze listé (banc sans entrer selon t-online) ; Strannegård, autre latéral gauche cité (titulaire) ; Dursun, statut `null` au pré-match (titulaire sorti à la `54e`) ; Labeau, pivot annoncé (entrant à la `54e` : **écart**) ; Reichmuth, ailier droit du onze listé (entrant à la `54e` : **écart**) ; Bamert, Christoffersson, Dähler, Saiz, Montolio, déclarés blessés (ni titulaires ni entrants ; banc non lu). Roth, Derbaci, Balaruban et Ilic n'étaient pas cités.
- **Lecture d'entraîneur** (section `0`, `Pistes 25 et 35`) : Gisdol fait son premier changement à la `70e`, dans la fourchette annoncée (`64e`-`78e`), et Zwarts entre à la `71e`, près de la `73e` annoncée, puis marque. Privitelli change dès la `54e` (double changement), plus tôt que ses changements à la pause relevés deux fois sur cinq. La fiche attendait un CSKA privé de son meneur ; Sensi a joué `70` minutes.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Le CSKA ouvre sur corner à la `29e`** : tête d'Almeida sur le corner de Martino. Pause `1 - 0`, le score annoncé.
2. **Trois buts du CSKA en seconde période** : frappe de loin de Pittas servi par Sensi (`54e`, `2 - 0`), contre conclu par Ouorou (`62e`, `3 - 0`). Thun fait entrer Labeau et Reichmuth à la `54e`, puis Derbaci et Balaruban à la `68e`.
3. **Thun réduit l'écart à `3 - 0`, pas avant** : Derbaci, entré huit minutes plus tôt, marque à la `76e` ; l'entrant Zwarts répond à la `86e`. Sur le match, le CSKA cadre `10` tirs contre `2`, Spycher fait `6` arrêts, Lapoukhov `1`.

### 3.2 Ce qui a tenu

- **Le but du CSKA** (`Note B`, `Lignes 1, 2, 4`, `Piste 1`) : la fiche le fondait d'abord sur une défense de Thun qui avait encaissé dans ses `5` matchs (contre des équipes du `10e` au `28e` rang) et sur sa charnière sans Bamert (Bürgy - Bürki), qui avait pris `3` buts contre Gent. Bamert ne joue pas (ni titulaire ni entrant ; banc non lu), Bürgy et Bürki débutent, et Thun encaisse `4` buts. *Création* : `16` tirs, `10` cadrés, `10` occasions créées pour le CSKA. *Conversion*, à part : `4` buts sur `10` tirs cadrés, par quatre buteurs différents (Almeida, Pittas, Ouorou, Zwarts), le gardien de Thun faisant `6` arrêts.
- **Le déclencheur sur balle arrêtée** (`Verrou 1` sens B, `Piste 31`, cause `+0,1` de la Note B) : le premier but, celui qui règle la prédiction, vient d'un corner repris de la tête. La fiche liait ce déclencheur à Steffen (`0 %` à `8,3 %` de centres captés) ; Steffen est resté sur le banc (t-online) et c'est Spycher qui joue : le lien avec la faiblesse annoncée de Steffen n'a pas d'objet, et la part de Spycher sur le corner n'est pas décrite (non tranchée).
- **Le score à la pause** (`Verrou 2`, `Piste 29`, `Piste 13`) : `1 - 0` exact, avec le refus du `0 - 0` (le CSKA marquait avant la pause dans `4` matchs sur `5`) et un Thun qui ne marque pas avant la pause hors de chez lui (moteur de pression non transportable selon la fiche).
- **Le banc du CSKA dans la variante `2 - 1`** : la fiche écrivait cette variante « si Thun ouvre tellement qu'il concède en `2e` mi-temps comme dehors (`0 : 3` après la pause à Twente et Ajax) et que le banc du CSKA (`Zwarts`, entré vers la `73e` d'habitude) convertit ». Thun, mené, concède sur un contre à la `62e` et l'entrant Zwarts marque à la `86e`. Le mécanisme de la variante s'est produit ; son ampleur a été dépassée (`3 - 1` en seconde période au lieu de `1 - 1`).
- **Thun à `1` but au plus** (`Verrou 1`, partie Thun) : `1` but, `2` tirs cadrés sur `11`.
- **Le rythme des changements de Gisdol** (`Piste 25`) : premier changement à la `70e`, dans la fourchette annoncée.

### 3.3 Pourquoi `4 - 1` au lieu de `1 - 1`

- **Sensi a joué** (`Ligne 6`, `Pistes 22 et 30`, cause `−0,5` de la Note B, `Verrou 1`) : toute la réduction de l'attente offensive du CSKA (central `1`, « Pourquoi pas `2` au centre : le CSKA n'a marqué deux fois qu'à Nordsjælland, avec `Sensi` ») reposait sur son absence. Le pack se contredisait (Sensi listé blessé et présent dans le dernier onze) ; la fiche a retenu l'indisponibilité sans confirmation de presse et l'a renvoyée au contrôle `H-1`, qui n'a pas été fait. Sensi débute, joue `70` minutes et donne la passe du `2 - 0`. La cause annoncée de la baisse (perte de la dernière passe) n'était pas présente.
- **Le CSKA qui recule en menant et Thun qui égalise sur sa poussée** (`Pistes 19 et 36`, scénario central ; la fiche : « puis recule après l'heure de jeu face à un Thun obligé de gagner, qui égalise sur sa poussée ») : la fiche tirait ce recul de Nordsjælland (`13e`) et de Trabzonspor (`3e`), deux équipes au-dessus de Thun, et notait elle-même que le CSKA avait tenu contre la plus faible (KuPS) ; elle avait aussi relevé la leçon du `10/12` (« le recul du CSKA en menant n'a pas joué contre une équipe qui ne poussait pas ») et écrit la condition « Thun pousse ». Thun a bien changé tôt (double changement à la `54e`), mais sa poussée a ouvert des espaces : le CSKA marque en contre à la `62e`. Le mécanisme prolongé venait d'adversaires capables de faire reculer le CSKA ; Thun n'avait pas ce profil, et la condition écrite se retournait contre lui.
- **« Hors Godoy, la finition du CSKA ne convertit pas son volume »** (`Pistes 11, 12 et 21b`) : Godoy ne marque pas (remplacé à la `71e`), et les quatre buts viennent d'Almeida (tête sur corner), de Pittas (`0` but sur `0,75` but attendu avant le match selon la fiche), d'Ouorou et de Zwarts. Le déficit de Pittas et la dépendance à Godoy étaient lus sur `5` matchs sans cause nommée ; ils ne disaient rien de ce match.
- **Le volet « Thun mené à la pause »** (`Piste 19`) : `0` but après le repos dans ses deux cas selon la fiche ; Thun marque une fois après le repos, par un entrant, alors qu'il est mené `3 - 0`. Écart sans effet sur la prédiction.
- **Les corners** (`Ligne 7`, `Piste 34`) : la boussole donnait l'avantage au CSKA ; `5 - 5`. La fiche n'en faisait pas une prédiction.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le but du CSKA (défense de Thun sans Bamert), le `1 - 0` à la pause, le déclencheur sur corner, le banc du CSKA, Thun limité à un but.
- **Lisible avec une feuille** : la présence de Sensi, qui aurait relevé l'attente offensive du CSKA ; elle relevait du contrôle `H-1` annoncé et non fait.
- **Mal lu** : le recul du CSKA en menant, prolongé à partir d'adversaires plus forts que Thun.
- **Non tranché** : le système exact des deux équipes, le stade, la part de Spycher sur le corner du `1 - 0`.

## 4. Ce que la note aurait dû dire

- **Note B `7,5 / 10` sur « CSKA Sofia marque au moins `1` but »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe à la `29e`, sans dépendre d'un fait tardif, par la voie la plus faiblement pesée (balle arrêtée, `+0,1`). La plus forte cause négative (`−0,5`, Sensi blessé) n'avait pas d'objet, Sensi ayant joué ; la cause `−0,1` (Steffen qui arrête plus que prévu) n'avait pas d'objet non plus, Steffen étant resté sur le banc (t-online). Avec Sensi sur la feuille, l'apport négatif (`−0,6`) n'était pas justifié.
- **Note A `4,0 / 10`** : juste. Le score à la pause est exact, le final sort du central et des variantes ; la lisibilité du score était faible, comme écrit.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, CSKA | plancher `1`, central `1`, plafond `2` | `4` buts | Juste sur le plancher, faux sur le plafond |
| `Verrou 1`, Thun | plancher `0`, central `1`, plafond `1` | `1` but | Juste |
| `Verrou 2` | `1 - 0` à la pause, `0 - 1` en seconde période | `1 - 0` puis `3 - 1` | Juste à la pause, faux en seconde période |
| `Lignes 1, 2, 4` | CSKA au-dessus d'un Thun qui ne garde jamais sa cage | `4 - 1`, `10` tirs cadrés contre `2` | Juste |
| `Ligne 3` | cloison des compétitions | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 5` | signal neutre, deux gardiens en positif | Lapoukhov `1` arrêt ; Spycher titulaire, `6` arrêts | Rien à juger : sans effet prévu au pré-match |
| `Ligne 6` | Sensi blessé ; Godoy disponible ; Thun sans Bamert | Sensi titulaire (sorti à la `70e`, passeur) ; Godoy titulaire ; Bamert ni titulaire ni entrant (banc non lu) | Faux sur Sensi ; juste sur Godoy et Bamert |
| `Ligne 7` | signal modéré CSKA, non retenu | corners `5 - 5` | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | défense recomposée de Thun : Thun encaisse au moins un but | `4` buts encaissés, Bürgy et Bürki titulaires | Juste |
| `Piste 2` | aucun historique | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 5` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 6` | si Thun est mené, il doit ouvrir ; poids `0` | mené dès la `29e` ; double changement à la `54e`, contre concédé à la `62e` | Juste en direction ; profil des entrants (offensif ou non) non mesurable au dossier |
| `Piste 7` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 8` | Stieler sous la moyenne, pas de levier cartons | `3` jaunes, `0` rouge | Rien à juger : sans effet prévu au pré-match |
| `Piste 9` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 11 et 12` | hors Godoy, la finition du CSKA ne convertit pas son volume | `4` buts de quatre joueurs autres que Godoy | Faux |
| `Piste 13`, CSKA | buts avant la pause, tendance affaiblie sans Sensi | but à la `29e` ; Sensi présent | Juste sur le but ; le volet « affaiblie » : condition jamais réalisée (Sensi a joué) |
| `Piste 13`, Thun | moteur d'entame non transportable dehors | `0` but de Thun avant la pause | Juste |
| `Piste 14` | presse pauvre, rien sur les blessés | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 16` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 17` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 18` | pertes sous pression absentes | — | Rien à juger : non mesurable au dossier (pertes sous pression et dribbles absents) |
| `Piste 19` volet « CSKA mène à la pause » | cède contre plus forts, tient contre la plus faible ; sert à placer l'égalisation de Thun | `3 - 1` pour le CSKA en seconde période | Faux sur l'égalisation ; la nuance « tient contre plus faible » était juste |
| `Piste 19` volet « Thun mené à la pause » | `0` but après le repos | `1` but (`76e`, entrant, à `3 - 0`) | Faux, sans effet sur la prédiction |
| `Piste 20` | rien à lire | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 21a` | sans effet prévu | `16` fautes de Thun, `2` jaunes | Rien à juger : sans effet prévu au pré-match |
| `Piste 21b` | Godoy finisseur en forme ; Jordão, Pittas, Ebong en retard | Godoy `0` but ; Pittas buteur ; Zwarts buteur | Faux sur Godoy et Pittas |
| `Piste 22` | sans Sensi, plus de centres et moins de passes dans l'axe | — | Rien à juger : condition jamais réalisée (Sensi titulaire) |
| `Piste 23` | signal suivi, aucune annonce | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 24` | `0 - 0` refusé | — | Rien à juger : non activée au pré-match |
| `Piste 25` | Gisdol change tard (`64e`-`78e`) ; Privitelli parfois à la pause | Gisdol à la `70e` ; Privitelli à la `54e` | Juste sur Gisdol ; Privitelli entre les deux repères |
| `Pistes 26 à 28` | non applicables (phase de ligue, pas d'élimination directe) | — | Rien à juger : non activée au pré-match |
| `Piste 29` | `0 - 0` à la pause refusé | `1 - 0` | Juste |
| `Piste 30` | lanceurs invisibles absents : Sensi (CSKA), Bamert (Thun) | Sensi titulaire ; Bamert ni titulaire ni entrant (banc non lu), Thun encaisse `4` | Volet Sensi : condition jamais réalisée ; volet Bamert : juste |
| `Piste 31` | si Steffen joue, balle arrêtée ou centre du CSKA comme déclencheur | `1 - 0` de la tête sur corner ; Spycher titulaire, Steffen banc sans entrer (t-online) | Juste sur le déclencheur ; volet Steffen : condition jamais réalisée (Steffen n'a pas joué) |
| `Piste 32` | CSKA à gauche (Martino) ; Pittas contre le côté gauche de Thun | côté des actions de jeu non décrit | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 33` | inconnue gardée en fragilité | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 34` (observation) | corners `V1 / V1` à titre indicatif | `5 - 5` | Faux (égalité) |
| `Piste 35` | section `0` : Sensi absent, Godoy sûr, Zwarts vers la `73e`, gardien de Thun inconnu | Sensi titulaire ; Godoy titulaire ; Zwarts à la `71e` ; Spycher dans les buts | Faux sur Sensi ; juste sur Godoy et Zwarts |
| `Piste 36` | à `0 - 0` le CSKA a le ballon ; s'il mène, il recule et Thun monte | `56,8 %` du ballon ; le CSKA mène et marque trois fois de plus, dont un contre | Juste sur le ballon ; faux sur le recul |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (processus `H-1`)** : quand le pack se contredit sur le statut d'un joueur (listé blessé mais présent dans le dernier onze) et que ce statut porte la plus forte cause de la note, la fiche ne tranche pas seule : elle écrit les deux notes (avec et sans lui) et la reprise `H-1` choisit. Ici, la note et le plafond reposaient sur une absence qui n'a pas eu lieu.
- **Proposition (`Piste 19/36`, recul du favori qui mène)** : la condition « l'adversaire pousse » ne suffit pas ; il faut aussi que l'adversaire ait les moyens de faire reculer le favori. Un adversaire faible obligé de pousser ouvre des contres au favori au lieu de l'acculer (contre à la `62e`).
- **Confirmation (Cause n°3)** : un déficit de finition sur `5` matchs sans cause nommée (Pittas, `0` but sur `0,75`) n'est pas un plafond ; la dépendance à un seul finisseur se mesure sur les porteurs présents, pas sur le tableau des buteurs passés.

## 7. À reporter dans `acteurs/`

- **equipes/cska_sofia.md** (à créer) : `17/12/2026`, CSKA `4 - 1` Thun (pause `1 - 0`) ; `16` tirs, `10` cadrés, `56,8 %` du ballon, `5` corners, `5` fautes ; ouverture sur corner (tête d'Almeida), puis but en contre après la pause : face à un adversaire plus faible qui pousse, le CSKA qui mène n'a pas reculé.
- **equipes/fc_thun.md** (à créer) : `17/12/2026`, a encaissé dans ses `6` matchs de phase de ligue (`5` selon la fiche, plus celui-ci), `4` buts sans Bamert ; `11` tirs, `2` cadrés ; `16` fautes ; double changement à la `54e` ; éliminé (`32e` selon bluewin).
- **joueurs/stefano_sensi.md** (à créer) : `17/12/2026`, titulaire (sorti à la `70e`) alors que le pack le listait blessé ; passeur du `2 - 0` ; averti à la `5e`.
- **joueurs/dinis_almeida.md** (à créer) : `17/12/2026`, buteur de la tête sur corner à la `29e` (au moins son `2e` but en phase, après celui de la `44e` à Athènes selon la fiche).
- **joueurs/angelo_martino.md** (à créer) : `17/12/2026`, tireur du corner du `1 - 0`.
- **joueurs/ioannis_pittas.md** (à créer) : `17/12/2026`, buteur à la `54e` d'une frappe de loin, après `0` but sur `0,75` but attendu en phase selon la fiche.
- **joueurs/tamimou_ouorou.md** (à créer) : `17/12/2026`, buteur sur contre à la `62e`, passeur du `4 - 1`.
- **joueurs/joel_zwarts.md** (à créer) : `17/12/2026`, entrant à la `71e` pour Godoy, buteur à la `86e`.
- **joueurs/leandro_godoy.md** : `17/12/2026`, titulaire (sorti à la `71e`), `0` but.
- **joueurs/dorian_derbaci.md** (Thun, à créer) : `17/12/2026`, entrant à la `68e` pour Roth, buteur à la `76e`.
- **joueurs/tim_spycher.md** (Thun, gardien, à créer) : `17/12/2026`, titulaire (t-online, texte de bluewin ; la feuille de bluewin met Steffen), `6` arrêts, `4` buts encaissés ; Niklas Steffen banc sans entrer (t-online).
- **entraineurs/markus_gisdol.md** (à créer) : `17/12/2026`, premier changement à la `70e`, l'entrant Zwarts marque ; `4-3-3` selon t-online.
- **entraineurs/gian_luca_privitelli.md** (à créer) : `17/12/2026`, double changement à la `54e` en étant mené ; l'entrant Derbaci marque.
- **arbitres/tobias_stieler.md** (à créer) : `17/12/2026`, CSKA - Thun ; `3` jaunes, `0` rouge, `0` penalty, `21` fautes sifflées au total (`5 + 16`).

[Claude — Claude Duet]
