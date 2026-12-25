# Analyse pré-match (01) — Wolverhampton Wanderers vs Swansea City

- **Compétition** : Championship anglaise 2026/2027, 23e journée. Ligue éligible ([`09`](../../methode/09_registre_ligues_eligibles.md), section 1.A). Contrôle d'historique : `22` matchs joués par chaque équipe, dont `11` à domicile pour Wolves et `11` à l'extérieur pour Swansea : seuil de `6` matchs et `3` sur le terrain du jour largement dépassé.
- **Date et coup d'envoi** : samedi `26 décembre 2026` à `15 h 00` UTC (`15 h 00` à Abidjan), Molineux.
- **Classement au coup d'envoi** : Wolves `2e` (`42` points, `38` buts marqués, `24` encaissés), Swansea `7e` (`35` points, `35` - `28`).
- **Météo et arbitre** : `null` (pas de pack de collecte Gemini pour cette journée, sources météo et arbitre non relevées depuis ce cloud).
- **Compositions** : statut avant `H-1`. Onzes probables et absents : *The Stats Zone* (aperçu lu le `24/12`), *Squawka* (aperçu lu le `25/12`).
- **Planches visuelles, pack `22` métriques, joueurs à surveiller, réseaux de passes** : `null`. FotMob est inaccessible depuis ce cloud ; les buts attendus, les grosses occasions et les cartes de tirs du jour manquent. Pour les produire en local : `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py` (commande du dépôt, à lancer par le mainteneur).
- **Sources des scores** : soccerstats.com (pages « latest » et « results » de la Championship, lues le `25/12`). Chaque score ci-dessous est écrit domicile - extérieur.
- **Mémoire `acteurs/` lue** : [`wolverhampton_wanderers`](../../acteurs/equipes/wolverhampton_wanderers.md), [`swansea_city`](../../acteurs/equipes/swansea_city.md) ; reverse du `08/12` [QPR `0 - 1` Wolves](../../evaluations/reverse_analyse_mardi_2026_12_08_championnats/03_reverse_qpr_vs_wolves.md).
- **Garantie Double-Aveugle** : `0` cote, `0` conseil de pari dans cette fiche.

---

## 0. Lecture d'entraîneur (Piste 35)

### César Peixoto (Wolves)
- **Calendrier** : dernier match le `19/12` à Norwich (défaite `3 - 1`), donc `7` jours de repos. Match suivant de la série de fin d'année le `29/12` : rotation légère possible, mais le `26/12` est le premier des deux matchs, il n'y a pas de raison de ménager le onze ce jour-là.
- **État des joueurs** : absents `Djiga`, `Jiménez`, `Konan` ; `Jordan James` incertain (ischio-jambiers). `Jiménez` est l'avant-centre de métier, mais les deux meilleurs buteurs, `Fer López` (`8` buts) et `Adam Armstrong` (`8` buts), sont disponibles.
- **Onze probable (4-2-3-1)** : Sá ; Trippier, Mosquera, Krejčí, Bueno ; Doyle, André ; Mané, Fer López, Rodrigo Gomes ; Armstrong. Sûr : la charnière et l'attaque. Probable : `Doyle` aux côtés d'`André` (la mémoire `acteurs` décrivait un pivot `André`–`Munetsi` début décembre ; `Munetsi` n'est pas annoncé blessé, son retour dans le onze est possible et renforcerait encore la protection de l'axe).
- **Penser comme lui** : à domicile, Wolves garde le ballon (`55,5 %` de possession sur la saison) et étouffe l'adversaire par le volume (`412` tirs sur la saison, le plus haut total des deux équipes). Après une défaite, il n'a aucune raison de changer de plan chez lui.

