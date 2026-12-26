# Reverse-analyse — Ajax `2 - 1` SC Cambuur

- **Compétition et coup d'envoi** : Eredivisie (`16e` journée), dimanche `13/12/2026`, `19:00` UTC, Johan Cruijff ArenA. Arbitre : Jeroen Manschot (statz.ai, conforme à la fiche).
- **Fiche d'avant-match** : Google Drive, dossier « 2026-12-13 / Soir », `05_ajax_vs_cambuur` (relecture du `13/12` à `17:00` UTC, mise à jour `H-1` à `18:02` UTC, avant le coup d'envoi : c'est la version de référence ; prédiction, note et scores y sont inchangés par rapport à la version d'origine). L'INDEX du soir (`INDEX_SOIR_13_12`) donne la même ligne : « Ajax marque », `7,7`, `1-0 / 2-1`. Les rangs, entraîneurs et chiffres antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : statz.ai (buts et minutes, carton rouge, possession, tirs, tirs cadrés, corners, fautes, systèmes, arbitre), BeSoccer `/lineups` (titulaires, bancs, minutes des remplacements, deux cartons jaunes), NH Nieuws (`13/12`, `21:51`, déroulé et actions des buts), Livescore (actions des buts, occasions, arrêts, absence de Hamache), Flashscore (actions des buts, faute du rouge).
- **Données manquantes** : buts attendus, grosses occasions, nombre d'arrêts et découpage par mi-temps des statistiques absents des sources lues ; minutes de trois des cinq cartons jaunes non lues. La page BeSoccer ne rattache pas les deux bancs à leur équipe : le rattachement ci-dessous (banc 1 à Ajax, banc 2 à Cambuur) est **déduit** de la concordance des minutes et des noms ; les paires entrant-sortant sont **déduites** des minutes identiques. Collecte **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx ajax_cambuur_13_12.xlsx --out-md ajax_cambuur_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Ajax devant) | `1 - 0` | **Exact** |
| Score final | `2 - 1` (central), variantes `3 - 1` et `1 - 1` | `2 - 1` | **Exact** |
| `MT / Fin` | `V1 / V1` | `V1 / V1` | Juste |
| `1re MT / 2e MT` séparées | `V1 / X` (`1 - 0` puis `1 - 1`) | `V1 / X` (`1 - 0` puis `1 - 1`) | Juste |
| **Prédiction principale : Ajax marque au moins un but** | Note B `7,7 / 10` | premier but à la `14e` (Brandt) | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant. La fiche ne donne pas de Note A chiffrée (« Lisibilité du rythme : Moyenne »).

