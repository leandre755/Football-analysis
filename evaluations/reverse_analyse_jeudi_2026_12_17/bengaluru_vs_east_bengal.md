# Reverse-analyse — Bengaluru FC `3 - 3` East Bengal FC

- **Compétition et coup d'envoi** : Indian Super League `2026-27`, jeudi `17/12/2026`, `14:00` UTC selon la fiche d'avant-match, Sree Kanteerava Stadium (Bangalore). Arbitre : non nommé par les sources lues.
- **Fiche d'avant-match** : `analyses/2026-12-17/championnats/01_bengaluru_fc_vs_east_bengal_fc.md` (listes du pack, aucune reprise `H-1` datée avant le coup d'envoi ; la fiche posait des conditions `H-1` sans les vérifier). Les rangs, entraîneurs, chiffres de saison et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : ESPN, page des statistiques joueurs du match (`17/12/2026`, `3 - 3` : compositions, systèmes, entrants et minutes d'entrée, tirs, cadrés, fautes et arrêts par joueur), Khel Now (compte rendu, notes des joueurs, points clés : buts, passeurs, actions, sorties, cartons, arrêts nommés), ThePrint (dépêche PTI du `17/12` : buts et actions, cartons de fin de match).
- **Données manquantes** : possession, corners, buts attendus et grosses occasions absents des sources lues ; tirs, cadrés, fautes et arrêts ne sont pas donnés en totaux d'équipe et sont **déduits** de la somme des lignes joueurs de la page ESPN (tirs `16 - 5`, cadrés `7 - 4`, fautes `6 - 8`, arrêts Gurpreet `1`, Lachenpa `5`), avec une incohérence non réconciliée (Lachenpa compté face à `8` tirs cadrés, Bengaluru crédité de `7`). Joueurs remplacés : seules les paires Jeakson – Anwar Ali et Bipin – Lalhlansanga sont écrites (Khel Now) ; les autres sont déduites ou non tranchées. Shivaldo Singh est donné entrant à la pause par les notes de Khel Now mais absent des entrants d'ESPN : statut **non tranché**. Minute de la sortie de Jeakson : `35e` (points clés Khel Now) ou entrée d'Anwar Ali à la `36e` (ESPN). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx bengaluru_east_bengal_17_12.xlsx --out-md bengaluru_east_bengal_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 1` | `2 - 3` (East Bengal devant) | Raté |
| Score final | `2 - 1` (central), variante `2 - 0` | `3 - 3` | Raté |
| `MT / Fin` | `X / V1` | `V2 / X` | Raté |
| `1re MT / 2e MT` séparées | `X / V1` (`1 - 1` puis `1 - 0`) | `V2 / V1` (`2 - 3` puis `1 - 0`) | Raté (seconde période exacte) |
| **Prédiction principale : Bengaluru ne perd pas** | Note B `7,0 / 10` | match nul `3 - 3`, égalisation à la `71e` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (Khel Now, ThePrint ; score recalculé à chaque but) : `15'` Mihailo Perović pour Bengaluru (`1 - 0`), servi par Fanai après une perte de balle de Jeakson Singh au milieu ; `23'` Dani Ramírez pour East Bengal (`1 - 1`), après une récupération de Mohammed Asif Khan, frappe à travers plusieurs joueurs ; `29'` Raynier Fernandes (`1 - 2`), action lancée par une récupération d'Asif sur Fanai près de la ligne de but, passe de Zwoliński (points clés Khel Now) ; `37'` Asif Khan (`1 - 3`), ballon traînant après un corner ; `45'` Vinith Venkatesh pour Bengaluru (`2 - 3`), frappe en diagonale après une relance manquée de Sandip Mandi et une intervention de Perović ; `71'` Perović de la tête sur un centre de Borja Martínez (`3 - 3`). Aucun penalty mentionné par les sources lues.
- **Occasions et ballon (Bengaluru à domicile - East Bengal à l'extérieur, match entier)** : tirs `16 - 5` et tirs cadrés `7 - 4` (déduits des lignes ESPN), avantage Bengaluru ; arrêts : Gurpreet `1`, Lachenpa `5` (déduits) ; Lachenpa arrête De Iriondo à la `56e` et, vers la `84e`, Ryan Williams, Chinglensana et Borja (Khel Now). Possession, corners, buts attendus et grosses occasions : absents des sources lues. Part de ces totaux par mi-temps : non isolable au dossier.
- **Discipline** : `4` jaunes dans les dix dernières minutes (points clés Khel Now) : Koch et Živulić après une échauffourée dans le temps additionnel (ThePrint), Lalchungnunga et Ashique Kuruniyan (notes Khel Now) ; `0` rouge mentionné. Fautes `6 - 8` (déduites des lignes ESPN).
- **Blessure** : Asif Khan sorti blessé à la `53e` (points clés Khel Now).

## 2. Composition et lecture d'entraîneur

- **Bengaluru (Pep Muñoz, `4-1-4-1` selon ESPN)**, titulaires selon ESPN : Gurpreet Singh Sandhu (gardien) ; Roshan Singh, Ricky Meetei, Chinglensana Singh, Menno Koch ; Vinith Venkatesh (buteur à la `45e`), Fanai, De Iriondo ; Perović (doublé), Borja Martínez, Ryan Williams. Entrants selon ESPN : Soham Varshneya (entrant à la `45e`, pour Meetei, sorti à la pause selon Khel Now : paire déduite), Ashique Kuruniyan (entrant à la `64e`), Suresh Singh Wangjam (entrant à la `77e`), Monirul Molla (entrant à la `89e`) ; joueurs remplacés par Ashique, Wangjam et Molla non donnés.
- **Joueurs de Bengaluru annoncés au pré-match** : Gurpreet, Koch, Chinglensana, Fanai, De Iriondo, Borja, Ryan Williams (« sûrs ») : titulaires, conformes ; Embalo (« probable », troisième central du trio) : ni titulaire ni entrant ; banc non lu ; Shivaldo Singh (« probable » piston) : non titulaire, entrant à la pause selon Khel Now, absent des entrants d'ESPN (non tranché) ; Ashique Kuruniyan (« probable » piston) : entrant à la `64e` ; Soham Varshneya (« probable » meneur) : entrant à la `45e` ; Perović et Vinith (« sur le banc » selon la fiche, `Ligne 6`) : titulaires ; Chhetri (banc) : ni titulaire ni entrant ; banc non lu ; Roshan Singh et Haobam Meetei (remplaçants de la liste du pack) : Roshan titulaire ; « Ricky Meetei » titulaire selon ESPN, identité avec Haobam Meetei **non tranchée** ; Wangjam (entrées défensives vers la `60e`) : entrant à la `77e` ; Mihailo Perović (entrées de la `60e`) : titulaire. **Système** : `4-1-4-1` (ESPN), pas le `3-4-2-1` des deux derniers matchs ; c'est l'« inconnu » écrit par la fiche (« un éventuel retour au `4-3-3` à domicile, comme lors des `3` réceptions »).
- **East Bengal (Antonio López Habas, `3-5-2` selon ESPN, « défense à trois » selon Khel Now)**, titulaires selon ESPN : Lachenpa (gardien) ; Lalchungnunga, Mandi, Živulić, Jay Gupta ; Ramírez (buteur à la `23e`), Asif Khan (titulaire sorti blessé à la `53e`, buteur à la `37e`), Jeakson Singh (titulaire sorti vers la `35e`-`36e`), Raynier Fernandes (buteur à la `29e`) ; Zwoliński, Bipin Singh (titulaire sorti à la `83e`). Entrants : Anwar Ali (entrant à la `36e` pour Jeakson), Danish Farooq (entrant à la `54e`, pour Asif : paire déduite des minutes), Hardik Bhatt (entrant à la `83e`, joueur remplacé non donné), David Lalhlansanga (entrant à la `83e` pour Bipin).
- **Joueurs d'East Bengal annoncés au pré-match** : Ramírez, Jay Gupta, Jeakson, Bipin, Lalchungnunga (« sûrs ») : titulaires, conformes ; Lachenpa (« probable ») : titulaire ; Mandi (sorti blessé le `13/12`) : titulaire ; Rohit Kumar (sorti blessé le `13/12`) : ni titulaire ni entrant ; banc non lu ; Živulić (cité blessé le `04/12`) : titulaire ; Anwar Ali (cité blessé le `04/12`) : entrant à la `36e` ; Danish Farooq : entrant à la `54e` ; Loba (blessé) et Rashid (absent des listes du pack) : ni titulaires ni entrants ; banc non lu ; Zwoliński (« titulaire à Mumbai », remplaçant listé) : titulaire ; Lalhlansanga (pointe de la liste du pack) : entrant à la `83e` ; Hardik Bhatt : entrant à la `83e` ; **Mohammed Asif Khan**, titulaire, buteur et impliqué dans les trois buts selon Khel Now, n'est cité nulle part dans la fiche.
- **Lecture d'entraîneur** (`Piste 35`) : côté Bengaluru, les « sûrs » sont tous là, mais la structure « probable » (trio Koch – Chinglensana – Embalo, deux pistons, Soham derrière la pointe) n'a pas été alignée : défense à quatre avec Roshan et Meetei, Perović et Vinith titulaires. La fiche avait écrit la règle : « si Bengaluru perd un de ses trois centraux ou son gardien, réécrire l'analyse » ; la condition s'est réalisée, la réécriture n'a pas eu lieu (onze connu au coup d'envoi seulement). Côté East Bengal, l'axe annoncé « touché » a joué avec Mandi et Živulić ; la `Piste 33` (retour au `4-4-2`) ne s'est pas produite. Premier changement de Muñoz à la pause (Soham), et non vers la `60e` comme d'habitude selon la fiche : il était mené `2 - 3`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Bengaluru ouvre à la `15e`** sur une perte de balle de Jeakson au milieu, Fanai lance Perović.
2. **Trois buts d'East Bengal entre la `23e` et la `37e`** : deux récupérations d'Asif Khan (dont une sur Fanai près de la ligne de but) mènent aux buts de Ramírez et de Raynier, puis Asif reprend un ballon traînant après un corner. Jeakson sort entre-temps (`35e`-`36e`).
3. **Vinith réduit l'écart à la `45e`** sur une relance manquée de Mandi : `2 - 3` à la pause.
4. **Seconde période** : Soham entre à la pause, Ashique à la `64e` ; Asif sort blessé à la `53e`. Perović égalise de la tête à la `71e` sur un centre de Borja. Vers la `84e`, Lachenpa arrête Ryan Williams, Chinglensana et Borja. Sur le match entier, `16` tirs pour Bengaluru contre `5` pour East Bengal (déduits) ; part de la seconde période non isolable au dossier.

### 3.2 Ce qui a tenu

- **Bengaluru ne perd pas** (`Note B`, `Lignes 1, 2, 4`) : la fiche fondait l'événement sur l'invincibilité de l'effectif de la saison et sur une seconde période fermée. Le résultat passe, mais par un retour : Bengaluru est mené de la `29e` à la `71e`, dont `1 - 3` de la `37e` à la `45e`. Le pilier « trio et gardien qui ferment » n'était pas aligné (défense à quatre, sans Embalo) ; c'est l'autre moteur écrit qui a porté l'événement : « il est revenu les deux fois où il était mené à la pause ».
- **La seconde période fermée** (`Piste 13`, Bengaluru) : `0` but encaissé après la pause, comme dans ses `7` matchs précédents selon la fiche (`7 : 0`). Le moteur écrit (trio défensif, Gurpreet, entrées défensives vers la `60e` en menant) n'était pas présent : défense à quatre, Bengaluru mené, entrées offensives. East Bengal, lui, a perdu Asif Khan à la `53e`, son joueur le plus décisif du jour, et n'a plus marqué ; la part de cette sortie dans la fermeture est non tranchée.
- **La réaction de Bengaluru mené à la pause** (`Piste 19/36`) : mené `2 - 3`, Bengaluru marque `1` but après le repos et égalise, comme contre SC Delhi et Northeast selon la fiche. *Création*, sur le match entier : `16` tirs, `7` cadrés (déduits). *Conversion*, à part : `3` buts, dont un doublé de Perović et un but de Vinith, deux joueurs que la fiche plaçait sur le banc ; Lachenpa fait `5` arrêts (déduit), dont trois vers la `84e`.
- **La perte de balle d'East Bengal au milieu** (`Piste 22`) : la fiche annonçait des pertes de balle au milieu d'East Bengal sans Rashid ni Rohit Kumar, avec Jeakson seul ou associé à Raynier. Le premier but naît d'une perte de balle de Jeakson au milieu.
- **Les buts d'East Bengal entre la `16e` et la `30e`** (`Piste 13`, East Bengal) et **le refus du `0 - 0` à la pause** (`Piste 29`) : `23e` et `29e` dans la fenêtre annoncée, puis `37e` ; `5` buts avant la pause.
- **Le plafond de Bengaluru** (`Verrou 1`, `3`) : `3` buts.

### 3.3 Pourquoi `2 - 3` à la pause et `3 - 3` au lieu de `1 - 1` et `2 - 1`

- **La défense annoncée n'a pas joué** : toute la lecture défensive de Bengaluru reposait sur le trio Koch – Chinglensana – Embalo installé depuis le `04/12` (`2` victoires) et sur ses pistons. Muñoz a aligné une défense à quatre (Roshan, Meetei, Chinglensana, Koch), sans Embalo, avec un milieu à trois. La fiche avait posé la condition (a) et la consigne de réécriture, mais la fiche est restée sans reprise `H-1`, faute de onze avant le coup d'envoi. Bengaluru encaisse `3` buts en `14` minutes, contre `5` en `7` matchs avant ce match selon la fiche. Le lien entre le changement de structure et les trois buts est probable, non établi : deux buts naissent de récupérations d'Asif Khan (dont une sur Fanai, présent dans les deux structures) et un d'un corner.
- **Un joueur non lu a fait le match** : Asif Khan, titulaire, buteur, impliqué dans les trois buts selon Khel Now, n'apparaît pas dans la fiche ; la liste d'East Bengal du pack « ne correspond à aucun des `7` onzes » (fiche), et le onze réel non plus. La fiche voyait la création d'East Bengal passer par Ramírez qui « décroche et sert les appels » ; elle est passée par les récupérations d'Asif et par un corner, Ramírez marquant lui-même.
- **Le plafond d'East Bengal** (`Verrou 1`, `1` but, « pourquoi pas `2` ? Bengaluru n'a encaissé `2` buts qu'une fois cette saison ») : `3` buts. *Création* d'East Bengal sur le match entier : `5` tirs, `4` cadrés (déduits). *Conversion* : `3` buts sur `4` tirs cadrés face à Gurpreet, noté `5,5` par Khel Now (« manquait d'autorité »). Le plafond reposait sur la tenue défensive de Bengaluru et sur l'absence de Loba ; la première n'était pas alignée, et la conversion d'East Bengal est venue de buteurs non lus (Raynier, Asif).
- **Le gardien de Bengaluru** (`Ligne 5`) : la fiche le donnait « solide sans surrégime » (`+0,97` sur `5` matchs) ; `3` buts encaissés sur `4` tirs cadrés subis (déduit), un seul arrêt. Les buts attendus cadrés manquent pour juger la qualité de ces tirs.
- **La gestion d'East Bengal menant à la pause** (`Piste 19/36`) : la fiche relevait `3 : 0` après la pause sur ses `3` déplacements menés à la pause (gestion) ; il concède l'égalisation à la `71e`. La sortie d'Asif Khan à la `53e` et la pression finale de Bengaluru (trois arrêts vers la `84e`) disent un repli subi plus qu'une gestion maîtrisée ; possession absente, repli non mesurable.
- **Le but de seconde période venait « du banc »** (`Verrou 2`) : la fiche le donnait à Perović, Vinith ou Chhetri entrants ; Perović a marqué, mais titulaire. La seconde période `1 - 0` est exacte, par un autre chemin.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Bengaluru qui revient et ne perd pas, la seconde période sans but encaissé, des buts d'East Bengal dans la demi-heure, la perte de balle au milieu d'East Bengal, le refus du `0 - 0` à la pause.
- **Lisible au coup d'envoi seulement** : la défense à quatre de Bengaluru sans Embalo et le onze d'East Bengal avec Asif Khan ; la fiche avait prévu la réécriture, sans pouvoir la faire.
- **Hasard ou non tranché** : la conversion d'East Bengal (`3` buts sur `4` tirs cadrés), la blessure d'Asif à la `53e`, l'action exacte des récupérations, les remplacements non appariés.

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « Bengaluru ne perd pas »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5), mais l'événement a dépendu d'un fait tardif (égalisation à la `71e`) et Bengaluru a été mené pendant `42` minutes. La fiche n'a retiré aucun point pour l'inconnue des compositions (« touchent peu “ne perd pas” ») alors que sa principale cause positive (`+1,0`) reposait sur un trio défensif nommé ; ce match montre ce que coûte cette inconnue quand le trio ne joue pas.
- **Note A `5,0 / 10`** : le `3 - 3` sort du score central et de la variante (`2 - 1`, `2 - 0`), comme du voisinage écrit (« `2 - 1`, `1 - 1`, `2 - 0` voisins ») ; résultat compatible avec une lisibilité faible, sans recalibrage sur un seul match.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Bengaluru | plancher `1`, central `2`, plafond `3` | `3` buts | Juste (au plafond) |
| `Verrou 1`, East Bengal | plancher `0`, central et plafond `1` | `3` buts | Faux |
| `Verrou 2` (rythme) | `1 - 1` à la pause, `1 - 0` en seconde période | `2 - 3` à la pause, `1 - 0` en seconde période | Faux sur la pause ; seconde période exacte |
| `Lignes 1, 2, 4` | Bengaluru favori ; East Bengal `0` point contre la moitié haute | nul `3 - 3` ; premier point d'East Bengal contre la moitié haute | Partiel (Bengaluru ne perd pas ; écart nul) |
| `Ligne 3` | séparation des saisons | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 5`, Gurpreet | solide sans surrégime | `3` buts sur `4` tirs cadrés, `1` arrêt (déduits) | Faux |
| `Ligne 5`, Lachenpa | léger surrégime, sans alerte | `3` buts, `5` arrêts (déduits), trois arrêts vers la `84e` | Rien à juger : sans effet prévu au pré-match |
| `Ligne 6` | producteurs de Bengaluru alignés, Chhetri, Perović et Vinith au banc ; East Bengal garde Ramírez, perd Loba, axe touché | producteurs titulaires, mais Perović et Vinith titulaires ; Ramírez titulaire et buteur ; Mandi et Živulić titulaires | Partiel (juste sur Ramírez et les producteurs ; faux sur Perović, Vinith et l'axe d'East Bengal) |
| `Ligne 7` | corners neutres, sans siège attendu | corners absents des sources lues | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | charnière d'East Bengal partiellement inédite, occasions concédées | Mandi titulaire, relance manquée au but de la `45e` ; `3` buts encaissés ; grosses occasions absentes | Juste sur les buts concédés (grosses occasions non mesurables au dossier) |
| `Piste 5` | baisse de la ligne défensive d'East Bengal après l'heure | but encaissé à la `71e`, trois arrêts de Lachenpa vers la `84e` ; fatigue non mesurée | Partiel (but après l'heure ; cause fatigue non mesurable au dossier) |
| `Piste 13`, Bengaluru | `0` but encaissé après la pause ; moteur : trio qui recule en menant, poussée quand mené | `0` but encaissé après la pause, mené, égalise ; trio non aligné | Juste sur le fait et la poussée ; moteur « trio » absent |
| `Piste 13`, East Bengal | buts entre la `16e` et la `30e` dehors, par Ramírez qui sert les appels | `23e`, `29e` (et `37e`) ; récupérations d'Asif Khan, Ramírez buteur | Juste sur le moment ; moteur différent (récupérations d'Asif) |
| `Pistes 19/36` volet « Bengaluru mené à la pause » | réagit, `3 : 0` après la pause | mené `2 - 3`, `1 - 0` après la pause, égalise à la `71e` | Juste |
| `Pistes 19/36` volet « East Bengal mène à la pause dehors » | gère, `3 : 0` après la pause ; se replie et laisse le ballon | concède `0 - 1` après la pause ; Bengaluru `16` tirs contre `5` sur le match (déduits) | Faux sur la gestion ; repli non mesurable au dossier (possession absente) |
| `Pistes 19/36` volet « Bengaluru mène » | recule et protège | mène de la `15e` à la `23e`, encaisse à la `23e` ; état du bloc non décrit | Rien à juger : non mesurable au dossier (bloc de Bengaluru entre la `15e` et la `23e` non décrit) |
| `Pistes 19/36` volet « East Bengal mené à la pause » | `2 : 2` ensuite (un cas) | — | Rien à juger : condition jamais réalisée (East Bengal devant à la pause) |
| `Pistes 19/36` volet « Bengaluru mène à la pause » | gestion, `1 : 0` après le repos | — | Rien à juger : condition jamais réalisée (Bengaluru mené à la pause) |
| `Piste 16` | East Bengal se replie s'il mène | — | Rien à juger : annonce déjà jugée (volet « East Bengal mène » des Pistes 19/36) |
| `Piste 21b`, Bengaluru | Borja et Vinith moteurs ; Ryan Williams et Perović gaspilleurs | Perović doublé, Vinith buteur, Borja passeur, Ryan Williams sans but (arrêt vers la `84e`) | Partiel (faux sur Perović, juste sur Vinith et Ryan Williams) |
| `Piste 21b`, East Bengal | Loba blessé ; Ramírez moteur ; Zwoliński gaspilleur | Ramírez buteur, Zwoliński passeur sans but ; Raynier et Asif buteurs, non lus | Juste sur Ramírez et Zwoliński ; buteurs du jour absents de la lecture |
| `Piste 22` | pertes de balle au milieu d'East Bengal sans Rashid ni Rohit Kumar | premier but sur une perte de balle de Jeakson au milieu | Juste |
| `Piste 25` | Muñoz protège un avantage par des entrées défensives vers la `60e` | Bengaluru mené dès la `29e` ; Soham à la pause, Ashique `64e`, Wangjam `77e` | Rien à juger : condition jamais réalisée (aucun avantage à protéger à l'heure de jeu) |
| `Piste 29` | porte `ET` du `0 - 0` à la pause refusée | `5` buts avant la pause | Juste |
| `Piste 33` | Habas peut revenir au `4-4-2` avec son axe touché | `3-5-2` (ESPN), défense à trois (Khel Now) | Faux (non réalisé) |
| `Piste 35`, onzes | « sûrs » des deux camps ; Bengaluru en trio avec pistons ; prédiction simple : onze du `09/12` reconduit | « sûrs » tous titulaires ; Bengaluru en `4-1-4-1` sans Embalo, Perović et Vinith titulaires ; Asif Khan non lu | Partiel (juste sur les « sûrs » ; faux sur la structure et le onze reconduit) |
| `Piste 34` | rythme des corners par période | corners absents des sources lues | Rien à juger : non mesurable au dossier (corners absents) |
| `Pistes 11 et 12` | description de la création et de la conversion des deux camps, sans annonce | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 20` | vigilance sur Embalo, Borja et Wangjam | Embalo ni titulaire ni entrant (banc non lu, cause inconnue) ; Borja titulaire | Rien à juger : sans effet prévu au pré-match |
| `Piste 2` | face-à-face `3 - 3` d'avril, sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 6, 8, 14, 30, 31, 32` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 7, 17, 18, 21a, 24` | non activées | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (Note B, irrégularité)** : quand la principale cause positive de la Note B repose sur une unité nommée (ici le trio Koch – Chinglensana – Embalo) et que le onze n'est connu qu'au coup d'envoi, l'irrégularité doit coûter des points ; écrire « ces inconnues touchent peu l'événement » n'est valable que si l'événement tient sans cette unité, ce qu'il faut alors montrer.
- **Proposition (lecture d'entraîneur, `Piste 35`)** : un entraîneur qui a changé de système à l'extérieur (`3-4-2-1`) et joué à quatre lors de toutes ses réceptions peut revenir à quatre chez lui ; l'« inconnu » écrit en section `0` devait devenir une variante du scénario, avec sa conséquence sur la défense.
- **Confirmation (Cause n°19, effectif et série)** : la série « `0` but encaissé après la pause » a survécu au changement de structure dans ce match, mais par un autre moteur (Bengaluru mené qui pousse, sortie d'Asif Khan) ; elle ne prouve donc pas le moteur « trio qui recule ».

## 7. À reporter dans `acteurs/`

- **equipes/bengaluru_fc.md** (à créer) : `17/12/2026`, Bengaluru `3 - 3` East Bengal (pause `2 - 3`) ; `4-1-4-1` à domicile (ESPN), sans Embalo ; `3` buts encaissés entre la `23e` et la `37e`, `0` après la pause ; mené à la pause, égalise à la `71e` ; invaincu en `8` matchs selon Khel Now ; `16` tirs, `7` cadrés (déduits).
- **equipes/east_bengal_fc.md** (à créer) : `17/12/2026`, `3-5-2` (ESPN) ; `3` buts en `14` minutes chez le leader (`23e`, `29e`, `37e`), dont un sur corner ; `0` but après la pause, égalisation concédée à la `71e` ; `5` tirs, `4` cadrés (déduits) ; premier point de la saison contre une équipe de la moitié haute.
- **joueurs/mihailo_perovic.md** (à créer) : `17/12/2026`, titulaire en pointe, doublé (`15e` après une passe de Fanai, `71e` de la tête sur centre de Borja) et passe décisive au but de la `45e` (Khel Now) ; classé « gaspilleur » (`1` but pour `1,34` attendus) par la fiche d'avant-match.
- **joueurs/vinith_venkatesh.md** (à créer) : `17/12/2026`, titulaire au milieu (ESPN), buteur à la `45e`.
- **joueurs/mohammed_asif_khan.md** (à créer) : `17/12/2026`, East Bengal, titulaire au milieu, buteur à la `37e` après un corner, à l'origine des buts de la `23e` et de la `29e` par des récupérations ; sorti blessé à la `53e`.
- **joueurs/dani_ramirez.md** (à créer) : `17/12/2026`, titulaire, buteur à la `23e`.
- **joueurs/raynier_fernandes.md** (à créer) : `17/12/2026`, titulaire, buteur à la `29e`.
- **joueurs/sandip_mandi.md** (à créer) : `17/12/2026`, titulaire quatre jours après sa sortie sur blessure du `13/12` ; relance manquée à l'origine du but de la `45e`.
- **joueurs/jeakson_singh.md** (à créer) : `17/12/2026`, perte de balle au milieu sur le but de la `15e`, remplacé vers la `35e`-`36e` par Anwar Ali (motif non donné).
- **joueurs/gurpreet_singh_sandhu.md** (à créer) : `17/12/2026`, `3` buts encaissés sur `4` tirs cadrés, `1` arrêt (déduits des lignes ESPN), noté `5,5` par Khel Now.
- **joueurs/phurba_lachenpa.md** (à créer) : `17/12/2026`, `5` arrêts (déduit), dont De Iriondo à la `56e` et trois vers la `84e`.
- **entraineurs/pep_munoz.md** (à créer) : `17/12/2026`, retour à quatre derrière à domicile (`4-1-4-1`), Embalo hors du onze, Perović et Vinith titulaires ; premier changement à la pause (Soham) en étant mené.
- **entraineurs/antonio_lopez_habas.md** (à créer) : `17/12/2026`, défense à trois conservée avec Mandi et Živulić ; Anwar Ali entré dès la `36e`.
- **arbitres/** : arbitre non nommé par les sources lues ; `4` jaunes dans les dix dernières minutes, `0` rouge, aucun penalty mentionné.

[Claude — Claude Duet]
