# Analyse pré-match (03) - Getafe vs Atlètic Escaldes

- **Compétition** : Ligue Conférence UEFA, phase de ligue (mini-championnat à points) - contrôle d'éligibilité : Getafe `6` matchs joués dans la compétition dont `3` à domicile (seuil atteint) ; Atlètic Escaldes `4` matchs dont `2` à l'extérieur, **sous le seuil de `6`** - **échantillon court assumé sur décision du mainteneur (`10/12/2026`) : lecture fragile**. Source UEFA éligible au registre `09`.
- **Date et coup d'envoi** : jeudi `10 décembre 2026` à `17 h 45` UTC.
- **Rang des équipes (compétition UEFA)** : Getafe `34e` sur `36` de la phase de ligue avec `1` point (rang lu dans le fichier source, confirmé par la presse : « un petit point en Ligue Conférence ») ; Atlètic Escaldes : rang `null` dans la source.
- **Stade, trajet, météo et arbitre** :
  - *Enceinte et trajet* : `null` - le pack ne fournit ni stade ni distance (Getafe joue à domicile).
  - *Météo horaire au coup d'envoi* (`17 h 00` UTC) : `8.4 °C`, `0.0` mm de pluie, vent `3.4` km/h, rafales `10.4` km/h - temps sec et sans rafales, pas de gêne aérienne notable.
  - *Arbitre* : `null` - aucun profil disponible, donc aucun croisement discipline × arbitre possible.
