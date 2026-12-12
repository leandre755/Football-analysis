# Analyse pré-match (03) - Ararat-Armenia vs NEC Nijmegen

- **Compétition** : Ligue Europa UEFA, phase de ligue (mini-championnat à points) - contrôle d'éligibilité : **Ararat-Armenia `0` match joué dans la compétition (`0` à domicile)** ; **NEC Nijmegen `5` matchs dont `2` à l'extérieur** - sous les seuils de `6` matchs au total et `3` sur le terrain du jour des deux côtés. **Échantillon court assumé sur décision du mainteneur (`10/12/2026`) : lecture fragile** ; ici, le receveur n'a littéralement aucun match exploitable. Source UEFA éligible au registre `09` (section `1.C`).
- **Date et coup d'envoi** : jeudi `10 décembre 2026` à `17 h 45` UTC (heure locale non fournie - le stade est absent du pack).
- **Rang des équipes (compétition UEFA)** : `Ararat-Armenia : null` (aucun rang fourni) ; `NEC Nijmegen : 8e` sur `36` de la phase de ligue avec `10` points (rang lu dans le fichier source, pas un rang domestique).
- **Stade, trajet, météo et arbitre** :
  - *Enceinte et trajet* : **`null`** - le pack ne fournit ni stade, ni ville, ni capacité, ni distance de déplacement. Je n'invente rien.
  - *Météo horaire* (`17 h 00` UTC) : **`-6.2 °C`**, `0.0` mm de précipitations, vent `11.5` km/h avec rafales `19.1` km/h - froid sec, vent faible, aucun signal perturbateur établi, mais un risque de pelouse gelée que le pack ne permet pas de vérifier.
  - *Arbitre* : **`null`** - aucun arbitre fourni, aucune fiche acteur (`acteurs/arbitres/` : `0` résultat pour ce match).
- **État des groupes et compositions (`statut avant H-1`)** : `composition officielle : null / statut avant H-1` - aucun onze officiel, aucune liste de convoqués, aucun entraîneur ni aucune indisponibilité ne figurent dans le pack (`Lineup/Coach/Unavail: {}`). Le pack ne donne rien non plus pour NEC Nijmegen (`lineup_fotmob` vide dans le résumé du match).
  - **Conditions `H-1` à revérifier** : `1` la composition réelle d'Ararat-Armenia et son gardien ; `2` la composition de NEC (qui débute : `Crettaz`, `Nejašmić`, `Bischoff`, `Linssen`, `Tadić`) ; `3` l'arbitre réel ; `4` le stade et l'état de la pelouse par `-6.2 °C` ; `5` les résultats des deux équipes entre-temps, s'ils existent.
- **Données réellement disponibles pour ce match (et ce qui manque)** :
  - *Ararat-Armenia* : `0` match, `0` but, `0` tir, `0` onze, `0` fiche joueur du club. Les fichiers étiquetés « Armenia » du lot (réseaux de passes, joueurs à surveiller, repos, boussole) proviennent en réalité de la **sélection nationale arménienne** (UEFA Nations League C, matchs `Lettonie 0 - 0 Arménie` et `Arménie 1 - 1 Chypre`) : c'est un **écart de périmètre**, homonyme du club. Ils sont donc écartés de l'analyse - je ne les utilise pas pour décrire le club.
  - *NEC Nijmegen* : `5` matchs de Ligue Europa (les `5` onglets du pack tactique `22` métriques, les réseaux de passes `M-1`/`M-2`, la boussole et la presse).
- **Contrôle des sources contaminées par l'homonyme « Armenia »** (toutes écartées pour le club receveur) :
  - `facts_03...txt` : `## HOME Armenia (0 matches)` - aucune donnée du club, rang `None`.
  - `summary_03....json` : `home_records` vide (`0`), `lineup_fotmob` vide.
  - `boussoles_03....md` : les espérances de but du receveur (`1.14` puis `1.83`) reposent sur un prior, pas sur un match observé du club.
  - `passing_networks/armenia/` : matchs `Lettonie 0 - 0 Arménie` et `Arménie 1 - 1 Chypre`, en UEFA Nations League C - sélection nationale.
  - `players_to_watch/03_.../` : `Eduard Spertsyan`, `Nair Tiknizyan`, `Artur Serobyan`, `Ugochukwu Iwu`... - joueurs de la sélection nationale.
  - `phases_and_rest` : repos de `603.8` h calculé sur le dernier match de la sélection (`15/11`), et valeurs de buts à zéro.
  - **Conséquence** : tout ce qui concerne le receveur est `null` ou hors périmètre ; je n'en tire aucun chiffre pour le club.
