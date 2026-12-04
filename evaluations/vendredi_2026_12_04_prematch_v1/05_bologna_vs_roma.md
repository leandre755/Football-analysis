# Analyse pré-match (05) — Bologna vs Roma

- **Compétition** : Serie A italienne (`14e` journée). Contrôle d'éligibilité validé : `13` matchs joués par chaque équipe, dont `6` à domicile pour Bologna et `6` à l'extérieur pour Roma, au-dessus du minimum de `6` matchs et de `3` sur le terrain du jour.
- **Date et coup d'envoi** : vendredi `4 décembre 2026` à `19 h 45` UTC (`20 h 45` à Bologne).
- **Stade, météo et arbitre** :
  - *Enceinte et trajet* : Stadio Renato Dall'Ara, Bologne (`39 279` places, pelouse naturelle). Roma vient de la capitale ; le trajet du club n'est pas dans nos données pour ce match (`null`).
  - *Météo horaire* : `4.1 °C` à `19 h 45` UTC, `0` millimètre de pluie, vent de `5.2` kilomètres par heure, rafales à `10.4` (fiche des faits du match). Soirée fraîche et calme.
  - *Arbitre* : `Matteo Marcenaro` (`21` matchs) : `4.19` cartons jaunes par match (moyenne `3.64`), `1` rouge, `3` penalties, `24.62` fautes sifflées par match (moyenne `24.66`). Arbitre plutôt strict sur les cartons.
- **État des groupes et compositions (`statut avant H-1`)** : composition officielle : `null`.
  - **Bologna (`Raffaele Palladino`, `9e` avec `19` points, `3-4-3` au dernier match)** : **cinq blessés** selon FotMob : `Ukko Happonen`, `Oussama El Azzouzi`, `Juan Miranda`, `Emil Holm` et `Jay Enem`. La presse annonce le retour de `Miranda` à l'entraînement (`30/11`), sans match.
  - **Roma (`Gian Piero Gasperini`, `2e` avec `33` points, `3-4-2-1` au dernier match)** : **trois blessés** : `Pierluigi Gollini`, `Devyne Rensch` et `Lorenzo Pellegrini`.
  - **Presse** : articles sur une grève locale le `4/12` et sur la Coupe Davis à Bologne, sans lien avec le match.
