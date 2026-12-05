# Analyse pré-match (01) — Paris FC vs Le Mans

- **Compétition** : Ligue 1 (`13e` journée). Contrôle d'éligibilité validé : `12` matchs joués par chaque équipe dans la compétition, dont `6` à domicile pour le Paris FC et `6` à l'extérieur pour Le Mans (minimum de `6` matchs au total et `3` sur le terrain du jour respecté). Ligue vérifiée dans [`09_registre_ligues_eligibles.md`](../../methode/09_registre_ligues_eligibles.md).
- **Date et coup d'envoi** : samedi `5 décembre 2026` à `19 h 45` UTC (`20 h 45` heure locale).
- **Stade, météo et arbitre** :
  - *Enceinte et trajet* : Stade Jean-Bouin, Paris (`20 000` places, **pelouse synthétique**) — Le Mans vient de la Sarthe, trajet non renseigné dans le pack (`null`).
  - *Météo horaire au coup d'envoi* : `5.2 °C`, `0` millimètre de pluie, vent de `6.0` kilomètres par heure, rafales `14.0`. Soirée froide, sèche et calme : aucun signal météo.
  - *Arbitre* : `Bastien Dechepy` (`29` matchs suivis) — `4.48` cartons jaunes par match (moyenne de la compétition `3.71`), `5` rouges, **`19` penaltys (`0.66` par match)** et `25.45` fautes sifflées (moyenne `24.25`). Profil interventionniste, surtout dans la surface (voir [`acteurs/arbitres/bastien_dechepy.md`](../../acteurs/arbitres/bastien_dechepy.md) : `5` penaltys sur `6` matchs de Ligue 1 avant le `28/11`).
- **État des groupes et compositions (`statut avant H-1`)** : **composition officielle : `null`** (pack collecté avant la publication des onze ; la liste des remplaçants est vide dans le pack, donc les compositions ci-dessous sont **attendues, non officielles**).
  - **Paris FC (`Liam Rosenior`, `4-2-3-1` attendu, `2e` avec `23` points)** : onze attendu `Trapp` ; `Adama Camara`, `Samir Chergui`, `Diego Coppola`, `Hamari Traoré` ; `Maxime Lopez`, `Pierre Lees-Melou` ; `Ilan Kebbal`, `Pablo Pagis`, `Luca Koleosho` ; `Lassine Sinayoko`. Indisponible : `Nhoa Sangui` (blessure). Tous les moteurs offensifs sont attendus.
  - **Le Mans (`Patrick Videira`, `3-1-4-2` attendu, `14` points)** : onze attendu `Kocik` ; `Rayan Bamba`, `Samuel Yohou`, `Harold Voyer` ; `Lucas Bretelle` ; `Lucas Buadés`, `Jean Vercruysse`, `Daouda Traoré`, `Lucas Calodat` ; `Dame Gueye`, `Louis Mafouta`. Indisponibles : `Théo Eyoum`, `Martin Rossignol`, `Adil Bourabaa`, `Djibril Sidibé` (blessures).
  - **Presse locale datée** : *Le Parisien* (`04/12` : `Samuel Yohou`, capitaine du Mans à `35` ans, affronte son club formateur ; `05/12` : le Paris FC « encore en train de se remettre » de sa défaite à Brest face à un adversaire qui vient de battre Marseille et Lille) ; *L'Équipe* (`04/12` : `Rosenior` loue `Maxime Lopez`, « l'un des meilleurs joueurs du championnat à son poste ») ; *Actu.fr* (`05/12` : Le Mans décrite comme une équipe « chiante à jouer ») ; *Sports Orange* (`05/12` : deuxième confrontation toutes compétitions, la dernière en Ligue 2 le `21/12/2019`, `0 - 3` pour Le Mans) ; *BFM Business* (`28/11` : Les Manceaux enchaînent un deuxième succès de haute volée).
