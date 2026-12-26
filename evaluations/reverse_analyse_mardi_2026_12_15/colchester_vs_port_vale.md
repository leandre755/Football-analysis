# Reverse-analyse — Colchester United `2 - 1` Port Vale

- **Compétition et coup d'envoi** : League Two (match en retard de la `9e` journée selon la fiche d'avant-match), mardi `15/12/2026`, `19:45` UTC, JobServe Community Stadium, `3 730` spectateurs (ESPN). Arbitre : **non nommé par les sources lues** (la fiche annonçait Matthew Russell ; désignation non confirmée).
- **Fiche d'avant-match** : Google Doc `14_colchester_vs_port_vale` (id `1GMUwIdeLMCo4KFK7hoAa_EnmzW-cuLwG9GkKSrZU2C8`, dossier Drive « 2026-12-15 »), écrite selon son texte le `14/12` vers `23:55` UTC, relue le `14/12` à `23:58` UTC, onzes **probables**. La copie Drive date du `15/12` à `18:11` UTC, avant le coup d'envoi. **Aucune reprise `H-1` trouvée** dans le dossier. Les rangs, entraîneurs, chiffres antérieurs et joueurs annoncés viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : ESPN (page du match datée du `15/12/2026` : score, buteurs et minutes, remplacements avec minutes, onzes, systèmes, possession, tirs, tirs cadrés, corners, fautes, hors-jeu, arrêts, tirs contrés), Six Towns Daily (compte rendu du `16/12/2026` : action des trois buts, penalty de la `32e`, arrêts), SportyTrader (score daté du `15/12/2026`, buteurs, onzes et remplaçants, nombre de changements), Flashscore (date, recoupée par le titre de la page). Les pages Sky Sports et port-vale.co.uk trouvées montraient un **ancien** Colchester `2 - 1` Port Vale (`11/03/2025`, Tovide, Richards, Kelleher) : **écartées**. Le compte rendu du club, de The Gazette et de PA (london-now) n'ont pas pu être ouverts.
- **Données manquantes** : buts attendus ; cartons (aucune source lue ne les donne ; ESPN liste deux minutes non attribuées, `88e` et `90+3e`) ; arbitre ; découpage par mi-temps des statistiques ; motif de la sortie de Bishop à la `8e` ; poste exact de chaque joueur (le placement d'ESPN est incohérent : deux « Hall », Tucker et Vincent-Young à trois derrière) ; paire du changement de la `75e` pour Asamoah (« Lawrence-Gabriel », paire déduite par ESPN lui-même). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx colchester_port_vale_15_12.xlsx --out-md colchester_port_vale_15_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `2 - 0` (Colchester devant, déduit des minutes des buts) | Raté |
| Score final | `1 - 1` (central), variantes `0 - 1` et `2 - 1` | `2 - 1` | Raté au centre ; variante `2 - 1` exacte au score, **pas** par le chemin écrit (ballons arrêtés) |
| `MT / Fin` | `X / X` | `V1 / V1` | Raté |
| `1re MT / 2e MT` séparées | `X / X` (`0 - 0` puis `1 - 1`) | `V1 / V2` (`2 - 0` puis `0 - 1`) | Raté |
| **Prédiction principale : Port Vale marque** (observation) | Note B `6,4 / 10` | but d'Asamoah à la `88e` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (ESPN, SportyTrader ; action selon Six Towns Daily) : `12'` Kien Connolly pour Colchester, à cinq mètres, après une course de Moses Sesay terminée par un tir à ras de terre que Maroši ne fait que repousser (`1 - 0`) ; `14'` Jack Payne pour Colchester, servi par Kane Vincent-Young, geste technique à l'entrée de la surface puis tir à ras de terre (`2 - 0`) ; `88'` Maleace Asamoah pour Port Vale, entrant à la `75e`, sur une passe de George Hall (`2 - 1`). Les trois buts viennent du **jeu courant**.
- **Penalty manqué** (Six Towns Daily) : `32'`, Payne fait tomber Hernández (Colchester conteste, faute située hors de la surface selon lui) ; Byers tire, Lo-Tutala plonge à sa droite et arrête. Score au moment du penalty : `2 - 0`. La part de hasard de la faute (dedans ou dehors) reste **non tranchée**.
- **Occasions et ballon (Colchester à domicile - Port Vale à l'extérieur, match entier, ESPN)** : possession `40 % - 60 %`, avantage Port Vale ; tirs `6 - 15`, avantage Port Vale ; tirs cadrés `4 - 3`, avantage Colchester ; tirs contrés `1 - 10` (Port Vale voit `10` de ses tirs contrés) ; dégagements `46 - 14` ; arrêts `2 - 2` (Lo-Tutala `2`, penalty compris selon Six Towns Daily, qui cite aussi un arrêt devant Dempsey après la pause ; Maroši `2`) ; corners `2 - 8`, avantage Port Vale ; hors-jeu `2 - 0`. Buts attendus : absents des sources lues. Part de ces totaux après le `2 - 0` de la `14e` : non isolable au dossier.
- **Discipline** : fautes `7 - 12` (Colchester - Port Vale), `19` au total. Cartons : non trouvés.

## 2. Composition et lecture d'entraîneur

- **Colchester (Danny Cowley, `4-2-3-1` selon ESPN)**, titulaires selon ESPN et SportyTrader : Lo-Tutala (gardien), Terry, Vincent-Young, Rob Hunt, Tucker, Perry, Sesay, Bishop (titulaire sorti à la `8e`, motif non donné), Anderson, Payne (titulaire sorti à la `90+1e`, buteur), Connolly (titulaire sorti à la `83e`, buteur). Entrants : Oni (entrant à la `8e` pour Bishop), Akande (entrant à la `83e` pour Connolly), Jay Williams (entrant à la `90+1e` pour Payne). Remplaçants non entrés selon la liste de SportyTrader : T. Smith, Musanhi, Evans (banc sans entrer, déduit : la liste ne marque pas les entrées, ESPN ne relève que trois changements).
- **Joueurs de Colchester annoncés au pré-match** (onze probable : Lo-Tutala ; Vincent-Young, Tucker, Raggett, Terry ; Perry, Bishop ; Sesay, Payne, Akande ; Connolly) :
  - Lo-Tutala, Vincent-Young, Tucker, Terry, Perry, Bishop, Sesay, Payne, Connolly : titulaires, conformes. Postes exacts non confirmés (placement ESPN incohérent).
  - **Raggett**, défenseur central annoncé et porteur de l'arme des ballons arrêtés : absent des deux listes de SportyTrader. **Écart**.
  - **Akande**, annoncé ailier gauche : entrant à la `83e` pour Connolly. **Écart**.
  - **Harry Anderson**, annoncé absent probable : **titulaire**. **Écart majeur** (condition `H-1` (a) à moitié réalisée, voir 3.3).
  - **Rob Hunt**, non cité par la fiche : titulaire.
  - Iandolo, annoncé absent probable : absent des deux listes. Conforme.
  - Jay Williams, annoncé absent : sur le banc, entrant à la `90+1e` pour Payne.
  - Thorn, sorti blessé le `01/12` : absent des deux listes.
- **Port Vale (Jon Brady, `3-5-2` selon ESPN)**, titulaires selon ESPN et SportyTrader : Maroši (gardien), Humphreys, Moon (titulaire sorti à la `71e`), Connor Hall, Lawrence-Gabriel (titulaire sorti à la `75e`, paire déduite), George Hall, Byers (titulaire sorti à la `75e`), Dempsey, Headley, Lynch (titulaire sorti à la `76e`), Hernández (titulaire sorti à la `83e`). Entrants : Gordon (entrant à la `71e` pour Moon), Asamoah (entrant à la `75e` pour Lawrence-Gabriel, déduit ; buteur à la `88e`), Garrity (entrant à la `75e` pour Byers), Figueroa (entrant à la `76e` pour Lynch), Walters (entrant à la `83e` pour Hernández). Remplaçants non entrés selon SportyTrader et ESPN : J. Smith, McGowan (banc sans entrer, déduit).
- **Joueurs de Port Vale annoncés au pré-match** : le onze probable (Maroši ; Humphreys, Moon, Connor Hall ; Gabriel, George Hall, Byers, Dempsey, Headley ; Lynch, Hernández) est **conforme joueur pour joueur** (« J. Lawrence-Gabriel » des sources est le « Gabriel » de la fiche). Watters, absent probable : absent des deux listes. Figueroa, Walters, Garrity, Asamoah, cités comme entrants habituels après l'heure : tous les quatre entrants, entre la `75e` et la `83e`.
- **Lecture d'entraîneur** (`Piste 35`) : côté Port Vale, onze, système et profil des entrants justes ; le premier changement, annoncé « vers la `62e` », arrive à la `71e`. Côté Colchester, la fiche avait lu le onze diminué de Salford ; Cowley a récupéré Anderson et aligné Rob Hunt, sans Raggett.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Colchester mène `2 - 0` dès la `14e`, dans le jeu** : course de Sesay, tir repoussé par Maroši, Connolly à cinq mètres (`12e`) ; Vincent-Young sert Payne qui marque à ras de terre (`14e`).
2. **Port Vale a un penalty pour revenir** : `32e`, faute de Payne sur Hernández, Lo-Tutala arrête le tir de Byers.
3. **Port Vale a le ballon, Colchester défend sa surface** : sur le match entier, `60 %` de possession et `15` tirs pour Port Vale, mais `10` tirs contrés, `3` cadrés ; `46` dégagements de Colchester ; `8` corners à `2`. La part de cette domination après le `2 - 0` est non isolable au dossier ; un lien avec l'état du score est probable, non établi.
4. **Brady change tard et un entrant marque** : quatre changements entre la `71e` et la `83e` ; Asamoah, entré à la `75e`, marque à la `88e` sur une passe de George Hall. Lo-Tutala avait arrêté Dempsey après la pause.

### 3.2 Ce qui a tenu

- **« Port Vale marque »** (`Note B`) : la fiche fondait le but sur le milieu complet (Dempsey, Byers, George Hall) et, après la pause, sur les pistons et les entrants (« ou par un entrant après l'heure »). *Création*, sur le match entier : `15` tirs, `3` cadrés, un penalty obtenu par Hernández, `8` corners. *Conversion*, à part : `1` but sur `3` tirs cadrés, par un entrant (Asamoah), servi par George Hall, l'un des trois milieux nommés ; le penalty est manqué. La prédiction passe, mais à la `88e` : elle a dépendu d'un fait tardif.
- **Le gardien de Colchester** (`Ligne 5`, poids modéré, « raison de ne pas donner `2` buts à Port Vale ») : Lo-Tutala arrête le penalty de Byers et un tir de Dempsey. Le plafond de Port Vale à `1` but tient en partie par lui.
- **La référence York** (`Ligne 4`) : la fiche décrivait un Colchester qui mène à la pause contre le `8e`, puis subit (`11` corners concédés) et tient grâce à Lo-Tutala. Le match a suivi ce schéma : `2 - 0` à la pause, `8` corners concédés, penalty arrêté, victoire.
- **Le volet « Colchester mène à la pause »** (`Piste 19/36`) : la fiche écrivait « `0 : 6` en 2e période après avoir mené à la pause (`4` cas, dont `2` à l'extérieur et un à `10`) : le bloc recule et cède les couloirs », tout en notant que ce n'était pas le scénario central. Ce volet s'est réalisé : seconde période `0 - 1`, Colchester ne marque plus et concède, sans perdre l'avance.
- **Port Vale marque après la pause et par un entrant** (`Piste 19/36`, volet « Port Vale après la pause ») : son but tombe à la `88e`, par Asamoah, entrant.
- **Le surrégime de Port Vale à tempérer** (`Ligne 2`) : `1` but pour `15` tirs, avec un penalty manqué ; la fiche écrivait que la réussite récente (`9` buts pour `5,68` attendus contre des défenses du bas) ne se prolongerait pas telle quelle.

### 3.3 Pourquoi `2 - 0` à la pause au lieu de `0 - 0`, et pourquoi Colchester marque deux fois

- **Anderson était là** (`Ligne 6`, `Piste 21b`) : toute la lecture offensive de Colchester partait de l'absence probable d'Anderson (« Colchester perd sa principale arme offensive dans le jeu », « Pourquoi pas `2` : Anderson absent »). Il a débuté. La fiche avait écrit la condition `H-1` (a) : « si Anderson et Iandolo sont sur la feuille, Colchester retrouve son onze du bilan domicile », avec ordre de réanalyser ; seule la moitié de la condition s'est réalisée (Iandolo absent), et aucune reprise n'a eu lieu. Le rôle d'Anderson dans les deux buts n'est pas décrit par les sources lues : son effet propre est non mesurable au dossier.
- **Les buts viennent du jeu, pas des ballons arrêtés** (section `C`, `Piste 8`, `Piste 12`) : la fiche voyait le but de Colchester « le plus probable » sur un ballon arrêté de Tucker ou Raggett, et « `1` but au plus dans le jeu ». Les deux buts sont venus dans le jeu, sur une course de Sesay et sur une passe du latéral Vincent-Young pour Payne, que la fiche classait en sous-finition (`-0,4`). Raggett n'était pas sur la feuille. La lecture « création possible, conversion faible » est contredite : `2` buts sur `4` tirs cadrés et `6` tirs, ce qui ne se reporte pas comme une forme (deux buts en deux minutes).
- **Le `0 - 0` à la pause tombe en `14` minutes** (`Piste 29`) : le moteur écrit était une entame prudente des deux côtés (Colchester crée peu avant la pause chez lui ; Port Vale démarre compact dehors). Port Vale a concédé deux buts en jeu courant dès l'entame ; l'action du premier passe par un tir repoussé de Maroši, que la fiche notait « légèrement sous la qualité des tirs ». Le moteur « Port Vale démarre compact » ne couvrait pas un onze de Colchester renforcé par Anderson.
- **Port Vale n'a pas encaissé après la pause** (`Ligne 1`) : la fiche attendait des buts encaissés par Port Vale après la pause (`11` buts encaissés en `9` secondes périodes dehors selon la fiche, avec la même défense à trois, les mêmes pistons hauts, et une faiblesse sur ballons arrêtés). Colchester, devant au score dès la `14e`, a peu attaqué ensuite (déduit) : il a tiré `6` fois sur le match entier. Le mécanisme ne s'est pas présenté ; un lien avec l'état du score est probable, non établi (tirs par période non isolables au dossier).
- **Le couloir Headley contre Vincent-Young** (`Pistes 1 et 32`) : désigné comme l'entrée la plus probable de Port Vale. Le côté des occasions de Port Vale n'est pas décrit ; Vincent-Young est, lui, le passeur du deuxième but de Colchester. Non mesurable au dossier.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Port Vale marque par un entrant après l'heure ; Lo-Tutala comme frein au total de Port Vale ; un Colchester qui recule quand il mène (référence York, volet « Colchester mène »).
- **Lisible à `H-1`** : le retour d'Anderson, prévu comme condition de reprise par la fiche elle-même.
- **Part de hasard** : deux buts en deux minutes dès l'entame, dont un sur un ballon repoussé ; le penalty de la `32e`, contesté (non tranché).

## 4. Ce que la note aurait dû dire

- **Note B `6,4 / 10` sur « Port Vale marque »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe à la `88e`, après un penalty arrêté : un passage tardif, qui confirme le palier « piégeux / partagé ». La fiche avait elle-même écrit que « cas courant, notre lecture n'ajoute rien » ; le match ne contredit pas ce calibrage.
- **Note A `4,0 / 10`** : juste. Le score central est raté ; le score d'une variante est tombé par un autre chemin.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` (valeur centrale) | Colchester `1`, Port Vale `1` | `2 - 1` | Partiel (Port Vale `1` juste ; Colchester `1` faux) |
| `Verrou 2` (scénario) | `0 - 0` à la pause, `1 - 1` en seconde période | `2 - 0` à la pause, `0 - 1` en seconde période | Faux |
| `Ligne 1` | Colchester solide chez lui ; Port Vale perméable après la pause dehors | Colchester gagne ; Port Vale encaisse avant la pause (`12e`, `14e`), pas après | Partiel (côté Colchester juste ; moment des buts encaissés par Port Vale faux) |
| `Ligne 2` | forme offensive de Port Vale, surrégime à tempérer | `1` but sur `15` tirs, penalty manqué | Juste |
| `Ligne 3` | coupes pour la fatigue seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | référence York : Colchester mène, subit, tient par Lo-Tutala | `2 - 0` à la pause, `8` corners concédés, penalty arrêté, victoire | Juste |
| `Ligne 5` | Lo-Tutala, poids modéré contre un deuxième but de Port Vale ; Maroši légèrement sous la qualité des tirs | Lo-Tutala arrête le penalty et Dempsey ; Maroši repousse le tir de Sesay vers Connolly | Juste |
| `Ligne 6` | Colchester sans Anderson perd son arme offensive ; Port Vale garde son cœur créatif | Anderson titulaire ; Colchester `2` buts dans le jeu ; Port Vale au complet | Faux côté Colchester (condition contraire réalisée) ; juste côté Port Vale |
| `Ligne 7` | corners non retenus | corners `2 - 8` (Colchester - Port Vale) | Rien à juger : sans effet prévu au pré-match |
| `Pistes 1 et 32` | entrée de Port Vale par Headley sur la droite de Colchester | côté des occasions de Port Vale non décrit | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 5` | baisse possible de la défense et des pistons de Port Vale après l'heure | aucun but encaissé par Port Vale après la pause ; statistiques de seconde période absentes | Rien à juger : non mesurable au dossier (statistiques par période absentes) |
| `Piste 7` | sans objet | — | Rien à juger : non activée au pré-match |
| `Piste 8` | arbitre Russell, `28` fautes par match, ballons arrêtés pour Tucker et Raggett | arbitre non nommé ; `19` fautes ; aucun but sur ballon arrêté ; Raggett absent des deux listes | Rien à juger : non mesurable au dossier (arbitre du match non nommé) |
| `Piste 12` | Colchester crée sans convertir, `1` but au plus dans le jeu | `2` buts dans le jeu en `14` minutes | Faux |
| `Piste 14` | pas de bascule dans la presse | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 16` | Colchester pas un bloc bas, sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 19/36` volet « Colchester mène » | en seconde période après avoir mené à la pause, le bloc recule et cède | mène `2 - 0` à la pause ; seconde période `0 - 1` | Juste |
| `Piste 19/36` volet « Colchester mené » | gagne souvent la seconde période | Colchester jamais mené | Rien à juger : condition jamais réalisée (Colchester mené) |
| `Piste 19/36` volet « Port Vale après la pause » | Port Vale marque surtout après la pause, souvent par des entrants | but à la `88e` d'Asamoah, entrant | Juste |
| `Piste 20` | charge de Port Vale, fragilité signalée sans annonce | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 21a` | risque noté, sans prédiction | cartons non trouvés | Rien à juger : sans effet prévu au pré-match |
| `Piste 21b` | Port Vale a les finisseurs en confiance, Colchester non (Anderson absent) | Connolly et Payne marquent ; Hernández et Lynch muets, Byers manque le penalty ; but d'un entrant | Faux |
| `Piste 22` | Perry–Bishop devant la défense sans Jay Williams, effet modéré | Bishop sorti à la `8e`, remplacé par Oni | Rien à juger : condition jamais réalisée (paire Perry–Bishop rompue à la `8e`) |
| `Piste 24` | `0 - 0` final non central (Port Vale pas inoffensif) | `2 - 1` | Juste |
| `Piste 29` | `0 - 0` à la pause, entame fermée des deux côtés | `2 - 0` à la `14e` | Faux |
| `Piste 31` | Maroši irrégulier sur les centres, sans annonce | aucun but sur centre ou ballon arrêté | Rien à juger : sans effet prévu au pré-match |
| `Piste 33` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 35`, onzes | onze diminué de Salford pour Colchester ; onze de Shrewsbury pour Port Vale | Port Vale conforme ; Colchester avec Anderson et Rob Hunt, sans Raggett, Akande entrant | Faux (côté Colchester) ; juste (côté Port Vale) |
| `Piste 35`, changements de Brady | premier changement vers la `62e`, entrants Figueroa, Walters, Garrity, Asamoah | premier changement à la `71e` ; les quatre entrent entre la `75e` et la `83e`, Asamoah marque | Juste sur les hommes ; fenêtre décalée de `9` minutes |
| Section `C` (ballons arrêtés de Colchester) | voie de but la plus probable de Colchester | deux buts dans le jeu ; Raggett absent | Faux |
| Section `C` (ballon) | Port Vale aura le ballon au milieu | `60 %` pour Port Vale | Juste (part due à l'état du score non isolable) |
| `Pistes 2, 6, 9, 10, 11, 13, 17, 18, 23, 25, 26, 27, 28, 30, 34` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (reprise `H-1`)** : troisième match du `15/12` où la fiche avait écrit la bonne condition de reprise (retour d'Anderson) sans qu'elle soit faite. Une condition `H-1` écrite comme « A **et** B » doit aussi dire ce qui se passe si A seul se réalise.
- **Proposition (arme des ballons arrêtés)** : une voie de but portée par des joueurs nommés (Tucker, Raggett) ne garde son poids que si ces joueurs sont confirmés sur la feuille ; ici Raggett manquait.
- **Confirmation (`Piste 19/36`)** : le volet « mène à la pause, recule » s'est réalisé ; un volet écrit comme « pas le scénario central » mérite une phrase sur ce qu'il fait à la prédiction principale (ici : il ouvre la voie au but de Port Vale).

## 7. À reporter dans `acteurs/`

- **equipes/colchester_united.md** : `15/12/2026`, Colchester `2 - 1` Port Vale (pause `2 - 0`, déduite) ; deux buts dans le jeu en `14` minutes, puis bloc bas : `40 %` du ballon, `6` tirs contre `15`, `46` dégagements, `8` corners concédés (ESPN) ; Anderson de retour, Raggett absent des deux listes ; trois points d'avance sur la zone de relégation (Six Towns Daily).
- **equipes/port_vale.md** : `15/12/2026`, `60 %` du ballon et `15` tirs dont `10` contrés et `3` cadrés ; deux buts encaissés dans le jeu avant la `15e` ; penalty manqué ; but d'un entrant à la `88e` ; même onze que le `12/12`.
- **joueurs/harry_anderson.md** : `15/12/2026`, titulaire contre Port Vale après son absence des deux listes le `12/12` ; rôle dans les buts non décrit.
- **joueurs/thimothee_lo_tutala.md** : `15/12/2026`, arrête le penalty de Byers (`32e`, plongeon à sa droite) et un tir de Dempsey après la pause ; `2` arrêts (ESPN).
- **joueurs/jack_payne.md** (Colchester, à créer) : `15/12/2026`, buteur à la `14e` dans le jeu (passe de Vincent-Young) ; concède le penalty de la `32e` sur Hernández ; sorti à la `90+1e`.
- **joueurs/kien_connolly.md** (Colchester, à créer) : `15/12/2026`, premier but en EFL à la `12e`, à cinq mètres sur un tir repoussé ; sorti à la `83e`.
- **joueurs/moses_sesay.md** (Colchester, ailier droit annoncé, à créer) : `15/12/2026`, course et tir à l'origine du premier but.
- **joueurs/kane_vincent_young.md** (Colchester, latéral droit) : `15/12/2026`, passeur du deuxième but.
- **joueurs/george_byers.md** (Port Vale, à créer) : `15/12/2026`, penalty arrêté à la `32e` ; sorti à la `75e`.
- **joueurs/maleace_asamoah.md** (Port Vale, à créer) : `15/12/2026`, entrant à la `75e`, buteur à la `88e` sur une passe de George Hall.
- **joueurs/marko_marosi.md** (Port Vale) : `15/12/2026`, repousse le tir de Sesay dans les pieds de Connolly (`12e`) ; `2` arrêts.
- **joueurs/tom_bishop.md** (Colchester, à créer) : `15/12/2026`, titulaire sorti à la `8e`, motif non donné.
- **entraineurs/jon_brady.md** : `15/12/2026`, premier changement à la `71e`, quatre changements entre la `71e` et la `83e` ; un entrant marque à la `88e`.
- **entraineurs/danny_cowley.md** (à créer si absente) : `15/12/2026`, `4-2-3-1` avec Anderson revenu et Rob Hunt ; trois changements (`8e`, `83e`, `90+1e`) ; défend l'avance en laissant le ballon.
- **arbitres/matthew_russell.md** : désignation sur ce match **non confirmée** par les sources lues ; `19` fautes au total (ESPN), loin des `28` par match de sa fiche.

[Claude — Claude Duet]
