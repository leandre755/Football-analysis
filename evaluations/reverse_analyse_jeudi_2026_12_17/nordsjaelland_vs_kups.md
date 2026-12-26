# Reverse-analyse — FC Nordsjælland `5 - 1` KuPS

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` journée, jeudi `17/12/2026`, `20:00` UTC, Right to Dream Park (Farum, pelouse synthétique selon la fiche). Arbitre : Mateo Erceg (t-online). Spectateurs : `2 252` (t-online).
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/06_nordsjlland_vs_kups.md` (compositions officielles inconnues, aucune reprise `H-1` trouvée dans la fiche ni dans `INDEX.md`). Les rangs, séries et chiffres d'avant-match cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : t-online (téléscripteur : buts, passes décisives, penalty, occasions, cartons, remplacements, systèmes, statistiques), Sky Sport Allemagne (page match, onglets « Daten » et « Aufstellung » : buts, remplacements, statistiques détaillées, titulaires et bancs). Aucun compte rendu de presse lu.
- **Données manquantes** : buts attendus, découpage par mi-temps des statistiques (corners compris), postes exacts des titulaires (systèmes donnés par t-online, répartition **déduite**), action qui précède la faute du penalty de la `76e`, origine du but de KuPS au-delà de « tir de très près ». Les deux sources diffèrent sur quelques totaux (tirs `20` contre `19`, cadrés `13` contre `12`, possession `60,1 %` contre `59,3 %`, corners `12` contre `9` pour Nordsjælland) : les chiffres Sky sont retenus, l'écart est signalé. Un article de livescore (date exacte non écrite, « jeudi soir ») place le but de Boe Rasmussen à la `74e` et celui de KuPS à la `90+3e` : minutes de t-online et Sky retenues, écart signalé. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx nordsjaelland_kups_17_12.xlsx --out-md nordsjaelland_kups_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Nordsjælland devant) | `2 - 0` | Raté (issue juste) |
| Score final | `2 - 0` (central), variantes `3 - 0` et `2 - 1` | `5 - 1` | Raté (issue juste) |
| `MT / Fin` | `V1 / V1` | `V1 / V1` | Juste |
| `1re MT / 2e MT` séparées | `V1 / V1` (`1 - 0` puis `1 - 0`) | `V1 / V1` (`2 - 0` puis `3 - 1`) | Juste |
| **Prédiction principale : Nordsjælland marque au moins `2` buts** | Note B `6,3 / 10` (piégeux) | `2e` but à la `44e` (Adel), `5` au total | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (t-online et Sky concordants ; score recalculé à chaque but) : `37'` Ibrahim Adel (`1 - 0`), pied droit au centre de la surface, passe décisive de Lähteenmäki ; `44'` Adel (`2 - 0`), pied droit côté droit des six mètres, passe en profondeur de Hjalte Boe Rasmussen ; `55'` Prince Amoako (`3 - 0`), pied droit au centre de la surface (t-online donne `54e` dans le texte du téléscripteur) ; `72'` Boe Rasmussen (`4 - 0`), pied gauche au centre de la surface ; `76'` Adel sur **penalty** (`5 - 0`), après une faute d'Arttu Lötjönen dans la surface — l'action qui précède la faute n'est pas décrite : part de hasard **non tranchée** ; `90+2'` Joslyn Luyeye-Lutumba pour KuPS (`5 - 1`), pied droit de très près, but confirmé par la vidéo ; origine de l'action non tranchée.
- **Occasions et ballon (Nordsjælland à domicile - KuPS à l'extérieur, match entier, Sky « Daten »)** : tirs `20 - 11`, avantage Nordsjælland ; cadrés `13 - 3` ; non cadrés `4 - 6` ; contrés `3 - 2` ; arrêts des gardiens `2 - 8` (Hansen `2`, Kreidl `8`) ; grosses occasions manquées `4 - 2` ; occasions créées `14 - 7` ; ballons touchés dans la surface adverse `58 - 11` ; centres `22 - 9` ; possession `60,1 % - 39,9 %` ; corners `12 - 1` (t-online : `9 - 1`) ; hors-jeu `0 - 1`. Part de ces totaux avant et après la pause : non isolable au dossier. Buts attendus : absents des sources lues.
- **Discipline** : fautes `9 - 11` (Sky ; t-online `9 - 9`) ; jaunes `1 - 1` (Adel `9e`, Adams `32e`, tous deux pour tacle imprudent selon t-online) ; `0` rouge ; `1` penalty sifflé (pour Nordsjælland).

## 2. Composition et lecture d'entraîneur

- **Nordsjælland (Jens Olsen selon la fiche, `3-4-3` selon t-online)**, titulaires lus sur Sky « Aufstellung », postes **déduits** : Hansen (gardien) ; Nelsson, Salquist, Brink ; Ankersen (sorti à la `65e`), Janssen (sorti à la `66e`), Lähteenmäki ; Norheim (sorti à la `65e`), Boe Rasmussen (sorti à la `80e`, buteur et passeur), Adel (triplé), Amoako (sorti à la `80e`, buteur). Entrants : Walker (entrant à la `65e` pour Ankersen), Rutkjær (entrant à la `65e` pour Norheim), Heyde (entrant à la `66e` pour Janssen), Berthelsen (entrant à la `80e` pour Amoako), Faber (entrant à la `80e` pour Boe Rasmussen). Banc sans entrer : Eriksson, Søndenbroe, Gustafsen, Tuka.
- **Joueurs de Nordsjælland annoncés au pré-match** : Hansen, Salquist, Ankersen, Janssen, Brink, Norheim, Adel (titulaires ; les « sept de Split » tous reconduits) ; Nelsson et Lähteenmäki, retour « probable » (titulaires, conformes) ; Boe Rasmussen, pointe possible (titulaire) ; Lind, pointe ou créateur annoncé (absent des deux listes : **écart**) ; Markmann, statut inconnu (absent des deux listes) ; Heyde (entrant à la `66e`) ; Walker (entrant à la `65e`) ; Gustafsen (banc sans entrer) ; Sadio, Acquah (absents des deux listes) ; « Prince Junior » du dernier onze (identité avec Prince Amoako, titulaire et buteur, **non tranchée**) ; Røjkjær (identité avec « Villads Rutkjær », entrant à la `65e`, **non tranchée**) ; Alio et Mohammed, blessés selon la fiche (absents des deux listes). Système : `3-4-3`, conforme.
- **KuPS (Miika Nuutinen selon la fiche, `4-2-3-1` selon t-online)**, titulaires lus sur Sky « Aufstellung », postes **déduits** : Kreidl (gardien) ; Savolainen, Adams (sorti à la `77e`), Lötjönen, Jorginho (sorti à la `68e`) ; Gasc, Jyry ; Luyeye-Lutumba (buteur), Eskesen (sorti à la `59e`), Aiki (sorti à la `59e`) ; Parzyszek (sorti à la `68e`). Entrants : Antwi (entrant à la `59e` pour Eskesen), Engvall (entrant à la `59e` pour Aiki), Moreno (entrant à la `68e` pour Parzyszek), Kujasalo (entrant à la `68e` pour Jorginho), Hämäläinen (entrant à la `77e` pour Adams). Banc sans entrer : Heiskanen, Riihimäki, Heinonen, Touray, Puukko.
- **Joueurs de KuPS annoncés au pré-match** : Pennanen, suspendu (absent des deux listes, conforme) ; Kreidl, gardien possible (titulaire) ; Riihimäki, gardien possible (banc sans entrer) ; Lötjönen et Adams, charnière probable (titulaires) ; Gasc (titulaire) ; Jyry, associé possible de Gasc (titulaire) ; Samuel Pasanen (absent des deux listes) ; Parzyszek, pointe probable (titulaire, sorti à la `68e`) ; Eskesen, Aiki, Luyeye-Lutumba, ailiers cités (titulaires) ; Savolainen (titulaire) ; Hämäläinen (entrant à la `77e`) ; Kujasalo, Antwi (entrants à la `68e` et à la `59e`) ; Moreno (entrant à la `68e`) ; Engvall (entrant à la `59e`). Système : `4-2-3-1`, conforme.
- **Lecture d'entraîneur** (`Piste 35`, section `0`) : la fiche avait bien lu les deux systèmes, le gardien Hansen, le retour de Nelsson et Lähteenmäki, la charnière et le double pivot de KuPS, et l'absence de Pennanen. La rotation danoise qu'elle redoutait après la coupe n'a pas eu lieu : les sept titulaires de Split ont débuté, seul Lind manque. La condition `H-1` qu'elle posait (au moins deux des quatre buteurs Adel, Lind, Norheim, Boe Rasmussen titulaires) est remplie avec trois. Premiers changements : KuPS à la `59e` (doublé), Nordsjælland à la `65e` (triplé), au-delà de la fourchette danoise relevée par la fiche (`46e`–`64e`), alors que le match était à `3 - 0`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Une première demi-heure sans but, puis deux buts en sept minutes avant la pause** : tentatives danoises de Boe Rasmussen (`11e`, arrêtée) et Amoako (`28e`, contrée), finlandaises d'Eskesen (`18e`, contrée), Jorginho (`30e`, à côté) et Gasc (`34e`, au-dessus) selon t-online. Adel marque à la `37e` (servi par Lähteenmäki) et à la `44e` (servi en profondeur par Boe Rasmussen).
2. **Le match se plie entre la `55e` et la `76e`** : Amoako (`55e`), Boe Rasmussen (`72e`), Adel sur penalty (`76e`). Entre-temps, Kreidl arrête Ankersen (`50e`), Boe Rasmussen (`53e`), Janssen (`58e`), Amoako (`61e`) et Adel (`64e`).
3. **KuPS ne cadre que trois fois** : Luyeye-Lutumba à la `37e` (arrêté), à la `66e` (arrêté) et le but de la `90+2e`, à `5 - 0`.

### 3.2 Ce qui a tenu

- **La prédiction « au moins `2` buts »** (`Note B`, `Lignes 1, 2, 4`, `Verrou 1` plancher) : la fiche la fondait sur un bloc finlandais repoussé dans son `4-2-3-1`, qui concédait au moins `1,79` but attendu à chacun de ses cinq adversaires de phase de ligue, privé de son seul milieu porteur de balle (Pennanen), face à des finisseurs danois en forme. Ces conditions étaient présentes : même `4-2-3-1`, Pennanen absent des deux listes, Adel titulaire. *Création*, sur le match entier : `20` tirs, `13` cadrés, `58` ballons touchés dans la surface, `14` occasions créées, `12` corners pour Nordsjælland. *Conversion*, à part : `5` buts sur `13` tirs cadrés, dont `4` dans le jeu courant et `1` penalty ; Adel `3` buts, Amoako et Boe Rasmussen `1` chacun ; `4` grosses occasions manquées en plus. Le `2e` but arrive à la `44e` : la prédiction ne dépend pas d'un fait tardif.
- **Le refus du `0 - 0` à la pause et le temps fort d'avant la pause** (`Pistes 13, 24, 29`) : la fiche refusait le `0 - 0` parce que KuPS concède avant la pause dans `4` de ses `5` matchs de phase de ligue, et retenait un « pilonnage d'usure avant la pause (`31'-45+'`) ». Les deux buts tombent à la `37e` et à la `44e`. Elle annonçait aussi une première mi-temps danoise « plus fournie que d'habitude en phase de ligue » (`2` buts avant la pause en `5` matchs) parce que KuPS laisse ce volume à tous : `2` buts avant la pause dans ce seul match. Le volume de première mi-temps (tirs) n'est pas isolable au dossier ; les buts le sont.
- **KuPS mené à la pause dehors** (`Piste 19`) : la fiche relevait `2` secondes périodes perdues sur `2` (`0 : 3`) dans ce cas. Seconde période `3 - 1` pour Nordsjælland, le but finlandais à la `90+2e`.
- **Nordsjælland qui continue d'appuyer en menant** (`Piste 19`, volet « menant ») : profil jugé plausible contre un adversaire faible ; Nordsjælland marque `3` fois en seconde période en menant `2 - 0`.
- **La finition des deux camps** (`Piste 21b`) : Adel, noté au-dessus de ses occasions, marque trois fois ; Parzyszek et Moreno, notés en dessous, ne marquent pas. Le but finlandais vient de Luyeye-Lutumba, non classé par la fiche.
- **La création finlandaise quasi nulle** (`Pistes 11 et 12`, `Verrou 1` KuPS) : `11` tirs, `3` cadrés, `11` ballons touchés dans la surface ; `1` but, dans le plafond annoncé (`1`).

### 3.3 Pourquoi `2 - 0` et `5 - 1` au lieu de `1 - 0` et `2 - 0`

- **Le plafond à `3` reposait sur une rotation qui n'a pas eu lieu** (`Verrou 1`, `Piste 5`) : la fiche refusait `3` au centre parce que la création danoise à domicile en phase de ligue n'avait été que de `1,28` but attendu par match, que l'efficacité était au-dessus de la normale (`10` buts pour `5,74` attendus) et qu'une rotation au milieu après la coupe était « probable ». Le onze aligné est le plus fort disponible (les sept de Split plus Nelsson et Lähteenmäki), sans le Lind annoncé. La création à `1,28` but attendu avait été mesurée à domicile contre le CSKA et le Panathinaïkos, deux adversaires qui menaient `0 - 1` à la pause selon la fiche ; contre un KuPS qui ne cadre que `3` fois et ne mène jamais, cet état de score n'était pas présent (lien entre ce score et la création danoise : déduit, non mesuré). La fiche avait elle-même écrit que la boussole (`2,60` buts attendus danois) servait de « borne haute » ; le réel la dépasse par la conversion (`5` sur `13` cadrés), pas seulement par la création.
- **« L'efficacité danoise peut redescendre »** (`Note B`, `−0,3`) : elle n'est pas redescendue sur ce match ; ce retrait reposait sur un écart buts - buts attendus sur `5` matchs sans cause nommée (blessure, gardiens adverses, qualité de frappe). Un seul match ne dit pas qu'il fallait le retirer ou non.
- **Le penalty de la `76e`** : `5 - 0` sur une faute de Lötjönen ; l'action d'origine n'est pas décrite, et ce but tombe à `4 - 0`, sans effet sur la prédiction.
- **« La fin de match danoise peut baisser après la `70e` »** (`Piste 5`) : Nordsjælland marque à la `72e` et à la `76e` avec ses quatre offensifs reconduits (Adel et Boe Rasmussen encore sur le terrain) ; la baisse annoncée ne s'est pas produite.
- **Les changements d'Olsen** : la fiche relevait des premiers changements entre la `46e` et la `64e` ; ils arrivent à la `65e`, à `3 - 0`. L'état du score explique peut-être ce retard (déduit, non vérifiable).
- **Les avertissements** (`Piste 8`) : la fiche annonçait `3` à `5` jaunes avec un arbitre au-dessus de la moyenne ; `2` jaunes seulement, avec `20` fautes sifflées (Sky).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le sens du match, les deux buts danois, leur moment avant la pause, la victoire en seconde période, la panne finlandaise, le triplé d'Adel dans la logique de sa forme.
- **Mal pondéré** : l'ampleur, plafonnée à `3` sur une rotation probable et une création mesurée contre deux adversaires qui menaient à la pause.
- **Non tranché** : l'action du penalty, celle du but de KuPS.

## 4. Ce que la note aurait dû dire

- **Note B `6,3 / 10` sur « Nordsjælland marque au moins `2` buts »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement est passé dès la `44e`, par le mécanisme annoncé (bloc finlandais repoussé, finisseurs danois en forme, capitaine finlandais absent). Les deux retraits pour l'efficacité au-dessus de la normale (`−0,3`) et l'irrégularité liée à la rotation (`−0,3`) ne se sont pas vérifiés ici ; l'apport affiché (`+0,3`) n'est pas contredit.
- **Note A `5,5 / 10`** : juste sur ce que la fiche disait (« le sens est lisible, le score exact non ») ; le score réel (`5 - 1`) est hors des variantes.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Nordsjælland | plancher `2`, centre `2`, plafond `3` | `5` buts | Juste sur le plancher ; faux sur le plafond |
| `Verrou 1`, KuPS | plancher `0`, centre `0`, plafond `1` | `1` but à la `90+2e` | Juste (plafond) |
| `Verrou 2` | `1 - 0` puis `1 - 0` | `2 - 0` puis `3 - 1` | Juste sur les issues par période ; faux sur l'ampleur |
| `Lignes 1, 2, 4` | bloc finlandais repoussé contre tous les rangs ; écart nettement danois | `20` tirs contre `11`, `58` ballons touchés dans la surface contre `11`, `5 - 1` | Juste |
| `Ligne 5` | gardien finlandais quasi neutre ou inconnu ; efficacité danoise au-dessus de la normale | Kreidl titulaire, `8` arrêts, `5` buts encaissés ; Nordsjælland `5` buts sur `13` cadrés | Juste sur l'absence de sauvetage finlandais ; faux sur un retour de l'efficacité danoise ; buts évités non mesurables au dossier |
| `Ligne 6` | Pennanen absent ; producteurs danois présents, Adel et Lind incertains | Pennanen absent des deux listes ; Adel titulaire (`3` buts), Lind absent des deux listes | Juste |
| `Ligne 7` | levier corners non retenu | corners `12 - 1` | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison vérifiée | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | sans effet prévu si deux des trois défenseurs de Split débutent | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 2` | aucun face-à-face | — | Rien à juger : non mesurable au dossier (face-à-face absent du pack) |
| `Piste 5` | si les quatre offensifs sont reconduits, la fin de match danoise peut baisser après la `70e` | offensifs reconduits ; buts à la `72e` et à la `76e` | Faux |
| `Piste 6` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 7` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 8` | `3` à `5` avertissements | `2` jaunes | Faux |
| `Piste 9` | contexte seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 11 et 12` | KuPS en crise de création et d'efficacité ; Nordsjælland crée de vraies grosses occasions | KuPS `3` cadrés, `1` but ; Nordsjælland `13` cadrés, `5` buts, `4` grosses occasions manquées | Juste |
| `Piste 13` | première mi-temps danoise plus fournie que d'habitude | `2` buts avant la pause (contre `2` en `5` matchs de phase selon la fiche) | Juste |
| `Piste 14` | presse sans bascule | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 16` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 17` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 18` | donnée absente | — | Rien à juger : non mesurable au dossier (pertes de balle et dribbles subis absents du pack) |
| `Piste 19/36` volet « Nordsjælland menant » | continue d'appuyer (plausible) ; garde le ballon, KuPS sort un peu | devant dès la `37e`, `3` buts de plus après la pause ; but finlandais à `5 - 0` | Juste sur la continuité offensive ; sortie finlandaise non mesurable au dossier (statistiques par période absentes) |
| `Piste 19/36` volet « Nordsjælland mené » | double changement de la pause comme outil | condition jamais réalisée | Rien à juger : condition jamais réalisée (Nordsjælland jamais mené) |
| `Piste 19` volet « KuPS mené à la pause dehors » | secondes périodes perdues (`0 : 3` sur `2`) | seconde période `3 - 1` pour Nordsjælland | Juste |
| `Piste 36` volet « à `0 - 0` » | Nordsjælland a le ballon, KuPS défend reculé | `60,1 %` sur le match entier ; part de la période `0 - 0` (jusqu'à la `37e`) | Rien à juger : non mesurable au dossier (statistiques par période absentes) |
| `Piste 20` | surveillance seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 21a` | avertissements surtout pour les milieux danois qui coupent les transitions | Adel averti à la `9e` ; un seul jaune danois | Juste en partie (un joueur cité par la fiche averti, volume plus faible) |
| `Piste 21b` | Adel et Lind en forme ; Parzyszek et Moreno en dessous | Adel `3` buts ; Lind absent ; Parzyszek et Moreno `0` | Juste |
| `Piste 22` | KuPS sans Pennanen repoussé plus bas, couloir droit isolé | `39,9 %` du ballon, `11` ballons touchés dans la surface ; côté des buts non décrit | Juste sur le recul ; couloir non mesurable au dossier |
| `Piste 23` | sans objet | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 24` | `0 - 0` refusé | `5 - 1` | Juste |
| `Piste 25` | Olsen tourne sans toucher au gardien ; Nuutinen change tard, ne touche pas au système | pas de rotation danoise, Hansen titulaire ; KuPS en `4-2-3-1`, premiers changements à la `59e` | Juste sur Nuutinen ; volet rotation d'Olsen : condition jamais réalisée (pas de rotation) |
| `Piste 29` | porte `ET` refusée ; pilonnage `31'-45+'` | `2 - 0` à la pause, buts à la `37e` et à la `44e` | Juste |
| `Piste 30` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 31` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 32` | menace danoise principale par la gauche (Adel, Lähteenmäki) | Lähteenmäki passeur à la `37e` ; côté des actions non décrit | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 33` | repli finlandais possible, non annoncé | `4-2-3-1` (t-online) | Rien à juger : condition jamais réalisée (pas de repli de système) |
| `Piste 34` | si Nordsjælland mène à la pause, ses corners baissent après | corners par mi-temps absents | Rien à juger : non mesurable au dossier (corners par mi-temps absents) |
| `Piste 35` | `3-4-3`, Hansen, retour de Nelsson et Lähteenmäki, Lind ou Boe Rasmussen en pointe ; KuPS `4-2-3-1` sans Pennanen | tout conforme, sauf Lind absent des deux listes et pas de rotation | Juste |
| `Pistes 26 à 28` | non applicables | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Verrou 1`, plafond)** : un plafond abaissé au nom d'une rotation « probable » doit être réécrit à `H-1` si le onze aligné est le plus fort disponible ; sans reprise `H-1`, le plafond reste lié à cette condition et doit être écrit comme tel (« `3` si rotation, plus si onze complet »).
- **Proposition (création mesurée contre des adversaires qui mènent)** : une création domicile mesurée dans des matchs où l'adversaire menait à la pause (CSKA, Panathinaïkos) ne vaut pas contre un adversaire qui ne cadre presque jamais ; écrire contre quel état du score elle a été obtenue avant de l'utiliser comme frein.
- **Confirmation (Cause n°3, sens inverse)** : ici création et conversion vont dans le même sens (`13` tirs cadrés, `5` buts) ; la fiche avait bien séparé les deux, mais avait retiré `0,3` pour une conversion « au-dessus de la normale » sans cause nommée.