- **Planches visuelles et fiches obligatoires inspectées avant rédaction** :
  - Statistiques et faits : [`Faits et tendances`](planches/05_bologna_vs_roma_01_faits_et_tendances.png) · [`Statistiques Bologna (domicile)`](planches/05_bologna_vs_roma_02_stats_domicile.png) · [`Statistiques Roma (extérieur)`](planches/05_bologna_vs_roma_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Bologna`](planches/05_bologna_vs_roma_04_pression_domicile.png) · [`Pression Roma`](planches/05_bologna_vs_roma_05_pression_exterieur.png)
  - Boussole et indice : [`Boussole des scores`](planches/05_bologna_vs_roma_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/05_bologna_vs_roma_07_indice_niveau.png)
  - Réseaux de passes : moyenne sur `6` matchs [`Bologna`](planches/passing_networks/bologna/moyenne_6_matchs.png) · [`Roma`](planches/passing_networks/roma/moyenne_6_matchs.png)
    - *Bologna, `5` derniers matchs* : [`M-1`](planches/passing_networks/bologna/M-1_5749769.png) · `M-2` à `M-5` dans le même dossier
    - *Roma, `5` derniers matchs* : [`M-1`](planches/passing_networks/roma/M-1_5749760.png) · `M-2` à `M-5` dans le même dossier
  - Joueurs à surveiller (`5` visuels) : [`Top notes`](players_to_watch/05_bologna_vs_roma/1_top_rated.png) · [`Dynamique`](players_to_watch/05_bologna_vs_roma/2_trending.png) · [`Surperformance`](players_to_watch/05_bologna_vs_roma/3_overperformers.png) · [`Sous-performance`](players_to_watch/05_bologna_vs_roma/4_underperformers.png) · [`Créateurs`](players_to_watch/05_bologna_vs_roma/5_chance_creators.png)
    - *Fiches texte des visuels* : [`1`](players_to_watch/05_bologna_vs_roma/fiche_1_top_rated.md) · [`2`](players_to_watch/05_bologna_vs_roma/fiche_2_trending.md) · [`3`](players_to_watch/05_bologna_vs_roma/fiche_3_overperformers.md) · [`4`](players_to_watch/05_bologna_vs_roma/fiche_4_underperformers.md) · [`5`](players_to_watch/05_bologna_vs_roma/fiche_5_chance_creators.md)
  - Dossier tactique : [`Dossier tactique (5 onglets)`](data_prematch/bundles/05_bologna_vs_roma.md) · Dossier chiffré : [`dossier`](data_prematch/dossiers/05_bologna_vs_roma.md) · Presse : [`articles résumés`](data_prematch/local_press/05_bologna_vs_roma.md)
- **Garantie Double-Aveugle** : analyse sportive pure (`0` cote, `0` référence au marché, `0` conseil de pari).

---

## 0. Lecture d'entraîneur

- **Calendrier** : Bologna a gagné `2 - 1` à Parma le `07/11`, puis `1 - 1` contre Udinese (`22/11`) et `0 - 0` à Venezia (`27/11`) ; Roma a battu Monza `4 - 0` le `29/11` (`7` jours de repos). Roma joue la Ligue des champions contre le Sporting le `08/12`. Pour les collecter : `football_match_stats_scraper.py --mode team --team "Bologna" --all-competitions --last-n 8 --before 2026-12-04T19:45:00Z`, puis la même commande avec `--team "Roma"`.
- **Ce que chacun gagne ou risque** : Roma (`2e`, `33` points) est à `2` points du leader Lazio ; il doit gagner pour rester dans la course. Bologna (`9e`, `19` points) est dans le ventre du classement.
- **Bologna (`Palladino`)** : `3-4-3` dans la plupart des matchs récents. Ses remplaçants ont marqué `2` buts à domicile, contre `2` pour les remplaçants adverses (`59e` au premier passage) ; aucune conclusion ferme sur le banc sans plus de matchs.
  - *Sûr, sauf blessure inconnue* : `Łukasz Skorupski` (gardien), `Matteo Darmian` et `Nicolò Casale` (défenseurs), `Arthur Theate` (défenseur, `53e` à Parma), `Nadir Zortea` (but à Udinese), `Lewis Ferguson` et `Tommaso Pobega` (milieux), `Riccardo Orsolini` (`72e` à Parma, penalty), `Jens Odgaard` (`14` occasions créées). *Probable* : `Rahim Alhassane`, `Nicolò Cambiaghi`.
  - *Inconnu* : `Miranda` et `Holm` indisponibles : la défense latérale gauche est à reconstruire.
- **Roma (`Gasperini`)** : `3-4-2-1` sur la quasi-totalité de ses matchs. Il change tard sur plusieurs matchs (vers la `73e` à Parma) ; le détail de ses remplacements n'est pas exploitable ici.
  - *Sûr, sauf blessure inconnue* : `Mile Svilar` (gardien), `Gianluca Mancini` et `Evan N'Dicka` (défenseurs), `Mario Hermoso` (défenseur, but contre Sassuolo), `Bryan Cristante` et `Manu Koné` (milieux), `Paulo Dybala` (meneur), `Donyell Malen` (buteur sur le dernier mois). *Probable* : `Rodrigo Mora` (buteur contre Udinese et Sassuolo), `Matías Soulé` (buteur contre Monza), `Wesley`, `Emanuele Lulli`.
  - *Inconnu* : `Pellegrini` blessé ; son remplaçant au milieu n'est pas identifié dans nos données.
- **Prédiction simple de comparaison** : pour Bologna, le onze du `27/11` moins `Miranda` et `Holm` ; pour Roma, le onze du `29/11` moins `Pellegrini`.

---

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Signal fort : Roma marque avant la pause, Bologna encaisse peu avant la pause`
- **Preuve factuelle** :
  - **Bologna à domicile (`6` matchs)** : `1` victoire, `3` nuls, `2` défaites, `7` buts pour `9` contre ; cage inviolée `0` fois. **Première mi-temps** : `2` victoires, `3` nuls, `1` défaite, `4 : 3`, `0 - 0` à la pause dans `1` match. **Deuxième mi-temps** : `3 : 6`.
  - **Roma à l'extérieur (`6` matchs)** : `4` victoires, `2` nuls, `0` défaite, `19` buts pour `6` contre ; cage inviolée dans `3` déplacements. **Première mi-temps** : `4` victoires, `1` nul, `1` défaite, `9 : 1` ; **il a marqué avant la pause dans `4` déplacements sur `6`**. **Deuxième mi-temps** : `10 : 5`.
  - **Saison (`13` matchs chacun)** : Bologna `5-4-4`, `17 : 15`, `6 : 5` avant la pause ; Roma `10-3-0`, `40 : 11`, **`19 : 2` avant la pause**.

### Ligne 2 — Forme récente (`6` derniers matchs)
- **État du signal** : `Signal en faveur de Roma`
- **Preuve factuelle** :
  - *Bologna* : `4` victoires, `2` nuls, `0` défaite (`2.33` points par match) : Cagliari `2 - 0`, Milan `4 - 2`, Monza `2 - 1`, Parma `2 - 1`, Udinese `1 - 1`, Venezia `0 - 0`.
  - *Roma* : `5` victoires, `1` nul, `0` défaite (`2.67` points par match) : Napoli `3 - 3`, Cagliari `4 - 2`, Udinese `5 - 2`, Sassuolo `3 - 0`, Parma `5 - 1`, Monza `4 - 0`.

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : uniquement la Serie A `2026/27`. La Ligue des champions de Roma (`Man United 3 - 2`, `PSG 2 - 2`) et les coupes ne sont pas comptées.

### Ligne 4 — Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal en faveur de Roma`
- **Preuve factuelle** :
  - *Série domicile de Bologna (`6` matchs)* : Lazio (`1er`, `0 - 1`), Sassuolo (`18e`, `2 - 2`), Torino (`13e`, `1 - 1`), Inter (`3e`, `1 - 3`), Monza (`14e`, `2 - 1`), Udinese (`17e`, `1 - 1`). Bologna n'a pas gagné contre les deux équipes du haut du tableau reçues (Lazio, Inter) et y a perdu `1` fois sur `2`. Match de référence : **Inter (`3e`, `1 - 3`)**, l'adversaire de rang le plus proche de Roma (`2e`).
  - *Série extérieure de Roma (`6` matchs)* : Lecce (`15e`, `4 - 0`), Torino (`13e`, `2 - 0`), Como (`5e`, `0 - 0`), Napoli (`8e`, `3 - 3`), Udinese (`17e`, `5 - 2`), Parma (`19e`, `5 - 1`). Match de référence : **Napoli (`8e`, `3 - 3`)**, l'adversaire de rang le plus proche de Bologna (`9e`).
  - *Confrontation de la saison* : aucune.

### Ligne 5 — Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Signal en faveur de Roma`
- **Preuve factuelle** :
  - *Bologna* : la victoire `4 - 2` à Milan est au-dessus du jeu (`1.37` contre `1.55` buts attendus pour Milan avant la pause) ; le `2 - 1` contre Monza est appuyé par deux penalties (`6e` pour Monza, `59e` pour Bologna). `Odgaard` marque en dessous de ses occasions (`−1.7`).
  - *Roma* : le `4 - 0` contre Monza est au-dessus des buts attendus (`2.03` contre `0.60` sur la deuxième mi-temps). `Malen` (`+2.7`) et `Mora` (`+2.8`) marquent au-dessus de leurs occasions. Le `0 - 0` à Como est pauvre (`0.96` contre `0.32` buts attendus).

### Ligne 6 — Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Signal en faveur de Roma`
- **Preuve factuelle** : `Bologna` a cinq blessés dont deux défenseurs latéraux (`Miranda`, `Holm`), `Roma` trois dont `Pellegrini`. Onze officiel inconnu des deux côtés.

### Ligne 7 — Production de corners
- **État du signal** : `Signal neutre`
- **Preuve factuelle** : Bologna obtient `5.3` corners par match à domicile et en concède `4.5` ; Roma en obtient `6.2` à l'extérieur et en concède `3.3`. Boussole corners : `4.89 - 5.51` (total `10.40`). Roma marque sur corner (`4` buts sur `42` tirs) ; Bologna en concède `2` sur `35` tirs de ce type.

---

## 2. Pistes à l'essai appliquées

- **Piste 1 — Défense recomposée** : Bologna joue sans `Miranda` (latéral gauche) et sans `Holm` ; la défense gauche est à reconstruire.
- **Piste 3 — Absence d'un joueur irremplaçable** : `Pellegrini` (Roma) est absent ; son rôle dans le jeu n'est pas mesuré dans nos données.
- **Piste 4 — Scores trompeurs** : le `4 - 2` de Bologna à Milan est au-dessus du jeu ; le `4 - 0` de Roma contre Monza est appuyé par les buts attendus.
- **Piste 5 — Enchaînement de matchs** : Roma joue la Ligue des champions le `08/12` (`4` jours après) ; Bologna a `5` jours de repos. Léger avantage à Bologna sur la fraîcheur.
- **Piste 8 — Météo et arbitre** : `4.1 °C`, sans vent ni pluie. `Marcenaro` siffle beaucoup de cartons (`4.19` par match) : match un peu haché. Pas d'effet net sur les buts.
- **Piste 11, 12 et 21b — Finition** : `Malen` (`+2.7`) et `Mora` (`+2.8`) au-dessus de leurs occasions ; `Odgaard` (`−1.7`) et `Castro` (`−1.1`) en dessous.
- **Piste 13 — Mécanismes par mi-temps** : Roma marque surtout entre la `16e` et la `45e` (`14` buts sur `19` de première mi-temps sur `13` matchs) ; Bologna encaisse avant la pause dans `4` matchs sur `13` seulement.
- **Piste 15 — Corners** : Roma marque sur corner (`4` buts sur `42` tirs) ; Bologna en concède `2` sur `35`.
- **Piste 19 — Mentalité selon le score** : Roma, quand il mène à la pause (`9` matchs), gagne `7` fois, ne fait aucun nul et perd `2` fois (`14 : 6`). Quand Roma est à `0 - 0` à la pause (`3` matchs), il gagne `2` fois et fait `1` nul (`4 : 1`). Bologna, quand il mène à la pause (`3` matchs), fait `1` nul et perd `2` fois (`1 : 3`).
- **Piste 22 — Associations stables** : association peu mesurée dans nos données ; à vérifier dans le réseau de passes des planches.
- **Piste 25 et Piste 35 — Profil des entraîneurs** : `Gasperini` garde son `3-4-2-1` ; `Palladino` alterne `3-4-3` et `3-4-1-2`. Voir la section `0`.
- **Piste 29 — Régime de 1re mi-temps** :
  - *Roma « forte tendance d'entame franche »* : but avant la pause dans `4` déplacements sur `6` (`9 : 1` en première mi-temps à l'extérieur).
  - *Bologna « équilibré »* : `0 - 0` à la pause dans `1` match sur `6` à domicile ; il encaisse peu avant la pause sur la saison (`5` buts en `13` matchs).
