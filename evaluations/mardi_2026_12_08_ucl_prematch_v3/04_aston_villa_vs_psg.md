# Analyse pré-match (04) — Aston Villa vs Paris Saint-Germain

- **Compétition** : Ligue des Champions (phase de ligue, `6e` journée). Contrôle d'éligibilité : **échantillon court** (`5` matchs européens pour chaque équipe, dont `2` à domicile pour Aston Villa et `2` à l'extérieur pour le PSG) : analyse sur échantillon partiel et fragile (`Ligne 3`), sans importer les chiffres de Premier League ou de Ligue 1. Compétition vérifiée dans [`09_registre_ligues_eligibles.md`](../../methode/09_registre_ligues_eligibles.md).
- **Date et coup d'envoi** : mardi `8 décembre 2026` à `20 h 00` UTC (`20 h 00` heure anglaise).
- **Stade, météo et arbitre** :
  - *Enceinte* : Villa Park, Birmingham (`43 205` places, pelouse naturelle).
  - *Météo horaire* : `10,2 °C`, `0` mm, vent `9,7` km/h, rafales `19,8` km/h. Conditions neutres.
  - *Arbitre* : **Alejandro José Hernández Hernández** (Espagne), `38` matchs : `5,76` cartons jaunes par match (moyenne `4,45`, très au-dessus), `13` rouges, **`22` penaltys** et `24,76` fautes sifflées. Profil très sanctionnateur, surtout sur les penaltys.
- **État des groupes et compositions (`statut avant H-1`)** : **composition officielle : `null`**.
  - **Aston Villa (entraîneur : Unai Emery, `4-2-3-1` attendu)** : `Zion Suzuki` ; `Matty Cash`, `Victor Nilsson Lindelöf`, `Pau Torres`, `Ian Maatsen` ; `Boubacar Kamara`, `João Gomes` ; `Alysson Edward`, `John McGinn`, `Johan Manzambi` ; `Nicolas Jackson`. Indisponibles : `Tyrone Mings`, `Matteo Ruggeri`, `Amadou Onana` (blessures).
  - **PSG (entraîneur : Luis Enrique, `4-3-3` attendu)** : `Matvey Safonov` ; `Achraf Hakimi`, `Ilya Zabarnyi`, `Willian Pacho`, `Nuno Mendes` ; `João Neves`, `Vítinha`, `Warren Zaïre-Emery` ; `Maghnes Akliouche`, `Ousmane Dembélé`, `Senny Mayulu`. Indisponibles sur la feuille du pack : `Fabián Ruiz`, `Désiré Doué`, `Khvicha Kvaratskhelia` (blessures).
  - **Presse locale datée** : [`Le Parisien` (`08/12`, `08 h 59`)](data_prematch/local_press/04_aston_villa_vs_psg.md) : PSG invaincu, Villa qui vient de combler trois buts de retard pour faire `3 - 3` contre Crystal Palace ; [`Flashscore` (`07/12`)](data_prematch/local_press/04_aston_villa_vs_psg.md) : PSG `2e` avec `13` points, une victoire le mettrait provisoirement en tête ; [`ici` (`07/12`)](data_prematch/local_press/04_aston_villa_vs_psg.md) cite Luis Enrique : « Gagner pour assurer le top 8 et un tour de moins à jouer ». **Contradiction signalée** : `Le Parisien` (`06/12`) et `ysscores` (`06/12`) annoncent `Fabián Ruiz` de retour dans le groupe, alors que la feuille du pack le donne indisponible : je garde les deux versions et le doute jusqu'à `H-1`.
