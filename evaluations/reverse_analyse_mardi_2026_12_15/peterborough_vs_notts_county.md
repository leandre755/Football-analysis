# Reverse-analyse — Peterborough United `1 - 4` Notts County

- **Compétition et coup d'envoi** : League One (match en retard de la `9e` journée selon la fiche d'avant-match), mardi `15/12/2026`, `19:45` UTC, Weston Homes Stadium (London Road), `7 005` spectateurs dont `1 354` supporters de Notts (ESPN, Nacionale). Arbitre : Alex Chilowicz (statz.ai), comme annoncé par la fiche.
- **Fiche d'avant-match** : Google Doc `13_peterborough_vs_notts_county` (dossier Drive « 2026-12-15 »), écrite selon son texte le `14/12` vers `23:50` UTC, relue le `14/12` à `23:58` UTC, onzes **probables**. La copie Drive date du `15/12` à `18:09` UTC, avant le coup d'envoi. **Aucune reprise `H-1` trouvée** dans le dossier. Verdict de la fiche : **« Aucune prédiction causale suffisamment lisible »** (Note B `5,7 / 10` pour « Notts County ne perd pas », non engagée) ; scénario et scores **indicatifs**. Les rangs, entraîneurs, chiffres antérieurs et joueurs annoncés viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : ESPN (page du match datée du `15/12/2026` : score, buteurs et minutes, remplacements, onzes, systèmes, possession, tirs, tirs cadrés, corners, fautes, arrêts, hors-jeu), Nacionale (compte rendu publié le `16/12/2026` : action de chaque but, citation de Sky Sports « desperately poor on the night »), statz.ai (date, score, buteurs, arbitre, cartons par équipe, statistiques recoupées, systèmes). Une page Sky Sports trouvée montrait un **ancien** Peterborough `4 - 3` Notts County : **écartée**. Les comptes rendus du club de Notts, de PA (london-now) et de TNT n'ont pas pu être lus.
- **Données manquantes** : buts attendus ; grosses occasions ; noms et minutes des `3` cartons jaunes (`1 - 2`, Peterborough - Notts, statz.ai) ; **bancs non lus** (aucune source lue ne donne la liste des remplaçants non entrés) ; postes des joueurs (ESPN n'en donne pas) ; motif des sorties de Khela (`34e`) et de Dornelly (pause) ; minute exacte d'entrée de Woods (`45e` ou `61e`, ESPN affiche les deux) et de Kouhyar (`72e` ou `84e`) ; découpage par mi-temps des statistiques. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx peterborough_notts_15_12.xlsx --out-md peterborough_notts_15_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit (indicatif) | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` (repère « fragile ») | `0 - 2` (Notts devant, déduit des minutes des buts ; Nacionale écrit « `2 - 0` à la pause » pour Notts) | Raté |
| Score final | `1 - 1` (central), variante `1 - 0` | `1 - 4` | Raté (hors de toutes les variantes) |
| `MT / Fin` | `X / X` | `V2 / V2` | Raté |
| `1re MT / 2e MT` séparées | `X / X` (`0 - 0` puis `1 - 1`) | `V2 / V2` (`0 - 2` puis `1 - 2`) | Raté |
| **Prédiction principale** | **aucune** (« Notts ne perd pas » à `5,7 / 10`, non engagée ; « moins de `3` buts » à `5,5`, écartée) | victoire de Notts, `5` buts | **SANS PRÉDICTION** (le premier candidat aurait passé, le second aurait échoué) |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (ESPN, statz.ai ; action selon Nacionale) : `26'` Conor Grant pour Notts, lancé par une passe de Rory Finneran (`0 - 1`) ; `37'` Lucas Ness pour Notts, défenseur central, qui pousse au fond un centre de Luka Smyth (`0 - 2`) ; `61'` Ben Woods pour Peterborough, entrant, frappe en angle fermé (`1 - 2`) ; `67'` Grant à nouveau pour Notts (`1 - 3`), action non décrite ; `84'` Maz Kouhyar pour Notts, entrant, frappe enroulée de l'extérieur de la surface, son premier but pour le club (`1 - 4`). Aucune source lue n'indique de penalty ; l'origine du `67'` reste non tranchée.
- **Occasions et ballon (Peterborough à domicile - Notts à l'extérieur, match entier, ESPN et statz.ai)** : possession `46 % - 54 %`, avantage Notts ; tirs `5 - 16`, avantage Notts ; tirs cadrés `3 - 7`, avantage Notts ; arrêts `3 - 2` (Bass `3`, Belshaw `2`, ce qui recoupe `7` cadrés de Notts moins `4` buts et `3` de Peterborough moins `1` but) ; corners `3 - 6`, avantage Notts ; hors-jeu `2 - 1`. Buts attendus : absents des sources lues. Part de ces totaux après le `0 - 1` de la `26e` : non isolable au dossier.
- **Discipline** : fautes `10 - 10` ; cartons jaunes `1 - 2` (Peterborough - Notts, statz.ai, noms et minutes absents) ; `0` rouge relevé.

## 2. Composition et lecture d'entraîneur

- **Peterborough (Robbie Savage, `4-2-3-1` selon ESPN et statz.ai)**, titulaires selon ESPN : Bass (gardien), Dornelly (titulaire sorti à la pause), Mendonça, Feeney, Jones, Khela (titulaire sorti à la `34e`), Ashfield, Shofowoke, Conn-Clarke (titulaire sorti à la `45e` ou à la `61e`), Edwards (titulaire sorti à la pause), Leonard. Postes non donnés par la source. Entrants : Weir (entrant à la `34e` pour Khela), Frith (entrant à la `45e` pour Edwards), Masara (entrant à la `45e` pour Dornelly), Woods (entrant à la `45e` ou à la `61e` pour Conn-Clarke, buteur à la `61e`).
- **Joueurs de Peterborough annoncés au pré-match** (onze possible Sports Mole repris par la fiche : Bass ; Dornelly, Okagbue, Mendonça, Feeney ; Martin Jones, Khela ; Shofowoke, Ashfield, Williams ; Leonard) :
  - Bass, Mendonça, Feeney, Jones, Ashfield, Shofowoke, Leonard : titulaires, conformes (postes non confirmés). Leonard, seul finisseur en réussite selon la fiche : titulaire, ne marque pas.
  - Dornelly, incertain (aine) : titulaire, sorti à la pause (motif non donné).
  - Khela : titulaire, sorti à la `34e` (motif non donné).
  - **Okagbue**, défenseur central annoncé : ni titulaire ni entrant ; banc non lu. **Écart**.
  - **Ethan Williams**, milieu offensif annoncé : ni titulaire ni entrant ; banc non lu. **Écart**.
  - Hughes, annoncé absent : ni titulaire ni entrant ; banc non lu. Conforme à l'annonce.
  - Johnston, incertain : ni titulaire ni entrant ; banc non lu.
  - Mills, au statut inconnu : ni titulaire ni entrant ; banc non lu.
  - **Owura Edwards**, que la fiche disait « plus titulaire » : **titulaire**, sorti à la pause. **Écart**.
  - **Conn-Clarke**, non cité : titulaire. **Écart**.
- **Notts County (Martin Paterson, `3-4-2-1` selon ESPN, `3-4-1-2` selon statz.ai)**, titulaires selon ESPN : Belshaw (gardien), Gibbons, Bedeau, Ness (buteur), Tsaroulla (titulaire sorti à la `72e` ou à la `84e`), Finneran (titulaire sorti à la `68e`, passeur du premier but), Robertson (titulaire sorti à la `77e`), Samuels-Smith, Sanders (titulaire sorti à la `76e`), Grant (`2` buts), Smyth (titulaire sorti à la `76e`, passeur du deuxième but). Entrants : Mustapha (entrant à la `68e` pour Finneran), Kouhyar (entrant à la `72e` ou à la `84e` pour Tsaroulla, buteur à la `84e`), Campbell (entrant à la `76e` pour Sanders), Ndlovu (entrant à la `76e` pour Smyth), Evans (entrant à la `77e` pour Robertson).
- **Joueurs de Notts annoncés au pré-match** (onze possible : Belshaw ; Gibbons, Bedeau, Ness ; Tsaroulla, Finneran, Robertson, Samuels-Smith ; Mustapha, Smyth ; Kanu) :
  - Belshaw, Gibbons, Bedeau, Ness, Tsaroulla, Finneran, Robertson, Samuels-Smith, Smyth : titulaires, conformes. Gibbons tient bien la place de McDonald, comme annoncé.
  - **Kanu**, retour de suspension annoncé en pointe : ni titulaire ni entrant ; banc non lu. **Écart**.
  - **Mustapha**, annoncé titulaire possible ou « arme du banc » : entrant à la `68e` pour Finneran.
  - **Conor Grant**, que la fiche donnait « probable remplaçant » en sous-finition (`-1,1`) : **titulaire et auteur de `2` buts**. **Écart majeur**.
  - **Sanders**, non cité : titulaire. **Écart**.
  - Roberts, annoncé absent : ni titulaire ni entrant ; banc non lu. Conforme à l'annonce.
  - McDonald : ni titulaire ni entrant ; banc non lu.
- **Lecture d'entraîneur** (`Piste 35`) : défense à trois de Notts et `4-2-3-1` de Peterborough justes ; deux écarts par onze, dont, chez Notts, l'attaque entière (Grant et Sanders au lieu de Kanu et Mustapha). Aucune des conditions `H-1` écrites par la fiche ne s'est réalisée (Hughes absent ; Dornelly titulaire, donc pas « Johnston et Dornelly absents tous les deux » ; Mustapha et Kanu non alignés ensemble ; Roberts absent) : une reprise `H-1` n'aurait pas été déclenchée par ces conditions. Le premier changement de Paterson, annoncé « vers la `59e` », arrive à la `68e`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Notts mène `2 - 0` à la pause** : Grant lancé par Finneran (`26e`), puis Ness, défenseur central, sur un centre de Smyth (`37e`). Entre les deux, Khela sort à la `34e`.
2. **Savage change trois joueurs entre la `34e` et la pause** (Weir, Frith, Masara), et un quatrième (Woods) à la pause ou à la `61e`. Woods réduit le score à la `61e` (`1 - 2`).
3. **Notts reprend deux buts d'avance six minutes plus tard** (Grant, `67e`) puis marque un quatrième par un entrant, Kouhyar (`84e`).
4. **Sur le match entier**, Notts tire `16` fois contre `5` et cadre `7` tirs contre `3`, avec `54 %` du ballon. Sky Sports, cité par Nacionale, juge Peterborough « desperately poor on the night ».

### 3.2 Ce qui a tenu

- **Le sens de « Notts ne perd pas »** (candidat non engagé à `5,7`) : Notts gagne. La fiche fondait ce candidat sur la défense en forme de Notts et la finition faible de Peterborough. *Côté défense de Notts* : `3` tirs cadrés concédés, `1` but, avec les porteurs annoncés (Belshaw, Bedeau, Ness, Robertson, Gibbons). *Côté conversion de Peterborough* : `1` but sur `5` tirs, par un entrant, Leonard muet. Ces deux moitiés du raisonnement ont tenu ; la troisième (Notts crée peu et « peut ne pas marquer du tout ») est fausse (voir 3.3).
- **Peterborough à un but au plus** (`Verrou 1`, Peterborough `1` ; `Piste 12`, « pas de rebond attendu au-delà d'`1` but ») : juste. Mais le but vient d'un entrant (Woods) dans le jeu, pas de Leonard ni d'un penalty, la voie que la fiche jugeait la plus probable.
- **Notts marque après l'heure quand le score est serré** (`Piste 19/36`, volet « Peterborough pousse », annonce conditionnée à un score nul ou d'un but après la `60e`) : la condition se réalise de la `61e` à la `67e` (`1 - 2`) ; Notts marque à la `67e` puis à la `84e` par un entrant. Le mécanisme écrit (Peterborough qui s'expose en poussant) n'est pas mesurable au dossier : les tirs par période sont absents.

### 3.3 Pourquoi `0 - 2` à la pause et `1 - 4`, au lieu d'un match pauvre en buts

- **La création de Notts à l'extérieur a été sous-estimée** (`Ligne 1`, `Ligne 6`, cause à `-0,3` de la Note B) : la fiche écrivait que Notts, « sans son créateur Roberts, crée `0,81` but attendu par match dehors et peut ne pas marquer du tout ». Notts tire `16` fois et marque `4` fois, sans Roberts ni Kanu. Les buts viennent d'une passe en profondeur de Finneran, d'un centre de Smyth (deux joueurs présents dans la lecture), et de deux joueurs que la fiche ne mettait pas au centre : Grant, annoncé remplaçant et en sous-finition, et Kouhyar, entrant, jamais cité. *Création* : `16` tirs, `7` cadrés. *Conversion*, à part : `4` buts sur `7` tirs cadrés, dont deux par Grant et une frappe enroulée de loin ; ce taux, contre un Bass qui fait `3` arrêts, est au-dessus de ce que la fiche donnait à Notts, sans que le dossier dise si c'est durable (une seule rencontre, buts attendus absents).
- **Le `0 - 0` à la pause tombe sur la réserve que la fiche avait écrite** (`Piste 29`) : la porte `ET` n'était remplie « qu'en partie », parce que Peterborough « a encaissé avant la pause dans `6` de ses `9` réceptions », et la fiche ajoutait : « si Notts marque avant la pause, c'est par cette entame fébrile ». C'est ce qui s'est produit (deux buts à la `26e` et à la `37e`). La faiblesse était lue ; le repère `0 - 0` a été gardé quand même.
- **« Peterborough a le ballon »** (scénario indicatif, section `C`, `Piste 16`) : faux (`46 %`), et Peterborough ne tire que `5` fois. Le scénario d'un siège de Peterborough contre un bloc à cinq ne s'est pas joué ; la part de l'état du score (Notts devant dès la `26e`) dans ce volume est non isolable au dossier.
- **« Le bloc recule »** (`Piste 19/36`, volet « Notts mène ») : Notts, devant `2 - 0` à la pause, marque encore deux fois en seconde période. La référence de la fiche (`2 : 2` en seconde période après avoir mené à la pause, `4` cas) ne s'est pas prolongée ; le pourquoi n'est pas tranché sans les tirs par période.
- **Le banc de Notts dehors** (fiche : « le banc de Notts n'a pas encore pesé à l'extérieur », `1` seul but d'entrant dehors) : Kouhyar, entrant, marque à la `84e`. Une série sans moteur ne tient pas face à un entrant qui n'était pas dans les séries.
- **La défense de Peterborough sans Hughes** (`Piste 1`) : la fiche voyait la brèche (« risque sur les ballons aériens et les fins de match ») mais doutait que Notts puisse l'exploiter. Notts l'a exploitée par une passe en profondeur et un centre ; les postes réels de la défense de Peterborough (Mendonça, Feeney ; Okagbue ni titulaire ni entrant, banc non lu) ne sont pas donnés par la source.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la défense de Notts et la finition de Peterborough ; l'entame fragile de Peterborough, que la fiche écrivait comme réserve.
- **Mal lu** : la création de Notts à l'extérieur, réduite à une moyenne de saison et à l'absence de Roberts, sans lire ce que Grant et Sanders pouvaient apporter.
- **Non tranché** : le motif des sorties de Khela (`34e`) et de Dornelly (pause), et leur effet sur les deuxième et troisième buts ; l'action du `67e`.

## 4. Ce que la note aurait dû dire

- **Note B `5,7 / 10` (« Notts ne perd pas », non engagée)** : le non-engagement était défendable, la fiche ayant vu deux forces qui se neutralisent. Le résultat va dans le sens du candidat, mais par une cause que la fiche niait (Notts crée et marque beaucoup) : un seul match ne recalibre pas la note (`05` §1.5) ; ce qui est à revoir, c'est la cause à `-0,3`, pas le chiffre.
- **Candidat « moins de `3` buts » (`5,5`, écarté)** : il aurait échoué (`5` buts). Son écartement était juste.
- **Note A `3,5 / 10`** : juste. Le score final est sorti de toutes les variantes écrites.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` (valeur centrale) | Peterborough `1`, Notts `1` | `1 - 4` | Partiel (Peterborough `1` juste ; Notts `1` faux) |
| `Verrou 2` (scénario) | `0 - 0` à la pause, `1 - 1` en seconde période | `0 - 2` à la pause, `1 - 2` en seconde période | Faux |
| `Ligne 1` | signal faible pour Notts ; match pauvre en buts, Notts crée peu dehors | Notts gagne ; `5` buts ; Notts `16` tirs | Juste sur le sens, faux sur le volume |
| `Ligne 2` | forme défensive de Notts ; Peterborough ne marque presque que sur penalty | Notts concède `1` but ; Peterborough marque dans le jeu, par un entrant | Juste côté Notts ; partiel côté Peterborough (`1` but, mais dans le jeu) |
| `Ligne 3` | coupes pour la fatigue seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | neutre, écart de niveau faible | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 5` | gardiens, poids nul | Bass `3` arrêts, Belshaw `2` | Rien à juger : sans effet prévu au pré-match |
| `Ligne 6` | Hughes et Roberts absents, qui se compensent ; deux attaques diminuées | Hughes et Roberts absents ; Notts marque `4` buts sans Roberts ni Kanu | Faux côté Notts (attaque non diminuée dans les faits) |
| `Ligne 7` | corners non retenus | corners `3 - 6` (Peterborough - Notts) | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | défense de Peterborough recomposée sans Hughes ; brèche, mais Notts peu capable de l'exploiter | Notts marque `4` fois | Faux sur la capacité de Notts ; brèche juste (postes non donnés) |
| `Piste 5` | sans effet prévu, sauf latéraux de Peterborough | Dornelly sorti à la pause, motif non donné | Rien à juger : non mesurable au dossier (motif de la sortie absent) |
| `Piste 7` | effet des premiers matchs passé | — | Rien à juger : non activée au pré-match |
| `Piste 8` | arbitre moyen, sans effet | Chilowicz ; `20` fautes, `3` jaunes | Rien à juger : sans effet prévu au pré-match |
| `Piste 12` | pas de rebond de Peterborough au-delà d'`1` but | `1` but | Juste |
| `Piste 14` | pas de bascule dans la presse | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 16` | Notts défend à cinq, Peterborough passe par les centres et les frappes de loin | Peterborough `46 %` du ballon, `5` tirs | Faux |
| `Piste 19/36` volet « Notts mène » | le bloc recule en seconde période | mène `2 - 0` à la pause, marque encore `2` fois | Faux |
| `Piste 19/36` volet « Notts mené » | gagne parfois la seconde période | Notts jamais mené | Rien à juger : condition jamais réalisée (Notts mené) |
| `Piste 19/36` volet « Peterborough pousse » (si score nul ou d'un but après la `60e`) | Notts peut marquer en fin de match, entrant possible | condition réalisée de la `61e` à la `67e` ; Notts marque à la `67e` et à la `84e` (entrant Kouhyar) | Juste sur le fait ; mécanisme non mesurable au dossier |
| `Piste 20` | Dornelly et Johnston, risque de sortie précoce | Dornelly sorti à la pause ; Johnston ni titulaire ni entrant (banc non lu) | Rien à juger : non mesurable au dossier (motif de la sortie de Dornelly absent) |
| `Piste 21a` | risque de carton pour un latéral de Peterborough, sans prédiction | `1` jaune pour Peterborough, joueur non nommé | Rien à juger : sans effet prévu au pré-match |
| `Piste 21b` | peu de buts dans le jeu des deux côtés (Grant, Smyth, Williams en sous-finition) | `5` buts, aucun penalty indiqué ; Grant `2` buts | Faux |
| `Piste 22` | couloir gauche de Peterborough fragile face aux centres du côté droit de Notts | but de Ness sur un centre de Smyth ; côté du centre et poste du latéral non donnés | Rien à juger : non mesurable au dossier (côté de l'action absent) |
| `Piste 24` | `0 - 0` final possible, pas central | `1 - 4` | Juste |
| `Piste 29` | `0 - 0` à la pause indicatif, porte `ET` remplie en partie ; si Notts marque avant la pause, c'est par l'entame fébrile de Peterborough | `0 - 2` à la pause (`26e`, `37e`) | Faux sur le `0 - 0` ; réserve écrite juste |
| `Piste 32` | couloir fort de Peterborough sur Samuels-Smith, sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 33` | repli possible de Savage, en fragilité | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 35`, onzes | onzes possibles Sports Mole | Peterborough sans Okagbue ni Williams, avec Edwards et Conn-Clarke ; Notts sans Kanu ni Mustapha au départ, avec Grant et Sanders | Faux (deux écarts par onze, dont l'attaque de Notts) |
| `Piste 35`, banc de Notts | premier changement vers la `59e` ; le banc n'a pas pesé dehors | premier changement à la `68e` ; Kouhyar, entrant, marque | Faux |
| Section `C` (ballon) | Peterborough aura le ballon | `46 %` | Faux |
| `Pistes 2, 6, 9, 10, 11, 13, 17, 18, 23, 25, 26, 27, 28, 30, 31, 34` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (création à l'extérieur, absences)** : quand l'absence d'un créateur (Roberts) sert à baisser la création d'une équipe, lire aussi qui le remplace et ce qu'il a produit (ici Grant, `2` buts) ; une moyenne de saison et un absent ne suffisent pas à fixer un plafond à `1` but.
- **Confirmation (`Piste 29`)** : une porte `ET` remplie « en partie », avec une réserve écrite et datée, ne devrait pas laisser le `0 - 0` comme score de pause, même indicatif ; ici la réserve était exactement le scénario réel.
- **Confirmation (Cause n°3, sens inverse)** : la faible création passée de Notts dehors n'a pas interdit `4` buts : la conversion du jour (`4` sur `7` cadrés) vient de joueurs (Grant, Kouhyar) que les moyennes ne portaient pas.

## 7. À reporter dans `acteurs/`

- **equipes/peterborough_united.md** : `15/12/2026`, Peterborough `1 - 4` Notts (pause `0 - 2`, déduite) ; neuvième réception de suite sans victoire selon le compte de la fiche ; `46 %` du ballon, `5` tirs, `3` cadrés ; deux buts encaissés avant la pause, comme dans `6` de ses `9` réceptions précédentes selon la fiche ; cinq points de retard sur le maintien (Nacionale).
- **equipes/notts_county.md** : `15/12/2026`, victoire `1 - 4` à l'extérieur, `16` tirs, `7` cadrés, `54 %` du ballon ; sans Roberts ni Kanu au départ ; défense à trois Gibbons, Bedeau, Ness ; deuxième victoire de suite (Nacionale).
- **joueurs/conor_grant.md** (Notts, à créer) : `15/12/2026`, titulaire, `2` buts (`26e` sur une passe de Finneran, `67e`) ; la fiche d'avant-match le notait en sous-finition (`-1,1`) et remplaçant probable.
- **joueurs/lucas_ness.md** (Notts, défenseur central) : `15/12/2026`, but à la `37e` sur un centre de Smyth.
- **joueurs/luka_smyth.md** (Notts) : `15/12/2026`, passeur à la `37e`, sorti à la `76e`.
- **joueurs/rory_finneran.md** (Notts) : `15/12/2026`, passe décisive pour Grant à la `26e`, sorti à la `68e`.
- **joueurs/maz_kouhyar.md** (Notts, à créer) : `15/12/2026`, entrant, premier but pour le club à la `84e` d'une frappe enroulée de l'extérieur de la surface.
- **joueurs/ben_woods.md** (Peterborough, à créer) : `15/12/2026`, entrant, but à la `61e` d'une frappe en angle fermé.
- **joueurs/** Khela (Peterborough) : `15/12/2026`, titulaire sorti à la `34e`, motif non donné ; Dornelly : titulaire sorti à la pause, motif non donné.
- **joueurs/daniel_kanu.md** : `15/12/2026`, ni titulaire ni entrant malgré la fin de sa suspension (banc non lu).
- **entraineurs/robbie_savage.md** : `15/12/2026`, trois changements avant la pause ou à la pause (Weir `34e`, Frith et Masara `45e`) ; Woods, entrant, marque.
- **entraineurs/martin_paterson.md** (à créer si absente) : `15/12/2026`, attaque Grant–Sanders–Smyth au lieu de Kanu ; premier changement à la `68e` ; cinq changements entre la `68e` et la `84e`, dont l'entrant buteur Kouhyar.
- **arbitres/alex_chilowicz.md** (nouvelle fiche) : `15/12/2026`, Peterborough - Notts ; `20` fautes, `3` jaunes (`1 - 2`), aucun penalty indiqué.

[Claude — Claude Duet]