- **État des groupes et compositions** : `composition officielle : null / statut avant H-1` - aucun onze officiel dans le pack, `lineup_fotmob` vide. Le bloc de composition est inconnu pour les deux équipes.
- **Identité de l'adversaire - précision obligatoire** : le fichier de campagne et la presse espagnole écrivent « Inter Club d'Escaldes » ; le pack collecté identifie l'adversaire comme **Atlètic Escaldes** (identifiant `10044`). Ce sont deux clubs andorrans distincts : identité exacte à confirmer à H-1, je m'en tiens aux données collectées sous ce nom.
- **Planches visuelles disponibles pour ce match** :
  - Faits et tendances : [`Faits et tendances`](UECL_Lot1/planches/03_getafe_vs_inter_d_escaldes_01_faits_et_tendances.png) · [`Statistiques Getafe (domicile)`](UECL_Lot1/planches/03_getafe_vs_inter_d_escaldes_02_stats_domicile.png) · [`Statistiques Escaldes (extérieur)`](UECL_Lot1/planches/03_getafe_vs_inter_d_escaldes_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Getafe`](UECL_Lot1/planches/03_getafe_vs_inter_d_escaldes_04_pression_domicile.png) · [`Pression Escaldes`](UECL_Lot1/planches/03_getafe_vs_inter_d_escaldes_05_pression_exterieur.png)
  - Planches `boussole_scores` et `indice_niveau` : [`Boussole des scores`](UECL_Lot1/planches/03_getafe_vs_inter_d_escaldes_06_boussole_scores.png) · [`Indice de niveau`](UECL_Lot1/planches/03_getafe_vs_inter_d_escaldes_07_indice_niveau.png)
- **Pack tactique `22` métriques (`5` onglets)** : [`Matchs_Equipe, Joueurs_Par_Match, Gardiens_Par_Match, Couloirs_Match, Impact_Absences`](UECL_Lot1/data_prematch/bundles/03_getafe_vs_inter_d_escaldes.md) - les `5` fiches extraites ne sont pas présentes dans ce lot (pas de dossier `fiches_pack/`), l'onglet brut fait foi.
- **Joueurs à surveiller (`5` visuels)** : [`Top rated`](UECL_Lot1/players_to_watch/03_getafe_vs_inter_d_escaldes/fiche_1_top_rated.md) · [`Trending`](UECL_Lot1/players_to_watch/03_getafe_vs_inter_d_escaldes/fiche_2_trending.md) · [`Overperformers`](UECL_Lot1/players_to_watch/03_getafe_vs_inter_d_escaldes/fiche_3_overperformers.md) · [`Underperformers`](UECL_Lot1/players_to_watch/03_getafe_vs_inter_d_escaldes/fiche_4_underperformers.md) · [`Chance creators`](UECL_Lot1/players_to_watch/03_getafe_vs_inter_d_escaldes/fiche_5_chance_creators.md)
- **Réseaux de passes** : [`Getafe (moyenne)`](UECL_Lot1/planches/passing_networks/getafe/moyenne_6_matchs.md) · [`Getafe M-1`](UECL_Lot1/planches/passing_networks/getafe/M-1_6112551.md) · [`Getafe M-2`](UECL_Lot1/planches/passing_networks/getafe/M-2_6112474.md) · [`Atlètic Escaldes (moyenne)`](UECL_Lot1/planches/passing_networks/atl_tic_escaldes/moyenne_6_matchs.md) - la moyenne d'Escaldes est vide (`0` match collecté).
- **Garantie Double-Aveugle** : analyse sportive pure, `0` cote, `0` référence au marché, `0` conseil de pari.

---

## 0. Lecture d'entraîneur

- **Getafe** : l'entraîneur au dossier acteurs est **José Bordalás** (`5-3-2`, bloc bas rugueux, `14.2` fautes par réception, `1er` changement moyen très tôt, à la `51e` minute chez lui). Ce profil explique pourquoi Getafe défend bas et concède des tirs, mais il n'est confirmé par aucune feuille ce soir : `composition officielle : null`. Getafe a joué en Liga le `06/12/2026` (`96.2` heures de repos au coup d'envoi) : je m'attends à une rotation partielle d'une équipe qui n'a qu'`1` point et doit gagner pour rester en vie, mais la forme exacte du onze reste inconnue.
- **Atlètic Escaldes** : aucun entraîneur dans le pack. Le dernier fait daté est l'`23/07/2026`, où la presse décrit une équipe dirigée par l'**entraîneur intérimaire Aldo Papadopoulos** face à Vaduz (`0 - 4`). Rien ne dit qui entraîne aujourd'hui : `null`.
- **Plan attendu** : Getafe en possession dans un `5-3-2` de Bordalás face à un adversaire qui, sur ses `4` matchs connus de juillet, a encaissé au moins un but dans chaque `1re` mi-temps et marqué tous ses buts après le repos. Je m'attends donc à une entame de Getafe en siège et à des Andorrans regroupés, mais je n'ai **aucune** donnée récente sur le bloc d'Escaldes : le plan réel reste inconnu.
- **Ce que je sais, ce que j'ignore** : je sais que Getafe est une équipe de Liga avec une urgence comptable réelle et un bilan UECL médiocre ; j'ignore les onze, le gardien andorran, le système d'Escaldes et leur effectif depuis juillet.

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 - Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Signal faible pour Getafe - données insuffisantes pour Escaldes`
- **Preuve factuelle** :
  - **Getafe à domicile (`3` matchs UECL)** : `1` victoire, `2` défaites (`1.00` point par match), `5` buts marqués pour `7` encaissés (`1.67` marqué contre `2.33` encaissé), **`0 %` de cages inviolées (`0` sur `3`)**, `2` matchs sur `3` où les deux équipes marquent. Distribution des buts marqués chez lui : `0` (`1` fois), `2` (`1`), `3` (`1`) ; encaissés : `1` (`2` fois), `5` (`1` fois). En `1re` mi-temps à domicile : `2 : 4` (`1 - 1` contre Partizan, `1 - 3` contre Lugano, `0 - 0` contre Brighton) ; en `2e` mi-temps : `3 : 3` (`2 - 0`, `1 - 2`, `0 - 1`). Sur les `6` matchs UECL confondus : `1` victoire, `1` nul, `4` défaites (`4` points), `7 : 11`, `1.44` but attendu créé par match contre `1.56` concédé.
  - **Atlètic Escaldes à l'extérieur (`2` matchs connus)** : `1` victoire, `1` défaite (`1.50` point par match), `2` marqués pour `5` encaissés (`1.00` contre `2.50`), `0 %` de cages inviolées. Détail décisif : la seule victoire extérieure (`2 - 1` à Mornar) est portée par **deux penaltys à la `90e` minute** (Cadena SER, `17/07/2026`) ; le `0 - 4` à Vaduz est la seule référence contre une équipe organisée. En `1re` mi-temps sur leurs `4` matchs : `0 : 4` (aucun but marqué, un encaissé à chaque fois) ; en `2e` mi-temps : `4 : 4`.
  - **Croisement sur le terrain du jour** : Getafe marque `1.67` chez lui contre Escaldes qui encaisse `2.50` dehors ; Escaldes marque `1.00` dehors contre Getafe qui encaisse `2.33` chez lui. La somme attendue ouverte (`~4.2` buts) dit un match à buts, mais l'écart brut est presque nul - un `2 - 1` de Getafe reste dans l'épaisseur de ces moyennes.

### Ligne 2 - Forme récente (`6` derniers matchs de la compétition)
- **État du signal** : `Signal négatif des deux côtés, forme d'Escaldes périmée`
- **Preuve factuelle** :
  - **Getafe** : `1` victoire, `1` nul, `4` défaites sur ses `6` matchs UECL (`4` points), `7 : 11`. Les `4` derniers : nul `1 - 1` à Craiova, `2 - 5` contre Lugano, `0 - 1` contre Brighton, `0 - 1` à Iberia - `1` point sur `12`, `3` buts marqués pour `8` encaissés, et **`2` matchs de suite sans marquer**. Le moteur de cette série est lisible : Getafe concède beaucoup dans sa propre surface (`17` grosses occasions subies en `6` matchs) et ne convertit pas ce qu'il crée.
  - **Atlètic Escaldes** : `2` victoires puis `2` défaites (`0 - 4` à Vaduz, `0 - 2` chez lui), soit `0` but marqué et `6` encaissés sur les `2` derniers. Mais son **dernier match date du `30/07/2026`** (`3 195.8` heures de repos, `133` jours) : cette forme n'existe plus au sens vivant du terme. Je ne peux pas la prolonger, ni la déclarer finie - c'est une inconnue, pas une dynamique.
  - Conséquence : la priorité `M-1` / `M-2` donne côté Getafe `2` défaites sans but (26/11 et 05/11) et côté Escaldes `2` défaites lourdes (30/07 et 23/07). Aucune des deux ne donne de dynamique positive à prolonger.

### Ligne 3 - Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : `100 %` des données exploitées ici sont des matchs de Ligue Conférence UEFA (qualifications comprises, même compétition mère pour Getafe contre Partizan en août et pour Escaldes en juillet). Les fiches `acteurs/` de Getafe parlent de Liga : elles éclairent le contexte humain (gardien, entraîneur) mais **n'entrent dans aucune moyenne** de ce document. La seule donnée non européenne utilisée est le rang Ligue 2 du visiteur de l'autre match du lot - hors de cette fiche.

### Ligne 4 - Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Signal nuancé - calendrier à domicile très chargé`
- **Preuve factuelle** : les `6` adversaires de Getafe dans la série, avec leur rang de phase de ligue : Partizan Belgrade (deux fois, qualifications, rang `null`), Universitatea Craiova (`15e`), Lugano (`6e`), Brighton (`2e`), Iberia 1999 (`24e`). **`3` des `6` matchs de Getafe ont été joués contre le top `15`, dont `2` contre le top `6`** : le `5 : 7` à domicile a été obtenu contre Lugano (`6e`) et Brighton (`2e`) - le bilan brut à domicile est donc biaisé par le calendrier, exactement le piège de la Cause n°10. Le match de référence le plus proche du niveau du jour est le `3 - 1` contre Partizan en qualification (`1.82` contre `1.14` attendus, `3` grosses occasions à `3`) et le `1 - 1` à Craiova (`15e`, `1.50` contre `0.85` attendus, `2` grosses occasions à `2`). En face, Escaldes n'a joué que Mornar et Vaduz, rangs `null` dans la source : leur niveau réel n'est pas mesurable ici. Le `1 - 0` contre Getafe à Iberia (Getafe `0 - 1` dehors) montre qu'un adversaire de rang `24e` a déjà battu ce Getafe - mais c'était à Tbilissi, pas à Getafe. Résultat hors norme à neutraliser : le `0 - 4` d'Escaldes à Vaduz (écart de `4` buts) est écarté avant toute moyenne de mi-temps.

### Ligne 5 - Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : `Signal d'alerte sur David Soria en déficit dans la compétition`
- **Preuve factuelle** :
  - **Gardien Getafe** : `David Soria` présente un « buts évités » cumulé de `-2.15` sur `5` matchs UECL (`-0.90` contre Partizan, `-0.37` à Craiova, `-2.02` contre Lugano, `+0.51` contre Brighton, `+0.63` à Iberia) : il encaisse plus que ce que la qualité des tirs cadrés laissait espérer. Ses centres captés restent à `0 %` dans `4` des `5` matchs - profil vulnérable sur les centres, ce qui compte si Escaldes déborde.
  - **Scores trompeurs** : le `2 - 5` contre Lugano fut un match où Getafe a créé plus qu'il n'a concédé (`2.73` contre `2.14` buts attendus, `15` corners à `2`) mais a sombré sur la faillite de Soria (`-2.02`). Symétriquement, le `0 - 1` à Iberia s'est joué à `1.69` contre `1.64` attendus : Getafe a créé plus que son adversaire et perdu. Le `0 - 1` contre Brighton (`0.33` contre `2.14`) est à l'inverse un score mérité. Getafe a marqué `7` buts pour `8.63` attendus et encaissé `11` pour `9.38` : sous-efficacité en attaque, sur-encaissement en défense.
  - **Escaldes** : aucun gardien nommé, aucun but attendu collecté - cette ligne ne peut rien dire d'autre que `null` sur eux.

### Ligne 6 - Lecture réelle de la feuille de match (cadres hors feuille contre banc d'impact)
- **État du signal** : `Données insuffisantes - composition officielle null`
- **Preuve factuelle** : aucune feuille officielle n'est disponible à cette heure. Getafe a disputé un match de Liga le `06/12` et n'a que `96.2` heures de repos : une rotation est possible mais je ne peux nommer ni qui souffle ni qui entre. Fiches acteurs lues : `acteurs/equipes/getafe.md` (bloc bas `5-3-2`, `0 %` de cages inviolées sur sa fenêtre, `2` rouges sur ses `4` dernières réceptions), `acteurs/joueurs/djene.md` (pilier central), `acteurs/joueurs/david_soria.md` (gardien sollicité, série haute retombée le `06/12`), `acteurs/entraineurs/jose_bordalas.md`. Pour Escaldes : aucune fiche acteur n'existe - je ne l'invente pas. Condition à revérifier à H-1 : onze de Getafe (avants titulaires ou rotation), gardien et bloc d'Escaldes.

### Ligne 7 - Production de corners
- **État du signal** : `Signal modéré pour Getafe - total d'Escaldes faible`
- **Preuve factuelle** : Getafe obtient `6.2` corners par match en UECL (`37` en `6`), `3.5` concédés ; à domicile `7.0` obtenus contre `3.3` concédés (dont `15 - 2` contre Lugano). Escaldes obtient `2.0` corners et en concède `4.5` (`8 : 18` en `4`), `1 : 5` en moyenne à l'extérieur. Le moteur Getafe est réel : l'équipe passe par les côtés (partage du dernier tiers en moyenne `37 %` gauche / `19 %` axe / `44 %` droite sur `4` matchs) et son piston droit `Kiko` + `Andrés García` combine beaucoup. Mais la question de l'avance précoce se pose : si Getafe mène `2 - 0` tôt comme je l'envisage, ses corners peuvent chuter (le favori qui mène recule de `-12 %` en `2e` MT sur `1 082` matchs). Frein concret à une pluie de corners : la finition stérile de Getafe (`7` buts pour `8.63` attendus) et un bloc andorran probablement bas - tant que le score reste serré, le siège continue. Aucune rafale attendue (`10.4` km/h au plus), donc pas de frein aérien. Je note un volume attendu de Getafe plutôt qu'un total exact, que la mesure ne tient pas au dixième près.

---

## 2. Pistes à l'essai appliquées

- **Piste 1 - Défense recomposée** : sans effet prévu, aucun onze connu et aucune absence confirmée.
- **Piste 5 - Fatigue et enchaînement** : Getafe sort d'un match de Liga (`96.2` h de repos) et joue à domicile : fatigue modérée, à ventiler ligne par ligne à H-1. Escaldes a `133` jours de repos - fraîcheur maximale mais rythme de match nul : un long repos sans compétition n'est pas une récupération gratuite, c'est une inconnue de rythme.
- **Piste 6 - Enjeu réel** : Getafe joue sa survie dans la phase de ligue (`1` point, `34e` sur `36`) - l'enjeu est maximal et documenté par la presse (`SO FOOT`, `03/12/2026`, places offertes aux abonnés). Rien sur l'enjeu d'Escaldes : `null`.
- **Piste 7 - Changement d'entraîneur récent** : sans effet prévu, aucun changement n'est documenté depuis le `23/07` pour Escaldes.
- **Piste 8 - Conditions extérieures (météo et arbitre)** : `8.4 °C` sec, vent faible - aucun signal météo. Arbitre `null` : aucun croisement possible.
- **Piste 9 - Dynamique domestique masquée** : le contexte domestique de Getafe collecté dans `acteurs/` est très dégradé (`0 - 3` contre Valence le `06/12`, plusieurs matchs sans marquer). Il pointe dans le même sens que l'échantillon européen (crise) et ne le masque pas : la piste n'apporte pas d'effet supplémentaire ici.
- **Piste 12 - Crise d'efficacité malgré de vraies occasions** : activée côté Getafe (`7` buts sur `8.63` attendus, `Satriano -2.3` sur `16` tirs de la fenêtre, `Mayoral -0.5`, tandis qu'`Enes Ünal` est à `+0.7` et `Mojica` à `+0.9`). Le frein est nommé : sans finisseur en réussite, le siège peut rester stérile - mais le gardien adverse est inconnu, ce qui empêche de pousser la piste plus loin.
- **Piste 13 - Tendances temporaires par mi-temps** : côté Getafe, `2 : 4` en `1re` MT à domicile contre `3 : 3` après le repos (entame perméable, meilleure après la pause). Côté Escaldes, `0 : 4` en `1re` MT puis `4 : 4` en `2e` MT sur `4` matchs : moteur probable, ils entrent prudemment et s'ouvrent après le repos. Ces deux tendances ne sont pourtant lisibles que sur des adversaires très différents - mécanisme non compris, je ne prolonge pas.
- **Piste 14 - Facteur de changement (presse locale datée)** : Getafe veut croire à la qualification et mobilise son public (`SO FOOT`, `03/12/2026`) ; Escaldes a gagné la Coupe Constitució en mai `2026` (`alto`, `23/05/2026`) et a été battu `4 - 0` par Vaduz (`alto`, `23/07/2026`). Rien de plus récent.
- **Piste 16 - Mutation en bloc bas `5-4-1`** : non vérifiable pour Escaldes faute de données tactiques ; noté comme scénario possible, jamais comme certitude.
- **Piste 19 - Mentalité selon le score** : données insuffisantes. Getafe a réagi contre Partizan (`1 - 1` à la pause puis `2 - 0` en `2e` MT) mais s'est noyé contre Lugano (`1 - 3` puis `1 - 2`). Escaldes n'a jamais été mené `0 - 0` puis renversé de façon documentée. Ne pas conclure.
- **Piste 21a - Discipline × arbitre** : sans effet prévu, arbitre `null`.
- **Piste 21b - Finition tir par tir** : activée côté Getafe (voir Piste 12). Escaldes : `null`, aucun tir localisé.
- **Piste 22 - Composition déséquilibrée** : à contrôler à H-1 ; avec `null`, je ne peux rien affirmer. Fait sûr du réseau de passes Getafe : `Djené` est le hub (`79` ballons par match sur `4` matchs) et `Kiko` + `Andrés García` animent la droite.
- **Piste 25 - Profil comportemental de l'entraîneur** : Bordalás verrouille et fait ses changements tôt (`51e` en moyenne chez lui, dossier acteurs) - si Getafe mène, il peut fermer le jeu, ce qui pousse les corners en `2e` MT vers le bas (voir Ligne 7).
- **Piste 29 - Physique de la `1re` mi-temps** : l'affiche ne tombe dans aucun régime franc. Escaldes est « fragile d'entame » (`0` marqué, `1` encaissé à chacune de ses `4` premières périodes), mais Getafe n'est ni un sprinter net ni un usureur net à domicile, et aucune tranche de `15` minutes n'est disponible dans le pack pour ce match. Le `0 - 0` à la pause est refusé sur la porte ET : Escaldes n'a jamais verrouillé une `1re` période (`0/4` `0 - 0`).
- **Piste 31 - Compatibilité du gardien** : Soria capte `0 %` de centres dans `4` matchs sur `5` - fragile sur les centres andorrans si Escaldes en produit, ce que je ne peux mesurer.
- **Piste 32 - Croisement des couloirs** : la droite de Getafe est son couloir fort (`44 %` du dernier tiers en moyenne), mais les couloirs d'Escaldes sont inconnus : croisement impossible.
- **Piste 20 - Charge physique** : `ALLUMÉE côté Getafe` - `96.2` heures de repos après la Liga du `06/12`, cycle court ; Escaldes à `133` jours. Ce qu'elle annonce de vérifiable : une baisse d'intensité getafienne possible dans le dernier quart d'heure, pas une fraîcheur andorrane acquise (un long arrêt n'est pas de la récupération). Minutes individuelles non fournies : je m'arrête à cette annonce.
- **Piste 23 - Freins à la production de corners** : `ALLUMÉE` - la finition stérile de Getafe (`7` buts pour `8.63` attendus) et le bloc andorran probablement bas prolongent le siège ; le gardien d'Escaldes est inconnu et le vent faible (`10.4` km/h au plus). Ce qu'elle annonce : un volume getafien maintenu tant que le score est serré, et un total andorran faible.
- **Piste 24 - Mécanisme d'un `0 - 0`** : `NON ALLUMÉE` - Escaldes encaisse au moins un but dans chacune de ses `4` premières périodes connues et Getafe n'a gardé aucune cage inviolée à domicile en UECL : la porte ET du `0 - 0` à la pause est fermée des deux côtés. Ce qu'elle aurait annoncé (pause et match vierges) n'est pas retenu.
- **Piste 30 - Coupure du lanceur invisible** : `ALLUMÉE côté Getafe` - `Djené` est le hub (`79` ballons par match) et la sortie de balle passe par les couloirs droits (`Kiko`, `Andrés García`) ; côté Escaldes, aucun lanceur identifié (`null`). Ce qu'elle annonce : si `Djené` est muselé, Getafe penche encore plus à droite.
- **Piste 33 - Repli tactique sur absences ciblées** : `non vérifiable` - aucune absence confirmée ni onze connu ; le `5-3-2` bas étant déjà le profil naturel de Getafe, un repli n'y changerait pas la structure, seulement la hauteur.
- **Piste 34 - Rythme des corners (observation pure)** : si Getafe mène à la pause, attendre une baisse de ses corners et une hausse de ceux d'Escaldes en `2e` MT ; repère indicatif seulement.
- **Piste 35 - Lecture d'entraîneur** : traitée en section `0`.
- **Piste 36 - Adaptation au score en cours** : inconnue du côté d'Escaldes ; côté Getafe, les courbes de pression montrent une équipe qui continue d'attaquer en étant menée (Lugano) mais qui a aussi coupé à Brighton.

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (M-1 et M-2 en exergue)

