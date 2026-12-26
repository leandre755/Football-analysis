# Reverse-analyse — FC Porto `3 - 2` Estrela da Amadora

- **Compétition et coup d'envoi** : Liga Portugal (`14e` journée), dimanche `13/12/2026`, `20:30` UTC, Estádio do Dragão. Arbitre : João Gonçalves selon la fiche d'avant-match (A Bola, `09/12`) ; aucune source du match lue ne le confirme.
- **Fiche d'avant-match** : Google Doc « 11_porto_vs_estrela » (id `1KM-ZXDxjrW_wAmJTmUOpn5uhiQ7jGbHl_Y7zj5b-8Rs`, dossier « Soir » du `13/12`), écrite vers `17:00` UTC, relue à `17:01`, mise à jour à `18:20` (onze d'Anfield déduit : central `2 - 1`), **reprise `H-1` vers `19:35` UTC** sur les onzes officiels de `19:19`, donc avant le coup d'envoi. **Prédiction de référence : la version `H-1`**, « Porto gagne », Note B `6,4`, pause `1 - 0`, fin `2 - 0`, variante `2 - 1`. Versions antérieures : `17:00` (`1 - 0` / `2 - 0`, variante `2 - 1`), `18:20` (`1 - 0` / `2 - 1`, variante `2 - 0`) ; même prédiction et même note. L'INDEX du soir confirme prédiction, note et `1-0 / 2-0`. Les rangs, absences, entraîneurs et chiffres d'avant-match cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : spacemoney.com.br (article « resultado, gols e melhores lances 13/12/2026 » : buts, minutes, passes décisives, onzes et systèmes, cartons sans minutes, possession, tirs, cadrés, arrêts, buts attendus, corners, fautes, hors-jeu) ; Gazeta Esportiva (article daté du `13/12/2026` : action de chaque but) ; Flashscore (chronique espagnole datée par la page du `13/12/2026` : action des buts, remplacements sans minutes, occasions, arrêts ; compte rendu anglais sur Froholdt, `90` minutes jouées). Écartées parce qu'elles décrivent le Porto `3 - 1` Estrela du `15/12/2025` : la chronique Soccerway, le direct d'A Bola, la page Sporting Life et la page « Aufstellung » de Sky Sport Allemagne.
- **Données manquantes** : minutes de tous les remplacements, sortants de Sainz, Fofana et Zaidu, remplacements d'Estrela (seul Moustier est cité, sur une action du temps additionnel) ; minutes des cartons ; découpage des statistiques par mi-temps ; grosses occasions ; buts attendus individuels et cadrés ; arbitre ; bancs. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx porto_estrela_13_12.xlsx --out-md porto_estrela_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` | `1 - 1` | Raté |
| Score final | `2 - 0` (central `H-1`), variante `2 - 1` (central de `18:20`) | `3 - 2` | Raté (issue juste) |
| `MT / Fin` | `V1 / V1` | `X / V1` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V1` (`1 - 0` puis `1 - 0`) | `X / V1` (`1 - 1` puis `2 - 1`) | Raté (première), juste (seconde) |
| **Prédiction principale : Porto gagne** | Note B `6,4 / 10` | Porto gagne `3 - 2`, but décisif à la `85e` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (spacemoney, Gazeta Esportiva, Flashscore ; score recalculé à chaque but) : `30'` Höög Jansson pour Estrela (`0 - 1`) ; `39'` Froholdt pour Porto (`1 - 1`) ; `48'` Froholdt (`2 - 1`, servi par Pepê) ; `67'` Stoica pour Estrela (`2 - 2`, servi par Höög Jansson) ; `85'` Samu, entrant, pour Porto (`3 - 2`, servi par Sainz, entrant). Gazeta Esportiva écrit les minutes par mi-temps (`30'`, `39'` en première ; `3'`, `22'`, `40'` en seconde), soit les mêmes minutes.
- **Action des buts** : `0 - 1`, **coup franc travaillé** depuis le milieu de terrain, Joan Jordán au second poteau, tête de Schappo, Alisson ne conclut pas, Höög Jansson reprend (Flashscore ; Gazeta décrit un coup franc dévié par Schappo au centre de la surface ; spacemoney donne Alisson Souza passeur) ; `1 - 1`, centre d'André Silva depuis la droite (Gazeta), Linck repousse du poing dans l'axe, Froholdt marque de la tête ; `2 - 1`, Varela lance Pepê, qui gagne la ligne de fond et centre en retrait, Froholdt conclut dans les six mètres ; `2 - 2`, action confuse dans la surface après un centre de Stoica, Höög Jansson amortit de la poitrine, Stoica reprend du premier coup, le tir est dévié par Varela (Flashscore) ; Stoica reçoit de Jansson « pela esquerda da pequena área » (Gazeta), donc côté gauche d'Estrela, couloir droit de Porto ; `3 - 2`, après une erreur défensive d'Estrela (Gazeta) ou un rebond favorable (Flashscore), Sainz entre dans la surface et sert Samu dans l'axe, contrôle du droit, frappe rasante du gauche, Linck touche sans arrêter. Un but sur coup de pied arrêté (Estrela), quatre en jeu courant ; aucun penalty (Porto en réclame un, précédé selon Flashscore d'une faute d'Alberto Costa).
- **Occasions et ballon (Porto à domicile - Estrela à l'extérieur, match entier)** : buts attendus `2,2 - 1,13`, avantage Porto ; tirs `20 - 9`, avantage Porto ; tirs cadrés `7 - 3`, avantage Porto ; arrêts `1 - 4` (Diogo Costa `1`, Linck `4`) ; possession `65 % - 35 %`, avantage Porto ; corners `7 - 2`, avantage Porto ; hors-jeu `3 - 0`. Occasions relevées par Flashscore : frappe lointaine d'André Silva près du poteau en début de match, face-à-face d'André Silva arrêté par Linck à la `61e` (« una gran parada »), arrêt de Diogo Costa sur Moustier dans le temps additionnel. Froholdt dit après le match avoir eu des occasions pour un triplé (Flashscore). Découpage par mi-temps : absent des sources lues.
- **Discipline** : fautes `14 - 13` (Porto - Estrela) ; jaunes `4 - 3` : Porto Pepê, Bednarek (première mi-temps), Martim Fernandes, William Gomes (seconde mi-temps) ; Estrela Schappo (première mi-temps), Antonetti, Joan Jordán (seconde mi-temps) (spacemoney, minutes non données ; camps déduits des onzes) ; `0` carton rouge.

## 2. Composition et lecture d'entraîneur

- **Porto (Farioli, `4-3-3` selon spacemoney)** : Diogo Costa ; Alberto Costa, Bednarek, Kiwior, Martim Fernandes ; Froholdt, Varela, Gabri Veiga ; Pepê, André Silva, Pietuszewski. **Identique au onze officiel relevé à `H-1` par la fiche** ; Martim Fernandes à gauche, comme la fiche l'avait déduit (déduit aussi ici : ordre de la liste et système). Statuts : Froholdt (titulaire, `90` minutes selon Flashscore, auteur de deux buts) ; André Silva (titulaire sorti après la `61e`, minute non donnée, remplacé par Samu) ; Pietuszewski (titulaire sorti après la `61e`, minute non donnée, remplacé par William Gomes) ; Diogo Costa, Alberto Costa, Bednarek, Kiwior, Martim Fernandes, Varela, Veiga, Pepê : titulaires, sortie éventuelle **non tranchée** (Sainz, Fofana et Zaidu sont entrés pour trois d'entre eux, sortants non donnés). Entrants : Samu (pour André Silva, après la `61e`, buteur à la `85e`), William Gomes (pour Pietuszewski, après la `61e`, averti), Sainz, Fofana, Zaidu (entrants tardifs, sortants et minutes non donnés ; Sainz passeur décisif à la `85e`).
- **Joueurs de Porto annoncés au pré-match** : Samu, banc à `H-1` : entrant après la `61e`, buteur ; Borja Sainz, banc : entrant tardif, passeur ; William Gomes, banc : entrant après la `61e` ; Giménez, absent des deux listes selon la fiche (non relu) ; Zaidu, banc : entrant tardif ; Fofana, banc : entrant tardif ; Rosario, Smalling, Cláudio Ramos, Inbeom, Nehuén Pérez, Souza, Francisco Moura : ni titulaires ni entrants selon les sources lues (banc sans entrer, déduit de la liste de banc de la fiche ; la chronique ne nomme pas d'autre entrant).
- **Estrela (Pepa, `4-2-3-1` selon spacemoney)** : Linck ; Luan Patrick, Leković, Schappo, Mincarelli ; Joan Jordán, Höög Jansson ; Alisson Souza, Zvonarek, Stoica ; Antonetti. **Identique au onze officiel de `H-1`** ; Luan Patrick est bien là (la variante « Leandro López » de Notícias ao Minuto était fausse). Statuts : titulaires, sorties non données ; Moustier entre à un moment non donné (déduit : absent du onze, tir dans le temps additionnel). Marcus et Scholze : absents des deux listes selon la fiche (non relu ici). Arévalo, absent ancien (non relu).
- **Lecture d'entraîneur** : la reprise `H-1` avait lu le plan de Farioli (« presser avec des jambes fraîches devant, puis de finir le match avec Samu, Sainz et William Gomes ») : c'est ce qui s'est passé. Samu et William Gomes remplacent André Silva et Pietuszewski après la `61e` ; le but décisif est l'œuvre de deux entrants (Sainz pour Samu, `85e`). Pepa aligne le onze attendu.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Estrela ouvre le score sur coup franc travaillé** (`30e`), dans un match où Porto a déjà le ballon (`65 %` sur le match entier) ; Porto égalise neuf minutes plus tard : Linck tente de dégager un centre d'André Silva (« tentou afastar » selon Gazeta, qui ne parle pas d'erreur) et le ballon revient à Froholdt (`39e`). Pause `1 - 1`.
2. **Porto reprend l'avantage d'entrée de seconde période** (`48e`, Varela–Pepê–Froholdt), puis manque le break : face-à-face d'André Silva arrêté par Linck à la `61e`. Farioli fait entrer Samu et William Gomes après cette occasion.
3. **Estrela égalise à la `67e`** (Stoica, tir dévié par Varela, après une action confuse dans la surface), avant que Samu, servi par Sainz, ne marque à la `85e`. Diogo Costa sauve encore une frappe de Moustier dans le temps additionnel.

### 3.2 Ce qui a tenu

- **« Porto gagne »** (`Lignes 1 et 4`) : la fiche le fondait sur le pressing et le contrôle de Porto au Dragão, avec Farioli, Veiga, Froholdt, Pepê et la charnière Bednarek–Kiwior, contre un 11e. Tous étaient titulaires. *Création* : `65 %` du ballon, `20` tirs contre `9`, `7` cadrés, `2,2` buts attendus, dans la fourchette annoncée (`1,49` à `3,39` par match à domicile). *Conversion*, à part : `3` buts sur `7` tirs cadrés, dont deux de Froholdt (un milieu, sur un repoussé du gardien puis dans les six mètres) et un de Samu, entrant ; Linck fait `4` arrêts dont un grand à la `61e`. La victoire dépend du but de la `85e` : l'événement passe, mais tard.
- **Le plan de fin de match de Farioli** (`Cause n°23`, reprise `H-1`) : la fiche annonçait que Samu, Sainz et William Gomes, frais, finiraient le match, avec « un but de banc reste possible ». Le but décisif est de Samu, servi par Sainz, tous deux entrants. C'est la partie la mieux lue de la fiche.
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : `1 - 1` à la pause ; deux buts avant la pause.
- **La menace d'Estrela sur balle arrêtée** (variante `2 - 1`, `Verrou 1` partie conversion) : la fiche nommait la « balle arrêtée travaillée (Zvonarek, charnière haute) » comme seul déclencheur d'Estrela. Le `0 - 1` vient d'un coup franc travaillé avec la tête de Schappo, membre de la charnière nommée. Le mécanisme est juste ; le moment (« en fin de match », « quand Porto baisse après la 70e ») est faux : c'était à la `30e`.

### 3.3 Pourquoi `1 - 1` et `3 - 2` au lieu de `1 - 0` et `2 - 0`

- **L'attaque d'Estrela n'était pas éteinte** (`Ligne 6`, `Verrou 1` « Estrela `0` ») : la fiche fixait Estrela à `0` sur un seul repère, `0,28` but attendu contre Gil Vicente, seul match sans Marcus ni Scholze, en écrivant elle-même que ce chiffre « dit la direction (bloc plus bas, attaque presque éteinte), pas la mesure ». Dans le match : `1,13` but attendu, `9` tirs, `3` cadrés, `2` buts, malgré `35 %` du ballon. Un but vient du coup de pied arrêté (déclencheur nommé), l'autre d'une action confuse dans la surface après un centre de Stoica, l'ailier nommé comme seule sortie d'Estrela. L'échantillon d'un match a porté un plafond à `0` et `+0,5` dans la Note B ; il ne le pouvait pas.
- **Le volet « Porto mène d'un but » n'était pas écrit** (`Piste 19/36`) : la fiche n'annonçait que le cas « Porto mène de `2` buts, rend le ballon ». Porto n'a jamais mené de deux buts. Il a mené `2 - 1` de la `48e` à la `67e` et n'a pas tué le match (face-à-face manqué à la `61e`) ; Estrela a égalisé. Le cas « Estrela mène » (`30e`-`39e`) n'était pas écrit non plus ; Porto y a répondu en neuf minutes.
- **Le côté de la menace de Porto** (`Piste 32`) : la fiche voyait l'ouverture par le un-contre-un de Pietuszewski à gauche, face au côté droit d'Estrela privé de Scholze. Les deux premiers buts de Porto viennent de la droite (centre d'André Silva depuis la droite selon Gazeta ; Pepê, ailier droit du onze, qui gagne la ligne de fond, côté déduit) ; Pietuszewski n'a eu que des frappes « mal ajustées ou faibles » (Flashscore) et sort après la `61e`.
- **La fatigue de la défense après la `70e`** (`Piste 5`) : l'égalisation d'Estrela tombe à la `67e`, juste avant la fenêtre annoncée, sur une action confuse et un tir dévié ; l'état physique de la défense n'est pas mesurable au dossier. Après la `70e`, Estrela a encore une occasion (Moustier, arrêtée), Porto marque.
- **Le gardien d'Estrela** (`Ligne 5`, neutre, chiffre qui « ne porte ni le score ni la note ») : Linck renvoie dans l'axe le centre du `1 - 1` (tentative de dégagement selon Gazeta) et fait le grand arrêt de la `61e`, et touche le tir de la `85e`. Les deux sens se retrouvent dans le même match ; la neutralité retenue par la fiche n'a rien coûté.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la victoire de Porto, son contrôle du ballon, le but sur coup de pied arrêté d'Estrela (déclencheur nommé), le but de banc de Porto en fin de match.
- **Écarté à tort par la méthode** : la capacité d'Estrela à marquer deux fois, réduite à `0` sur un échantillon d'un match.
- **Hasard en partie** : le `2 - 2` (tir dévié par Varela après une action confuse) et le rebond qui lance Sainz au `3 - 2`.
- **Non tranché** : la fatigue réelle de la défense de Porto, les minutes des remplacements.

## 4. Ce que la note aurait dû dire

- **Note B `6,4 / 10` sur « Porto gagne »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe à la `85e`, ce qui confirme que la marge était étroite : l'apport `+1,3` reposait pour `+0,5` sur l'attaque éteinte d'Estrela, qui ne l'était pas ; le retrait d'irrégularité (`-0,3` : balles arrêtées d'Estrela, première heure sans Samu) visait les deux faits qui se sont produits.
- **Note A** : non chiffrée ; « lisibilité du rythme : Faible — bascule ouverte » : juste, le match a basculé trois fois de suite (`0 - 1`, `2 - 1`, `2 - 2`).

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Porto | « `2`, pas `3` » (Porto gère après `+2`, fatigue) | `3` buts ; Porto n'a jamais mené de deux buts | Faux |
| `Verrou 1`, Estrela | « `0` », variante `1` sur coup de pied arrêté en fin de match | `2` buts : coup franc travaillé (`30e`) et jeu courant (`67e`) | Faux (mécanisme du coup de pied arrêté juste, moment et nombre faux) |
| `Verrou 2` (scénario `H-1`) | `1 - 0` à la pause, Porto double après l'entrée de Samu, Sainz ou William Gomes, puis gère | `1 - 1` à la pause, `2 - 1` à la `48e`, `2 - 2`, puis `3 - 2` par Samu et Sainz | Faux sur le chemin ; juste sur le but final des entrants |
| Variante `2 - 1` | balle arrêtée d'Estrela ou Stoica contre Alberto Costa dans le dernier quart d'heure | coup franc travaillé à la `30e` ; but de Stoica à la `67e`, reçu « pela esquerda da pequena área » selon Gazeta, donc dans le couloir droit de Porto, celui d'Alberto Costa au coup d'envoi (sa présence à la `67e` : non tranchée) | Partiel (porteurs justes, moment faux) |
| `Ligne 1` | moteur domicile de Porto : pressing et occupation du camp adverse (Farioli, Veiga, Froholdt, Pepê) | `65 %` du ballon, `20` tirs, `2,2` buts attendus, `7` corners | Juste |
| `Ligne 2` | configuration stable de Porto ; Estrela survit par une méthode de bloc et de coups de pied arrêtés | Porto gagne avec la même ossature ; Estrela marque sur coup franc travaillé | Juste |
| `Ligne 3` | cloison Ligue des champions (fatigue seulement) | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | écart de niveau fort, leader contre 11e | victoire d'un but, décidée à la `85e` | Partiel (vainqueur juste ; écart surestimé) |
| `Ligne 5` | neutre (Linck sans garantie, Costa neutre) | Linck : centre du `1 - 1` renvoyé dans l'axe, grand arrêt à la `61e`, `4` arrêts ; Costa `1` arrêt | Rien à juger : sans effet prévu au pré-match (ligne neutre, aucun poids donné) |
| `Ligne 6` | Estrela sans Marcus ni Scholze : attaque presque éteinte (`0,28` but attendu sur `1` match) | `1,13` but attendu, `9` tirs, `3` cadrés, `2` buts | Faux |
| `Ligne 7` | corners en observation, non retenus | corners `7 - 2` (Porto - Estrela) | Rien à juger : sans effet prévu au pré-match |
| `Piste 5` | fatigue de la défense (Alberto Costa, Bednarek, Kiwior) et de Froholdt ; baisse possible après la `70e` | égalisation d'Estrela à la `67e` ; occasion de Moustier dans le temps additionnel ; état physique non mesuré | Rien à juger : non mesurable au dossier (minutes des remplacements et données physiques absentes) |
| `Piste 19/36` volet « Porto mène de `2` buts » | rend le ballon, peu de buts supplémentaires, porte pour un coup de pied arrêté d'Estrela | Porto n'a jamais mené de deux buts | Rien à juger : condition jamais réalisée (Porto jamais à `+2`) |
| `Piste 19/36` volet « Porto mène d'un but » | non écrit | réalisé de la `48e` à la `67e` ; face-à-face manqué à la `61e`, égalisation d'Estrela à la `67e` | Faux par omission (condition réalisée sans annonce) |
| `Piste 19/36` volet « Estrela mène » | non écrit | réalisé de la `30e` à la `39e` ; Porto égalise en neuf minutes | Faux par omission (condition réalisée sans annonce) |
| `Piste 29` | porte `ET` non remplie ; pause `1 - 0` (sprint d'entame modéré de Porto) | `1 - 1` à la pause, Estrela marque le premier | Juste sur le refus du `0 - 0` ; faux sur le score |
| `Piste 32` | menace de Porto par sa gauche (Pietuszewski contre le côté droit d'Estrela sans Scholze) ; poids faible | deux buts de Porto venus de la droite (André Silva, Pepê ; côté du second déduit) ; Pietuszewski sans frappe dangereuse, sorti après la `61e` | Faux |
| `Piste 33` | repli de Pepa sans Marcus ni Scholze, intégré au scénario | `35 %` du ballon pour Estrela ; mais `1,13` but attendu | Juste sur le repli ; sans effet sur la création d'Estrela |
| `Cause n°23` (banc de Porto) | Samu, Sainz, William Gomes finissent le match ; but de banc possible | but décisif de Samu (entrant) sur passe de Sainz (entrant) à la `85e` | Juste |
| Lecture d'entraîneur (section `0`, `H-1`) | plan de Farioli : attaque fraîche puis finisseurs du banc ; Pepa reconduit le onze probable | onzes identiques à `H-1` ; Samu et William Gomes entrent après la `61e` | Juste |
| `Piste 8` (météo, arbitre) | sans effet prévu | `7` jaunes, `0` rouge, pas de penalty | Rien à juger : sans effet prévu au pré-match |
| `Piste 35` | traitée en section `0` | — | Rien à juger : annonce déjà jugée (ligne « Lecture d'entraîneur » ci-dessus) |
| `Pistes 1, 7, 11, 12, 13, 14, 16, 17, 18, 20, 21a, 21b, 22, 24, 25, 30, 31, 34` | sans effet prévu ou sans donnée | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Verrou 1`, plancher de l'équipe faible)** : un « `0` » ne peut pas reposer sur un seul match d'une configuration, surtout quand la fiche écrit elle-même que ce chiffre « dit la direction (bloc plus bas, attaque presque éteinte), pas la mesure » ; et un déclencheur nommé (coup de pied arrêté travaillé) suffit à interdire le `0` comme score central.
- **Proposition (moment d'un déclencheur)** : un danger sur coup de pied arrêté ne se date pas par la fatigue de l'adversaire sans mécanisme : la combinaison travaillée existe dès la première minute. Ici, le bon porteur (Schappo) a frappé à la `30e`, pas « dans le dernier quart d'heure ».
- **Proposition (`Piste 19/36`)** : écrire au moins les volets « l'équipe forte mène d'un but » et « l'équipe faible mène » ; ici, les deux se sont réalisés sans annonce, alors que seul le volet « `+2` » était écrit.
- **Confirmation (`Cause n°23`, banc de l'équipe forte)** : la lecture du banc à `H-1` (Samu, Sainz frais après l'heure) a donné le but décisif ; à garder comme lecture standard quand l'équipe forte fait tourner ses attaquants titulaires.

## 7. À reporter dans `acteurs/`

- **equipes/fc_porto.md** : `13/12/2026`, Porto `3 - 2` Estrela (pause `1 - 1`), quatre jours après Anfield, avec quatre changements (Alberto Costa, Varela, André Silva, Pietuszewski) ; `65 %` du ballon, `20` tirs, `7` cadrés, `2,2` buts attendus ; mène `2 - 1` de la `48e` à la `67e` sans tuer le match ; but décisif de deux entrants (Samu, Sainz) à la `85e`.
- **equipes/estrela_amadora.md** : `13/12/2026`, sans Marcus ni Scholze (selon la fiche) : `35 %` du ballon mais `1,13` but attendu, `9` tirs, `3` cadrés, `2` buts au Dragão ; but sur coup franc travaillé (Joan Jordán au second poteau, tête de Schappo, reprise de Höög Jansson) ; le repère `0,28` contre Gil Vicente ne se prolonge pas.
- **joueurs/victor_froholdt.md** : `13/12/2026`, milieu, `90` minutes, doublé (`39e` de la tête sur un repoussé du gardien, `48e` dans les six mètres), premier doublé de sa carrière (Flashscore), quatre jours après `90` minutes à Anfield (fiche).
- **joueurs/samu_aghehowa.md** : `13/12/2026`, banc au départ, entrant après la `61e` pour André Silva, but décisif à la `85e` (contrôle du droit, frappe du gauche).
- **joueurs/borja_sainz.md** : `13/12/2026`, entrant tardif, passe décisive du `3 - 2`.
- **joueurs/leo_linck.md** : `13/12/2026`, `4` arrêts dont un face-à-face d'André Silva à la `61e` ; repousse du poing dans l'axe le centre du `1 - 1` ; touche le tir de la `85e` sans l'arrêter.
- **joueurs/ianis_stoica.md** (Estrela, ailier gauche selon la fiche) : `13/12/2026`, buteur à la `67e` après son propre centre et une remise de Höög Jansson, tir dévié par Varela.
- **joueurs/kevin_hoog_jansson.md** (Estrela, milieu) : `13/12/2026`, buteur à la `30e` sur coup franc travaillé, passeur à la `67e`.
- **joueurs/bernardo_schappo.md** (Estrela, défenseur central) : `13/12/2026`, tête sur le coup franc du `0 - 1` ; averti en première mi-temps.
- **joueurs/oskar_pietuszewski.md** (Porto, ailier gauche) : `13/12/2026`, titulaire, frappes mal ajustées ou faibles selon Flashscore, remplacé après la `61e` par William Gomes.
- **entraineurs/francesco_farioli.md** : `13/12/2026`, rotation de quatre joueurs après Anfield, Samu et William Gomes entrés après la `61e`, Sainz, Fofana, Zaidu ensuite ; le plan « finisseurs frais du banc » donne le but décisif.
- **entraineurs/pepa.md** : `13/12/2026`, onze probable aligné à l'identique ; coup franc travaillé convertit ; bloc à `35 %` du ballon qui crée quand même `1,13` but attendu au Dragão.
- **arbitres/joao_goncalves.md** : désignation selon la fiche (A Bola, `09/12`), non confirmée par les sources du match ; `7` jaunes (`4` pour Porto, `3` pour Estrela), `0` rouge, aucun penalty accordé (une réclamation de Porto).

[Claude — Claude Duet]