- **Piste 34 — Corners (observation)** : total `10.40`.
- **Pistes non déclenchées** : `2` (aucune confrontation récente), `6` (enjeu sportif normal), `7` (aucun nouvel entraîneur), `9` et `10` (pas un match européen pour Bologna ; la Ligue des champions de Roma le `08/12` est hors fenêtre), `14` (presse sans information de jeu ; la grève locale n'a pas d'effet mesurable), `16` (pas de `5-4-1` attendu), `17` (pas de défaite brutale récente), `18` (aucun verrouillage `1`-contre-`1` net), `20` et `21a` (aucune charge ni menace de suspension connue), `23` (pas de domination stérile attendue), `24` (un `0 - 0` final est possible, mais Roma a gardé sa cage inviolée `3` fois sur `6` à l'extérieur, donc un mécanisme est à lire à part), `26` à `28` (pas une coupe), `30`, `31` et `33` (rien de précis dans les données).

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Bologna (`4` victoires, `2` nuls, `0` défaite)
1. **`M-1` (`27/11`, Ext. à Venezia, nul `0 - 0`, `0 - 0` MT)** : match fermé, `0` but des deux côtés.
2. **`M-2` (`22/11`, Dom. vs Udinese, nul `1 - 1`, `1 - 0` MT)** : but de `Zortea` (`43e`), égalisation d'`Zaniolo` (`67e`).
3. **`M-3` (`07/11`, Ext. à Parma, victoire `2 - 1`, `0 - 0` MT)** : but de `Theate` (`53e`), penalty d'`Orsolini` (`72e`) ; Parma, à `10` contre `11` après l'expulsion de `Ndiaye` (`9e`), marque sur penalty (`81e`).
4. **`M-4` (`31/10`, Dom. vs Monza, victoire `2 - 1`, `1 - 1` MT)** : penalty de Monza par `Varela` (`6e`), but de `Pobega` (`33e`), penalty de `Bernardeschi` (`59e`) ; Monza rate un penalty (`81e`).
5. **`M-5` (`28/10`, Ext. à Milan, victoire `4 - 2`, `1 - 2` MT)** : but de `Mbangula` (`8e`), buts de Milan par `Cissè` (`14e`, `27e`) ; but contre son camp de `Bartesaghi` (`60e`), puis `Mbangula` (`62e`).

#### Roma (`5` victoires, `1` nul, `0` défaite)
1. **`M-1` (`21/11`, Ext. à Parma, victoire `5 - 1`, `1 - 0` MT)** : `Malen` (`39e`), `Malen` (`68e`), `Mora` (`71e`), `Malen` (`77e`), but de Parma par `Elphege` (`54e`).
2. **`M-2` (`29/11`, Dom. vs Monza, victoire `4 - 0`, `3 - 0` MT)** : `Malen` (`12e`), `Soulé` (`24e`, `36e`), `Castro` (`90+1`).
3. **`M-3` (`07/11`, Dom. vs Sassuolo, victoire `3 - 0`, `2 - 0` MT)** : `Hermoso` (`27e`), but contre son camp de `Walukiewicz` (`30e`), `Mora` (`58e`).
4. **`M-4` (`31/10`, Ext. à Udinese, victoire `5 - 2`, `4 - 0` MT)** : `Cristante` (`10e`), `Mora` (`31e`), `Malen` (`33e`), `N'Dicka` (`37e`).
5. **`M-5` (`24/10`, Ext. à Napoli, nul `3 - 3`, `0 - 1` MT)** : Napoli mène `0 - 1` à la pause (`28e`, `Anguissa`), puis `McTominay` (`48e`) ; `Soulé` (`69e`) et `Balerdi` (`74e`) égalisent.

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui | Dynamiques qui S'ARRÊTENT aujourd'hui |
|---|---|
| **Roma marque avant la pause** (`4` déplacements sur `6` avec un but avant la pause). | **La série de Roma sans défaite** (`10` victoires sur `13`) : une équipe qui joue la Ligue des champions peut lever le pied. |
| **Bologna encaisse peu avant la pause** (`5` buts en `13` matchs). | **Les deux nuls à domicile de Bologna** (`Sassuolo`, `Torino`) : le domicile ne protège pas. |
| **Malen et Mora sont au-dessus de leurs occasions**. | |

### C. Analyse Tactique (`Systèmes, duels 1-contre-1 et partage des buts par phase de jeu`)
1. **Confrontation des structures (`3-4-3` vs `3-4-2-1`)** : Roma a la meilleure attaque (`40` buts), Bologna marque `17` buts ; Roma construit par `Cristante` et `Koné`, Bologna par `Zortea` et `Odgaard`.
2. **Duels `1`-contre-`1` sur les ailes** : `Malen` et `Soulé` (côté droit ou gauche de Roma) affrontent les pistons de Bologna (`Darmian`, `Ferguson`) ; les postes précis sont à confirmer dans le dossier tactique.
3. **Partage exact des buts par phase de jeu (`13` matchs)** :
   - *Bologna* : en attaque, `9` buts dans le jeu courant, `3` sur corner, `3` sur penalty, `1` en contre ; en défense, `10` dans le jeu courant, `2` sur touche, `2` sur penalty, `1` en contre, `1` but contre son propre camp.
   - *Roma* : en attaque, `31` buts dans le jeu courant, `4` sur corner, `3` en contre, `1` sur coup de pied arrêté ; en défense, `5` dans le jeu courant, `2` sur corner, `2` en contre, `1` sur coup de pied arrêté, `1` sur penalty, `1` but contre son propre camp.

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et Double notation (`/ 10`)

1. **Verrou `1` — Plancher et plafond de buts** :
   - **Roma (`1` but, plancher `1`)** : il a marqué dans `12` matchs sur `13` ; Bologna a encaissé dans `11` matchs sur `13`.
   - **Bologna (`0` but, plancher `0`)** : il a marqué dans `11` matchs sur `13` ; Roma a gardé sa cage inviolée dans `7` matchs sur `13`.
   - *Pourquoi ce nombre de buts et pas un de plus ou de moins* : pourquoi `2` pour Roma ? Il l'a fait dans `4` de ses `6` déplacements (`3 - 3`, `4 - 2`… `2 - 1` à Atalanta à domicile), et Bologna encaisse `2` buts ou plus dans `7` matchs sur `13`. Pourquoi pas `3` ? Roma en a marqué `3` ou plus dans `6` matchs sur `13`, mais Bologna encaisse rarement `3` ou plus à domicile. Pourquoi pas `1` ? Roma marque presque toujours. Pour Bologna, pourquoi `1` ? Il marque dans `6` matchs sur `13` à domicile et Roma concède peu. Pourquoi pas `0` ? Bologna a marqué dans `11` matchs sur `13`.
   - *Occasions et buts* : Roma crée `4.6` grosses occasions par match à l'extérieur et en concède `2.5` ; Bologna crée `3.2` à domicile et en concède `2.8`. Le volume de Roma est réel ; ses buts reposent sur `Malen` et `Soulé`, au-dessus de leurs occasions (`+2.7`, `+1.0` selon les fiches).
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin** : `1 - 0` à la pause puis `2 - 1` au final, soit une deuxième mi-temps `1 - 1`. Cela colle : Roma marque surtout avant la pause, et Bologna marque après la pause (`6` buts en deuxième mi-temps à domicile). La boussole ajustée met `V2 / V2` (`37 %`) en tête des combinaisons `MT / Fin`, ce qui suit l'hypothèse « Roma devant à la fin ».
3. **Confrontation avec la boussole (`2` passes)** :
   - *Passe `1` (neutre)* : `0.53 - 0.96` à la pause (`20 / 36 / 44`, `0 - 0` `24 %`), `1.30 - 2.19` au final (`23 / 20 / 57`, les deux marquent `62 %`, `3+` buts `66 %`).
   - *Passe `2` (ajustée)* : `0.62 - 1.03` à la pause (`23 / 31 / 45`, `0 - 0` `18 %`), `1.32 - 2.26` au final (`21 / 21 / 58`, les deux marquent `65 %`, `3+` buts `68 %`). Scores cités : `0 - 1`, `1 - 2`, `1 - 1`, `0 - 2`, `1 - 3`.
   - *Indice d'écart de niveau* : `−1.54` pour Bologna, donc un net avantage à Roma (`1.15 - 2.27` buts attendus, force terrain `−2.50`, écart de forme `−1.67`). Source : site de pronostics `vitibet` ; ses pourcentages de victoire ne sont pas repris ici, c'est une source externe de pronostics.
   - *Lecture critique* : les deux passes et l'indice convergent. La question est de savoir si Bologna, à domicile, égalise ; les faits disent qu'il marque après la pause. Je suis la boussole sur le score et les faits sur la mi-temps.
   - *Visuels liés* : [`Boussole des scores`](planches/05_bologna_vs_roma_06_boussole_scores.png) · [`Indice d'écart de niveau`](planches/05_bologna_vs_roma_07_indice_niveau.png)
4. **Double notation (`/ 10`)** :
   - **Note A — `Lisibilité du score et de l'issue` : `3.5 / 10`** (`1 - 2`, `1 - 1`, `0 - 2` et `0 - 1` sont presque à égalité).
   - **Note B — `Fiabilité de la prédiction causale (Roma marque avant la pause)` : `7.5 / 10` — palier `Lisible sous réserve`** :
     1. *Cohérence Terrain du jour + `5` derniers matchs* : **`2.0 / 2`** (Roma marque avant la pause dans `4` déplacements sur `6` et `9` matchs sur `13` ; Bologna encaisse avant la pause dans `4` matchs sur `13` seulement).
     2. *Effectifs et fraîcheur* : **`1.0 / 2`** (`Bologna` a cinq blessés dont deux défenseurs latéraux ; `Roma` a `Pellegrini` absent, mais un groupe plus complet ; Roma joue la Ligue des champions le `08/12`).
     3. *Alignement Tactique & Conditions* : **`1.5 / 2`** (`Roma` a la meilleure attaque de la Serie A ; Bologna cède des occasions en défense avec ses pistons absents ; `4.1 °C`, sans vent).
     4. *Sécurité Gardiens & Finition* : **`1.5 / 2`** (`Svilar` en forme ; `Malen` et `Mora` au-dessus de leurs occasions, réussite qui peut baisser).
     5. *Couverture des variantes & vitesse de validation* : **`1.5 / 2`** (`1 - 0`, `2 - 0`, `1 - 1` et `0 - 1` à la pause passent ; un `0 - 0` à la pause casse la prédiction ; on sait tout à la `45e`).
   - **Condition `H-1`** : vérifier que `Dybala` et `Malen` sont titulaires côté Roma, et que la défense gauche de Bologna est en place. Si `Malen` manque, la note descend à `6.5`.

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
Roma prend le jeu à son compte dès le coup d'envoi ; Bologna, avec ses blessés en défense, tient d'abord sans trop reculer. Roma marque avant la pause, `0 - 1` ou `1 - 0`, sur une action de `Malen` ou un corner. Après la pause, Bologna égalise, puis Roma reprend l'avantage sur une seconde accélération. Issue la plus probable : `1 - 2`, avec `0 - 1` et `1 - 1` très proches.

### 2. Conclusion logique
Le fait le plus solide est la première mi-temps de Roma : `19 : 2` avant la pause sur `13` matchs, et une défense qui n'encaisse presque pas avant la pause. Face à un Bologna privé de deux défenseurs latéraux et qui encaisse peu avant la pause, ce profil est clair. Je préfère donc « Roma marque avant la pause » à une prédiction sur l'issue. Les `5` visuels vont dans ce sens : `Malen`, `Soulé` et `Mora` sont les mieux notés ([`Top notes`](players_to_watch/05_bologna_vs_roma/1_top_rated.png)) ; `Malen`, `Mora` et `Soulé` sont les plus en forme ([`Dynamique`](players_to_watch/05_bologna_vs_roma/2_trending.png)) ; `Mora`, `Malen` et `Mbangula` marquent au-dessus de leurs occasions ([`Surperformance`](players_to_watch/05_bologna_vs_roma/3_overperformers.png)) ; `Odgaard`, `Castro` et `Bernardeschi` en dessous ([`Sous-performance`](players_to_watch/05_bologna_vs_roma/4_underperformers.png)) ; `Soulé`, `Mora` et `Cambiaghi` créent le plus ([`Créateurs`](players_to_watch/05_bologna_vs_roma/5_chance_creators.png)). Leçon de l'index des erreurs (Cause n°12) : une série de première mi-temps ne se fond pas dans la moyenne de deuxième mi-temps ; ici, Roma est fort avant la pause et vulnérable après sa première heure de contrôle.

### 3. Points de fragilité et angles morts
- **Penalties** : Bologna a obtenu deux penalties contre Monza ; un penalty concédé par Roma changerait le match.
- **Bologna égalise après la pause** (`6` buts marqués en deuxième mi-temps à domicile) : la marge de Roma est fragile en deuxième mi-temps.
- **Grève locale du `4/12`** à Bologne : pas d'effet mesurable sur le jeu, mais peut perturber l'arrivée au stade.
- **Onzes officiels inconnus**, arbitre `Marcenaro` sévère sur les cartons.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués dans ces conditions, Roma marque avant la pause environ `7` fois ; au final, Roma gagne environ `6` fois, `2` nuls et Bologna `2` fois.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : `0 - 1` à la pause, puis `1 - 2` au final.
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Victoire Roma (0 - 1)`
   - **Score et issue finale** : `Victoire Roma (1 - 2)` *(variantes `1 - 1`, `0 - 2`)*
   - **`MT / Fin`** : `2 / 2`
   - **`1re MT / 2e MT` séparées** : `2 / 2`
   - **Lisibilité du rythme inter-mi-temps** : `Moyenne (sensible à un but tardif de 1re MT)`
   - **Rythme corners (observation pure)** : total autour de `10.40` ; `MT / Fin` corners : `V2 / V2` (36 %), `V1 / V1` (24 %) ; `1re MT / 2e MT` corners : `V2 / V2` (22 %), `V2 / V1` (20 %)
3. **Prédiction causale la plus probable** : **Condition et cause** : Roma marque avant la pause dans `9` matchs sur `13` (`19 : 2` en première mi-temps), face à un Bologna qui encaisse peu avant la pause mais privé de deux défenseurs latéraux → **Conséquence** : **`Roma marque avant la pause`**.
4. **Double notation (`/ 10`)** :
   - **Note A (`Lisibilité du score et de l'issue`)** : **`3.5 / 10`**
   - **Note B (`Fiabilité de la prédiction causale`)** : **`7.5 / 10` — `Lisible sous réserve`** (`2.0 + 1.0 + 1.5 + 1.5 + 1.5`)

`[Claude Haiku 5.5 — Claude Code]`
