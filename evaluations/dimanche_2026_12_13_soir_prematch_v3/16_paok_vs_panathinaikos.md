# 16 — PAOK vs Panathinaikos (Super League grecque)

> **Branche A — analyse pure, zéro cote.** Méthode : dépôt `Football-analysis` cloné en local, commit `1e46271` du `13/12/2026 16:37` UTC. Leçons des reverses du `12/12` appliquées (lecture d'ensemble à partir des signaux forts, absences datées, création et conversion séparées, séries sans moteur neutralisées). **Statut** : fiche complète écrite le `13/12` vers `17:55` UTC, **après le coup d'envoi** (`17:30` UTC). Ni le score ni le déroulé du match n'ont été regardés ni utilisés. La **prédiction de la lecture rapide a été figée et envoyée avant le coup d'envoi** : « les deux équipes marquent », Note B `5,0`, mi-temps `0 - 0`, fin `1 - 1`. Elle n'est pas réécrite ici ; la section « Écart avec la lecture rapide » dit ce que la méthode aurait dû écrire. **Compositions officielles** : in.gr (`16:41` UTC) et Gazzetta (`16:32` UTC), concordantes.

## En-tête

- **Coup d'envoi** : dimanche `13/12/2026`, `17:30` UTC (= Abidjan ; `19:30` à Thessalonique), stade de la Toumba (`28 803` places) ; heure donnée par le pack (`facts`, `summary`) et par la page de match FotMob.  
- **Éligibilité** : `Super League` ; PAOK `13` matchs dont `7` à domicile, Panathinaikos `13` dont `6` à l'extérieur → **éligible**.  
- **Classement** : rangs du pack au `07/12` (PAOK `5e`, Panathinaikos `4e`). Le classement après la journée du `13/12` n'a pas été retrouvé de façon fiable : je garde ces rangs et les rangs d'adversaires du pack. Le bilan du pack (Panathinaikos `12` victoires, `1` défaite) cadre mal avec une `4e` place : je le signale sans l'exploiter.  
- **Météo** (pack) : `1,3` °C, sec, vent `14` km/h avec **rafales à `49` km/h** : à surveiller sur les centres et les longs ballons (Piste 8), sans sens fixé d'avance.  
- **Arbitre** : non trouvé pour ce match (les résultats de recherche renvoient à la saison passée) : `null`.  
- **Matchs depuis le `07/12`** (coupe d'Europe, coupe nationale) : non retrouvés de façon fiable ; la fatigue de semaine est donc **inconnue** (Piste 5).  
- **Données** : pack lot 7 (`#64`, collecte du `07/12`) ; l'onglet joueurs du pack s'arrête au `08/11` (les `5` derniers matchs y sont incomplets). Presse locale du pack : hors sujet (articles anciens), non utilisée. Fiches du pack : [`fiches_pack/16_*`](http://fiches_pack/).

## 0\. Lecture d'entraîneur

- **PAOK** (onze officiel) : Tsiftsis ; Elustondo, Hatzidiakos, D. Costa, Giannoulis ; Santamaría, Zafeiris ; Živković, Louchet ; Banza, Ndiaye. Lecture : `4-4-2` ou `4-2-3-1` avec Banza en soutien de Ndiaye, Živković à droite, Louchet à gauche.  
  - **Retours (nouveaux, confirmés par la compo)** : **Santamaría** (listé blessé au `07/12`, absent contre Volos le `06/12`), **Ndiaye** et **D. Costa** (absents ou remplaçants contre Volos le `06/12`, `Impact_Absences`). Les trois reviennent dans le onze ; leur temps de jeu possible après une absence n'est pas connu.  
  - **Absences (anciennes, déjà au pack du `07/12`)** : Kenny (latéral droit, remplacé par Elustondo, déjà à ce poste à l'Olympiacos le `08/11`), Taylor, Jakić, Pelkas, Chalov, Meïté, Pavlenka, Abdi Ali. Aucun n'est dans le onze ; leur statut du jour n'est pas vérifié au-delà de la compo.  
  - **Gardien** : Tsiftsis, titulaire depuis le `22/11` (`3` matchs), Pavlenka blessé (ancien).  
  - **Configuration** : à Louchet près (à la place de Jakić ou Shoretire à gauche) et au gardien, c'est le onze des `01/11` (Asteras) et `08/11` (Olympiacos) : Santamaría–Zafeiris au milieu, Banza–Ndiaye devant, Živković à droite, charnière Hatzidiakos–Costa.  
- **Panathinaikos** (onze officiel) : Peña ; Calabria, Palmer-Brown, de Vrij, Kyriakopoulos ; Kamara, Kangwa ; Levi García, Taborda, Tetteh ; Dessers. Lecture : `4-2-3-1`.  
  - **Changement (nouveau, cause non donnée)** : **Palmer-Brown** à la place de **van Drongelen**, titulaire en charnière les `01/11` et `08/11` et absent de la liste des indisponibles du `07/12`. Palmer-Brown n'apparaît pas dans l'onglet joueurs du pack : charnière **sans repère chiffré**.  
  - **Absences (anciennes, déjà au pack du `07/12`)** : Andino Valencia (ailier gauche, `3` titularisations sur les `5` derniers, absent contre Atromitos et Aris), Salah-Eddine, Ounahi, Ingason, Pantelidis.  
- **Penser comme l'entraîneur de PAOK** : à domicile, dans un match au sommet, il remet le milieu et la doublette offensive qui ont tenu `1 - 1` chez l'Olympiacos ; le danger passe par Živković à droite. **Penser comme celui de Panathinaikos** : son équipe presse haut et tient le ballon contre presque tout le monde (Ligne 4\) ; à la Toumba, le plan logique est le même bloc, avec Dessers en pointe et Tetteh–Taborda–Levi García derrière.  
- **Sûr / probable / inconnu** : sûr : les deux onzes, retours de Santamaría, Ndiaye et Costa, Palmer-Brown dans la charnière. Probable : plans de jeu ci-dessus. Inconnu : matchs de semaine, temps de jeu des revenants, arbitre, raison de l'absence de van Drongelen.

## 1\. Check-list Active

### Ligne 1 — Domicile contre extérieur

- **État du signal** : `Signal modéré` (pour PAOK en attaque), `Neutre` pour l'issue.  
- **Preuve** : PAOK à domicile (rang pack de l'adversaire) : Levadiakos (`13e`) `4 - 0` **neutralisé** (écart de `4` buts), Aris (`7e`) `2 - 0`, Kalamata (`9e`) `1 - 3`, Iraklis (`9e`) `2 - 1`, Asteras (`11e`) `2 - 1`, Kifisia (`8e`) `4 - 0` **neutralisé**, Volos (`14e`) `2 - 0`. Aucun adversaire du haut de tableau reçu : ces résultats sont obtenus contre des clubs classés de `7e` à `14e`, donc ils ne disent rien de la Toumba contre un `4e`. Le seul détail tactique disponible pour ce onze à domicile est **Asteras** (`01/11`, `11e`) : `2,03` buts attendus créés, `0,66` concédé, `56 %` du terrain, produits par Santamaría–Zafeiris, Živković (`0,90` passe décisive attendue) et Banza–Ndiaye, tous titulaires ce soir ; mais contre un `11e`, pas contre un bloc qui presse comme Panathinaikos. Panathinaikos à l'extérieur : Levadiakos (`13e`) `2 - 0`, Kalamata (`9e`) `1 - 0`, Olympiacos (`1er`) `0 - 1`, Volos (`14e`) `1 - 0`, Iraklis (`9e`) `2 - 1`, Atromitos (`3e`) `4 - 0` **neutralisé**. Contre le seul adversaire du haut de tableau joué dehors hors écart de `4` buts, l'Olympiacos, Panathinaikos a créé `0,45` but attendu et perdu `0 - 1` : un match, sans onze détaillé dans le pack, poids réduit.  
- **Cause** : le domicile de PAOK porte une attaque (milieu Santamaría–Zafeiris et Živković présents) mais aucun résultat contre un adversaire de ce niveau à la Toumba ; les victoires de Panathinaikos dehors sont obtenues surtout contre des `9e` à `14e`. Le terrain ne tranche ni l'issue ni le « les deux marquent ».

### Ligne 2 — Forme sur 6 matchs

- **État du signal** : `Signal modéré` (pour Panathinaikos), sans poids sur l'événement prédit.  
- **Preuve** : PAOK, `6` derniers : Asteras (`11e`, dom.) `2 - 1`, Olympiacos (`1er`, ext.) `1 - 1`, Kifisia `4 - 0` (neutralisé), AEK (`2e`, ext.) `2 - 3`, Volos (`14e`, dom.) `2 - 0`, OFI (`6e`, ext.) `1 - 2` (le `25/10`). Contre les deux premiers, dehors, PAOK a marqué chaque fois (`1` à l'Olympiacos avec `1,50` but attendu ; `2` à l'AEK avec `2,80`) et encaissé chaque fois (`1` puis `3`, avec `1,73` et `2,76` concédés) : ce sont des matchs joués avec la configuration de ce soir (Santamaría, Ndiaye, Costa, Banza titulaires, `Impact_Absences`). Panathinaikos, `6` derniers : Volos (`14e`, ext.) `1 - 0`, AEK (`2e`, dom.) `2 - 0`, Iraklis (`9e`, ext.) `2 - 1`, OFI (`6e`, dom.) `2 - 0`, Atromitos (`3e`, ext.) `4 - 0` (neutralisé), Aris (`7e`, dom.) `2 - 0`. Le `2 - 0` contre l'AEK est trompeur : `0,61` but attendu créé contre `0,90` concédé, aucune grosse occasion d'un côté comme de l'autre.  
- **Cause** : la forme de Panathinaikos vient d'un pressing haut (`PPDA` de `1,67` à `2,31` et `59` à `63 %` du terrain contre Iraklis, OFI et Aris, classés `6e` à `9e`) et d'une défense qui concède peu (`0,15` à `0,97` but attendu concédé contre AEK, Iraklis, OFI et Aris, classés `2e` à `9e` ; Atromitos écarté pour l'écart de `4` buts), porté par de Vrij, Calabria, Kyriakopoulos, Kamara et Kangwa, présents ce soir ; van Drongelen, l'autre central de ces matchs, ne joue pas. La forme de PAOK contre le haut de tableau, elle, est un profil de matchs ouverts à l'extérieur, pas à domicile.

### Ligne 3 — Cloisonnement

- **État du signal** : `Cloison vérifiée` : seuls les matchs de `Super League` sont lus. Les éventuels matchs européens de la semaine ne sont pas connus et ne comptent pas.

### Ligne 4 — Poids des adversaires

- **État du signal** : `Neutre`.  
- **Preuve** : `4e` contre `5e` (rangs du pack). Les victoires de Panathinaikos pèsent peu en haut de tableau : contre les `3` premiers hors écart de `4` buts, `2 - 0` contre l'AEK (trompeur, Ligne 2\) et `0 - 1` à l'Olympiacos (`0,45` but attendu créé). PAOK, contre ces mêmes clubs, a obtenu `1 - 1` et `2 - 3` dehors, en créant `1,50` et `2,80` buts attendus. **Match de référence** : l'aller, **Panathinaikos `3 - 1` PAOK** (`06/09`, à Athènes) : `2,76` buts attendus pour Panathinaikos contre `1,04`, `2 - 0` à la pause, PAOK marque en seconde période. Les onzes de ce match ne sont pas dans le pack et le terrain était inversé : il dit seulement que Panathinaikos a dominé PAOK une fois avec un bloc haut, pas que ce sera le cas à la Toumba ce soir. Poids réduit.

### Ligne 5 — Gardiens et scores trompeurs

- **État du signal** : `Neutre`.  
- **Preuve** : **Tsiftsis** (`3` matchs du pack, contre Kifisia `8e`, AEK `2e`, Volos `14e`) : `+1,02`, `+0,15`, `+0,45` but évité ; **Peña** (`5` matchs, adversaires `2e` à `9e`) : de `0,00` à `+0,75`. Deux gardiens au-dessus de la qualité des tirs sur quelques matchs : ce n'est pas une garantie pour ce soir et cela ne porte aucune note. Scores trompeurs : Panathinaikos `2 - 0` contre l'AEK (Ligne 2\) ; PAOK `1 - 3` contre Kalamata à domicile (`1,32` contre `2,38`, configuration non détaillée dans le pack) ne se prolonge pas faute de moteur connu.

### Ligne 6 — Feuille de match

- **État du signal** : `Signal modéré` (compositions officielles, mais une charnière sans repère).  
- **Preuve** : `Impact_Absences` (pack). **PAOK avec Santamaría, Ndiaye et Costa titulaires** (`4` matchs : Asteras `11e` dom., Olympiacos `1er` ext., Kifisia `8e` dom., AEK `2e` ext.) : `2,23` buts attendus hors penalty créés, `1,41` concédés, `55 %` du terrain ; ce sont les mêmes porteurs que ce soir, contre deux faibles reçus et deux grands visités : la moyenne mélange ces deux profils, elle indique une équipe qui crée et concède, pas une mesure pour un `4e` à la Toumba. Sans eux (`1` match, Volos `14e`) : non lisible. **Panathinaikos sans Andino Valencia** (`2` matchs : Atromitos `3e` ext., neutralisé pour l'écart, et Aris `7e` dom.) : non lisible sur un seul match retenu. **Charnière Palmer-Brown–de Vrij** : aucune donnée.  
- **Lecture** : PAOK retrouve son onze des grands matchs ; Panathinaikos garde son bloc, avec une seule pièce nouvelle, en défense centrale.

### Ligne 7 — Corners

- **État du signal** : `Observation`, **non retenue** (pas de prédiction corners aujourd'hui). Constat sans poids : la boussole corners penche légèrement vers Panathinaikos (`4,73` contre `4,15` attendus), ce qui colle à son occupation du terrain ; les rafales peuvent perturber les centres.

## 2\. Pistes à l'essai appliquées

- **Piste 29 (entame)** : profil du pack : PAOK en « usure avant la pause (`31'-45+'`) », Panathinaikos « équilibré » ; multiplicateur du `0 - 0` à la pause `0,76` (moins de `1`) : la porte `ET` n'est pas remplie. PAOK n'a été à `0 - 0` à la pause qu'une fois en `6` réceptions retenues (Iraklis), Panathinaikos une fois en `5` déplacements retenus (Volos) ; ces séries n'ont pas de moteur écrit et ne servent qu'à dire que rien ne ferme l'entame des deux côtés. Mi-temps : lecture **faible**, `0 - 0`, `1 - 0` et `0 - 1` proches.  
- **Piste 1 (défense recomposée)** : une seule pièce change chez Panathinaikos (Palmer-Brown pour van Drongelen) : défense recomposée au sens faible ; effet inconnu, noté en irrégularité.  
- **Piste 32 (couloirs)** : PAOK attaque surtout à droite contre les blocs (`44 %` et `38` passes progressives contre Volos ; `1,20` de menace générée à l'AEK), par Živković et Elustondo ; en face, le côté gauche de Panathinaikos (Kyriakopoulos, Tetteh ou Levi García), sans Andino Valencia. Panathinaikos attaque des deux côtés, avec une menace plus forte à droite (Calabria, Taborda : `0,99` contre OFI, `1,20` contre Aris, adversaires `6e` et `7e`) face à Giannoulis et Louchet. Annonce vérifiable : les occasions de PAOK viennent de sa droite. Poids faible : couloirs mesurés contre des adversaires plus faibles.  
- **Piste 5 (fatigue)** : calendrier de semaine inconnu : sans effet prévu, inconnue notée.  
- **Piste 8 (météo, arbitre)** : rafales à `49` km/h ; arbitre inconnu. Sans sens prévu.  
- **Piste 19 / 36 (score en cours)** : PAOK, mené `0 - 2` à la pause de l'aller, est revenu à `1 - 3` en seconde période ; à `0 - 1` ce soir, il pousserait (Banza, Ndiaye, banc offensif) ; à `1 - 0`, Panathinaikos garde son pressing (il n'a pas changé de plan mené à l'Olympiacos : `0` but). Annonce : un but tôt ouvre le match, un `0 - 0` long le ferme.  
- Autres pistes (2–4, 6, 7, 9–18, 20–28, 30, 31, 33–35) : sans effet prévu ou sans donnée.

## 3\. Audit des 5 derniers matchs, dynamiques et tactique

### A. Décryptage

- **PAOK** : Asteras (`11e`, dom.) `2 - 1`, Olympiacos (`1er`, ext.) `1 - 1`, Kifisia `4 - 0` (neutralisé), AEK (`2e`, ext.) `2 - 3`, Volos (`14e`, dom.) `2 - 0` (sans Santamaría, Ndiaye, Costa). Buts du pack : jeu courant, plus `2` penaltys (Kifisia, Volos). Aucun score suspect au sens de la Ligne 5, sauf la marge des `4 - 0`.  
- **Panathinaikos** : AEK (`2e`, dom.) `2 - 0` (trompeur), Iraklis (`9e`, ext.) `2 - 1` (dont `1` penalty, Dessers `1,25` but attendu), OFI (`6e`, dom.) `2 - 0`, Atromitos `4 - 0` (neutralisé, dont `1` penalty), Aris (`7e`, dom.) `2 - 0` (dont `1` penalty). `3` penaltys en `5` matchs : je ne sais pas qui les a obtenus ni comment ; pas de moteur écrit, aucun poids.

### B. Dynamiques

| CONTINUENT | S'ARRÊTENT |
| :---- | :---- |
| Création de PAOK avec Santamaría–Zafeiris, Živković, Banza–Ndiaye (tous présents) | Le PAOK de Volos (`06/12`), sans Santamaría, Ndiaye ni Costa |
| Pressing et contrôle de Panathinaikos (Kamara, Kangwa, de Vrij, Calabria, Kyriakopoulos présents) | La charnière de Vrij–van Drongelen (van Drongelen non titulaire) |
| — | Le côté gauche d'Andino Valencia (absent, ancien) |

### C. Tactique

1. **Systèmes** : `4-4-2` / `4-2-3-1` de PAOK contre `4-2-3-1` de Panathinaikos. Duel central : Santamaría–Zafeiris contre Kamara–Kangwa, la zone où Panathinaikos gagne d'habitude le ballon haut.  
2. **Couloirs** : Živković–Elustondo contre Kyriakopoulos (Piste 32\) ; Calabria–Taborda contre Giannoulis–Louchet.  
3. **Buts par phase** : PAOK, `11` buts sur les `5` matchs du pack (dont `4` contre Kifisia, match neutralisé), `2` penaltys, aucun autre sur coup de pied arrêté ; Panathinaikos, `12` buts dont `3` penaltys, aucun sur coup de pied arrêté hors penalty.

## 4\. Garde-fou, Verrous, Boussole et Note

- **Lecture d'ensemble d'abord** : signaux forts : PAOK aligne la configuration qui a marqué à l'Olympiacos et à l'AEK ; Panathinaikos aligne le bloc qui concède très peu, à une pièce près en charnière. Ces deux mécanismes s'opposent frontalement sur le même axe (PAOK marque-t-il ?). Signaux faibles : création de Panathinaikos dehors contre le haut de tableau (un seul match lisible), penaltys sans moteur, météo, calendrier inconnu.  
- **Verrou 1** : PAOK `1`. *Création* : la configuration de ce soir a créé de `1,50` à `2,80` buts attendus contre l'Olympiacos et l'AEK (dehors, `1er` et `2e`), grâce au milieu Santamaría–Zafeiris et à Živković, présents ; mais contre Panathinaikos, PAOK n'a créé que `1,04` à l'aller, et le bloc qui l'a fait est là (sauf van Drongelen). *Conversion* : finisseurs présents (Ndiaye, Banza, Živković) ; PAOK a converti au moins une fois dans les deux grands déplacements avec ces porteurs ; Peña est au-dessus de la qualité des tirs sur `5` matchs, sans garantie pour ce soir. D'où `1`, pas `2`. Panathinaikos `1`. *Création* : dehors contre le haut de tableau, `0,45` but attendu à l'Olympiacos (seul match lisible, onze non détaillé) ; contre PAOK à l'aller (à domicile), `2,76`. PAOK concède dans cette configuration contre les grands (`1,73` et `2,76` concédés dehors) mais peu à domicile contre des `8e` à `14e`. *Conversion* : Dessers, finisseur présent (`1` but sur `1,25` attendu à Iraklis) ; les penaltys n'ont pas de moteur écrit ; Tsiftsis neutre à positif. D'où `1`, avec la porte `0` ouverte.  
- **Verrou 2** : `0 - 0` à la pause (repère figé, porte `ET` non remplie : lecture faible) puis `1 - 1` → seconde période `1 - 1`.  
- **Boussole** (pack, calculée au `07/12`, avant les retours de Santamaría, Ndiaye et Costa et avant le changement de charnière de Panathinaikos : repère de départ, sans poids causal) : neutre `41 / 26 / 33`, « les deux marquent » `51 %`, mi-temps `0 - 0` `32 %` ; ajustée `42 / 22 / 35`, « les deux marquent » `53 %`, `0 - 0` à la pause `24 %` ; scores `1 - 1` (`12 %`), `1 - 0`, `0 - 1`, `2 - 1`. **Critique** : la boussole moyenne des saisons entières et ne voit ni le pressing de Panathinaikos contre le haut de tableau, ni le retour du milieu de PAOK ; elle ne distingue pas un événement plus lisible qu'un autre : tout est entre `50` et `55 %`.  
- **Note B** (événement observé : **les deux équipes marquent**, prédiction figée de la lecture rapide) :  
  1. *Point de départ* : `56 %` (fréquence habituelle) et `51 %` (boussole neutre) → départ `53,5 %`, soit `5,35`.  
  2. *Causes du jour* : **PAOK marque** — création : la configuration de ce soir (Santamaría, Zafeiris, Živković, Banza, Ndiaye, présents) a créé `1,50` et `2,80` buts attendus chez les deux premiers du championnat ; conversion, lue à part : elle a marqué dans ces deux matchs avec ces finisseurs (`+0,3`). **Panathinaikos ferme** — son bloc (de Vrij, Calabria, Kyriakopoulos, Kamara, Kangwa, présents) n'a concédé que `0,15` à `0,97` but attendu contre l'AEK, Iraklis, OFI et Aris (`2e` à `9e`, Atromitos écarté), et a tenu PAOK à `1,04` à l'aller ; c'est le même axe que la cause précédente, en sens contraire (`-0,4`). **Panathinaikos marque** — création dehors contre le haut de tableau illisible (un match à `0,45`) ; conversion : Dessers présent, penaltys sans moteur : `0`.  
  3. *Irrégularité* : charnière Palmer-Brown–de Vrij sans aucun repère ; retour de trois titulaires de PAOK après un match d'absence, temps de jeu inconnu ; calendrier de semaine inconnu ; rafales à `49` km/h ; arbitre inconnu (`-0,3`).  
  4. *Chance estimée et apport* : `5,0` sur `10` ; apport `-0,35` (`5,35 + 0,3 - 0,4 - 0,3 = 4,95`) : **cas courant : notre lecture n'ajoute rien.** Note sous `6,0` après réanalyse : **règle de non-engagement** (03, `§2 bis`).

## 5\. Synthèse finale

1. **Scénario probable (indicatif)** : Panathinaikos presse haut d'entrée et dispute le milieu Santamaría–Zafeiris ; PAOK cherche Živković à droite. Entame sans verrou des deux côtés mais sans domination nette : pause serrée, `0 - 0` comme repère figé, `1 - 0` ou `0 - 1` presque aussi proches. Après la pause, le premier but ouvre le match (PAOK pousse s'il est mené, comme à l'aller). Repère final figé : `1 - 1`. **Variante** : `1 - 0` si la charnière de PAOK (Hatzidiakos–Costa) et Tsiftsis tiennent un Panathinaikos qui crée peu dehors contre le haut de tableau (comme à l'Olympiacos), Panathinaikos n'ayant alors que les penaltys ou Dessers pour marquer.  
2. **Conclusion logique** : Lignes 2 et 6 (PAOK retrouve sa configuration créatrice ; Panathinaikos garde son bloc qui concède peu) se neutralisent sur l'axe « PAOK marque » ; la Ligne 1 ne départage pas, la Ligne 4 non plus ; aucune piste n'apporte de mécanisme décisif. Note B `5,0` : aucune prédiction causale engagée ; le « les deux marquent » figé reste une observation.  
3. **Points de fragilité** : charnière de Panathinaikos sans repère ; matchs de semaine inconnus ; arbitre inconnu ; onglet joueurs du pack arrêté au `08/11` ; bilan et rang de Panathinaikos dans le pack difficiles à concilier ; aller (`3 - 1`) joué à Athènes avec des onzes non détaillés.

## Écart avec la lecture rapide

- **Ce qui a été envoyé avant le coup d'envoi** : « les deux équipes marquent », Note B `5,0`, mi-temps `0 - 0`, fin `1 - 1`. Cette prédiction reste figée ; elle n'est pas réécrite.  
- **Ce que la méthode demandait** : avec une Note B à `5,0`, donc sous `6,0`, la règle de non-engagement de `03` (`§2 bis`) s'appliquait. La lecture rapide **aurait dû écrire « Aucune prédiction causale suffisamment lisible »** à la ligne `3` du résumé, en gardant `0 - 0` et `1 - 1` comme repères d'observation. La réanalyse complète arrive au même chiffre (`5,0`) : le conflit (attaque de PAOK retrouvée contre bloc de Panathinaikos qui concède peu) n'a pas de vainqueur lisible, et aucun autre angle (issue, total de buts, mi-temps) ne dépasse ce niveau.  
- **Mi-temps** : le `0 - 0` figé est la probabilité la plus haute de la boussole, pas une condition remplie : la porte `ET` de la Piste 29 ne l'est pas (multiplicateur `0,76`, PAOK en usure avant la pause). Pour la reverse-analyse : repère de lisibilité **faible**.  
- **Pour la reverse-analyse** : compter ce match comme **non engagé selon la méthode** ; la prédiction figée est évaluée à part, comme observation, et une réussite ou un échec ne dit rien de la méthode.

## En bref (TL;DR)

1. **Scénario (indicatif)** : Panathinaikos presse et dispute le milieu, PAOK cherche Živković à droite ; pause serrée, puis le premier but ouvre le match.  
2. **Scores (indicatifs, repères figés)** : mi-temps `Match nul à la pause (0 - 0)` ; final `Match nul (1 - 1)`, variante `1 - 0` si la charnière Hatzidiakos–Costa tient un Panathinaikos qui crée peu dehors contre le haut de tableau. `MT / Fin` : `X / X`. `1re MT / 2e MT` : `X / X`. Lisibilité du rythme : `Faible — bascule ouverte` (porte `ET` du `0 - 0` non remplie ; un but avant la pause fait `V1` ou `V2`).  
3. **Prédiction causale** : **Aucune prédiction causale suffisamment lisible** : la configuration de PAOK qui a créé et marqué chez les deux premiers (Santamaría, Zafeiris, Živković, Banza, Ndiaye, de retour ou présents) se heurte frontalement au bloc de Panathinaikos qui concède peu contre des `2e` à `9e` (de Vrij, Kamara, Kangwa présents), avec une charnière modifiée sans repère ; la création de Panathinaikos dehors contre le haut de tableau est illisible. La prédiction figée « les deux équipes marquent » est gardée comme observation.  
4. **Note B** : `5,0 / 10` (non engagée).

Passe de contrôle du chiffre faite avant la signature (Lignes 1, 2, 4, Verrous, Note B, TL;DR) : séries de mi-temps et penaltys de Panathinaikos sans moteur ramenés à « sans poids » ; `4 - 0` écartés ; chaque nombre restant porte ses porteurs, ses adversaires et leur présence ce soir.

\[Claude — Claude Duet\]