- **Buts** (minutes statz.ai, recoupées par NH Nieuws et Livescore ; score recalculé à chaque but) : `14'` Julian Brandt pour Ajax (`1 - 0`), après un dribble de Gloukh qui élimine plusieurs adversaires dans la surface (Livescore, Flashscore ; « une bonne combinaison avec Gloukh » selon NH Nieuws) ; Jansen touche le tir (Livescore). `47'` Morgan Costarelli pour Cambuur (`1 - 1`), reprise de volée de l'entrée de la surface après un ballon arrêté repoussé du poing par Paes : un coup franc selon NH Nieuws et Livescore, un corner dégagé selon Flashscore (nature exacte du coup de pied arrêté **non tranchée**, coup de pied arrêté dans les deux cas). `79'` Oliver Edvardsen pour Ajax (`2 - 1`), entrant à la `56e`, au deuxième essai à bout portant après une action de Ouazane à gauche et un centre bas passé par Arokodare et Jansen (Livescore, Flashscore, NH Nieuws). La pause à `1 - 0` est **déduite** des minutes des buts (aucune source ne l'écrit).
- **Occasions et ballon (Ajax à domicile - Cambuur à l'extérieur, match entier, statz.ai)** : possession `58 % - 42 %`, avantage Ajax ; tirs `21 - 17`, avantage Ajax ; tirs cadrés `5 - 7`, avantage Cambuur ; corners `3 - 4` ; passes `566 - 406`. Livescore relève `3` tirs de Cambuur dans les `6` premières minutes ; des arrêts de Paes devant Kvam et Binder, de Jansen devant Arokodare. Buts attendus, grosses occasions et part de ces totaux par période : absents des sources lues, non isolables au dossier.
- **Discipline** : fautes `9 - 12` (statz.ai) ; cartons jaunes `3` pour Ajax et `2` pour Cambuur au total selon statz.ai (minutes lues : Bissouma, Ajax, `73e` ; Kooistra, Cambuur, `87e`, BeSoccer, camps déduits) ; **carton rouge** à Ismaël Baouf (Cambuur) à la `84e` (statz.ai), deuxième jaune reçu peu après le premier (NH Nieuws : « en deux minutes ») sur une faute sur Ouazane (Flashscore : intervention haute). Score au moment du rouge : `2 - 1`, Cambuur à dix pendant les `6` dernières minutes et le temps additionnel.

## 2. Composition et lecture d'entraîneur

- **Ajax (Míchel, `4-3-3` selon statz.ai et BeSoccer)**, titulaires selon BeSoccer : Paes (gardien), Gaaei, Bouwman, Baas, Rosa, Amrabat (titulaires) ; Klaassen (titulaire sorti à la `88e`), Brandt (titulaire sorti à la `56e`, buteur), Gloukh (titulaire sorti à la `64e`, passeur du premier but), Bounida (titulaire sorti à la `65e`), Arokodare (titulaire, `90` minutes). Entrants (paires déduites des minutes) : Edvardsen (entrant à la `56e` pour Brandt, buteur à la `79e` ; paire confirmée par Livescore), Ouazane (entrant à la `64e` pour Gloukh), Bissouma (entrant à la `65e` pour Bounida, averti à la `73e`), Abdalla (entrant à la `88e` pour Klaassen).
- **Joueurs d'Ajax annoncés au pré-match** : le onze officiel de `H-1` (VI) est **exact**, onze sur onze, système compris. Janse, annoncé non titulaire : absent des deux listes (déduit : absent du banc attribué à Ajax). Berghuis, annoncé remplaçant possible : absent des deux listes (déduit ; Flashscore le dit blessé). Blind : absent des deux listes (déduit). Caio Henrique, Adingra, Tsygankov (banc sans entrer, déduit). Edvardsen, cité par la fiche comme remplaçant offensif possible : entrant à la `56e`, buteur. Ter Stegen : absent (liste des blessés de BeSoccer).
- **Cambuur (Johan Plat, `4-2-3-1` selon statz.ai et BeSoccer)**, titulaires selon BeSoccer : Jansen (gardien), Van Duijl, Costarelli (buteur), Maertens, Çeka, El Arguioui (titulaires) ; Baouf (titulaire, exclu à la `84e`) ; Henstra (titulaire sorti à la `46e`), Visser (titulaire sorti à la `65e`), Binder (titulaire sorti à la `80e`), Bouah (titulaire sorti à la `84e`). Entrants (camp et paires déduits) : Kvam (entrant à la `46e` pour Henstra), Apkakou (entrant à la `65e` pour Visser), Bouhoudane (entrant à la `80e` pour Binder), Kooistra (entrant à la `84e` pour Bouah, averti à la `87e`).
- **Joueurs de Cambuur annoncés au pré-match** (onze probable, le onze officiel n'était pas publié à `18:02` UTC) : Jansen, Bouah, Baouf, Van Duijl, Costarelli, Maertens, Çeka, El Arguioui, Binder (titulaires, conformes) ; **Hamache** : absent, blessé selon Livescore (absent des deux listes) ; **Souren** : absent des deux listes (déduit). À leur place, Visser et Henstra, non cités par la fiche. Postes réels de Visser et Henstra non donnés par la source.
- **Lecture d'entraîneur** (`Piste 35`) : côté Ajax, lecture exacte (onze officiel lu à `H-1`). Côté Cambuur, deux titulaires sur onze faux, dont Hamache, l'un des deux joueurs dont l'absence devait faire reprendre la fiche ; la condition était déclarée « non vérifiée » à `18:02` UTC, la reprise n'était donc pas possible avec les données lues. Les changements de Míchel tombent entre la `56e` et la `65e`, soit au moment où la fiche voyait baisser le milieu qui avait joué jeudi (Brandt et Klaassen avaient débuté à Saint-Trond, Gloukh et Bounida non, selon la fiche).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Cambuur commence mieux** : `3` tirs dans les `6` premières minutes (Livescore), Cambuur « gère la pression d'Ajax sans grande difficulté » (NH Nieuws).
2. **Ajax ouvre à la `14e`** sur une action individuelle de Gloukh et un tir de Brandt, puis garde l'avantage sans bien jouer, sifflé par une partie du public avant la pause (NH Nieuws).
3. **Cambuur égalise à la `47e`** sur coup de pied arrêté (reprise de volée de Costarelli après le poing de Paes) ; égalité pendant `32` minutes.
4. **Les remplaçants d'Ajax font le deuxième but** : Edvardsen (entré à la `56e`) conclut à la `79e` une action de Ouazane (entré à la `64e`) ; Baouf est exclu `5` minutes plus tard, à `2 - 1`.

### 3.2 Ce qui a tenu

- **« Ajax marque au moins un but »** (`Lignes 1, 4`, `Verrou 1`) : la fiche fondait la *création* sur le pressing haut de Cambuur, qui ne laisse que deux milieux devant sa défense, et sur un Ajax qui le passe par Gloukh, frais. Sur le match entier, Ajax tire `21` fois, dont `5` cadrés (statz.ai) ; le premier but naît d'un dribble de Gloukh dans la surface (Livescore). Le côté de l'action et la façon dont la première ligne de Cambuur a été passée ne sont pas décrits : le chemin exact « par la gauche, dans le dos des deux milieux » est non mesurable au dossier. La *conversion*, jugée à part : `2` buts sur `5` tirs cadrés, l'un dès la `14e`, avant l'heure de jeu, comme l'annonçait la fiche (« plus plausible avant l'heure de jeu »). La prédiction ne dépend d'aucun fait tardif.
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : la porte `ET` était refusée parce qu'Ajax n'avait jamais été à `0 - 0` à la pause chez lui en `8` réceptions, dont `3` avec leur comment (domination contre ADO et Utrecht), avec Gloukh, Brandt et Arokodare. Les trois ont débuté et le but est venu de deux d'entre eux.
- **Le banc d'Ajax** (Cause n°23 proposée) : la fiche citait Edvardsen parmi les remplaçants offensifs qui pouvaient « relancer l'attaque après l'heure ». Il entre à la `56e` et marque à la `79e`, sur l'action d'un autre entrant (Ouazane). Le comment (un remplaçant frais contre une défense à onze qui a joué tout le match, déduit) est cohérent avec l'annonce.
- **Cambuur mené ne recule pas** (`Piste 19/36`, volet « Cambuur mené ») : mené `1 - 0` à la pause, Cambuur marque après la pause, comme annoncé. Le moyen du but est traité en 3.3.
- **Le début haché d'Ajax** (`Piste 18`) : Cambuur prend les premières minutes (`3` tirs en `6` minutes) ; les pertes d'Ajax à la relance, mécanisme annoncé, ne sont pas décrites dans les sources lues.

### 3.3 Ce qui a manqué malgré le score exact

- **Le finisseur désigné n'a pas marqué** (`Ligne 5`, reprise `H-1`, Cause n°3) : la fiche avait reporté toute la conversion sur Arokodare (« le finisseur est Arokodare »), à partir de `2` matchs mesurés tir par tir. Il joue `90` minutes, voit un tir arrêté par Jansen et participe au deuxième but sans marquer. Les buteurs sont Brandt, cité seulement comme passeur et relayeur, et Edvardsen, entrant. L'événement « Ajax marque » passe par la création collective (`21` tirs), pas par le porteur nommé : la reprise `H-1` a raison de n'avoir donné aucun bonus à cet appui, mais elle a nommé le mauvais porteur.
- **Le but de Cambuur vient d'un coup de pied arrêté** : la fiche écrivait « Aucune force sur coups de pied arrêtés constatée de part et d'autre » (section `C`) et voyait l'égalisation venir d'une perte d'Ajax ou d'une course de Hamache. Hamache ne joue pas ; Costarelli, défenseur, égalise d'une reprise après un ballon repoussé par Paes. Le score `1 - 1` en seconde période est exact, le chemin non : c'est un fait que les données lues avant le match ne montraient pas (pas de moteur sur coups de pied arrêtés au dossier), donc non lisible.
- **Le moment du but de Cambuur** (`Piste 5`) : la fiche le plaçait en seconde période parce que Cambuur, à `7` jours de repos, serait plus frais en fin de match. Il arrive à la `47e`, sur un ballon arrêté, avant toute baisse du milieu d'Ajax : la seconde période est juste, le mécanisme de fraîcheur n'est pas celui qui a joué.
- **Cambuur cadre plus qu'Ajax** : `7` tirs cadrés contre `5` (statz.ai). La fiche donnait à Cambuur `1` but en lecture centrale ; Paes, compté sans garantie, fait des arrêts devant Kvam et Binder (Livescore). Le volume de tirs cadrés de Cambuur, avec Hamache absent, n'était pas annoncé ; sa cause (onze modifié, état du score) est non tranchée.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Ajax marque, avant l'heure ; pas de `0 - 0` à la pause ; Cambuur marque après la pause en continuant d'attaquer ; un remplaçant offensif d'Ajax pèse en fin de match.
- **Hasard ou non lisible** : l'égalisation sur coup de pied arrêté par un défenseur ; un deuxième but d'Ajax marqué au second essai après un ballon passé par l'attaquant et le gardien.
- **Non mesurable** : le côté des actions d'Ajax, la qualité des occasions (buts attendus absents), l'effet de la fatigue du milieu d'Ajax.

## 4. Ce que la note aurait dû dire

- **Note B `7,7 / 10` sur « Ajax marque au moins un but »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe dès la `14e` par la création annoncée, mais pas par le finisseur sur lequel la reprise `H-1` faisait reposer la conversion. L'apport `-0,5` et la mention « cas courant : notre lecture n'ajoute rien » restent cohérents avec ce déroulé.
- **Lisibilité du rythme « Moyenne »** : juste. Les quatre repères de score sont exacts, mais deux des trois buts suivent un chemin non écrit (coup de pied arrêté, entrant) ; une lisibilité plus haute n'aurait pas été justifiée.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` | Ajax `2`, Cambuur `1` | `2 - 1` | Juste |
| `Verrou 2` | `1 - 0` à la pause, `2 - 1` à la fin (seconde période `1 - 1`) | `1 - 0` puis `1 - 1` en seconde période | Juste (chemin du but de Cambuur différent : coup de pied arrêté) |
| `Ligne 1` | trait de style : Ajax domine le terrain, Cambuur presse haut et ouvre le match dans les deux sens | possession `58 % - 42 %`, tirs `21 - 17` ; Cambuur tire `3` fois dans les `6` premières minutes | Juste |
| `Ligne 2` | Cambuur crée avec son pressing et ses quatre offensifs (Hamache, El Arguioui, Çeka, Binder) | `17` tirs, `7` cadrés pour Cambuur, sans Hamache ; but sur coup de pied arrêté | Partiel (création réelle ; un des porteurs absent, but hors jeu courant) |
| `Ligne 3` | jeudi européen compté pour la fatigue et le style seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | référence ADO `3 - 0` qui surestime la marge d'Ajax | victoire d'un seul but, égalité de la `47e` à la `79e` | Juste |
| `Ligne 5` | Jansen neutre ; conversion portée par Arokodare (reprise `H-1`) ; Paes compté sans garantie | `2` buts d'Ajax sur `5` cadrés, aucun d'Arokodare (tir arrêté) ; Paes arrête Kvam et Binder | Partiel (gardiens conformes à la lecture neutre ; porteur de la conversion faux) |
| `Ligne 6` | Ajax : configuration offensive avec Gloukh et Brandt ; Bounida pour Berghuis ; Cambuur complet | Gloukh passeur, Brandt buteur ; Cambuur sans Hamache ni Souren | Juste côté Ajax ; faux côté Cambuur (« aucune absence nouvelle ») |
| `Ligne 7` | corners non retenus | corners `3 - 4` (Ajax - Cambuur) | Rien à juger : sans effet prévu au pré-match |
| `Piste 5` | baisse du milieu d'Ajax après l'heure ; but de Cambuur plus probable en seconde période | but de Cambuur à la `47e` sur coup de pied arrêté ; Brandt sorti à la `56e`, Klaassen à la `88e` | Partiel (période juste, mécanisme de fraîcheur non vérifié) |
| `Piste 18` | début haché d'Ajax face au pressing ; espace derrière une fois passé | Cambuur prend les premières minutes ; but d'Ajax à la `14e` sur un dribble de Gloukh | Juste sur le début ; pertes à la relance non mesurables au dossier |
| `Piste 29` | `0 - 0` à la pause refusé ; pause avec un but d'Ajax | `1 - 0` à la pause | Juste |
| `Piste 19/36` volet « Cambuur mené » | ne recule pas, garde une chance de marquer, laisse de l'espace (variante `3 - 1`) | mené à la pause, égalise à la `47e` ; mené de nouveau à la `79e`, ne marque plus, réduit à dix à la `84e` | Juste sur « marque après la pause » ; variante `3 - 1` non réalisée |
| `Piste 19/36` volet « Ajax mené » | — | condition jamais réalisée (Ajax jamais mené) | Rien à juger : condition jamais réalisée (Ajax jamais mené) |
| `Piste 32` | croisement des couloirs, sans poids | — | Rien à juger : sans effet prévu au pré-match |
| Cause n°23 proposée (banc de l'équipe forte) | relance offensive possible après l'heure (Tsigankov, Edvardsen, Adingra) | Edvardsen entre à la `56e` et marque à la `79e` sur l'action de Ouazane, entrant | Juste |
| `Piste 35`, onzes | Ajax officiel ; Cambuur probable | Ajax exact ; Cambuur sans Hamache ni Souren (Visser, Henstra titulaires) | Juste côté Ajax ; faux côté Cambuur (onze non publié à la mise à jour) |
| Arbitre (Manschot, profil pour mémoire) | aucune prédiction de cartons | `5` jaunes, `1` rouge | Rien à juger : sans effet prévu au pré-match |
| Autres pistes | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (Cause n°3, création contre conversion)** : la prédiction passe par la création collective (`21` tirs), pas par le finisseur désigné. Une reprise `H-1` qui nomme un porteur unique de la conversion sur `2` matchs mesurés doit écrire aussi les autres buteurs présents (ici Brandt, `9` buts de championnat selon Livescore), pour ne pas faire reposer le comment sur un seul nom.
- **Proposition (section `C`, coups de pied arrêtés)** : « aucune force constatée » n'est pas « aucun risque » : quand l'équipe qui doit marquer selon le scénario est privée d'un porteur offensif (Hamache), écrire le déclencheur hors jeu courant possible (ballon arrêté, second ballon) au lieu de ne nommer que des actions de jeu.
- **Proposition (`H-1` à onze adverse inconnu)** : quand une condition de reprise porte sur le onze adverse non publié, l'écrire comme fragilité active dans le `TL;DR`, ce que la fiche a fait ; la condition s'est réalisée (Hamache absent) sans effet sur la prédiction principale.

## 7. À reporter dans `acteurs/`

- **equipes/ajax.md** : `13/12/2026`, Ajax `2 - 1` Cambuur (pause `1 - 0`) ; `4-3-3`, onze du `H-1` exact ; possession `58 %`, `21` tirs dont `5` cadrés ; égalisation concédée sur coup de pied arrêté à la `47e` ; but de la victoire par deux entrants (Ouazane pour Edvardsen) à la `79e` ; `3` jours après la défaite à Saint-Trond.
- **equipes/sc_cambuur.md** : `13/12/2026`, `4-2-3-1`, sans Hamache (blessé) ni Souren ; `17` tirs, `7` cadrés à Amsterdam ; égalise sur coup de pied arrêté après avoir été mené à la pause ; réduit à dix à la `84e` (Baouf).
- **joueurs/julian_brandt.md** : `13/12/2026`, buteur à la `14e` sur un service de Gloukh, sorti à la `56e` ; buteur lors de trois matchs de championnat de suite et `9` buts en Eredivisie selon Livescore.
- **joueurs/oscar_gloukh.md** : `13/12/2026`, passe décisive à la `14e` après un dribble dans la surface ; deux tirs à côté (Livescore) ; sorti à la `64e`.
- **joueurs/tolu_arokodare.md** : `13/12/2026`, `90` minutes, `0` but, un tir arrêté par Jansen ; touche le centre de Ouazane avant le but d'Edvardsen.
- **joueurs/oliver_edvardsen.md** : `13/12/2026`, entrant à la `56e` pour Brandt, buteur à la `79e` à bout portant.
- **joueurs/abdellah_ouazane.md** : `13/12/2026`, entrant à la `64e` pour Gloukh, action à gauche et centre du deuxième but ; obtient la faute du deuxième jaune de Baouf.
- **joueurs/morgan_costarelli.md** (Cambuur, défenseur) : `13/12/2026`, buteur à la `47e` d'une reprise de volée de l'entrée de la surface après un ballon arrêté repoussé par Paes.
- **joueurs/ismael_baouf.md** (Cambuur, défenseur central, capitaine selon BeSoccer) : `13/12/2026`, deux jaunes rapprochés, exclu à la `84e` pour une faute sur Ouazane.
- **joueurs/** gardiens : Paes (Ajax), arrêts devant Kvam et Binder, `1` but encaissé sur coup de pied arrêté ; Jansen (Cambuur), `2` buts encaissés sur `5` tirs cadrés, arrêt devant Arokodare.
- **entraineurs/michel.md** : `13/12/2026`, changements à la `56e`, `64e`, `65e` et `88e` ; les deux entrants offensifs de l'heure de jeu font le but de la victoire.
- **entraineurs/johan_plat.md** : `13/12/2026`, sans Hamache ; Henstra remplacé dès la pause (Kvam), quatre changements.
- **arbitres/jeroen_manschot.md** : `13/12/2026`, Ajax - Cambuur : `5` jaunes (`3 - 2`), `1` rouge par deuxième jaune (Baouf, `84e`), `21` fautes au total (`9 - 12`), `0` penalty relevé.

[Claude — Claude Duet]