- **Planches et fiches inspectées avant rédaction** :
  - Statistiques et faits : [`Faits et tendances`](planches/01_paris_fc_vs_le_mans_01_faits_et_tendances.png) · [`Statistiques Paris FC (domicile)`](planches/01_paris_fc_vs_le_mans_02_stats_domicile.png) · [`Statistiques Le Mans (extérieur)`](planches/01_paris_fc_vs_le_mans_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Paris FC`](planches/01_paris_fc_vs_le_mans_04_pression_domicile.png) · [`Pression Le Mans`](planches/01_paris_fc_vs_le_mans_05_pression_exterieur.png)
  - Boussole et indice (régénérés depuis les records bruts, mêmes chiffres que le pack) : [`Boussole des scores`](planches/01_paris_fc_vs_le_mans_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/01_paris_fc_vs_le_mans_07_indice_niveau.png)
  - Boussole texte (`2` passes + corners) : [`boussoles_01_paris_fc_vs_le_mans.md`](data_prematch/boussoles_01_paris_fc_vs_le_mans.md)
  - Réseaux de passes : moyenne `6` matchs [`Paris FC`](planches/passing_networks/paris_fc/moyenne_6_matchs.png) · [`Le Mans`](planches/passing_networks/le_mans/moyenne_6_matchs.png)
  - Joueurs à surveiller : [`Top notes`](players_to_watch/01_paris_fc_vs_le_mans/1_top_rated.png) · [`Dynamique`](players_to_watch/01_paris_fc_vs_le_mans/2_trending.png) · [`Surperformance`](players_to_watch/01_paris_fc_vs_le_mans/3_overperformers.png) · [`Sous-performance`](players_to_watch/01_paris_fc_vs_le_mans/4_underperformers.png) · [`Créateurs`](players_to_watch/01_paris_fc_vs_le_mans/5_chance_creators.png), fiches texte [`1`](players_to_watch/01_paris_fc_vs_le_mans/fiche_1_top_rated.md) · [`2`](players_to_watch/01_paris_fc_vs_le_mans/fiche_2_trending.md) · [`3`](players_to_watch/01_paris_fc_vs_le_mans/fiche_3_overperformers.md) · [`4`](players_to_watch/01_paris_fc_vs_le_mans/fiche_4_underperformers.md) · [`5`](players_to_watch/01_paris_fc_vs_le_mans/fiche_5_chance_creators.md)
  - Dossier tactique `5` onglets : [`bundle`](data_prematch/bundles/01_paris_fc_vs_le_mans.md) · Presse : [`local_press`](data_prematch/local_press/01_paris_fc_vs_le_mans.md) · Faits : [`facts`](data_prematch/facts_01_paris_fc_vs_le_mans.txt) · Phases & repos : [`phases_and_rest`](data_prematch/phases_and_rest.json)
- **Garantie Double-Aveugle** : analyse sportive pure (`0` cote, `0` référence au marché, `0` conseil de pari).

---

## 0. Lecture d'entraîneur

- **Calendrier** : le Paris FC a joué à Brest le `27/11` (`0 - 1`, `192` heures de repos) ; Le Mans a reçu Lille le `28/11` (`2 - 1`, `168` heures). Aucune coupe récente dans le pack : pas de fatigue cachée, les deux effectifs sont frais.
- **Ce que chacun gagne ou risque** : le Paris FC est `2e` et veut rester au contact de la tête après sa défaite brestoise ; Le Mans, promu, est sur un nuage avec deux victoires de suite contre l'OM puis Lille et joue sans pression pour confirmer chez un gros.
- **Paris FC (`Liam Rosenior`)** :
  - *Sûr, sauf blessure inconnue* : `Kevin Trapp`, `Maxime Lopez`, `Pierre Lees-Melou`, `Lassine Sinayoko` (tous titulaires habituels). *Probable* : le onze indiqué ci-dessus, avec `Kebbal`, `Pagis` et `Koleosho` derrière `Sinayoko`.
  - *Inconnu* : qui entre et quand en cas de score bloqué (la fiche banc du pack est vide, `null`) ; `Rosenior` est un entraîneur de possession qui assume peu de rotation en championnat, mais le pack ne le prouve pas.
- **Le Mans (`Patrick Videira`)** :
  - *Sûr, sauf blessure inconnue* : `Nicolas Kocik`, `Samuel Yohou` (capitaine), `Lucas Bretelle`, `Lucas Calodat`, `Louis Mafouta`, `Dame Gueye`. *Probable* : `3-1-4-2` à `3` centraux, `Bretelle` seul devant, les couloirs confiés à `Buadés` et `Calodat`.
  - *Inconnu* : l'état exact du banc (`null`) ; `Yohou` a `35` ans et enchaîne, ce que l'analyse surveille (`Piste 20`).
- **Prédiction simple de comparaison** : même onze que le dernier match pour les deux équipes. L'analyse ci-dessous s'en écarte seulement là où les données du pack le montrent.

---

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Signal fort pour le Paris FC à domicile` (et défense mancelle perméable dehors)
- **Preuve factuelle** :
  - **Paris FC à domicile (`6` matchs)** : `5` victoires, `1` nul, `0` défaite (`2.67` points par match), `16` buts marqués pour `5` encaissés (`2.67` contre `0.83`), **`50 %` de cages inviolées (`3` sur `6`)**, `50 %` de matchs avec buts des deux équipes, et `3.50` grosses occasions créées contre `1.67` subies par match (`xG 2.17 / xGA 0.99`). En `1re` mi-temps à domicile : `6 : 1` (`4` meneurs à la pause, `2` nuls, **jamais mené**), `0 - 0` à la pause dans `2` matchs sur `6` ; en `2e` mi-temps : `10 : 4`. Distribution des buts marqués chez lui : `0` (`1`), `1` (`0`), `2` (`1`), `3` (`2`), `4+` (`2`) ; encaissés : `0` (`3`), `1` (`2`), `2` (`0`), `3` (`1`).
  - **Le Mans à l'extérieur (`6` matchs)** : `1` victoire, `2` nuls, `3` défaites (`0.83` point par match), `8` buts marqués pour `12` encaissés (`1.33` contre `2.00`), **`0 %` de cage inviolée (`0` sur `6`)**, `83 %` de matchs avec buts des deux équipes (`5` sur `6`), et `3.33` grosses occasions créées contre `3.67` subies (`xG 1.87 / xGA 2.20`). En `1re` mi-temps dehors : `2 : 7` (`4` matchs sur `6` menés à la pause), `0 - 0` à la pause `1` fois sur `6` ; en `2e` mi-temps : `6 : 5`. Distribution des buts marqués dehors : `0` (`1`), `1` (`3`), `2` (`1`), `3` (`1`) ; encaissés : `0` (`0`), `1` (`2`), `2` (`2`), `3` (`2`).
  - **Contrôles croisés** : la somme des attaques et défenses en présence (`2.67 + 2.00` d'un côté, `1.33 + 0.83` de l'autre) annonce un match **à environ `3` buts et plus**, avec un **écart net vers le receveur**. Le `Bilan 1re MT à la pause` (Paris FC `4-2-0`, Le Mans `0-2-4`) et le `1er but en 1re MT` (Paris FC `4 : 0`, Le Mans `1 : 4`) disent la même chose : Le Mans encaisse le premier coup avant le repos.
  - **Saison complète stabilisatrice** : Paris FC `2e` avec `23` points ; Le Mans avec `14` points. La tendance terrain du jour est donc confirmée par le bilan global, sans effet de petit échantillon.

### Ligne 2 — Forme récente (`6` derniers matchs de Ligue 1)
- **État du signal** : `Signal partagé, léger avantage au Paris FC` : le receveur est invaincu chez lui depuis cinq réceptions, mais Le Mans arrive sur deux victoires de prestige.
- **Preuve factuelle** : sur ses `6` derniers matchs, Paris FC compte `4` victoires et `2` défaites (`12` points, `2.00` par match) : `3 - 1` Monaco, `1 - 0` Auxerre, `4 - 0` Angers, `0 - 1` à Brest, plus `4 - 3` Rennes et `1 - 2` Lens. Le Mans, sur ses `6` derniers : `2` victoires, `2` nuls, `2` défaites (`8` points, `1.33`) : `0 - 3` Toulouse, `1 - 1` Auxerre, `0 - 2` Troyes, `1 - 1` Monaco, `3 - 2` à Marseille, `2 - 1` Lille. Priorité aux `2` derniers : Le Mans monte en puissance (`M-2` et `M-1` gagnés), Paris FC chute à Brest (`M-1`).

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : `100 %` des chiffres exploités portent sur la Ligue 1 `2026/27` ; aucun match de coupe n'entre dans les séries.

### Ligne 4 — Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal nuancé : la série extérieure du Mans est meilleure que son bilan brut`
- **Preuve factuelle** :
  - *Paris FC à domicile* : Nice (`6e`, `3 - 0`), Lyon (`7e`, `0 - 0`), Strasbourg (`15e`, `2 - 1`), Rennes (`11e`, `4 - 3`), Monaco (`8e`, `3 - 1`), Angers (`17e`, `4 - 0`). Un bilan `5-1-0` acquis en majorité contre des équipes du haut de tableau : il est solide, pas gonflé par un calendrier facile. Match de référence : **Monaco (`8e`, `3 - 1`)**.
  - *Le Mans à l'extérieur* : Rennes (`11e`, `2 - 3`), Nice (`6e`, `1 - 1`), Paris Saint-Germain (`1er`, `1 - 3`), Auxerre (`14e`, `1 - 1`), Troyes (`16e`, `0 - 2`), Marseille (`3e`, `3 - 2`). Le `2.00` but encaissé par match vient surtout des ogres (PSG, Marseille, Rennes) ; contre Nice et Auxerre, Le Mans encaisse `1` but par match. Match de référence : **Nice (`6e`, `1 - 1`)**. Aucun score hors norme à neutraliser (le plus grand écart est `2` buts).
  - *Confrontation directe* : aucune cette saison (les deux clubs ne se sont pas revus depuis `2019` en Ligue 2, autre époque, autre effectif).

### Ligne 5 — Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Signal de finition en faveur du Paris FC, mais gardiens proches de l'équilibre`
- **Preuve factuelle** :
  - *Gardiens* : `Kevin Trapp` cumule `+0.16` but évité par match sur ses `5` relevés (`-0.01`, `+0.32`, `+0.02`, `+0.29` et `-0.61` débuté par `Nkambadio`) : solide, sans surrégime. `Nicolas Kocik` est à `+0.11` en moyenne (`+0.37`, `+0.45`, `+0.12`, `-0.10`, `-0.29`) : neutre, en léger recul sur ses `2` derniers.
  - *Scores trompeurs* : le `3 - 2` du Mans à Marseille s'appuie sur `3.92` attendus contre `1.41` : la victoire est méritée, pas chanceuse. En revanche son `2 - 1` contre Lille repose sur `0.93` attendus contre `1.17` : ce score flatte plus que le jeu. Côté Paris FC, le `4 - 0` contre Angers est un vrai siège (`3.50` contre `0.46`), et la défaite `0 - 1` à Brest est logique (`1.96` contre `2.31`).
  - *Surrégime offensif* : `Lassine Sinayoko` marque `5` buts sur `3.17` attendus (`+1.8`, retour à la moyenne à prévoir) tandis que `Dame Gueye` affiche `0` but sur `2.48` attendus (`-2.5`, en dette) : les deux finisseurs peuvent échanger leur chance.

### Ligne 6 — Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Signal stable côté Paris FC, axe mancel à surveiller`
- **Preuve factuelle** : composition officielle `null`. Le Paris FC ne perd que `Nhoa Sangui` (non attendu dans le onze) et aligne son socle complet. Le Mans est privé de `4` joueurs, mais aucun des cadres attendus (le gardien `Kocik`, le capitaine `Yohou`, `Bretelle`, `Calodat`, `Mafouta`, `Gueye`) n'est annoncé absent ; en revanche son arrière-garde à `3` centraux inclut `Yohou` (`35` ans) et `Voyer`, et l'équipe encaisse `2.00` but et `3.67` grosses occasions par déplacement. La ligne qui peut céder est là.

### Ligne 7 — Production de corners
- **État du signal** : `Modéré pour le Paris FC`
- **Preuve factuelle** : Paris FC obtient `4.17` corners à domicile (`2.50` en `1re` MT, `1.67` en `2e`) et en concède `2.50` (`0.33` puis `2.17`). Le Mans obtient `3.33` corners dehors (`2.00` / `1.33`) et en concède `5.00` (`1.67` / `3.33`). Boussole corners : `4.65 - 3.15` (total `7.80`), avantage Paris FC à `61 %` sur le match. Levier réel mais étroit, et il se retourne si le Paris FC mène tôt (voir `Piste 23`).

---

## 2. Pistes à l'essai appliquées

- **Piste 1 — Défense recomposée** : côté Le Mans, la charnière à `3` n'est pas bricolée (Bamba, Yohou, Voyer) mais `Sidibé` manque et `Yohou` enchaîne à `35` ans ; le risque est une perte de vitesse dans les `30` derniers mètres, pas une désorganisation totale. Côté Paris FC, rien de significatif.
- **Piste 2 — Face-à-face** : le dernier duel date du `21/12/2019` en Ligue 2 (`0 - 3`), avec d'autres effectifs et d'autres entraîneurs. Aucune recette causale à en tirer (`null`).
- **Piste 5 — Fatigue** : `192` h contre `168` h de repos : les deux équipes sont fraîches, aucune branche fatigue n'est activée.
- **Piste 6 — Enjeu réel** : enjeu normal du haut de tableau pour le Paris FC, confirmation sans pression pour Le Mans. Pas de relâchement identifiable.
- **Piste 7 — Changement d'entraîneur** : aucun (`Rosenior` et `Videira` sont installés, le pack ne signale aucune nomination récente).
- **Piste 8 — Météo et arbitre** : `5.2 °C`, `0` pluie, vent faible, mais pelouse synthétique. L'arbitre `Dechepy` siffle `0.66` penalty par match : c'est le seul facteur externe réellement perturbateur, surtout avec deux équipes qui entrent dans la surface.
- **Pistes 9 et 10** : hors champ (match de championnat national, pas de duel européen).
- **Piste 11 et 12 — Volume de tirs contre grosses occasions, finition** : Le Mans crée `3.33` grosses occasions par déplacement ; ce volume est réel, pas un mirage de petits tirs. Sa finition penche malheureusement : `Dame Gueye` (`0` but sur `2.48` attendus) et `Buadés` (`0` but sur `0.67`) gaspillent, alors que `Sinayoko` surperforme. Annonce vérifiable : Le Mans se crée au moins `2` vraies occasions, mais sans garantie de les transformer.
- **Piste 13 — Tendances par mi-temps (avec mécanisme)** : Le Mans à l'extérieur affiche `2 : 7` en `1re` MT puis `6 : 5` en `2e`, avec un motif net : `0 : 4` encaissés entre la `31e` et la `45e`+, puis `3 : 1` marqués entre la `46e` et la `60e`. Mécanisme : défense à `3` qui recule avant le repos sous la circulation `Lopez`–`Lees-Melou`, puis réaction au retour des vestiaires. Côté Paris FC à domicile, `3 : 0` en `31'-45'` et `4 : 0` en `46'-60'` : le Paris FC frappe exactement dans les deux mêmes fenêtres. Annonce : un but du Paris FC juste avant la pause, et un but manceau juste après le repos.
- **Piste 14 — Facteur de changement (presse datée)** : `Rosenior` s'appuie sur `Lopez` (*L'Équipe*, `04/12`) ; Le Mans est décrite comme « chiante à jouer » (*Actu.fr*, `05/12`) et sort de deux victoires contre l'OM et Lille (*BFM Business*, `28/11`) ; `Yohou` vit un match particulier contre son club formateur (*Le Parisien*, `04/12`). Signal de bascule : Le Mans arrive avec une confiance maximale malgré son rang.
- **Piste 15** : promue en `Ligne 7` (corners ci-dessus).
- **Piste 16 — Mutation en bloc bas `5-4-1`** : Le Mans défend déjà à `3` centraux + un milieu bas ; sa capacité à reculer en bloc à cinq est réelle, et c'est précisément le profil qui peut étouffer le Paris FC après une ouverture du score.
- **Piste 17 — Contrecoup moral** : non activée : aucun objectif majeur perdu récemment, au contraire pour Le Mans.
- **Piste 18 — Résistance au pressing et duels `1`-contre-`1`** : `Kebbal` et `Koleosho` ont la charge de percuter les couloirs manceaux (`Buadés`, `Calodat`) ; en sens inverse `Calodat` (`8` centres au dernier match) cible le côté de `Traoré`/`Otávio`. Annonce : les `1`-contre-`1` se jouent sur les deux ailes, pas dans l'axe.
- **Piste 19 — Mentalité selon le score** : Le Mans est documentée en remontada (mené `0 - 2` à Marseille jusqu'à la `70e`, victoire `3 - 2` ; fiche [`acteurs/equipes/le_mans_fc.md`](../../acteurs/equipes/le_mans_fc.md)) et `2e` MT `5 : 4` quand elle est menée à la pause. Paris FC mène à la pause `4` fois à domicile et signe alors `6 : 4` en `2e` MT : il relâche un peu. Annonce : un éventuel `2 - 0` du Paris FC n'est pas un match mort, Le Mans revient.
- **Piste 20 — Charge physique** : `Yohou` (`35` ans, titulaire permanent) et `Sinayoko` (tous les matchs) sont les joueurs à surveiller ; pas d'alerte rouge documentée.
- **Piste 21a — Discipline × arbitre** : `Dechepy` (`4.48` jaunes, `0.66` penalty par match) croise une équipe de Le Mans qui cumule **`18` cartons jaunes et `1` rouge en `6` déplacements** (`3` jaunes par match) : risque élevé de cartons côté visiteur, et de penalty dans une surface très visitée.
- **Piste 21b — Finition tir par tir** : Paris FC porté par `Sinayoko` (`+1.8`) et `Koleosho` (`+0.9`) ; Le Mans plombé par `Gueye` (`−2.5`) mais créatif avec `Calodat` (`2.0` passes décisives attendues, `0` assist), `Mafouta` (`+0.2`).
- **Piste 22 — Équilibre du onze** : Paris FC équilibré (`Lopez`–`Lees-Melou` en sentinelles, `Kebbal`–`Pagis`–`Koleosho` en créateurs, `Sinayoko` en finisseur). Le Mans : `3` centraux + `Bretelle` seul = risque de submersion au milieu si les latéraux montent ensemble ; le `3-1-4-2` assume ce risque.
- **Piste 23 — Chute de corners malgré la domination** : le Paris FC obtient `1.67` corner seulement en `2e` MT chez lui, et la Boussole corners lui donne `2.57` en `2e` MT : les deux sources se contredisent. Si Paris FC mène tôt (voir `Cause n°11`), ses corners peuvent tomber.
- **Piste 24 — Mécanisme d'un `0 - 0`** : Le Mans n'a gardé aucune cage inviolée en `6` déplacements et marque dans `5` : le `0 - 0` final est très improbable, même si `2` `0 - 0` à la pause existent chez le Paris FC.
- **Piste 25 et Piste 35 — Profils d'entraîneurs** : voir la section `0` ; lecture de composition incertaine faute de banc renseigné.
- **Piste 29 — Régime d'entame** : Paris FC `Équilibré` (`h1_mult 0.869`) mais très dangereux chez lui (`6 : 1` en `1re` MT, `4` meneurs à la pause) ; Le Mans `Fragile d'entame (cède tôt)` (`1.174`). La porte `ET` du `0 - 0` échoue : `2 / 6` seulement côté Paris FC et `1 / 6` côté Le Mans. Annonce : but probable avant la pause.
- **Piste 30 — Lanceur invisible** : Le circuit manceau part du duo `Buadés`–`Rayan Bamba` (`14.5` passes par match) ; côté parisien, `Maxime Lopez` est le pivot (`26.8` passes avec `Lees-Melou`, `106.3` ballons par match). Si Le Mans coupe `Lopez`, il coupe la base parisienne.
- **Piste 31 — Gardien et plan de jeu, centres** : `Trapp` ne capte que `0` à `21.4 %` des centres selon les matchs, et Le Mans déborde beaucoup sur les ailes (`8` centres de `Calodat`, `7` de `Buadés` au dernier match) : c'est le levier manceau le plus concret sur coups de pied arrêtés et centres. En face, `Kocik` capte `4.5` à `10 %` : également faible, ce qui favorise les corners parisiens.
- **Piste 32 — Couloir fort × couloir poreux** : Le Mans attaque à `43 %` par la droite (couloir de `Buadés`), là où le Paris FC concède ses `2.17` corners en `2e` MT ; le Paris FC attaque surtout à gauche (`39 %`) avec `Koleosho`. Annonce : le danger manceau vient de son côté droit, le danger parisien de son côté gauche.
- **Piste 33** : rien de précis dans le pack.
- **Piste 34 — Rythme corners (observation pure)** : Paris FC `MT / Fin` corners `V1 / V1` (`45 %`), `1re / 2e MT` séparées `V1 / V1` (`28 %`) ; les corners parisiens devraient se faire surtout avant la pause (`2.50` contre `1.67`), à surveiller contre le scénario d'un Paris FC qui mène.
- **Pistes non déclenchées** : `26` à `28` (pas une coupe).

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Paris FC (`4` victoires, `2` défaites sur les `6` derniers)
1. **`M-1` (`27/11`, Ext. à Brest `0 - 1`, mi-temps `0 - 1`)** : battu sur un but avant la pause ; `1.96` attendus contre `2.31` et `4` grosses occasions contre `4` : la défaite est logique, pas un accident. Aucune réaction en `2e` MT (`0 - 0`). *Enquête :* rien de suspect, Brest a été plus dangereux.
2. **`M-2` (`22/11`, Dom. contre Angers `4 - 0`, mi-temps `0 - 0`)** : siège total en `2e` MT (`3.50` attendus contre `0.46`, `7` grosses occasions contre `1`, `10` corners à `2`) malgré une `1re` MT fermée. Mécanisme : bloc haut parisien qui use un adversaire regroupé, puis explosion après le repos.
3. **`M-3` (`07/11`, Ext. à Auxerre `1 - 0`, mi-temps `0 - 0`)** : match serré en contenu (`0.76` contre `0.81`) gagné sur une ouverture après le repos.
4. **`M-4` (`01/11`, Dom. contre Monaco `3 - 1`, mi-temps `2 - 0`)** : signature de la maison : deux buts avant la pause (`2.15` attendus contre `0.67`) contre un gros, puis gestion.
5. **`M-5` (`24/10`, Ext. à Lens `1 - 2`, mi-temps `1 - 0`)** : mené après la pause, renversé (`0.42` contre `1.06` attendus) : le déplacement est leur point faible.

#### Le Mans (`2` victoires, `2` nuls, `2` défaites sur les `6` derniers)
1. **`M-1` (`28/11`, Dom. contre Lille `2 - 1`, mi-temps `1 - 0`)** : victoire de prestige mais au-dessus du jeu (`0.93` attendus contre `1.17`, `1` grosse occasion contre `2`, `6` corners à `3`) : `Kocik` et la finition ont tenu.
2. **`M-2` (`22/11`, Ext. à Marseille `3 - 2`, mi-temps `0 - 2`)** : `M-2` de référence : mené de deux buts, Le Mans crée `7` grosses occasions et `3.92` attendus, renverse aux `70e`, `84e` et `90e` malgré un penalty manqué (`79e`). *Enquête :* ce n'est pas un hold-up, c'est une remontée méritée portée par la réaction après la pause (`3 : 0` en `2e` MT).
3. **`M-3` (`08/11`, Dom. contre Monaco `1 - 1`, mi-temps `0 - 1`)** : mené, égalisé en `2e` MT (`19` tirs à `6`) : même profil de réaction.
4. **`M-4` (`31/10`, Ext. à Troyes `0 - 2`, mi-temps `0 - 1`)** : `0.20` attendu seulement, `0` grosse occasion : stérilité complète à l'extérieur contre un mal classé, le vrai point noir du profil.
5. **`M-5` (`25/10`, Ext. à Auxerre `1 - 1`, mi-temps `0 - 0`)** : `1.33` contre `1.28`, `3` grosses occasions : équilibré.

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui (moteur toujours branché) | Dynamiques qui S'ARRÊTENT aujourd'hui (cause disparue ou inversée) |
|---|---|
| **La perméabilité manceau en `1re` mi-temps à l'extérieur** (`2 : 7` sur `6` déplacements, `4` fois mené à la pause, `0 : 4` en `31'-45'`) : la défense à `3` avec un `Yohou` de `35` ans recule avant le repos, et le Paris FC frappe `3 : 0` dans cette même tranche chez lui. | **La stérilité offensive du Mans** (`0.20` attendu à Troyes, `0 - 2`) : elle venait d'une attaque sans occasion ; depuis, Le Mans a créé `3.92` et `7` grosses occasions à Marseille avec le même groupe offensif. |
| **L'efficacité parisienne à domicile** (`2.67` buts par match, `4` meneurs à la pause, distribution sans aucun match à exactement `1` but) : moteur = double pivot `Lopez`–`Lees-Melou` + mobilité `Kebbal`/`Koleosho`. | **La solidité défensive parisienne récente à l'extérieur** (`0 - 1` à Brest) ne dit rien de Jean-Bouin, où le bilan est `5-1-0`. |
| **La remontada manceau après la pause** (`6 : 5` en `2e` MT dehors, `5 : 4` quand mené à la pause) : moteur = entraîneur qui change à la `55e` en moyenne et banc offensif (`2` buts du banc dehors). | **Le surrégime de `Sinayoko`** (`+1.8` buts sur attendus) peut se refroidir : ce n'est pas une dynamique de style mais une variance de finition. |
| **Le relâchement parisien quand il mène à la pause** (`6 : 4` en `2e` MT) : il ouvre la porte au retour manceau. | |

### C. Analyse Tactique (`Systèmes, duels 1-contre-1 et partage des buts par phase de jeu`)
1. **Confrontation des structures** : le `4-2-3-1` parisien attaque un `3-1-4-2` mancel. Avec le ballon, Paris FC fait tourner `Lopez`, `Lees-Melou` et `Pagis` pour attirer `Bretelle` seul devant la défense à trois, puis cherche `Kebbal`/`Koleosho` dans les demi-espaces entre les centraux et les pistons. Sans le ballon, Le Mans peut muter en bloc à cinq (les pistons descendent, `Vercruysse` recolle) : c'est le scénario `Piste 16` qui rend le Paris FC dépendant de ses coups de pied arrêtés et de sa patience. Le Paris FC a marqué `27 %` de ses buts sur coup de pied arrêté ou penalty (`6` sur `22`) contre seulement `19 %` pour Le Mans (`4` sur `16`).
2. **Duels `1`-contre-`1` sur les ailes (`3` derniers matchs)** : à gauche parisienne, `Koleosho` (`+0.5` de finition, `11` tirs) affronte `Buadés` (format `8` passes progressives, `9` tacles/interceptions sur un match) ; à droite, `Kebbal` (`0.8` passes décisives attendues, `10` tirs) défie `Calodat` (`8` centres, `2.0` xA), le meilleur créateur manceau, qui attaque de son côté. Les deux équipes vont se faire mal dos au ballon dans les couloirs.
3. **Partage exact des buts par phase de jeu** : *Paris FC* en attaque (`22` buts) : `15` dans le jeu courant (`68 %`), `3` sur coups de pied arrêtés (`14 %`), `3` penalties (`14 %`) et `1` contre son camp ; en défense (`10` buts) : `7` dans le jeu courant (`70 %`), **`0` sur coups de pied arrêtés**, `3` penalties (`30 %`). *Le Mans* en attaque (`16` buts) : `12` dans le jeu (`75 %`), `3` sur coups de pied arrêtés (`19 %`), `1` penalty ; en défense (`23` buts) : `17` dans le jeu (`74 %`), `3` sur coups de pied arrêtés, `2` penalties et `1` contre son camp. Lecture : Le Mans encaisse surtout en jeu courant, Paris FC encaisse surtout sur penalty (`3`) ; `Dechepy` siffle `0.66` penalty par match, c'est le croisement le plus dangereux du match.

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et double notation (`/ 10`)

1. **Verrou `1` — Plancher et plafond de buts (`Test symétrique Occasions ≠ Buts`)** :
   - **Paris FC (plancher `1`, central `2`, plafond `3`)** : *Sens B* (peu d'occasions mais marque) : `Kocik` est neutre, la défense manceau encaisse `2.00` buts et `3.67` grosses occasions par déplacement, et le Paris FC ne reste jamais muet à domicile (`0` but une seule fois sur `6`). *Sens A* (occasions mais pas de but) : `Sinayoko` surperforme (`+1.8`) et le Paris FC n'a jamais marqué exactement `1` but chez lui (distribution `0, 2, 3, 3, 4, 4`) : `1` est justement le score à éviter, `2` est le minimum cohérent. Pourquoi pas `3` ? Le Mans n'a encaissé `3` que `2` fois sur `6` dehors, et le Paris FC a déjà `2` matchs à `4+` : `3` reste dans le champ.
   - **Le Mans (plancher `1`, central `1`, plafond `2`)** : *Sens B* : il marque dans `5` déplacements sur `6`, le Paris FC n'a gardé que `3` cages inviolées sur `6`, et `Dame Gueye` est en dette (`0` but sur `2.48` attendus). *Sens A* : `Le Mans` a créé `3.33` grosses occasions par déplacement ; `Trapp` est solide mais pas surhumain (`+0.16`). Pourquoi pas `0` ? `0 %` de cage inviolée dehors et `83 %` de matchs à buts des deux côtés. Pourquoi pas `3` ? Il ne l'a fait qu'une fois dehors (à Marseille) et le Paris FC concède `0.83` but par match chez lui.
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin (`Score 2e mi-temps implicite = Score final − Score 1re mi-temps`)** :
   - Couple retenu : `(2 - 1) − (1 - 0) = 1 - 1` en `2e` mi-temps. Il respecte les deux profils : Paris FC `10 : 4` en `2e` MT à domicile (dont `6 : 4` quand il mène), Le Mans `6 : 5` en `2e` MT dehors (dont `5 : 4` quand elle est menée). Aucun but n'est placé dans une mi-temps interdite : Le Mans marque en `1re` MT `2` fois sur `6`, mais son réveil est bien documenté en `2e` MT.
   - Pourquoi pas `1 - 0` à la pause ? Possible (`24 %` selon la boussole ajustée) mais je retiens `1 - 0` plutôt que `0 - 0` à cause de la porte `ET` ratée (`2/6` × `1/6`) et du `0 : 4` manceau en `31'-45'`.
3. **Confrontation avec la boussole statistique des scores (`2` passes)** :
   - *Passe `1` (neutre)* : `1.01 - 0.37` à la pause (`1 / N / 2` `49 / 37 / 14 %`, `0 - 0` `27 %`) ; `2.26 - 1.24` au final (`59 / 19 / 21 %`, les deux marquent `61 %`, `3+` buts `66 %`).
   - *Passe `2` (ajustée `Équilibré` vs `Fragile d'entame`)* : `0.92 - 0.46` à la pause (`46 / 36 / 19 %`, `0 - 0` `25 %`) ; `2.20 - 1.39` au final (`55 / 21 / 24 %`, les deux marquent `65 %`, `3+` buts `67 %`).
   - *Indice d'écart de niveau* : `+1.97` en faveur du Paris FC (`59 / 23 / 18 %`), source modèle calibré interne (`55/32/13`), pas de site de pronostics. Les conditions du jour sont-elles constantes par rapport à la fenêtre ? Non sur un point : Le Mans vient de changer de statut mental après OM et Lille, et le Paris FC perd son élan après Brest. L'indice reste un repère de niveau, pas un oracle.
   - *Visuels liés* : [`Boussole des scores`](planches/01_paris_fc_vs_le_mans_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/01_paris_fc_vs_le_mans_07_indice_niveau.png)
4. **Double notation (`/ 10`)** :
   - **Note A — `Lisibilité du score et de l'issue` : `4.5 / 10`** : `2 - 1` (`9 %`), `1 - 1` (`9 %`), `1 - 0` (`7 %`) et `2 - 0` (`7 %`) sont presque à égalité ; l'issue victoire Paris FC (`55 %`) est lisible, le score exact non.
   - **Note B — `Chance que la prédiction passe` (événement : `Les deux équipes marquent`) : `7.0 / 10`** :
     1. *Point de départ (mesuré)* : fréquence habituelle `56 %` (`1 789` matchs) ; la boussole (passe ajustée) annonce `65 %` pour ce match. Je pars entre les deux : `6.0 / 10`.
     2. *Causes du jour* : Le Mans `83 %` de matchs à buts des deux côtés dehors et `0` cage inviolée en `6` déplacements (`+0.5`) ; le Paris FC marque dans `5` réceptions sur `6` et Le Mans a marqué dans `5` sur `6` (`+0.3`) ; la forme offensive mancelle (deux victoires, `3.92` attendus à Marseille) (`+0.3`) ; `Dechepy` à `0.66` penalty par match peut ajouter un but (`+0.2`) ; `Trapp` solide et `3` cages inviolées parisiennes chez lui freinent un peu (`−0.3`).
     3. *Ce qui rend ce match irrégulier* : composition officielle inconnue, banc du Paris FC non renseigné, `Sinayoko` en surrégime peut retomber ; si Le Mans ne marque pas en premier, elle a montré qu'elle réagit.
     4. *Résultat* : **`Chance estimée : 7.0 / 10`** (palier `Lisible sous réserve`) ; **apport de notre lecture : `+1.0`**.
   - **Condition `H-1`** : vérifier que `Sinayoko` et `Mafouta`/`Gueye` débutent bien. Si Le Mans laisse ses finisseurs sur le banc, la prédiction descend vers `6.0` et le score vers `2 - 0`.

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
Le Paris FC prend le ballon à domicile et fait tourner autour du duo `Lopez`–`Lees-Melou`. Le Mans défend d'abord à trois, recule avant le repos et cède un but dans la fenêtre où elle encaisse le plus (`31'-45'`), souvent sur une combinaison parisienne côté gauche. À la pause, `1 - 0`. Au retour des vestiaires, Le Mans pousse comme elle l'a fait à Marseille (`3 : 0` en `2e` MT) et égalise pendant que Paris FC, qui relâche quand il mène, encaisse. Le Paris FC a ensuite ses meilleures minutes en `46'-60'` et son stade derrière lui pour reprendre l'avantage. Issue la plus probable : `2 - 1`, avec `1 - 1` et `2 - 0` proches. *Vraie variation conditionnelle* : si Le Mans ouvre le score en première période (elle l'a fait `2` fois sur `6` en `1re` MT dehors), le Paris FC a déjà su renverser un match à domicile (`4 - 3` Rennes) et le match peut partir à `3 - 2`.