#### Getafe (`0` victoire sur les `5` derniers, `1` nul, `4` défaites)
1. **`M-1` (`26/11`, Ext. à Iberia `0 - 1`, mi-temps `0 - 1`)** : Getafe a tiré `10` fois en `1re` MT (contre `5`), créé `1.16` en `1re` période, mais concédait au retour des vestiaires sans réagir (`0.53` contre `0.66` en `2e` MT). Défaite contre un adversaire de rang `24`, avec plus d'occasions : signature d'une équipe qui ne finit pas ses matchs. `1` carton rouge côté Getafe (bundle).
2. **`M-2` (`05/11`, Dom. contre Brighton `0 - 1`, mi-temps `0 - 0`)** : `0.33` attendu contre `2.14`, `0` grosse occasion à `5`, `4` tirs à `15`. Match subi de bout en bout, sans cage inviolée malgré la `1re` période vierge. Score logique.
3. **`M-3` (`22/10`, Dom. contre Lugano `2 - 5`, mi-temps `1 - 3`)** : `4` grosses occasions créées à `3` et `2.73` attendus à `2.14` - Getafe a créé plus qu'il n'a concédé mais a été écrasé au tableau d'affichage, porté par `15` corners et un gardien à `-2.02`.
4. **`M-4` (`15/10`, Ext. à Craiova `1 - 1`, mi-temps `0 - 0`)** : `1.50` contre `0.85` attendus, `2` grosses occasions à `2`, `0` but avant la pause puis `1 - 1` après. Match nul logique, la victoire était à portée.
5. **`M-5` (`27/08`, Ext. à Partizan `1 - 2`, mi-temps `0 - 0`)** : `0.56` contre `1.47` attendus, `1` grosse occasion à `1`, `7` corners à `4`. Battu sans discussion à Belgrade.

