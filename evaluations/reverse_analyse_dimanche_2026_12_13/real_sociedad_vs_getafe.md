# Reverse-analyse — Real Sociedad `2 - 0` Getafe

- **Compétition et coup d'envoi** : LaLiga (`16e` journée), dimanche `13/12/2026`, `17:30` UTC, Anoeta, Saint-Sébastien (`27 542` spectateurs selon planoinformativo).
- **Fiche d'avant-match** : Google Doc « 13_real_sociedad_vs_getafe » (dossier « Soir » du `13/12`), écrite vers `17:50` UTC selon elle-même, sans regarder le score. **Prédiction de référence : la version d'origine, envoyée avant le coup d'envoi, « Real Sociedad gagne », note `6,0`, `0 - 0` / `1 - 0`.** La reprise « Real Sociedad ne perd pas » (`6,5`) a été envoyée à `17:31` UTC, **une minute après le coup d'envoi** : elle ne compte pas comme prédiction (la fiche elle-même la classe en « observation ») ; ce qu'elle aurait donné est dit en une ligne au §1. L'INDEX du soir confirme les deux versions et l'heure de la reprise. Les rangs, absences, entraîneurs et chiffres d'avant-match cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : spacemoney.com.br (article « resultado, gols e melhores lances 13/12/2026 » : buts et minutes, passe décisive, carton rouge, cartons jaunes et minutes, onzes et systèmes, possession, tirs, tirs cadrés, arrêts, corners, buts attendus, fautes, hors-jeu) ; planoinformativo.com (article daté du `13/12/2026` : action des deux buts, action du penalty, but refusé, remplacements et minutes, onzes, occasions, carton rouge) ; Flashscore (compte rendu daté du `13/12/2026` : actions des buts, but refusé, arrêts, tête d'Azón, rouge de Davinchi). La page Sky Sport Allemagne lue renvoyait au match d'avril `2026` : écartée.
- **Données manquantes** : arbitre ; découpage par mi-temps des statistiques ; grosses occasions ; minute de la tête d'Azón et du poteau de Davinchi ; bancs complets. Les sources ne donnent pas la même disposition des onzes (spacemoney : `4-2-3-1` pour Real Sociedad, `4-4-1-1` pour Getafe ; planoinformativo range Oyarzabal au milieu et Kubo devant) : postes exacts **non tranchés**. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx real_sociedad_getafe_13_12.xlsx --out-md real_sociedad_getafe_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `1 - 0` (Real Sociedad devant) | Raté |
| Score final | `1 - 0` (central), variante `0 - 0` | `2 - 0` | Raté (issue juste) |
| `MT / Fin` | `X / V1` | `V1 / V1` | Raté |
| `1re MT / 2e MT` séparées | `X / V1` (`0 - 0` puis `1 - 0`) | `V1 / V1` (`1 - 0` puis `1 - 0`) | Raté sur la 1re MT, juste sur la 2e |
| **Prédiction principale (origine, avant le coup d'envoi) : Real Sociedad gagne** | Note B `6,0 / 10` | `2 - 0` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **La reprise de `17:31` (après le coup d'envoi, non comptée)** : « Real Sociedad ne perd pas » (`6,5`) aurait aussi passé, avec le même `2 - 0`.
- **Buts** (score recalculé à chaque but) : `36'` Carlos Soler (`1 - 0`), sur une remise en talon d'Óskarsson, frappe du droit qui touche le poteau et entre (planoinformativo ; Flashscore : remise d'Óskarsson, Soler entre dans la surface et enroule sur le poteau opposé) ; `63'` Mikel Oyarzabal sur **penalty** (`2 - 0`). L'action du penalty, selon planoinformativo : combinaison Kubo - Óskarsson, le contrôle de Kubo remonte et touche le bras de Zaid Romero dans la surface ; Flashscore écrit que Getafe a contesté la main. Penalty né d'une action de jeu dans la surface de Getafe, mais d'un contact de bras après un contrôle raté : **part de hasard élevée** (déduit de la description).
- **But refusé** : à la `22e`, Oyarzabal marque sur un service de Kubo, refusé pour hors-jeu (planoinformativo ; Flashscore le place aussi avant le but de Soler).
- **Occasions et ballon (Real Sociedad à domicile - Getafe à l'extérieur, match entier, spacemoney)** : possession `71 % - 29 %`, avantage Real Sociedad ; tirs `13 - 12`, presque à égalité ; tirs cadrés `5 - 3`, avantage Real Sociedad ; buts attendus `2,1 - 1,11`, avantage Real Sociedad (penalty compris dans le `2,1` ou non : non tranché) ; arrêts : Remiro `3` selon l'article ; corners `10 - 3`, avantage Real Sociedad ; hors-jeu `1 - 1`. Occasions nommées : arrêt de Soria sur Soler (`10e`), frappe lointaine de Soler détournée par Soria (vers la demi-heure), arrêt de Remiro sur une tête d'Azón après un coup franc rentrant, en début de seconde période (Flashscore), arrêt de Soria sur Óskarsson (`69e`), tir lointain de Davinchi sur le poteau en fin de match (planoinformativo). Découpage par mi-temps : non isolable au dossier.
- **Discipline (spacemoney)** : fautes `11 - 18` (Real Sociedad - Getafe) ; jaunes `5 - 3` : Real Sociedad : Aihen (`17e`), Sarr et Soler (`32e`), Gorrotxategi (`53e`), Sučić (`90+2e`), plus Matarazzo (entraîneur, `5e`) ; Getafe : Satriano (`45+4e`), Zaid Romero (`62e`), Gudelj (`90+2e`). **Rouge** : Davinchi (David Cordón, Getafe), entrant à la `21e`, exclu à la `88e` à `2 - 0`, pour un tacle à hauteur de cheville sur Yangel Herrera, jaune transformé en rouge après vidéo (planoinformativo, spacemoney). Arbitre : non nommé par les sources lues.

## 2. Composition et lecture d'entraîneur

- **Real Sociedad (Pellegrino Matarazzo ; `4-2-3-1` selon spacemoney)** : Remiro (gardien, titulaire), Aramburu, Jon Martín, Aihen, Kubo (titulaires, matchs complets selon la liste des remplacements) ; Sarr (titulaire sorti à la `46e`), Gorrotxategi (titulaire sorti à la `64e`), Ochieng (titulaire sorti à la `64e`), Soler (titulaire sorti à la `89e`, buteur), Oyarzabal (titulaire sorti à la `89e`, buteur sur penalty), Óskarsson (titulaire, match complet, passeur décisif). Entrants (planoinformativo) : Pacheco (entrant à la `46e` pour Sarr), Yangel Herrera (entrant à la `64e` pour Gorrotxategi), Pablo Marín (entrant à la `64e` pour Ochieng), Turrientes (entrant à la `89e` pour Soler), Sučić (entrant à la `89e` pour Oyarzabal).
- **Joueurs de Real Sociedad annoncés au pré-match** : les onze titulaires officiels (sportaragon, selon la fiche) sont conformes. Zubeldia, suspendu : ni titulaire ni entrant ; banc non lu. **Yangel Herrera, annoncé blessé par la fiche (liste du `07/12`) : entrant à la `64e` pour Gorrotxategi** : écart de lecture, l'absence datée du `07/12` n'était plus vraie le `13/12`. Barrenetxea et Odriozola, blessés : ni titulaires ni entrants ; banc non lu. Guedes, « non titulaire » : ni titulaire ni entrant ; banc non lu. Le remplacement de Sarr à la pause, averti à la `32e`, a un motif non donné par les sources (non tranché).
- **Getafe (Pepe Bordalás selon spacemoney ; la fiche n'avait pas le nom ; `4-4-1-1` selon spacemoney)** : Soria (gardien, titulaire), Andrés García, Gudelj, Zaid Romero, Mojica, Francho (titulaires, sans remplacement noté) ; Terrats (titulaire sorti à la `21e`), Mario Martín (titulaire sorti à la `72e`), Satriano (titulaire sorti à la `72e`), Azón (titulaire sorti à la `80e`), Ünal (titulaire, sans remplacement noté). Entrants : Davinchi (entrant à la `21e` pour Terrats, exclu à la `88e`), Abqar (entrant à la `72e` pour Mario Martín), Risco (entrant à la `72e` pour Satriano), Mayoral (entrant à la `80e` pour Azón).
- **Joueurs de Getafe annoncés au pré-match** : onze officiel conforme. Gudelj dans l'axe à côté de Zaid Romero, Andrés García en latéral droit : conforme à l'ordre des deux sources, poste exact non tranché. Boselli, suspendu : ni titulaire ni entrant ; banc non lu. Djené, Carvajal, Kiko, Valou, Uche, Juanmi, blessés : ni titulaires ni entrants ; banc non lu. Terrats, dont la suspension était non tranchée : titulaire, sorti dès la `21e` (motif non donné : non tranché).
- **Lecture d'entraîneur** (`Piste 35` non annoncée ; section 0 de la fiche) : Matarazzo garde Kubo et Óskarsson les `90` minutes et ne sort Oyarzabal qu'à la `89e`, alors que la fiche écrivait que Kubo et Oyarzabal « peuvent sortir avant la fin » (fatigue de jeudi). Bordalás perd Terrats à la `21e` et ne fait ses changements offensifs qu'à la `72e` et à la `80e`, mené.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Real Sociedad a le ballon et frappe tôt** : arrêt de Soria sur Soler à la `10e`, but d'Oyarzabal refusé pour hors-jeu à la `22e`, frappe de Soler détournée vers la demi-heure. Sur le match entier, `71 %` de possession et `10` corners contre `3`.
2. **Getafe perd Terrats à la `21e`** (Davinchi entre) ; le motif n'est pas donné.
3. **Soler ouvre le score à la `36e`** dans l'axe, sur une remise en talon d'Óskarsson : le meneur annoncé et la pointe annoncée font le but ensemble, sans centre.
4. **Getafe répond en seconde période** : tête d'Azón sur coup franc, arrêtée par Remiro en début de seconde période ; sur le match, Getafe tire `12` fois (`3` cadrés) pour `1,11` but attendu.
5. **Penalty à la `63e`** : contrôle de Kubo qui touche le bras de Zaid Romero, Oyarzabal transforme (`2 - 0`). Getafe finit à dix après la `88e` (Davinchi), sans effet sur le score ; Davinchi touche encore le poteau en fin de match selon planoinformativo.

### 3.2 Ce qui a tenu

- **La victoire de Real Sociedad** (`Lignes 4, 6`, `Verrou 1` côté Real Sociedad) : *création* : la fiche attendait Soler meneur et Óskarsson en pointe face à un axe Gudelj - Zaid Romero recomposé ; Real Sociedad produit `2,1` buts attendus et `5` tirs cadrés sur le match entier, avec Soler titulaire et buteur. *Conversion*, à part : `2` buts sur `5` tirs cadrés, l'un en jeu courant par Soler (frappe sur le poteau rentrant), l'autre sur penalty né d'une main ; Soria fait `3` arrêts selon le tableau de spacemoney. La fiche jugeait cette conversion « non prouvée » : elle a suffi ici, avec une part de hasard sur le penalty.
- **Getafe muet** (`Verrou 1` côté Getafe, plancher `0`) : `0` but. Le déclencheur que la fiche nommait (« balle arrêtée gagnée de la tête ») s'est présenté : tête d'Azón sur coup franc, arrêtée par Remiro. Le plancher tient grâce à Remiro sur cette action et au poteau de Davinchi, pas parce que Getafe ne crée rien.
- **Soler, porteur de la création** (`Ligne 6`) : la fiche séparait « avec Soler » (`1,71` but attendu de moyenne sur `4` matchs) et « sans Soler » ; Soler titulaire marque, cadre au moins trois tirs nommés et sort à la `89e`.
- **L'axe recomposé de Getafe** (`Piste 1`) : les deux buts naissent dans la surface ou devant elle, dans l'axe (combinaison Óskarsson - Soler ; combinaison Kubo - Óskarsson jusqu'à la main de Zaid Romero). Le mécanisme annoncé par la fiche passait surtout par les centres du couloir gauche ; ce n'est pas par là que les deux buts sont venus (couloir des centres non décrit par les sources pour les `10` corners et le reste du match).

### 3.3 Pourquoi `1 - 0` à la pause au lieu de `0 - 0`, et pourquoi Getafe a créé plus qu'annoncé

- **Le `0 - 0` à la pause s'appuyait sur le bloc de Getafe et sur Soria** (`Pistes 16, 24, 29`) : la fiche voyait une possession stérile de Real Sociedad avant la pause, et un Soria au-dessus de la qualité des tirs comme à Espanyol et Villarreal. Soria a bien arrêté deux tirs de Soler avant la pause ; mais Real Sociedad a cadré et marqué avant la pause, et elle avait déjà mis le ballon au fond à la `22e` (hors-jeu). La fiche notait elle-même que ces `0 - 0` à la pause de Getafe s'étaient produits derrière la charnière Djené - Boselli, absente : le mécanisme « Getafe tient jusqu'à la pause » perdait une de ses pièces, et la porte `ET` de la `Piste 29` a été déclarée remplie quand même. Ce qui aurait permis de le voir : la `Piste 1` (axe recomposé) et la `Piste 24` (bloc qui tient) tiraient en sens contraire sur la première période ; la fiche les a gardées toutes les deux.
- **Getafe a tiré `12` fois pour `1,11` but attendu** (`Ligne 1`, `Piste 16`) : la fiche annonçait « peu de tirs de Getafe », sur une fourchette de `0,24` à `0,81` but attendu par déplacement contre des équipes du `4e` au `14e`. Le match en sort par le haut. Le comment n'est que partiellement décrit : une tête sur coup franc (Azón), un tir lointain sur le poteau (Davinchi) ; le reste des `12` tirs n'est pas décrit, et la part produite après le `1 - 0` (Getafe obligé de sortir) est non isolable au dossier. La fiche avait pourtant écrit le moteur : sorties en long et duels aériens (`75,9 %` gagnés à Espanyol). Un moteur aérien sur balles arrêtées crée des tirs même avec peu de ballon : `29 %` de possession n'empêchait pas `12` tirs.
- **La fatigue de Getafe après l'heure** (`Piste 5`) : le `2 - 0` tombe à la `63e`, juste après l'heure, mais sur une main dans la surface ; la baisse physique annoncée n'est pas mesurable au dossier, et Getafe a continué de tirer en fin de match (poteau de Davinchi).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la victoire de Real Sociedad portée par Soler et Óskarsson face à un axe recomposé ; Getafe sans but.
- **Hasard en partie** : le penalty de la `63e` (main après un contrôle de Kubo, contestée par Getafe).
- **Non mesurable** : la fatigue des deux équipes après l'heure, le poids du couloir gauche dans la création.
- **Non tranché** : le motif de la sortie de Terrats à la `21e` et de Sarr à la pause.

## 4. Ce que la note aurait dû dire

- **Note B `6,0 / 10` sur « Real Sociedad gagne » (version d'origine)** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). La fiche retirait l'argument de l'origine (« Kubo, Oyarzabal, Óskarsson et Soler, qui ont porté ses victoires à domicile, sont titulaires ») comme série nue : ce retrait reste juste même si l'issue a passé, car ce qui a gagné le match est un mécanisme (Soler meneur, combinaisons dans l'axe face à une charnière neuve) que l'origine n'écrivait pas. La marge réelle (`2 - 0`, dont un penalty de hasard élevé) ne prouve pas que `6,0` était trop bas.
- **Reprise `6,5` sur « ne perd pas »** : non comptée ; elle aurait passé. Son appui principal (« Getafe crée peu à l'extérieur ») est en partie démenti par les `12` tirs et `1,11` but attendu de Getafe.
- **Note A** : absente de la fiche ; « Lisibilité du rythme : Faible — bascule ouverte ». Le rythme réel (but avant la pause, penalty après l'heure) est sorti du scénario central, ce qui est compatible avec cette lisibilité faible.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` côté Real Sociedad | `1` but, plutôt après l'heure | `2` buts : `36e` (jeu courant) et `63e` (penalty) | Juste sur le but, faux sur le moment du premier |
| `Verrou 1` côté Getafe | `0` but ; déclencheur possible : balle arrêtée gagnée de la tête | `0` but ; tête d'Azón sur coup franc arrêtée par Remiro | Juste |
| `Verrou 2` (scénario) | `0 - 0` à la pause, `1 - 0` après l'heure | `1 - 0` à la `36e`, `2 - 0` à la `63e` | Faux sur la première période, juste sur la seconde |
| `Ligne 1` | style de Getafe : attend bas, attaque peu à l'extérieur ; domicile seul sans poids | `29 %` du ballon pour Getafe, mais `12` tirs et `1,11` but attendu | Juste sur le bloc, faux sur « attaque peu » |
| `Ligne 2` | série de défaites de Real Sociedad non prolongée contre une attaque faible | Real Sociedad gagne, `0` but encaissé | Juste |
| `Ligne 3` | cloison vérifiée, Europe pour la fatigue seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | références Espanyol `0 - 0` (Getafe) et Rayo `1 - 0` (Real Sociedad) | `2 - 0` | Juste sur l'issue ; référence Espanyol (bloc qui tient) non reproduite |
| `Ligne 5` | Remiro sous la qualité des tirs contre des attaques fortes ; Soria au-dessus en déplacement, derrière une charnière absente | Remiro `3` arrêts, `0` but encaissé pour `1,11` attendu ; Soria `2` buts encaissés, `3` arrêts selon le tableau | Juste sur les deux nuances (Remiro sans le profil d'attaque forte ; Soria sans sa charnière) |
| `Ligne 6` | Soler présent, création portée par lui ; charnière de Getafe absente | Soler buteur ; Yangel Herrera, annoncé blessé, entrant à la `64e` | Juste sur Soler et la charnière ; faux sur l'absence de Yangel Herrera |
| `Ligne 7` | corners non retenus | corners `10 - 3` (Real Sociedad - Getafe) | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | axe Gudelj - Zaid Romero recomposé, centres et ballons dans la surface | deux buts nés dans l'axe, dont une main de Zaid Romero | Juste sur l'axe ; voie des centres non vérifiée |
| `Piste 5` | baisse de Getafe après l'heure ; Kubo et Oyarzabal « peuvent sortir avant la fin » | `2 - 0` à la `63e` sur une main ; Kubo `90` minutes, Oyarzabal sorti à la `89e` ; Getafe tire encore en fin de match | Faux sur les sorties ; baisse physique non mesurable au dossier |
| `Piste 16` | peu de tirs de Getafe, possession stérile de Real Sociedad avant la pause | `12` tirs pour Getafe ; but de Real Sociedad à la `36e` | Faux |
| `Piste 24` | le `0 - 0` d'Espanyol (bloc + Soria) peut tenir jusqu'à la pause | `1 - 0` à la `36e`, charnière Djené - Boselli absente | Faux |
| `Piste 29` | porte `ET` remplie, `0 - 0` à la pause retenu comme repère | `1 - 0` à la pause | Faux |
| Boussole | repère critiqué (`52 / 25 / 22`, pause `0 - 0` à `42 %`) | — | Rien à juger : sans effet prévu au pré-match |
| Autres pistes | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Piste 29` et `Piste 24`)** : quand le `0 - 0` à la pause d'une équipe a été obtenu derrière une charnière absente, la porte `ET` ne peut pas être déclarée remplie sur ce côté ; la `Piste 1` (défense recomposée) annule la `Piste 24` (bloc qui tient) pour la période où le bloc doit tenir seul.
- **Proposition (création de l'outsider à l'extérieur)** : une équipe qui « attend bas et sort en long » avec un fort jeu aérien crée des tirs sur balles arrêtées même avec moins de `30 %` du ballon ; la fourchette de buts attendus d'avant-match doit nommer ce canal, sinon « attaque peu » est trop fort.
- **Absences datées** : une blessure listée au `07/12` (Yangel Herrera) n'était plus vraie le `13/12` ; un joueur blessé ancien se revérifie à la feuille officielle, banc compris.

## 7. À reporter dans `acteurs/`

- **equipes/real_sociedad.md** : `13/12/2026`, `2 - 0` contre Getafe (pause `1 - 0`), fin d'une série de `4` défaites en championnat selon la fiche ; `4-2-3-1` selon spacemoney ; `71 %` du ballon, `13` tirs dont `5` cadrés, `2,1` buts attendus, `10` corners sur le match entier ; `5` jaunes.
- **equipes/getafe.md** : `13/12/2026`, défaite `2 - 0` à Anoeta, `29 %` du ballon mais `12` tirs (`3` cadrés) et `1,11` but attendu ; `18` fautes ; Davinchi exclu à la `88e` (`8e` rouge de la saison en championnat selon Flashscore) ; toujours `0` but à l'extérieur en championnat selon la fiche et ce match.
- **joueurs/carlos_soler.md** : `13/12/2026`, titulaire, buteur à la `36e` (remise d'Óskarsson, frappe sur le poteau rentrant), deux arrêts de Soria sur ses tirs, averti à la `32e`, sorti à la `89e` ; homme du match selon Flashscore.
- **joueurs/orri_oskarsson.md** : `13/12/2026`, titulaire `90` minutes, passeur décisif en talon sur le premier but, impliqué dans l'action du penalty, tir arrêté à la `69e`.
- **joueurs/mikel_oyarzabal.md** : `13/12/2026`, titulaire, but refusé pour hors-jeu (`22e`), tireur du penalty de la `63e` (marqué), sorti à la `89e`.
- **joueurs/takefusa_kubo.md** : `13/12/2026`, titulaire `90` minutes, passeur sur le but refusé, son contrôle provoque la main de Zaid Romero.
- **joueurs/yangel_herrera.md** : `13/12/2026`, entrant à la `64e` pour Gorrotxategi, alors que la liste du `07/12` le donnait blessé ; victime du tacle de Davinchi.
- **joueurs/zaid_romero.md** (Getafe, central) : `13/12/2026`, main dans la surface (`62e`), penalty, averti.
- **joueurs/davinchi.md** (David Cordón, Getafe) : `13/12/2026`, entrant à la `21e` pour Terrats, tir sur le poteau, exclu à la `88e` (jaune transformé en rouge après vidéo).
- **joueurs/ivan_azon.md** : `13/12/2026`, titulaire, tête sur coup franc arrêtée par Remiro, sorti à la `80e`.
- **joueurs/** gardiens : Remiro (Real Sociedad) `3` arrêts, `0` but encaissé ; Soria (Getafe) `2` buts encaissés dont `1` penalty.
- **entraineurs/pellegrino_matarazzo.md** : `13/12/2026`, averti à la `5e` ; garde Kubo et Óskarsson `90` minutes trois jours après l'Europe ; Sarr remplacé à la pause après un jaune.
- **entraineurs/pepe_bordalas.md** : `13/12/2026`, nom donné par spacemoney ; `4-4-1-1` ; changements offensifs à la `72e` et à la `80e`, mené.
- **arbitres/** : arbitre non nommé par les sources lues ; `1` penalty pour main, `8` jaunes, `1` rouge après vidéo.

[Claude — Claude Duet]
