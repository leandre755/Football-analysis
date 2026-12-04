# Supplément daté — scénarios réécrits sur les onzes officiels (`#02` et `#03`, jeudi `03/12/2026`)

> **Nature du document** : supplément de réécriture, pas une fiche d'origine. Les fiches [`02_al_shabab_vs_al_ettifaq.md`](../jeudi_2026_12_03_prematch_v3/02_al_shabab_vs_al_ettifaq.md) et [`03_al_taawoun_vs_abha.md`](../jeudi_2026_12_03_prematch_v3/03_al_taawoun_vs_abha.md) **restent intactes**, conformément à la règle du `03/12/2026` (« quand une condition change, on réécrit le scénario, la prédiction et la note dans un supplément daté »).
>
> **Coupure d'information** : `jeudi 3 décembre 2026`, `14 h 39 min 58 s` UTC — instant exact où les deux blocs de composition sont passés en `lineupType: standard` (`source: optaSdapi`). **Aucune donnée de match n'est entrée dans ce document** : ni score, ni statistique en cours, ni événement. Les scripts de collecte n'ont lu que le bloc `content.lineup`.
>
> **Statut de validité** : les deux matchs partaient à `14 h 40` et `14 h 45` UTC ; le supplément est donc écrit **après** le coup d'envoi. Il ne peut pas être scellé comme prédiction pré-match et **reste hors coupon** pour deux raisons cumulées : (a) côté paliers, le `#02` est à `6,5 / 10` (`piégeux / partagé`, interdit de coupon) et le `#03` à `7,0 / 10`, or la règle du `03/12/2026` interdit de valider un `7,0–7,5 / 10` en `H-1` sur une compétition à couverture réduite, puisque le onze n'y arrive qu'au coup d'envoi ; (b) un coupon se construit avant le départ, pas après.
>
> **Double-Aveugle** : analyse sportive pure, `0` cote, `0` référence au marché, `0` conseil de pari.

## 0. Ce que les onzes changent, en une phrase par match

- **`#02` Al Shabab – Al-Ettifaq** : le onze **confirme** le scénario de la fiche (entame locale tranchante, réaction visiteuse après le repos, `1 - 1` central) mais **corrige son mécanisme tactique** — Al-Ettifaq n'a ni trois centraux ni deux attaquants, et Al Shabab joue avec un seul récupérateur de métier, `Thomas Partey` étant sur le banc. La conséquence prédite ne change pas ; elle change de base.
- **`#03` Al-Taawoun - Abha** : le onze **invalide la prémisse** de la fiche (Abha n'est pas amputée : `Diallo` et `Al Shamrani` débutent, `Fekir` est sur le banc) et **ouvre un vrai levier** qui n'existait pas avant : deux blocs bas, un seul avant-centre de chaque côté, deux attaques qui ne marquent presque plus. Le `PASSE TON TOUR` tombe non pas parce que le match devient lisible dans son issue, mais parce qu'un événement précis le devient : **moins de 2,5 buts**, c'est-à-dire deux buts au maximum.

### Note de forme — les libellés de dispositif ne sont pas stables après le coup d'envoi

Le même bloc `content.lineup`, relu en direct après le coup d'envoi, donnait des **libellés différents** pour les mêmes onze joueurs : Al-Ettifaq `4-4-1-1` → `4-2-3-1`, Al-Taawoun `5-4-1` → `4-4-2` (`El Bahraoui` passant de piston à second attaquant), Abha `4-5-1` → `3-4-1-2` (`N'Koudou` en meneur, `Gory` en second attaquant). La liste des onze joueurs, elle, n'a pas bougé.

Conséquence de méthode : dans ce supplément, **aucune analyse ne repose sur le libellé chiffré seul**. Je décris ce qui est stable — le nombre de joueurs par ligne sur la feuille officielle, la présence d'un seul avant-centre, l'identité des titulaires — et je signale la lecture alternative quand elle change le mécanisme. Les positions `positionId` du fournisseur ne permettent pas non plus d'affirmer un côté physique (gauche/droite) fiable ; je m'abstiens donc de nommer le couloir d'un joueur.

---

# `#02` Al Shabab — Al-Ettifaq (`14 h 40` UTC) — scénario réécrit

- **Compétition** : Saudi Pro League (`14e` journée) — contrôle d'éligibilité validé (`12` matchs joués par Al Shabab dont `7` à domicile, `13` matchs joués par Al-Ettifaq dont `6` à l'extérieur).
- **Date et coup d'envoi** : jeudi `3 décembre 2026` à `14 h 40` UTC (`17 h 40` heure locale à Riyad).
- **Stade, météo et arbitre** :
  - *Enceinte* : SHG Arena, Riyad (`13 537` places, pelouse naturelle).
  - *Météo horaire au coup d'envoi* : `21.6 °C`, temps sec (`0.0` millimètre), vent de `13.0` kilomètres par heure avec rafales à `33.8` (aucun frein majeur).
  - *Arbitre* : toujours `null` dans la source — aucune activation de la `Piste 8`, aucune lecture disciplinaire possible.
- **État des groupes et compositions (`H-1` officiel, relevé à `14 h 39 min 58 s`)** :
  - **Al Shabab (`Thomas Letsch`, `4-4-2`)** : `Diaw` ; `Al Hawsawi`, `Al Shwirekh`, `Al Bulayhi`, `Al Anazi` ; `Podence`, `Brownhill`, `Adli`, `Carrasco` ; `Roger Martínez`, `Ricardo Mathias`. Banc : `Al Mahasnah`, `Al Thani`, `Makki`, `Sultan`, `Al Asmari`, `Al Nashri`, **`Partey`**, `Hammami`, `Matuq`. Forfaits confirmés : `Hurbush`, `Rayane Messi` (côté visiteur).
  - **Al-Ettifaq (`Arthur Papas`, `4-2-3-1` — libellé `4-4-1-1` sur la feuille officielle, même onze)** : `Rodák` ; `Khateeb`, `Pedro Henrique`, `Hendry`, `Al Otaibi` ; `Kanté`, `Duda` ; `Celina`, `Medrán`, `Al Ghannam` ; `Harun`. Banc : `Wafi Sharif`, `Al Harbi`, `Tambakti`, `Sibyani`, `Shammari`, `Hawsawi`, `Al Madani`, `Al Salem`, `Al Ghamdi`.
- **Lecture immédiate des effectifs (contributions = buts + passes décisives sur la saison, onglet `Top rated`)** : **quatre défenseurs et un seul avant-centre** chez le visiteur, avec ses créateurs derrière lui (`Celina` `4` contributions, `Medrán` `1`) ; chez l'hôte, **cinq profils offensifs** (`Mathias` `5`, `Carrasco` `4`, `Roger Martínez` `3`, `Brownhill` `3`, `Adli` `2` et `3.6` de buts attendus) autour d'un **seul récupérateur de métier** (`Brownhill`), `Partey` étant laissé au repos.
- **Planches visuelles et fiches inspectées** :
  - Statistiques et faits : [`Faits et tendances`](../jeudi_2026_12_03_prematch_v3/planches/02_al_shabab_vs_al_ettifaq_01_faits_et_tendances.png) · [`Stats Al Shabab (dom.)`](../jeudi_2026_12_03_prematch_v3/planches/02_al_shabab_vs_al_ettifaq_02_stats_domicile.png) · [`Stats Al-Ettifaq (ext.)`](../jeudi_2026_12_03_prematch_v3/planches/02_al_shabab_vs_al_ettifaq_03_stats_exterieur.png)
  - Courbes de pression : [`Al Shabab`](../jeudi_2026_12_03_prematch_v3/planches/02_al_shabab_vs_al_ettifaq_04_pression_domicile.png) · [`Al-Ettifaq`](../jeudi_2026_12_03_prematch_v3/planches/02_al_shabab_vs_al_ettifaq_05_pression_exterieur.png)
  - Boussole & indice : [`Boussole des scores`](../jeudi_2026_12_03_prematch_v3/planches/02_al_shabab_vs_al_ettifaq_06_boussole_scores.png) · [`Indice d'écart de niveau`](../jeudi_2026_12_03_prematch_v3/planches/02_al_shabab_vs_al_ettifaq_07_indice_niveau.png)
  - Réseaux de passes : [`Al Shabab M-1`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_shabab/M-1_1000021469.png) · [`M-2`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_shabab/M-2_5970195.png) · [`M-3`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_shabab/M-3_5970173.png) · [`M-4`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_shabab/M-4_5970169.png) · [`M-5`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_shabab/M-5_5970152.png) · [`moyenne 6 matchs`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_shabab/moyenne_6_matchs.png) — côté visiteur : [`Al-Ettifaq M-1`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_ettifaq/M-1_1000021470.png) · [`M-2`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_ettifaq/M-2_5970196.png) · [`M-3`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_ettifaq/M-3_5970176.png) · [`M-4`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_ettifaq/M-4_5970164.png) · [`M-5`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_ettifaq/M-5_5970161.png) · [`moyenne 6 matchs`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_ettifaq/moyenne_6_matchs.png)
  - Joueurs à surveiller (`5` visuels) : [`Top notes`](../jeudi_2026_12_03_prematch_v3/players_to_watch/02_al_shabab_vs_al_ettifaq/1_top_rated.png) · [`Dynamique`](../jeudi_2026_12_03_prematch_v3/players_to_watch/02_al_shabab_vs_al_ettifaq/2_trending.png) · [`Surperformance`](../jeudi_2026_12_03_prematch_v3/players_to_watch/02_al_shabab_vs_al_ettifaq/3_overperformers.png) · [`Sous-performance`](../jeudi_2026_12_03_prematch_v3/players_to_watch/02_al_shabab_vs_al_ettifaq/4_underperformers.png) · [`Créateurs`](../jeudi_2026_12_03_prematch_v3/players_to_watch/02_al_shabab_vs_al_ettifaq/5_chance_creators.png)
  - Pack tactique : [`Pack 5 onglets`](../jeudi_2026_12_03_prematch_v3/data_prematch/bundles/02_al_shabab_vs_al_ettifaq.md)

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur
- **État du signal** : `Contraste net entre une entame locale dominatrice et une seconde période visiteuse, mais avec un frein nouveau : un seul attaquant côté Al-Ettifaq`
- **Preuve factuelle** :
  - **Al Shabab à domicile (`7` matchs)** : `2 - 3 - 2` (`15 : 11`, `2.14` marqués / `1.57` encaissés), `57 %` de matchs avec buts des deux équipes, `29 %` de cages inviolées. Distribution des buts **marqués** : `0` × 2, `1` × 1, `2` × 1, `3+` × 3 ; **encaissés** : `0` × 2, `1` × 1, `2` × 2, `3+` × 2. En `1re` mi-temps : `3 - 4 - 0`, `10 : 5`, `71 %` de premières périodes marquées, et ses **trois dernières** à `2 - 0`, `2 - 1`, `3 - 1`. En `2e` mi-temps : `5 : 6`, avec deux nuls `2 - 2` et `3 - 3` après avoir mené.
  - **Al-Ettifaq à l'extérieur (`6` matchs)** : `4 - 2 - 0` (`10 : 4`, `0 %` de défaite, `67 %` de cages inviolées, `0 %` sans marquer). Distribution des buts **marqués** : `0` × 0, `1` × 4, `2` × 0, `3+` × 2 ; **encaissés** : `0` × 4, `1` × 1, `2` × 0, `3+` × 1. En `1re` mi-temps : `1 - 3 - 2`, `2 : 3`, `50 %` de `0 - 0`. En `2e` mi-temps : `8 : 1`, `100 %` de périodes marquées.
  - **Lecture des distributions** : les deux profils sont asymétriques — Al Shabab marque `3+` fois dans `3` de ses `7` réceptions (le `6 - 1` pèse lourd), mais il a été muet `2` fois ; Al-Ettifaq n'a **jamais** marqué exactement `2` buts dehors : `1` but dans `4` voyages, `3` buts dans les `2` autres. Le plafond visiteur de `2` buts ne vient donc pas de son histoire — il a atteint `3` deux fois — mais du retour à la moyenne attendu sur ces deux `3 - 0` et `3 - 3` adossés à `0.85` et `1.26` buts attendus.