#### Atlètic Escaldes (`2` victoires, `2` défaites - toutes en juillet, pas de `M-1` récent dans le temps réel)
1. **`30/07`, Dom. contre Vaduz `0 - 2` (mi-temps `0 - 1`)** : `0` but, `2` encaissés, `6` corners à `4` - ils ont le ballon mais pas la finition.
2. **`23/07`, Ext. à Vaduz `0 - 4` (mi-temps `0 - 1`)** : le seul match contre une équipe organisée ; `3` buts concédés après le repos selon la presse, sur des erreurs défensives.
3. **`16/07`, Ext. à Mornar `2 - 1` (mi-temps `0 - 1`)** : victoire arrachée sur `2` penaltys à la `90e` (Cadena SER).
4. **`09/07`, Dom. contre Mornar `2 - 1` (mi-temps `0 - 1`)** : même scénario, `2` buts après le repos.
- *Enquête sur les scores suspects* : leurs deux victoires identiques `2 - 1` après avoir été menés `0 - 1` à la pause reposent sur une réaction après le repos contre le même adversaire faible - un moteur de `2e` MT qui ne s'est pas reproduit contre Vaduz (`0` but en `2` matchs). La victoire extérieure doit en plus beaucoup aux penaltys tardifs.

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui (moteur toujours branché) | Dynamiques qui S'ARRÊTENT aujourd'hui (cause disparue ou inversée) |
|---|---|
| **La perméabilité défensive de Getafe à domicile** (`0 %` de cages inviolées sur `3` réceptions UECL, `11` grosses occasions subies en `6` matchs, Soria à `-2.15` « buts évités » dans la compétition) : le moteur est le gardien en déficit et un bloc bas qui concède des tirs de qualité. | **La bonne défense récente d'Escaldes contre Mornar** (`2 - 1` deux fois) : elle tenait à un adversaire faible et à des penaltys, pas à une solidité - le `0 - 4` et le `0 - 2` contre Vaduz l'ont déjà démentie. |
| **La stérilité de Getafe sur ses `2` derniers matchs** (`0` but marqué contre Brighton et à Iberia, malgré `10` tirs en `1re` MT à Tbilissi) portée par une finition sous les attentes (`7` buts pour `8.63`). | **La forme de juillet d'Escaldes comme référence vivante** : `133` jours sans match - je ne peux ni la prolonger ni l'effacer. |
| **L'ouverture des `2e` mi-temps d'Escaldes** (`4` buts marqués après le repos sur `4` matchs, `0` avant). | **Le `0 - 0` à la pause d'Escaldes** : ils ont encaissé au moins un but dans chacune de leurs `4` premières périodes - la porte ET du `0 - 0` ne peut pas s'appuyer sur eux. |

