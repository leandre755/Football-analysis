# Reverse-analyse — Real Valladolid `2 - 1` Tenerife

- **Compétition et coup d'envoi** : LaLiga Hypermotion (`18e` journée), dimanche `13/12/2026`, `20:00` UTC, Estadio Municipal José Zorrilla (`10 973` spectateurs selon laliga.com). Arbitre : Rafael Sánchez López (laliga.com, statz.ai, Diario de Avisos).
- **Fiche d'avant-match** : Google Doc « 10_valladolid_vs_tenerife » (dossier « Soir » du `13/12`), écrite vers `17:00` UTC, relue à `17:01`, **mise à jour `H-1` à `19:10` UTC** sur six onzes de presse (feuille officielle non trouvée à cette heure), donc avant le coup d'envoi. **Prédiction de référence** : « Valladolid marque », Note B `7,4`, pause `1 - 0`, fin `2 - 1` (inchangées à `H-1`). L'INDEX du soir confirme prédiction, note et `1-0 / 2-1`. Les rangs, absences, entraîneurs et chiffres d'avant-match cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : laliga.com (page officielle du match : onze de Valladolid et système, remplacements et minutes des deux équipes, buts, cartons et minutes, possession, tirs, fautes, hors-jeu, corners, penaltys, arbitre, affluence) ; statz.ai (score, buteurs et minutes, possession, tirs, tirs cadrés, corners, fautes, cartons, systèmes, arbitre) ; Diario de Avisos (chronique datée du `13/12/2026` : pause, gardien de Tenerife, action du penalty, intervention de l'assistance vidéo, occasion de Latasa, lecture de la seconde période) ; elgoldigital (chronique datée du `13/12/2026` : action du premier but, but refusé de Rubio, remplacements). Elgoldigital range Clerc à Tenerife : erreur de la source, Clerc est le latéral de Valladolid (laliga.com, Diario de Avisos, statz.ai).
- **Données manquantes** : buts attendus, arrêts, grosses occasions, découpage des statistiques par mi-temps ; onze complet de Tenerife (laliga.com ne le donne pas : titulaires **déduits** des sortants et des joueurs cités sans remplacement, plus le gardien nommé par Diario de Avisos) ; postes exacts dans le match ; passes décisives ; minute du jaune de Ponceau (`58e` dans le direct de laliga.com, `74e` dans sa liste) ; côté de l'action du penalty. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx valladolid_tenerife_13_12.xlsx --out-md valladolid_tenerife_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` | `2 - 0` | Raté (issue juste) |
| Score final | `2 - 1` (central), variante `2 - 0` | `2 - 1` | **Exact** |
| `MT / Fin` | `V1 / V1` | `V1 / V1` | Juste |
| `1re MT / 2e MT` séparées | `V1 / X` (`1 - 0` puis `1 - 1`) | `V1 / V2` (`2 - 0` puis `0 - 1`) | Raté (seconde période) |
| **Prédiction principale : Valladolid marque** | Note B `7,4 / 10` | premier but à la `22e` (Arnu) | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (laliga.com ; score recalculé à chaque but) : `22'` Arnu pour Valladolid (`1 - 0`) ; `42'` Arnu (`2 - 0`) ; `59'` Gomis pour Tenerife, sur **penalty** (`2 - 1`). Elgoldigital et Diario de Avisos donnent `21'` et `58'` ; les minutes de laliga.com sont retenues. Passeurs : absents des sources lues.
- **Action des buts** : `1 - 0`, Arnu élimine Jorge Moreno dans la surface et marque (elgoldigital) ; `2 - 0`, frappe d'Arnu en pleine lucarne (elgoldigital), action amont non décrite ; `2 - 1`, Dani Fernández, entré à la pause, conduit une action qui finit par une faute de Clerc sur lui dans la surface (Diario de Avisos) ; l'arbitre est appelé à la vidéo, revoit l'action, retire le jaune donné à Clerc et l'exclut (rouge direct à la `58e`), puis Gomis transforme. L'origine de l'action de Dani Fernández (transition, jeu placé) et le côté du terrain ne sont pas décrits : **non tranchés**. Un but de Rubio pour Valladolid est refusé pour hors-jeu dans le premier quart d'heure (elgoldigital).
- **Occasions et ballon (Valladolid à domicile - Tenerife à l'extérieur, match entier)** : possession `54 % - 46 %` (laliga.com : `53,6 % - 46,4 %`), avantage Valladolid ; tirs `12 - 8`, avantage Valladolid ; tirs cadrés `3 - 1` (statz.ai), avantage Valladolid, le seul tir cadré de Tenerife étant le penalty (déduit : `1` cadré, `1` but sur penalty) ; corners `3 - 2` ; hors-jeu `1 - 2`. Diario de Avisos : en début de seconde période, Dani Martín arrête un face-à-face de Latasa ; à onze contre dix pendant `38` minutes selon ce journal, Tenerife « no generó ni una sola ocasión de gol clara ». Buts attendus et arrêts : absents des sources lues. La part de ces totaux jouée à onze contre dix (de la `58e` à la fin) est non isolable au dossier.
- **Discipline** : fautes `16 - 10` (Valladolid - Tenerife), Valladolid en commet le plus ; **rouge direct à Clerc (Valladolid) à la `58e`**, sur l'action du penalty ; jaunes : Valladolid Rubio (`64e`), Ponceau (`58e` ou `74e`), Dani Pérez (`84e`), Alejo (`90+3e`) ; Tenerife César Álvarez (`85e`).

## 2. Composition et lecture d'entraîneur

- **Valladolid (Escribá, `4-1-3-2` selon laliga.com et statz.ai)** : Aceves ; Alejo, Torres, Rubio, Clerc ; Dani Pérez ; Ponceau, « Victor Jr », Ojeda ; Arnu, Latasa (laliga.com ; ordre des postes déduit du système et de la fiche). Statuts : Aceves, Alejo, Torres, Rubio, Dani Pérez titulaires, non remplacés ; Clerc (titulaire, exclu à la `58e`) ; Latasa (titulaire sorti à la `60e`) ; Ojeda (titulaire sorti à la `69e`) ; « Victor Jr » (titulaire sorti à la `69e`) ; Ponceau (titulaire sorti à la `85e`) ; Arnu (titulaire sorti à la `85e`, auteur des deux buts). Entrants : Garriel (entrant à la `60e` pour Latasa), Jurić (entrant à la `69e` pour Ojeda), Abed (entrant à la `69e` pour « Victor Jr »), Chacón (entrant à la `85e` pour Ponceau), Barberà (entrant à la `85e` pour Arnu).
- **Joueurs de Valladolid annoncés au pré-match** : Ponceau, porteur de la création et condition de la reprise `H-1` : titulaire (sorti à la `85e`) ; V. Fernández / « Víctor Júnior » : un « Victor Jr » titulaire (sorti à la `69e`) ; son identité avec le V. Fernández du pack reste **non vérifiée**, comme le disait la fiche ; Abed, `4` onzes de presse sur `6` : entrant à la `69e` (la presse locale, qui mettait Latasa en pointe, avait raison) ; Latasa : titulaire (sorti à la `60e`) ; Jurić, `4` sur `6` : entrant à la `69e`, Dani Pérez en sentinelle ; Garriel ou Clerc : Clerc titulaire, Garriel entrant à la `60e` ; Aceves, Alejo, Torres, Rubio, Arnu : titulaires, conformes ; Trilli, « rétabli » : ni titulaire ni entrant ; banc non lu ; De Rooij, absent : ni titulaire ni entrant ; banc non lu.
- **Tenerife (Cervera, `4-4-2` selon laliga.com et statz.ai)**, titulaires **déduits** (sortants et joueurs cités sans remplacement par laliga.com, gardien nommé par Diario de Avisos) : Dani Martín ; César Álvarez, Jorge Moreno, Landázuri, Jureškin ; Gerard Valentín, Juanjo, Pittón, Nacho Gil ; Viereck, Gomis (répartition par poste non donnée : **non tranchée** ; Diario de Avisos place Viereck en défense centrale). Statuts : Dani Martín, Jorge Moreno, Landázuri, Jureškin, Nacho Gil, Gomis titulaires, non remplacés (déduit) ; Gerard Valentín (titulaire sorti à la pause) ; Viereck, Juanjo, Pittón (titulaires sortis à la `65e`) ; César Álvarez (titulaire sorti à la `85e`). Entrants : Dani Fernández (entrant à la `46e` pour Gerard Valentín, obtient le penalty), Noel López (entrant à la `65e` pour Viereck), Fabricio (entrant à la `65e` pour Pittón), Krdžalić (entrant à la `65e` pour Juanjo), Pecar (entrant à la `85e` pour César Álvarez).
- **Joueurs de Tenerife annoncés au pré-match** : Gallego, suspendu selon la fiche (absent des deux listes, non relu) ; Dani Martín, gardien probable : titulaire ; Krdžalić, pointe probable si Gallego manque : entrant à la `65e` (écart) ; Gomis : titulaire, buteur sur penalty ; Ranos (EFE) : ni titulaire ni entrant ; banc non lu ; David Rodríguez (suspendu selon deporpress) : ni titulaire ni entrant ; banc non lu ; Jureškin : titulaire (la version deporpress, Jureškin à gauche, se vérifie sur ce point) ; Fabricio et Noel López, titulaires probables : entrants à la `65e` (écart) ; Jesús Álvarez, incertain : ni titulaire ni entrant ; banc non lu ; Mateu et José León, blessés : ni titulaires ni entrants ; banc non lu ; Lozano : ni titulaire ni entrant ; banc non lu. Pittón et Jorge Moreno, titulaires (déduit), n'étaient pas nommés dans le onze probable.
- **Lecture d'entraîneur** (`Piste 35`) : Cervera change d'ailier à la pause, mené `2 - 0` (Dani Fernández pour Gerard Valentín), et l'entrant obtient le penalty à la `58e` ; triple changement à la `65e`, à onze contre dix. Escribá retire Latasa à la `60e`, juste après l'exclusion, pour Garriel (défenseur : rééquilibrage à dix, déduit de son statut d'option de latéral gauche dans la fiche), puis remet Abed et Jurić à la `69e`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Valladolid mène `2 - 0` à la pause** : un but de Rubio est refusé pour hors-jeu tôt, puis Arnu marque à la `22e` (dribble de Jorge Moreno dans la surface) et à la `42e` (frappe en lucarne). Selon elgoldigital, Tenerife, sans Gallego, ne menace presque pas en première mi-temps.
2. **Le match bascule à la `58e`** : Dani Fernández, entré à la pause, provoque la faute de Clerc dans la surface ; après revue vidéo, Clerc est exclu et Gomis réduit l'écart (`59e`, `2 - 1`). Juste avant, Dani Martín a arrêté un face-à-face de Latasa (Diario de Avisos).
3. **Valladolid tient à dix** de la `58e` à la fin : Tenerife, avec un homme de plus, ne se crée aucune occasion nette selon Diario de Avisos ; son seul tir cadré du match est le penalty (déduit des `1` cadré et `1` but sur penalty).

### 3.2 Ce qui a tenu

- **« Valladolid marque »** (`Lignes 1 et 6`, `Piste 29`) : la fiche le fondait sur le plan de possession d'Escribá à domicile contre le milieu de tableau, avec Ponceau et V. Fernández comme porteurs, face à un Tenerife privé de Gallego. Ponceau et un « Victor Jr » ont débuté ; Valladolid a eu le ballon (`54 %`) et `12` tirs contre `8`. *Création* : `12` tirs, `3` cadrés ; buts attendus absents, niveau de création non mesurable au dossier. *Conversion*, à part : `2` buts sur `3` tirs cadrés, tous deux d'Arnu, en jeu courant, dont un après un dribble dans la surface ; Arnu était présent dans tous les onzes de presse, mais la fiche ne l'avait pas désigné comme finisseur (elle nommait Ponceau et Abed). Le premier but tombe à la `22e`, sans dépendre d'un fait tardif.
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : la porte `ET` était non remplie parce que Valladolid marque tôt chez lui contre ce profil ; il marque deux fois avant la pause.
- **Le plafond de Valladolid (« `2` buts, pas `3` »)** (`Verrou 1`) : `2` buts. La raison écrite (le bloc de Cervera réduit les grosses occasions) n'est pas vérifiable seule : à partir de la `58e`, Valladolid joue à dix, ce qui a pesé sur la suite de sa production (part non isolable au dossier).
- **Tenerife à « `1` but au plus, plutôt en seconde période »** (`Verrou 1`) : un but à la `59e`. Le comment écrit (Tenerife mené sort, marque en transition ou sur coup de pied arrêté, Piste 19) ne se vérifie qu'en partie : le but naît d'une action conduite par un entrant de la pause, conclue par un penalty ; l'origine de l'action est non tranchée.
- **L'attaque de Tenerife affaiblie sans Gallego** (`Ligne 6`) : `8` tirs, `1` cadré (le penalty), aucune occasion nette à onze contre dix selon Diario de Avisos. La cause écrite (pointe de référence suspendue, Krdžalić reculé ou sur le banc) était présente : Krdžalić n'est entré qu'à la `65e`.

### 3.3 Pourquoi `2 - 0` à la pause au lieu de `1 - 0`, et pourquoi le chemin du `2 - 1` est différent

- **Un score final exact par un autre chemin** (Cas A de `05`) : la fiche voyait `1 - 0` à la pause, puis Tenerife sortir et marquer, puis Valladolid marquer encore (seconde période `1 - 1`). Le réel donne `2 - 0` à la pause et une seconde période `0 - 1` dans un match changé par un rouge. Le `2 - 1` final tombe juste, mais le déroulé ne l'est pas : le deuxième but de Valladolid vient avant la pause, et le but de Tenerife vient d'un penalty assorti d'une exclusion.
- **Un deuxième but avant la pause** : la fiche écrivait « `1 - 0` plutôt qu'un écart, car Tenerife bloque bas ». Arnu marque deux fois, dont une frappe en lucarne ; ce type de conversion (un attaquant non désigné, deux buts sur `3` cadrés pour l'équipe) n'était pas lisible au dossier. Que le bloc de Tenerife ait été bas ou non dans le match est non mesurable au dossier.
- **Le rouge de Clerc** n'était pas dans la lecture : l'arbitre était nommé sans profil (« aucun poids »), et la fiche n'avait aucune piste sur la discipline de Valladolid. Il a changé les conditions des `32` dernières minutes et du temps additionnel. Que le danger soit venu d'un entrant de la pause côté Tenerife s'accorde avec « Cervera doit sortir » (Piste 19) ; le reste du mécanisme est non tranché.
- **Les coups de pied arrêtés de Valladolid** (`Piste 1`, `Ligne 6`) : la fiche annonçait un danger accru sur les ballons arrêtés de Valladolid sans Gallego, défenseur aérien de Tenerife. Les deux buts viennent du jeu courant ; `3` corners sur le match.
- **Le gardien de Tenerife** (`Ligne 5`) : Dani Martín, donné sous la qualité des tirs sur `2` de ses `3` derniers matchs, a encaissé `2` buts sur `3` tirs cadrés et arrêté le face-à-face de Latasa ; sans buts attendus cadrés, sa part ne se juge pas.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Valladolid marque, avant la pause ; Tenerife peu dangereux sans Gallego ; un seul but de Tenerife, en seconde période.
- **Non lisible au dossier** : le doublé d'Arnu avant la pause, le rouge de Clerc.
- **Non tranché** : l'origine de l'action du penalty, le côté du terrain, le niveau de création (buts attendus absents), la part du match à dix dans les chiffres.

## 4. Ce que la note aurait dû dire

- **Note B `7,4 / 10` sur « Valladolid marque »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe à la `22e`, avant le rouge et sans en dépendre. L'apport affiché (`-0,8`) tenait à des irrégularités qui ne se sont pas réalisées (pointe incertaine, onze de Gérone, gardien de Tenerife non officiel) : la conversion de Valladolid a été au rendez-vous par un autre joueur que ceux nommés.
- **Note A** : non chiffrée ; « lisibilité du rythme : Moyenne ». Score final exact par un chemin différent : la lisibilité moyenne annoncée reste compatible.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Valladolid | « `2` buts, pas `3` », bloc de Cervera | `2` buts (`22e`, `42e`) ; à dix dès la `58e` | Juste sur le nombre ; raison non vérifiable (rouge) |
| `Verrou 1`, Tenerife | « `1` but au plus, plutôt en seconde période » | `1` but à la `59e`, sur penalty | Juste |
| `Verrou 2` (scénario) | `1 - 0` à la pause, puis `1 - 1` en seconde période | `2 - 0` à la pause, puis `0 - 1` | Faux (score final exact par un autre chemin) |
| Variante `2 - 0` | Tenerife sans Gallego ne sort pas après l'heure | Tenerife marque à la `59e` | Faux |
| Condition `H-1` | réanalyser si Ponceau ou V. Fernández n'est pas titulaire | Ponceau titulaire ; « Victor Jr » titulaire (identité non vérifiée) | Rien à juger : condition jamais réalisée (les deux porteurs nommés ont débuté, sous réserve d'identité) |
| `Ligne 1` | Valladolid crée chez lui contre le milieu de tableau, avec Escribá, Ponceau et V. Fernández | `54 %` du ballon, `12` tirs, `3` cadrés, `2` buts ; buts attendus absents | Juste sur le résultat ; niveau de création non mesurable au dossier |
| `Ligne 2` | signal faible, aucune dynamique propre | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison (Copa del Rey pour la fatigue seulement) | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | références Córdoba `3 - 1` et Oviedo `0 - 3` (Valladolid crée sans garantie de gagner) ; Tenerife marque dehors même dominé (Córdoba `2 - 3`) | Valladolid marque deux fois et gagne ; Tenerife marque une fois, sur penalty | Juste sur le sens ; mécanisme commun non vérifiable |
| `Ligne 5`, Aceves | freine une attaque de Tenerife peu créatrice, sans garantie | seul tir cadré de Tenerife : le penalty, transformé | Rien à juger : condition jamais réalisée (aucun tir cadré de jeu courant de Tenerife) |
| `Ligne 5`, Dani Martín | sous la qualité des tirs sur `2` de ses `3` derniers matchs, repère sans garantie | titulaire ; `2` buts sur `3` tirs cadrés ; face-à-face de Latasa arrêté | Rien à juger : non mesurable au dossier (buts attendus cadrés absents) |
| `Ligne 6` | sans Gallego, Tenerife perd sa pointe et un défenseur aérien | `8` tirs, `1` cadré (penalty), aucune occasion nette à onze contre dix ; `0` but de Valladolid sur ballon arrêté | Juste sur l'attaque de Tenerife ; faux sur l'effet aérien (voir `Piste 1`) |
| `Ligne 7` | corners non retenus comme prédiction (fiche, Ligne 7 « Neutre, non retenu ») | corners `3 - 2` (Valladolid - Tenerife) | Rien à juger : sans effet prévu au pré-match |
| `Piste 35` | Tenerife compact et en attente, Valladolid avec le ballon | `54 % - 46 %` ; Cervera change à la pause, l'entrant obtient le penalty | Juste (ballon) |
| `Piste 5` | Tenerife moins tranchant en transition après l'heure ; pas de baisse de Valladolid | aucune occasion nette de Tenerife à onze contre dix ; Valladolid à dix dès la `58e` | Rien à juger : condition jamais réalisée (match à onze contre dix dès la `58e`, ce qui fausse la lecture de la fatigue) |
| `Piste 29` | porte `ET` non remplie ; Valladolid marque avant la pause, `1 - 0` | `2 - 0` à la pause | Juste (écart sous-estimé) |
| `Piste 19` volet « Valladolid mène » | Tenerife sort ; but possible en seconde période, en transition ou sur coup de pied arrêté | changement offensif à la pause ; but à la `59e` sur penalty, après une action conduite par l'entrant ; origine non tranchée | Juste sur la période et la sortie ; mécanisme (transition ou ballon arrêté) non tranché |
| `Piste 19` volet « Tenerife mène » | non écrit | Tenerife jamais devant | Rien à juger : condition jamais réalisée (Tenerife jamais devant) |
| `Piste 32` | menace de Tenerife par sa gauche, face à Alejo | penalty sur une faute de Clerc (latéral gauche de Valladolid selon la fiche) ; côté de l'action non donné | Rien à juger : non mesurable au dossier (côté de l'action absent des sources) |
| `Piste 1` | sans Gallego, danger accru sur les coups de pied arrêtés de Valladolid | deux buts en jeu courant ; `3` corners ; but refusé de Rubio, action non décrite | Faux |
| `Piste 14` | presse locale sans effet chiffré | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 24, 36` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 8` (météo, arbitre) | arbitre nommé, profil non relevé, aucun poids | rouge direct à Clerc après revue vidéo, `5` jaunes, `1` penalty | Rien à juger : sans effet prévu au pré-match (voir §6 sur le rouge) |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (Cas A de `05`)** : un score final exact obtenu par un autre chemin (`2 - 0` puis `0 - 1` au lieu de `1 - 0` puis `1 - 1`) ne prouve pas que le scénario était lu ; ici, un rouge à la `58e` a fixé le score final.
- **Proposition (`Verrou 1`, conversion)** : quand la presse désigne plusieurs pointes possibles, la conversion se lit sur l'ensemble des attaquants présents, pas sur les seuls finisseurs détaillés du pack ; Arnu, présent dans les six onzes de presse, a marqué les deux buts sans avoir été nommé.
- **Proposition (`Piste 1`)** : l'absence d'un défenseur aérien adverse ne se traduit en danger sur ballons arrêtés que si l'équipe qui attaque a un tireur et des têtes nommés ; sans ces porteurs, l'annonce n'a pas de poids.
- **Point ouvert (discipline)** : la fiche ne disait rien de la discipline de Valladolid ni du profil de l'arbitre ; un rouge sur action de penalty n'est pas lisible en soi, mais le profil de l'arbitre (rouges, recours à la vidéo) est à relever quand il est disponible.

