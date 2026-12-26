# Reverse-analyse — Doncaster Rovers `1 - 0` Oxford United

- **Compétition et coup d'envoi** : League One (match en retard selon la fiche d'avant-match), mardi `15/12/2026`, `19:45` UTC, Club Doncaster Sports Village, `6 857` spectateurs (site d'Oxford). Arbitre : Oliver Mackey (Express & Star, Yorkshire Post).
- **Fiche d'avant-match** : Google Drive, document `12_doncaster_vs_oxford` (écrite le `14/12` vers `23:45` UTC, relue le `14/12` à `23:56` UTC ; onzes probables ; aucune reprise `H-1` trouvée). Les rangs, entraîneurs, chiffres de saison et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `16/12`) : soccerstats.com (score, minute et buteur du seul but, possession, corners), site officiel d'Oxford United, « A Frustrating Night in Doncaster Ends in Defeat » (pause `0 - 0`, occasions, cartons d'Oxford, onzes, remplaçants avec minutes, remplaçants restés sur le banc), Express & Star (dépêche du `15/12`, `22:43` GMT : minute et nature du but, arrêts de Simkin, exclusion de Brannagan, propos de Ramsey), Yorkshire Post (`16/12` : propos de McCann), Particle (recoupe le but et les arrêts). La page du site de Doncaster ne s'est pas chargée ; BeSoccer et 365scores n'ont pas été trouvés par la recherche ; les pages Sky Sports et Sporting Life trouvées portaient sur d'anciens matchs entre les deux clubs (2018, 2021 et une saison antérieure) et n'ont pas été utilisées.
- **Données manquantes** : tirs, tirs cadrés, buts attendus, grosses occasions, nombre d'arrêts, fautes, cartons de Doncaster, minutes des cartons d'Oxford, systèmes des deux équipes, découpage par mi-temps des statistiques. Les paires entrant-sortant viennent du résumé de la feuille du site d'Oxford tel que relu par l'outil de lecture (la liste brute n'a pas pu être recopiée mot pour mot) : à confirmer. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx doncaster_oxford_15_12.xlsx --out-md doncaster_oxford_15_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (Oxford devant) | `0 - 0` | Raté |
| Score final | `1 - 2` (central), variante `0 - 1` | `1 - 0` | Raté (issue inverse) |
| `MT / Fin` | `V2 / V2` | `X / V1` | Raté |
| `1re MT / 2e MT` séparées | `V2 / X` (`0 - 1` puis `1 - 1`) | `X / V1` (`0 - 0` puis `1 - 0`) | Raté |
| **Prédiction principale : Oxford marque** | Note B `7,7 / 10` | `0` but d'Oxford | **RATÉE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **But** : `70'` Jack Senior pour Doncaster (`1 - 0`), une frappe de l'entrée de la surface dans la lucarne (Express & Star), après avoir trouvé de l'espace sur la gauche (site d'Oxford). Aucune source ne parle de coup de pied arrêté ; la construction qui précède la frappe n'est pas décrite : origine exacte **non tranchée**, jeu courant probable (déduit). Pause `0 - 0` selon le site d'Oxford, cohérente avec le seul but à la `70e` (soccerstats).
- **Occasions décrites** (sans total de tirs) : *Oxford* : en première mi-temps, Kai Andrews seul face à Simkin, servi par une passe de Sibley puis un ballon en retrait d'O'Donkor, arrêté du pied ; une frappe de Brannagan à l'entrée de la surface ; en seconde mi-temps, une frappe d'Emakhu sur la barre (donc avant sa sortie à la `71e`) ; plusieurs tentatives de Lynch ; des demi-occasions de Missanga après son entrée ; une frappe déviée de Sam Long arrêtée par Simkin dans le temps additionnel (site d'Oxford, Express & Star). *Doncaster* : une demi-volée de Bailey juste à côté, une frappe enroulée de Hanlan détournée par Cumming, une frappe de May près du second poteau (site d'Oxford) ; Hanlan et May « les plus proches » avant le but (Express & Star).
- **Ballon et corners (Doncaster à domicile - Oxford à l'extérieur, match entier, soccerstats)** : possession `40 % - 60 %`, avantage Oxford ; corners `5 - 6`. Tirs, tirs cadrés, buts attendus : absents des sources lues ; la part de ces totaux avant et après le but de la `70e` n'est pas isolable au dossier.
- **Discipline** : Oxford : Emakhu averti tôt en première mi-temps (faute sur Sterry), puis Spencer et Long avertis « rapidement » après lui (minutes non données) ; Brannagan exclu **après le coup de sifflet final** pour contestation auprès des arbitres (Express & Star, Yorkshire Post, site d'Oxford). Cartons de Doncaster et fautes : non trouvés. Ramsey reproche à Doncaster d'avoir perdu du temps (touches et sorties de but lentes) et à l'arbitre de ne pas avoir accéléré le jeu (Express & Star) ; ce reproche ne dit pas à partir de quand.

## 2. Composition et lecture d'entraîneur

- **Doncaster (Grant McCann)**, feuille du site d'Oxford, système non donné : Simkin (gardien), Sterry, Bailey, Pearson, Gotts, Senior (buteur), Grehan (titulaires) ; Husband (titulaire sorti à la `89e`), O'Reilly (titulaire sorti à la `66e`), May (titulaire sorti à la `79e`), Hanlan (titulaire sorti à la `80e`). Entrants : Thomas (entrant à la `66e` pour O'Reilly), Ayinde (entrant à la `79e` pour May), Collins (entrant à la `80e` pour Hanlan), Byrne (entrant à la `89e` pour Husband). Banc sans entrer : Clarke, Hutchinson, McCann.
- **Joueurs de Doncaster annoncés au pré-match** (onze probable de Sports Mole selon la fiche : Simkin ; Sterry, Bailey, Pearson, Husband, Senior ; Robinson, Gotts ; May, Collins, Adelakun) : Simkin, Sterry, Bailey, Pearson, Senior, Gotts titulaires, conformes ; Husband titulaire (sorti à la `89e`) ; May titulaire (sorti à la `79e`) ; **Collins** entrant à la `80e` pour Hanlan (annoncé titulaire en pointe : **écart**) ; **Robinson** absent des deux listes (annoncé titulaire : **écart**) ; **Adelakun** absent des deux listes (annoncé titulaire : **écart**) ; **Thomas**, « incertain », entrant à la `66e` pour O'Reilly ; **Hanlan**, annoncé entrant entre la `46e` et la `75e`, titulaire (sorti à la `80e`) ; **O'Reilly**, annoncé entrant, titulaire (sorti à la `66e`) ; **Grehan**, hors des deux derniers onzes selon la fiche (raison non trouvée), titulaire ; **Byrne** (statut non trouvé au pré-match) entrant à la `89e` ; Broadbent absent des deux listes ; Hutchinson banc sans entrer ; Clifton, Keane, Okoronkwo (absents anciens annoncés) absents des deux listes, conformes.
- **Oxford (Aaron Ramsey)**, même source, système non donné : Cumming (gardien), Long, Brown, Kioso, Brannagan (exclu après le coup de sifflet final), Sibley (titulaires) ; Andrews (titulaire sorti à la `66e`), O'Donkor (titulaire sorti à la `66e`), Emakhu (titulaire sorti à la `71e`), Lynch (titulaire sorti à la `71e`), Spencer (titulaire sorti à la `75e`). Entrants : Goodrham (entrant à la `66e` pour Andrews), Harris (entrant à la `66e` pour O'Donkor), « Jin Woo » (entrant à la `71e` pour Emakhu ; identité avec le « Jeon » de la fiche déduite, non confirmée par la source), Missanga (entrant à la `71e` pour Lynch), Leigh (entrant à la `75e` pour Spencer). Banc sans entrer : Eastwood, Golding.
- **Joueurs d'Oxford annoncés au pré-match** (onze probable : Cumming ; Kioso, Long, Brown, Spencer ; Andrews, Brannagan ; Lynch, Goodrham, Missanga ; Harris, en `4-2-3-1`) : Cumming, Kioso, Long, Brown, Brannagan titulaires, conformes ; Spencer titulaire (sorti à la `75e`) ; Andrews titulaire (sorti à la `66e`) ; Lynch titulaire (sorti à la `71e`) ; **Goodrham** entrant à la `66e` pour Andrews (annoncé titulaire : **écart**) ; **Missanga** entrant à la `71e` pour Lynch (annoncé titulaire : **écart**) ; **Harris** entrant à la `66e` pour O'Donkor (annoncé titulaire, « en concurrence » avec O'Donkor : **écart**) ; **O'Donkor** titulaire (sorti à la `66e`) ; **Emakhu**, annoncé entrant, titulaire (sorti à la `71e`) ; **Sibley**, annoncé entrant, titulaire ; **Currie**, absent non expliqué, absent des deux listes ; Helik, Kent, McDonnell, Dembélé (absents anciens) absents des deux listes, conformes.
- **Lecture d'entraîneur** (`Piste 35`, section `0` de la fiche) : la fiche écrivait que Ramsey, « leader en puissance, invaincu », n'avait « pas de raison de tourner en championnat ». Il a laissé sur le banc trois des cinq offensifs annoncés (Goodrham, Missanga, Harris) et titularisé Emakhu, O'Donkor et Sibley, trois jours après le match du samedi `12/12` ; la cause (fatigue, choix tactique) n'est donnée par aucune source lue. Côté Doncaster, Collins, Robinson et Adelakun annoncés titulaires n'ont pas débuté, Hanlan, O'Reilly et Grehan l'ont fait. McCann parle d'une « structure » qui a obligé Oxford « à jouer long bien plus que d'habitude » et d'un pressing « exceptionnel jusqu'à la `80e` environ » (Yorkshire Post) ; le système lui-même n'est pas donné.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Une première mi-temps sans but, Doncaster qui presse** : McCann décrit une équipe qui presse dès la première minute et force Oxford à jouer long ; Oxford a la plus grosse occasion (Andrews seul face à Simkin, arrêt du pied), Doncaster une demi-volée de Bailey ; le site d'Oxford écrit que Doncaster est rentré au vestiaire « le plus satisfait des deux ». Oxford prend trois avertissements tôt (Emakhu, Spencer, Long).
2. **Le changement de l'heure d'Oxford, puis le but de Senior** : à la `66e`, Ramsey fait entrer Goodrham et Harris ; à la `70e`, Senior frappe de l'entrée de la surface depuis la gauche et marque. Entre la `46e` et la `71e`, Emakhu touche la barre (minute exacte non donnée).
3. **Oxford pousse, Simkin tient** : à la `71e`, Missanga et « Jin Woo » entrent, à la `75e` Leigh ; Oxford a des demi-occasions (Missanga, Lynch avant sa sortie, une frappe dans le petit filet, un ballon qui traverse la surface) et Simkin arrête une frappe déviée de Long dans le temps additionnel. Doncaster mène pendant les `20` dernières minutes plus le temps additionnel ; Ramsey lui reproche d'avoir ralenti le jeu.

### 3.2 Ce qui a tenu

- **Le refus de la variante « Doncaster `0` »** (`Verrou 1`, partie Doncaster) : la fiche écrivait « Doncaster `1` », pourquoi pas `0` parce que ses déclencheurs (ballons arrêtés, entrants, rebonds) étaient présents. Le chiffre est juste ; le chemin ne l'est pas : le but vient d'un titulaire, Senior, d'une frappe de l'entrée de la surface, sans coup de pied arrêté mentionné, et non d'un entrant (Hanlan était titulaire, Collins entré à la `80e`). La fiche ne pouvait donc pas le lire par le mécanisme qu'elle écrivait : on ne crédite que le nombre.
- **Les absents anciens** des deux côtés (Clifton, Keane, Okoronkwo ; Helik, Kent, McDonnell, Dembélé) : absents des deux listes, comme annoncé. Sans effet sur la prédiction.

### 3.3 Pourquoi `0 - 0` à la pause et `1 - 0` au lieu de `0 - 1` et `1 - 2`

- **Les porteurs de la prédiction n'étaient pas sur le terrain au coup d'envoi** : la Note B (`+0,3`), la `Ligne 1` et le `Verrou 1` d'Oxford reposaient sur « le même `4-2-3-1` et ses offensifs probables (Brannagan, Missanga, Lynch, Goodrham, Harris) » (TL;DR de la fiche). Trois des cinq ont débuté sur le banc et ne sont entrés qu'à la `66e` et à la `71e`. La fiche avait elle-même écrit, en section `5` bloc `4`, « (b) Deux offensifs d'Oxford absents parmi Missanga, Lynch, Goodrham, Harris : réanalyser, possible non-engagement ». Trois de ces quatre n'étaient pas dans le onze ; qu'« absent » vise la feuille ou le onze est non tranché, mais le moteur décrit (« mêmes offensifs ») n'était pas en place, et aucune reprise `H-1` n'a été trouvée. C'est la cause principale de l'échec.
- **Le pressing d'Oxford à l'entame** (`Piste 29`) : la fiche refusait le `0 - 0` à la pause parce qu'Oxford « pousse dès l'entame avec son pressing (…) et frappe de loin ; porteurs présents ». *Création*, en première mi-temps : Oxford a eu l'occasion la plus nette (Andrews seul face au gardien) et une frappe de Brannagan à l'entrée de la surface ; le nombre de tirs n'est pas isolable au dossier. *Conversion*, à part : `0` but, Simkin arrête Andrews. Et c'est Doncaster qui a pressé selon McCann, au point de forcer Oxford à jouer long ; la fiche écrivait au contraire que Doncaster ne presserait « probablement pas » contre le `2e`. Cette affirmation repose sur une seule voix (l'entraîneur vainqueur) et la mesure du pressing n'est pas au dossier.
- **Création sans conversion chez Oxford** (Cause n°3) : sur le match entier, `60 %` du ballon, une barre (Emakhu), un face-à-face (Andrews) et une frappe déviée en fin de match (Long), toutes trois sans but. *Création* : réelle mais non chiffrable au dossier (tirs et buts attendus absents). *Conversion* : nulle, par deux arrêts de Simkin et un montant ; aucun des finisseurs que la fiche disait en forme (`Piste 21b` : Brannagan, Missanga, Sibley, Lynch, O'Donkor) n'a marqué, Missanga n'ayant joué qu'à partir de la `71e`.
- **Le gardien de Doncaster** (`Ligne 5`) : la fiche donnait un poids nul à l'état récent négatif de Simkin (`-1,85` sur ses `5` derniers matchs selon la fiche), sans action décrite. Le poids nul était prudent ; mais la fiche ne nommait pas Simkin parmi les freins possibles à la conversion d'Oxford, alors que son bilan de saison était positif (`+1,50` selon la fiche). Il a été décisif deux fois.
- **Le but encaissé par Oxford** : la fiche voyait Doncaster revenir tard par ses entrants ou un ballon arrêté, sur un Oxford qui recule après avoir mené. Oxford n'a jamais mené ; le but arrive à `0 - 0`, à la `70e`, d'un titulaire, depuis le côté gauche de Doncaster, celui que la `Piste 32` désignait comme le côté où Oxford attaquerait (Lynch, Kioso contre Senior et Husband). Senior, piston gauche annoncé, a marqué depuis ce côté ; sa position exacte dans le match n'est pas donnée par la source.
- **La lecture de Collins** (`Piste 20`) : la fiche le voyait titulaire, sortir avant la fin, remplacé par Hanlan. C'est l'inverse : Hanlan titulaire, Collins entré à la `80e` pour lui.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible avant le coup d'envoi, à `H-1`** : le onze d'Oxford sans Goodrham, Missanga et Harris, qui déclenchait une condition de reprise écrite par la fiche elle-même.
- **Part de hasard** : la conversion nulle d'Oxford (barre, deux arrêts de Simkin) et la frappe de Senior dans la lucarne.
- **Non tranché** : la cause du choix de Ramsey, le système des deux équipes, la construction du but, le volume de tirs de chaque camp.

## 4. Ce que la note aurait dû dire

- **Note B `7,7 / 10` sur « Oxford marque »** : un échec entre dans la part d'échec que laisse une note de `7,7` (un seul match ne calibre pas une note, `05` §1.5). Mais la note était écrite pour un onze qui n'a pas débuté : les `+0,3` donnés à l'« attaque d'Oxford complète et stable » ne valaient plus au coup d'envoi. Avec ce onze, la condition `(b)` de la fiche imposait une reprise, et la fiche envisageait elle-même un possible non-engagement ; la note n'aurait pas dû rester à `7,7` sans cette reprise.
- **Note A `4,5 / 10`** : ni la pause ni le vainqueur n'ont été trouvés. La boussole de la fiche plaçait le `0 - 0` à la pause à `37 %` et le `1 - 0` parmi ses quatre scores de tête (`8 %`) ; la fiche avait écarté le premier au nom de la `Piste 29`. Une lisibilité moyenne n'est pas contredite par un seul match ; le score central `1 - 2`, appuyé sur des porteurs absents du onze, l'est.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, partie Oxford | Oxford `2` (`1` en variante) | `0` but ; trois des cinq offensifs annoncés remplaçants | Faux |
| `Verrou 1`, partie Doncaster | Doncaster `1`, par ballon arrêté, entrant ou rebond | `1` but de Senior, titulaire, frappe de l'entrée de la surface | Juste sur le nombre ; chemin faux |
| `Verrou 2` (scénario) | Oxford ouvre avant la pause, Doncaster égalise, Oxford reprend l'avantage | `0 - 0` à la pause, but de Doncaster à la `70e`, Oxford ne marque pas | Faux |
| `Ligne 1` | moteur d'Oxford à l'extérieur présent (même `4-2-3-1`, mêmes offensifs) | Goodrham, Missanga, Harris remplaçants ; `0` but | Faux (moteur absent du onze) |
| `Ligne 2` | forme forte d'Oxford avec le même onze de base | onze différent ; défaite | Faux |
| `Ligne 4` | écart de niveau ; Doncaster encaisse et crée peu contre le haut du tableau | Doncaster gagne, ne concède pas ; occasions de Bailey, Hanlan, May | Faux |
| `Ligne 5` | Simkin poids nul ; Cumming positif | Simkin arrête Andrews (face-à-face) et Long (fin de match) ; Cumming détourne une frappe de Hanlan, battu à la `70e` | Partiel (poids nul prudent ; Simkin non nommé comme frein à la conversion) |
| `Ligne 6` | aucune absence du jour ne change une structure | Currie absent des deux listes ; trois offensifs d'Oxford remplaçants (rotation, pas absence) | Faux (le changement de structure est venu du onze, pas d'une absence) |
| Section `5` bloc `4`, condition `(b)` | deux offensifs absents parmi Missanga, Lynch, Goodrham, Harris : réanalyser | trois des quatre hors du onze ; aucune reprise `H-1` trouvée | Condition réalisée, non appliquée |
| Section `5` bloc `4`, conditions `(a)` et `(d)` | Brannagan absent ou sur le banc : réanalyser ; Currie de retour : sans effet | Brannagan titulaire ; Currie absent des deux listes | Rien à juger : condition jamais réalisée (Brannagan titulaire, Currie absent) |
| Section `5` bloc `4`, condition `(c)` | Doncaster en `4-4-2` ou `3-4-2-1` : scores à revoir | système de Doncaster non donné par les sources lues | Rien à juger : non mesurable au dossier (système de Doncaster absent) |
| `Piste 29` | `0 - 0` à la pause refusé ; Oxford marque tôt par son pressing | `0 - 0` à la pause ; c'est Doncaster qui presse selon McCann | Faux |
| `Piste 13 et 19` volet « Oxford mène à la pause » | recule et concède | condition jamais réalisée (Oxford jamais devant) | Rien à juger : condition jamais réalisée (Oxford jamais devant) |
| `Piste 13 et 19` volet « Doncaster mené » | revient tard par entrants et ballons arrêtés | condition jamais réalisée (Doncaster jamais mené) | Rien à juger : condition jamais réalisée (Doncaster jamais mené) |
| `Piste 19/36` volet « Doncaster mène » | aucune annonce | réalisé de la `70e` à la fin ; Doncaster tient, Simkin arrête la frappe de Long, Ramsey dénonce des pertes de temps | Faux par omission (condition réalisée sans annonce) |
| `Pistes 33 et 36` volet « à `0 - 0` » | Doncaster défend à cinq et joue long vers Collins | Collins remplaçant ; McCann décrit un pressing et un Oxford forcé de jouer long ; système non donné | Faux sur Collins ; défense à cinq non mesurable au dossier (système absent) |
| `Pistes 33 et 36` volet « Doncaster mené » | McCann ajoute Hanlan et passe à deux attaquants | condition jamais réalisée (Doncaster jamais mené) | Rien à juger : condition jamais réalisée (Doncaster jamais mené) |
| `Pistes 33 et 36` volet « Oxford mené » | Oxford change peu | mené dès la `70e` : trois entrées à la `71e` et à la `75e` ; deux autres déjà faites à la `66e` ; lien des changements avec le but non établi | Faux sur « change peu » |
| `Piste 21b` | plusieurs finisseurs d'Oxford en forme, sans compter qu'ils restent au-dessus | `0` but ; Missanga entré à la `71e` | Faux |
| `Piste 20` | Collins ne finit pas le match, Hanlan entre | Hanlan titulaire, Collins entrant à la `80e` pour lui | Faux |
| `Pistes 8 et 21a` | risque d'exclusion d'Oxford à surveiller | trois jaunes tôt (Emakhu, Spencer, Long) ; rouge de Brannagan après le coup de sifflet final | Risque réalisé hors du jeu ; sans effet sur le score |
| `Piste 32` | Oxford attaque à droite, croisement sur la gauche de Doncaster | répartition des attaques d'Oxford absente ; le but de Doncaster vient de sa gauche | Rien à juger : non mesurable au dossier (répartition des attaques par couloir absente) |
| `Piste 25` | McCann change de dispositif ; Ramsey garde sa structure | Ramsey change trois offensifs ; systèmes non donnés | Faux sur Ramsey (onze changé) ; dispositif non mesurable au dossier |
| `Piste 35` (lecture d'entraîneur, onzes probables) | onzes de Sports Mole | Collins, Robinson, Adelakun ; Goodrham, Missanga, Harris hors du onze ; Grehan, Hanlan, O'Reilly ; Emakhu, O'Donkor, Sibley titulaires | Faux |
| Section `C`, duel Missanga - Sterry | duel le plus exposé pour Doncaster | Missanga entré à la `71e` ; duel non décrit | Rien à juger : non mesurable au dossier (positions et duels absents) |
| Section `C`, coups de pied arrêtés | faiblesse de Doncaster sur ballons arrêtés face aux tireurs et cibles d'Oxford | aucun but ni occasion décrite sur coup de pied arrêté ; corners `5 - 6` | Faux sur le match (aucun but ainsi) |
| Section `C`, pressing de Doncaster | ne pressera probablement pas à cinq contre le `2e` | pressing « exceptionnel » selon McCann ; mesure absente | Faux (selon l'entraîneur de Doncaster seul) |
| `Ligne 7` | corners non retenus comme prédiction | corners `5 - 6` (Doncaster - Oxford) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | EFL Trophy compté pour la fatigue seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | sans effet nouveau prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 5` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 24` | sans effet | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 2, 6, 7, 11, 12, 16, 17, 18, 22, 23, 30, 31, 34` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (reprise `H-1`, règle bloquante)** : quand une fiche écrite sur onzes probables nomme elle-même une condition de reprise sur les porteurs (« deux offensifs absents : réanalyser »), la prédiction n'est pas tenue pour valable tant que le onze officiel n'a pas été lu ; si la condition est réalisée et qu'aucune reprise n'existe, le pronostic est marqué « non repris » au lieu d'être jugé comme une lecture tenue.
- **Proposition (lecture d'entraîneur)** : « pas de raison de tourner » ne s'écrit pas pour un match en semaine trois jours après un samedi, dans une période où l'équipe a aussi joué une coupe, sans vérifier comment l'entraîneur a géré ses offensifs dans ce type de calendrier ; la cause du choix de Ramsey pour ce match reste non trouvée.
- **Confirmation (Cause n°3, création contre conversion)** : Oxford a créé (face-à-face, barre, frappe déviée en fin de match) sans convertir, face à un gardien dont la fiche n'avait pas fait un frein ; volume de tirs non vérifié.
- **Proposition (`Piste 19/36`, volet manquant)** : écrire aussi le volet de l'outsider qui mène (ici « Doncaster mène »), au lieu de ne prévoir que les volets du scénario central.

## 7. À reporter dans `acteurs/`

- **equipes/doncaster_rovers.md** : `15/12/2026`, Doncaster `1 - 0` Oxford (pause `0 - 0`) ; met fin à `15` matchs sans défaite d'Oxford en championnat ; `40 %` du ballon, corners `5 - 6` (soccerstats) ; pressing décrit comme « exceptionnel jusqu'à la `80e` » et Oxford forcé de jouer long, selon McCann ; pertes de temps une fois devant, selon Ramsey ; système non trouvé.
- **equipes/oxford_united.md** : `15/12/2026`, premier match sans but à l'extérieur de la saison au vu des `8` déplacements relevés par la fiche ; onze modifié (Goodrham, Missanga, Harris remplaçants ; Emakhu, O'Donkor, Sibley titulaires) ; trois avertissements tôt ; `60 %` du ballon, une barre, deux arrêts décisifs du gardien adverse.
- **joueurs/jack_senior.md** (Doncaster, piston gauche annoncé ; à créer) : `15/12/2026`, titulaire, buteur à la `70e` d'une frappe de l'entrée de la surface depuis la gauche.
- **joueurs/tommy_simkin.md** : `15/12/2026`, arrête Andrews en face-à-face (première mi-temps) et une frappe déviée de Long dans le temps additionnel ; cage inviolée contre le `2e`.
- **joueurs/cameron_brannagan.md** : `15/12/2026`, titulaire, exclu après le coup de sifflet final pour contestation ; suspension éventuelle non trouvée.
- **joueurs/james_collins.md** : `15/12/2026`, entrant à la `80e` pour Hanlan (non titulaire).
- **joueurs/jordan_thomas.md** : `15/12/2026`, entrant à la `66e` pour O'Reilly.
- **joueurs/jack_currie.md** : `15/12/2026`, absent des deux listes, deuxième match de suite ; cause toujours non trouvée.
- **joueurs/aidomo_emakhu.md** (Oxford, à créer) : `15/12/2026`, titulaire, averti tôt (faute sur Sterry), frappe sur la barre en seconde mi-temps, sorti à la `71e`.
- **entraineurs/aaron_ramsey.md** : `15/12/2026`, trois offensifs habituels (Goodrham, Missanga, Harris) remplaçants en championnat, trois jours après le `12/12` ; double changement à la `66e`, deux entrées à la `71e`, une à la `75e`.
- **entraineurs/grant_mccann.md** : `15/12/2026`, titularise Hanlan, O'Reilly et Grehan, Collins sur le banc (entré à la `80e`) ; parle de « sa meilleure performance de la saison ».
- **arbitres/oliver_mackey.md** : `15/12/2026`, Doncaster - Oxford : trois jaunes à Oxford en première mi-temps, rouge à Brannagan après le coup de sifflet final ; cartons de Doncaster non trouvés ; temps perdu non sanctionné selon Ramsey.

[Claude — Claude Duet]