- **Planches visuelles disponibles pour ce match** :
  - [`Faits et tendances`](UEL_Lot1/planches/03_ararat_armenia_vs_nec_nijmegen_01_faits_et_tendances.png) · [`Statistiques domicile`](UEL_Lot1/planches/03_ararat_armenia_vs_nec_nijmegen_02_stats_domicile.png) · [`Statistiques extérieur`](UEL_Lot1/planches/03_ararat_armenia_vs_nec_nijmegen_03_stats_exterieur.png) · [`Pression NEC (extérieur)`](UEL_Lot1/planches/03_ararat_armenia_vs_nec_nijmegen_05_pression_exterieur.png)
  - **Manquante dans le lot** : planche `04` pression domicile (aucune donnée du receveur). Les planches [`06` boussole des scores](UEL_Lot1/planches/03_ararat_armenia_vs_nec_nijmegen_06_boussole_scores.png) et [`07` indice d'écart de niveau](UEL_Lot1/planches/03_ararat_armenia_vs_nec_nijmegen_07_indice_niveau.png) sont bien générées dans `planches/` et liées ici.
- **Pack tactique `22` métriques (`5` onglets)** : [`Matchs_Equipe, Joueurs_Par_Match, Gardiens_Par_Match, Couloirs_Match, Impact_Absences`](UEL_Lot1/data_prematch/bundles/03_ararat_armenia_vs_nec_nijmegen.md) - seul NEC Nijmegen y apparaît ; pas de dossier `fiches_pack/` dans ce lot.
- **Joueurs à surveiller (`5` visuels)** : [`Top rated`](UEL_Lot1/players_to_watch/03_ararat_armenia_vs_nec_nijmegen/fiche_1_top_rated.md) · [`Trending`](UEL_Lot1/players_to_watch/03_ararat_armenia_vs_nec_nijmegen/fiche_2_trending.md) · [`Overperformers`](UEL_Lot1/players_to_watch/03_ararat_armenia_vs_nec_nijmegen/fiche_3_overperformers.md) · [`Underperformers`](UEL_Lot1/players_to_watch/03_ararat_armenia_vs_nec_nijmegen/fiche_4_underperformers.md) · [`Chance creators`](UEL_Lot1/players_to_watch/03_ararat_armenia_vs_nec_nijmegen/fiche_5_chance_creators.md) - **attention : la moitié « Armenia » de ces fiches liste les joueurs de la sélection nationale** (`Eduard Spertsyan`, `Nair Tiknizyan`, `Artur Serobyan`...), pas ceux du club ; seule la moitié NEC est exploitable.
- **Réseaux de passes** : [`Armenia (moyenne)`](UEL_Lot1/planches/passing_networks/armenia/moyenne_6_matchs.md) · [`Armenia M-1`](UEL_Lot1/planches/passing_networks/armenia/M-1_5181932.md) · [`Armenia M-2`](UEL_Lot1/planches/passing_networks/armenia/M-2_5181929.md) - *sélection nationale, non le club* · [`NEC Nijmegen (moyenne)`](UEL_Lot1/planches/passing_networks/nec_nijmegen/moyenne_6_matchs.md) · [`NEC M-1`](UEL_Lot1/planches/passing_networks/nec_nijmegen/M-1_6112367.md) · [`NEC M-2`](UEL_Lot1/planches/passing_networks/nec_nijmegen/M-2_6112368.md)
- **Garantie Double-Aveugle** : analyse sportive pure, `0` cote, `0` référence au marché, `0` conseil de pari.
- **Note technique** : les planches PNG sont liées ci-dessus ; elles n'ont pas pu être exploitées en texte par ce modèle, et leur contenu chiffré est repris des fichiers texte du pack (`facts`, `bundle`, `boussole`, `summary`), jamais inventé.

---

## 0. Lecture d'entraîneur

- **Ararat-Armenia** : **aucune donnée**. Entraîneur `null`, groupe `null`, onze `null`, blessés `null`. Je ne peux pas prédire une composition, un système ni un plan de jeu : rien n'est sûr, tout est inconnu. Toute affirmation sur cette équipe (style, bloc, individualités) serait une invention pure, même si son nom évoque un autre championnat.
- **NEC Nijmegen** : entraîneur `null` dans le pack (la seule mention datée de la presse est un article d'août `28/08/2026` parlant de `Dick Schreuder` : trop ancienne pour être affirmée ce soir, à vérifier). Calendrier : match d'Eredivisie le `05/12`, `120.0` h de repos - correct. Ce que les données montrent : une équipe très portée sur le ballon (`403` passes réussies par match, `82.7 %`), qui démarre mal ses matchs (`8` buts encaissés en `1re` MT sur `5` matchs) mais les finit très fort (`8` marqués pour `2` encaissés en `2e` MT), avec `Clement Bischoff`, `Tjaronn Chery`, `Bryan Linssen` et `Dušan Tadić` en moteurs offensifs et `Darko Nejašmić` en base.
- **Plan attendu** : impossible à écrire côté receveur. Côté NEC, un match tourné vers l'avant, faible en première période, plus tranchant après le repos.
- **Ce que je sais, ce que j'ignore** : je sais les `5` matchs de NEC et leur détail ; j'ignore tout du club receveur - et l'analyse causale exige de connaître les deux équipes.

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 - Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Données insuffisantes - le receveur n'a aucun match, le visiteur n'a que 2 déplacements (seuil 3 non atteint).`
- **Preuve factuelle** :
  - **Ararat-Armenia à domicile** : `null` - `0` match dans le pack. Aucune distribution de buts, aucun bilan de pause, aucun taux de cage inviolée, aucun croisement marqués/encaissés par mi-temps possible.
  - **NEC Nijmegen à l'extérieur (`2` matchs, séries lues par principe même sous le seuil)** : `1` victoire, `1` défaite (`1.50` point par match), `4` buts marqués pour `7` encaissés, `0` cage inviolée sur `2`, les deux équipes marquant dans `1` match sur `2`. En `1re` mi-temps dehors : `2 : 5` ; en `2e` mi-temps : `2 : 2`. Distribution des buts marqués dehors : `0` (`1` fois), `4` (`1`) ; encaissés : `2` (`1`), `5` (`1`). Les deux adversaires sont `Juventus` (`2e` rang UEFA) et `Dinamo Zagreb` (`17e`) : c'est un calendrier très lourd, pas une preuve d'effondrement.
  - **Croisement sur le terrain du jour** : impossible - on ne peut pas mettre face à face les buts marqués chez lui du receveur et les buts encaissés dehors du visiteur puisque le premier terme est `null`.
  - **Porte ET du `0 - 0` à la pause** : NEC a été `0 - 0` à la pause `0` fois sur `2` déplacements (`3 - 0` à la Juventus en score domicile - extérieur, `2 - 2` à Dinamo) ; côté receveur, aucune donnée. La porte ET ne peut pas être vérifiée, mais un camp déjà refuse le `0 - 0`.

### Ligne 2 - Forme récente (`6` derniers matchs de la compétition)
- **État du signal** : `Signal NEC positif et lisible, receveur inconnu.`
- **Preuve factuelle** : NEC n'a que `5` matchs européens : `3` victoires, `1` nul, `1` défaite (`10` points, `2.00` par match), `11 : 10` (`0 - 5` à la Juventus, `1 - 1` contre Levski Sofia, `4 - 2` à Dinamo Zagreb, `3 - 1` contre Omonia Nicosie, `3 - 1` contre Rennes). La fenêtre de `6` matchs n'existe pas - je lis les `5` disponibles, avec `M-1` (Rennes) et `M-2` (Omonia) en priorité. Ararat-Armenia : `null`.

### Ligne 3 - Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée côté visiteur, impossible côté receveur.`
- **Preuve factuelle** : `100 %` des données NEC exploitées portent sur la Ligue Europa phase de ligue, sans aucun chiffre d'Eredivisie. Côté Ararat-Armenia, rien : les fichiers du lot étiquetés « Armenia » viennent de la sélection nationale (UEFA Nations League C) et sont rejetés comme une autre équipe - je ne comble pas le trou avec, et je n'emprunte pas non plus le championnat domestique arménien, absent du pack.

### Ligne 4 - Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal NEC nuancé par un calendrier relevé ; pondération impossible pour le receveur sans adversaire identifiable.`
- **Preuve factuelle** : les `5` adversaires de NEC ont tous un rang UEFA : Juventus (`2e`), Levski Sofia (`16e`), Dinamo Zagreb (`17e`), Omonia Nicosie (`26e`), Rennes (`22e`). Le bilan brut `11 : 10` est donc obtenu contre un calendrier plutôt fort, et le `0 - 5` de Turin est un résultat hors norme (`5` buts d'écart) à neutraliser avant toute moyenne ou découpage par mi-temps. Le match de référence devrait être l'adversaire le plus proche du niveau du jour - mais le niveau d'Ararat-Armenia est `null`, donc aucun match de référence ne peut être choisi. C'est une impasse méthodologique, pas une analyse.

### Ligne 5 - Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Alerte NEC - son bilan défensif repose sur un gardien en surplus ; receveur inconnu.`
- **Preuve factuelle** :
  - **NEC** : `Gonzalo Crettaz` affiche `+3.29` buts évités cumulés sur ses `4` matchs (`+0.12`, `+0.66`, `+0.75`, `+1.76`), avec `0` à `7.7 %` de centres captés et `2` à `5` sorties hors surface ; `Nikolas Polster` ajoute `+0.24` sur son match. NEC a encaissé `10` buts pour `11.82` attendus : sa défense n'est pas si solide, elle est sauvée par son gardien. En finition, `Bryan Linssen` (`+2.9` buts sur xG) et `Clement Bischoff` (`+1.6`) sur-performent, quand `Noé Lebreton` (`-1.5`) et `Dušan Tadić` (`-0.9`) sous-performent.
  - **Ararat-Armenia** : `null` - aucune fiche gardien, aucun buteur, aucune donnée de finition du club (les lignes « Armenia » du lot sont la sélection nationale, écartées).

### Ligne 6 - Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Données insuffisantes - aucune feuille, aucun convoqué, aucun indisponible, aucun entraîneur dans le pack.`
- **Preuve factuelle** : `composition officielle : null` des deux côtés. Pour Ararat-Armenia, on ne connaît ni le gardien, ni les buteurs, ni les créateurs, ni les absents : rien. Pour NEC, le pack permet de nommer les producteurs observés en Europe - `Clement Bischoff` (`7.8` de note, `4` buts plus passes, `+1.2`), `Tjaronn Chery` (`7.8`, `4` buts plus passes), `Bryan Linssen` (`7.7`, `5` buts plus passes, `+2.6`), `Darko Nejašmić` (`7.7`, sentinelle) et le gardien `Gonzalo Crettaz` (`7.9`) - sans savoir lesquels seront alignés ce soir faute de onze. Aucune fiche acteur n'existe pour ces joueurs (recherche par grep dans `acteurs/joueurs/` : `0` résultat), ni pour les deux clubs, ni pour un entraîneur.

### Ligne 7 - Production de corners
- **État du signal** : `Données insuffisantes - asymétrie NEC domicile/extérieur notable, aucun repère pour le receveur.`
- **Preuve factuelle** : NEC a obtenu `15` corners pour `13` concédés en `5` matchs (`3.0` contre `2.6` par match), mais cette moyenne cache une asymétrie forte : `12 - 8` sur ses `3` matchs à domicile contre `3 - 5` sur ses `2` déplacements. Ararat-Armenia : `null`. Aucun moteur de corners ne peut être écrit sans connaître le style du receveur.

## 2. Pistes à l'essai appliquées

- **Piste 1 - Défense recomposée** : non vérifiable - aucune composition, aucune absence documentée des deux côtés.
- **Piste 2 - Face-à-face** : `null` (aucun historique dans le pack) : sans effet prévu.
- **Piste 5 - Fatigue** : NEC `120.0` h de repos (Eredivisie le `05/12`) - correct. Ararat-Armenia : la valeur du pack (`603.8` h) est calculée sur le dernier match de la **sélection nationale** (`15/11`), pas du club : inutilisable. Aucune ventilation ligne par ligne possible.
- **Piste 6 - Enjeu réel** : activée côté NEC seulement - `8e` de la phase de ligue avec `10` points, il joue une place de qualification. Pour le receveur, l'enjeu est inconnu (rang `null`).
- **Piste 8 - Météo et arbitre** : `-6.2 °C`, vent faible, pelouse inconnue (stade absent) ; arbitre `null` : seul le froid est écrite, sans conclusion établissable sur le jeu.
- **Pistes 11 et 12 - Volume contre grosses occasions et efficacité** : activées pour NEC - `11` buts sur `9.48` attendus (`+1.5`), `16` grosses occasions créées contre `24` concédées : une attaque opportuniste derrière une défense qui concède beaucoup. Ararat-Armenia : `null`.
- **Piste 13 - Tendances temporaires par mi-temps** : activée pour NEC. Moteur : un bloc qui met du temps à entrer dans le match puis pousse quand l'adversaire baisse. `1re` MT : `3 : 8` sur les `5` matchs ; `2e` MT : `8 : 2`. Contre Omonia (`0 - 1` à la pause → `3 - 1`) et Rennes (`1 - 1` → `3 - 1`) la `2e` période a tout renversé. Ce moteur demande un adversaire qui lâche après le repos - inconnu ici.
- **Piste 14 - Facteur de changement (presse datée)** : la presse « Armenia » du lot est de la presse politique nationale (Pashinyan, budget, référendum UE) et ne parle pas du club ; la presse NEC disponible parle de l'Eredivisie (dont un article du `30/11` sur un arbitrage contesté à Twente - NEC 0-1), hors périmètre européen. **Aucune information de presse club exploitable pour ce match** : `Presse locale non disponible (null)` au sens de la piste.
- **Pistes 16, 17, 18, 19, 20, 21a** : sans effet prévu ou non vérifiables - pas de score probable à ce soir pour allumer un profil mental (Piste 19), pas de données individuelles de minutes (Piste 20), pas d'arbitre (21a), pas de document d'encaissement structurel en bloc bas (16), aucun objectif majeur perdu (17), pas de duels de couloir documentés du receveur (18).
- **Piste 21b - Finition tir par tir** : activée pour NEC (Linssen `+2.9`, Bischoff `+1.6`, Lebreton `-1.5`, Tadić `-0.9`) ; `null` pour le receveur.
- **Piste 22 - Équilibre du onze** : non vérifiable sans composition.
- **Piste 25 - Profil de l'entraîneur** : non renseignée pour les deux équipes (aucun entraîneur dans le pack).
- **Piste 29 - Régimes d'entame** : NEC = profil `fragile d'entame` (`0 - 1` à la pause dans `3` matchs sur `5`, `8` buts encaissés avant le repos). Pour le receveur, aucun régime mesurable.
- **Pistes 30 à 34** : Piste 30 : la base de NEC passe par `Nejašmić`, `Kaplan` et `Crettaz` (duos les plus fréquents du réseau) - vérifiable à `H-1` seulement. Piste 31 : `Crettaz` capte très peu de centres (`0` à `7.7 %`) et sort peu - incompatibilité potentielle avec un bloc haut. Pistes 32, 33 et 34 : non vérifiables côté receveur, et `Ligne 7` ne s'allume pas faute de données.
- **Pistes 23 et 24 - freins à la production de corners, mécanisme d'un `0 - 0`** : sans effet prévu - le receveur est totalement inconnu, donc aucune asymétrie de corners ne peut lui être attribuée (Piste 23) et le mécanisme d'un `0 - 0` ne peut pas être écrit sans connaître son bloc ni son gardien (Piste 24) ; la boussole du lot, portée par un prior, est rejetée.
- **Pistes 35 et 36** : Piste 35 traitée en section `0` (rien à prédire sans entraîneur ni onze) ; Piste 36 : NEC a gagné `2` de ses `5` matchs après avoir été mené (`0 - 1` contre Omonia) ou à égalité (`1 - 1` contre Rennes) à la pause - profil qui s'adapte quand il est mené, à confirmer.

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Ararat-Armenia
Aucun match dans le pack : `M-1` à `M-5` sont `null`. Je ne peux rien décrire ni enquêter sur rien.

#### NEC Nijmegen (`3` victoires, `1` nul, `1` défaite)
1. **`M-1` (`26/11`, Dom. contre Rennes `3 - 1`, mi-temps `1 - 1`)** : `3.27 : 2.55` attendu, `6 : 6` grosses occasions, `1 - 5` corners, gardien `+1.76`. `2` buts en `2e` MT (`2 - 0` sur la période) pour un match défensivement exposé mais gagné. Premier changement tactique à la `62e`.
2. **`M-2` (`05/11`, Dom. contre Omonia Nicosie `3 - 1`, mi-temps `0 - 1`)** : `1.97 : 1.11` attendu, `2 : 2` grosses occasions, `5 - 2` corners. Mené à la pause puis `3 - 0` en seconde période : cas d'école du sursaut après le repos.
3. **`M-3` (`22/10`, Ext. à Dinamo Zagreb `4 - 2`, mi-temps `2 - 2`)** : `1.44 : 2.63` attendu, `3 : 7` grosses occasions, `2 - 5` corners, gardien `+0.66`. Victoire contre le contenu : moins créé qu'encaissé, mais `4` buts sur `3` grosses occasions - surrégime offensif à ne pas prolonger.
4. **`M-4` (`15/10`, Dom. contre Levski Sofia `1 - 1`, mi-temps `0 - 1`)** : `1.98 : 1.33` attendu, `5 : 4` grosses occasions, `6 - 1` corners - domination stérile à domicile, mené à la pause, égalisé en `2e` MT.
5. **`M-5` (`17/09`, Ext. à Juventus `0 - 5`, mi-temps `0 - 3`)** : `0.82 : 4.20` attendu, `0 : 5` grosses occasions, `1 - 0` corners - déroute contre un géant (`2e` rang), résultat hors norme à neutraliser avant toute moyenne.

**Synthèse par mi-temps de ces 5 matchs (buts et buts attendus)** : en `1re` mi-temps, NEC a marqué `3` buts pour `3.70` attendus et en a encaissé `8` pour `6.67` attendus ; en `2e` mi-temps, `8` marqués pour `5.78` attendus et seulement `2` encaissés pour `5.14` attendus. La seconde période est donc réelle en création (`5.78` xG), mais son verrou défensif (`2` buts sur `5.14` attendus) tient surtout au gardien : c'est le mécanisme qui peut se retourner ce soir.

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui (moteur toujours branché) | Dynamiques qui S'ARRÊTENT aujourd'hui (cause disparue ou inversée) |
|---|---|
| **Le sursaut de NEC en seconde période** (`8 : 2` en `2e` MT sur `5` matchs, `3 - 0` et `2 - 0` sur ses deux dernières) : portée par un banc qui entre tôt (`62e` à `75e` de premier changement) et un bloc qui monte après le repos. | **La protection du gardien** : `Crettaz` à `+3.29` sur `4` matchs est un surrégime ; un retour à la moyenne rendrait les `11.82` buts attendus concédés beaucoup plus visibles. |
| **La fragilité d'entame de NEC** (`0 - 1` à la pause dans `3` matchs sur `5`, `8` buts encaissés en `1re` MT) : structurelle, visible contre Omonia comme contre Levski. | **Le `0 - 5` de Turin** : contre le `2e` rang européen, hors norme ; il ne doit pas peser sur la lecture du jour. |
| **La surperformance de finition de `Linssen` et `Bischoff`** (`+2.9` et `+1.6` buts sur xG) : les joueurs sont là et leur talent est documenté. | **La domination territoriale à domicile** : `12 - 8` corners et `2` victoires sur `3` à la maison ne se transportent pas dehors (`3 - 5` corners en déplacement). |
| **L'exposition défensive de NEC** (`16` grosses occasions créées contre `24` concédées) : elle ne dépend pas du gardien. | **Toute dynamique du receveur** : inconnue, donc ni prolongée ni arrêtée. |

### C. Analyse Tactique

1. **Confrontation des structures avec et sans ballon** : impossible à écrire comme duel - on ne connaît ni le système, ni le bloc, ni le onze d'Ararat-Armenia. Côté NEC, le réseau de passes donne une forme sans donner les postes : base par `Nejašmić` (milieu défensif), relais `Kaplan` - `Fonville` - `Storm` - `Brás` derrière, création par `Chery`, `Bischoff`, `Tadić` et finition par `Linssen`. Sa possession est plutôt à gauche (`44 %` du dernier tiers en moyenne), ses attaques passent par la gauche (`38` à `46 %` selon les matchs).
2. **Duels `1`-contre-`1` sur les ailes (`3` derniers matchs)** : impossible - il faudrait nommer en face un ailier ou un latéral du receveur, et le pack n'en fournit aucun. Côté NEC, les joueurs de couloir identifiés sont `Clement Bischoff` (ailier, `0.64` but attendu contre Omonia, `5` passes clés) et `Ayodele Thomas` (ailier gauche, `12` passes progressives contre la Juventus) ; sans adversaire documenté, je n'écris aucun duel.
3. **Partage exact des buts par phase de jeu** :
   - *NEC Nijmegen* (`5` matchs) : en attaque (`11` buts), `9` dans le jeu courant, `1` sur coup de pied arrêté, `1` penalty ; en défense (`10` buts), `9` dans le jeu courant, `0` sur coup de pied arrêté, `1` penalty.
   - *Ararat-Armenia* : `null` - aucune donnée de but du club dans le pack (les valeurs « Armenia » du fichier des phases sont à zéro et proviennent de la sélection nationale).

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et Note de lisibilité (`/ 10`)

1. **Verrou `1` - Plancher et plafond de buts (`Test symétrique Occasions ≠ Buts`)** : impossible à franchir. Pour Ararat-Armenia, le plancher et le plafond sont `null` : aucun match, aucune simulation, aucun test de transformation possible. Pour NEC, les repères existent mais sont inutilisables en duel : `4` buts sur `3` grosses occasions à Dinamo (surrégime), `0` but marqué pendant que la Juventus créait `5` grosses occasions (hors norme neutralisé), `1` but sur `5` grosses occasions à domicile contre Levski (gaspillage). Sans adversaire à opposer, je ne pose aucun score à justifier - il n'y a donc ni `N` buts à défendre ni `N-1`/`N+1` à écarter.
2. **Verrou `2` - Cohérence Mi-temps ↔ Fin (`Score 2e mi-temps implicite = Score final − Score 1re mi-temps`)** : non applicable faute de score proposé au-dessus. Le seul repère vérifié : NEC encaisse plus avant la pause qu'il ne marque (`3 : 8`) et inverse tout après (`8 : 2`) - un score de NEC impliquerait presque toujours une `2e` mi-temps favorable.
3. **Confrontation avec la boussole statistique des scores (`2` passes)** :
   - *Passe `1` (neutre)* : `1re` mi-temps attendue `1.14 - 0.46`, issue pause `51 % / 33 % / 16 %`, `0 - 0` `22 %` ; match complet `1.75 - 0.82`, issue finale `58 % / 23 % / 18 %`, les deux marquent `44 %`, `3+` buts `47 %` ; scores finaux : `1 - 0` `13 %`, `2 - 0` `11 %`, `1 - 1` `10 %`, `0 - 0` `9 %`, `2 - 1` `9 %`.
   - *Passe `2` (ajustée, deux camps « échantillon court »)* : `1re` MT `1.14 - 0.46` inchangée ; match complet `1.83 - 0.81`, issue `59 / 23 / 18`, les deux marquent `44 %`, `3+` buts `48 %`.
   - *Lecture critique* : cette boussole fait d'Ararat-Armenia un favori net (`1.83` contre `0.81`) sans avoir le moindre match du club - elle applique un prior, probablement tiré du même homonyme que les autres fichiers « Armenia ». Elle contredit la seule évidence disponible (NEC a `10` points et le `8e` rang UEFA) et ne peut donc servir ni de preuve ni de point de départ fiable : je la cite pour mémoire et je la rejette.
4. **Double notation** :
   - **Note A - Lisibilité du score et de l'issue : `2.5 / 10`** : une équipe sans aucune donnée, une boussole portée par un prior suspect, aucun arbitre, aucun stade, aucun onze.
   - **Note B - Chance que la prédiction passe : `3.0 / 10`** - aucune prédiction n'est engagée (`< 6.0`) :
     1. *Point de départ (mesuré)* : les fréquences habituelles ne peuvent être appliquées qu'à NEC - fréquence de victoire extérieure `31 %`, `2` buts ou plus `79 %`, les deux marquent `56 %` ; la boussole du match dit `59 %` de victoire à domicile, en contradiction frontale avec la fréquence générale de victoire à domicile (`44 %`) et avec le rang UEFA de NEC. Aucun événement ne réunit un départ cohérent.
     2. *Causes du jour* : côté NEC, le sursaut de `2e` MT (`+`), l'exposition défensive et le gardien en surrégime (`-`) ; côté receveur, `0` cause mesurable : ni forme, ni blessure, ni entraîneur, ni joueur ne sont documentés, et on ignore totalement ce qu'il alignera (`-`).
     3. *Ce qui rend ce match irrégulier* : tout - le receveur est une inconnue complète, l'arbitre est absent, la météo est la seule donnée sûre (`-6.2 °C`), et les fichiers « Armenia » du lot décrivent une autre équipe.
     4. *Résultat* : `Chance estimée : 3.0 / 10` ; `Apport de notre lecture : +0.3 point` - uniquement parce que NEC est une équipe réelle et mesurée, pas parce que l'issue est lisible.

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
**Aucun scénario causal n'est engagé.** Repères d'observation, purement indicatifs : si la signature de NEC se répète, la `1re` mi-temps est à son désavantage (mené à la pause dans `3` de ses `5` matchs, `8` buts encaissés avant le repos) et la `2e` période lui appartient (`8 : 2`). Rien ne permet de dire ce que fera Ararat-Armenia, ni dans quel sens le match se jouera : un bloc bas rendrait la `2e` MT de NEC stérile, un bloc haut la laisserait s'ouvrir davantage.

### 2. Conclusion logique
Je ne peux pas conclure : l'analyse méthodologique exige de croiser les deux équipes dans la même compétition, et le receveur n'a **zéro** match, zéro onze, zéro joueur documenté. Les données NEC (`10` points en `5` matchs, `11 : 10`, gardien `+3.29`, attaque de seconde période) suffisent à décrire NEC, pas à prédire le match. Les `5` visuels « Joueurs à surveiller » ne corrigent pas cela : seule leur moitié NEC est réelle (`Bischoff`, `Chery`, `Linssen`, `Nejašmić`, `Crettaz`), leur moitié « Armenia » appartient à la sélection nationale. Une fiche qui inventerait un favori ici trahirait la méthode ; la seule conclusion honnête est l'absence de levier.

### 3. Points de fragilité et angles morts
- **Le receveur est une inconnue totale** : le pack ne dit rien de son niveau, de son style, de son gardien, de ses buteurs ni de sa forme.
- **Homonyme dangereux** : les fichiers « Armenia » (réseau de passes, joueurs, boussole, repos) décrivent la sélection nationale - les utiliser aurait produit une analyse entièrement fausse.
- **Échantillon NEC épuisé à 5 matchs, dont 2 seulement à l'extérieur**, et un calendrier très relevé (Juventus, Dinamo, Rennes) qui rend ses moyennes aussi flatteuses que trompeuses dans les deux sens.
- **Aucun arbitre, aucun stade, aucun onze** : les seules données sûres sont la météo et l'existence des deux clubs.
- **Ce qui débloquerait l'analyse** : une collecte du club receveur (facts, eleven, presse) dans cette compétition, puis la sortie officielle des compositions ; sans cela, toute fiche sur ce match restera une description de NEC face à une inconnue.

### 4. Estimation de bon sens sur `10` matchs
Aucune estimation chiffrée n'est possible : je ne connais pas le niveau du receveur et je refuse d'emprunter un prior à la boussole (qui le fait favori sans une seule observation) ou au championnat domestique (interdit par la Ligne 3). Sur `10` matchs joués dans ces conditions, je ne sais dire ni qui gagne ni combien de fois : la réponse honnête est `null`.

## En bref (TL;DR)

1. **Scénario le plus probable** : `Aucun scénario causal engagé` - faute de données sur Ararat-Armenia (`0` match), je ne peux décrire ni entame ni bascule. Seul repère d'observation : NEC est faible avant la pause et forte après.
2. **Scores et issues probables par mi-temps** : repères **purement indicatifs** issus de la boussole (prior sans observation du receveur, rejeté comme preuve) - à la mi-temps, elle donne `1 - 0` à `22 %` et `0 - 0` à `22 %` ; en fin de match, `1 - 0` à `12 %`, `2 - 0` à `11 %`, `1 - 1` à `10 %`. Je ne les reprends pas comme prédiction.
3. **Prédiction causale la plus probable** : **`Aucune prédiction causale suffisamment lisible : aucune donnée sur Ararat-Armenia (0 match, 0 onze, 0 joueur du club), NEC sous le seuil à l'extérieur (2 matchs contre Juventus et Dinamo), arbitre null, et les fichiers étiquetés Armenia décrivent la sélection nationale, pas le club.`**
4. **Notes** : Note A - lisibilité du score et de l'issue : `2.5 / 10`. Note B - chance qu'une prédiction passe : `3.0 / 10` → `Fiabilité insuffisante` (aucune prédiction engagée).

[SubQ Savant 1.4 Free — OpenCode]
