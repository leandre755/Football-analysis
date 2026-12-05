# Analyse pré-match (02) — Napoli vs Lecce

- **Compétition** : Serie A (`14e` journée). Contrôle d'éligibilité validé : `13` matchs joués par chaque équipe, dont `6` à domicile pour Naples et `7` à l'extérieur pour Lecce (minimum de `6` matchs au total et `3` sur le terrain du jour respecté). Ligue vérifiée dans [`09_registre_ligues_eligibles.md`](../../methode/09_registre_ligues_eligibles.md).
- **Date et coup d'envoi** : samedi `5 décembre 2026` à `19 h 45` UTC (`20 h 45` heure locale).
- **Stade, météo et arbitre** :
  - *Enceinte et trajet* : Stadio Diego Armando Maradona, Naples (`54 726` places, pelouse naturelle). Lecce vient des Pouilles : trajet non renseigné dans le pack (`null`).
  - *Météo horaire au coup d'envoi* : `11.3 °C`, `0` millimètre de pluie, vent de `8.5` kilomètres par heure, rafales `18.4`. Conditions neutres.
  - *Arbitre* : `Luca Zufferli` (`30` matchs suivis) — `2.80` cartons jaunes par match (moyenne de la compétition `3.65`, donc arbitre plutôt clément), `4` rouges, `15` penaltys (`0.50` par match) et `24.30` fautes sifflées (moyenne `24.67`).
- **État des groupes et compositions (`statut avant H-1`)** : **composition officielle : `null`** (pack collecté avant les onze ; remplaçants vides, compositions attendues non officielles).
  - **Naples (`Massimiliano Allegri`, `4-3-3` attendu, `19` points)** : onze attendu `Milinković-Savić` ; `Di Lorenzo`, `Rafa Marín`, `Rrahmani`, `Spinazzola` ; `Anguissa`, `Gilmour`, `McTominay` ; `Neres`, `Højlund`, `Lang`. Indisponibles : **`Kevin De Bruyne`**, `Alex Meret`, `Alessandro Buongiorno`, `Alisson Santos`, `Antonio Vergara`, **`Stanislav Lobotka`** (blessures).
  - **Lecce (`Eusebio Di Francesco`, `4-3-3` attendu, `10` points)** : onze attendu `Falcone` ; `Ali Dembélé`, `Kialonda Gaspar`, `Jamil Siebert`, `Antonino Gallo` ; `Coulibaly`, `Berisha`, `Ngom` ; `N'Dri`, `Geubbels`, `Monteiro`. Indisponibles : `Tiago Gabriel`, `Omri Gandelman`, `Ivan Ilić`, `Mohamed Kaba`, `Santiago Pierotti` (blessures) et **`Danilo Veiga` (suspension)**.
  - **Presse locale datée** : *Il Mattino* (`05/12`) ne publie rien d'exploitable sur le groupe (faits de ville uniquement) ; *GOAL* (`04/12`) et *L'Équipe* (`04/12`) ne donnent que des informations de diffusion. **Presse locale non disponible pour le facteur de changement (`null`)** : aucune déclaration datée sur un basculement d'équipe n'a pu être récupérée.