### C. Analyse Tactique

1. **Confrontation des structures** : aucune composition officielle, donc aucune structure certaine. Par son profil d'acteurs, Getafe défend en `5-3-2` bas et attaque par ses pistons, avec `Djené` en hub (`79` ballons par match) et une prédilection marquée pour la droite (`44 %` du dernier tiers en moyenne). Le plan probable d'Escaldes est un bloc regroupé, mais il n'est documenté nulle part dans le pack : aucune affirmation de système.
2. **Duels `1`-contre-`1` sur les ailes** : données incomplètes. Côté Getafe, `Andrés García` (`13` passes progressives et `4` courses progressives contre Lugano) et `Kiko` portent le couloir droit ; le pack ne donne aucune statistique de « dribbles subis » pour cette affiche. Côté Escaldes : `null`. Je m'arrête là plutôt que d'inventer.
3. **Partage exact des buts par phase de jeu (Getafe, `6` matchs UECL)** : en attaque, `7` buts - `5` dans le jeu courant (`71.4 %`) et `2` sur coups de pied arrêtés (`28.6 %`), `0` penalty, `0` csc. En défense, `11` buts - **`11` dans le jeu courant (`100 %`), `0` sur coup de pied arrêté, `0` penalty** : Getafe ne concède pas sur ballon arrêté, mais concède tout dans le jeu. Côté Escaldes, le fichier de phases ne contient aucun but ventilé (`0` dans chaque colonne) : partage `null`, non inventé.

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et Note de lisibilité (`/ 10`)