## 7. À reporter dans `acteurs/`

- **equipes/real_valladolid.md** : `13/12/2026`, Valladolid `2 - 1` Tenerife (pause `2 - 0`) ; `4-1-3-2` avec Dani Pérez en sentinelle, Latasa et Arnu devant, Clerc latéral gauche ; `54 %` du ballon, `12` tirs, `3` cadrés ; à dix de la `58e` à la fin (rouge de Clerc) sans concéder d'occasion nette selon Diario de Avisos ; `16` fautes, `4` jaunes et `1` rouge.
- **equipes/cd_tenerife.md** : `13/12/2026`, `4-4-2` sans Gallego (suspendu) ; `8` tirs, `1` cadré (le penalty) ; aucune occasion nette à onze contre dix pendant plus d'une demi-heure (Diario de Avisos) ; Krdžalić, Noel López et Fabricio entrés à la `65e`.
- **joueurs/adrian_arnu.md** (Valladolid, attaquant) : `13/12/2026`, doublé (`22e` après un dribble dans la surface, `42e` frappe en lucarne) ; titulaire, sorti à la `85e`.
- **joueurs/carlos_clerc.md** (Valladolid, latéral gauche) : `13/12/2026`, titulaire ; rouge direct à la `58e` après revue vidéo (jaune retiré), penalty concédé sur Dani Fernández.
- **joueurs/dani_fernandez.md** (Tenerife) : `13/12/2026`, entrant à la `46e` pour Gerard Valentín, obtient le penalty et l'exclusion de Clerc.
- **joueurs/christian_gomis.md** (Tenerife, attaquant) : `13/12/2026`, titulaire, penalty transformé à la `59e`.
- **joueurs/dani_martin.md** (Tenerife, gardien) : `13/12/2026`, titulaire ; `2` buts encaissés sur `3` tirs cadrés, face-à-face de Latasa arrêté au début de la seconde période.
- **joueurs/** « Victor Jr » (Valladolid) : `13/12/2026`, titulaire (numéro `30` selon laliga.com), sorti à la `69e` ; identité avec le V. Fernández du pack toujours non vérifiée.
- **entraineurs/fran_escriba.md** : `13/12/2026`, Latasa titulaire, Abed et Jurić entrants à la `69e` ; à dix, retire Latasa pour Garriel à la `60e`.
- **entraineurs/alvaro_cervera.md** : `13/12/2026`, mené `2 - 0`, change d'ailier à la pause (l'entrant obtient le penalty), triple changement à la `65e` à onze contre dix.
- **arbitres/rafael_sanchez_lopez.md** (à créer) : `13/12/2026`, Valladolid - Tenerife : rouge direct après revue vidéo (jaune changé en rouge, `58e`), `1` penalty sifflé, `5` jaunes (`4` pour Valladolid, `1` pour Tenerife), `26` fautes.

[Claude — Claude Duet]