- **Planches et fiches inspectées avant rédaction** :
  - Statistiques et faits : [`Faits et tendances`](planches/02_napoli_vs_lecce_01_faits_et_tendances.png) · [`Statistiques Naples (domicile)`](planches/02_napoli_vs_lecce_02_stats_domicile.png) · [`Statistiques Lecce (extérieur)`](planches/02_napoli_vs_lecce_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Naples`](planches/02_napoli_vs_lecce_04_pression_domicile.png) · [`Pression Lecce`](planches/02_napoli_vs_lecce_05_pression_exterieur.png)
  - Boussole et indice (régénérés depuis les records bruts, mêmes chiffres que le pack) : [`Boussole des scores`](planches/02_napoli_vs_lecce_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/02_napoli_vs_lecce_07_indice_niveau.png)
  - Boussole texte (`2` passes + corners) : [`boussoles_02_napoli_vs_lecce.md`](data_prematch/boussoles_02_napoli_vs_lecce.md)
  - Réseaux de passes : moyenne `6` matchs [`Naples`](planches/passing_networks/napoli/moyenne_6_matchs.png) · [`Lecce`](planches/passing_networks/lecce/moyenne_6_matchs.png)
  - Joueurs à surveiller : [`Top notes`](players_to_watch/02_napoli_vs_lecce/1_top_rated.png) · [`Dynamique`](players_to_watch/02_napoli_vs_lecce/2_trending.png) · [`Surperformance`](players_to_watch/02_napoli_vs_lecce/3_overperformers.png) · [`Sous-performance`](players_to_watch/02_napoli_vs_lecce/4_underperformers.png) · [`Créateurs`](players_to_watch/02_napoli_vs_lecce/5_chance_creators.png), fiches texte [`1`](players_to_watch/02_napoli_vs_lecce/fiche_1_top_rated.md) · [`2`](players_to_watch/02_napoli_vs_lecce/fiche_2_trending.md) · [`3`](players_to_watch/02_napoli_vs_lecce/fiche_3_overperformers.md) · [`4`](players_to_watch/02_napoli_vs_lecce/fiche_4_underperformers.md) · [`5`](players_to_watch/02_napoli_vs_lecce/fiche_5_chance_creators.md)
  - Dossier tactique `5` onglets : [`bundle`](data_prematch/bundles/02_napoli_vs_lecce.md) · Presse : [`local_press`](data_prematch/local_press/02_napoli_vs_lecce.md) · Faits : [`facts`](data_prematch/facts_02_napoli_vs_lecce.txt) · Phases & repos : [`phases_and_rest`](data_prematch/phases_and_rest.json)
- **Garantie Double-Aveugle** : analyse sportive pure (`0` cote, `0` référence au marché, `0` conseil de pari).

---

## 0. Lecture d'entraîneur

- **Calendrier** : Naples a joué à Sassuolo le `29/11` (`0 - 0`, `149.8` heures de repos) ; Lecce a reçu l'Atalanta le `30/11` (`1 - 2`, `122.2` heures). Naples a donc `27` heures de récupération en plus, et aucune coupe récente dans le pack.
- **Ce que chacun gagne ou risque** : Naples doit gagner chez lui pour rester dans la course au titre après un nul décevant à Sassuolo ; Lecce est en chute libre (`1` point sur les `6` derniers matchs) et joue sans filet.
- **Naples (`Massimiliano Allegri`)** :
  - *Sûr, sauf blessure inconnue* : `Milinković-Savić`, `Di Lorenzo`, `Rrahmani`, `Anguissa`, `McTominay`, `Højlund`. *Probable* : le onze indiqué, `3` milieux `Anguissa`–`Gilmour`–`McTominay`, `Neres` et `Lang` sur les ailes.
  - *Inconnu* : le banc (vide dans le pack). `Politano` (`7.3`, meilleur créateur du Napoli selon les visuels) n'est pas attendu titulaire : c'est une carte d'impact en `2e` mi-temps.
- **Lecce (`Eusebio Di Francesco`)** :
  - *Sûr, sauf blessure inconnue* : `Falcone`, `Gallo`, `Gaspar`, `Siebert`. *Probable* : `4-3-3` bas, `Geubbels` en pointe, `Monteiro` et `N'Dri` sur les ailes.
  - *Inconnu* : qui remplace `Veiga` (suspendu) et `Tiago Gabriel` dans l'axe ; le banc (vide).
- **Prédiction simple de comparaison** : même onze que le dernier match pour les deux équipes, auquel on retire les blessés et suspendus. L'analyse s'en écarte seulement si les données le prouvent.

---

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Signal fort pour Naples à domicile`
- **Preuve factuelle** :
  - **Naples à domicile (`6` matchs)** : `3` victoires, `2` nuls, `1` défaite (`1.83` point par match), `10` buts marqués pour `6` encaissés (`1.67` contre `1.00`), `50 %` de cages inviolées (`3` sur `6`) et **`0` match sans marquer chez lui**. `2.50` grosses occasions créées contre **`0.50` subies** par match (`xG 2.04 / xGA 0.96` : la défense concède très peu de vraies occasions). `1re` mi-temps : `4 : 3`, `0 - 0` à la pause `2` fois sur `6` ; `2e` mi-temps : `6 : 3`. Distribution des buts marqués chez lui : `1` (`4`), `3` (`2`) — **jamais `0`, jamais `2`** ; encaissés : `0` (`3`), `1` (`1`), `2` (`1`), `3` (`1`).
  - **Lecce à l'extérieur (`7` matchs)** : `2` victoires, `1` nul, `4` défaites (`1.00` point par match), `7` buts marqués pour `13` encaissés (`1.00` contre `1.86`), `29 %` de cages inviolées (`2` sur `7`) et `3` matchs sans marquer. `2.29` grosses occasions créées contre `3.43` subies (`xG 1.33 / xGA 1.68`). `1re` mi-temps : `2 : 5` (`4` matchs sur `7` menés à la pause) ; `2e` mi-temps : `5 : 8`. Distribution des buts marqués dehors : `0` (`3`), `1` (`2`), `2` (`1`), `3` (`1`) ; encaissés : `0` (`2`), `1` (`2`), `2` (`0`), `3` (`2`), `4+` (`1`).
  - **Contrôles croisés** : la somme (`1.67 + 1.86` pour Naples, `1.00 + 1.00` pour Lecce) annonce environ `3` buts, avec un écart net vers Naples. `Bilan 1re MT` : Naples `2-2-2` à domicile, Lecce `1-2-4` dehors. `1er but en 1re MT` : Naples `2 : 2`, Lecce `1 : 4`.
  - **Saison complète stabilisatrice** : Naples (`19` points sur `13` matchs) ; Lecce (`10` points) mais sur `1` point en `6` matchs.

### Ligne 2 — Forme récente (`6` derniers matchs de Serie A)
- **État du signal** : `Signal nettement en faveur de Naples`
- **Preuve factuelle** : Naples sur ses `6` derniers : `2` victoires, `3` nuls, `1` défaite (`9` points, `1.50` par match) : Roma `3 - 3`, Monza `4 - 1`, Juventus `0 - 2`, Lazio `1 - 1`, Torino `1 - 0`, Sassuolo `0 - 0`. Lecce sur ses `6` derniers : `0` victoire, `1` nul, `5` défaites (`1` point, `0.17` par match) : Juventus `0 - 2`, Frosinone `1 - 5`, Genoa `1 - 2`, Torino `1 - 1`, Lazio `0 - 3`, Atalanta `1 - 2`. Priorité aux `2` derniers : Lecce reste sur deux défaites (à la Lazio dehors, contre l'Atalanta chez elle), Naples sur une victoire et un nul sans défaite (Torino `1 - 0`, Sassuolo `0 - 0`).

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : uniquement la Serie A `2026/27` ; aucune coupe n'entre dans les séries.

### Ligne 4 — Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal nuancé : Lecce a battu Udinese et Venise dehors, mais s'est effondrée face aux gros`
- **Preuve factuelle** :
  - *Naples à domicile* : Como (`3e`, `1 - 2`), Bologna (`7e`, `1 - 0`), Frosinone (`6e`, `3 - 0`), Roma (`25e`, `3 - 3`), Lazio (`1er`, `1 - 1`), Torino (`13e`, `1 - 0`). Match de référence : **Lazio (`1er`, `1 - 1`)**.
  - *Lecce à l'extérieur* : Venezia (`20e`, `2 - 0`), Cagliari (`12e`, `0 - 1`), Milan (`4e`, `0 - 3`), Udinese (`17e`, `3 - 0`), Frosinone (`6e`, `1 - 5`), Torino (`13e`, `1 - 1`), Lazio (`1er`, `0 - 3`). Ses `2` victoires viennent de mal classés ; contre le top `6` (Milan, Frosinone, Lazio), Lecce a encaissé `11` buts pour `1` marqué. Naples est du niveau de ces équipes. Match de référence : **Torino (`13e`, `1 - 1`)**.
  - *Confrontation directe* : aucune cette saison.

### Ligne 5 — Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Signal de gardien en faveur de Naples, finition en alerte`
- **Preuve factuelle** :
  - *Gardiens* : `Milinković-Savić` est à `+0.35` but évité par match (`+0.65`, `+0.55`, `+0.13`, `+0.06`) : solide. `Falcone` est à `−0.63` (`−1.27`, `−0.68`, `+0.72`, `−1.49`, `−0.41`) : **déficit prolongé**, il encaisse plus que prévu dès qu'on cadre. Attention : `Milinković-Savić` ne capte presque aucun centre (`0` à `15.8 %`) et Lecce marque `7` de ses `13` buts sur coups de pied arrêtés (`54 %`) : c'est la vraie voie de but visiteuse.
  - *Scores trompeurs* : Naples `1 - 1` contre Lazio avec `2.33` attendus contre `0.86` : domination gâchée, pas crise. Lecce `3 - 0` à Udinese avec `3.47` attendus : c'est un vrai match plein, mais isolé au milieu de `1 - 5`, `0 - 3` et `0 - 3`.
  - *Surrégime offensif* : `Højlund` (`−1.4`, `1` but sur `2.42` attendus) est en dette de finition, `McTominay` également (`−0.6`). Lecce : `Geubbels` `−0.8`, `N'Dri` `−0.7`.

### Ligne 6 — Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Signal partagé : Naples perd son cerveau créatif, Lecce perd son axe défensif`
- **Preuve factuelle** : composition officielle `null`. Naples est amputé de `Kevin De Bruyne` (créateur), `Lobotka` (base du jeu), `Buongiorno` (central) et `Meret` (gardien n°2) : la perte créative est le point lourd, mais `Anguissa`, `Gilmour` et `McTominay` forment un milieu solide et l'attaque est complète. Lecce perd `Veiga` (suspendu) et `Tiago Gabriel` (blessé) : l'axe et le couloir droit sont recomposés autour de `Gaspar`, `Siebert` et `Dembélé`, face à `Højlund` et `Neres`. Signal défensif nettement en défaveur de Lecce.

### Ligne 7 — Production de corners
- **État du signal** : `Modéré pour Naples`
- **Preuve factuelle** : Naples obtient `5.67` corners à domicile (`2.33` en `1re` MT, `3.33` en `2e`) et en concède `5.50`. Lecce obtient `3.71` corners dehors (`1.71` / `2.00`) et en concède `5.43` (`2.71` / `2.71`). Boussole corners : `5.69 - 4.89` (total `10.58`), avantage Naples à `53 %` : levier faible, le match est équilibré aux corners même si Naples pousse après le repos.

---

## 2. Pistes à l'essai appliquées

- **Piste 1 — Défense recomposée** : **activée côté Lecce** : `Veiga` suspendu et `Tiago Gabriel` blessé, deux titulaires habituels de l'axe/droite, face à une attaque napolitaine complète. Naples, elle, perd `Buongiorno` mais `Rrahmani`–`Marín` restent des adultes expérimentés.
- **Piste 2 — Face-à-face** : `null` (pas de confrontation récente documentée avec ces effectifs).
- **Piste 5 — Fatigue** : `149.8` h pour Naples contre `122.2` h pour Lecce : les deux sont au-dessus de `72` h, aucune chute physique attendue ; avantage léger à Naples.
- **Piste 6 — Enjeu réel** : normal, voire vital pour Lecce (`10` points, en chute libre). Aucun relâchement identifiable.
- **Piste 7 — Changement d'entraîneur** : aucun signalé dans le pack.
- **Piste 8 — Météo et arbitre** : météo neutre ; `Zufferli` est clément sur les cartons (`2.80`) mais siffle `0.50` penalty par match : la surface napolitaine très visitée mérite vigilance.
- **Pistes 9 et 10** : hors champ (championnat national).
- **Piste 11 et 12 — Volume contre grosses occasions, finition** : Naples crée `2.50` grosses occasions à domicile pour `0.50` subies : c'est un vrai volume, pas un mirage de petits tirs. Lecce crée `2.29` occasions franches dehors, donc elle peut marquer ; mais `Højlund` (`−1.4`) et `McTominay` (`−0.6`) gaspillent côté Naples, et `Falcone` encaisse plus que prévu. Annonce : Naples crée assez pour `2` buts, la question est la transformation.
- **Piste 13 — Tendances par mi-temps (avec mécanisme)** : Naples à domicile `6 : 3` en `2e` MT, et **a marqué après le repos lors de `5` réceptions sur `6`** (seule exception : `1 - 2` contre Como, `0 - 0` après la pause) ; Lecce dehors `5 : 8` en `2e` MT et **`1 : 7` quand elle est menée à la pause** (`4` matchs). Mécanisme : Lecce tient son bloc en `1re` puis casse physiquement et tactiquement dès qu'elle court après le score ; Naples fait entrer `Politano`/`Lucca` et pousse. Annonce : but napolitain après le repos.
- **Piste 14 — Facteur de changement** : **`null`** (aucune presse datée exploitable sur le groupe napolitain ou léccien).
- **Piste 15** : promue en `Ligne 7`.
- **Piste 16 — Bloc bas `5-4-1`** : Lecce peut se refermer à cinq autour de son axe recomposé pendant que Naples est privé de `De Bruyne` : c'est un vrai risque de stérilité en `1re` MT.
- **Piste 17** : non activée (aucun objectif majeur perdu récemment, mais une série de défaites peut peser moralement : à surveiller sans l'activer).
- **Piste 18 — Duels `1`-contre-`1`** : `Gallo`, latéral très offensif, monte sur le couloir de `Di Lorenzo`/`Neres` : si Lecce perd le ballon là, Naples attaque directement l'espace laissé. En miroir, `Lang` affronte `Dembélé`, remplaçant au poste de `Veiga` : le point faible léccien est là.
- **Piste 19 — Mentalité selon le score** : Lecce menée à la pause s'effondre (`2e` MT `1 : 7`) ; Naples menée à la pause a réagi (`2e` MT `1 : 0` sur `2` matchs) et à `0 - 0` elle a marqué sans encaisser (`2 : 0`). Annonce : si Lecce encaisse avant la pause, le match peut devenir un score large.
- **Piste 20 — Charge physique** : `Di Lorenzo`, `McTominay`, `Højlund` enchaînent ; pas d'alerte rouge documentée.
- **Piste 21a — Discipline × arbitre** : `Zufferli` clément (`2.80` jaunes) ; Lecce cumule `14` jaunes en `7` déplacements. Risque modéré.
- **Piste 21b — Finition tir par tir** : Naples plombée par `Højlund` (`−1.4`) et `McTominay` (`−0.6`) ; Lecce par `Geubbels` (`−0.8`) et `N'Dri` (`−0.7`). Aucun finisseur clinique de part et d'autre, sauf `Pau Víctor`… absent : attention à ne pas promettre un festival.
- **Piste 22 — Équilibre du onze** : Naples aligne `Anguissa`–`Gilmour`–`McTominay` derrière trois attaquants : équilibré. Lecce : `3` milieux dont aucun vrai récupérateur de référence (`Coulibaly` fait le travail) devant une charnière recomposée : instable.
- **Piste 23** : pas de domination stérile attendue : Naples obtient peu de corners (`5.67`) malgré sa possession, c'est un frein réel à la production.
- **Piste 24 — Mécanisme d'un `0 - 0`** : possible avant la pause (`2/6` et `2/7`), pas au final (Lecce n'a tenu aucune cage inviolée récemment et Naples marque toujours chez lui).
- **Piste 25 et Piste 35** : voir section `0` ; `Allegri` gère ses avances, `Di Francesco` cherche à rester compact.
- **Piste 29 — Régime d'entame** : Naples `Équilibré` (`0.97`), Lecce `Fragile d'entame` (`1.016`). La porte `ET` du `0 - 0` est plausible (`2/6` × `2/7`) même si aucune des deux n'en fait une habitude. Annonce : entame prudente possible, déblocage après le repos.
- **Piste 30 — Lanceur invisible** : Naples perd `Lobotka` et `De Bruyne`, ses deux organisateurs : `Gilmour` (`76` ballons par match) hérite de la base. Lecce perd `Veiga` (son joueur le plus sollicité, `60.3` ballons par match) : la relance léccienne est coupée.
- **Piste 31 — Gardien et plan de jeu** : `Milinković-Savić` faible sur les centres (`0` à `15.8 %`) face à la dépendance de Lecce aux coups de pied arrêtés (`54 %` de ses buts) : le levier visiteur le plus concret.
- **Piste 32 — Couloir fort × couloir poreux** : Lecce attaque à `41 %` par la gauche (`Gallo`, `xT 0.795`) : il tombe sur le côté de `Di Lorenzo`, solide. Naples attaque à `38 %` par la gauche (`Spinazzola`, `Lang`) : il cible `Dembélé`, remplaçant au poste de latéral droit. Annonce : le danger napolitain vient de son côté gauche.
- **Piste 33** : rien de précis.
- **Piste 34 — Rythme corners (observation pure)** : Naples `MT / Fin` `V1 / V1` (`35 %`), `1re / 2e MT` `V1 / V1` (`22 %`) ; Lecce `V2 / V2` (`25 %`) au `MT / Fin`. Les corners de Naples montent après le repos (`2.33` → `3.33`).
- **Pistes non déclenchées** : `26` à `28` (pas une coupe).

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Naples (`2` victoires, `3` nuls, `1` défaite sur les `6` derniers)
1. **`M-1` (`29/11`, Ext. à Sassuolo `0 - 0`, mi-temps `0 - 0`)** : `10` corners à `1` et `1.51` attendus contre `0.93`, mais `0` but. *Enquête :* `Murić` sort `8` arrêts (cité par la fiche acteur Naples) et `Højlund` est muet (`6.0`) : c'est un problème de finition, pas de création. Naples jouait sans `De Bruyne`.
2. **`M-2` (`21/11`, Dom. contre Torino `1 - 0`, mi-temps `0 - 0`)** : `1.75` attendus contre `0.52`, `2` grosses occasions à `1`, verrouillé puis débloqué après le repos (`1 : 0` en `2e` MT).
3. **`M-3` (`08/11`, Dom. contre Lazio `1 - 1`, mi-temps `0 - 1`)** : mené chez lui avant la pause, égalisé après (`2.33` contre `0.86`, `2` grosses occasions à `0`) : domination sans victoire.
4. **`M-4` (`01/11`, Ext. à Juventus `0 - 2`, mi-temps `0 - 0`)** : `0.52` attendus seulement, `0` grosse occasion, `1` carton rouge. *Enquête :* défaite logique, mais le jeu offensif était déjà en panne.
5. **`M-5` (`28/10`, Ext. à Monza `4 - 1`, mi-temps `1 - 1`)** : `1.78` attendus contre `1.17`, `3` buts en `2e` MT : le profil de la réaction après la pause.

#### Lecce (`0` victoire, `1` nul, `5` défaites sur les `6` derniers)
1. **`M-1` (`30/11`, Dom. contre Atalanta `1 - 2`, mi-temps `1 - 2`)** : `1.62` attendus contre `1.81`, `1` grosse occasion à `4` : la défense concède trop de vraies occasions, même quand l'attaque produit.
2. **`M-2` (`21/11`, Ext. à Lazio `0 - 3`, mi-temps `0 - 1`)** : `0.78` attendus contre `1.14`, `1` grosse occasion à `3`. *Enquête :* défaite logique face au leader, sans révolte en `2e` MT (`0 - 2`).
3. **`M-3` (`07/11`, Ext. à Torino `1 - 1`, mi-temps `0 - 0`)** : `0.25` attendus seulement mais `1` point arraché. *Enquête :* `Falcone` a tenu (`+0.72`) : le nul repose sur le gardien, pas sur le jeu.
4. **`M-4` (`01/11`, Dom. contre Genoa `1 - 2`, mi-temps `1 - 2`)** : `1.19` contre `1.34`, `2` grosses occasions à `4` : encaisser deux fois avant la pause à domicile.
5. **`M-5` (`29/10`, Ext. à Frosinone `1 - 5`, mi-temps `0 - 2`)** : `1.40` attendus contre `3.36`, `2` grosses occasions contre `7` : implosion défensive complète.

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui (moteur toujours branché) | Dynamiques qui S'ARRÊTENT aujourd'hui (cause disparue ou inversée) |
|---|---|
| **Naples marque après le repos à domicile** (`6 : 3` en `2e` MT, but après la pause dans `5` réceptions sur `6`) : moteur = usure de l'adversaire + entrées offensives (`Politano`, `Lucca`). | **La solidité léccienne de `Torino` (`1 - 1`)** : elle reposait sur `Falcone` à `+0.72`, or il est en déficit `−0.63` sur ses `5` derniers. |
| **L'effondrement léccien en seconde période quand elle est menée** (`1 : 7` en `2e` MT sur `4` matchs) : moteur = une équipe fragile mentalement et un banc sans impact. | **La `1re` mi-temps fermée de Naples comme habitude** : `2` `0 - 0` sur `6` seulement, Naples a marqué `4` buts avant la pause chez lui et pousse vite après le repos. |
| **La dépendance de Lecce aux coups de pied arrêtés** (`7` buts sur `13`) : moteur = un jeu de possession faible (`244.7` passes par match, `72.1 %`) et des ailiers qui centrent. | **La production offensive léccienne de `2e` MT** (`5` buts dehors) est menacée par la sortie de `Veiga` et l'absence de `Tiago Gabriel`. |
| **La fragilité axiale léccienne** (`21` buts encaissés dans le jeu courant sur `27`) : moteur = une charnière qui change et aucun vrai récupérateur de référence. | |

### C. Analyse Tactique (`Systèmes, duels 1-contre-1 et partage des buts par phase de jeu`)
1. **Confrontation des structures** : `4-3-3` contre `4-3-3`. Avec le ballon, Naples cherche `McTominay` entre les lignes et `Neres`/`Lang` dans les demi-espaces, pendant que `Gilmour` et `Anguissa` sécurisent la base. Lecce défendra bas, en `4-4-2` ou `5-4-1` réactif (Piste `16`), en laissant `Geubbels` seul devant : la question est de savoir combien de temps le bloc tient sans `Veiga` ni `Tiago Gabriel`. Si Naples marque tôt, Lecce devra sortir et s'exposera au `2e` MT (`1 : 7` quand menée).
2. **Duels `1`-contre-`1` sur les ailes (`3` derniers matchs)** : à gauche napolitaine, `Lang`/`Spinazzola` contre `Dembélé` (arrière droit de fortune) : c'est le point de rupture principal. À droite, `Neres`/`Di Lorenzo` contre `Gallo`, latéral offensif (`0.795` xT généré) qui laisse des espaces derrière lui. Lecce peut faire mal sur ce côté, mais expose le sien.
3. **Partage exact des buts par phase de jeu** : *Naples* en attaque (`18` buts) : `14` dans le jeu courant (`78 %`), `3` sur coups de pied arrêtés (`17 %`), `1` penalty ; en défense (`15` buts) : `12` dans le jeu (`80 %`), `2` sur coups de pied arrêtés (`13 %`), `1` contre son camp. *Lecce* en attaque (`13` buts) : **`7` sur coups de pied arrêtés (`54 %`)**, `5` dans le jeu (`38 %`), `1` contre son camp ; en défense (`27` buts) : `21` dans le jeu (`78 %`), `4` sur coups de pied arrêtés (`15 %`), `1` penalty, `1` contre son camp. Lecture : Lecce ne vit que de ses coups de pied arrêtés face à un gardien napolitain faible sur les centres ; Naples l'attaque là où Lecce est le plus faible, dans le jeu courant.

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et double notation (`/ 10`)

1. **Verrou `1` — Plancher et plafond de buts (`Test symétrique Occasions ≠ Buts`)** :
   - **Naples (plancher `1`, central `2`, plafond `3`)** : *Sens B* (peu d'occasions mais marque) : Napoli marque dans `100 %` de ses réceptions et Lecce encaisse `1.86` but et `3.43` grosses occasions par déplacement, avec un `Falcone` en déficit. *Sens A* (occasions mais pas de but) : `Højlund` (`−1.4`) et `McTominay` (`−0.6`) gaspillent, et Naples n'a jamais marqué `2` buts chez lui cette saison (distribution `1` ou `3`) : `2` n'est donc pas « moyen », il est le juste milieu entre un match à `1` bloqué par `Falcone` et un match à `3` ouvert par une défense recomposée. Pourquoi pas `1` ? Lecce a encaissé `3` buts `2` fois dehors et `4+` une fois ; pourquoi pas `3` ? Naples n'a jamais marqué `3` contre un bloc sans `De Bruyne` récemment, et `Zufferli` peut hacher le jeu.
   - **Lecce (plancher `0`, central `1`, plafond `2`)** : *Sens B* : `54 %` de ses buts viennent des coups de pied arrêtés et `Milinković-Savić` capte mal les centres ; `Geubbels`/`N'Dri` ont déjà marqué dehors. *Sens A* : `3` matchs sans marquer sur `7` à l'extérieur, `Højlund`/`Rrahmani` concèdent peu (`0.50` grosse occasion par réception), et le Lecce de chute libre peut rester muet. Pourquoi pas `0` ? La voie coups de pied arrêtés existe vraiment ; pourquoi pas `2` ? Lecce a rarement créé assez pour deux buts (seulement `2.29` grosses occasions par déplacement).
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin (`Score 2e mi-temps implicite = Score final − Score 1re mi-temps`)** :
   - Couple retenu : `(2 - 0) − (0 - 0) = 2 - 0` en `2e` mi-temps. Il respecte les profils : Naples `2 : 0` quand la pause est à `0 - 0` (`2` matchs) et `6 : 3` en `2e` MT à domicile ; Lecce `3 : 1` quand la pause est à `0 - 0` (`2` matchs) mais `1 : 7` quand elle est menée. Pourquoi donc Lecce `0` en `2e` MT ? Parce que si elle reste à `0 - 0` elle peut marquer, mais mon scénario est `0 - 0` à la pause avec un but napolitain tôt après le repos qui la fait basculer dans le profil « menée », où elle s'effondre. C'est une chaîne de deux conditions, à surveiller : je le dis explicitement.
   - Pourquoi pas `1 - 0` à la pause ? C'est l'alternative la plus proche (`22 %` selon la boussole) et elle donnerait `(2 - 0) − (1 - 0) = 1 - 0` en `2e` MT, également cohérent. Je retiens `0 - 0` car la porte `ET` du `0 - 0` est plausible des deux côtés (`2/6` et `2/7`) et que Lecce défendra bas d'entrée.
3. **Confrontation avec la boussole statistique des scores (`2` passes)** :
   - *Passe `1` (neutre)* : `0.78 - 0.44` à la pause (`40 / 41 / 19 %`, `0 - 0` `31 %`) ; `1.80 - 1.06` au final (`54 / 23 / 23 %`, les deux marquent `52 %`, `3+` buts `54 %`).
   - *Passe `2` (ajustée `Équilibré` vs `Fragile d'entame`)* : `0.76 - 0.45` à la pause (`39 / 42 / 20 %`, `0 - 0` `32 %`) ; `1.74 - 1.05` au final (`52 / 22 / 26 %`, les deux marquent `49 %`, `3+` buts `51 %`).
   - *Indice d'écart de niveau* : `+1.59` pour Naples (`55 / 24 / 21 %`), modèle calibré interne (`55/32/13`). Conditions constantes ? Non : Lecce change de défenseurs et Naples perd son créateur : l'indice voit l'équipe moyenne, pas ces ruptures.
   - *Visuels liés* : [`Boussole des scores`](planches/02_napoli_vs_lecce_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/02_napoli_vs_lecce_07_indice_niveau.png)
4. **Double notation (`/ 10`)** :
   - **Note A — `Lisibilité du score et de l'issue` : `5.0 / 10`** : Naples gagne dans `52 %` des simulations, mais `1 - 0` (`10 %`), `1 - 1` (`10 %`), `2 - 0` (`9 %`) et `2 - 1` (`8 %`) sont trop proches.
   - **Note B — `Chance que la prédiction passe` (événement : `Naples marque en 2e mi-temps`) : `7.5 / 10`** :
     1. *Point de départ (mesuré)* : fréquence habituelle `59 %` pour un receveur qui marque après la pause (`1 789` matchs) ; la boussole n'affiche pas cet événement directement, mais son `1.74` but attendu au final (dont environ `0.98` en `2e` MT) donne `62 %`. Je pars entre les deux : `6.0 / 10`.
     2. *Causes du jour* : Naples a marqué en `2e` MT lors de **`5` réceptions sur `6`** (`6 : 3`, dont `2 : 0` quand la pause est vierge) (`+1.0`) ; Lecce encaisse `8` buts en `2e` MT sur `7` déplacements (`+0.5`) ; Lecce menée à la pause s'effondre `1 : 7` (`+0.3`) ; `Falcone` en déficit et le banc napolitain offensif disponible (`+0.2`) ; réserve : une blessure de `Højlund` ou un rouge peuvent éteindre Naples (`−0.5`).
     3. *Ce qui rend ce match irrégulier* : composition officielle inconnue, `De Bruyne` et `Lobotka` absents, Lecce peut garder le `0 - 0` plus longtemps que prévu avec un bloc bas.
     4. *Résultat* : **`Chance estimée : 7.5 / 10`** (palier `Lisible sous réserve`) ; **apport de notre lecture : `+1.5`**.
   - **Condition `H-1`** : vérifier que `Højlund` et `Lang`/`Neres` débutent et que Lecce n'aligne pas un gardien remplaçant. Si Lecce aligne un bloc inédit à cinq avec tous ses cadres au complet, la note redescend vers `7.0`.

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
Lecce entame regroupée devant sa surface, double ses couloirs et cherche à tenir `0 - 0` le plus longtemps possible ; Naples tourne autour du bloc avec `Gilmour`, `Anguissa` et `McTominay` sans trouver la faille avant la pause, faute d'un `De Bruyne` pour la dernière passe, et bute sur `Falcone` ou le poteau (`0 - 0` à la mi-temps). Au retour des vestiaires, Naples monte d'un cran, Lecce casse physiquement et perd son axe recomposé : `1 - 0`, puis `2 - 0` quand Lecce doit sortir et se découvre. *Vraie variation conditionnelle* : si Naples ouvre le score avant la pause (via un coup de pied arrêté ou une erreur de `Dembélé`), Lecce s'expose immédiatement à un `3 - 1`/`3 - 0` parce qu'elle s'effondre `1 : 7` en `2e` MT quand elle est menée.

### 2. Conclusion logique
Le centre de gravité du match est simple : Naples est très solide chez lui (`xGA 0.96`, `0.50` grosse occasion concédée par match, `0` réception sans marquer) et Lecce est en chute libre, avec une charnière recomposée et un gardien en déficit. Naples perd toutefois son créateur principal, ce qui plaide pour un match plus long à se débloquer qu'un festival, avec un but tardif. Les `5` visuels confirment : [Top notes] donne `Politano` (`7.3`) et `Lang` (`7.3`) côté Naples, `Gallo` (`7.1`) côté Lecce ; [Dynamique] place `De Bruyne` (`1.7` xGI) et `Højlund` (`1.7`) en tête napolitaine malgré leur inefficacité, et `Geubbels` (`0.7`) côté Lecce ; [Surperformance] montre `Politano` (`+0.5`) et `Monteiro` (`+0.7`) ; [Sous-performance] chiffre `Højlund` (`−1.4`) et `Geubbels` (`−0.8`) ; [Créateurs] donne `Gallo` (`1.2` xA) et `Lang` (`1.2`) comme vrais serveurs. Leçon de l'index (`Cause n°5`) : ne jamais prédire une cage inviolée face à un gardien en déficit, et ne jamais oublier la voie coups de pied arrêtés de Lecce.

### 3. Points de fragilité et angles morts
- **Le créateur manque** : `De Bruyne` absent, `Lobotka` absent : Naples peut dominer sans trouver la dernière passe, comme à Sassuolo (`0 - 0` sur `1.51` attendus).
- **La finition napolitaine** : `Højlund` en dette (`−1.4`) peut transformer un `2 - 0` en `1 - 0`.
- **Coups de pied arrêtés lécciens** : `54 %` de leurs buts, face à un gardien qui capte mal les centres : un corner peut changer le match.
- **Compositions officielles inconnues** : le pack ne fournit ni le banc ni le onze `H-1`.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs dans ces conditions exactes, Naples marque après le repos environ `7` à `8` fois ; au final Naples gagne environ `5` à `6` fois, `2` nuls, Lecce `2` fois. Le score le plus fréquent tourne autour de `2 - 0`.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : Lecce ferme avant la pause et Naples, sans `De Bruyne`, ne trouve pas la faille (`0 - 0` à la mi-temps) ; après le repos, l'axe léccien recomposé cède et Naples marque (`2 - 0`).
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Match nul à la pause (0 - 0)`
   - **Score et issue finale** : `Victoire Naples (2 - 0)` *(variante réelle : `2 - 1` si Lecce convertit un coup de pied arrêté, `1 - 0` si `Falcone` tient)*
   - **`MT / Fin`** : `X / V1`
   - **`1re MT / 2e MT` séparées** : `X / V1`
   - **Lisibilité du rythme inter-mi-temps** : `Moyenne (sensible à un but tardif de 1re MT)`
   - **Rythme corners (observation pure)** : total autour de `10.6` ; `MT / Fin` corners `V1 / V1` (`35 %`) ; `1re MT / 2e MT` corners `V1 / V1` (`22 %`) avec une hausse napolitaine après le repos (`2.33` → `3.33`).
3. **Prédiction causale la plus probable** : **Condition et cause** : Naples monte après le repos en usant son banc offensif (`Politano`, `Lucca`) : il a marqué en `2e` mi-temps dans **`5` réceptions sur `6`** (`6 : 3` au total) ; Lecce tient son bloc en `1re` mais casse dès qu'elle court après le score (`8` buts encaissés en `2e` MT sur `7` déplacements, `1 : 7` quand elle est menée à la pause), avec une charnière sans `Veiga` ni `Tiago Gabriel` et un `Falcone` en déficit → **Conséquence** : **`Naples marque en 2e mi-temps`**.
4. **Double notation (`/ 10`)** :
   - **Note A (`Lisibilité du score et de l'issue`)** : **`5.0 / 10`**
   - **Note B (`Chance que la prédiction passe`)** : **`7.5 / 10` — `Lisible sous réserve`** (`6.0` de départ + `1.0 + 0.5 + 0.3 + 0.2 − 0.5 = +1.5`)

`[SubQ Savant 1.4 Free — OpenCode]`