1. **Verrou `1` - Plancher et plafond de buts (test symétrique « Occasions ≠ Buts »)** :
   - **Getafe (plancher `1`, plafond `3`, central `2`)** : au moins `1` but est très soutenable (Sens B : Escaldes encaisse `8` buts en `4` matchs connus, sans cage inviolée, et Getafe crée `1.63` but attendu par match à domicile). Pourquoi pas `1` seul ? Parce que Getafe a produit `4.88` buts attendus en `3` réceptions UECL avec `11` grosses occasions en `6` et que son adversaire est d'un niveau inférieur - mais pourquoi pas `4` ou plus ? Parce que la finition de Getafe est en déficit (`7` buts pour `8.63`, `Satriano -2.3` sur la fenêtre, `0` but en `2` matchs) et que le gardien andorran est inconnu : je ne peux pas affirmer qu'il est faible. Le plafond `3` n'est donc pas `2` : `2` buts de Getafe est l'estimation médiane, `3` la variante si la finition se réveille.
   - **Escaldes (plancher `0`, plafond `1`, central `1`)** : pourquoi pas `0` ? Parce que Getafe n'a gardé aucune cage inviolée à domicile en UECL et que Soria est en déficit - je n'ai pas le droit d'effacer le but adverse sans preuve. Pourquoi pas `2` ? Parce que les `2` buts d'Escaldes sont venus contre Mornar (dont une fois sur `2` penaltys à la `90e`) et qu'ils n'ont rien marqué en `2` matchs contre Vaduz, le seul adversaire organisé - et parce qu'aucun but attendu collecté ne soutient un volume supérieur. Leur but probable vient d'un coup de pied arrêté ou d'une erreur de relance getafienne, pas d'un siège construit.