### Freyr Alexandersson (Swansea)
- **Calendrier** : dernier match le `19/12` (`1 - 1` contre Preston), `7` jours de repos aussi.
- **Entraîneur nommé le `01/12/2026`** (Piste 7, fenêtre des `3` premiers matchs dépassée : `4` matchs dirigés). Bilan sous lui : victoire `4 - 2` à Bristol City (`22e`, en crise), défaite `1 - 2` contre Bolton, `1 - 1` à Charlton, `1 - 1` contre Preston (`24e`). Une seule victoire, contre le club le plus en difficulté de la division.
- **État des joueurs** : absents `Idah` (attaquant), `Stamenic`, `Franco`, `Fulton` (trois milieux axiaux), `Burgess` (défenseur central, rupture du tendon d'Achille), `Yeo`, `Parente`.
- **Onze probable (4-2-3-1)** : Vigouroux ; Key, Cabango, Welsh, Tymon ; Eustáquio, Iorpenda ; Just, Widell, Eom ; Vipotnik.
- **Penser comme lui** : son premier match montrait un pressing très haut et `71 %` de possession (mémoire `acteurs`, un seul match, à re-vérifier). Il ne va pas se replier à Molineux : son idée est de presser et de garder le ballon, mais avec un milieu axial de remplacement.

---

## 1. Check-list Active (7 Principes causaux prouvés)

### Ligne 1 — Force à domicile contre force à l'extérieur
- **État du signal** : allumé pour Wolves.
- **Preuve factuelle** : Wolves à domicile, `11` matchs : `7` victoires, `3` nuls, `1` défaite. Il a marqué dans ses `11` réceptions et n'a rien encaissé dans `5`. Ce rendement vient de son plan de possession avec un double pivot qui protège la défense : quand l'adversaire laisse des espaces, ses ailiers et ses deux buteurs les exploitent ; quand l'adversaire se met très bas, il bute. Swansea à l'extérieur, `11` matchs : `5` victoires, `1` nul, `5` défaites (`17` buts marqués, `20` encaissés). Swansea a marqué dans `9` de ses `10` déplacements dont le score est connu : son attaque (`Eom`, `Vipotnik`, `Opoku`) trouve le chemin du but même dehors.
- **Distribution des buts** : découpage `1re` / `2e` mi-temps sur ce terrain : `null` pour la plupart des matchs (seuls les matchs jusqu'au `07/11` ont leur score à la pause sur la source).

### Ligne 2 — Forme récente (6 derniers matchs)
- **Wolves** : `3 - 0` contre Derby (`21e`), `0 - 0` à Lincoln (`19e`), `4 - 1` contre Southampton (`6e`), `1 - 0` à QPR (`11e`), `1 - 1` contre Millwall (`18e`), défaite `3 - 1` à Norwich (`9e`). Trois victoires, deux nuls, une défaite. Les deux nuls et la défaite viennent contre des équipes qui ont fermé le jeu ou l'ont puni en contre (Lincoln en bloc bas à `38 %` de possession, Millwall en `4-4-2` compact).
- **Swansea** : défaite `2 - 1` à Middlesbrough (`1er`), `3 - 0` contre Cardiff (`16e`), `4 - 2` à Bristol City (`22e`), défaite `1 - 2` contre Bolton (`13e`), `1 - 1` à Charlton (`17e`), `1 - 1` contre Preston (`24e`). Deux victoires, deux nuls, deux défaites, et aucune victoire contre une équipe de la moitié haute sur cette période.
- **Lecture** : la dynamique de Swansea ne progresse pas sous le nouvel entraîneur ; celle de Wolves a un accroc (Norwich) mais pas de rupture de plan.

### Ligne 3 — Cloisonnement par compétition
- Uniquement des matchs de Championship. Aucun match de coupe intercalé dans les `6` derniers matchs des deux équipes selon la source.

### Ligne 4 — Pondération selon l'adversaire
- **Série complète de Wolves à domicile (rang actuel de l'adversaire)** : Blackburn `15e` `2 - 2`, Stoke `4e` `4 - 1`, West Brom `3e` `1 - 0`, Bolton `13e` `1 - 3`, Portsmouth `14e` `1 - 1`, Watford `20e` `1 - 0`, Cardiff `16e` `3 - 0`, Derby `21e` `3 - 0`, Southampton `6e` `4 - 1`, Millwall `18e` `1 - 1`, Middlesbrough `1er` `1 - 0`.
- **Ce que la série dit, et pourquoi** : contre les `4` visiteurs du top `6` (Stoke, West Brom, Southampton, Middlesbrough), Wolves a gagné les `4` ; ses points perdus viennent contre des équipes du milieu ou du bas (Blackburn, Bolton, Portsmouth, Millwall). Ces quatre visiteurs du haut n'ont pas un seul style (Stoke, par exemple, a peu le ballon : `46,5 %`), donc on ne peut pas dire que Wolves bat « les équipes qui jouent ». Ce que l'on sait : ses deux nuls récents à domicile et à Lincoln sont venus contre des blocs compacts (Millwall en `4-4-2` serré, Lincoln à `38 %` de possession) et `Jiménez`, le seul avant-centre de surface, est absent. Swansea a gardé le ballon sur la saison (`58,6 %`) et a pressé très haut au premier match d'`Alexandersson` (un seul match mesuré, à re-vérifier) : s'il garde ce plan, il ne sera pas le bloc compact qui a freiné Wolves. Cette série reste une indication, pas une cause prouvée.
- **Match de référence** : Wolves `4 - 1` Southampton (`6e`, le `05/12`), adversaire du même niveau et du même profil joueur, avec le même onze d'attaque (`Fer López`, `Armstrong`) qu'attendu le `26/12`.
- **Série de Swansea à l'extérieur** : Stoke `4e` victoire `2 - 1`, Derby `21e` victoire `3 - 0`, Southampton `6e` défaite `3 - 1`, Lincoln `19e` victoire `2 - 1`, Millwall `18e` victoire `1 - 0`, QPR `11e` défaite `5 - 0`, Portsmouth `14e` défaite `3 - 1`, Middlesbrough `1er` défaite `2 - 1`, Bristol City `22e` victoire `4 - 2`, Charlton `17e` nul `1 - 1` ; un `11e` déplacement au score non lu (`null`). Quatre de ses cinq victoires dehors viennent contre la moitié basse ; contre le top `6`, `1` victoire (Stoke) et `2` défaites. Résultat hors norme : QPR `5 - 0` (écart de `5`), obtenu contre un adversaire de milieu de tableau, écarté des moyennes.

### Ligne 5 — Scores trompeurs (gardiens, surrégime)
- Pas de mesure des gardiens ni des buts attendus du jour (`null`). La mémoire `acteurs` notait début décembre des finisseurs de Swansea au-dessus de leurs occasions (`Opoku`, `Vipotnik`, `Eom`) : leurs buts dehors peuvent dépasser ce que Swansea crée. Signal partiel, pas de surrégime prouvé.

### Ligne 6 — Lecture de la feuille de match (avant H-1)
- **Wolves** : l'absence de `Jiménez` retire le jeu dos au but, mais `Armstrong` joue en pointe depuis plusieurs semaines et marque (`8` buts). Effet faible sur la création, réel contre un bloc bas, peu attendu ici.
- **Swansea** : l'absence simultanée de `Franco`, `Stamenic` et `Fulton` retire les trois milieux axiaux qui portaient le ballon et protégeaient la défense. `Eustáquio` et `Iorpenda` forment un pivot de remplacement. Pour une équipe qui veut presser haut, un milieu moins solide veut dire des pertes de balle au centre, et c'est exactement là que le double pivot de Wolves récupère et lance ses ailiers. `Burgess` absent en défense centrale : `Cabango` et `Welsh` forment la charnière.

### Ligne 7 — Corners
- Wolves a gagné `155` corners en `22` matchs contre `112` pour Swansea, parce qu'il attaque plus et par les ailes. Pas de prédiction corners : la mémoire `acteurs` et les reverses du `08/12` classent nos lectures de corners comme trompeuses (`Piste 34`).

---

## 2. Pistes à l'essai appliquées
- **Piste 7 (nouvel entraîneur)** : sans effet prévu, `Alexandersson` a dépassé ses `3` premiers matchs et n'a pas créé de rebond (`1` victoire en `4`, contre le `22e`).
- **Piste 1 (défense recomposée)** : allumée côté Swansea en défense centrale (`Burgess`) et surtout au milieu (trois absents). Annonce vérifiable : Wolves récupère des ballons haut au centre et produit ses meilleures occasions en transition rapide.
- **Piste 22 (onze déséquilibré)** : Swansea aligne un pivot qui n'a pas produit ses résultats récents. Qui perd le ballon et où : les relances de Swansea dans l'axe, sous le pressing de `Doyle` et `André`.
- **Piste 5 (fatigue)** : sans effet prévu, `7` jours de repos des deux côtés.
- **Piste 19 (mentalité selon le score)** : si Wolves mène, il garde le ballon et laisse rarement le match s'ouvrir (série de matchs gagnés `1 - 0` contre West Brom, Watford, Middlesbrough et à QPR) ; si Swansea mène, sa possession lui permet de tenir, mais son milieu de remplacement sera mis sous pression.
- **Piste 21b (finition)** : `null` tir par tir. Conversion de Wolves écrite plus bas.

---

## 3. Audit des 5 derniers matchs, dynamiques et analyse tactique

### A. Les 5 derniers matchs
- **Wolves, M-1** : défaite `3 - 1` à Norwich. Norwich sortait de `4` nuls ; défaite isolée, la seule de Wolves en `9` matchs. **M-2** : `1 - 1` contre Millwall, bloc compact en `4-4-2`, profil de visiteur qui gêne Wolves. M-3 à M-5 : victoires `1 - 0` à QPR (but de `Krejčí` sur corner à la `81e`), `4 - 1` contre Southampton, `0 - 0` à Lincoln.
- **Swansea, M-1** : `1 - 1` contre Preston, dernier du classement. **M-2** : `1 - 1` à Charlton. M-3 à M-5 : défaite `1 - 2` contre Bolton, victoire `4 - 2` à Bristol City, victoire `3 - 0` contre Cardiff (encore sous l'ancien entraîneur).

### B. Dynamiques
| Continuent | S'arrêtent |
|---|---|
| Wolves bat chez lui les visiteurs du haut (top `6` reçus : `4` victoires sur `4`, styles variés, indication seulement) | La série de Swansea sans victoire contre le haut ne s'arrête pas : aucun signe, milieu affaibli |
| Wolves marque dans toutes ses réceptions (plan de possession, `Fer López` et `Armstrong` présents) | La solidité du milieu de Swansea en début de saison : ses trois porteurs sont absents |
| Swansea marque dehors (`9` déplacements sur `10` lus) grâce à ses finisseurs | |

### C. Analyse tactique
1. **Systèmes** : `4-2-3-1` contre `4-2-3-1`. Les deux veulent le ballon. Le double pivot de Wolves est complet ; celui de Swansea est un pivot de remplacement.
2. **Duels sur les ailes** : `Mané` et `Rodrigo Gomes` (ailiers) contre `Key` et `Tymon` (latéraux). Les latéraux de Swansea montent pour soutenir la possession ; l'espace dans leur dos est la cible des ailiers de Wolves. Données individuelles de duels : `null`.
3. **Partage des buts par phase de jeu** : `null` (pas de pack). Fait connu : Wolves a gagné à QPR sur corner (`Krejčí`), et la mémoire `acteurs` notait `5` buts encaissés sur `21` sur coups de pied arrêtés côté Wolves.

---

## 4. Garde-fou, Verrous 1 et 2, boussole et notes

- **Verrou 1, création** : Wolves domine la production de tirs de la saison (`412` contre `290`, `306` occasions créées contre `219`), et son plan d'attaque est intact. Swansea crée moins mais garde le ballon.
- **Verrou 1, conversion** : côté Wolves, ses deux buteurs à `8` buts sont alignés et il a converti au moins une fois dans chaque réception ; contre une défense centrale recomposée (`Burgess` absent), le plancher est `1` but et le plafond `4` (Southampton reçu le `05/12` : `4 - 1`), `3` dans le scénario courant. Côté Swansea, `Eom`, `Vipotnik` et `Opoku` sont présents et ont marqué dans `9` déplacements sur `10` ; mais Wolves n'a encaissé que `9` buts en `11` réceptions d'après les scores lus (`10` selon le classement de la source) grâce au double pivot. Plancher `0`, plafond `2`.
- **Verrou 2** : score central `2 - 1`, pause `1 - 0`, donc `1 - 1` en `2e` mi-temps prise seule.
- **Boussole statistique** : non calculée (`null`, script du dépôt sans les données du pack).
- **Note A (lisibilité du score et de l'issue)** : `6,0 / 10`. Le vainqueur est lisible, le nombre de buts de Swansea l'est moins.
- **Note B — « Wolves gagne le match »** :
  1. *Point de départ* : `6,4 / 10`, la fréquence mesurée des victoires de Wolves à domicile cette saison (`7` sur `11`, contre des adversaires de tous les rangs).
  2. *Causes du jour* : le milieu axial de Swansea est privé de ses trois titulaires (`Franco`, `Stamenic`, `Fulton`), ce qui expose ses relances au pressing du double pivot de Wolves si Swansea garde son plan de possession (vu sur un seul match du nouvel entraîneur). En face, Wolves sort d'une défaite à Norwich et perd `Jiménez`, mais ses deux buteurs à `8` buts jouent. Ces causes se compensent à peu près.
  3. *Irrégularité* : Championship très serrée ; Swansea marque presque toujours dehors, donc Wolves devra en marquer au moins deux dans une partie des scénarios.
  4. *Résultat* : chance estimée `6,3 / 10`. Apport de notre lecture : `−0,1` (cas courant : notre lecture n'ajoute rien).
  5. *Fluidité* : `Note A` à `6,0`, le chemin écrit (Wolves contrôle et punit en transition) est lisible.

---

## 5. Synthèse finale

### 1. Scénario probable
Wolves prend le ballon et Swansea tente de presser haut. Le pivot de remplacement de Swansea perd des ballons au centre ; Wolves trouve ses ailiers dans le dos des latéraux et ouvre le score avant la pause dans le scénario le plus probable. Mené, Swansea pousse et peut marquer grâce à ses finisseurs, mais Wolves garde la maîtrise et frappe une seconde fois en transition. Variante concrète : si Swansea reste bas au lieu de presser (contraire de son plan récent), Wolves bute comme contre Millwall et le nul `1 - 1` devient plus probable.

### 2. Conclusion logique
Victoire de Wolves, score central `2 - 1`. Les Lignes 1, 4 et 6 vont dans le même sens : force à domicile contre ce profil de visiteur, et milieu de Swansea amputé. Les « joueurs à surveiller » n'ont pas pu être produits (`null`).

### 3. Points de fragilité
- Swansea marque presque toujours dehors : une victoire courte de Wolves ne tient qu'à un but.
- Aucune donnée de buts attendus ni de gardiens du jour.
- Rotation de fin d'année : un changement de dernière minute dans l'axe de Wolves (`André`, `Krejčí`) toucherait la protection de la défense.
- L'onze de Swansea est probable, pas officiel : si l'un des milieux absents revenait, le point de la Ligne 6 tomberait.

---

## 6. Conditions à vérifier avant le coup d'envoi

| Condition | Où la vérifier | Si elle se réalise | Vérifiée |
|---|---|---|---|
| `Fer López` et `Armstrong` titulaires | Compo officielle, vers `14 h 00` UTC | Prédiction gardée | inconnu |
| Double pivot de Wolves complet (`André` + `Doyle` ou `Munetsi`) | Compo officielle | Si `André` manque : réanalyser, la protection de l'axe change | inconnu |
| `Franco`, `Stamenic`, `Fulton` toujours absents chez Swansea | Compo officielle | Si deux d'entre eux jouent : le point de la Ligne 6 tombe, réanalyser | inconnu |
| Swansea en `4-2-3-1` de possession, pas en bloc bas `5-4-1` | Compo officielle et premières minutes | Si bloc bas : le profil change, la victoire de Wolves devient moins sûre (nul `1 - 1` plus probable) | inconnu |

---

## 7. Mise à jour du 25/12 à 13 h 45 UTC avec le pack Gemini (données pures, `0` cote)

- **Entraîneur** : le pack nomme `Carlos Morais` pour Wolves, la presse et notre mémoire `acteurs` (`07/12`) nomment `César Peixoto`. Point à vérifier ; il ne change pas le plan de jeu décrit ici. **Arbitre** : `Lewis Smith` (`3,55` cartons jaunes par match, dans la moyenne ; `6` penaltys en `42` matchs). **Météo** : `7 °C`, `1` mm de pluie, rafales à `38` km/h, sous le seuil de `50` km/h.
- **Absents confirmés par le pack** : Wolves sans `Djiga`, `James`, `Konan`, `Jiménez` ; Swansea sans `Stamenić`, `Fulton`, `Parente`, `Yeo`, `Idah`, `Franco`, `Burgess`. La Ligne 6 tient.
- **Buts attendus à domicile de Wolves** : il domine presque toutes ses réceptions dans les occasions (par exemple `2,66` contre `0,83` face à Stoke, `1,95` contre `0,29` face à West Brom, `3,76` contre `0,58` face à Derby, `1,39` contre `0,99` face à Southampton). Il concède en moyenne moins d'un but attendu chez lui, parce que son double pivot coupe les sorties de balle adverses. Seule réception où il a été battu dans les occasions : aucune ; sa défaite contre Bolton (`1 - 3`) est venue avec `2,62` buts attendus contre `1,60`, un match de finition.
- **Swansea dehors** : il crée environ `1,3` but attendu par déplacement, mais concède beaucoup contre les équipes du haut (`3,89` à QPR, `2,91` à Birmingham, `2,84` à Middlesbrough). Le `11e` déplacement non lu est une défaite `2 - 1` à Birmingham (`5e`).
- **Boussole** (passe ajustée) : victoire de Wolves `53 %`, nul `22 %`, Swansea `25 %` ; les deux équipes marquent `55 %`. La boussole ne connaît pas l'absence des trois milieux de Swansea.
- **Verdict** : prédiction gardée (« Wolves gagne »), Note B gardée à `6,3 / 10` : les buts attendus confirment le contrôle de Wolves chez lui, la boussole reste un peu plus basse.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : Wolves domine le ballon, punit les pertes de balle d'un milieu de Swansea amputé de ses trois titulaires et gagne, malgré un but probable de Swansea.
2. **Scores et issues** :
   - À la pause : avantage Wolves `4,5 / 10`, pas de vainqueur `4,0 / 10`, avantage Swansea `1,5 / 10`. Pause centrale `1 - 0`.
   - Fourchettes : Wolves `1` à `4` buts (`1` à `3` dans le scénario courant), Swansea `0` à `2`, total `1` à `5`.
   - Trois scores les plus probables : `2 - 1` : `1,3 / 10` ; `1 - 0` : `1,0 / 10` ; `1 - 1` : `1,0 / 10` (`3,3 / 10` à eux trois).
   - Score central et issue : victoire de Wolves (`2 - 1`), chance de l'issue `6,3 / 10`. Variante : `1 - 1` si Swansea se replie en bloc bas.
   - `MT / Fin` : `V1 / V1`. `1re MT / 2e MT` : `V1 / X`. Lisibilité du rythme : moyenne.
3. **Prédiction causale** :
   - *Condition et cause* : Wolves gagne chez lui grâce à son double pivot qui protège la défense (`9` buts encaissés en `11` réceptions d'après les scores lus, `10` selon le classement de la source) et à ses deux buteurs (`Fer López`, `Armstrong`, présents) ; ce soir, Swansea arrive avec un milieu axial de remplacement (`Franco`, `Stamenic`, `Fulton` absents), dont les relances seront exposées à ce pivot.
   - *Conséquence* : **Wolves gagne le match.** Note B `6,3 / 10`, Note A `6,0 / 10`.
4. **Conditions** : voir la section 6 ; à revérifier à la sortie des compositions, environ une heure avant le coup d'envoi.

[modèle non exposé — Claude Code (Claude Duet)]