### Ligne 2 — Forme récente (`6` derniers matchs de Saudi Pro League)
- **État du signal** : `Al Shabab en pleine confiance offensive, Al-Ettifaq irrégulier`
- **Preuve factuelle** : le pack fournit `5` matchs par équipe, pas `6` ; le `6e` n'est pas disponible et je l'indique au lieu de l'inventer. Al Shabab : `3 - 0` Al-Taawoun (`11/10`), `2 - 2` Al-Faisaly (`19/10`), `3 - 1` à Al Fateh (`22/10`), `6 - 1` Al Ahli (`30/10`), `1 - 0` à Abha (`26/11`), soit `4` victoires et `1` nul, avec `2.37` à `4.25` buts attendus sur ses `3` dernières victoires. Al-Ettifaq : `1 - 0` à Neom (`17/10`), `1 - 4` Al Ittihad (`20/10`), `3 - 0` à Al Kholood (`24/10`), `1 - 1` à Al-Taawoun (`31/10`), `1 - 3` Al Hilal (`28/11`), soit `2` victoires, `1` nul, `2` défaites — ses deux revers à domicile, ses deux succès à l'extérieur.

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : `100 %` des chiffres proviennent de la Saudi Pro League (`12` et `13` journées), aucune coupe, aucun autre championnat.

### Ligne 4 — Pondération des buts selon l'adversaire
- **État du signal** : `Signal nuancé : le 6 - 1 contre Al Ahli est hors norme, la série extérieure d'Al-Ettifaq est cliniquement surévaluée`
- **Preuve factuelle** :
  - *Réceptions d'Al Shabab* : Al Qadsiah (`2e`, `1 - 3`), Al Riyadh (`12e`, `3 - 3`), Al Hilal (`1er`, `0 - 2`), Al-Fayha (`13e`, `0 - 0`), Al-Taawoun (`17e`, `3 - 0`), Al-Faisaly (`14e`, `2 - 2`), Al Ahli (`4e`, `6 - 1`, `4.25` attendus, **neutralisé avant moyenne**). Contre les `1er` et `2e`, Al Shabab a perdu ; contre le milieu et le bas de tableau, il marque abondamment mais encaisse aussi.
  - *Déplacements d'Al-Ettifaq* : Al Fateh (`16e`, `1 - 0`), Abha (`18e`, `1 - 0`), Al Qadsiah (`2e`, `3 - 3`, `0.85` attendu pour `3` buts), Neom SC (`6e`, `1 - 0`), Al Kholood (`11e`, `3 - 0`), Al-Taawoun (`17e`, `1 - 1`). Cinq des six voyages ciblaient des équipes classées `6e` à `18e` : la série est réelle mais bâtie contre le bas de tableau.

### Ligne 5 — Détection des scores récents trompeurs
- **État du signal** : `Alerte sur la finition extérieure d'Al-Ettifaq, création locale authentique`
- **Preuve factuelle** : Al-Ettifaq a marqué `10` buts pour `7.37` attendus sur `6` déplacements (`0.14` attendu pour `1 - 0` à Neom, `0.85` pour `3 - 3` à Al Qadsiah, `1.26` pour `3 - 0` à Al Kholood) : c'est un surrégime de finition, donc un facteur de **baisse** attendue, pas un acquis. En face, la création d'Al Shabab (`4.25`, `3.20`, `2.37`) est réelle.

### Ligne 6 — Lecture réelle de la feuille de match (`H-1` officiel)
- **État du signal** : `Favorable à « les deux équipes marquent » : tous les buteurs et créateurs démarrent des deux côtés, mais un seul récupérateur chez l'hôte`
- **Preuve factuelle** :
  - **Al Shabab** : le secteur offensif est au complet, et ce sont exactement les hommes qui contribuent le plus cette saison (`Mathias` `5` buts ou passes, `Carrasco` `4`, `Roger Martínez` `3`, `Brownhill` `3`, `Adli` `2` avec `3.6` de buts attendus — onglet `Top rated`). En revanche `Brownhill` est le **seul récupérateur de métier** devant la défense, `Partey` étant sur le banc : c'est exactement le mécanisme de déséquilibre de la `Piste 22` (empilement de profils offensifs, sentinelle au repos), et il pousse le match vers l'ouverture, pas vers le verrouillage.
  - **Al-Ettifaq** : quatre derrière, double pivot `Kanté`–`Duda`, trois créateurs (`Celina` `4` contributions, `Medrán` `1`, `Al Ghannam`) derrière **`Harun`, seul avant-centre** — aucun second attaquant, et aucune référence de buts individuelle établie dans nos données. Aucun buteur ni créateur clé au banc.
  - **Contrôle `H-1` bilatéral exigé depuis le `02/12` pour « les deux équipes marquent »** : les créateurs/finisseurs obligatoires sont nommés des deux côtés et **aucun** ne démarre sur le banc. Le filtre est franchi, mais il est franchi de justesse côté visiteur : le seul avant-centre est un jeune joueur sans historique de buts dans nos données, et c'est lui qui doit convertir.

### Ligne 7 — Production de corners
- **État du signal** : `Neutre sur les moyennes, hausse plausible côté local avec le bloc adverse`
- **Preuve factuelle** : Al Shabab obtient `5.6` corners chez lui (`5.4` concédés), Al-Ettifaq `5.5` dehors (`4.3` concédés). Aucune asymétrie franche, mais cinq profils offensifs locaux contre un bloc à quatre et deux récupérateurs créent le profil « siège + entonnoir à centres » de la `Piste 16`. Repère d'observation pure (`Piste 34`), sans aucun usage en prédiction.

## 2. Pistes à l'essai appliquées