2. **Verrou `2` - Cohérence Mi-temps ↔ Fin** : couple retenu `1 - 0` à la pause puis `2 - 1` final, soit **`1 - 1` en `2e` mi-temps implicite**. Vérification : Getafe marque `2` buts en `1re` MT sur `3` réceptions (`1 - 1`, `1 - 3`, `0 - 0`) et `3` après le repos ; Escaldes encaisse `1` but par première période sur `4` matchs et marque tous ses buts après le repos (`4` en `2e` MT). Ce découpage respecte donc leur chronologie connue : Getafe perce avant la pause, puis les deux s'échangent un but après. Aucun plafond artificiel à `1` but par équipe en première période : `2 - 0` à la pause est possible si Getafe règle sa finition dès l'entame, mais aucun fait ne le soutient (Getafe n'a jamais mené `2 - 0` à la pause sur ses `3` réceptions).
3. **Confrontation avec la boussole statistique des scores (`2` passes obligatoires)** :
   - *Passe `1` (neutre, données pures du terrain du jour)* : `1re` MT `0.82 - 0.60` avec issue pause `37 % / 38 % / 25 %` et `0 - 0` à `26 %` ; match complet `2.07 - 1.56`, issue `49 % / 21 % / 30 %`, les deux équipes marquent `66 %`, `3+` buts `68 %`. Scores les plus probables en fin : `1 - 1` (`8 %`) et `2 - 1` (`8 %`).
   - *Passe `2` (ajustée au profil d'entame et au scénario)* : `2.00 - 1.60`, issue `47 % / 20 % / 33 %` ; `0 - 0` à la pause `26 %`, `3+` buts `68 %`, rythme inter-mi-temps « Moyenne (sensible à un but tardif de 1re MT) », `MT/Fin` dominant `V1 / V1` (`29 %`).
   - *Lecture critique obligatoire de l'écart* : les deux passes bougent à peine (`2.07` → `2.00`) car le profil d'entame « Équilibré vs Échantillon court » n'apporte aucun multiplicateur réel - cette boussole est donc surtout une projection des moyennes d'Escaldes sur `4` matchs de juillet. Je ne la traite pas comme une preuve, seulement comme un repère qui conforte l'ordre des scores (`V1` devant `V2`, match à buts). Elle suggère aussi que le `0 - 0` de pause isolé (`26 %`) ne dépasse chaque score exact que par effet optique : l'issue pause donne `37 %` à Getafe, pas un nul.
   - *Boussole corners* : `Piste 34` ne peut pas être croisée finement sans les colonnes corners par mi-temps (non fournies par ce bundle) ; je garde le repère théorique (mène à la pause = `-12 %` de corners en `2e` MT, mené = `+36 %`) à titre d'observation pure.
4. **Note A - Lisibilité du score et de l'issue (`/ 10`) : `5.0 / 10`** - le vainqueur est modérément lisible (écart de niveau réel mais aucun bilan UECL positif à domicile pour Getafe), et le score exact ne l'est pas du tout (chaque score ≤ `8 %` de probabilité). 
5. **Note B - Chance que la prédiction passe (`/ 10`) : `6.5 / 10`** sur l'événement **« Getafe marque au moins `2` buts »** :
   1. **Point de départ (mesuré)** : en fréquence habituelle, un receveur marque au plus `1` but dans `53 %` des cas (tableau de référence), donc `2+` ≈ `47 %`. La boussole donne Getafe à `2.07` buts attendus, ce qui place `2+` à environ `61 %` sous une loi de Poisson. Je pars entre les deux : `5.4 / 10`.
   2. **Causes du jour** : l'écart de niveau (Liga contre club andorran de `1re` division d'un micro-championnat) est réel mais non mesurable dans ce pack : `+0.6` ; la création réelle de Getafe à domicile (`1.63` but attendu par match, `11` grosses occasions en `6`) : `+0.4` ; Escaldes encaisse dans `100 %` de ses matchs connus (`8` buts en `4`) : `+0.4` ; la finition de Getafe en déficit (`-1.63` cumulé, `Satriano -2.3`) et Soria en déficit : `-0.4` ; l'urgence comptable (`1` point, `34e` sur `36`) : `+0.2`. Soit `+1.2` net.
   3. **Ce qui rend ce match irrégulier** : aucune composition officielle ni entraîneur d'Escaldes connu ; Escaldes n'a pas joué depuis `133` jours (son identité a pu changer) ; Getafe sort d'un `0 - 3` domestique et n'a gagné aucun de ses `4` derniers matchs européens. Ces inconnues ramènent vers le point de départ : `-0.1`.
   4. **Résultat** : `Chance estimée : 6.5 / 10` ; **Apport de notre lecture : +1.1**. Palier : `Lisible sous réserve` - en coupon, ce match exigerait la validation du onze officiel à H-1, et il reste de toute façon dans la branche d'analyse pure.

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
Getafe attaque d'entrée avec l'urgence d'une équipe à `1` point, pousse sur son côté droit et ouvre le score avant la pause, comme Escaldes l'a concédé dans chacune de ses `4` premières périodes connues - `1 - 0` à la mi-temps. Au retour des vestiaires, le scénario se déforme selon le score : si Getafe mène de deux buts tôt, Bordalás a tendance à verrouiller et à faire tourner (son `1er` changement moyen est précoce), ce qui ouvre des espaces derrière son bloc bas et permet à Escaldes d'inscrire son but de la `2e` période (`1 - 1` en seconde période) ; si Getafe reste à un but d'avance, il continue de pousser comme contre Lugano. Issue la plus probable : victoire de Getafe `2 - 1`.

### 2. Conclusion logique
Les principes prouvés convergent vers un match ouvert à buts avec un avantage Getafe modéré : Ligne 1 penche Getafe sur les buts mais pas sur la solidité, Ligne 4 relativise son mauvais bilan à domicile à cause d'un calendrier chargé (Lugano `6e`, Brighton `2e`), Ligne 5 alerte sur Soria et sur la finition getafienne, et Ligne 7 soutient un volume de corners Getafe tant que le score reste serré. En face, Escaldes n'apporte que `4` matchs de juillet, sans but attendu, sans gardien connu, sans composition - je ne peux rien établir de solide sur eux, ce qui limite la note. Les `5` visuels joueurs à surveiller ne listent d'ailleurs que des joueurs de Getafe : `Satriano` (top note, en déficit de finition), `Mayoral`, `Enes Ünal` (`+0.7` de finition), `Mojica` (`+0.9`) et `Djené` - aucun visuel ne documente un joueur d'Escaldes, ce qui dit à lui seul l'inégalité de la collecte.

### 3. Points de fragilité et angles morts
- **Escaldes est une boîte noire depuis `133` jours** : effectif, entraîneur, gardien, système - tout peut avoir changé depuis juillet, et leur niveau réel n'est pas mesurable dans le pack.
- **Aucune composition officielle** et un arbitre `null` : pas de lecture de la feuille de match, pas de croisement disciplinaire.
- **Getafe peut être plus faible que son nom ne le suggère** : `0` cage inviolée à domicile en UECL, `1` point en `6` matchs, gardien en déficit - le `5 - 7` à domicile n'est pas qu'un accident de calendrier.
- **Le `2 - 5` contre Lugano** est neutralisé dans mon appréciation mais reste dans l'échantillon : il montre à quel point cette équipe peut s'effondrer sur un match.
- **Identité de l'adversaire à confirmer à H-1** (Atlètic Escaldes ou Inter Club d'Escaldes selon la presse).

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués dans ces conditions exactes : Getafe l'emporte environ `6` fois, le nul arrive `2` fois, Escaldes `2` fois ; les deux équipes marquent environ `6` à `7` fois ; un match à `3` buts ou plus arrive `6` à `7` fois ; Getafe marque `2` buts ou plus environ `6` fois, `3` ou plus `2` à `3` fois.