## 7. À reporter dans `acteurs/`

- **equipes/nordsjaelland.md** : `17/12/2026`, Nordsjælland `5 - 1` KuPS (pause `2 - 0`) ; `3-4-3` ; onze complet malgré le `3e` match en `8` jours (sept titulaires de Split plus Nelsson et Lähteenmäki) ; `20` tirs, `13` cadrés, `12` corners, `60,1 %` du ballon ; `2` buts avant la pause, comme à Split selon la fiche ; continue de marquer en menant.
- **equipes/kups.md** (à créer) : `17/12/2026`, `4-2-3-1` sans Pennanen ; `11` tirs, `3` cadrés, `11` ballons touchés dans la surface ; mené à la pause, perd sa seconde période (`3e` fois sur `3` dehors, déduit de la fiche) ; premier but après quatre matchs de phase de ligue sans marquer (selon la fiche : aucun depuis Trabzonspor), à `5 - 0`.
- **joueurs/ibrahim_adel.md** : `17/12/2026`, titulaire tout le match, triplé (`37e`, `44e`, `76e` sur penalty), averti à la `9e`.
- **joueurs/hjalte_boe_rasmussen.md** (à créer) : `17/12/2026`, titulaire, passe décisive à la `44e`, buteur à la `72e`, sorti à la `80e`.
- **joueurs/prince_amoako.md** (à créer) : `17/12/2026`, titulaire, buteur à la `55e`, sorti à la `80e` ; identité avec le « Prince Junior » du dernier onze connu à confirmer.
- **joueurs/juho_lahteenmaki.md** (piston, à créer) : `17/12/2026`, titulaire, passe décisive à la `37e`.
- **joueurs/andreas_hansen.md** : `17/12/2026`, titulaire, `2` arrêts, `1` but encaissé à la `90+2e`.
- **joueurs/johannes_kreidl.md** (gardien, KuPS, à créer) : `17/12/2026`, titulaire, `8` arrêts, `5` buts encaissés ; Riihimäki banc sans entrer.
- **joueurs/arttu_lotjonen.md** (défenseur, KuPS, à créer) : `17/12/2026`, titulaire, concède le penalty de la `76e`.
- **joueurs/joslyn_luyeye_lutumba.md** (KuPS, à créer) : `17/12/2026`, titulaire, `3` tentatives nommées par t-online dont `2` arrêtées, buteur à la `90+2e`.
- **joueurs/alexander_lind.md** : `17/12/2026`, absent des deux listes (motif non donné par les sources).
- **entraineurs/jens_olsen.md** (à créer) : `17/12/2026`, pas de rotation malgré le calendrier ; premiers changements à la `65e` (triplé) à `3 - 0`.
- **entraineurs/miika_nuutinen.md** (à créer) : `17/12/2026`, `4-2-3-1` reconduit ; premiers changements à la `59e` (doublé), à `2 - 0`.
- **arbitres/mateo_erceg.md** (à créer) : `17/12/2026`, `2` jaunes (sous la fourchette de `3` à `5` annoncée), `0` rouge, `1` penalty sifflé, `20` fautes sifflées (Sky).

[Claude — Claude Duet]
