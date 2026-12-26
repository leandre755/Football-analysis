# Reverse-analyse — Atalanta `4 - 0` Mjällby

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` et dernière journée, jeudi `17/12/2026`, `20:00` UTC, New Balance Arena, Bergame. Arbitre : Manfredas Lukjančukas (statshub.com), celui qu'annonçait la fiche.
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/02_atalanta_vs_mjallby.md` (composition officielle `null` à l'écriture, aucune reprise `H-1` trouvée dans les fichiers du canal). Les rangs, entraîneurs, séries et chiffres antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : statz.ai (score, buts et minutes, penalty, systèmes, possession, tirs, tirs cadrés, corners, fautes, tacles, passes, cartons par équipe), footballcritic.com (onzes de départ avec postes et liste des remplaçants, date `17/12/2026` vérifiée), statshub.com (score final, arbitre), *Tuttomercatoweb* (bulletin de notes : action de chaque but, passeurs, penalty, remplacements, cartons, arrêts, but refusé), foot-africa.com (minutes des buts, entrées de Sulemana et Kossounou, classement), prensafutbol.cl (score à la pause `3 - 0`, minute du penalty). uefa.com (page compositions) non lue, la même page s'étant révélée vide pour les deux autres matchs.
- **Données manquantes** : buts attendus, grosses occasions, découpage par mi-temps des tirs et de la possession, minute de l'avertissement de Rowe. Deux conflits entre sources : l'entrée de Sulemana (`58e` selon foot-africa, `59e` selon *Tuttomercatoweb*) ; les tirs cadrés de Mjällby (`1` selon statz.ai, alors que *Tuttomercatoweb* décrit deux arrêts de Sportiello, sur un coup franc d'Enggård et sur une frappe en diagonale de Kjær, plus une sortie sur un coup de pied arrêté en fin de match) : arrêts de Sportiello non tranchés (`1` ou `2`). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx atalanta_mjallby_17_12.xlsx --out-md atalanta_mjallby_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Atalanta devant) | `3 - 0` | Raté (issue juste) |
| Score final | `2 - 0` (central), variantes `2 - 1` et `1 - 1` | `4 - 0` | Raté (issue juste) |
| `MT / Fin` | `V1 / V1` | `V1 / V1` | Juste |
| `1re MT / 2e MT` séparées | `V1 / V1` (`1 - 0` puis `1 - 0`) | `V1 / V1` (`3 - 0` puis `1 - 0`) | Juste (issues ; score de la `2e` MT exact) |
| **Prédiction principale : l'Atalanta ne perd pas** | Note B `7,5 / 10` | victoire `4 - 0`, en tête dès la `7e` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (statz.ai, foot-africa, prensafutbol ; action selon *Tuttomercatoweb* ; score recalculé à chaque but) :
  - `7'` **Gianluca Scamacca** (`1 - 0`) : reprise de près sur le ballon repoussé après un corner (« sblocca la partita da pochi passi sulla respinta dopo il corner ») ; qui a repoussé (gardien ou défenseur) : non tranché.
  - `24'` **Lazar Samardžić** (`2 - 0`), passe d'Éderson : but né d'une erreur de relance de Mjällby (*Tuttomercatoweb*, qui reproche à Brännström ce début passif et cette erreur de relance) ; ce qui a provoqué l'erreur (pressing ou faute seule) : non tranché.
  - `43'` **Éderson**, **penalty** (`3 - 0`) : main de Gustavsson, penalty obtenu par Rowe ; Gustavsson averti sur l'action. L'action de Rowe qui précède la main (côté, centre ou dribble) n'est pas décrite : part de hasard non tranchée.
  - `87'` **Scamacca** (`4 - 0`), passe de Pašalić (entré à la `80e`) : frappe du droit depuis l'entrée de la surface, au second poteau.
  - Mjällby : un but de Bergström refusé pour hors-jeu en seconde mi-temps (*Tuttomercatoweb*, minute non donnée).
- **Occasions et ballon (Atalanta à domicile - Mjällby à l'extérieur, match entier, statz.ai)** : possession `71 % - 29 %`, avantage Atalanta ; tirs `25 - 4`, avantage Atalanta ; tirs cadrés `10 - 1`, avantage Atalanta ; corners `8 - 3`, avantage Atalanta ; passes `789 - 316` ; tacles `9 - 21`. Arrêts déduits : Lundin `6` (`10` cadrés moins `4` buts, penalty compris ; *Tuttomercatoweb* cite des arrêts sur Zappacosta, Samardžić et Rowe, et un poteau d'Éderson) ; Sportiello `1` ou `2` (conflit ci-dessus). Découpage par mi-temps des tirs : non isolable au dossier ; buts attendus et grosses occasions : absents des sources lues.
- **Discipline** : fautes `11 - 6` (statz.ai) ; cartons jaunes `1 - 1` (Atalanta : Rowe, en première mi-temps, minute non donnée ; Mjällby : Gustavsson, sur la main du penalty, `43e` déduite) ; `0` carton rouge ; `1` penalty sifflé.

## 2. Composition et lecture d'entraîneur

- **Atalanta (Maurizio Sarri, `4-2-3-1` selon statz.ai et footballcritic)**, titulaires et postes selon footballcritic, minutes selon *Tuttomercatoweb* et foot-africa : Marco Sportiello (gardien, titulaire) ; Davide Zappacosta (latéral droit, titulaire sorti à la `58e`) ; Giorgio Scalvini (titulaire sorti à la `71e`) ; Sead Kolašinac (titulaire) ; Lorenzo Bernasconi (latéral gauche, titulaire) ; Gaetano (titulaire) ; Éderson (titulaire, passeur à la `24e`, buteur sur penalty) ; Nicola Zalewski (ailier droit, titulaire sorti à la `58e` ou `59e`) ; Lazar Samardžić (milieu offensif axial, titulaire sorti à la `80e`, buteur) ; Jonathan Rowe (ailier gauche, titulaire sorti à la `71e`, averti, obtient le penalty) ; Scamacca (avant-centre, titulaire, doublé). Entrants : Raoul Bellanova (entrant à la `58e` pour Zappacosta), Kamaldeen Sulemana (entrant à la `58e` ou `59e` pour Zalewski), Odilon Kossounou (entrant à la `71e` pour Scalvini), Eljif Elmas (entrant à la `71e` pour Rowe), Mario Pašalić (entrant à la `80e` pour Samardžić, passeur à la `87e`). Banc sans entrer (liste footballcritic) : Kessié, Krstović, De Ketelaere, Kristensen, Pardel, Obrić, Sonzogni.
- **Joueurs de l'Atalanta annoncés au pré-match** : onze probable « groupe reposé lundi » : Kolašinac, Bernasconi, Éderson, Gaetano, Rowe, Scamacca (titulaires, conformes) ; Sportiello (titulaire, conforme) ; inconnus tranchés : latéral droit Zappacosta (titulaire ; Bellanova entrant à la `58e`), second central Scalvini (titulaire ; Kristensen et Obrić banc sans entrer, Kossounou entrant à la `71e`), les deux postes derrière l'avant-centre Zalewski et Samardžić (titulaires ; De Ketelaere banc sans entrer, Elmas entrant à la `71e`) ; Krstović, annoncé « entrant d'impact » (banc sans entrer) ; Kessié, statut contradictoire (banc sans entrer) ; Pašalić (entrant à la `80e`) ; Carnesecchi, Hien, Raspadori (absents des deux listes). Le onze n'est pas le « type Kairat » de la variante `1 - 1` : Sulemana et Obrić, qui en faisaient partie, n'ont pas débuté.
- **Mjällby (Andreas Brännström, `5-3-2` selon statz.ai ; cinq défenseurs dans les postes footballcritic)**, titulaires selon footballcritic, minutes selon *Tuttomercatoweb* : Alexander Lundin (gardien, titulaire) ; Granath (latéral droit, titulaire) ; Abdullah Iqbal, Norén, Pettersson (défenseurs centraux, titulaires) ; Agnarsson (latéral gauche, titulaire) ; Enggård (titulaire sorti à la `88e`) ; Gustavsson (titulaire, averti, main du penalty) ; Gustafson (titulaire sorti à la `90+1e`) ; Jeppe Kjær (titulaire) ; Jacob Bergström (titulaire, but refusé pour hors-jeu). Entrants : Leandersson (entrant à la `88e` pour Enggård), Youssef (entrant à la `90+1e` pour Gustafson). Banc sans entrer (liste footballcritic) : Hoffmann, Samuelsen, Svanberg, Wallinder, Nielsen, Helge, Hansen, Isaksson, Tidstrand, Lindberg.
- **Joueurs de Mjällby annoncés au pré-match** : Lundin, Norén, Iqbal, Gustavsson, Gustafson, Granath, Kjær (titulaires, conformes) ; Bergström, « incertain d'entrée » (titulaire) ; Youssef, alternative en pointe (entrant à la `90+1e`) ; Pettersson, Agnarsson, Enggård (titulaires, conformes au dernier onze connu) ; Miettinen, statut `null` (absent des deux listes) ; Dalsgaard et Stavitski (absents des deux listes, blessés selon la fiche) ; Samuelsen (banc sans entrer).
- **Lecture d'entraîneur** (`Piste 35`, section `0`) : la lecture tient presque entièrement. Sarri lance le groupe qui a soufflé lundi, comme la fiche le pensait, et fait son premier changement à la `58e` (fiche : « vers la `57e` »), à `3 - 0` ; seule erreur, Krstović n'entre pas. Brännström aligne son noyau à cinq derrière, comme dans ses deux déplacements, et ne change que deux joueurs, aux `88e` et `90+1e` (fiche : « change tard et peu (`2` à `4` changements, premier vers la `62e`) » ; plus tard et moins qu'annoncé).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **But dès la `7e` sur suite de corner**, puis `2 - 0` à la `24e` sur une erreur de relance suédoise ; *Tuttomercatoweb* parle d'un Mjällby passif en début de match.
2. **`3 - 0` avant la pause sur penalty** (`43e`, main de Gustavsson après une action de Rowe).
3. **Seconde mi-temps de gestion à sens unique** : sur le match entier, `71 %` du ballon et `25` tirs pour l'Atalanta contre `4` ; la part de la seconde mi-temps n'est pas isolable au dossier. Mjällby voit un but de Bergström refusé pour hors-jeu ; Scamacca ajoute le `4 - 0` à la `87e`, sur une passe de Pašalić entré à la `80e`.

### 3.2 Ce qui a tenu

- **L'écart de calibre et la domination atalantine** (`Lignes 1, 4`, `Note B` cause `+1,0`) : la fiche écrivait que le pressing et la domination territoriale de l'Atalanta priveraient Mjällby du ballon qu'elle avait contre des équipes classées `24e` à `32e`. *Création*, sur le match entier : `25` tirs, `10` cadrés, `8` corners et `71 %` de possession pour l'Atalanta. *Conversion*, à part : `4` buts, dont `1` penalty et `1` suite de corner, par trois joueurs (Scamacca deux fois, Samardžić, Éderson), malgré `6` arrêts déduits de Lundin. L'avance arrive à la `7e` et ne dépend d'aucun fait tardif.
- **La panne de conversion suédoise** (`Ligne 5`, `Pistes 11, 12`, cause `+0,5`) : la fiche voyait une attaque qui crée contre des faibles mais ne convertit plus, avec Kjær muet. *Création* suédoise : `4` tirs, `1` cadré (statz.ai), `29 %` du ballon : Mjällby n'a même pas créé, ce qui va plus loin que l'annonce. *Conversion* : `0` but, Kjær sans but, le seul but de Bergström refusé pour hors-jeu.
- **Le refus du `0 - 0` à la pause et l'entame atalantine** (`Piste 29`) : la porte `ET` était refusée parce que l'Atalanta, avec un onze d'attaque comme contre Pafos (`3 - 0` à la pause), n'avait pas fermé ses entames, et que Mjällby avait encaissé avant la pause dans ses deux derniers matchs. But à la `7e`, `3 - 0` à la pause : même score à la pause que contre Pafos.
- **Le bloc suédois à cinq et sa relance** (`Pistes 16, 36`, section `C`) : Mjällby défend à cinq comme annoncé ; la fiche notait que sa relance courte « contre un pressing de ce niveau, elle n'a jamais été mesurée » : le `2 - 0` naît d'une erreur de relance (lien avec le pressing non tranché).
- **Le corner comme voie de but** (`Piste 31`) : la fiche nommait « centres et coups de pied arrêtés atalantins (Scamacca, Kolašinac) » comme voie crédible ; le `1 - 0` est une reprise de Scamacca après un corner. La part de Lundin (qui « ne capte presque pas les centres » selon la fiche) n'est pas décrite.
- **Mjällby menée ne revient pas** (`Piste 19/36`, volet « Mjällby menée ») : menée dès la `7e`, elle termine à `4` tirs.

### 3.3 Pourquoi `3 - 0` et `4 - 0` au lieu de `1 - 0` et `2 - 0`

- **La pause a été prudente alors que la fiche décrivait un pilonnage** (`Verrou 2`) : la `Piste 29` retenait un « pilonnage atalantin dès la `1re MT` » et citait Pafos (`3 - 0` à la pause, avec un onze d'attaque) comme modèle ; le `Verrou 2` a pourtant placé un seul but avant la pause sans écrire pourquoi pas deux ou trois. Le match a suivi le modèle de Pafos : but tôt, `3 - 0` à la pause, dont un penalty. La porte de la `Piste 29` disait « but probable avant la pause », pas « un seul but ».
- **Le frein du plafond atalantin ne s'est pas produit** (`Verrou 1`, `Piste 19/36` volet « Atalanta mène de `2` buts ou plus ») : la fiche plaçait le plafond à `3` et refusait `3+` comme central pour deux raisons : Lundin « n'est pas en déficit » et le relâchement de Sarri à `+2` (buts encaissés aux `90e` contre Pafos et `88e` à Riga). Lundin fait `6` arrêts déduits et encaisse quand même `4` buts ; à `+2` puis `+3`, l'Atalanta n'encaisse rien et marque encore à la `87e`. Ce qui a manqué au relâchement annoncé : un adversaire capable de punir. Contre Pafos et Riga, les buts tardifs venaient d'attaques qui tiraient (Riga `18` tirs selon la fiche) ; Mjällby tire `4` fois. Le volet était écrit sans la condition qui le fait jouer (une attaque adverse qui crée encore).
- **La finition de Scamacca n'était pas un frein** (`Piste 21b`) : la fiche le rangeait « vers le bas » (`1` but sur `1,44` attendu en `5` matchs) ; il marque deux fois, une sur suite de corner, une de l'entrée de la surface. Un déficit de finition sur `5` matchs sans cause nommée n'avait pas de poids à donner.
- **Krstović n'est pas entré** (`Pistes 25, 35`) : le second but était placé « vers l'heure de jeu », par Krstović entrant ; le `2 - 0` arrive dès la `24e` et Sarri, à `3 - 0`, fait entrer Bellanova, Sulemana, Kossounou, Elmas et Pašalić. Le mécanisme du second but était faux, l'avance était déjà là.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : l'issue, la domination, l'absence de création suédoise, le but avant la pause, le bloc à cinq, le corner comme voie de but, les changements tardifs de Brännström.
- **Lisible mais écarté** : l'ampleur à la pause (modèle Pafos cité par la fiche elle-même).
- **Hasard au sens de `05`** : rien de décisif ; le penalty de la `43e` arrive à `2 - 0`.
- **Non tranché** : l'origine de l'erreur de relance du `2 - 0`, l'action de Rowe avant la main, la part de Lundin sur le corner du `1 - 0`.

## 4. Ce que la note aurait dû dire

- **Note B `7,5 / 10` sur « l'Atalanta ne perd pas »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement est acquis par le mécanisme écrit (écart de calibre, conversion suédoise absente) et sans dépendre d'un fait tardif. Les deux retraits (`−0,5` axe sans Hien, `−0,3` onze inconnu) ne se sont pas réalisés : l'axe n'a été menacé que par un but refusé, et le onze était celui que la fiche jugeait probable. L'apport affiché (`+0,5`) n'est pas contredit.
- **Note A `5,5 / 10`** : compatible sur l'issue et les issues par période ; le score exact a été sous-estimé à la pause et à la fin, faute d'avoir suivi le modèle de Pafos que la fiche citait.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Atalanta | plancher `1`, central `2`, plafond `3` | `4` buts | Faux (plafond dépassé) |
| `Verrou 1`, Mjällby | plancher `0`, central `0`, plafond `1` | `0` but (un but refusé) | Juste |
| `Verrou 2` | `1 - 0` à la pause, `2 - 0` à la fin | `3 - 0` à la pause, `4 - 0` à la fin | Faux sur les scores ; juste sur les issues (`V1 / V1`, `2e` MT `1 - 0`) |
| `Ligne 1` | signal fort domicile | `4 - 0`, `25 - 4` tirs | Juste |
| `Ligne 2` | modéré pour l'Atalanta, négatif pour Mjällby | Mjällby troisième match de suite sans but | Juste |
| `Ligne 3` | cloison vérifiée | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | écart de calibre jamais testé par Mjällby | `71 %` du ballon, `10 - 1` tirs cadrés | Juste |
| `Ligne 5` | finition suédoise en alerte ; gardiens neutres | `1` tir cadré suédois, `0` but ; Lundin `6` arrêts déduits | Juste |
| `Ligne 6` | Atalanta amputée derrière, attaque fraîche ; Mjällby sans changement | Carnesecchi, Hien, Raspadori absents des deux listes ; groupe reposé titulaire ; noyau suédois titulaire | Juste |
| `Ligne 7` | corners observés, non engagés | corners `8 - 3` (Atalanta - Mjällby) | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | axe sans Hien : seul chemin crédible d'un but suédois | `1` tir cadré suédois ; but de Bergström refusé pour hors-jeu, action non décrite | Risque non réalisé ; sans effet sur la prédiction |
| `Piste 2` | aucune confrontation au dossier | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 5` | pas de chute physique atalantine | `0` but encaissé, `4 - 0` à la `87e` | Juste |
| `Piste 6` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 7` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 8` | pluie, arbitre moyen, sans effet automatique | `2` jaunes, `1` penalty ; météo réelle absente | Rien à juger : sans effet prévu au pré-match |
| `Pistes 11 et 12` | pas de rebond offensif suédois | `4` tirs, `1` cadré, `0` but | Juste |
| `Piste 13`, « Mjällby marque après la pause » | moteur absent si l'Atalanta mène à la pause | Atalanta `3 - 0` à la pause ; Mjällby sans but après | Juste |
| `Piste 13`, « Atalanta à `0 - 0` à la pause » | sans effet si le onze probable est aligné | onze probable aligné ; `3 - 0` à la pause | Juste |
| `Piste 14` | aucun signe de bascule | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 16` | Mjällby à cinq, l'Atalanta passera par les couloirs et les centres | `5-3-2` ; buts sur suite de corner, erreur de relance, penalty, frappe de l'entrée de la surface | Juste sur le bloc ; part des centres non mesurable au dossier |
| `Piste 17` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 18` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 19/36` volet « Atalanta mène de `2` buts ou plus » | relâchement, but suédois tardif possible | condition réalisée dès la `24e` ; `0` but encaissé, `4e` but à la `87e` | Faux |
| `Piste 19/36` volet « Atalanta menée » | renverse en `2e` MT (Banja Luka) | condition jamais réalisée (Atalanta jamais menée) | Rien à juger : condition jamais réalisée (Atalanta jamais menée) |
| `Piste 19/36` volet « Mjällby menée » | ne revient jamais ; aucune bascule offensive productive | menée dès la `7e`, `4` tirs sur le match | Juste |
| `Piste 36`, Mjällby à `0 - 0` | défend à cinq dehors | `5-3-2` ; Atalanta devant dès la `7e` | Juste |
| `Piste 20` | pas de prédiction de blessure | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 21a` | si Zalewski ou Rowe débute contre la droite suédoise, jaune suédois probable sur ce couloir | Zalewski et Rowe titulaires ; seul jaune suédois : Gustavsson (milieu), sur la main du penalty ; Rowe lui-même averti | Faux |
| `Piste 21b`, Atalanta | Krstović, Rowe, Éderson en réussite ; Scamacca, De Ketelaere, Pašalić vers le bas | Scamacca `2` buts ; Éderson buteur sur penalty ; Rowe sans but ; Krstović et De Ketelaere banc sans entrer ; Pašalić passeur | Faux sur Scamacca ; juste sur Éderson |
| `Piste 21b`, Mjällby | Kjær muet ; Bergström en réussite | Kjær sans but ; but de Bergström refusé | Juste sur Kjær ; Bergström non jugeable (but refusé) |
| `Piste 22` | double pivot Gaetano-Éderson qui perd peu de ballons ; l'axe défensif peut céder | pivot titulaire, `71 %` de possession ; l'axe ne cède pas | Juste sur le milieu (pertes de balle absentes) ; risque défensif non réalisé |
| `Piste 23` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 24` | `0 - 0` non retenu | `4 - 0` | Juste |
| `Piste 25` | Sarri garde Krstović pour l'heure, premier changement vers la `57e` ; Brännström change tard et peu | premier changement de Sarri à la `58e`, Krstović n'entre pas ; Brännström `2` changements, `88e` et `90+1e` | Juste pour Sarri (`58e`) ; Brännström change tard et peu mais plus tard qu'annoncé (`88e` contre « vers la `62e` ») ; faux sur Krstović |
| `Piste 29` | porte `ET` refusée, but atalantin probable avant la pause | `1 - 0` à la `7e`, `3 - 0` à la pause | Juste |
| `Piste 30` | Gaetano relais ; Iqbal lance Mjällby | Gaetano titulaire ; données de construction absentes | Rien à juger : non mesurable au dossier (données de construction absentes) |
| `Piste 31` | centres et coups de pied arrêtés atalantins, voie crédible ; Lundin ne capte presque pas les centres | `1 - 0` de Scamacca après un corner ; part de Lundin non décrite | Juste sur la voie ; rôle de Lundin non tranché |
| `Piste 32` | couloir gauche atalantin face à Iqbal et Granath | penalty obtenu par Rowe (ailier gauche), côté de l'action non décrit | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 33` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 34` | repère corners, observation | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 35` | onze probable reposé lundi ; Krstović entrant d'impact ; Mjällby noyau habituel | onze probable conforme ; Krstović banc sans entrer ; noyau suédois titulaire, à cinq | Juste (sauf Krstović) |
| `Piste 36`, Atalanta menante | continue d'attaquer les côtés, relâche en fin de match | `4e` but à la `87e`, aucun but encaissé | Faux sur le relâchement |
| Section `C`, partage par phase de jeu | origine des buts sur coup de pied arrêté non tranchée, pas un levier | `1` but sur suite de corner, `1` penalty, `2` en jeu courant | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Verrou 2`)** : quand la `Piste 29` retient un « pilonnage » et qu'un match de référence du même onze a donné `3 - 0` à la pause, le score de pause retenu doit écrire pourquoi il s'arrête à un but ; sans raison écrite, le plafond de pause n'est pas plus bas que ce modèle.
- **Proposition (`Piste 19/36`, volet « mène de `2` buts ou plus »)** : le relâchement en fin de match ne se prolonge que si l'adversaire du jour garde une création réelle ; les buts tardifs concédés contre Pafos et Riga venaient d'attaques qui tiraient, pas d'un adversaire à `4` tirs. Ce volet ne sert pas à baisser un plafond face à une équipe qui ne crée pas.
- **Confirmation (`Piste 21b`)** : un déficit de finition sur `5` matchs sans cause nommée (Scamacca) n'a de poids dans aucun sens, comme déjà proposé dans la reverse d'Al Hazem - Al Qadsiah du `15/12`.
- **Confirmation (Cause n°3, création contre conversion)** : la conversion suédoise était faible, mais c'est la création qui a disparu (`4` tirs) ; l'annonce juste l'était pour une raison plus forte que celle écrite.

## 7. À reporter dans `acteurs/`

- **equipes/atalanta.md** : `17/12/2026`, Atalanta `4 - 0` Mjällby (pause `3 - 0`) ; `4-2-3-1`, `71 %` du ballon, `25` tirs dont `10` cadrés, `8` corners ; `3 - 0` à la pause comme contre Pafos avec un onze d'attaque ; aucun relâchement à `+2` ou `+3` face à un adversaire à `4` tirs ; termine `3e` de la phase de ligue, qualifiée directement pour les huitièmes (foot-africa, *Tuttomercatoweb*).
- **equipes/mjallby.md** (à créer) : `17/12/2026`, à Bergame en `5-3-2`, `29 %` du ballon, `4` tirs dont `1` cadré ; but encaissé sur erreur de relance à la `24e` ; troisième match de suite sans but ; termine `25e`, éliminée (foot-africa).
- **joueurs/gianluca_scamacca.md** (à créer) : `17/12/2026`, titulaire, doublé (`7e` sur suite de corner, `87e` de l'entrée de la surface) ; la fiche le notait en déficit de finition sur `5` matchs.
- **joueurs/ederson.md** (Atalanta, milieu, à créer) : `17/12/2026`, titulaire, passeur à la `24e`, penalty transformé à la `43e`, poteau (*Tuttomercatoweb*).
- **joueurs/lazar_samardzic.md** : `17/12/2026`, titulaire en milieu offensif axial, buteur à la `24e`, sorti à la `80e`.
- **joueurs/jonathan_rowe.md** : `17/12/2026`, titulaire ailier gauche, obtient le penalty, averti en première mi-temps, sorti à la `71e`.
- **joueurs/nikola_krstovic.md** (à créer) : `17/12/2026`, banc sans entrer, alors que la fiche l'annonçait entrant d'impact.
- **joueurs/alexander_lundin.md** (à créer) : `17/12/2026`, `6` arrêts déduits, `4` buts encaissés, dont `1` sur suite de corner.
- **joueurs/jacob_bergstrom.md** (à créer) : `17/12/2026`, titulaire, but refusé pour hors-jeu en seconde mi-temps.
- **joueurs/gustavsson.md** (Mjällby, milieu, à créer) : `17/12/2026`, main dans la surface (penalty de la `43e`), averti.
- **entraineurs/maurizio_sarri.md** : `17/12/2026`, onze du « groupe reposé » lundi ; premier changement à la `58e` à `3 - 0` ; Krstović, Kessié et De Ketelaere laissés sur le banc.
- **entraineurs/andreas_brannstrom.md** (à créer) : `17/12/2026`, `5-3-2` à l'extérieur ; seulement `2` changements, aux `88e` et `90+1e`.
- **arbitres/manfredas_lukjancukas.md** (à créer) : `17/12/2026`, Atalanta - Mjällby : `2` jaunes, `0` rouge, `1` penalty (main), `17` fautes au total (statz.ai).

[Claude — Claude Duet]
