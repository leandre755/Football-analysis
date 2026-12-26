# Reverse-analyse — Kaizer Chiefs `1 - 1` TS Galaxy

- **Compétition et coup d'envoi** : Premier Soccer League (Betway Premiership, `13e` journée selon la fiche et starting11), mardi `15/12/2026`, `17:30` UTC, Moses Mabhida Stadium (Durban) selon ESPN et VAVEL, comme retenu par la fiche ; starting11 affiche encore FNB Stadium. Arbitre : Moses Mbhabeleli Kheswa (starting11).
- **Fiche d'avant-match** : Google Doc « 05_kaizer_chiefs_vs_ts_galaxy » du dossier Drive « 2026-12-15 » (onzes probables ; relecture indépendante datée du `14/12`, `23:58` UTC, prédiction inchangée). La copie Drive a été créée le `15/12` à `18:07` UTC, après le coup d'envoi, mais son texte est daté du `14/12` : c'est cette version qui est jugée. **Aucune reprise `H-1`** trouvée dans le dossier. Rangs, entraîneurs, chiffres de saison et onzes probables cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : VAVEL (direct du `15/12` : score à la pause, buts, passeurs et actions, cartons et minutes, remplacements, statistiques du match entier et de la première mi-temps, occasions de Galaxy avant la pause) ; ESPN, page du match `401901987` (statistiques d'équipe, onzes, paires de changements ; date du `15/12/2026` à `17:30` dans ses informations de match, du `16/12` dans son titre ; buts concordants avec VAVEL et starting11 : retenue) ; starting11.com (page mise à jour le `15/12`, `21:45` : score, minutes des buts, onzes, banc non utilisé, arbitre). Le compte rendu de kickoff.com n'a pas pu être lu (erreur du site).
- **Données manquantes** : buts attendus ; arrêts par mi-temps ; description de ce qui précède le but de Letsoalo (erreur de relance ou non). **La charnière de Chiefs se contredit** : Kwinika et Miguel selon starting11, Santos et Macheke selon ESPN ; Miguel, averti à la `76e` selon VAVEL sans qu'aucun changement ne le fasse entrer, est retenu titulaire (déduit) ; le second défenseur central reste **non tranché**. Les tirs diffèrent d'une unité pour Chiefs (`9` selon ESPN, `8` selon VAVEL). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx chiefs_galaxy_15_12.xlsx --out-md chiefs_galaxy_15_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `0 - 0` (VAVEL) | **Exact** |
| Score final | `1 - 0` (central), variantes `1 - 1` et `2 - 0` | `1 - 1` | Raté (variante `1 - 1` juste) |
| `MT / Fin` | `X / V1` | `X / X` | Raté |
| `1re MT / 2e MT` séparées | `X / V1` (`0 - 0` puis `1 - 0`) | `X / X` (`0 - 0` puis `1 - 1`) | Raté |
| **Prédiction principale : TS Galaxy ne marque pas avant la pause** | Note B `7,3 / 10` | `0` but de Galaxy avant la pause | **RÉUSSITE** |
| Prédiction secondaire non engagée : Kaizer Chiefs ne perd pas | `7,3` (pour la reverse) | `1 - 1` | Passée (non engagée) |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (VAVEL, minutes concordantes avec ESPN et starting11) : `50'` Ethan Chislett pour Chiefs (`1 - 0`), titulaire, frappe du droit dans le petit filet gauche de Maseti, servi par Mokwana ; `58'` Victor Letsoalo pour Galaxy (`1 - 1`), titulaire, frappe du droit du centre de la surface, servi par Zindoga. Aucun penalty. Ce qui précède la passe de Zindoga (récupération, erreur de Chiefs ou action construite) n'est pas décrit : origine **non tranchée**.
- **Occasions et ballon (Chiefs à domicile - Galaxy à l'extérieur)** :
  - *Première mi-temps* (VAVEL) : possession `60 % - 40 %` ; tirs `4 - 3`, dont cadrés `1 - 0` ; grosses occasions `0 - 1` ; corners `2 - 2`. Occasions de Galaxy décrites : `9e`, sur corner, Mahlambi servi par A. Williams, frappe-centre à côté ; `39e`, Mahlambi rentre dans la surface par la droite et frappe à côté.
  - *Match entier* : possession `65 % - 35 %` (VAVEL et ESPN), avantage Chiefs ; tirs `8 - 7` (VAVEL ; `9 - 7` selon ESPN) ; tirs cadrés `4 - 1`, avantage Chiefs ; arrêts `0 - 2` (Petersen `0`, Maseti `2`) ; grosses occasions `0 - 2`, avantage Galaxy (VAVEL) ; corners `4 - 3` ; hors-jeu `0 - 2` ; passes `607 - 325` (ESPN). Seconde mi-temps déduite par soustraction (VAVEL) : tirs `4 - 4`, cadrés `3 - 1`, grosses occasions `0 - 1`, corners `2 - 1`.
- **Discipline** (VAVEL) : fautes `16 - 16` ; cartons jaunes `3 - 3` (Chiefs : Chislett `60e`, Miguel `76e`, Duba `82e` ; Galaxy : Mbunjana vers la `60e`, Kakora `68e`, Fisher `84e`) ; `0` carton rouge.

## 2. Composition et lecture d'entraîneur

- **Kaizer Chiefs (Fernando Da Cruz, `4-2-3-1` selon starting11 et ESPN)** : Petersen (gardien, titulaire), Frosler, Cross (latéraux, titulaires) ; charnière : Miguel (titulaire, déduit : averti à la `76e`, aucun changement ne le fait entrer ; absent du onze ESPN) et Kwinika (titulaire selon starting11) ou Santos et Macheke (titulaires selon ESPN) : **non tranché** ; Mthethwa (titulaire), Maboe (titulaire sorti à la `72e`) ; Vilakazi (titulaire sorti à la `82e`), Chislett (titulaire sorti à la `63e`, buteur à la `50e`), Phili (titulaire sorti à la `63e`) ; Mokwana (titulaire en pointe, sorti à la `63e`, passeur à la `50e`). Entrants (paires selon ESPN, minutes selon VAVEL) : Shabalala (entrant à la `63e` pour Chislett), Duba (entrant à la `63e` pour Mokwana), Mmodi (entrant à la `63e` pour Phili), Ndlovu (entrant à la `72e` pour Maboe), Velebayi (entrant à la `82e` pour Vilakazi). Banc sans entrer selon starting11 : Bvuma, Monyane, Moloisane, Shinga.
- **Joueurs de Chiefs annoncés au pré-match** (onze probable : Petersen ; Solomons, Moloisane, Dortley, Mako ; Ndlovu, Maboe ; Vilakazi, Shabalala, Mmodi ; Duba) : Petersen, Maboe, Vilakazi (titulaires, conformes) ; **Moloisane** (banc sans entrer, starting11) ; **Dortley** (absent des deux listes selon starting11) ; **Mako** (absent des deux listes selon starting11) ; **Solomons** (absent des deux listes selon starting11) ; **Ndlovu** (entrant à la `72e` pour Maboe) ; **Shabalala**, **Duba**, **Mmodi** (entrants à la `63e`) ; Miguel, Kwinika, Mthethwa, Frosler, Mokwana, Phili, Velebayi, Bvuma, Flávio Silva, annoncés sur le banc probable (Miguel, Mthethwa, Frosler, Mokwana, Phili titulaires, Kwinika titulaire selon starting11 seulement ; Velebayi entrant ; Bvuma banc sans entrer ; **Flávio Silva** absent des deux listes, déduit : les quatre remplaçants sans entrer lus sur starting11 et les cinq entrants forment un banc de neuf sans lui). **Chislett, Cross, Monyane, Shinga** : non cités par la fiche. Sur les titulaires de la finale du `12/12` nommés par la fiche, six ne débutent pas (Moloisane, Dortley, Ndlovu, Mako, Duba, Mmodi) et la charnière annoncée (Moloisane, Dortley) est entièrement changée : **la condition (a) de `H-1` est remplie**, et aucune reprise n'a été faite. Le soupçon de suspension de Moloisane ou Miguel après la finale est levé : Moloisane est sur le banc, Miguel joue.
- **TS Galaxy (Admir Adžem, `4-1-4-1` selon starting11 et ESPN)** : Maseti (gardien, titulaire), Fisher (titulaire sorti à la `87e`), Mhlongo, L. Mathebula, Ngobeni (titulaires) ; Mbunjana (titulaire) ; Zindoga (titulaire, passeur à la `58e`), Kakora (titulaire sorti à la `68e`), A. Williams (titulaire), Mahlambi (titulaire sorti à la `76e` ; `75e` selon starting11) ; Letsoalo (titulaire, buteur à la `58e`). Entrants : Mvelase (entrant à la `68e` pour Kakora), Nkosi (entrant à la `76e` pour Mahlambi), Mahlangu (entrant à la `87e` pour Fisher). **Onze et système identiques à l'annonce.** Banc annoncé sans entrer (starting11) : Melusi Mathebula, Zulu, Xulu, Tati, Mdevulana, George ; Zandamela : absent des deux listes selon starting11.
- **Lecture d'entraîneur** (`Piste 25`, `Piste 35`) : Da Cruz fait entrer ses créateurs à la `63e`, à `1 - 1`, comme annoncé (premier changement entre la `65e` et la `69e` dans `8` matchs sur `11` selon la fiche) ; il a fait tourner l'effectif bien au-delà de ce que la fiche avait retenu au onze probable, ce que sa section 0 envisageait (« il a intérêt à faire souffler une partie des titulaires de samedi »). Adžem reconduit le onze du `06/12` et reste à une pointe une fois mené (George banc sans entrer).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Une première mi-temps où Chiefs a le ballon et Galaxy ne cadre rien** : `60 %` du ballon pour Chiefs, `4` tirs dont `1` cadré ; Galaxy `3` tirs, `0` cadré, mais `1` grosse occasion (VAVEL), avec deux tentatives de Mahlambi décrites (`9e` sur corner, `39e`). Pause `0 - 0`.
2. **Chiefs ouvre à la `50e`** : Chislett, titulaire non cité par la fiche, servi par Mokwana, titulaire annoncé sur le banc.
3. **Galaxy égalise huit minutes plus tard** (`58e`) : Letsoalo, du centre de la surface, servi par Zindoga, sur le seul tir cadré de Galaxy du match. Chiefs fait ensuite entrer Shabalala, Duba et Mmodi (`63e`), Ndlovu (`72e`), Velebayi (`82e`) : sur la seconde mi-temps, Chiefs cadre `3` tirs (déduit par soustraction) ; Maseti fait `2` arrêts sur le match, répartition par mi-temps non isolable au dossier.

### 3.2 Ce qui a tenu

- **Galaxy muet avant la pause** (`Note B`, `Piste 7`, `Lignes 1, 2`) : la fiche fondait l'événement sur la création très faible de Galaxy avant la pause à l'extérieur (`0,16` à `0,27` but attendu dans ses `4` déplacements depuis septembre, contre le `2e`, le `6e`, le `8e` et le `15e`), avec les mêmes attaquants et, sous Adžem à l'extérieur contre un mieux classé, un bloc qui défend d'abord. Onze, système et attaquants de Galaxy étaient tous là. *Création* avant la pause : `3` tirs, `40 %` du ballon, mais `1` grosse occasion (VAVEL) : un peu plus que le profil écrit. *Conversion* : `0` tir cadré, donc `0` but, sans arrêt de Petersen. L'événement a tenu par l'imprécision de Galaxy, pas par un gardien.
- **Le second appui (bloc domicile de Chiefs avant la pause)** : la fiche comptait `+0,3` pour une défense de Chiefs qui n'avait encaissé aucun but avant la pause en `4` réceptions, « avec la paire de milieux défensifs probable ». Mthethwa et Maboe ont débuté (paire que la fiche citait comme possible) ; la charnière, elle, n'était pas celle annoncée. Galaxy n'a cadré aucun tir avant la pause : le résultat est conforme, mais il a été obtenu avec une défense dont le mécanisme écrit (mêmes défenseurs) n'était présent qu'en partie.
- **La pause `0 - 0`** (`Piste 29`, gardée comme repère à lisibilité faible) : exacte.
- **Chiefs marque** (`Verrou 1`, partie Chiefs) : `1` but, à la `50e`, après la pause comme `6` de ses `7` buts à domicile selon la fiche. *Création* : `8` ou `9` tirs, `4` cadrés, `0` grosse occasion (VAVEL), `65 %` du ballon. *Conversion* : `1` but sur `4` tirs cadrés, Maseti `2` arrêts. Le buteur (Chislett) et le passeur (Mokwana) ne faisaient pas partie des porteurs nommés (Maboe, Ndlovu, Vilakazi, Duba, Shabalala) : le moment est conforme, le mécanisme écrit ne l'est pas.
- **Les entrées de Da Cruz** (`Piste 25`) : triple changement à la `63e` avec Shabalala, Duba et Mmodi, créateurs nommés par la fiche ; aucun but après leur entrée.

### 3.3 Pourquoi `1 - 1` au lieu de `1 - 0`

- **Galaxy marque dans le jeu, pour la première fois depuis le `25/08` selon la fiche** : la fiche écrivait que la seule voie documentée vers un but de Galaxy était une erreur de relance de la défense de Chiefs ou un penalty (`Piste 1`, `Verrou 1` sens B). Le but vient d'une frappe du centre de la surface sur une passe de Zindoga ; aucune source lue ne parle d'une erreur ni d'un penalty. Ce qui aurait permis de le voir : la fiche elle-même relevait que le seul `4-1-4-1` d'Adžem avait produit `2,53` buts attendus contre Richards Bay et que Galaxy « peut sortir si Chiefs lui laisse le ballon » ; et la défense de Chiefs était entièrement changée (condition (a) de `H-1`), ce dont la fiche écrivait qu'elle « renforcerait le risque d'erreur ». La part d'une défense remaniée dans le but de la `58e` n'est pas tranchée : l'action n'est pas décrite au-delà de la passe et de la frappe.
- **La finition de Galaxy** (`Piste 21b`) : « aucun finisseur de Galaxy en forme » ; Letsoalo convertit le seul tir cadré de Galaxy, une des deux grosses occasions de Galaxy sur le match (VAVEL). Un déficit de finition mesuré sur `5` matchs sans cause nommée n'interdisait pas un but sur une grosse occasion.
- **Le volet « Galaxy mené »** (`Piste 19/36`) : la fiche le laissait sans effet (trop peu de cas) et notait seulement qu'Adžem n'avait qu'un second attaquant sur le banc (George). Mené à la `50e`, Galaxy égalise à la `58e` avec son onze de départ, sans passer à deux pointes (George banc sans entrer). La fiche n'avait pas d'annonce pour ce cas, qui s'est réalisé.
- **Le volet « Chiefs mène »** : déclaré non mesurable au dossier ; réalisé de la `50e` à la `58e`, Chiefs encaisse huit minutes après avoir marqué. Ce qui s'est passé dans ces huit minutes (Chiefs recule ou non) n'est pas mesurable au dossier.
- **La fatigue après la finale** (`Piste 5`) : la fiche annonçait une seconde période plus ouverte si Da Cruz reconduisait les joueurs de la finale. Il ne les a pas reconduits ; la seconde période a bien été plus ouverte (`1 - 1`, `4` tirs de chaque côté contre `4 - 3` avant la pause), mais par une autre voie que celle écrite (condition non réalisée).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la pause sans but de Galaxy (attaque extérieure stérile, onze et système conformes), la pause `0 - 0`, le but de Chiefs après la pause, les entrées de Da Cruz après l'heure.
- **Lisible à `H-1`, non lu** : la rotation large de Chiefs (six titulaires de la finale hors du onze, charnière changée), condition de réanalyse écrite dans la fiche.
- **Part de hasard non tranchée** : une égalisation sur la seule frappe cadrée de Galaxy ; sa difficulté (buts attendus) n'est pas au dossier.
- **Non tranché** : la charnière exacte de Chiefs, ce qui précède le but de Letsoalo, les raisons des absences de Dortley, Mako et Solomons.

## 4. Ce que la note aurait dû dire

- **Note B `7,3 / 10` sur « TS Galaxy ne marque pas avant la pause »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). La fiche annonçait un apport de `+0,1` (« cas courant, notre lecture n'ajoute presque rien ») : le résultat ne contredit pas ce calibrage. La cause `+0,4` (création de Galaxy avant la pause à l'extérieur) s'est vérifiée en tirs cadrés (`0`) mais pas tout à fait en occasions (`1` grosse occasion) ; la cause `+0,3` (bloc de Chiefs) a joué avec une défense remaniée, ce que l'irrégularité (`-0,2`) prévoyait sans le chiffrer.
- **Note A `4,5 / 10`** : le score à la pause est exact, le score final tombe sur une variante écrite (`1 - 1`). Résultat compatible avec une lisibilité faible à moyenne.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` (plafond) | Chiefs `1` (plancher `1`, plafond `2`), Galaxy `0` (plancher `0`, plafond `1`) | `1 - 1` | Juste pour Chiefs ; faux au centre pour Galaxy (plafond atteint) |
| `Verrou 2` (scénario) | `0 - 0` à la pause, seconde période `1 - 0` ; variante `1 - 1` par erreur ou penalty | `0 - 0`, seconde période `1 - 1`, but de Galaxy dans le jeu | Juste sur la pause ; faux sur la seconde période (variante atteinte par une autre voie) |
| `Piste 7` | bloc prudent d'Adžem avant la pause à l'extérieur contre un mieux classé | `40 %` du ballon, `3` tirs, `0` cadré, `1` grosse occasion avant la pause | Juste |
| `Piste 29` | `0 - 0` à la pause gardé comme repère, lisibilité faible | `0 - 0` | Juste |
| `Piste 5` | seconde période plus ouverte si Da Cruz reconduit les joueurs de la finale | six titulaires de la finale hors du onze | Rien à juger : condition jamais réalisée (joueurs de la finale non reconduits) |
| `Piste 17` | risque d'entame molle de Chiefs, sans effet chiffré | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | voie la plus probable d'un but de Galaxy : erreur de relance ou penalty | but de Letsoalo du centre de la surface sur passe de Zindoga ; ni erreur ni penalty décrits | Faux sur la voie décrite ; une erreur en amont reste non tranchée |
| `Pistes 12 et 21b`, Chiefs | finisseurs en déficit (Duba, Vilakazi, Mmodi) | buteur Chislett (non cité) ; `1` but sur `4` cadrés ; Duba et Mmodi entrants à la `63e`, sans but | Rien à juger : non mesurable au dossier (tirs et buts attendus individuels absents) |
| `Pistes 12 et 21b`, Galaxy | aucun finisseur en forme | Letsoalo marque sur le seul tir cadré de Galaxy | Faux |
| `Piste 13` | report des buts après la pause sans moteur prouvé, sans poids | buts à la `50e` et à la `58e` | Rien à juger : sans effet prévu au pré-match |
| `Piste 19/36` volet « Galaxy mené » | trop peu de cas pour un profil ; passage à deux pointes possible (George), sans exemple | réalisé à la `50e` ; égalisation à la `58e` avec une seule pointe, George banc sans entrer | Lacune : condition réalisée sans annonce ; pas de passage à deux pointes (conforme à l'absence d'exemple) |
| `Piste 19/36` volet « Chiefs mène » | non mesurable au dossier | réalisé de la `50e` à la `58e` ; égalisation encaissée huit minutes après | Lacune : condition réalisée sans annonce |
| `Piste 25` | Da Cruz fait entrer ses créateurs vers la `65e` | triple changement à la `63e` (Shabalala, Duba, Mmodi) | Juste |
| `Piste 35`, onzes annoncés | onzes probables, `4-2-3-1` et `4-1-4-1` ; rotation de Chiefs inconnue | Galaxy : onze et système conformes ; Chiefs : six titulaires de la finale hors du onze, charnière changée, Chislett titulaire non cité | Partiel (Galaxy juste, Chiefs faux) |
| `Piste 32` | sans asymétrie nette | — | Rien à juger : sans effet prévu au pré-match |
| `Lignes 1, 2, 4` | bloc de Chiefs avant la pause ; stérilité extérieure de Galaxy ; Chiefs (`5e`) finit par marquer contre le `13e` | `0` tir cadré de Galaxy avant la pause ; Chiefs marque à la `50e` ; Galaxy marque dans le jeu à la `58e` | Juste sur la pause ; trompeur sur le match entier |
| `Ligne 5` | gardiens neutres, sans poids | Petersen `0` arrêt ; Maseti `2` arrêts | Rien à juger : sans effet prévu au pré-match (poids nul) |
| `Ligne 6` | inconnue : la rotation de Chiefs ; banc de Chiefs plus fort | rotation large ; banc de Chiefs sans but | Juste sur l'inconnue signalée ; le banc n'a rien produit |
| `Ligne 7` | corners non retenus comme prédiction | corners `4 - 3` (Chiefs - Galaxy) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison : coupe comptée pour la fatigue et le moral | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 2, 6, 8, 11, 14, 16, 18, 20, 21a, 22, 23, 24, 26, 27, 28, 30, 31, 33, 34` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (reprise `H-1` obligatoire quand la fiche l'écrit)** : la fiche avait elle-même fixé la condition (a) « si `5` titulaires ou plus de la finale ne débutent pas, ou si la charnière de Chiefs est entièrement changée, réanalyser ». Les deux étaient réunies. La prédiction de pause a tenu, mais la fiche n'a jamais confronté son mécanisme (bloc de Chiefs avec ses défenseurs habituels) à la défense réellement alignée.
- **Proposition (`Piste 1`, sens B)** : « seule voie documentée : erreur ou penalty » ne vaut que si l'adversaire n'a aucune grosse occasion dans son profil récent. Ici, la fiche relevait `2` grosses occasions de Galaxy contre Richards Bay sous Adžem ; une stérilité mesurée surtout sous d'autres entraîneurs ne ferme pas la voie du jeu.
- **Confirmation (Cause n°3, création contre conversion, dans l'autre sens)** : Galaxy cadre `1` tir sur le match et marque ; Chiefs cadre `4` tirs et marque `1` fois. La conversion d'un seul match ne suit pas le volume, ni dans un sens ni dans l'autre.

## 7. À reporter dans `acteurs/`

- **equipes/kaizer_chiefs.md** (à créer) : `15/12/2026`, Chiefs `1 - 1` Galaxy (pause `0 - 0`) à Moses Mabhida ; `65 %` du ballon, `4` tirs cadrés, `0` grosse occasion (VAVEL) ; encore `0` but encaissé avant la pause à domicile (`5` réceptions) ; rotation large `76` heures après la finale (Moloisane banc sans entrer ; Dortley, Mako, Solomons absents des deux listes selon starting11 ; Ndlovu, Duba, Mmodi entrants).
- **equipes/ts_galaxy.md** : `15/12/2026`, premier but dans le jeu depuis le `25/08` selon la fiche (Letsoalo, `58e`, passe de Zindoga) ; `1` tir cadré sur le match ; `0` tir cadré avant la pause ; même onze en `4-1-4-1` que le `06/12` ; reste à une pointe une fois mené.
- **joueurs/ethan_chislett.md** (Chiefs, milieu offensif, à créer) : `15/12/2026`, titulaire, buteur du droit à la `50e` (passe de Mokwana), averti à la `60e`, sorti à la `63e`.
- **joueurs/elias_mokwana.md** (Chiefs, à créer) : `15/12/2026`, titulaire en pointe, passeur à la `50e`, sorti à la `63e`.
- **joueurs/victor_letsoalo.md** (Galaxy, avant-centre, à créer) : `15/12/2026`, buteur du droit du centre de la surface à la `58e` (passe de Zindoga) ; premier but dans le jeu de Galaxy depuis le `25/08` selon la fiche.
- **joueurs/junior_zindoga.md** (Galaxy, ailier, à créer) : `15/12/2026`, passeur du but de la `58e`.
- **joueurs/seluleko_mahlambi.md** (Galaxy, ailier gauche, à créer) : `15/12/2026`, deux frappes à côté avant la pause (`9e` sur corner, `39e` en rentrant par la droite), sorti à la `76e`.
- **joueurs/inacio_miguel.md** (Chiefs, défenseur central) : `15/12/2026`, titulaire (déduit : averti à la `76e` sans entrée relevée ; ESPN ne le place pas dans le onze) ; donc pas suspendu après la finale.
- **joueurs/** gardiens : Petersen (Chiefs) `0` arrêt, `1` but encaissé sur le seul tir cadré adverse ; Maseti (Galaxy) `2` arrêts, `1` but encaissé.
- **entraineurs/fernando_da_cruz.md** (à créer) : `15/12/2026`, `76` heures après la finale, change six titulaires de la finale et sa charnière ; premier changement à la `63e` (triple : Shabalala, Duba, Mmodi), à `1 - 1`.
- **entraineurs/admir_adzem.md** (à créer) : `15/12/2026`, troisième match de championnat ; même onze et `4-1-4-1` qu'au match précédent ; à l'extérieur contre le `5e`, `40 %` du ballon avant la pause, `0` tir cadré ; mené à la `50e`, reste à une pointe (George banc sans entrer) et égalise à la `58e` ; premiers changements à la `68e`.
- **arbitres/moses_kheswa.md** (à créer) : `15/12/2026`, Chiefs - Galaxy ; `6` jaunes (`3 - 3`), `0` rouge, `32` fautes, aucun penalty.

[Claude — Claude Duet]
