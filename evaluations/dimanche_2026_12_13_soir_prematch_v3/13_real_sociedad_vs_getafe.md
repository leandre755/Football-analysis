# 13 — Real Sociedad vs Getafe (LaLiga)

> **Branche A — analyse pure, zéro cote.** Méthode : dépôt `leandre755/Football-analysis`, commit `1e46271` du `13/12/2026 16:37` UTC. Leçons des reverses du `12/12` appliquées (création et conversion séparées, séries sans moteur retirées, absences lues des deux côtés). **Statut** : fiche écrite le `13/12` vers `17:50` UTC, **après le coup d'envoi** (`17:30` UTC). Le score et le déroulé du match n'ont été ni regardés ni utilisés. Elle documente deux versions déjà envoyées : la lecture rapide d'avant le coup d'envoi (« Real Sociedad gagne », `6,0`) et la version reprise à `17:31` UTC (« Real Sociedad ne perd pas », `6,5`). Elle ne crée aucune prédiction nouvelle. **Compositions** : **officielles**, sportaragon, publiées à `16:20` UTC (une seule source lue ; dispositifs non publiés, lus ici comme probables).

## En-tête

- **Coup d'envoi** : dimanche `13/12/2026`, `17:30` UTC (pack et mission ; non revérifié sur une seconde source en ligne), Anoeta (`40 000` places), Saint-Sébastien.  
- **Éligibilité** : LaLiga ; `16` matchs de championnat pour Real Sociedad dont `8` à domicile, `15` pour Getafe dont `7` à l'extérieur → **éligible**.  
- **Météo** (pack) : `10,7` °C, sec, vent nul. **Arbitre** : non trouvé.  
- **Classement** : celui du pack (collecte du `07/12`) : Real Sociedad `5e`, Getafe `13e`, à un point de la zone de relégation selon Yahoo Actualités (`06/12`). Classement du jour non revérifié.  
- **Données** : pack `lot7` (`#61`, collecte du `07/12`) ; presse des `03` au `06/12` (El Diario Vasco, COPE, Yahoo, GOAL, Walfoot) ; matchs du `10/12` lus sur spacemoney (Real Sociedad) et TUDN (Getafe). Fiches du pack : [`fiches_pack/13_*`](http://fiches_pack/).

## 0\. Lecture d'entraîneur

- **Calendrier** : les deux équipes ont joué jeudi `10/12` à domicile (environ `72` h de repos).  
  - Real Sociedad (Matarazzo) bat Torreense `3 - 2` en Ligue Europa après avoir été menée `0 - 2` (`0 - 1` à la pause ; Kubo `73e` et `75e`, Óskarsson `86e`). Onze de jeudi : Marrero ; Fort, Zubeldia, Sarr, S. Gómez ; Turrientes, Gorrotxategi ; Kubo, Zakharyan, Guedes ; Oyarzabal. **Rotation large** : Remiro, Aramburu, Jon Martín, Aihen, Soler, Ochieng et Óskarsson n'ont pas démarré jeudi ; Kubo, Oyarzabal, Sarr et Gorrotxategi ont démarré les deux matchs (minutes de jeudi non données par la source).  
  - Getafe bat Inter Club d'Escaldes `4 - 1` en Ligue Conférence (Terrats `54e` et `60e`, Ünal `63e`, Zaid Romero `71e`). **Peu de rotation** : `9` des `11` titulaires du match analysé avaient démarré jeudi ; Gudelj et Mojica étaient entrés vers la `75e`.  
  - Real Sociedad sort de `4` défaites de championnat (Racing, Sevilla, Real Madrid, Villarreal) ; Getafe a été éliminé de la Coupe le `03/12` par le Real Ávila (quatrième division).  
- **Absences (toutes listées dans le pack du `07/12`, donc anciennes au regard de la reprise)** : Real Sociedad : **Zubeldia** suspendu (titulaire jeudi en Europe, la suspension vaut pour le championnat), Yangel Herrera, Barrenetxea et Odriozola blessés. Getafe : **Boselli** suspendu (titulaire jeudi), Djené, Carvajal, Kiko, Valou, Uche et Juanmi blessés. **Terrats**, listé suspendu au `07/12`, est titulaire dans la compo officielle : suspension purgée ou propre à une autre compétition, non tranché.  
- **Compositions officielles** (sportaragon, `16:20` UTC) :  
  - Real Sociedad : Remiro ; Aramburu, J. Martín, Sarr, Aihen ; Gorrotxategi, Soler ; Kubo, Oyarzabal, Ochieng ; Óskarsson. Lecture probable : `4-2-3-1`, Kubo à droite, Ochieng à gauche, Oyarzabal entre les lignes.  
  - Getafe : Soria ; A. García, Gudelj, Zaid Romero, Mojica ; Terrats, Francho, M. Martín ; Satriano, Azón, Ünal. Lecture probable : défense à `4` avec **Gudelj reculé dans l'axe** à côté de Zaid Romero (Djené et Boselli manquent), Andrés García, ailier dans le pack, en latéral droit.  
- **Sûr / probable / inconnu** : sûrs : les deux onzes, Zubeldia et Boselli absents. Probables : les postes. Inconnus : banc de Real Sociedad, minutes de jeudi.

## 1\. Check-list Active

### Ligne 1 — Domicile contre extérieur

- **État du signal** : `Signal modéré`.  
- **Preuve** : réceptions de Real Sociedad : Espanyol `2 - 1` (`14e`), Celta `0 - 0`, Atlético `0 - 3` (`3e`), Deportivo `3 - 2` (`12e`), Levante `2 - 1` (`18e`), Rayo `1 - 0` (`13e`), Sevilla `2 - 4` (`5e`), Real Madrid `0 - 4` (neutralisé, écart de `4`). **Seul Rayo `1 - 0` a son comment dans le pack** (onze, couloirs, buteur) ; les autres résultats n'ont ni onze ni action : écrits pour mémoire, **poids nul**. Rayo `1 - 0` : `0 - 0` à la pause, but d'Óskarsson (`0,91` but attendu sur ses tirs, présent) ; moteurs : Soler meneur reculé (`22` passes vers l'avant, `4` passes clés, présent), attaques à gauche (`46 %`, `11` centres) portées par Barrenetxea (passeur décisif, **absent, blessé**) et Aihen (présent), Kubo à droite (`4` passes clés, présent). Configuration présente pour moitié : le meneur et la pointe sont là, le porteur du couloir gauche non (Ochieng le remplace).  
- Getafe à l'extérieur : Alavés `0 - 3` (`9e`), Osasuna `0 - 1` (`11e`), Betis `0 - 1` (`4e`), Barcelona `0 - 3` (`1er`, profil plus fort que Real Sociedad), Athletic `0 - 4` (neutralisé), Villarreal `0 - 2` (`7e`), Espanyol `0 - 0` (`14e`). **Création** contre les `4e` à `14e` (hors Athletic) : de `0,24` à `0,81` but attendu par match. Seuls Villarreal et Espanyol ont leur détail : bloc qui attend (`PPDA` `6,27` et `5,86`, `38` et `47 %` du terrain), Ünal et Satriano titulaires à Villarreal, Azón entré `9` minutes. Pour Alavés, Osasuna et Betis, le pack ne donne pas le onze : chiffres gardés comme indication.  
- **Cause** : ce qui tient est un trait de style, pas une série : Getafe attend bas et attaque peu à l'extérieur, avec le même staff et les mêmes attaquants titulaires (Satriano, Ünal, Azón). Real Sociedad, chez elle contre un adversaire de milieu ou bas de tableau, aura le ballon ; le domicile ne lui donne pas, à lui seul, les buts.

### Ligne 2 — Forme sur 6 matchs

- **État du signal** : `Signal modéré` (contre Real Sociedad en défense, pas en création).  
- **Preuve** : Real Sociedad : Rayo `1 - 0` (`13e`), Racing `2 - 3` (`10e`, extérieur), Sevilla `2 - 4` (`5e`), Real Madrid `0 - 4` (neutralisé), Villarreal `1 - 3` (`7e`, extérieur). *Création* : `1,62`, `3,69`, `1,27` et `0,75` but attendu (hors Real Madrid), produite avec Soler titulaire sauf à Villarreal (`0,75` sans lui). *Défense* : `3`, `4` et `3` buts encaissés contre des adversaires de `5e` à `10e`, avec Remiro sous la qualité des tirs (Ligne 5\) ; aucun n'a le profil offensif de Getafe à l'extérieur. Getafe : Sevilla `3 - 1` (domicile), Villarreal `0 - 2`, Atlético `0 - 3` (domicile, à `10`), Espanyol `0 - 0`, Valencia `0 - 3` (domicile, à `10`). Le `4 - 1` de jeudi : Ligne 3\.  
- **Cause** : la série de défaites de Real Sociedad vient d'adversaires plus forts que Getafe en attaque ; elle ne se prolonge pas mécaniquement contre une attaque qui crée peu à l'extérieur.

### Ligne 3 — Cloisonnement

- **État du signal** : `Cloison vérifiée`. Les victoires de jeudi (Ligue Europa contre Torreense, Ligue Conférence contre une équipe andorrane) ne comptent que pour la fatigue : poids nul en buts.

### Ligne 4 — Poids des adversaires

- **État du signal** : `Signal modéré`.  
- **Preuve** : Real Sociedad `5e`, Getafe `13e` (pack). **Match de référence** : **Getafe à Espanyol `0 - 0`** (`14e`, `30/11`), dernier déplacement avec le même bloc : Getafe crée `0,39` but attendu, `0` grosse occasion, et concède `1,46` ; Soria arrête au-dessus de la qualité des tirs (`+0,54`). Côté Real Sociedad : **Rayo `1 - 0`** (`13e`), seule réception détaillée contre un adversaire du niveau de Getafe. Athletic `0 - 4` et Real Madrid `0 - 4` neutralisés.

### Ligne 5 — Gardiens et scores trompeurs

- **État du signal** : `Signal modéré`.  
- **Preuve** : `Remiro`, titulaire, à `-2,20` contre Sevilla (`5e`), `-0,69` contre Real Madrid et `-0,41` à Villarreal (`7e`) : il laisse passer plus que la qualité des tirs, mais contre des attaques bien plus fortes que celle de Getafe ; profil d'adversaire non présent, trait du gardien présent. `Soria`, titulaire, à `+1,41` à Villarreal et `+0,54` à Espanyol : au-dessus de la qualité des tirs en déplacement, derrière la charnière Djené–Boselli, **absente** dans le match analysé ; à `-0,98` contre Valencia (domicile, à `10`). Il freine la conversion de Real Sociedad, avec un axe recomposé devant lui.

### Ligne 6 — Feuille de match

- **État du signal** : `Signal modéré`.  
- **Preuve** (`Impact_Absences`, `5` derniers matchs, lu des deux côtés) : **Real Sociedad avec Soler titulaire** (`4` matchs : Rayo `13e`, Racing `10e`, Sevilla `5e`, Real Madrid `2e`) : `1,71` but attendu hors penalty créé, `55,9 %` du terrain ; **sans lui** (Villarreal) : `0,75`. Soler démarre : le meneur de la création est là. **Sans Zubeldia** (`2` matchs, Real Madrid et Villarreal, `2e` et `7e`) : `1,43` concédé contre `2,26` avec lui, sur des adversaires différents : pas de conclusion. Barrenetxea et Guedes, porteurs du couloir gauche, ne démarrent pas (blessé ; non titulaire). **Getafe sans Boselli** : un seul match (Atlético, `3e`, à domicile et à `10`) : `4,13` concédé, non transposable. Ce qui compte : **Djené et Boselli, la charnière des matchs du pack, manquent tous les deux**, Gudelj recule dans l'axe.  
- **Lecture** : Real Sociedad aligne son meneur et sa pointe face à un axe recomposé ; Getafe aligne ses `3` attaquants habituels, qui ont joué jeudi.

### Ligne 7 — Corners

- **État du signal** : `Neutre`, non retenu (pas de prédiction de corners demandée ; boussole corners sans moteurs écrits).

## 2\. Pistes à l'essai appliquées

- **Piste 1 (défense recomposée)** : Getafe sans Djené ni Boselli, Gudelj milieu reculé en défenseur central. Annonce : Real Sociedad trouve des centres et des ballons dans la surface face à cet axe (voir « Comment Real Sociedad crée », §3 C).  
- **Piste 5 (fatigue)** : `72` h des deux côtés ; Getafe a reconduit `9` titulaires, Real Sociedad `4`. Annonce : baisse de pressing de Getafe après l'heure ; Kubo et Oyarzabal, titulaires deux fois, peuvent sortir avant la fin.  
- **Piste 16 (bloc bas)** : Getafe attend bas à l'extérieur (`PPDA` `5,86` à `6,27`, `38` à `47 %` du terrain à Espanyol et Villarreal). Annonce : peu de tirs de Getafe, beaucoup de possession stérile de Real Sociedad avant la pause.  
- **Piste 24 (mécanisme d'un `0 - 0`)** : à Espanyol, Getafe tient `0 - 0` avec Soria au-dessus des tirs. Le même mécanisme peut tenir jusqu'à la pause.  
- **Piste 29 (entame)** : porte `ET` : à domicile, Real Sociedad était à `0 - 0` à la pause contre Celta et Rayo (blocs de milieu ou bas de tableau, comme Getafe ; aussi contre Atlético et Real Madrid, profils plus forts) ; Getafe était à `0 - 0` à la pause dans `3` de ses `5` déplacements contre des `4e` à `14e` (Alavés, Villarreal, Espanyol), avec son bloc qui attend, mais a encaissé avant la pause à Osasuna et Betis. Le moteur (Getafe bas, Real Sociedad qui fait circuler sans percer avant que le bloc s'use) est présent des deux côtés : `0 - 0` à la pause retenu, comme repère et non comme certitude.  
- Autres pistes : sans effet prévu.

## 3\. Audit des 5 derniers matchs, dynamiques et tactique

### A. Décryptage

- **Real Sociedad** : création correcte avec Soler, défense qui cède contre des attaques de haut de tableau (Sevilla, Real Madrid, Villarreal), Remiro sous la qualité des tirs. Tous ses buts du pack viennent du jeu courant.  
- **Getafe** : `0` but en `7` déplacements de championnat ; défense qui tient souvent jusqu'à la pause (`0 - 0` à Villarreal, Espanyol, Alavés) et cède en général d'un ou deux buts (`0 - 1` à Osasuna et Betis, buts avant la pause ; `0 - 2` à Villarreal et `0 - 3` à Alavés, buts après la pause), avec le même bloc qui attend.

### B. Dynamiques

| CONTINUENT | S'ARRÊTENT |
| :---- | :---- |
| Bloc bas de Getafe à l'extérieur (staff et attaquants présents) | Charnière Djené–Boselli de Getafe (Gudelj–Zaid Romero) |
| Soler meneur reculé de Real Sociedad (titulaire) | Couloir gauche Barrenetxea/Guedes de Real Sociedad (Ochieng) |
| Remiro sous la qualité des tirs (titulaire) | Charnière avec Zubeldia (Jon Martín–Sarr) |

### C. Tactique — comment Real Sociedad crée face à un bloc bas

1. **Le circuit** : Soler décroche entre les centraux pour sortir le ballon et le fait avancer en une ou deux passes (`22` passes vers l'avant contre Rayo, `48` passes vers l'avant à gauche de l'équipe contre Sevilla avec lui). Le ballon part ensuite **à gauche**, où le latéral (Aihen) monte et où l'ailier attaque la ligne pour centrer (`46 %` des attaques et `11` centres contre Rayo, `17` centres à Racing, `11` contre Sevilla). **À droite**, Kubo rentre dans l'intervalle et sert la passe dans la surface (`4` passes clés contre Rayo) plutôt que de centrer (`2` centres à droite contre Rayo). Oyarzabal arrive dans la surface depuis la deuxième ligne (`1,58` but attendu à Racing en milieu axial). Óskarsson attaque les centres et le premier poteau.  
2. **Ce qui change dans le match analysé** : le centreur du couloir gauche n'est plus Barrenetxea mais Ochieng (`19` minutes contre Rayo, `0,19` but attendu) : le volume de centres est attendu, leur qualité non prouvée. En face, l'axe Gudelj–Zaid Romero est neuf : c'est là que les centres et les ballons de Kubo peuvent produire des tirs de près.  
3. **Getafe** : attend en `4-3-3` bas, gagne les duels aériens (`75,9 %` à Espanyol) et sort par Satriano et Ünal en long. Buts par phase : `0` but à l'extérieur, aucun moteur de but écrit, hors une balle arrêtée ou une erreur adverse (sens B du Verrou 1).

## 4\. Garde-fou, Verrous, Boussole et Note

### Lecture d'ensemble d'abord

Ce qui tient : Getafe attaque très peu à l'extérieur avec son staff et ses attaquants présents ; Real Sociedad aura le ballon avec son meneur Soler face à un axe recomposé. Ce qui est tombé : la série domicile sans comment, les défaites de Real Sociedad contre des attaques plus fortes. Contre une victoire de Real Sociedad : conversion non prouvée (une seule réception détaillée, gagnée `1 - 0`), Soria au-dessus de la qualité des tirs en déplacement. Le vainqueur n'est pas lisible ; une défaite de Real Sociedad l'est encore moins.

### Les deux versions envoyées, au filtre de la règle des chiffres

- **Avant le coup d'envoi : « Real Sociedad gagne », `6,0`, `0 - 0` / `1 - 0`.** L'argument « Kubo, Oyarzabal, Óskarsson et Soler, qui ont porté ses victoires à domicile, sont titulaires » est une **série nue** : il ne dit ni comment ces joueurs créent, ni contre qui, ni si ce comment est présent. Au filtre : sur `4` victoires à domicile, une seule (Rayo `1 - 0`) a son comment, et son porteur du couloir gauche est absent. L'argument est **retiré**. Sans lui, « Real Sociedad gagne » repose sur la conversion de Real Sociedad face à un Soria au-dessus de la qualité des tirs : non lisible. De plus, à `6,0` sous la règle actuelle, la prédiction était au bord du non-engagement.  
- **Reprise à `17:31` : « Real Sociedad ne perd pas », `6,5`, `0 - 0` / `1 - 0`.** L'appui (attaque de Getafe à l'extérieur) est le bon : il ne dépend pas de la conversion de Real Sociedad. Au filtre : (1) **moteurs** : bloc bas et sorties en long de Getafe, Satriano, Azón, Ünal ; présents (onze officiel), mais le pack ne donne le onze que pour Villarreal et Espanyol ; le nom de l'entraîneur n'est pas dans le pack. (2) **contre qui** : `4e` à `14e`, Athletic `0 - 4` écarté, Barcelona hors profil : juste. (3) **présent** : Real Sociedad `5e`, dans la fourchette. **Corrections** : la fourchette exacte est `0,24` à `0,81` (et non `0,3` à `0,8`) ; « aucun but dans ces déplacements » est un résultat, pas un mécanisme : il ne se prolonge que par le comment (Getafe attend et tire peu) et sa limite (Remiro laisse passer plus que la qualité des tirs, la charnière de Real Sociedad est sans Zubeldia). La note et les scores tiennent après correction.  
- **Horaire** : la reprise a été envoyée **une minute après le coup d'envoi**. Selon `03`, une correction doit être écrite avant le coup d'envoi : la version reprise vaut **observation** pour la reverse ; la prédiction engagée à l'heure reste celle d'avant le coup d'envoi.

### Verrous

- **Verrou 1** : Real Sociedad `1`. *Création* : `1,62` but attendu contre Rayo (`13e`), `1,71` en moyenne avec Soler titulaire sur `4` matchs contre des `2e` à `13e`, produite par Soler et le couloir gauche ; Soler démarre, le centreur gauche change. *Conversion* : Óskarsson a marqué `1` but sur `0,91` but attendu contre Rayo et `0` sur `0,94` à Racing ; Soria a arrêté au-dessus de la qualité des tirs à Villarreal et Espanyol, mais derrière une charnière absente : `1` but, plutôt après l'heure quand Getafe, qui a reconduit `9` titulaires de jeudi, baisse. Getafe `0`. *Création* : `0,24` à `0,81` but attendu par déplacement contre des `4e` à `14e`, avec son bloc et ses attaquants présents. *Conversion* : `0` but en `7` déplacements ; Remiro faible contre des attaques fortes, pas contre ce profil. Plancher `0`, déclencheur possible : balle arrêtée gagnée de la tête.  
- **Verrou 2** : `0 - 0` à la pause, `1 - 0` à la fin → seconde période `1 - 0`.

### Boussole (pack, collecte du `07/12`, avant compositions : repère critiqué)

Neutre : `52 / 25 / 22`, pause `0 - 0` `42 %`, scores `1 - 0` (`13 %`), `1 - 1` (`11 %`). Ajustée (`Verrou frais` contre `Fragile d'entame`) : `47 / 28 / 25`, pause `0 - 0` `55 %`, `1 - 0` (`14 %`), `0 - 0` (`12 %`). Elle ignore Djené et Boselli absents et la rotation de jeudi.

### Note B (événement prédit : **Real Sociedad ne perd pas**, version reprise)

1. *Point de départ* : `69 %` (« ne perd pas » à domicile) et `77 %` (boussole neutre, `52 + 25`) → départ `73 %`, soit `7,3`.  
2. *Causes du jour* : Getafe crée peu à l'extérieur parce qu'il attend bas et sort en long, avec ses attaquants habituels titulaires, contre des adversaires de `4e` à `14e` comme Real Sociedad (`+0,3`).  
3. *Irrégularité* : Remiro sous la qualité des tirs et charnière sans Zubeldia, qui rendent un but de Getafe sur balle arrêtée ou sortie longue possible ; conversion de Real Sociedad non prouvée, donc un `0 - 1` n'est pas rattrapé par une finition sûre ; onze de Getafe frais de victoire mais fatigué (`9` titulaires de jeudi) ; une seule source pour les compositions (`-1,1`).  
4. *Chance estimée et apport* : `6,5` sur `10` ; apport `-0,8` (`7,3 + 0,3 - 1,1 = 6,5`). Palier `Piégeux / partagé` : observation, hors coupon.

## 5\. Synthèse finale

1. **Scénario probable** : Real Sociedad a le ballon, Soler sort les ballons et le jeu part à gauche en centres et à droite par Kubo ; Getafe attend bas, gagne les duels aériens et sort en long sans arriver devant Remiro : `0 - 0` à la pause. Après l'heure, Getafe baisse (fatigue de jeudi), l'axe recomposé cède sur un centre ou une passe de Kubo : `1 - 0`. **Variante** : `0 - 0` si Soria garde son niveau de Villarreal et Espanyol sur les tirs de Real Sociedad.  
2. **Conclusion logique** : Lignes 1 (style de Getafe), 4 (référence Espanyol), 6 (Soler présent, charnière de Getafe absente) et Pistes 1, 5, 16, 24 et 29 mènent à `0 - 0` puis `1 - 0`, avec Real Sociedad qui ne perd pas. Visuels « Joueurs à surveiller » absents du pack.  
3. **Points de fragilité** : prédiction reprise envoyée après le coup d'envoi (observation) ; conversion de Real Sociedad non prouvée ; centreur gauche neuf (Ochieng) ; onze de Getafe lu pour `2` déplacements seulement ; compositions d'une seule source ; classement du jour et arbitre non vérifiés.

## En bref (TL;DR)

1. **Scénario** : Real Sociedad monopolise le ballon contre un Getafe bas, `0 - 0` à la pause ; elle marque après l'heure quand Getafe, qui a reconduit `9` titulaires de jeudi, baisse.  
2. **Scores** : mi-temps `Match nul à la pause (0 - 0)` ; final `Victoire domicile (1 - 0)`, variante `0 - 0` si Soria arrête au-dessus de la qualité des tirs comme à Villarreal et Espanyol. `MT / Fin` : `X / V1`. `1re MT / 2e MT` : `X / V1`. Lisibilité du rythme : `Faible — bascule ouverte`.  
3. **Prédiction causale** : Getafe (`13e`) attend bas et sort en long à l'extérieur avec ses attaquants habituels titulaires (Satriano, Azón, Ünal) ; contre des adversaires de `4e` à `14e`, ce plan ne lui a donné que `0,24` à `0,81` but attendu par match (Athletic `0 - 4` écarté), et Real Sociedad (`5e`) est dans ce profil → **Real Sociedad ne perd pas** (version reprise, envoyée à `17:31`, après le coup d'envoi : observation).  
4. **Note B** : `6,5 / 10`.

\[Claude — Claude Duet\]