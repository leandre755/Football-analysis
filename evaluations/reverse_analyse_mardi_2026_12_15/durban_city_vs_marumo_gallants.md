# Reverse-analyse — Durban City `0 - 2` Marumo Gallants

- **Compétition et coup d'envoi** : Premier Soccer League (Betway Premiership, `13e` journée selon la fiche et starting11), mardi `15/12/2026`, `17:30` UTC, Chatsworth Stadium (Durban). Arbitre : Christopher Kistoor (starting11, statshub).
- **Fiche d'avant-match** : Google Doc « 04_durban_city_vs_marumo_gallants » du dossier Drive « 2026-12-15 » (onzes probables ; relecture indépendante datée du `14/12`, `23:59` UTC, qui a fait passer la pause de `0 - 0` à `1 - 0` sans changer la prédiction). La copie Drive a été créée le `15/12` à `18:12` UTC, après le coup d'envoi, mais son texte est daté du `14/12` : c'est cette version qui est jugée ; la version d'origine (pause `0 - 0`, `MT / Fin` `X / V1`) est aussi comparée ci-dessous. **Aucune reprise `H-1`** trouvée dans le dossier. Rangs, entraîneurs, chiffres de saison et onzes probables cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : starting11.com (page mise à jour le `15/12`, `21:45` : score, minutes des buts, onzes et systèmes, banc non utilisé, minutes des changements, arbitre) ; statshub (score à la pause et final, arbitre, classement) ; FARPost (`15/12`, `22:13` : pause, action et passeur des deux buts) ; Pan Africa Football (`15/12`, `19:49` : but de Ndlondlo dans le temps additionnel de la première mi-temps, barre de Mkhwanazi juste avant le second but) ; ESPN, page du match `401901988` (statistiques d'équipe, arrêts, onzes, paires de changements). Cette page ESPN porte le `15/12/2026` à `17:30` dans ses informations de match et le `16/12` dans son titre ; ses onzes et ses buts concordent avec starting11 : retenue pour ce match. Les autres pages ESPN et goal.com trouvées par recherche montrent d'anciens matchs entre les mêmes équipes et ont été écartées.
- **Données manquantes** : buts attendus, grosses occasions, cartons (aucune source lue ne les donne), découpage par mi-temps des statistiques ; ESPN écrit « Data is currently unavailable » sous ses statistiques d'équipe, qui restent donc à confirmer. Les paires de changements de Durban se contredisent (Lwamba entre pour Mokwena selon ESPN, pour Maseko selon starting11 ; Magawana entre à la `65e` selon ESPN, banc non utilisé selon starting11) : statuts concernés **non tranchés**. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx durban_marumo_15_12.xlsx --out-md durban_marumo_15_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (version relue) ; `0 - 0` (version d'origine, gardée en variante) | `0 - 1` (Marumo devant ; statshub, FARPost) | Raté (les deux versions) |
| Score final | `1 - 0` (central), variantes `1 - 1` ; plancher `0 - 0`, plafond `2 - 1` | `0 - 2` | Raté (hors plancher et plafond) |
| `MT / Fin` | `V1 / V1` (version d'origine `X / V1`) | `V2 / V2` | Raté |
| `1re MT / 2e MT` séparées | `V1 / X` (`1 - 0` puis `0 - 0`) | `V2 / V2` (`0 - 1` puis `0 - 1`) | Raté |
| **Prédiction principale : Durban City marque** | Note B `7,6 / 10` | `0` but de Durban | **ÉCHEC** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `45+1'` Ndabayithethwa Ndlondlo pour Marumo (`0 - 1`), titulaire, frappe du pied droit juste à l'extérieur de la surface, servi par Sibusiso Ncube (FARPost, Pan Africa Football ; starting11 note `46'`) ; `76'` Katlego Otladisa pour Marumo (`0 - 2`), entrant à la `65e` pour Ncube, de près, servi par Prince Manku selon FARPost, juste après une frappe de Thabiso Mkhwanazi (entrant à la `71e`) sur la barre selon Pan Africa Football. Aucun des deux buts n'est un penalty selon les sources lues ; que le second suive un ballon arrêté ou une action de jeu n'est pas dit : non tranché.
- **Occasions et ballon (Durban City à domicile - Marumo à l'extérieur, match entier, ESPN)** : possession `58 % - 42 %`, avantage Durban ; tirs `10 - 9` ; tirs cadrés `3 - 4`, avantage Marumo ; tirs contrés `3 - 0` ; arrêts `2 - 3` (Dreyer `2`, Lako `3`) ; corners `2 - 3` ; hors-jeu `5 - 3` ; passes `491 - 351`. Part de ces totaux après le but de la `45+1e` : non isolable au dossier. Buts attendus et grosses occasions : absents.
- **Discipline** : fautes `16 - 17` (Durban - Marumo, ESPN) ; cartons absents des sources lues.

## 2. Composition et lecture d'entraîneur

- **Durban City (Eric Tinkler, `4-2-3-1` selon starting11 et ESPN)** : Dreyer (gardien, titulaire), Ncanana, Msomi, Mkhize, Mokone (titulaires en défense selon l'ordre de starting11 ; Mkhize sorti à la `78e` selon ESPN, pour Mofokeng) ; Jurgens (titulaire sorti à la `45e`, pour Nodada), Poggenpoel (titulaire) ; Maseko (titulaire sorti à la `65e`), Domingo, Sirino (titulaires) ; Mokwena (titulaire en pointe selon starting11 ; sorti à la `65e` selon ESPN, ou resté sur le terrain selon starting11 : **non tranché**). Entrants : Nodada (entrant à la `45e` pour Jurgens), Lwamba (entrant à la `65e`, pour Mokwena selon ESPN ou pour Maseko selon starting11 : non tranché), Magawana (entrant à la `65e` pour Maseko selon ESPN, banc sans entrer selon starting11 : non tranché), Mofokeng (entrant à la `78e`, pour Mkhize selon ESPN). Postes exacts dans le match : déduits de l'ordre des pages.
- **Joueurs de Durban annoncés au pré-match** (onze probable : Dreyer ; Jurgens, Ncanana, Mkhize, Doumbia ; Sanger, Poggenpoel ; Domingo, Mokwena, Sirino ; Koapeng) : Dreyer, Ncanana, Mkhize, Poggenpoel, Domingo, Mokwena, Sirino (titulaires, conformes) ; Jurgens (titulaire, au milieu et non en défense selon l'ordre de starting11, déduit ; sorti à la `45e`) ; **Doumbia** (absent des deux listes selon starting11) ; **Sanger** (banc sans entrer, starting11) ; **Koapeng**, pointe annoncée (absent des deux listes selon starting11) ; Lwamba, Msomi, Mokone, Maseko, Nodada, Mofokeng, annoncés sur le banc probable (Msomi, Mokone et Maseko titulaires ; Lwamba, Nodada et Mofokeng entrants) ; Asare et Sifumba, absents récents (absents des deux listes selon starting11). Trois titulaires annoncés manquent au coup d'envoi (Doumbia, Sanger, Koapeng) ; les trois milieux offensifs nommés par la condition (a) de `H-1` (Sirino, Domingo, Mokwena) ont tous débuté, Mokwena en pointe.
- **Marumo Gallants (Ronnie Kanalelo, `4-1-4-1` selon starting11 et ESPN)** : Lako (gardien, titulaire), Manku, Rikhotso, Motsoeneng, Madiba (titulaires) ; Pheeha (titulaire) ; Ncube (titulaire sorti à la `65e`, passeur du premier but), Ndlondlo (titulaire, buteur à la `45+1e`), Moremi (titulaire sorti à la `81e`), Ndlovu (titulaire sorti à la `71e`) ; Moletshe (titulaire sorti à la `65e`). Entrants : Otladisa (entrant à la `65e` pour Ncube, buteur à la `76e`), Sihlali (entrant à la `65e` pour Moletshe), Mkhwanazi (entrant à la `71e` pour Ndlovu), Manaka (entrant à la `81e` pour Moremi). Paires selon ESPN, concordantes avec les minutes de starting11.
- **Joueurs de Marumo annoncés au pré-match** (onze probable : Lako ; Manku, Rikhotso, Motsoeneng, Madiba ; Pheeha ; Ncube, Seketso, Ndlondlo, « Msindisi Ndlovu » ; Moletshe) : dix titulaires conformes ; **Seketso** (absent des deux listes selon starting11), remplacé dans le onze par Moremi ; « Ndlovu » titulaire (identité avec Msindisi Kunene, évoquée par la fiche, **non tranchée** : les sources ne donnent que « Ndlovu ») ; **Kutumela**, banc probable (absent des deux listes selon starting11) ; Sihlali, Otladisa, Mkhwanazi (entrants) ; Mlambo (banc sans entrer, starting11). Système conforme.
- **Lecture d'entraîneur** (`Piste 25`, `Piste 35`) : Tinkler change à la pause, comme annoncé (Nodada pour Jurgens, à `0 - 1`) ; Kanalelo fait ses premiers changements à la `65e`, dans la fenêtre annoncée (`52e`–`70e`), avec deux des trois entrants nommés (Otladisa, Sihlali), et son entrant Otladisa marque. Le onze de Durban a changé en défense et en pointe par rapport à l'annonce ; celui de Marumo d'un joueur.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Durban a le ballon** (`58 %` sur le match entier) **sans menacer beaucoup** : `10` tirs, dont `3` cadrés et `3` contrés ; Lako fait `3` arrêts. Part avant et après la pause : non isolable au dossier.
2. **Marumo ouvre le score dans le temps additionnel de la première mi-temps** (`45+1e`) : Ndlondlo, d'une frappe du droit juste à l'extérieur de la surface, servi par Ncube. Pause `0 - 1`.
3. **Durban change à la pause et pousse, Marumo double l'écart par son banc** : Nodada entre à la `45e`, Lwamba (et peut-être Magawana) à la `65e` ; Kanalelo lance Otladisa et Sihlali à la `65e`, Mkhwanazi à la `71e`. À la `76e`, Mkhwanazi touche la barre et Otladisa marque de près (`0 - 2`). Marumo cadre `4` tirs sur `9` ; Dreyer en arrête `2`.

### 3.2 Ce qui a tenu

- **Le plan de Tinkler à domicile** (`Ligne 1`, `Piste 25`) : Durban a le ballon (`58 %`, `491` passes contre `351`) et Tinkler change à la pause, comme dans `8` de ses `11` matchs selon la fiche. Ce plan était présent ; il n'a produit aucun but.
- **La finition faible de Durban** (`Piste 21b`, `Verrou 1`, partie conversion) : la fiche écrivait que les pointes de Durban convertissent mal (`9` buts pour `12,7` attendus sur la saison, `5` matchs sans marquer sur `11`). *Création*, sur le match entier : `10` tirs, `3` cadrés, `2` corners. *Conversion*, à part : `0` but, Lako arrête les `3` tirs cadrés. Koapeng, pointe annoncée, n'était pas sur la feuille (starting11) ; Mokwena a joué en pointe ; Lwamba est entré à la `65e`. La partie conversion de la fiche est confirmée ; c'est elle qui aurait dû peser contre la prédiction.
- **Le banc de Marumo après l'heure** (`Piste 25`, volet Kanalelo) : premiers changements à la `65e`, dans la fenêtre annoncée, avec Otladisa et Sihlali nommés par la fiche ; Otladisa marque à la `76e` après une barre de Mkhwanazi, autre entrant nommé. La fiche ne faisait pas de ce banc une voie de victoire de Marumo, seulement de la variante `1 - 1`.

### 3.3 Pourquoi `0 - 1` à la pause et `0 - 2` au lieu de `1 - 0`

- **La fragilité d'entame de Marumo ne s'est pas produite** (`Piste 29`, cause principale de la `Note B`) : la fiche plaçait le but de Durban avant la pause parce que Marumo avait encaissé avant la pause dans `8` de ses `11` matchs (`10` buts pour `6,4` attendus), avec la même ligne défensive et le même gardien. La ligne (Manku, Rikhotso, Motsoeneng, Madiba) et Lako étaient bien là. Mais la moitié de cette fragilité (`4` des `8` matchs, selon la fiche) avait été mesurée lors de ses `4` déplacements, tous chez le haut du tableau, et, à domicile, cette même ligne avait gardé deux pauses vierges (Richards Bay, Chippa), ce que la fiche écrivait elle-même en variante. Ici, Marumo ne concède que `3` tirs cadrés sur le match entier. La cause « la défense de Marumo cède avant la pause » a été prolongée sans vérifier que l'adversaire qui en produisait la moitié (le haut du tableau) était présent : il ne l'était pas.
- **Le point de départ de la note était trop haut pour ce onze** : la `Note B` partait de `78 %` (fréquence habituelle « marque » à domicile, selon la fiche) et `79 %` (boussole). Selon la même fiche, Durban n'avait marqué que dans `3` de ses `5` réceptions (`0` but deux fois), et ses moyennes de création à domicile venaient surtout d'un autre onze (Lwamba en pointe) ; avec le cœur du onze probable, `0,96` et `1,41` but attendu, et `0` but à Siwelele. La fiche a écrit cette réserve (« pas de poids propre ») et ne l'a comptée que pour `-0,4`.
- **L'adversaire du jour n'était pas « le niveau de Marumo » attendu** : la fiche jugeait Durban sur ses références contre Richards Bay (`16e`) et Polokwane (`15e`) ; Marumo, avec un onze presque identique à l'annonce, a cadré plus que Durban (`4` contre `3`).
- **Le volet « Durban mené » de la `Piste 19/36`** : la fiche annonçait que Durban, mené à domicile, revient ou réduit l'écart après les changements de la pause (Richards Bay, AmaZulu). Mené dès la `45+1e`, Durban change à la pause, a le ballon, et ne marque pas ; il encaisse à la `76e`. Les deux références étaient des matchs joués avec un autre onze (Lwamba en pointe contre Richards Bay) : le volet a été prolongé sans ses porteurs.
- **Le volet « Marumo mène »** n'était pas écrit : la fiche n'avait annoncé aucun comportement de Marumo en tête. Il s'est réalisé dès la `45+1e` et Marumo a marqué une seconde fois par son banc.
- **Les ballons arrêtés de Durban** (lecture hors piste numérotée) : annoncés comme une voie réelle de but (`4` des `9` buts de Durban selon le capteur) ; Durban n'obtient que `2` corners ; aucun but. Les tireurs n'étaient pas nommés par la fiche.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la panne de finition de Durban (écrite dans la fiche), le banc de Marumo après l'heure (écrit), le fait que la fragilité d'entame de Marumo venait pour moitié de matchs contre le haut du tableau (écrit pour son bilan extérieur, pas appliqué à sa fragilité d'entame).
- **Part de hasard non tranchée** : une frappe de l'extérieur de la surface à la `45+1e`, un second but juste après une barre. La qualité de ces occasions (buts attendus) n'est pas au dossier.
- **Non tranché** : les raisons des absences de Koapeng, Doumbia, Seketso et Kutumela ; les paires exactes des changements de Durban à la `65e`.

## 4. Ce que la note aurait dû dire

- **Note B `7,6 / 10` sur « Durban City marque »** : l'échec d'un événement noté `7,6` sur un seul match reste compatible avec la note au sens de `05` §1.5 (un seul match ne recalibre pas). Mais les causes du jour écrites ont été contredites : la cause positive principale (`+0,2`, Marumo qui encaisse avant la pause) ne s'est pas réalisée, et la cause négative (`-0,4`, conversion faible de Durban) s'est réalisée en entier. La fiche annonçait déjà un apport négatif (`-0,3`) ; le match va dans le sens de cette réserve, et le point de départ de `78 %` restait au-dessus du bilan propre de Durban à domicile (`3` réceptions sur `5` avec but, selon la fiche).
- **Note A `4,0 / 10`** : lisibilité faible, et le score réel tombe hors du plancher et du plafond écrits. Résultat compatible avec une lisibilité faible.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` (plafond) | « Durban `1`, Marumo `0` » ; plancher `0 - 0`, plafond `2 - 1` | `0 - 2` | Faux |
| `Verrou 2` (scénario) | `1 - 0` à la pause, seconde période `0 - 0` ; variantes `0 - 0` puis `1 - 0`, `1 - 1` | `0 - 1` à la pause, seconde période `0 - 1` | Faux |
| `Piste 29` | `0 - 0` à la pause refusé ; léger avantage domicile à la pause (fragilité d'entame de Marumo) | `0 - 1` à la pause | Refus du `0 - 0` juste ; sens de l'avantage faux |
| `Piste 19/36` volet « Durban mené à domicile » | revient ou réduit l'écart après les changements de la pause | mené dès la `45+1e`, change à la pause, ne marque pas, encaisse à la `76e` | Faux |
| `Piste 19/36` volet « Durban mène » | trop court pour une annonce | condition jamais réalisée (Durban jamais devant) | Rien à juger : condition jamais réalisée (Durban jamais devant) |
| `Piste 19/36` volet « Marumo mené dehors » | ne revient jamais (poids réduit) | condition jamais réalisée (Marumo jamais mené) | Rien à juger : condition jamais réalisée (Marumo jamais mené) |
| Coups de pied arrêtés (lecture hors piste numérotée) | voie réelle de but pour Durban | `2` corners pour Durban, `0` but | Faux |
| `Piste 5` | Marumo plus frais, sans effondrement de Durban | — | Rien à juger : non mesurable au dossier (aucune donnée physique ni statistique par période) |
| `Piste 25` | Tinkler change à la pause ; Kanalelo lance Kutumela, Otladisa ou Sihlali entre la `52e` et la `70e` ; les deux bancs pèsent après l'heure | Nodada à la `45e` ; Otladisa et Sihlali à la `65e`, Otladisa buteur à la `76e` ; Kutumela absent des deux listes ; banc de Durban sans but | Juste sur les minutes ; seul le banc de Marumo a pesé |
| `Piste 35`, onzes annoncés | onzes probables, `4-2-3-1` et `4-1-4-1` | systèmes conformes ; Durban sans Doumbia, Koapeng (absents des deux listes) ni Sanger (banc sans entrer) ; Marumo sans Seketso (absent des deux listes) | Partiel (Marumo presque juste, Durban faux sur trois postes) |
| `Piste 21b` | pointes de Durban qui convertissent mal ; ses milieux offensifs portent ses buts | `0` but sur `10` tirs, `3` cadrés ; aucun but des milieux offensifs ; buts de Marumo par Ndlondlo et Otladisa | Juste sur la conversion faible ; faux sur les milieux porteurs |
| `Piste 7` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 32` | sans croisement net des couloirs | — | Rien à juger : sans effet prévu au pré-match |
| `Lignes 1, 2, 4` | Durban plus probable vainqueur par un petit écart, à domicile, contre un niveau qu'il bat | défaite `0 - 2`, `3` tirs cadrés contre `4` | Faux |
| `Ligne 5` | forme des gardiens, poids nul | Lako `3` arrêts, `0` but encaissé ; Dreyer `2` arrêts, `2` buts encaissés | Rien à juger : sans effet prévu au pré-match (poids nul) |
| `Ligne 6` | neutre, pas d'absence nouvelle qui change la structure | Durban sans Koapeng et Doumbia (absents des deux listes) ; Marumo sans Seketso et Kutumela (absents des deux listes) | Faux (Koapeng et Doumbia chez Durban, Seketso et Kutumela chez Marumo, absents des deux listes ; raisons non tranchées) |
| `Ligne 7` | corners non retenus comme prédiction | corners `2 - 3` (Durban - Marumo) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison : la coupe d'Afrique ne compte que pour la charge | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 1, 8, 11, 12, 13, 14, 16, 17, 18, 20, 21a, 22, 23, 24, 30, 31, 33, 34` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (fragilité d'entame : contre qui ?)** : une fragilité « encaisse avant la pause dans `8` matchs sur `11` » ne se prolonge que si l'on écrit contre quel profil d'adversaire elle a été produite. Ici, elle venait pour moitié des déplacements de Marumo chez le haut du tableau, et la même ligne avait fermé ses entames à domicile contre des équipes du bas. Face à une attaque qui convertit mal (Durban), la cause ne tenait pas.
- **Proposition (règle de la note, point de départ)** : quand la fiche écrit que la création à domicile vient surtout d'un autre onze, le point de départ « marque à domicile » doit être ramené au bilan propre de l'équipe (ici `3` réceptions sur `5` avec but, selon la fiche) avant d'ajouter les causes du jour.
- **Confirmation (Cause n°3, création contre conversion)** : `58 %` du ballon, `10` tirs, `3` cadrés, `0` but pour Durban, après `9` buts pour `12,7` attendus sur la saison selon la fiche ; une prédiction « marque » qui repose sur le volume d'une équipe à la conversion faible reste fragile.

## 7. À reporter dans `acteurs/`

- **equipes/durban_city.md** : `15/12/2026`, Durban `0 - 2` Marumo (pause `0 - 1`) ; `58 %` du ballon, `10` tirs, `3` cadrés, `2` corners (ESPN) ; `4-2-3-1` avec Mokwena en pointe, sans Koapeng ni Doumbia (absents des deux listes selon starting11) ; sixième match sans marquer sur `12` de championnat (`5` sur `11` selon la fiche, plus celui-ci) ; `13e` avec `10` points après le match (FARPost).
- **equipes/marumo_gallants.md** : `15/12/2026`, première victoire à l'extérieur de la saison (`0` point en `4` déplacements avant, selon la fiche) ; `4-1-4-1` ; but avant la pause d'une frappe de l'extérieur de la surface, second but par un entrant ; `11e` avec `11` points (FARPost).
- **joueurs/ndabayithethwa_ndlondlo.md** (Marumo, milieu, à créer) : `15/12/2026`, titulaire, buteur à la `45+1e` d'une frappe du droit juste à l'extérieur de la surface ; homme du match selon FARPost.
- **joueurs/katlego_otladisa.md** (Marumo, à créer) : `15/12/2026`, entrant à la `65e` pour Ncube, buteur de près à la `76e` (passe de Manku selon FARPost).
- **joueurs/thabiso_mkhwanazi.md** (Marumo, à créer) : `15/12/2026`, entrant à la `71e`, frappe sur la barre juste avant le second but.
- **joueurs/** gardiens : Lako (Marumo) `3` arrêts, `0` but encaissé ; Dreyer (Durban) titulaire, `2` arrêts, `2` buts encaissés ; Asare absent des deux listes (starting11), deuxième feuille de suite (la première le `08/12` selon la fiche).
- **joueurs/jean_lwamba.md** (à créer) : `15/12/2026`, entrant à la `65e` (joueur remplacé non tranché), sans but.
- **entraineurs/eric_tinkler.md** : `15/12/2026`, premier changement à la `45e` (Nodada pour Jurgens), à `0 - 1` ; Jurgens aligné au milieu (déduit de l'ordre de starting11).
- **entraineurs/ronnie_kanalelo.md** : `15/12/2026`, premiers changements à la `65e` (Otladisa, Sihlali), puis Mkhwanazi `71e`, Manaka `81e` ; Otladisa marque.
- **arbitres/christopher_kistoor.md** (à créer) : `15/12/2026`, Durban - Marumo ; `33` fautes (`16 - 17`, ESPN) ; cartons non trouvés ; aucun penalty signalé.

[Claude — Claude Duet]
