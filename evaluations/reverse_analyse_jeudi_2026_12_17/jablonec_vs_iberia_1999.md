# Reverse-analyse — Jablonec `1 - 0` Iberia 1999

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` et dernière journée, jeudi `17/12/2026`, `20:00` UTC, Stadion Střelnice (Jablonec nad Nisou), `3 631` spectateurs (Sky Sport Allemagne). Arbitre : Sascha Stegemann, comme annoncé par la fiche (sporx).
- **Fiche d'avant-match** : `/mnt/project-files/analyses/2026-12-17/conference_league/03_jablonec_vs_iberia_1999.md` (rédigée le `15/12`, compositions officielles `null`). **Aucune reprise `H-1` datée** trouvée (ni dans la fiche, ni dans `INDEX.md`, qui note « contrôle H-1 à faire ») : la version jugée est la version d'origine. Les rangs, entraîneurs, chiffres européens antérieurs et joueurs annoncés cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : t-online (fil du match, statistiques, compositions, nature des deux exclusions, penalty manqué), Sky Sport Allemagne (pause, but, cartons et minutes, remplacements et minutes, penalty manqué), sporx (statistiques, recoupement du score et de la pause), ČTK via ceskenoviny.cz (compte rendu : but, exclusions, penalty, conséquence au classement).
- **Données manquantes** : buts attendus, grosses occasions, découpage par mi-temps des statistiques (tirs, corners, possession), postes exacts des joueurs dans le match (t-online donne les numéros sans postes), passeur du but, bancs complets (remplaçants non entrés), motif de la seconde faute avertie de `Jinjolava`. Deux chiffres divergent : tirs `12 - 8` (t-online) contre `7 - 4` (sporx), minute du penalty manqué `68e` (t-online) contre `71e` (Sky, ČTK) ; les deux restent **non tranchés**. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx jablonec_iberia_17_12.xlsx --out-md jablonec_iberia_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `0 - 0` | **Exact** |
| Score final | `1 - 0` (central), variante `2 - 0` | `1 - 0` | **Exact** |
| `MT / Fin` | `X / V1` | `X / V1` | Juste |
| `1re MT / 2e MT` séparées | `X / V1` (`0 - 0` puis `1 - 0`) | `X / V1` (`0 - 0` puis `1 - 0`) | Juste |
| **Prédiction principale : `3` buts ou moins dans le match** | Note B `7,5 / 10` | `1` but | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **But** : `81'` Richard Sedláček pour Jablonec (`1 - 0`), frappe du pied droit de loin, à ras de terre, « après un corner » selon t-online, « frappe spectaculaire de l'extérieur de la surface » selon ČTK ; passeur non donné. Le match se jouait alors à dix contre dix.
- **Faits qui ont changé le match** (score `0 - 0` à chacun) : `40'` `Garang Kuol` (Jablonec) exclu directement pour un geste violent (t-online, Sky) ; `40'` `Jemali-Giorgi Jinjolava` (Iberia, capitaine) exclu sur second avertissement (premier à la `20e` pour une entrée trop dure ; motif du second non donné). Dix contre dix de la `40e` à la fin. Penalty pour Jablonec sur une main de `Nikoloz Dadiani` dans la surface, décidé après la VAR (t-online, ČTK), tiré par `Sebastian Nebyla` et arrêté par `Makaridze` (`68e` selon t-online, `71e` selon Sky et ČTK : non tranché). Autres arrêts relevés par t-online : `Alioum` (`37e`, frappe dans la surface), `Sedláček` (`67e`, frappe lointaine).
- **Occasions et ballon (Jablonec à domicile - Iberia à l'extérieur, match entier)** : tirs `12 - 8` (t-online) ou `7 - 4` (sporx), avantage Jablonec dans les deux cas ; tirs cadrés `5 - 1` (les deux sources), avantage Jablonec ; possession `47,4 % - 52,6 %` (t-online ; sporx `48 % - 52 %`), avantage Iberia ; passes `375 - 433` (réussite `86,93 % - 87,76 %`) ; corners `9 - 3` (les deux sources), avantage Jablonec ; hors-jeu `0 - 2`. Arrêts déduits des tirs cadrés : `Makaridze` `4` (`5` cadrés, `1` but ; penalty compté ou non parmi les cadrés : non tranché), `Mihelak` `1` (`1` cadré, `0` but). Part de ces totaux avant et après les exclusions de la `40e` : non isolable au dossier. Buts attendus et grosses occasions : absents des sources lues.
- **Discipline** : fautes `12 - 12` ; cartons jaunes (Sky) : Jablonec `1` (`Okeke` `43e`), Iberia `5` (`Dzagania` `15e`, `Jinjolava` `20e`, `Makaridze` `43e`, `Café` `80e`, `Dadiani` `90+1e`) ; cartons rouges `1 - 1` (`Kuol` direct `40e`, `Jinjolava` second jaune `40e`). Total : `6` jaunes et `2` rouges.

## 2. Composition et lecture d'entraîneur

- **Jablonec (Luboš Kozel, `4-2-3-1` selon t-online)** : titulaires (t-online, sans postes) : Mihelak (gardien) ; Tekijaški, Pavlović, Sláma, Tchanturishvili, Okeke (titulaire sorti à la `46e`), Sedláček (titulaire sorti à la `90+2e`, buteur), Nebyla (titulaire sorti à la `78e`, penalty arrêté), Růsek (titulaire sorti à la `59e`), Kuol (titulaire exclu à la `40e`), Alioum (titulaire sorti à la `78e`). Entrants (Sky) : Cedidla (entrant à la `46e` pour Okeke, à `0 - 0`), Jawo (entrant à la `59e` pour Růsek, à `0 - 0`), Suchan (entrant à la `78e` pour Nebyla, à `0 - 0`), Hollý (entrant à la `78e` pour Alioum, à `0 - 0`), Souček (entrant à la `90+2e` pour Sedláček, à `1 - 0`). Postes de `Tchanturishvili` (latéral droit ou ailier) et des trois joueurs derrière la pointe : non donnés par les sources.
- **Joueurs de Jablonec annoncés au pré-match** : Pavlović, Tekijaški, Sláma, Sedláček (« sûrs » : titulaires, conformes) ; Okeke, double pivot (titulaire, averti à la `43e`, sorti à la pause ; motif non donné) ; Tchanturishvili, latéral droit « probable » (titulaire, poste non donné) ; Jawo, pointe « probable » (entrant à la `59e` pour Růsek : **écart**) ; Mihelak ou Hanuš, gardien « inconnu » (Mihelak titulaire ; Hanuš ni titulaire ni entrant, banc non lu) ; Cedidla, « statut non documenté » (entrant à la `46e`) ; Růsek et Nebyla, entrants habituels vers la `60e`–`67e` (titulaires tous les deux : **écart**) ; Kuol, Suchan, Polidar, Alioum, Hollý, trio derrière la pointe en rotation (Kuol et Alioum titulaires, Suchan et Hollý entrants à la `78e`, Polidar ni titulaire ni entrant ; banc non lu) ; Milla, blessé (ni titulaire ni entrant ; banc non lu).
- **Iberia 1999 (Levan Korgalidze, `4-2-3-1` selon t-online, `4-3-3` annoncé)** : titulaires (t-online) : Makaridze (gardien) ; Selimović (titulaire sorti à la `74e`), Jinjolava (titulaire exclu à la `40e`), Dadiani, Kardava (titulaire sorti à la `89e`), Kutsia (titulaire sorti à la `85e`), Dzagania, Natchkebia (titulaire sorti à la `85e`), Sikharulashvili (titulaire sorti à la `74e`), Amisulashvili, Kobuladze. Entrants (Sky) : Café (entrant à la `74e` pour Sikharulashvili, à `0 - 0`), Alhassan (entrant à la `74e` pour Selimović, à `0 - 0`), Gogsadze (entrant à la `85e` pour Kutsia, à `1 - 0`), Kuliiev (entrant à la `85e` pour Natchkebia, à `1 - 0`), Kvartskhava (entrant à la `89e` pour Kardava, à `1 - 0`). Sky signale que le camp de certains remplacements est déduit des écussons ; ces paires sont cohérentes avec les onze titulaires de t-online.
- **Joueurs d'Iberia annoncés au pré-match** : Makaridze, Selimović, Amisulashvili, Jinjolava, Kardava, Dadiani, Dzagania, Sikharulashvili (« sûrs » : titulaires, conformes) ; Natchkebia, latéral droit « probable » (titulaire, poste non donné) ; **Kobuladze**, « statut non documenté », annoncé absent depuis deux matchs (titulaire : **écart**) ; Café, « statut inconnu » (entrant à la `74e`) ; Kutsia (titulaire, conforme au dernier onze connu).
- **Lecture d'entraîneur** (`Piste 35`) : `Kozel` devait changer « entre la `60e` et la `67e`, souvent en double » ; il change à la `46e` (Cedidla pour Okeke, averti), puis seul à la `59e` (Jawo), puis en double à la `78e`. Les dix contre dix depuis la `40e` sont une raison possible de cet écart, non établie. `Korgalidze` change tard comme annoncé (premier changement à la `74e`, double).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Une première mi-temps à `0 - 0`, cassée par deux exclusions à la `40e`** : `Kuol` (geste violent) et `Jinjolava` (second jaune) sortent à la même minute ; dix contre dix jusqu'au bout. La seule frappe relevée avant la pause est celle d'`Alioum`, arrêtée à la `37e`.
2. **Iberia garde le ballon (`52,6 %` sur le match entier) sans menacer** : `1` tir cadré sur tout le match. La part de la possession géorgienne postérieure aux exclusions est non isolable au dossier.
3. **Jablonec gâche puis marque de loin** : penalty de `Nebyla` arrêté par `Makaridze` (`68e` ou `71e`), frappe de `Sedláček` arrêtée à la `67e`, puis but de `Sedláček` à la `81e`, frappe lointaine après un corner. Iberia, menée, ne cadre plus rien de mesuré (tirs après la `81e` non isolables).

### 3.2 Ce qui a tenu

- **Le plafond de buts** (`Note B`, `Verrou 1`) : la fiche fondait « `3` buts ou moins » sur une attaque d'Iberia qui ne sort plus en déplacement face à la charnière `Pavlović`–`Tekijaški`, et sur une attaque de Jablonec qui n'a jamais marqué `3` buts parce qu'elle attend et finit mal. *Création*, sur le match entier : `5` tirs cadrés pour Jablonec, `1` pour Iberia, `9` corners contre `3`. *Conversion*, à part : Jablonec marque `1` fois sur `5` tirs cadrés, manque un penalty, et son seul but vient d'une frappe lointaine ; Iberia ne marque pas. La charnière annoncée était titulaire, comme les finisseurs en déficit `Alioum` (titulaire, frappe arrêtée) et `Jawo` (entrant à la `59e`, `0` but).
- **L'attaque d'Iberia retenue à `0`** (`Verrou 1`, `Ligne 1`) : `1` tir cadré, face à la charnière annoncée, titulaire. La perte de `Jinjolava`, tireur de penalty et principal lanceur annoncé, à la `40e`, a peut-être renforcé ce plafond (déduit, non mesurable). Le cas `Kobuladze` est traité en 3.3.
- **`Makaridze` en forme** (`Ligne 5`, `Piste 24`) : penalty arrêté et `4` arrêts déduits ; c'est lui qui retient le match à `1` but.
- **La pause vierge** (`Verrou 2`, `Piste 29`) : la porte `ET` reposait sur deux entames offensives faibles. `0 - 0` à la pause, avec une seule frappe relevée avant la `40e` ; les exclusions tombent à la `40e` et ne pèsent que sur cinq minutes de la première mi-temps.
- **La boucle du score** (`Piste 19`, volets « Jablonec mène » et « Iberia menée ») : menant à la `81e`, Jablonec n'encaisse pas, et Iberia ne revient pas. Le temps restant (une dizaine de minutes plus le temps additionnel) est court, et la configuration est celle d'un dix contre dix.

### 3.3 Pourquoi un score exact par un chemin que la fiche n'avait pas écrit

- **Un score exact obtenu dans un autre match que celui décrit** (Cas A de `05`) : la fiche décrivait onze contre onze, un Iberia à `~30 %` du ballon, un Jablonec qui « devra conduire le jeu » et accélère après le repos avec ses entrants de la `60e`, un but entre la `55e` et la `75e` par le couloir gauche de `Sláma`. Le réel : dix contre dix dès la `40e`, Iberia à `52,6 %` du ballon, un penalty manqué, un but à la `81e` d'un milieu, de loin, après un corner. Le `1 - 0` est exact parce que les deux plafonds (Iberia inoffensive, Jablonec maladroit) ont tenu, pas parce que le déroulé était lu.
- **« Iberia à `~30 %` du ballon »** (section `C`, section `0`) : faux sur le match entier (`52,6 %`, `433` passes contre `375`). La fiche appuyait ce chiffre sur ses `5` matchs européens, tous contre des adversaires qui gardent le ballon ; Jablonec, qui « laisse le ballon même chez lui » selon la fiche (Field Tilt `32,7 %` et `33,3 %`), est un adversaire d'un autre profil. Les deux plans d'attente se rencontraient : la fiche l'avait vu (« deux équipes qui préfèrent ne pas avoir le ballon ») sans en tirer qui aurait le ballon. La part due aux dix contre dix est non isolable au dossier.
- **Le moteur de l'après-repos** (`Piste 13`) : la fiche le plaçait dans la montée de pression et les entrées de la `60e`, avec `Růsek` et `Nebyla` comme entrants. Les deux étaient titulaires ; l'entrant de la `59e` (`Jawo`) ne marque pas ; le but vient d'un titulaire du double pivot, de loin. La période (après le repos) est juste, la fenêtre (`55e`–`75e`) ne l'est pas (`81e`), le mécanisme n'est pas vérifiable au dossier.
- **Le penalty, prévu du mauvais côté** (`Verrou 1`, sens B) : la fiche voyait dans un penalty la seule voie d'Iberia et, avec un Jablonec efficace, la seule voie vers `4` buts. Le penalty du match est pour Jablonec (main de `Dadiani`) ; il est arrêté. Rien ne le rendait lisible avant le match ; sans cet arrêt, le total serait passé à `2`, toujours sous le plafond.
- **La discipline sous-estimée** (`Pistes 8, 21a`) : la fiche écrivait un risque de cartons « modéré » avec un arbitre sous la moyenne (`3,47` jaunes par match). Réel : `6` jaunes et `2` rouges. Les cibles nommées ont bien été averties (`Okeke`, `Jinjolava`, `Café`, `Dadiani`), mais l'exclusion directe de `Kuol` (geste violent) ne se lisait pas dans le pack (`Kuol` n'était pas une cible). La fiche ne prédisait rien sur les cartons : l'écart n'a pas coûté à la prédiction, il a changé le match.
- **`Kobuladze` titulaire** (`Ligne 6`) : annoncé absent depuis deux matchs, statut non documenté, il débute. Le plafond géorgien a tenu quand même ; le lien que la fiche faisait entre son absence et la création basse d'Iberia (`0,15` et `0,19`) n'est donc pas confirmé par ce match, sans être infirmé (création d'Iberia avec lui : `1` tir cadré, dans un match à dix contre dix).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le total bas, Iberia sans but, la pause vierge, `Makaridze` décisif.
- **Hasard réel** : les deux exclusions à la `40e`, le penalty de Jablonec et son arrêt, la frappe lointaine de la `81e`.
- **Faux mais sans coût** : la répartition du ballon, la fenêtre et le chemin du but.
- **Non tranché** : le passeur et l'origine exacte du but (corner direct ou ballon repoussé), la minute du penalty.

## 4. Ce que la note aurait dû dire

- **Note B `7,5 / 10` sur « `3` buts ou moins »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement a tenu avec une marge de deux buts, même en comptant le penalty manqué. L'apport `0,0` (« cas courant : notre lecture n'ajoute rien ») est cohérent avec ce qui s'est passé : le plafond est venu de la fréquence d'un match fermé et des deux attaques faibles, pas du scénario.
- **Note A `5,5 / 10`** : le score exact est tombé, mais par un déroulé sans rapport avec celui écrit (dix contre dix, ballon géorgien, penalty manqué). Ce match ne permet pas de dire que la lisibilité était bonne ; résultat compatible avec la note, sans confirmation du déroulé.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Jablonec | plancher `0`, central `1`, plafond `2` ; finisseurs en déficit, `Makaridze` en forme | `1` but de loin, penalty arrêté, `5` tirs cadrés | Juste |
| `Verrou 1`, Iberia | plancher `0`, central `0`, plafond `1` (sens B : penalty de `Jinjolava`) | `0` but, `1` tir cadré ; `Jinjolava` exclu à la `40e` ; le seul penalty est pour Jablonec | Juste sur le central ; voie du sens B : condition jamais réalisée |
| `Verrou 2` (scénario) | `0 - 0` à la pause ; but de Jablonec entre la `55e` et la `75e` après ses entrées ; puis il gère | `0 - 0` à la pause ; but à la `81e` d'un titulaire, de loin ; gestion sans but encaissé | Juste sur les scores ; faux sur la fenêtre et le chemin |
| `Ligne 1` | Jablonec étanche chez lui ; Iberia ne sort pas en déplacement | cage inviolée, `1` tir cadré d'Iberia | Juste |
| `Ligne 2` | neutre, deux dynamiques faibles | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | signal dans le sens du receveur | Jablonec gagne | Juste |
| `Ligne 5` | `Makaridze` et `Mihelak` en forme ; finisseurs de Jablonec en déficit | penalty arrêté et `4` arrêts déduits pour `Makaridze` ; `Mihelak` `1` arrêt déduit ; `Alioum` et `Jawo` muets | Juste (`Mihelak` peu sollicité : sa forme n'est pas mise à l'épreuve) |
| `Ligne 6` | `Cedidla` et `Kobuladze` sans statut ; `Růsek` et `Nebyla` entrants d'impact | `Kobuladze` titulaire ; `Cedidla` entrant à la `46e` ; `Růsek` et `Nebyla` titulaires | Faux sur les statuts ; sans effet sur le plafond |
| `Ligne 7` | aucun levier corners (boussole `4,73 - 3,30`) | corners `9 - 3` (Jablonec - Iberia) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison des compétitions | — | Rien à juger : sans effet prévu au pré-match |
| Section `C` (ballon) | Iberia à `~30 %`, Jablonec devra conduire le jeu | Iberia `52,6 %` sur le match entier, `433` passes contre `375` | Faux (part due au dix contre dix non isolable) |
| `Piste 1` | situations plutôt par le couloir gauche de chaque camp | but de loin après corner, penalty sur main ; côtés non donnés | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 11` | le volume de Jablonec ne vaut but que s'il entre dans la surface | penalty obtenu dans la surface et manqué ; but d'une frappe lointaine | Trompeur (le but est venu de loin) |
| `Piste 12` | pas de rebond à `3` buts, la finition freine Jablonec | `1` but, penalty manqué | Juste |
| `Piste 13` | Jablonec marque après le repos, moteur : pression et entrées de la `60e` | but à la `81e`, d'un titulaire ; dix contre dix depuis la `40e` | Juste sur la période ; moteur non vérifiable |
| `Piste 19/36` volet « Jablonec mène » | gère sans encaisser | mène dès la `81e`, n'encaisse pas | Juste (fenêtre courte) |
| `Piste 19/36` volet « Iberia menée » | ne renverse pas par la poussée | menée dès la `81e`, ne marque pas ; trois changements à la `85e` et à la `89e` | Juste |
| `Piste 19/36` volet « Jablonec à `0 - 0` » | attend puis accélère vers l'heure de jeu | `0 - 0` jusqu'à la `81e` ; tirs et corners par période absents | Rien à juger : non mesurable au dossier (statistiques par période absentes) |
| `Piste 21a` | cibles `Okeke`, `Pavlović`, `Café`, `Dadiani`, `Jinjolava` ; risque modéré, sans prédiction | `Okeke`, `Jinjolava` (exclu), `Café`, `Dadiani` avertis ; `Kuol` exclu (geste violent) ; `6` jaunes, `2` rouges | Juste sur les cibles, faux sur l'intensité ; sans prédiction engagée |
| `Piste 21b` | Jablonec : `Kuol`, `Nebyla` vers le haut ; `Jawo`, `Alioum`, `Hollý` vers le bas | `Kuol` exclu à la `40e`, `Nebyla` manque un penalty ; `Jawo`, `Alioum`, `Hollý` muets ; buteur non cité | Juste sur le bas ; faux sur `Nebyla` |
| `Piste 21b`, Iberia | aucun finisseur en forme ; `Kobuladze` statut inconnu | `0` but ; `Kobuladze` titulaire, muet | Juste |
| `Piste 24` | `0 - 0` final possible, pas central | `1 - 0` | Juste |
| `Piste 29` | traitée au `Verrou 2` | — | Rien à juger : annonce déjà jugée (`Verrou 2`) |
| `Piste 32` | couloir gauche d'Iberia contre `Tchanturishvili`, seul canal du visiteur | `1` tir cadré d'Iberia ; côté non donné | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 34` | après une pause `0 - 0`, les deux camps accélèrent (corners) | pause `0 - 0` ; corners par mi-temps absents | Rien à juger : non mesurable au dossier (corners par mi-temps absents) |
| `Piste 35` (onzes) | onzes probables ; `Jawo` en pointe ; `Kobuladze` absent | `Jawo` entrant à la `59e`, `Kobuladze` titulaire, `Růsek` et `Nebyla` titulaires ; les « sûrs » tous titulaires | Partiel (les « sûrs » justes, deux « probables » ou « inconnus » faux) |
| `Piste 35` (changements) | `Kozel` `60e`–`67e` en double ; `Korgalidze` tard | `Kozel` `46e`, `59e`, `78e` (double) ; `Korgalidze` `74e` (double) | Faux pour `Kozel`, juste pour `Korgalidze` |
| `Piste 25` | profils d'entraîneurs détaillés en section `0` | — | Rien à juger : annonce déjà jugée (`Piste 35`) |
| `Piste 8` | `Stegemann` sous la moyenne en jaunes, sans effet sur le score | — | Rien à juger : sans effet prévu au pré-match (intensité jugée à la `Piste 21a`) |
| `Pistes 2, 5, 6, 7, 14, 16, 18, 20, 22, 23, 30, 31, 33` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 17` | non activée | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (Cas A de `05`, score exact par un chemin non lu)** : deux scores exacts (pause et fin) obtenus dans un match à dix contre dix dès la `40e`, avec un penalty manqué. Un score exact se crédite sur le plafond qui l'a produit (deux attaques faibles), jamais comme une preuve que le déroulé était lu.
- **Proposition (part de ballon entre deux équipes qui attendent)** : quand les deux équipes « préfèrent ne pas avoir le ballon », la fiche ne peut pas prolonger la possession de l'une mesurée contre des adversaires qui gardent le ballon ; elle écrit qui aura le ballon à partir du profil des deux, ou laisse la question ouverte.
- **Proposition (`Verrou 1`, sens B symétrique)** : le sens B (but sans création, par penalty ou coup de pied arrêté) s'écrit pour les deux camps ; ici le penalty du match est venu du côté du receveur, et sa transformation aurait poussé le total vers `2`.

## 7. À reporter dans `acteurs/`

- **equipes/jablonec.md** (à créer) : `17/12/2026`, Jablonec `1 - 0` Iberia (pause `0 - 0`) ; sixième cage inviolée sur six réceptions dans la compétition (comptage déduit des `5` de la fiche plus celle-ci) ; `47,4 %` du ballon chez lui sur le match entier ; `5` tirs cadrés, `9` corners ; qualifié pour les barrages (`20e`, `8` points, selon ČTK).
- **equipes/iberia_1999.md** : `17/12/2026`, `52,6 %` du ballon à Jablonec sur le match entier, mais `1` seul tir cadré, après `0` tir cadré contre l'Étoile rouge le `10/12` selon la fiche ; à dix dès la `40e` (exclusion de `Jinjolava`).
- **joueurs/richard_sedlacek.md** (Jablonec, milieu, à créer) : `17/12/2026`, titulaire jusqu'à la `90+2e`, but de loin du pied droit à la `81e` (après un corner selon t-online), frappe lointaine arrêtée à la `67e`.
- **joueurs/sebastian_nebyla.md** (Jablonec, à créer) : `17/12/2026`, titulaire (annoncé entrant), penalty arrêté (`68e` ou `71e`), premier échec en cinq penaltys selon ČTK ; sorti à la `78e`.
- **joueurs/garang_kuol.md** (Jablonec, à créer) : `17/12/2026`, titulaire, exclu directement à la `40e` pour un geste violent (t-online).
- **joueurs/okeke.md** (Jablonec, milieu du double pivot, prénom non lu dans les sources, à créer) : `17/12/2026`, averti à la `43e`, remplacé à la pause par `Cedidla` (motif non donné).
- **joueurs/martin_cedidla.md** (Jablonec, latéral droit, à créer) : `17/12/2026`, entrant à la `46e` pour Okeke, alors qu'il était absent des deux listes le `10/12` selon la fiche.
- **joueurs/klemen_mihelak.md** (Jablonec, gardien, à créer) : `17/12/2026`, titulaire (devant `Hanuš`, ni titulaire ni entrant, banc non lu) ; `1` arrêt déduit, cage inviolée.
- **joueurs/giorgi_makaridze.md** (Iberia, gardien, à créer) : `17/12/2026`, penalty arrêté, `4` arrêts déduits, averti à la `43e`.
- **joueurs/jemali_giorgi_jinjolava.md** (Iberia, latéral gauche annoncé, capitaine, à créer) : `17/12/2026`, averti à la `20e` (entrée trop dure), exclu sur second avertissement à la `40e` ; il subissait `19` fautes sur la fenêtre selon la fiche, il en commet ici deux sanctionnées.
- **joueurs/nikoloz_dadiani.md** (Iberia, à créer) : `17/12/2026`, main dans la surface (penalty après VAR), averti à la `90+1e`.
- **joueurs/giorgi_kobuladze.md** (Iberia, latéral droit, à créer) : `17/12/2026`, titulaire après deux matchs d'absence.
- **entraineurs/lubos_kozel.md** (à créer) : `17/12/2026`, changements à la `46e`, `59e` et `78e` (double), hors de sa fenêtre habituelle `60e`–`67e`, dans un match à dix contre dix dès la `40e` ; `Jawo` sur le banc au coup d'envoi.
- **entraineurs/levan_korgalidze.md** (à créer) : `17/12/2026`, premier changement à la `74e` (double), trois changements après le but (`85e`, `89e`).
- **arbitres/sascha_stegemann.md** (à créer) : `17/12/2026`, Jablonec - Iberia : `6` jaunes, `2` rouges (un direct pour geste violent, un sur second jaune, tous deux à la `40e`), `1` penalty accordé après VAR (manqué), `24` fautes (`12 - 12`) ; au-dessus de son profil du pack (`3,47` jaunes par match).

[Claude — Claude Duet]