- **Planches et fiches inspectées avant rédaction** :
  - Statistiques et faits : [`Faits et tendances`](planches/04_aston_villa_vs_psg_01_faits_et_tendances.png) · [`Statistiques Aston Villa (domicile)`](planches/04_aston_villa_vs_psg_02_stats_domicile.png) · [`Statistiques PSG (extérieur)`](planches/04_aston_villa_vs_psg_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Aston Villa`](planches/04_aston_villa_vs_psg_04_pression_domicile.png) · [`Pression PSG`](planches/04_aston_villa_vs_psg_05_pression_exterieur.png)
  - Boussole texte `2` passes : [`boussoles_04_aston_villa_vs_psg.md`](data_prematch/boussoles_04_aston_villa_vs_psg.md) *(les planches `boussole_scores.png` et `indice_niveau.png` ne figurent pas dans ce pack ; la distribution est lue en texte)*
  - Réseaux de passes : [`Aston Villa`](planches/passing_networks/aston_villa/moyenne_6_matchs.png) · [`PSG`](planches/passing_networks/paris_saint_germain/moyenne_6_matchs.png)
  - Joueurs à surveiller : [`Top notes`](players_to_watch/04_aston_villa_vs_psg/1_top_rated.png) · [`Dynamique`](players_to_watch/04_aston_villa_vs_psg/2_trending.png) · [`Surperformance`](players_to_watch/04_aston_villa_vs_psg/3_overperformers.png) · [`Sous-performance`](players_to_watch/04_aston_villa_vs_psg/4_underperformers.png) · [`Créateurs`](players_to_watch/04_aston_villa_vs_psg/5_chance_creators.png), fiches texte [`1`](players_to_watch/04_aston_villa_vs_psg/fiche_1_top_rated.md) · [`2`](players_to_watch/04_aston_villa_vs_psg/fiche_2_trending.md) · [`3`](players_to_watch/04_aston_villa_vs_psg/fiche_3_overperformers.md) · [`4`](players_to_watch/04_aston_villa_vs_psg/fiche_4_underperformers.md) · [`5`](players_to_watch/04_aston_villa_vs_psg/fiche_5_chance_creators.md)
  - Faits : [`facts`](data_prematch/facts_04_aston_villa_vs_psg.txt) · Environnement : [`club_env`](data_prematch/club_env_04_aston_villa_vs_psg.xlsx) · Presse : [`local_press`](data_prematch/local_press/04_aston_villa_vs_psg.md) · Phases & repos : [`phases_and_rest`](data_prematch/phases_and_rest_ucl_20261208.json) · Mémoire : [`acteurs/equipes/paris_saint_germain.md`](../../acteurs/equipes/paris_saint_germain.md)
- **Garantie Double-Aveugle** : analyse sportive pure (`0` cote, `0` référence au marché, `0` conseil de pari).

---

## 0. Lecture d'entraîneur

- **Calendrier** : `5e` match européen depuis le `08/09` ; dernier match européen le `24/11`/`25/11` (Villa au Galatasaray, PSG contre Rome). Villa a reçu Crystal Palace samedi (`3 - 3` après avoir été mené de `3` buts), PSG a gagné `2 - 0` à Toulouse vendredi.
- **Aston Villa (Unai Emery)** : `4-2-3-1` avec `Kamara`–`João Gomes` en double pivot, `McGinn` meneur et `Jackson` en pointe. Il a perdu `Mings`, `Ruggeri` et `Onana` (défense et milieu), mais garde `Pau Torres` et `Lindelöf`. *Sûr* : `Suzuki`, `Pau Torres`, `McGinn`. *Probable* : ce onze. *Inconnu* : l'entente de la charnière.
- **PSG (Luis Enrique)** : `4-3-3` avec `Hakimi` et `Nuno Mendes` très hauts, `Vítinha`–`João Neves`–`Zaïre-Emery` au milieu et `Dembélé` en pointe. Il perd `Kvaratskhelia` et `Doué`, et peut récupérer `Fabián Ruiz` (presse contradictoire). *Sûr* : `Hakimi`, `Vitinha`, `Dembélé`. *Probable* : `Safonov` dans les buts. *Inconnu* : `Ruiz`.
- **Prédiction simple de comparaison** : PSG invaincu (`4` victoires `1` nul, `22` buts), Villa `3` victoires `2` défaites (`12` buts). Mais Villa à domicile européen : `9` buts pour `1` encaissé en `2` matchs, et PSG dehors : `10` buts pour `2` en `2` matchs. Deux machines offensives sur leur terrain.

---

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Signal fort : deux attaques en surrégime sur leur terrain, deux défenses qui prennent des buts`
- **Preuve factuelle** :
  - **Aston Villa à domicile (`2` matchs)** : `6 - 0` Fenerbahçe, `3 - 1` Viking (`6` points), `9` buts pour `1` encaissé. Ses `2` premières périodes maison : `5 - 0` (3-0, 2-0) : entame écrasante.
  - **PSG à l'extérieur (`2` matchs)** : `4 - 2` à Manchester City, `6 - 0` à Villarreal (`6` points), `10` buts pour `2` encaissés. Ses `2` premières périodes dehors : `7 - 0` (3-0, 4-0) : entame écrasante aussi.
  - **Contrôles croisés** : `Bilan 1re MT` : Villa `2 - 0 - 0` chez lui, PSG `2 - 0 - 0` dehors ; `1er but en 1re MT` : Villa `2 : 0`, PSG `2 : 1`.
  - **Saison complète** : Villa `3` victoires `2` défaites (`9` points), PSG `4` victoires `1` nul (`13` points).

### Ligne 2 — Forme récente (`6` derniers matchs de championnat)
- **État du signal** : `Signal : PSG impitoyable, Villa irrégulière dehors mais invaincue en Europe sur son terrain`
- **Preuve factuelle** : PSG `V V V V N` sur ses `5` européens (`6 - 1`, `4 - 2`, `4 - 2`, `6 - 0`, `2 - 2`) : il marque `22` buts. Villa `V V V D D` (`3 - 2`, `6 - 0`, `3 - 1`, `0 - 3`, `0 - 1`) : ses `2` défaites sont à l'extérieur, à Barcelone et au Galatasaray. Les `2` derniers : PSG `2 - 2` contre Rome (freiné), Villa `0 - 1` au Galatasaray (dominée en création : `0` grosse occasion).

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée, échantillon partiel`
- **Preuve factuelle** : `5` matchs européens seulement, dont `2` sur le terrain du jour. Aucun chiffre de Premier League ou de Ligue 1 n'entre dans les calculs ; la presse ne sert qu'aux faits datés (formes, blessures).

### Ligne 4 — Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal : PSG a battu les meilleurs, Villa a gonflé contre des adversaires moyens`
- **Preuve factuelle** :
  - *Aston Villa* : Brugge (`13e`) `3 - 2` extérieur, Fenerbahçe (`16e`) `6 - 0` domicile, Viking (`26e`) `3 - 1` domicile, Barcelone (`4e`) `0 - 3` extérieur, Galatasaray (`14e`) `0 - 1` extérieur. Ses `2` réceptions ont été contre des équipes de milieu de tableau (`16e`, `26e`) : le `9 - 1` est à pondérer, et le match de référence contre un `top 8` est le `0 - 3` à Barcelone.
  - *PSG* : Slovan Bratislava (`36e`) `6 - 1` domicile, Manchester City (`8e`) `4 - 2` extérieur, Barcelone (`4e`) `4 - 2` domicile, Villarreal (`21e`) `6 - 0` extérieur, Roma (`25e`) `2 - 2` domicile. Ses `2` victoires dehors sont contre City (`8e`) et Villarreal (`21e`) : le `10 - 2` extérieur est obtenu contre le top et le milieu de tableau.
  - Aucune confrontation directe récente dans le pack.

### Ligne 5 — Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Signal fort : PSG finit au-dessus de ses occasions, et les défenses prennent plus que prévu`
- **Preuve factuelle** :
  - *Gardiens* : Villa `Suzuki` ce soir (données du pack à vérifier dans l'onglet gardien) ; PSG `Safonov` ce soir. Les gardiens titulaires mesurés sur les matchs passés ne sont pas ceux qui jouent forcément : à contrôler à `H-1`.
  - *Surrégime offensif* : PSG `22` buts pour environ `14,2` attendus (+`7,8`) : très au-dessus de sa création. Villa `12` buts pour environ `10,3` attendus (+`1,7`) : modérément au-dessus.
  - *Défense en miroir* : PSG encaisse `8` buts sur `5` matchs malgré une possession dominante ; Villa `6` encaissés, dont `5` en `2` déplacements.
  - *Finition* : à surveiller côté PSG `Dembélé`, `Hakimi`, `Mayulu` ; côté Villa `Jackson`, `McGinn`.

### Ligne 6 — Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Signal fort : PSG sans deux stars offensives, Villa sans trois joueurs dont Onana`
- **Preuve factuelle** : composition officielle `null`. PSG sans `Kvaratskhelia` ni `Doué` (blessures), `Fabián Ruiz` entre indisponibilité du pack et retour annoncé par la presse ; Villa sans `Mings`, `Ruggeri`, `Onana`. Le banc parisien garde des options pourtant annoncées vides dans la feuille (`subs : []`), ce qui limite la lecture du banc.

### Ligne 7 — Production de corners
- **État du signal** : `Signal moyen`
- **Preuve factuelle** : Villa obtient `6,2` corners par match (`5`, `9`, `8`, `8`, `1`) et en concède `5,2` (`4`, `7`, `6`, `4`, `5`) ; PSG en obtient `4,4` (`7`, `2`, `2`, `8`, `3`) et en concède `5,2` (`2`, `11`, `3`, `4`, `4`).
  - *Question n°1 (avance précoce)* : si l'une des deux équipes mène tôt, ses corners peuvent chuter ; le scénario retenu est un match serré à `1 - 1` à la pause, donc l'urgence continue.
  - *Question n°2 (vent)* : `19,8` km/h de rafales, sans effet.
  - *Question n°3 (frein)* : les deux équipes centrent peu en Europe (PSG `4,4` corners, Villa `6,2`) : frein réel sur un gros total de corners.
  - Les corners ne portent pas de prédiction ici.

---

## 2. Pistes à l'essai appliquées

- **Piste 1 — Défense recomposée** : **activée** côté Villa (`Mings` et `Ruggeri` absents, `Lindelöf`–`Pau Torres` inédits) ; côté PSG la charnière `Zabarnyi`–`Pacho` est titulaire mais les latéraux sont très hauts.
- **Piste 2 — Face-à-face** : aucun historique récent exploitable ; sans effet prévu.
- **Piste 5 — Fatigue ligne par ligne** : Villa a joué samedi (`79` h de repos), PSG vendredi (`103` h) : avantage de fraîcheur parisien réel, à ventiler sur la ligne qui presse.
- **Piste 6 — Enjeu** : PSG joue le top 8 (une victoire le mettrait provisoirement en tête), Villa joue aussi sa place : enjeu maximal.
- **Piste 7 — Nouvel entraîneur** : aucun (Emery et Enrique en place).
- **Piste 8 — Météo et arbitre** : `Hernández Hernández` à `5,76` cartons et `22` penaltys en `38` matchs : risque de penalty réel dans un match avec deux surfaces visitées.
- **Piste 11 — Petits tirs contre vraies occasions** : Villa `3,2` grosses occasions par match en moyenne (dont `8` contre Viking) ; PSG `4,2` : les deux créent de vraies occasions.
- **Piste 12 — Crise d'efficacité** : PSG au-dessus de ses attendus (surrégime, à ne pas prolonger aveuglément), Villa légèrement au-dessus.
- **Piste 13 — Tendances par mi-temps (mécanisme)** : les deux équipes sont monstrueuses en `1re` période sur leur terrain respectif (`5 - 0` et `7 - 0` cumulés) mais PSG a concédé `2` buts en `2e` MT à City ; annonce : début de match très animé.
- **Piste 14 — Facteur de changement (presse datée)** : Villa vient d'arracher un `3 - 3` contre Crystal Palace en comblant trois buts : moral élevé mais défense exposée ; PSG reste sur une série de victoires et une invincibilité européenne.
- **Piste 16 — Bloc bas `5-4-1`** : non concerné : les deux équipes défendent à quatre.
- **Piste 17 — Contrecoup moral** : aucun.
- **Piste 18 — Duels `1`-contre-`1` et pressing** : `Hakimi` et `Nuno Mendes` contre les ailiers de Villa : le PSG attaque par les ailes ; `Jackson` contre `Pacho`.
- **Piste 19 — Mentalité selon le score** : PSG menant `0 - 2` à la pause à Toulouse a géré et fini à dix : profil gestionnaire. Villa menée `3 - 0` samedi a arraché le nul : profil de remontada.
- **Piste 20 — Charge individuelle** : sans donnée de minutes cumulées ; `null`.
- **Piste 21a — Discipline × arbitre** : `13` rouges et `22` penaltys en `38` matchs pour l'arbitre : le risque disciplinaire est un des plus élevés du pack. PSG a `0` rouge européen, Villa `0`.
- **Piste 21b — Finition tir par tir** : voir `Ligne 5`.
- **Piste 22 — Équipe déséquilibrée par sa composition** : PSG aligne `Hakimi`–`Nuno Mendes` très hauts avec un milieu à trois qui couvre : équilibre tenu. Villa aligne deux récupérateurs (`Kamara`, `João Gomes`) devant une charnière remaniée : plutôt équilibrée, mais sans `Onana` la couverture baisse.
- **Piste 23 — Freins aux corners** : voir `Ligne 7`.
- **Piste 24 — Mécanisme d'un `0 - 0`** : aucun verrou : boussole `0 - 0` à `10 %` à la pause, les deux attaques sont armées. Écarté.
- **Piste 25 et Piste 35** : voir section `0` : Emery derby européen chez lui, Enrique qui gère ses temps forts.
- **Piste 29 — Régime d'entame** : boussole `Forte (tendance d'entame franche)` côté PSG ; les deux équipes ont `2 - 0` `0 - 0` cumulés à la pause : régime `Sprint d'entame` plutôt que verrou.
- **Piste 30 — Lanceur invisible** : PSG par `Vítinha` et `Hakimi` ; Villa par `McGinn` et `Kamara`.
- **Piste 31 — Gardien et centres** : `Suzuki` et `Safonov` à contrôler, sans données de captures de centres lues ici : `null` honnête.
- **Piste 32 — Couloir fort contre couloir poreux** : **activée** : le PSG génère surtout à droite (`1,04` de menace moyenne par match contre `0,77` à gauche sur le pack) et concède surtout à gauche (`0,73`) ; Villa génère surtout à gauche (`0,72`) et concède surtout à droite (`0,83`). La droite parisienne tombe donc sur le côté droit le plus poreux de Villa : croisement réel.
- **Piste 33 — Repli sur absences ciblées** : Villa sans `Mings` peut reculer sa ligne ; non prouvé.
- **Piste 34 — Rythme corners** : observation pure : total autour de `10`.
- **Piste 36 — Configuration selon le score** : Villa menée a montré samedi qu'elle monte (3-3 après 0-3) ; PSG menant gère (Toulouse). Deux réactions opposées au score : à jouer dans la `2e` MT.
- **Pistes non déclenchées** : `26` à `28` (pas une coupe nationale).

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Aston Villa
1. **`M-1` (`24/11`, au Galatasaray, `0 - 1`, pause `0 - 0`)** : `0,59` contre `0,49` attendu, `0` grosse occasion contre `1`. *Enquête* : match fermé, perdu sur un but après le repos. Villa n'a rien créé.
2. **`M-2` (`03/11`, à Barcelone, `0 - 3`, pause `0 - 1`)** : `0,71` contre `1,86`, `1` grosse occasion contre `5`.
3. **`M-3` (`21/10`, à domicile contre Viking, `3 - 1`, pause `2 - 0`)** : `2,70` contre `0,74`, `8` grosses occasions contre `1`.
4. **`M-4` (`14/10`, à domicile contre Fenerbahçe, `6 - 0`, pause `3 - 0`)** : `3,11` contre `1,73`, `3` grosses occasions contre `3`.
5. **`M-5` (`08/09`, à Brugge, `3 - 2`, pause `3 - 1`)** : `3,22` contre `1,53`, `4` grosses occasions contre `2`.

#### Paris Saint-Germain
1. **`M-1` (`25/11`, à domicile contre Roma, `2 - 2`, pause `1 - 1`)** : `1,73` contre `2,65` attendu, `3` grosses occasions contre `6`. *Enquête* : le PSG a été dominé défensivement chez lui, sauvé par son attaque.
2. **`M-2` (`03/11`, à Villarreal, `6 - 0`, pause `4 - 0`)** : `2,37` contre `0,70`, `3` grosses occasions contre `0`.
3. **`M-3` (`20/10`, à domicile contre Barcelone, `4 - 2`, pause `1 - 0`)** : `3,70` contre `2,23`, `7` grosses occasions contre `5`.
4. **`M-4` (`14/10`, à Manchester City, `4 - 2`, pause `3 - 0`)** : `1,83` contre `2,63` attendu, `3` grosses occasions contre `6`. *Enquête* : gagne en surrégime avec `3 - 0` à la pause, puis concède `1 - 2` après le repos.
5. **`M-5` (`09/09`, à domicile contre Slovan, `6 - 1`, pause `3 - 0`)** : `4,57` contre `0,76`, `8` grosses occasions contre `1`.

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui (moteur toujours branché) | Dynamiques qui S'ARRÊTENT aujourd'hui (cause disparue ou inversée) |
|---|---|
| **PSG marque à chaque match européen** (`5/5`, `22` buts) : moteur `Hakimi`–`Nuno Mendes`–`Vitinha`–`Dembélé`, tous présents. | **Le surrégime offensif de PSG** (`+7,8` buts sur ses attendus) : appelé à retomber partiellement (`Ligne 5`). |
| **Villa est une machine à domicile en Europe** (`9` buts en `2` réceptions) : `Jackson`, `McGinn`, `Pau Torres` présents. | **La défense de Villa comme verrou** : `1` but encaissé seulement contre Fener et Viking, mais c'était un milieu de tableau ; sans `Mings` et `Onana`, elle est plus fragile. |
| **PSG concède des occasions même en gagnant** (`2,65` attendu concédé contre Roma, `6` grosses occasions) : sa ligne haute est toujours là. | **L'invincibilité défensive de PSG** : `4` des `5` matchs avec au moins `1` but encaissé. |
| **Villa encaisse contre les grandes équipes** (`0 - 3` Barcelone, `0 - 1` Galatasaray) : le niveau monte. | **Le souvenir du 6 - 0 contre Fenerbahçe** : `6` buts pour `3,11` attendus, surrégime de finition. |

### C. Analyse Tactique (`Systèmes, duels 1-contre-1 et partage des buts par phase de jeu`)
1. **Confrontation des structures** : `4-2-3-1` d'Emery, compact avec deux récupérateurs et des transitions par `McGinn`/`Jackson`, contre `4-3-3` parisien à latéraux très hauts et milieu technique. Le PSG voudra étouffer `Kamara`–`João Gomes` ; Villa cherchera les transitions dans le dos de `Hakimi` et `Nuno Mendes`.
2. **Duels `1`-contre-`1` sur les ailes (`3` derniers matchs)** : `Hakimi` (latéral droit parisien) contre `Maatsen` (latéral gauche) ; `Nuno Mendes` contre `Cash` (latéral droit). Côté Villa, `Alysson Edward` et `McGinn` cherchent les espaces laissés par les montées parisiennes. Le duel `Hakimi`–`Maatsen` est le plus décisif.
3. **Partage exact des buts par phase de jeu (`Matchs_Equipe`)** : Villa `10` buts dans le jeu, `0` coup de pied arrêté, `2` penaltys ; PSG `21` dans le jeu, `0` coup de pied arrêté, `1` penalty. Les deux marquent presque exclusivement dans le jeu ; les penaltys de Villa (`2`) restent une voie à part face à un arbitre qui en siffle `22` en `38` matchs.

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et double notation (`/ 10`)

1. **Verrou `1` — Plancher et plafond de buts (`Test symétrique Occasions ≠ Buts`)** :
   - **Aston Villa (plancher `1`, central `2`, plafond `3`)** : *Sens A* : `9` buts en `2` réceptions, `2,9` attendus en moyenne à domicile, `PSG` a concédé `2` buts à City et `2` contre Roma, charnière parisienne agressive mais exposée. *Sens B* : `0` but à Barcelone et au Galatasaray, `0` grosse occasion au dernier match, PSG garde `Pacho` et `Zabarnyi`. Pourquoi pas `1` ? Villa est chez elle et marque `4,5` buts par réception. Pourquoi pas `3` en central ? Le PSG n'a pas encaissé plus de `2` sur ses matchs du pack et Villa n'a pas ses meilleurs créateurs de profondeur.
   - **PSG (plancher `1`, central `2`, plafond `3`)** : *Sens A* : `10` buts en `2` déplacements, `4,2` grosses occasions par match, `Dembélé`, `Hakimi`, `Vitinha` présents. *Sens B* : `22` buts pour `14,2` attendus (surrégime), manque `Kvaratskhelia` et `Doué` ; Villa n'a encaissé qu'un but en `2` réceptions. Pourquoi pas `1` ? PSG a marqué dans `5/5` matchs européens. Pourquoi pas `3` en central ? Villa est solide chez elle et le PSG peut gérer après avoir marqué.
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin (`Score 2e mi-temps implicite = Score final − Score 1re mi-temps`)** :
   - Couple retenu : `2 - 2` final, `1 - 1` à la pause, donc `1 - 1` en seconde période. Les deux équipes ont des `1re` périodes explosives sur leur terrain, mais leurs défenses se sont aussi ouvertes ; `1 - 1` à la pause existe chez les deux (Villa `3 - 3` contre Palace, PSG `2 - 2` contre Roma). En seconde période, Villa a concédé `2` en `2` matchs maison et le PSG `2` en `2` déplacements : `1 - 1` est le plus cohérent.
   - Pourquoi pas `0 - 0` à la pause ? La boussole le donne à `10 %`, avec `68 %` de matchs à `2+` buts dès la première période.
3. **Confrontation avec la boussole statistique des scores (`2` passes)** :
   - *Passe `1` (neutre)* : `1,09 - 1,40` à la pause (`30 / 26 / 44 %`, `0 - 0` `10 %`) ; `2,54 - 2,26` au final (`46 / 18 / 37 %`, les deux marquent `79 %`, `3+` buts `83 %`).
   - *Passe `2` (ajustée « échantillon court »)* : `1,09 - 1,40` à la pause ; `2,68 - 2,25` au final (`47 / 17 / 36 %`). `MT / Fin` : `V2 / V2` (`29 %`), `V1 / V1` (`27 %`) ; `1re / 2e MT` : `V2 / V1` (`21 %`).
   - *Lecture critique* : la boussole annonce un match très ouvert (`4,9` buts attendus) et deux issues proches (`47 %` Villa, `36 %` PSG). Conditions **non constantes** : les `2` réceptions de Villa étaient contre Fener et Viking, les `2` déplacements du PSG contre City et Villarreal ; les niveaux se croisent ce soir et la boussole ne tranche pas.
4. **Double notation (`/ 10`)** :
   - **Note A — `Lisibilité du score et de l'issue` : `3,5 / 10`** : aucun score au-dessus de `6 %`, deux équipes invaincues sur leur terrain, échantillon court.
   - **Note B — `Chance que la prédiction passe` (événement : `Plus de 2,5 buts dans le match`) : `7,7 / 10`** :
     1. *Point de départ (mesuré)* : fréquence habituelle « 3 buts ou plus » `56 %` ; boussole neutre `83 %`. Départ entre les deux : `7,0 / 10`.
     2. *Causes du jour* : PSG a marqué `10` buts en `2` déplacements et `5/5` de ses matchs européens ont dépassé `2,5` buts (`+0,3`) ; Villa a marqué `9` buts en `2` réceptions et `4/5` de ses matchs ont dépassé `2,5` (`+0,2`) ; les deux défenses concèdent (PSG `4/5` matchs avec au moins un but pris, Villa sans `Mings`/`Onana`) (`+0,2`) ; l'arbitre siffle `22` penaltys en `38` matchs (`+0,1`) ; `Dembélé`, `Hakimi`, `Vitinha` et `Jackson` sont là (`+0,1`). Mais Villa n'a encaissé qu'un but en `2` réceptions et pourrait verrouiller (`−0,1`) ; le PSG mène souvent et gère ensuite (Toulouse `0 - 2` puis gestion) (`−0,1`).
     3. *Ce qui rend ce match irrégulier* : compositions non officielles, `Fabián Ruiz` entre absence et retour, gardiens incertains, échantillon de `5` matchs par équipe.
     4. *Résultat* : **`Chance estimée : 7,7 / 10`** (palier « lisible sous réserve ») ; **apport de notre lecture : +0,7**.
   - **Condition `H-1`** : si `Dembélé` ou `Hakimi` ne démarre pas, la première cause parisienne baisse (`−0,2`) ; si Villa aligne cinq défenseurs, la cause villa s'affaiblit.

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
Match d'attaques : les deux équipes entrent vite dans le match, le PSG par ses latéraux et Villa par ses transitions, et la pause arrive à `1 - 1`. Après le repos, les espaces grandissent (les deux lignes hautes), le PSG prend le ballon mais Villa reste dangereuse en contre : `2 - 2`, avec un dernier quart où le PSG pousse et Villa sort en transition. *Vraies variations* : `1 - 2` si le PSG tue le match sur penalty, `3 - 2` si l'arbitre siffle un penalty pour Villa dans un match fou, `1 - 1` si les gardiens sortent un grand match.

### 2. Conclusion logique
La `Ligne 1` montre deux attaques dominantes sur leur terrain, la `Ligne 4` que le PSG a battu des adversaires plus forts que ceux de Villa, la `Ligne 5` que le PSG est en surrégime tandis que Villa est plus « normale », et la `Ligne 6` que les absents touchent des deux camps. Le seul terrain solide commun est le volume de buts, pas le vainqueur. Les `5` visuels :
- [Top notes] met les cadres parisiens et `McGinn` en tête.
- [Dynamique] confirme `Dembélé`/`Hakimi` en forme et `Jackson` à l'inverse.
- [Surperformance] expose le PSG au-dessus de ses occasions.
- [Sous-performance] montre les défenseurs de Villa exposés.
- [Créateurs] place `Vitinha` et `McGinn` devant.

Prédiction la plus directe : **plus de `2,5` buts**.

### 3. Points de fragilité et angles morts
- Échantillon de `5` matchs par équipe, gardiens non confirmés.
- `22` penaltys en `38` matchs pour l'arbitre : un penalty peut décider, dans un sens ou dans l'autre.
- Villa a encaissé `5` buts en `2` déplacements : sa défense contre un vrai top est la vraie inconnue.
- PSG peut gérer s'il mène tôt (Toulouse).
- Compositions officielles inconnues ; contradiction `Fabián Ruiz`.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs dans ces conditions, il y aurait `3` buts ou plus environ `8` fois ; Villa gagnerait environ `4` fois, `2` nuls, le PSG `4` fois.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : entame intense des deux côtés, `1 - 1` à la pause, puis un second acte où les défenses s'ouvrent encore et où le PSG pousse sans pouvoir se détacher (`2 - 2`).
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Nul à la pause (1 - 1)`
   - **Score et issue finale** : `Match nul (2 - 2)` *(variante : `1 - 2` sur penalty parisien, `3 - 2` si Villa obtient un penalty)*
   - **`MT / Fin`** : `X / X`
   - **`1re MT / 2e MT` séparées** : `X / X`
   - **Lisibilité du rythme inter-mi-temps** : `Faible — bascule ouverte`
   - **Rythme corners (observation pure)** : total autour de `10`, avantage indicatif Villa.
3. **Prédiction causale la plus probable** : **Condition et cause** : *création* : les deux équipes créent plus de trois grosses occasions par match européen, le PSG a marqué dix buts en deux déplacements et Villa neuf en deux réceptions, et les deux défenses concèdent au moins un but dans quatre matchs sur cinq ; *conversion* : `Dembélé`, `Hakimi`, `Vitinha` et `Jackson` sont alignés, l'arbitre siffle beaucoup de penaltys (`22` en `38` matchs), mais le PSG est en surrégime (`+7,8` buts sur ses attendus) et Villa n'a encaissé qu'un but en deux réceptions, ce qui freine un festival de buts → **Conséquence** : **`Plus de 2,5 buts dans le match`**.
4. **Double notation (`/ 10`)** :
   - **Note A (`Lisibilité du score et de l'issue`)** : **`3,5 / 10`**
   - **Note B (`Chance que la prédiction passe`)** : **`7,7 / 10` — `lisible sous réserve`** (`7,0` de départ `+ 0,3 + 0,2 + 0,2 + 0,1 + 0,1 − 0,1 − 0,1` ; apport `+0,7`)

[SubQ Savant 1.4 Free — OpenCode]