### 2. Conclusion logique
Le Paris FC est nettement plus fort chez lui (`5-1-0`, `16 : 5`) qu'il n'est en déplacement, et Le Mans est une équipe ouverte qui encaisse plus de `2` buts par déplacement sans jamais garder sa cage inviolée, mais qui marque toujours ou presque. Les deux mécanismes pointent vers un match avec des buts des deux côtés, gagné par le receveur sur la durée. Les `5` visuels confirment ce profil : [Top notes] montre `Sinayoko` (`7.9`) et `Maxime Lopez` (`7.9`) devant, avec `Bretelle` (`7.5`) comme meilleur Mancéau ; [Dynamique] souligne `Dame Gueye` (`2.2` xGI) et `Sinayoko` (`2.1`) ; [Surperformance] chiffre le surrégime de `Sinayoko` (`+1.8`) et de `Koleosho` (`+0.9`) ; [Sous-performance] expose la dette de `Gueye` (`−2.5`) et de `Kebbal` (`−0.9`) ; [Créateurs] donne `Calodat` (`2.0` xA) et `Pagis` (`1.3`) comme vrais serveurs. Leçon de l'index des erreurs (`Cause n°1`) : ne pas effacer le but manceau sous prétexte que Paris FC a `3` cages inviolées chez lui ; Le Mans a marqué dans `5` des `6` déplacements.