- **`Piste 5` — Fatigue** : `167.6` heures de repos pour Al Shabab (dernier match le `26/11`) contre `120.3` heures pour Al-Ettifaq (battu `1 - 3` par Al Hilal le `28/11`). Les deux sont au-dessus du seuil critique ; avantage marginal à l'hôte. **Ventilation ligne par ligne non disponible** : le pack ne fournit pas les minutes agrégées par ligne sur les `6` derniers matchs, et je ne remplace pas cette mesure par une supposition. Le seul fait vérifiable est le total d'heures, identique pour les quatre lignes de chaque équipe.
- **`Piste 8` — Arbitre et météo** : météo neutre, **arbitre `null`** → aucun signal activable, et un point de fragilité assumé sur les penaltys.
- **`Piste 14` — Presse locale datée** : `Arthur Papas` déclarait le `26/11/2026` (`ysscores.com`) ne jamais modifier son approche selon l'adversaire. Le onze du jour le contredit partiellement : il abandonne la défense à trois et le second attaquant pour un double pivot et un seul avant-centre.
- **`Piste 16` — Mutation en bloc bas et entonnoir à centres** : **activation partielle**. Le mécanisme écrit (`4-2-3-1` qui s'encastre en `5-4-1`) ne s'applique pas tel quel, mais le double pivot devant une ligne de quatre produit le même verrou axial : il ferme les demi-espaces et pousse Al Shabab vers les centres. À surveiller : si Al Shabab ouvre le score tôt, Al-Ettifaq reculera et le volume de centres locaux montera.
- **`Piste 19` — Mentalité selon le score** : Al Shabab à domicile encaisse `5 : 6` après le repos et a concédé deux nuls (`2 - 2`, `3 - 3`) en menant à la pause → profil `3` (relâchement en avance) documenté. Al-Ettifaq marque dans `100 %` de ses secondes périodes extérieures : c'est le moteur exact du retour visiteur.
- **`Piste 21b` — Finition tir par tir** : Al-Ettifaq en surrégime à l'extérieur (`10` buts pour `7.37` attendus) → retour à la moyenne probable, donc un but visiteur **moins** certain qu'il n'y paraît. Al Shabab : `1 - 0` à Abha en `M-1` pour `2.37` attendus et `7` grosses occasions — création supérieure à la finition, ce qui plaide pour `1` but plutôt que `2`.
- **`Piste 22` — Stabilité des associations** : première apparition de l'association `Brownhill`–`Adli` + `Carrasco` avec `Partey` au repos. Le onze n'est pas un onze de rotation classique : c'est un choix de déséquilibre assumé vers l'attaque, donc une source d'ouverture du jeu et un risque de transition.
- **`Piste 29` — Régime d'entame** : Al Shabab est `Sprinter` (`10 : 5` et `71 %` de premières périodes marquées, `7 : 1` au premier but) ; Al-Ettifaq est `Verrou frais` dehors (`50 %` de `0 - 0` à la pause, `2 : 3` seulement). **Conjonction `ET` du `0 - 0` non réunie, mais pas impossible** : Al Shabab a marqué dans `5` de ses `7` réceptions ; les `2` rencontres où il est resté muet sont Al-Fayha (`0 - 0`) et Al Hilal (`0 - 2`), dont nous n'avons pas le détail de la mi-temps. Le `0 - 0` à la pause reste donc un scénario secondaire, pas une impossibilité.
- **`Piste 32` — Couloir fort contre couloir poreux** : **non activable**. Al Shabab attaque à `52 %` par un couloir, mais nous n'avons pas de mesure de porosité par couloir pour Al-Ettifaq ; nommer un côté serait une invention.
- **`Piste 34` — Rythme des corners** : repère d'observation pure, sans usage en coupon (voir `Ligne 7`).

## 3. Audit des `5` derniers matchs, dynamiques et analyse tactique

### A. Décryptage concret des `5` derniers matchs
- **Al Shabab (`4` V, `1` N, `0` D)** : `M-1` (`26/11` à Abha `1 - 0`, `2.37` attendus, `7` grosses occasions — création très supérieure au score) ; `M-2` (`30/10` vs Al Ahli `6 - 1`, `3 - 1` MT, `4.25` attendus) ; `M-3` (`22/10` à Al Fateh `3 - 1`, `2 - 1` MT, `9` grosses occasions) ; `M-4` (`19/10` vs Al-Faisaly `2 - 2`, `2 - 1` MT) ; `M-5` (`11/10` vs Al-Taawoun `3 - 0`, `2 - 0` MT).
- **Al-Ettifaq (`2` V, `1` N, `2` D)** : `M-1` (`28/11` vs Al Hilal `1 - 3`, `1 - 1` MT, `0.38` attendu seulement) ; `M-2` (`31/10` à Al-Taawoun `1 - 1`, `0 - 1` MT, `2.08` attendus, `10` corners) ; `M-3` (`24/10` à Al Kholood `3 - 0`, `1 - 0` MT) ; `M-4` (`20/10` vs Al Ittihad `1 - 4`, `1 - 1` MT) ; `M-5` (`17/10` à Neom SC `1 - 0`, `0 - 0` MT, `0.14` attendu).

### B. Tri explicite des dynamiques

| Dynamiques qui CONTINUENT | Dynamiques qui S'ARRÊTENT |
|---|---|
| **L'entame forte d'Al Shabab à domicile** (`10 : 5` en `1re` MT, trois dernières premières périodes à `2+` buts) : cinq profils offensifs démarrent, la cause est intacte. | **Le `67 %` de cages inviolées d'Al-Ettifaq dehors**, bâti contre Abha, Al Fateh, Neom et Al Kholood (`6e` à `18e`), est directement exposé à une attaque à `2.14` buts par réception. |
| **La capacité d'Al-Ettifaq à marquer après la pause dehors** (`100 %` de secondes périodes marquées) : ses trois créateurs démarrent tous. | **L'idée d'un Al-Ettifaq à deux attaquants et trois centraux** : elle disparaît avec le onze réel, et avec elle toute la lecture « pistons ». |
| | **Le surrégime de finition extérieur** (`10` buts pour `7.37` attendus) : c'est précisément la statistique que le retour à la moyenne attaque. |

### C. Analyse tactique

1. **Confrontation des structures (`4-4-2` contre `4-2-3-1`, libellé officiel `4-4-1-1`)** : Al Shabab joue direct et vertical à deux pointes, avec `Brownhill` seul devant la défense et `Adli` en relayeur ; le risque est double — prendre le milieu à revers en transition, et laisser `Adli` couvrir seul les remontées de `Medrán`. Al-Ettifaq défend à quatre avec un double pivot, `Celina` et `Al Ghannam` dans les demi-espaces et `Medrán` entre les lignes : c'est un bloc médian compact, pas une défense à trois qui monte sur les pistons.
2. **Duels `1`-contre-`1` sur les ailes** : Al Shabab concentre `52 %` de son dernier tiers d'un côté (`26 %` de l'autre) ; face à une ligne de quatre, ce couloir est défendu par **un latéral et un ailier**, pas par un piston — les duels se jouent plus bas, avec un risque de double marquage sur l'excentré local. Al-Ettifaq attaque à `44 %` d'un côté contre `32 %` de l'autre, avec des latéraux qui montent moins haut qu'un piston : sa progression passera davantage par `Celina` et `Medrán` entre les lignes que par des débordements répétés.
3. **Partage exact des buts par phase de jeu** :
   - *Al Shabab* : `21` buts, `12` dans le jeu courant (`57.1 %`), `5` sur coups de pied arrêtés (`23.8 %`), `3` penaltys (`14.3 %`), `1` csc (`4.8 %`) ; encaissés `15` : `11` jeu courant (`73.3 %`), `2` CPA (`13.3 %`), `2` penaltys (`13.3 %`).
   - *Al-Ettifaq* : `19` buts, `10` dans le jeu courant (`52.6 %`), `5` sur coups de pied arrêtés (`26.3 %`), `3` penaltys (`15.8 %`), `1` csc (`5.3 %`) ; encaissés `20` : `15` jeu courant (`75.0 %`), `3` CPA (`15.0 %`), `2` penaltys (`10.0 %`).
   - *Lecture* : `26 %` des buts d'Al-Ettifaq viennent de coups de pied arrêtés, sans arbitre connu pour juger la propension aux penaltys : c'est un chemin de but qui ne dépend ni du nombre d'attaquants ni du bloc, et qui soutient « les deux marquent » même avec un seul avant-centre.

## 4. Garde-fou, Verrous `1` et `2`, Boussole et double notation

1. **Verrou `1` — Plancher et plafond de buts (`Occasions ≠ Buts`, dans les deux sens)** :
   - **Al Shabab (plancher `1`, plafond `2`)** : plancher solide — `71 %` de premières périodes marquées à domicile, cinq profils offensifs titulaires, et même son match le plus pauvre (`M-1` à Abha) finit avec un but. Plafond à `2` plutôt qu'à `3` : `M-1` montre `1` but pour `2.37` attendus et `7` grosses occasions, et Al-Ettifaq a gardé `4` cages inviolées sur `6` voyages.
   - **Al-Ettifaq (plancher `1`, plafond `1` à `2`)** : plancher `1` parce qu'il a marqué dans `100 %` de ses déplacements, que ses créateurs démarrent et que `26 %` de ses buts viennent de coups de pied arrêtés. Plafond `1` à `2` parce que le surrégime de finition (`10` pour `7.37` attendus) ne se répète pas mécaniquement, qu'il n'a **jamais** marqué deux buts dehors cette saison (`1` but dans `4` voyages, `3` buts dans les `2` autres) et qu'il n'a qu'un avant-centre.
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin (`Score 2e MT = Final − MT`)** :
   - Retenu : **`1 - 0` à la pause, `0 - 1` en seconde période, `1 - 1` final**. Chaque but est placé dans la bonne période : Al Shabab marque `10 : 5` avant le repos et cède `5 : 6` après ; Al-Ettifaq marque `2 : 3` avant le repos et `8 : 1` après. La variante `2 - 1` place le second but local avant la pause et un but visiteur après (cohérent), pas l'inverse.
   - Interdit ici : `1 - 0` MT puis `3 - 1` final — non pas à cause du placement des buts, mais parce que `3 - 1` donne `3` buts à Al Shabab alors que son plafond est fixé à `2` (voir Verrou `1`). Le `6 - 1` contre Al Ahli, avec `3 - 1` à la pause, montre au contraire que deux buts locaux après le repos ne sont pas contre leur profil. Le `0 - 0` à la pause n'est **pas** interdit : il reste un scénario secondaire, comme écrit en `Piste 29`.