---

## En bref (TL;DR)

1. **Scénario le plus probable** : Getafe prend le jeu à son compte et ouvre le score avant la pause, puis une seconde période plus ouverte partage les buts (`1 - 0` à la pause, `2 - 1` final).
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Avantage Getafe à la pause (1 - 0)`
   - **Score et issue finale** : `Victoire de Getafe (2 - 1)` - variante `3 - 1` si la finition de Getafe se réveille contre une défense andorrane (cause déjà écrite : déficit de finition `7` buts pour `8.63` attendus), variante `1 - 1` si Escaldes marque sur son seul temps fort et que Getafe reste muet (cause déjà écrite : `0` cage inviolée à domicile, Soria en déficit, `2` matchs sans marquer).
   - **`MT / Fin`** : `V1 / V1` - **`1re MT / 2e MT` séparées** : `V1 / X` (`1 - 0` puis `1 - 1`).
   - **Lisibilité du rythme inter-mi-temps** : `Moyenne` - le contraste n'est pas franc, un but tardif de première période suffit à tout basculer.
   - **Rythme corners (observation pure)** : `MT / Fin` indicatif pour Getafe ; si Getafe mène à la pause, attendre une baisse de ses corners et une hausse de ceux d'Escaldes après le repos (audit `1 082` matchs : `-12 %` pour le meneur, `+36 %` pour le mené).
3. **Prédiction causale la plus probable** : **Condition et cause** - Getafe crée `1.63` but attendu par match à domicile en UECL (`4.88` en `3`) face à l'équipe qui a encaissé `8` buts en `4` matchs connus sans jamais garder sa cage inviolée et qui n'a pas rejoué depuis `133` jours, avec en plus une urgence comptable maximale (`1` point, `34e` sur `36`). **Conséquence** : `Getafe marque au moins 2 buts` (plancher `1`, plafond `3` - pas de cage inviolée andorrane démontrable, mais une finition getafienne encore fragile).
4. **Double notation** : **Note A (lisibilité du score et de l'issue) : `5.0 / 10`** · **Note B (chance que la prédiction passe) : `6.5 / 10` - `Lisible sous réserve`**, apport `+1.1` sur un point de départ à `5.4`.

[Mise à jour `acteurs/` non effectuée : à la charge du coordinateur (consigne de rédaction du `10/12/2026`).]

[SubQ Savant 1.4 Free — OpenCode]