### 3. Points de fragilité et angles morts
- **Compositions officielles inconnues** : le pack ne fournit ni les bancs complets ni la composition `H-1` ; un forfait de dernière heure de `Trapp`, `Lopez` ou `Mafouta` changerait la lecture.
- **Le Mans en pleine confiance** : deux victoires contre l'OM et Lille peuvent la faire jouer sans peur, à l'inverse de son bilan comptable.
- **Finition** : `Sinayoko` surperforme et `Dame Gueye` sous-performe : la chance peut changer de camp, ce qui peut déplacer le score de `2 - 1` vers `1 - 1`.
- **Arbitre** : `Dechepy` peut ouvrir le match sur un penalty (`0.66` par match) : c'est une variance pure, pas une lecture.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués exactement dans ces conditions, les deux équipes marquent environ `7` fois ; au final le Paris FC gagne environ `5` fois, `2` nuls et Le Mans `2` à `3` fois. Le score le plus fréquent tourne autour de `2 - 1`.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : Paris FC maîtrise avant la pause face à un Le Mans qui recule et encaisse (`1 - 0` à la mi-temps), puis Le Mans réagit après le repos pendant que Paris FC relâche, avant un dernier temps fort parisien (`2 - 1`).
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Avantage Paris FC à la pause (1 - 0)`
   - **Score et issue finale** : `Victoire Paris FC (2 - 1)` *(variante réelle : `1 - 1` si Le Mans convertit sa réaction post-repos, `2 - 0` si le Paris FC verrouille)*
   - **`MT / Fin`** : `V1 / V1`
   - **`1re MT / 2e MT` séparées** : `V1 / X`
   - **Lisibilité du rythme inter-mi-temps** : `Moyenne (sensible à un but tardif de 1re MT)`
   - **Rythme corners (observation pure)** : total autour de `7.8`, Paris FC devant ; `MT / Fin` corners `V1 / V1` (`45 %`) ; `1re MT / 2e MT` corners `V1 / V1` (`28 %`) ; attention à la chute des corners parisiens en `2e` MT s'il mène (`2.17` concédés par le Paris FC contre `1.67` obtenus).
3. **Prédiction causale la plus probable** : **Condition et cause** : Le Mans joue très ouvert dehors (`3-1-4-2` à `3` centraux, `3.33` grosses occasions créées par déplacement) : aucune cage inviolée en `6` déplacements et des buts des deux côtés dans `5` ; Paris FC n'a encaissé chez lui que contre des adversaires entreprenants (Rennes, Monaco, Strasbourg), jamais contre les blocs repliés (Nice, Lyon, Angers), et Le Mans est de ce profil entreprenant, avec un `0 : 4` concédé en `31'-45'` et un réveil `3 : 1` en `46'-60'` → **Conséquence** : **`Les deux équipes marquent`**, avec un scénario `2 - 1`.
4. **Double notation (`/ 10`)** :
   - **Note A (`Lisibilité du score et de l'issue`)** : **`4.5 / 10`**
   - **Note B (`Chance que la prédiction passe`)** : **`7.0 / 10` — `Lisible sous réserve`** (`6.0` de départ + `0.5 + 0.3 + 0.3 + 0.2 − 0.3 = +1.0`)

`[SubQ Savant 1.4 Free — OpenCode]`