3. **Boussole statistique (`2` passes, reprises de la fiche d'origine, entrées inchangées)** :
   - *Passe `1` (neutre)* : `0.95 - 0.50` MT (`V1` `44 %`, `0 - 0` `25 %`), `1.51 - 1.57` final (`37 % / 23 % / 39 %`, **les deux marquent `59 %`**, `3+` buts `58 %`).
   - *Passe `2` (ajustée au profil d'entame)* : `1.12 - 0.55` MT (`V1` `49 %`, `1 - 0` `21 %`), `1.75 - 1.55` final (`43 % / 21 % / 36 %`, **les deux marquent `59 %`**, `3+` buts `62 %`).
   - *Relecture causale avec le onze (jugement, pas une sortie de script)* : l'attendu visiteur baisse d'environ `0,3` but (un seul avant-centre, surrégime de finition à corriger), l'attendu local reste stable (cinq profils offensifs mais un seul récupérateur) → ordre de grandeur `1,7 - 1,25` en fin de match, « les deux marquent » toujours autour de `58 %`, `3+` buts autour de `55 %`. Aucune conclusion ne dépend de ces décimales.
   - *Visuels* : [`Boussole des scores`](../jeudi_2026_12_03_prematch_v3/planches/02_al_shabab_vs_al_ettifaq_06_boussole_scores.png) · [`Indice d'écart de niveau`](../jeudi_2026_12_03_prematch_v3/planches/02_al_shabab_vs_al_ettifaq_07_indice_niveau.png)
4. **Double notation (`/ 10`)** :
   - **Note A — lisibilité du score et de l'issue : `5.5 / 10`** (inchangée). Le vainqueur reste ouvert (`43 % / 21 % / 36 %`) et le score exact dispersé ; l'écart entre `1 - 1`, `2 - 1` et `1 - 2` n'est pas tranché.
   - **Note B — fiabilité de la prédiction causale (« les deux équipes marquent ») : `6.5 / 10`** (`1.5 + 1.5 + 1.0 + 1.0 + 1.5`) :
     1. *Terrain + `5` derniers* : **`1.5 / 2`** — Al Shabab marque dans `71 %` de ses premières périodes à domicile, Al-Ettifaq dans `100 %` de ses déplacements ; le contre-signal est réel (`67 %` de cages inviolées dehors), donc pas `2.0`.
     2. *Effectifs et fraîcheur* : **`1.5 / 2`** — onzes officiels connus, **aucun buteur ni créateur clé au banc des deux côtés**, `+47` heures de repos pour l'hôte, aucune fatigue européenne. Le demi-point manquant n'est pas une formalité : c'est la ligne qui doit concrétiser l'événement qui est la plus faible du onze visiteur, avec `Harun` seul devant et aucune référence de buts établie dans nos données. Le `H-1` connu ne fait donc pas monter la note : il remplace une inconnue par une faiblesse identifiée.
     3. *Tactique et conditions* : **`1.0 / 2`** — le double pivot et la ligne de quatre ferment l'axe et peuvent affamer la création centrale locale ; **arbitre `null`**, donc aucun contrôle sur les penaltys alors que `26 %` des buts visiteurs viennent de coups de pied arrêtés.
     4. *Gardiens et finition* : **`1.0 / 2`** — `Rodák` n'est pas en crise, et le surrégime extérieur d'Al-Ettifaq (`10` pour `7.37`) est un facteur de baisse, pas de hausse.
     5. *Couverture des variantes et vitesse* : **`1.5 / 2`** — l'événement couvre `1 - 1`, `2 - 1`, `1 - 2`, `2 - 2` et se valide dès que les deux équipes ont marqué ; il est tué par un `2 - 0` ou un `0 - 0`.
   - **Statut** : `6.5 / 10` = `Piégeux / partagé`, **interdit de coupon**. La note ne bouge pas par rapport à la fiche d'origine, mais sa justification change : ce n'est plus « le `H-1` est inconnu », c'est « le seul avant-centre visiteur n'a aucune référence de buts établie dans nos données ». À cela s'ajoute que le match était déjà parti à l'écriture de ce supplément.

## 5. Synthèse finale

### 1. Scénario probable du match
Al Shabab presse haut dès les premières minutes avec cinq profils offensifs et trouve la faille avant la pause (`1 - 0`), malgré un double pivot visiteur qui ferme l'axe et une première période extérieure plutôt fermée (`2 : 3` sur `6` matchs). Au retour des vestiaires, le profil inverse s'installe : les locaux reculent (`5 : 6` en secondes périodes à domicile, deux nuls concédés après avoir mené) et Al-Ettifaq, qui marque dans `100 %` de ses secondes périodes dehors, égalise par `Medrán`, `Celina` ou un coup de pied arrêté. L'entrée probable de `Partey` est le seul frein à ce retour.

### 2. Conclusion logique
La structure réelle change la manière, pas la conséquence : un hôte à cinq profils offensifs et un seul récupérateur, un visiteur à trois créateurs derrière un avant-centre unique, et un `H-1` bilatéral qui nomme enfin les créateurs des deux camps — tout pousse vers un match où les deux équipes marquent. Les `5` visuels « Joueurs à surveiller » le confirment sans le durcir : sur les `5` derniers matchs, `Adli` crée le plus (`2.1` de passes attendues) et `Carrasco` convertit (`4` buts, `+2.0`), mais `Roger Martínez` est froid (`1` but, `−1.8`) et `Brownhill` n'a aucune passe décisive ; côté visiteur, `Celina` délivre (`2` passes décisives, `+1.2`) et `Al Ghannam` surperforme (`2` buts, `+1.7`), mais `Duda` et `Kanté` restent à `0` but. Création réelle des deux côtés, finition fragile des deux côtés — [`Top notes`](../jeudi_2026_12_03_prematch_v3/players_to_watch/02_al_shabab_vs_al_ettifaq/1_top_rated.png) · [`Dynamique`](../jeudi_2026_12_03_prematch_v3/players_to_watch/02_al_shabab_vs_al_ettifaq/2_trending.png) · [`Surperformance`](../jeudi_2026_12_03_prematch_v3/players_to_watch/02_al_shabab_vs_al_ettifaq/3_overperformers.png) · [`Sous-performance`](../jeudi_2026_12_03_prematch_v3/players_to_watch/02_al_shabab_vs_al_ettifaq/4_underperformers.png) · [`Créateurs`](../jeudi_2026_12_03_prematch_v3/players_to_watch/02_al_shabab_vs_al_ettifaq/5_chance_creators.png). Le surrégime de finition visiteur, le `67 %` de cages inviolées dehors et un seul avant-centre, sans référence de buts établie dans nos données, empêchent d'en faire une lecture confortable : `6.5 / 10`, piégeux / partagé, interdit de coupon.

### 3. Points de fragilité et angles morts
- **`Partey` sur le banc** : un seul récupérateur de métier, et une association `Brownhill`–`Adli` vue pour la première fois dans ce format — la `Piste 22` est une piste, pas une preuve.
- **Le `67 %` de cages inviolées d'Al-Ettifaq dehors** : si Al Shabab bute comme à Abha (`1` but pour `2.37` attendus), le `1 - 0` tient et « les deux marquent » tombe.
- **Arbitre `null`** : aucune lecture des penaltys, alors que `14,3 %` et `15,8 %` des buts des deux équipes viennent de penaltys.
- **Un seul avant-centre visiteur, `Harun`, `20` ans, sans référence de buts dans nos données** : la finition repose sur les milieux, ce qui peut aussi bien produire un but de `Medrán` qu'un `0` visiteur.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués exactement dans ces conditions, les deux équipes marquent environ `6` fois (`1 - 1`, `2 - 1`, `1 - 2`, `2 - 2`), Al Shabab l'emporte environ `4` fois, le nul arrive environ `3` fois et Al-Ettifaq environ `3` fois.

### En bref (TL;DR) — `#02`

1. **Scénario le plus probable** : entame tranchante d'Al Shabab avec cinq profils offensifs, avantage avant la pause (`1 - 0`), puis recul local après le repos et égalisation visiteuse par ses créateurs (`1 - 1`).
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Avantage Al Shabab à la pause (1 - 0)`
   - **Score et issue finale** : `Match nul (1 - 1)` *(variante `2 - 1` Al Shabab)*
   - **`MT / Fin`** : `V1 / X` *(variante `V1 / V1`)*
   - **`1re MT / 2e MT` séparées** : `V1 / V2`
   - **Lisibilité du rythme inter-mi-temps** : `Moyenne` *(sensible à un but tardif avant la pause ou à une entrée de `Partey`)*
   - **Rythme corners (observation pure, aucun pari)** : volume local en hausse en seconde période si Al Shabab court après le score, référence `Ligne 7`.
3. **Prédiction causale la plus probable** : **Condition et cause** — cinq profils offensifs locaux titulaires (`Mathias` `5` buts ou passes, `Carrasco` `4`, `Roger Martínez` `3`, `Brownhill` `3`, onglet `Top rated`) et un seul récupérateur de métier, face à un Al-Ettifaq qui a marqué dans `100 %` de ses déplacements et dont les créateurs (`Celina`, `Medrán`) démarrent, avec `26 %` de ses buts sur coups de pied arrêtés → **Conséquence** : **`Les deux équipes marquent`** *(observation sportive pure, `6.5 / 10`, interdit de coupon)*.
4. **Double notation (`/ 10`)** :
   - **Note A — lisibilité du score et de l'issue** : **`5.5 / 10`**
   - **Note B — fiabilité de la prédiction causale** : **`6.5 / 10`** (`1.5 + 1.5 + 1.0 + 1.0 + 1.5`), `Piégeux / partagé`, **interdit de coupon** (et de toute façon hors coupon : le match était déjà lancé)

---

# `#03` Al-Taawoun — Abha (`14 h 45` UTC) — scénario réécrit

- **Compétition** : Saudi Pro League (`14e` journée) — contrôle d'éligibilité validé (`13` matchs joués par Al-Taawoun dont `6` à domicile, `12` matchs joués par Abha dont `6` à l'extérieur).
- **Date et coup d'envoi** : jeudi `3 décembre 2026` à `14 h 45` UTC (`17 h 45` heure locale à Buraydah).
- **Stade, météo et arbitre** :
  - *Enceinte* : King Abdullah Sport City Stadium, Buraydah (`29 850` places, pelouse naturelle).
  - *Météo horaire au coup d'envoi* : `18.1 °C`, temps sec (`0.0` millimètre par heure), vent faible de `5.0` kilomètres par heure (rafales `18.0`) — aucun frein, et donc aucun secours météo pour expliquer un match fermé.
  - *Arbitre* : `null` — aucune lecture disciplinaire ni de propension aux penaltys, alors que `42.9 %` des buts d'Abha viennent de coups de pied arrêtés.
- **État des groupes et compositions (`H-1` officiel, relevé à `14 h 39 min 58 s`)** :
  - **Al-Taawoun (`Vuk Rašović`, `5-4-1` sur la feuille officielle, relu `4-4-2` en cours de match)** : `Mailson` ; `Mahnashi`, `Belaïd`, `Al Mufarrij`, `Al Hurayji`, `El Bahraoui` ; `Al Kuwaykibi`, `Faris Al Ghamdi`, `El Mahdioui`, `Bajrami` ; `Hamdallah`. Banc : `Al Jadani`, `Al Saluli`, `Sharahili`, `Al Haleel`, `Al Saedi`, `Al Tulayhi`, `Guiagon`, `Petkov`, `Al Arini`. Aucune absence majeure signalée.
  - **Abha (`Teo Pirija`, `4-5-1` sur la feuille officielle, relu `3-4-1-2` en cours de match)** : `Léon` ; `Al Dossary`, `Hindi`, **`Diallo`**, **`Al Shamrani`** ; `Gory`, `Al Fahad`, `Rosier`, `Borrell`, `N'Koudou` ; `Batshuayi`. Banc : `Al Bouq`, `Al Johani`, `Al Subiani`, `Feras Al Ghamdi`, `Al Yuhaybi`, `Dawran`, **`Fekir`**, `Al Qahtani`, `Darisi`. Seul `Basil Al Sayyali` manque.
  - **Correction majeure** : la fiche annonçait `4` absents importants à Abha (`Al Sayyali`, `Abdou Diallo`, `Nabil Fekir`, `Khaled Al Shamrani`). **`Diallo` et `Al Shamrani` sont titulaires, `Fekir` est sur le banc.** La prémisse « Abha amputée » tombe entièrement.
- **Planches visuelles et fiches inspectées** :
  - Statistiques et faits : [`Faits et tendances`](../jeudi_2026_12_03_prematch_v3/planches/03_al_taawoun_vs_abha_01_faits_et_tendances.png) · [`Stats Al-Taawoun (dom.)`](../jeudi_2026_12_03_prematch_v3/planches/03_al_taawoun_vs_abha_02_stats_domicile.png) · [`Stats Abha (ext.)`](../jeudi_2026_12_03_prematch_v3/planches/03_al_taawoun_vs_abha_03_stats_exterieur.png)
  - Courbes de pression : [`Al-Taawoun`](../jeudi_2026_12_03_prematch_v3/planches/03_al_taawoun_vs_abha_04_pression_domicile.png) · [`Abha`](../jeudi_2026_12_03_prematch_v3/planches/03_al_taawoun_vs_abha_05_pression_exterieur.png)
  - Boussole & indice : [`Boussole des scores`](../jeudi_2026_12_03_prematch_v3/planches/03_al_taawoun_vs_abha_06_boussole_scores.png) · [`Indice d'écart de niveau`](../jeudi_2026_12_03_prematch_v3/planches/03_al_taawoun_vs_abha_07_indice_niveau.png)
  - Réseaux de passes : [`Al-Taawoun M-1`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_taawoun/M-1_1000021468.png) · [`M-2`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_taawoun/M-2_5970196.png) · [`M-3`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_taawoun/M-3_5970179.png) · [`M-4`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_taawoun/M-4_5970170.png) · [`M-5`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_taawoun/M-5_5970154.png) · [`moyenne 6 matchs`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/al_taawoun/moyenne_6_matchs.png) — côté visiteur : [`Abha M-1`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/abha/M-1_1000021469.png) · [`M-2`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/abha/M-2_5970182.png) · [`M-3`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/abha/M-3_5970144.png) · [`M-4`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/abha/M-4_5970181.png) · [`M-5`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/abha/M-5_5970159.png) · [`moyenne 6 matchs`](../jeudi_2026_12_03_prematch_v3/planches/passing_networks/abha/moyenne_6_matchs.png)
  - Joueurs à surveiller (`5` visuels) : [`Top notes`](../jeudi_2026_12_03_prematch_v3/players_to_watch/03_al_taawoun_vs_abha/1_top_rated.png) · [`Dynamique`](../jeudi_2026_12_03_prematch_v3/players_to_watch/03_al_taawoun_vs_abha/2_trending.png) · [`Surperformance`](../jeudi_2026_12_03_prematch_v3/players_to_watch/03_al_taawoun_vs_abha/3_overperformers.png) · [`Sous-performance`](../jeudi_2026_12_03_prematch_v3/players_to_watch/03_al_taawoun_vs_abha/4_underperformers.png) · [`Créateurs`](../jeudi_2026_12_03_prematch_v3/players_to_watch/03_al_taawoun_vs_abha/5_chance_creators.png)
  - Pack tactique : [`Pack 5 onglets`](../jeudi_2026_12_03_prematch_v3/data_prematch/bundles/03_al_taawoun_vs_abha.md)

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur
- **État du signal** : `Deux attaques en panne, mais pour deux raisons opposées : Al-Taawoun ne crée pas assez, Abha ne marque jamais avant le repos`
- **Preuve factuelle** :
  - **Al-Taawoun à domicile (`6` matchs)** : `0` victoire, `4` nuls, `2` défaites, **`1` but marqué pour `8` encaissés** (`0.17` marqué, `83 %` de réceptions sans marquer), `50 %` de cages inviolées (`3` fois `0 - 0`). En `1re` mi-temps : `4/6` de `0 - 0` (`1 : 3`). En `2e` mi-temps : **`0 : 5`, `0 %` de périodes marquées**. Saison : `13` matchs, `0 - 5 - 8`, `7 : 23`. Distribution des buts **marqués** : `0` × 5, `1` × 1, `2` × 0, `3+` × 0 ; **encaissés** : `0` × 3, `1` × 2, `2` × 0, `3+` × 1 (le `0 - 6`).
  - **Abha à l'extérieur (`6` matchs)** : `0` victoire, `1` nul, `5` défaites, `4` buts marqués pour `13` encaissés (`0.67` / `2.17`), `17 %` de cages inviolées, `50 %` sans marquer. En `1re` mi-temps : **`0 : 6`, `0 %` de périodes marquées, `83 %` encaissées**. En `2e` mi-temps : `4 : 7`. Saison : `12` matchs, `0 - 3 - 9`, `7 : 20`. Distribution des buts **marqués** partiellement reconstituable : `0` × 3 (les `50 %` de mutisme), les `4` buts restants se répartissent sur les `3` autres matchs sans détail par match dans le pack. Distribution des buts **encaissés** partiellement reconstituable : `2`, `2` et `1` sur les `3` matchs identifiés, les `3` autres totalisent `8` buts sans détail par match.
  - *Lecture* : Abha n'a **jamais marqué avant la pause à l'extérieur** sur `6` voyages. C'est la donnée la plus solide de l'affiche, et elle ne dépend pas de l'adversaire.

### Ligne 2 — Forme récente (`6` derniers matchs)
- **État du signal** : `Deux séries de crise, aucune embellie`
- **Preuve factuelle** : Al-Taawoun reste sur `13` matchs sans victoire ; ses `6` derniers : `0 - 3` Al Shabab (`11/10`), `1 - 1` Al Diriyah (`17/10`), `0 - 1` Al Qadsiah (`20/10`), `1 - 2` Al Riyadh (`24/10`), `1 - 1` Al-Ettifaq (`31/10`), `1 - 3` Al Ahli (`28/11`). Abha : `1` nul et `5` défaites sur ses `6` derniers ; le pack n'en détaille que `5` (`0 - 2` Neom, `0 - 1` Al-Faisaly, `1 - 1` Al Ittihad, `0 - 1` Al Shabab, `1 - 2` Al Qadsiah), le `6e` n'est pas disponible et n'est pas inventé.

### Ligne 3 — Distinction selon la compétition
- **État du signal** : `Cloison vérifiée`
- **Preuve factuelle** : `100 %` des données portent sur la Saudi Pro League (`13` et `12` journées). Le `0 - 0` d'Al-Taawoun contre Al Nahda en coupe continentale est exclu de la série.

### Ligne 4 — Pondération des buts selon l'adversaire
- **État du signal** : `Le 0 - 6 contre Al Hilal fausse la moyenne défensive locale, pas la moyenne offensive`
- **Preuve factuelle** : sur les `6` réceptions, `Al Khaleej` (`10e`, `0 - 0`), `Al-Fayha` (`13e`, `0 - 0`), `Al Fateh` (`16e`, `0 - 0`), `Al Hilal` (`1er`, `0 - 6`, **neutralisé**), `Al Qadsiah` (`2e`, `0 - 1`), `Al-Ettifaq` (`7e`, `1 - 1`). En retirant le naufrage contre le leader, `2` buts encaissés en `5` réceptions (`0.40` par match). Mais Al-Taawoun **n'a jamais marqué plus d'un but chez lui**, y compris contre le `13e` et le `16e` : la stérilité n'est pas un artefact de calendrier.

### Ligne 5 — Détection des scores récents trompeurs
- **État du signal** : `Création réelle, finition absente côté local ; concession massive côté visiteur`
- **Preuve factuelle** : Al-Taawoun crée sans convertir (`2.52` attendus contre Al-Fayha `0 - 0`, `1.45` contre Al Khaleej, `1.33` contre Al Fateh) et reste muet dans `83 %` de ses réceptions. Abha concède `4.2` grosses occasions par déplacement — mais ces chiffres ont été construits contre des attaques réelles, pas contre celle d'Al-Taawoun, la plus stérile du championnat à domicile.

### Ligne 6 — Lecture réelle de la feuille de match (`H-1` officiel) — **ligne inversée par rapport à la fiche**
- **État du signal** : `Abha au complet et non amputée ; deux blocs bas, un seul avant-centre de chaque côté`
- **Preuve factuelle** :
  - **Al-Taawoun** : `Hamdallah` seul en pointe, `El Bahraoui` selon les lectures en piston ou en second attaquant — dans les deux cas, un seul avant-centre de métier. `Bajrami` et `El Mahdioui` dans l'axe. Les totaux individuels de buts sur la saison ne sont pas disponibles dans le pack ; je ne les invente pas (voir §7).
  - **Abha** : `Diallo`, `Hindi` et `Al Shamrani` tous titulaires, `Batshuayi` seul devant, `Gory` et `N'Koudou` en soutien, `Fekir` sur le banc. Aucune référence individuelle de buts fiable dans nos données pour cette équipe (voir §7) : la lecture repose sur les `7` buts collectifs et sur `42.9 %` de buts sur coups de pied arrêtés.
  - **Ce que la fiche disait** : « Abha perd à la fois sa principale référence défensive (`Abdou Diallo`) et son créateur majeur (`Nabil Fekir`) ». C'est faux. **La `Ligne 6` change de signe** : la défense visiteuse est renforcée, la création est retardée (bascule possible à la `60e`), et le `0 - 0` gagne au lieu de perdre.

### Ligne 7 — Production de corners
- **État du signal** : `Modéré, avec une asymétrie de rythme nette`
- **Preuve factuelle** : Al-Taawoun obtient `6.0` corners chez lui, dont `1.8` en `1re` mi-temps et `4.2` en `2e` : l'essentiel du volume arrive quand il pousse. Abha concède `4.5` corners dehors. Repère d'observation pure (`Piste 34`), sans usage en prédiction.

## 2. Pistes à l'essai appliquées

- **`Piste 5` — Fatigue** : `167.7` heures de repos pour Abha (dernier match le `26/11`) contre `117.2` pour Al-Taawoun (`28/11`). Aucune fatigue critique, léger avantage visiteur. **Ventilation ligne par ligne non disponible** : le pack ne fournit pas les minutes agrégées par ligne sur les `6` derniers matchs, et je ne remplace pas cette mesure par une supposition.
- **`Piste 7` — Changement d'entraîneur** : **non activée**. `Teo Pirija` est toujours sur le banc ; la transition vers `Noureddine Ben Zekri` reste annoncée. L'inconnue qui pesait sur la fiche d'origine disparaît : il n'y a pas de « nouvel entraîneur » à lire, mais un maintien de l'ancien cadre.
- **`Piste 8` — Arbitre et météo** : météo neutre (vent `5.0` km/h), **arbitre `null`**. Point de fragilité assumé, d'autant que `42.9 %` des buts d'Abha viennent de coups de pied arrêtés.
- **`Piste 14` — Presse locale** : `Yahoo Actualités` (`29/11/2026`) annonçait l'accord de principe de `Ben Zekri` — non suivi d'effet sur la feuille de match. La presse a par ailleurs annoncé quatre absents à Abha : **trois étaient disponibles**.
- **`Piste 16` — Bloc bas et entonnoir à centres** : **activation partielle et inversée**. Le mécanisme écrit décrit une équipe de possession qui casse un bloc à cinq ; ici, c'est le **favori territorial** (Al-Taawoun, chez lui) qui s'enferme dans un bloc à cinq et renonce à la possession. L'effet sur le jeu est le même : peu d'espaces axiaux, beaucoup de centres, peu de finition.
- **`Piste 19` — Mentalité selon le score** : Al-Taawoun à domicile n'a **pas marqué un seul but en seconde période** de la saison (`0 : 5`) : profil sans réaction offensive après le repos. Abha, menée `5` fois dehors, a marqué `4` buts au total dans ces matchs, dont l'essentiel après la pause (`4 : 7`) : elle ne s'effondre pas complètement, mais ne renverse pas.
- **`Piste 21b` — Finition tir par tir** : Al-Taawoun crée (`2.52`, `1.45`, `1.33` attendus sur trois réceptions) et ne convertit pas (`1` but sur `6` matchs à domicile) : c'est une crise de finition installée, pas un manque de situations. Abha concède `4.2` grosses occasions par déplacement, ce qui devrait suffire à un but local — sauf que ce volume a été concédé à des attaques d'un autre niveau.
- **`Piste 22` — Stabilité des associations** : Al-Taawoun aligne pour la première fois de la saison un bloc à cinq à domicile, avec `El Bahraoui` (`21` ans) dans un rôle qu'il n'a pas occupé dans nos fiches : association non testée. Abha réintègre simultanément `Diallo`, `Hindi` et `Al Shamrani`, soit une charnière recomposée mais expérimentée.
- **`Piste 29` — Régime d'entame** : Al-Taawoun est `Verrou frais` (`4/6` de `0 - 0` à la pause chez lui) ; Abha est `Fragile d'entame` (`0 : 6` en premières périodes dehors, `83 %` encaissées). **Conjonction `ET` du `0 - 0`** : la porte est fermée par Al-Taawoun (il ne marque pas), et elle pourrait l'être davantage par Abha — **si** ce `0 : 6` a été construit sans `Diallo` ni `Al Shamrani`, ce qui n'est pas vérifié (voir §7). La conjonction est donc **peut-être plus proche** d'être réunie que ne le disait la fiche, mais la fragilité défensive visiteuse reste le principal danger pour le `0 - 0`.
- **`Piste 34` — Rythme des corners** : `1.8` puis `4.2` côté local : le volume arrive en seconde période, quand Al-Taawoun pousse. Observation pure, aucun pari.

## 3. Audit des `5` derniers matchs, dynamiques et analyse tactique

### A. Décryptage concret des `5` derniers matchs
- **Al-Taawoun (`0` V, `2` N, `3` D)** : `M-1` (`28/11` à Al Ahli `1 - 3`, `1 - 1` MT, `1.85` attendus) ; `M-2` (`31/10` vs Al-Ettifaq `1 - 1`, `1 - 0` MT) ; `M-3` (`24/10` à Al Riyadh `1 - 2`, `0 - 1` MT) ; `M-4` (`20/10` vs Al Qadsiah `0 - 1`, `0 - 0` MT, `0.40` attendu) ; `M-5` (`17/10` à Al Diriyah `1 - 1`, `0 - 0` MT).
- **Abha (`0` V, `1` N, `4` D)** : `M-1` (`26/11` vs Al Shabab `0 - 1`, `0 - 1` MT, `0.70` contre `2.37` attendus) ; `M-2` (`30/10` vs Al Ittihad `1 - 1`, `0 - 0` MT) ; `M-3` (`27/10` vs Al-Faisaly `0 - 1`, `0 - 0` MT, `1.68` attendus gâchés) ; `M-4` (`24/10` à Neom SC `0 - 2`, `0 - 1` MT) ; `M-5` (`16/10` à Al Qadsiah `1 - 2`, `0 - 1` MT).
- *Lecture* : sur les `5` derniers matchs des deux équipes, **`8` sur `10` étaient à `0 - 0` ou `0 - 1` à la pause**. La stérilité d'entame n'est pas un accident de calendrier, c'est une signature.

### B. Tri explicite des dynamiques

| Dynamiques qui CONTINUENT | Dynamiques qui S'ARRÊTENT |
|---|---|
| **La stérilité d'Al-Taawoun à domicile** (`1` but en `6` réceptions, `83 %` muet, `0` but après le repos de toute la saison) : `Hamdallah` est seul et les ailes ne convertissent pas. | **L'idée d'une Abha amputée** : `Diallo`, `Hindi` et `Al Shamrani` débutent, `Fekir` est disponible. La défense visiteuse est au complet. |
| **L'absence de but d'Abha avant la pause à l'extérieur** (`0 : 6` en `6` voyages) : c'est structurel, cela ne dépend pas de l'adversaire. | **La lecture « Abha va encaisser parce qu'elle est diminuée »** : le raisonnement tombe avec la prémisse, même si le risque défensif reste réel. |
| **Le volume de corners local en seconde période** (`1.8` puis `4.2`) : Al-Taawoun pousse tard, sans marquer. | **Le `1 - 0` d'Al-Taawoun comme scénario central** : il faudrait un but avant la pause (leur seul but à domicile est venu en première période), puis un `0 - 0` après le repos. Possible, mais ce n'est plus le scénario le plus probable. |

### C. Analyse tactique

1. **Confrontation des structures (`5-4-1` contre `4-5-1` sur la feuille officielle ; `4-4-2` contre `3-4-1-2` dans la relecture live)** : les deux lectures décrivent le même fond — cinq joueurs derrière le ballon de chaque côté, un seul avant-centre de métier, et une circulation latérale sans pénétration. La seule différence porte sur `El Bahraoui` (piston ou second attaquant) et sur le nombre de centraux d'Abha (trois ou quatre) : dans les deux cas, l'axe est saturé et les duels se jouent à l'entrée de la surface.
2. **Duels `1`-contre-`1` sur les ailes** : Al-Taawoun attaque à `44 %` d'un côté contre `35 %` de l'autre, Abha à `46 %` contre `34 %`. Les deux équipes passent par les mêmes couloirs et les deux ailiers concernés convertissent mal : c'est un duel de latéraux qui montent peu, sans supériorité numérique, donc un faible générateur d'occasions franches.
3. **Partage exact des buts par phase de jeu** :
   - *Al-Taawoun* : `7` buts, `4` dans le jeu courant (`57.1 %`), `2` sur CPA (`28.6 %`), `1` penalty (`14.3 %`) ; encaissés `23` : `18` jeu courant (`78.3 %`), `4` CPA (`17.4 %`), `1` penalty (`4.3 %`).
   - *Abha* : `7` buts, `3` dans le jeu courant (`42.9 %`), **`3` sur CPA (`42.9 %`)**, `1` penalty (`14.3 %`) ; encaissés `20` : `16` jeu courant (`80.0 %`), `1` CPA (`5.0 %`), `1` penalty (`5.0 %`), `2` csc (`10.0 %`).
   - *Lecture* : `43 %` des buts d'Abha viennent de coups de pied arrêtés, et c'est leur seul chemin réaliste vers un but dans un match à deux blocs bas. Sans arbitre connu, ce chemin reste non mesurable — c'est le principal angle mort de la prédiction « moins de 2,5 buts ».

## 4. Garde-fou, Verrous `1` et `2`, Boussole et double notation

1. **Verrou `1` — Plancher et plafond (`Occasions ≠ Buts`, dans les deux sens)** :
   - **Al-Taawoun (plancher `0`, plafond `1`)** : plancher `0` parce que `83 %` de ses réceptions sont muettes et qu'il n'a **jamais** marqué après le repos chez lui (`0 : 5`). Plafond `1` parce qu'il n'a jamais dépassé un but à domicile, même contre le `13e` et le `16e` — et que la seule exception (`1 - 1` contre Al-Ettifaq) reste à un but.
   - **Abha (plancher `0`, plafond `1`)** : plancher `0` parce qu'elle n'a pas marqué une seule fois avant la pause sur `6` déplacements et que `50 %` de ses voyages sont muets. Plafond `1` parce que ses `4` buts extérieurs se répartissent sur `6` matchs (`0.67` par voyage), qu'elle est à `0` but sur ses `5` derniers et que son seul moteur identifiable est le coup de pied arrêté (`42.9 %`).
   - **Plafond total : `2` buts** — c'est exactement le seuil de la prédiction retenue (« moins de 2,5 buts »), pas un plafond plus large qu'elle.
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin (`Score 2e MT = Final − MT`)** :
   - Retenu : **`0 - 0` à la pause, `0 - 0` en seconde période, `0 - 0` final**. Chaque camp est cohérent : Al-Taawoun `4/6` de `0 - 0` à la pause et `0` but après le repos chez lui ; Abha `0` but avant la pause et `4 : 7` seulement après.
   - Variante `1 - 0` : but local **avant la pause** (le seul but de la saison à domicile est venu en première période), puis `0 - 0` après. Cohérent.
   - Variante `0 - 1` : but visiteur sur coup de pied arrêté après le repos, cohérent avec `4 : 7` en secondes périodes et `42.9 %` de buts sur CPA.
   - Interdit ici : `1 - 0` MT puis `2 - 0` final — non pas seulement parce qu'il faudrait un but après le repos, mais parce que `2 - 0` donne `2` buts à Al-Taawoun alors que son plafond est `1`.
3. **Boussole statistique (`2` passes, reprises de la fiche d'origine, entrées inchangées)** :
   - *Passe `1` (neutre)* : `0.63 - 0.47` MT (`0 - 0` `35 %`), `1.36 - 1.20` final (`41 % / 26 % / 33 %` ; `1 - 1` `12 %`, `1 - 0` `11 %`, `0 - 1` `10 %`, `0 - 0` `9 %`).
   - *Passe `2` (ajustée)* : `0.66 - 0.49` MT (`0 - 0` `33 %`, nul `43 %`), `1.43 - 1.25` final (`40 % / 29 % / 31 %` ; `0 - 0` `12 %`, `1 - 1` `11 %`, `1 - 0` `10 %`).
   - *Relecture causale avec le onze (jugement, pas une sortie de script)* : la boussole est un modèle de championnat moyen ; elle ignore qu'Al-Taawoun marque `0.17` but par réception et qu'Abha n'a jamais marqué avant la pause dehors. Ses chiffres de base sont déjà bas (`0 - 0` `12 %`, `3+` buts `49 %`, donc « moins de 2,5 buts » autour de `51 %` et « moins de deux buts » autour de `30 %`). En abaissant les attendus à `0,7 - 0,55`, ces deux probabilités montent fortement, de l'ordre de `80 %` et `60 %` : c'est un ordre de grandeur raisonné, pas une sortie de script. Aucune conclusion ne dépend de la décimale.
   - *Visuels* : [`Boussole des scores`](../jeudi_2026_12_03_prematch_v3/planches/03_al_taawoun_vs_abha_06_boussole_scores.png) · [`Indice d'écart de niveau`](../jeudi_2026_12_03_prematch_v3/planches/03_al_taawoun_vs_abha_07_indice_niveau.png)
4. **Double notation (`/ 10`)** :
   - **Note A — lisibilité du score et de l'issue : `6.0 / 10`** (contre `5.0` dans la fiche). Ce qui gagne `1.0` : le `0 - 0` devient le score central cohérent avec les deux profils, et la disparition de l'inconnue « Abha sans `Diallo` ni `Fekir` » retire la principale source de dispersion. Ce qui empêche d'aller plus haut : un seul coup de pied arrêté suffit à faire basculer le score, et `Fekir` peut entrer à la `60e`.
   - **Note B — fiabilité de la prédiction causale (« moins de 2,5 buts dans le match ») : `7.0 / 10`** (`1.5 + 1.5 + 1.0 + 1.5 + 1.5`) :
     1. *Terrain + `5` derniers* : **`1.5 / 2`** — `4/6` de réceptions d'Al-Taawoun à moins de deux buts, `83 %` de mutisme, `8` des `10` derniers matchs des deux équipes à `0 - 0` ou `0 - 1` à la pause. Le contre-signal est réel : Abha concède `2.17` buts par déplacement.
     2. *Effectifs et fraîcheur* : **`1.5 / 2`** — deux blocs bas confirmés, un seul avant-centre de chaque côté, défense visiteuse renforcée (`Diallo`, `Hindi`, `Al Shamrani`) ; mais `Fekir` sur le banc est une bascule offensive réelle pour la dernière demi-heure, et `Abha` a `50` heures de repos de plus.
     3. *Tactique et conditions* : **`1.0 / 2`** — deux blocs bas et deux attaques sans percussion poussent dans le sens du plafond de buts, mais **arbitre `null`** alors que `42.9 %` des buts d'Abha viennent de coups de pied arrêtés, et les libellés de dispositif divergent entre la feuille officielle et la lecture live.
     4. *Gardiens et finition* : **`1.5 / 2`** — la panne de finition est **le moteur** de la prédiction, pas un risque : `1` but en `6` réceptions pour l'hôte, `0.67` but par voyage pour le visiteur, et deux avant-centres de métier sans référence individuelle de buts dans nos données. Aucune dépendance à un gardien en surrégime.
     5. *Couverture des variantes et vitesse* : **`1.5 / 2`** — l'événement couvre `0 - 0`, `1 - 0`, `0 - 1` et `1 - 1`, donc le `1 - 1` qui ferait tomber un « moins de deux buts » ne le casse pas ; il ne tombe qu'au troisième but. Le `2 - 0` et le `0 - 2` sont exclus par le plafond d'un but par équipe. Le prix de cette sécurité est un événement moins tranchant, d'où `1.5` et non `2.0`.
   - **Statut** : `7.0 / 10` = `Lisible sous réserve`, mais **hors coupon** pour deux raisons cumulées : la règle `H-1` du `03/12` interdit de valider un `7,0–7,5` sur une compétition à couverture réduite, et le match était déjà lancé à l'écriture de ce supplément.

## 5. Synthèse finale

### 1. Scénario probable du match
Deux blocs bas, un seul avant-centre de chaque côté, et deux attaques qui ne marquent presque plus : la première période est un faux rythme, avec un `0 - 0` à la pause comme issue la plus probable. Après le repos, Al-Taawoun pousse (`4.2` corners par seconde période chez lui) mais n'a **jamais** marqué après la pause à domicile de la saison ; Abha défend avec `Diallo`, `Hindi` et `Al Shamrani` et cherche un coup de pied arrêté ou une transition de `N'Koudou` et `Gory`. Le `0 - 0` final est le scénario central, avec un `1 - 0` avant la pause ou un `0 - 1` sur coup de pied arrêté comme variantes.

### 2. Conclusion logique
La fiche d'origine passait son tour parce qu'Abha semblait amputée et que le match n'offrait aucun levier. La prémisse est fausse, et la conclusion change aussi : ce n'est plus un match illisible, c'est un match **verrouillé**, et le verrou est mesurable — `1` but en `6` réceptions d'un côté, `0` but avant la pause en `6` déplacements de l'autre, un seul avant-centre de chaque côté, deux blocs bas. Les `5` visuels « Joueurs à surveiller » documentent la panne de finition des deux côtés : `Hamdallah` a `2` buts sur ses `5` derniers mais reste sous ses attendus (`−0.4`), `Bajrami` est le seul à surperformer (`2` buts, `+1.1`) ; `Batshuayi` est à `0` but pour `−1.1` et `Gory` à `0` pour `−0.6`. La création locale passe par `Guiagon` et `Petkov` (tous deux sur le banc) et par `Kuwaykibi` (`0.6`, `1` passe), la visiteuse par `A. Dossary` (`0.6`) et `Fekir` (banc, `0.5`) — [`Top notes`](../jeudi_2026_12_03_prematch_v3/players_to_watch/03_al_taawoun_vs_abha/1_top_rated.png) · [`Dynamique`](../jeudi_2026_12_03_prematch_v3/players_to_watch/03_al_taawoun_vs_abha/2_trending.png) · [`Surperformance`](../jeudi_2026_12_03_prematch_v3/players_to_watch/03_al_taawoun_vs_abha/3_overperformers.png) · [`Sous-performance`](../jeudi_2026_12_03_prematch_v3/players_to_watch/03_al_taawoun_vs_abha/4_underperformers.png) · [`Créateurs`](../jeudi_2026_12_03_prematch_v3/players_to_watch/03_al_taawoun_vs_abha/5_chance_creators.png). Le levier n'est pas l'issue, qui reste un `0 - 0` sans garantie : c'est le **plafond de buts**, avec un seuil de deux buts au maximum.

### 3. Points de fragilité et angles morts
- **Le `0 - 6` contre Al Hilal** prouve qu'Al-Taawoun peut s'effondrer : le plafond de buts suppose un match normal, pas un naufrage.
- **`Fekir` sur le banc** : une entrée à la `60e` change la création visiteuse, et c'est précisément la fenêtre où le match peut se décider.
- **`42.9 %` des buts d'Abha sur coups de pied arrêtés**, sans arbitre connu : un corner, un coup franc, et le plafond saute.
- **Dispositifs divergents selon la source** (`5-4-1` / `4-4-2`, `4-5-1` / `3-4-1-2`) : la lecture tactique fine reste incertaine, même si le nombre de joueurs derrière le ballon est stable.
- **`Abha` concède `4.2` grosses occasions par déplacement** : si `Hamdallah` retrouve sa finition, le `0 - 0` tombe.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués exactement dans ces conditions, le scénario verrouillé (deux buts au maximum) arrive environ `8` fois : `0 - 0` environ `3` fois, `1 - 0` environ `2`, `1 - 1` environ `2`, `0 - 1` environ `1`. « Moins de deux buts » (un but au maximum) arrive environ `6` fois, soit `0 - 0`, `1 - 0` et `0 - 1`. Le plafond saute environ `2` fois sur `10`, par un coup de pied arrêté, une entrée de `Fekir` ou une erreur individuelle.

### En bref (TL;DR) — `#03`

1. **Scénario le plus probable** : deux blocs bas, `0 - 0` à la pause, puis une seconde période où Al-Taawoun pousse sans marquer (aucun but après le repos à domicile cette saison) face à une Abha renforcée qui joue le coup de pied arrêté.
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : `Match nul à la pause (0 - 0)`
   - **Score et issue finale** : `Match nul (0 - 0)` *(variantes `1 - 0` avant la pause, `0 - 1` sur coup de pied arrêté)*
   - **`MT / Fin`** : `X / X` *(variante `X / V1`)*
   - **`1re MT / 2e MT` séparées** : `X / X`
   - **Lisibilité du rythme inter-mi-temps** : `Faible — bascule ouverte` (un seul but déplace tout)
   - **Rythme corners (observation pure, aucun pari)** : `1.8` puis `4.2` côté local, volume en hausse après le repos.
3. **Prédiction causale la plus probable** : **Condition et cause** — `1` but en `6` réceptions pour Al-Taawoun (`83 %` muet, `0` but après le repos chez lui) et `0` but avant la pause en `6` déplacements pour Abha, avec un seul avant-centre de métier de chaque côté (`Hamdallah`, `Batshuayi`) et une défense visiteuse au complet (`Diallo`, `Hindi`, `Al Shamrani`) → **Conséquence** : **`Moins de 2,5 buts dans le match`** (deux buts au maximum, observation sportive pure, `7.0 / 10`, hors coupon).
4. **Double notation (`/ 10`)** :
   - **Note A — lisibilité du score et de l'issue** : **`6.0 / 10`**
   - **Note B — fiabilité de la prédiction causale** : **`7.0 / 10`** (`1.5 + 1.5 + 1.0 + 1.5 + 1.5`), `Lisible sous réserve`, **hors coupon** (règle `H-1` du `03/12` sur couverture réduite, et match déjà lancé)

---

# Annexes

## 6. Corrections apportées aux documents du `14 h 39`

1. **Libellé d'Al-Ettifaq** : la note `H-1` écrivait `4-4-1-1` « et non le `3-4-1-2` annoncé ». Le fond est juste (quatre derrière, double pivot, **un seul attaquant**), mais la page live relit le même onze en `4-2-3-1`. Les deux libellés décrivent le même onze ; seule la formulation « et non » est à nuancer.
2. **Libellé d'Al-Taawoun** : la note écrivait `5-4-1` « et non le `4-4-2` annoncé ». **Cette correction était elle-même fragile** : la page live relit le même onze en `4-4-2`, avec `El Bahraoui` en second attaquant. La feuille officielle disait bien `5-4-1`, mais affirmer que le `4-4-2` annoncé était faux n'est pas démontrable. À remplacer par : « feuille officielle `5-4-1`, relecture live `4-4-2`, un seul avant-centre dans les deux cas ».
3. **Libellé d'Abha** : `4-5-1` sur la feuille officielle, `3-4-1-2` dans la relecture live (`N'Koudou` en meneur, `Gory` en second attaquant). Les deux lectures gardent cinq milieux et un avant-centre de métier.
4. **Côté de `Carrasco`** : la fiche acteur indiquait « `Carrasco` à gauche ». Les données de position du fournisseur ne permettent pas de trancher un côté physique de façon fiable ; la mention est retirée et remplacée par « excentré ».
5. **Portée générale** : le champ `formation` n'est **pas stable** après le coup d'envoi, alors que la liste des onze joueurs l'est. Toute lecture de dispositif doit donc être écrite en rôles (nombre de joueurs par ligne, nombre d'avant-centres), pas en chiffres seuls — c'est la règle appliquée dans ce supplément.

## 7. Ce qui n'a pas pu être vérifié

- **Arbitre** des deux matchs : `null`.
- **Côté physique (gauche/droite)** des joueurs : non fiable dans les données de position du fournisseur.
- **Répartition des buts extérieurs d'Al-Ettifaq par joueur** : non disponible ; le passage à un seul avant-centre est donc un facteur de baisse **probable**, non mesuré.
- **Totaux individuels de buts sur la saison** (les deux matchs) : non disponibles dans le pack, et les `G+A` de l'onglet `Top notes` ne se décomposent pas en buts et passes. Les chiffres individuels de buts utilisés dans les fiches d'origine ne sont donc pas repris ici ; seuls les agrégats collectifs et les `G+A` sourcés sont conservés.
- **Titularisations passées de `Diallo` et `Al Shamrani` lors des `6` déplacements d'Abha** : non vérifiées, donc l'effet de leur retour sur le `0 : 6` en premières périodes reste une inférence.
- **Historique des dispositifs d'Al-Taawoun à domicile** : le `5-4-1` est présenté comme une première de la saison dans nos fiches, mais nous n'avons pas la feuille de chaque réception pour le confirmer match par match.

## 8. Arbitrage avec les verdicts provisoires du `14 h 45`

Le document [`COMPOSITIONS_OFFICIELLES_14H.md`](COMPOSITIONS_OFFICIELLES_14H.md), écrit juste après le relevé des onzes, laissait deux verdicts provisoires : `#02` à `6,5 / 10` et `#03` à `5,0 / 10` — `PASSE TON TOUR`. Il porte depuis un bandeau de `15 h 00` qui renvoie ici et affiche le `7,0`. Le `5,0` survit encore dans [`VERIFICATION_JEUDI_03_12.md`](VERIFICATION_JEUDI_03_12.md), qui recevra le même renvoi. Ce supplément les **remplace** ; il ne les ignore pas.

1. **`#02` — verdict confirmé, raison changée.** Les deux notes restent à `6.5 / 10`. Le verdict provisoire disait « inchangée à `6,5` » sans expliquer pourquoi la connaissance du onze ne faisait pas monter la note. La réponse est écrite maintenant : elle ne monte pas parce que le onze révèle une faiblesse sur la ligne qui porte l'événement (`Harun` seul, sans référence de buts établie). Le scénario, lui, change bien de mécanisme (`4-4-2` contre `4-2-3-1`, plus de défense à trois).
2. **`#03` — verdict remplacé.** Le `PASSE TON TOUR` de `14 h 45` reposait sur deux motifs : composition incertaine et scénario imprévisible. Les deux ont disparu à `14 h 39 min 58 s` — l'onze est officiel, Abha est au complet, et le match devient un verrou lisible. La règle du `03/12` réserve le `PASSE TON TOUR` aux compositions vraiment incertaines ou aux scénarios imprévisibles : il ne s'applique plus. La note passe donc à `7.0 / 10`, mais le match **reste hors coupon** (fenêtre `H-1` inexistante sur cette compétition, et coup d'envoi déjà donné).
3. **Ce qui ne change pas.** Aucune note de cette fiche n'autorise un coupon : `6.5` est « piégeux / partagé », et `7.0` n'est pas validable en `H-1` ici. Le supplément ne crée donc aucune sélection jouable — il ne fait que réécrire la lecture sportive.

`[DeepSeek V4.1 Flash Free — OpenCode]`
