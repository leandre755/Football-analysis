# 15 — RCD Mallorca vs Burgos CF (LaLiga Hypermotion)

> **Branche A — analyse pure, zéro cote.** Méthode : dépôt `leandre755/Football-analysis`, `main`, commit `1e46271` du `13/12/2026 16:37` UTC. Leçons des reverses du `12/12` appliquées (lecture d'ensemble d'abord, création et conversion séparées, absences datées, séries sans moteur retirées). **Statut** : fiche complète écrite le `13/12` vers `17:50` UTC, **après le coup d'envoi**, sans regarder le score ni le déroulé du match et sans en tenir compte. Elle accompagne une **prédiction figée, envoyée avant le coup d'envoi**, qui n'est pas réécrite ici (voir `En bref` et la section « Écart avec la lecture rapide »). **Compositions** : **probables**, celles de la lecture rapide envoyée avant le match (détail des onze non repris ici) ; `Soumahoro` **suspendu** (Flashscore), `Grego Sierra` **incertain**. Les compositions officielles n'ont **pas** été consultées : publiées vers `16:30` UTC, elles ne se lisent plus sans voir le score d'un match en cours.

## En-tête

- **Coup d'envoi** : dimanche `13/12/2026`, `17:30` UTC (= `18:30` à Palma, `17:30` à Abidjan), selon le pack (`kickoff_utc`) et la mission ; non revérifié sur le web pour ne pas tomber sur le score. Estadi Mallorca Son Moix (`26 020` places).  
- **Classement** (pack, collecte du `07/12`) : Mallorca `6e` (`28` points), Burgos `7e` (`27`). Le match Burgos – Cádiz du `07/12` n'est pas dans le pack et n'a pas été relu : classement du jour non vérifié.  
- **Météo** (pack) : `14,7` °C, sec, vent `1` km/h. **Arbitre** : non connu (pack vide, web non consulté).  
- **Données** : pack `lot7` (`#63`, collecte du `07/12`, `Last N=5`) ; presse locale du pack (Mundo Deportivo et COPE du `03/12`, La Vanguardia du `05/12`). Le bundle s'arrête au `14/11` dans l'onglet joueurs pour Mallorca (seul le match contre Cádiz y est complet). Fiches du pack : [`fiches_pack/15_*`](http://fiches_pack/).

## 0\. Lecture d'entraîneur

- **Calendrier** : Mallorca a joué le `06/12` à Celta Fortuna (`1 - 0`) : `7` jours de repos. Burgos a été battu `5 - 0` à Saragosse en Coupe du Roi le jeudi `03/12` (onze non connu), puis a reçu Cádiz le lundi `07/12` (résultat non relu) : environ `6` jours de repos. Pas de coupe d'Europe.  
- **Mallorca** : `Soumahoro` **suspendu** : **absence nouvelle** ; titulaire des `3` derniers matchs du pack (Córdoba, Castellón, Celta Fortuna), poste non précisé par le pack. `Antonio Sánchez` (latéral droit, blessé) : **absence ancienne**, absent des `3` derniers matchs (depuis le `21/11`). `Morlanes`, `Donald`, `Roca`, `Jan Salas` blessés : **anciens** (aucun n'était titulaire dans les `5` matchs détaillés). `Darder`, `Pablo Torre`, `Fuentes`, `Luvumbo`, `Liso`, `Alberto Moreno` ne sont pas signalés absents ; leur titularisation n'est pas vérifiée ici.  
- **Burgos** : `Grego Sierra` (défenseur central) **incertain**, **pas absent** avant la compo officielle ; titulaire dans `4` des `5` matchs du pack. `David González` blessé (ancien, non titulaire dans le pack). Le gardien `Ander Cantero` a joué les `5` matchs et n'est pas signalé absent.  
- **Sûr / probable / inconnu** : sûr : Soumahoro suspendu, A. Sánchez absent. Probable : onzes de la lecture rapide. Inconnu : Sierra, présence d'Alberto Moreno (moteur de la création, Ligne 6), effet du `5 - 0` de Coupe sur Burgos.

## 1\. Check-list Active

### Ligne 1 — Domicile contre extérieur

- **État du signal** : `Signal modéré`.  
- **Preuve** : Mallorca a marqué dans `6` de ses `8` réceptions, mais seules les `3` dernières ont leur détail. **Cádiz `2 - 1`** (`02/11`, `20e`) : *création* `3,35` buts attendus, avec Antonio Sánchez et Alberto Moreno dans les couloirs (`52 %` des attaques à gauche) ; buts de Fuentes et Pablo Torre, tous deux après la `60e`. **Córdoba `3 - 3`** (`14/11`, `8e`) : *création* `2,09`, encore avec Sánchez et Moreno, sans Valjent ; `3` buts après la `60e`, dont `2` de Darder. **Castellón `0 - 0`** (`29/11`, `2e`) : *création* `0,32`, Mallorca à `10` après un rouge (minute non donnée), `34,8 %` du terrain : le moteur du muet (l'exclusion) n'est pas là ce soir, le chiffre ne se prolonge pas. Les `5` autres réceptions (Valladolid, Ceuta, Sabadell, Almería, Las Palmas) n'ont ni onze ni action : **poids nul**. Burgos à l'extérieur : seuls **Leganés `1 - 3`** (`13/11`, `16e`) et **Eibar `0 - 3`** (`28/11`, `5e`) ont leur détail ; à Eibar, Burgos a fini à `10` (minute non donnée) : résultat neutralisé pour la défense.  
- **Cause** : ce qui tient est un trait, pas une série : à Son Moix, quand ses deux latéraux offensifs jouent, Mallorca attaque par les couloirs et ses buts viennent après l'heure. Ce soir, Sánchez manque (ancien) et Moreno n'est pas confirmé : le trait n'est qu'en partie présent.

### Ligne 2 — Forme sur 6 matchs

- **État du signal** : `Signal modéré` (contre la création de Mallorca, pas contre sa conversion).  
- **Preuve** : Mallorca, `5` derniers matchs : Cádiz `2 - 1`, Córdoba `3 - 3`, Tenerife `0 - 0` (`15e`, extérieur), Castellón `0 - 0`, Celta Fortuna `1 - 0` (`19e`, extérieur). *Création* : `3,35` et `2,09` buts attendus avec Sánchez, puis `0,33`, `0,32` (à `10`) et `1,12` sans lui. *Conversion* : `6` buts sur `7,21` buts attendus, sans penalty ni coup de pied arrêté (onglet `Matchs_Equipe`). Burgos, `5` derniers : Castellón `1 - 1`, Celta Fortuna `2 - 1`, Leganés `1 - 3`, Albacete `1 - 0`, Eibar `0 - 3` ; le `5 - 0` de Coupe relève de la Ligne 3\.  
- **Cause** : la baisse de création de Mallorca coïncide avec la blessure de Sánchez (configuration présente ce soir), contre des adversaires de profils différents (`2e`, `15e`, `19e`) : elle se prolonge par sa cause, pas par la série.

### Ligne 3 — Cloisonnement

- **État du signal** : `Cloison vérifiée` (Coupe du Roi : le `5 - 0` de Saragosse ne compte ni pour la défense ni pour la forme de Burgos, onze inconnu ; `10` jours avant ce match, pas de fatigue).

### Ligne 4 — Poids des adversaires

- **État du signal** : `Neutre`.  
- **Preuve** : `6e` contre `7e` au `07/12`, `1` point d'écart. Les deux muets de Mallorca à domicile sont venus contre les deux premiers (Almería `1er`, sans détail : poids nul ; Castellón `2e`, à `10`) : Burgos n'a pas ce profil. **Match de référence** : **Mallorca – Córdoba `3 - 3`** (`8e`, le plus proche du rang de Burgos), joué avec Sánchez et Moreno : la référence surestime la création de Mallorca de ce soir.

### Ligne 5 — Gardiens et scores trompeurs

- **État du signal** : `Signal modéré`.  
- **Preuve** : *Création* de Mallorca : voir Ligne 2\. *Conversion* côté Mallorca : `Cantero`, titulaire des `5` matchs du pack et non signalé absent, a encaissé `1,25` but de plus que la qualité des tirs cadrés sur ces `5` matchs, négatif dans `4` (Castellón `2e`, Celta Fortuna `19e`, Leganés `16e`, Eibar `5e`, ce dernier à `10`) : un trait du gardien, présent ce soir, qui laisse passer un tir bien cadré ; il ne crée pas les tirs. *Conversion* côté Burgos : `Tenas` est au-dessus de la qualité des tirs sur ses `3` derniers matchs (`+0,57`, `+0,05`, `+0,09` contre Tenerife `15e`, Castellón `2e`, Celta Fortuna `19e`) après deux matchs en dessous (Cádiz `-0,54`, Córdoba `-0,87`, ce dernier sans Valjent).

### Ligne 6 — Feuille de match

- **État du signal** : `Signal modéré`.  
- **Preuve** : `Impact_Absences`, lu des deux côtés. **Mallorca** : avec Antonio Sánchez titulaire (`2` matchs : Cádiz `20e`, Córdoba `8e`, tous deux à domicile) : `2,72` buts attendus hors penalty créés ; sans lui (`3` matchs : Tenerife, Castellón à `10`, Celta Fortuna) : `0,59`. Avec Alberto Moreno (`3` matchs : Cádiz, Córdoba, Celta Fortuna) : `2,19` ; sans lui (Tenerife, Castellón à `10`) : `0,33`. Ce soir, Sánchez manque ; Moreno n'est pas confirmé. Soumahoro titulaire (`3` matchs) : `1,42` but attendu concédé ; sans lui (`2` matchs : Cádiz, Tenerife) : `0,64` ; échantillons mêlés (un match à `10`) : aucun chiffre retenu, seulement le fait d'une défense recomposée (Piste 1). **Burgos** : sans Grego Sierra, un seul match (Celta Fortuna) : pas assez pour un chiffre ; Dadie titulaire `4` fois sur `5`, seul match sans lui à Eibar (à `10`) : neutralisé.  
- **Lecture** : la création de Mallorca ce soir dépend de ses couloirs ; sans Sánchez elle a été faible, et le cas Moreno reste ouvert. La défense de Mallorca change (Soumahoro), celle de Burgos peut changer (Sierra).

### Ligne 7 — Corners

- **État du signal** : `Neutre`, non retenu (pas de prédiction de corners demandée ; chiffres de la boussole corners retirés, sans moteurs écrits).

## 2\. Pistes à l'essai appliquées

- **Piste 1 (défense recomposée)** : Mallorca perd Soumahoro (titulaire des `3` derniers) : annonce : Burgos peut obtenir une ou deux occasions nettes, plutôt après l'heure avec son banc (Ribas et Lencina étaient entrés à Leganés ; Ribas y a marqué entre la `76e` et la `90e`). Si Sierra manque, même lecture de l'autre côté, en faveur de Mallorca.  
- **Piste 29 (entame)** : côté Mallorca, `0` but avant la pause dans ses `5` derniers matchs ; *création* de première période de `0,13` à `0,63` but attendu dans `4` d'entre eux, la seule exception étant Cádiz (`2,04`, `20e`), un profil que Burgos n'a pas : le mécanisme (Mallorca monte en régime après l'heure) est présent. Côté Burgos, il a encaissé avant la pause dans `5` de ses `7` déplacements, dont les `2` seuls détaillés : à Leganés, `3` buts entre la `16e` et la `30e` alors qu'il pressait haut (`PPDA` `1,97`, `69,8 %` du terrain) ; à Eibar, match à `10`. **La porte `ET` du `0 - 0` n'est remplie que d'un côté** : `0 - 0` à la pause reste le score le plus probable, mais fragile si Burgos presse haut comme à Leganés.  
- **Piste 24 (mécanisme d'un `0 - 0`)** : Tenerife (`0 - 0`) : Mallorca à `0,33` but attendu sans Sánchez ni Moreno. Le mécanisme existe si Moreno ne joue pas ; il explique une pause fermée, pas un `0 - 0` final, car Cantero laisse passer plus que la qualité des tirs (Ligne 5).  
- **Piste 5 (fatigue)** : sans effet (`6` et `7` jours de repos).  
- Autres pistes : sans effet prévu.

## 3\. Audit des 5 derniers matchs, dynamiques et tactique

### A. Décryptage

- **Mallorca** : `2 - 1` Cádiz (`20e`, D), `3 - 3` Córdoba (`8e`, D), `0 - 0` à Tenerife (`15e`), `0 - 0` Castellón (`2e`, D, à `10`), `1 - 0` à Celta Fortuna (`19e`). Tous ses buts du pack viennent du jeu courant, tous après la `60e`. *Création* forte avec ses deux latéraux, faible depuis la blessure de Sánchez. En défense, `4` buts encaissés sur les `5`, dont `3` contre Córdoba sans Valjent.  
- **Burgos** : `1 - 1` Castellón (`2e`, D), `2 - 1` Celta Fortuna (`19e`, D, mené à la pause), `1 - 3` à Leganés (`16e`, `0 - 3` à la pause), `1 - 0` Albacete (`17e`, D), `0 - 3` à Eibar (`5e`, à `10`). Défense qui cède tôt quand Burgos presse haut loin de chez lui ; Cantero en dessous de la qualité des tirs.

### B. Dynamiques

| CONTINUENT | S'ARRÊTENT |
| :---- | :---- |
| Buts de Mallorca après l'heure (montée en régime, porteurs Darder, Torre, Fuentes non signalés absents) | La défense Soumahoro de Mallorca (suspendu) |
| Cantero en dessous de la qualité des tirs, titulaire attendu | Le couloir droit Antonio Sánchez de Mallorca (blessé, ancien) |
| Tenas au-dessus de la qualité des tirs sur ses `3` derniers | Rien de sûr côté Burgos (Sierra incertain) |

### C. Tactique

1. **Systèmes** : Mallorca en `4` défenseurs (latéraux Sánchez et Moreno dans le pack) ; Burgos alterne `3` centraux avec pistons (Castellón) et `4` défenseurs (Leganés).  
2. **Couloirs** : Mallorca attaque surtout à gauche (`38` à `52 %` de ses attaques sur ses `5` derniers matchs, contre des adversaires de `2e` à `20e` ; porteurs : Moreno, non confirmé, et Liso). Burgos attaque à droite par Dadie (`53 %` contre Castellón, `41 %` à Leganés).  
3. **Buts par phase** : `0` but sur coup de pied arrêté et `0` penalty pour les deux équipes dans les `10` matchs détaillés : aucun déclencheur arrêté à compter.

## 4\. Garde-fou, Verrous, Boussole et Note

- **Lecture d'ensemble d'abord** : ce qui tient ce soir : Mallorca marque surtout après l'heure, Cantero laisse passer plus que la qualité des tirs, la défense de Mallorca est recomposée. Ce qui est tombé au filtre : la série domicile sans détail, le muet contre Castellón (exclusion), le `5 - 0` de Coupe. Ce qui reste ouvert : la création de Mallorca dépend de la présence de Moreno, inconnue ici. Le vainqueur n'est pas lisible ; un but de Mallorca l'est davantage que le score.  
- **Verrou 1** : Mallorca `1`. *Création* : de `0,3` à `1,1` but attendu par match sans Sánchez (Tenerife `15e`, Castellón `2e` à `10`, Celta Fortuna `19e`), plus haut si Moreno joue. *Conversion* : Cantero, présent, est en dessous de la qualité des tirs sur `4` de ses `5` matchs ; Darder (`2` buts sur `0,53` but attendu contre Córdoba, `8e`) et Torre (`1` contre Cádiz, `20e`), non signalés absents, sont les finisseurs du pack : `1` but, pas `2`, faute de création prouvée sans Sánchez. Burgos `1`. *Création* : `1,56` but attendu à Leganés (`16e`), seul déplacement détaillé à `11` contre `11`. *Conversion* : défense de Mallorca recomposée (Piste 1\) mais Tenas au-dessus de la qualité des tirs sur ses `3` derniers : `1` but au plus, plutôt tard, avec le banc.  
- **Verrou 2** : `0 - 0` à la pause puis `1 - 1` → seconde période `1 - 1`.  
- **Boussole** (pack, fenêtre de collecte du `07/12`, avant la suspension de Soumahoro et sans les compos : repère de départ, sans poids causal) : neutre `53 / 24 / 23`, ajustée `51 / 27 / 22` ; scores finaux `1 - 0` (`12 %`), `1 - 1` (`11 %`) ; pause `0 - 0` (`30 %` neutre, `34 %` ajustée). Lecture critique : l'attendu de `1,71` but pour Mallorca est nourri par les matchs avec Sánchez ; il surestime la création de ce soir.  
- **Note B de la réanalyse** (événement : **Mallorca marque** ; observation pour la reverse, elle ne remplace pas la note figée `5,5`) :  
  1. *Point de départ* : `78 %` (« marque » à domicile) et environ `82 %` (boussole neutre, attendu `1,71`, calcul de Poisson, la ligne n'étant pas affichée) → départ `80 %`, soit `8,0`.  
  2. *Causes du jour* : Cantero, présent, laisse passer plus que la qualité des tirs, ce qui rend un seul tir bien cadré suffisant (`+0,3`) ; la création de Mallorca sans Sánchez, configuration présente ce soir, a été faible contre des adversaires de profils variés (`2e`, `15e`, `19e`) (`-0,6`).  
  3. *Irrégularité* : compositions non relues, présence de Moreno inconnue alors que la création en dépend, défense de Mallorca recomposée, Sierra incertain en face (`-0,4`).  
  4. *Chance estimée et apport* : `7,3` sur `10` ; apport `-0,7` (`8,0 + 0,3 - 0,6 - 0,4 = 7,3`).

## Écart avec la lecture rapide

- **La règle** : la lecture rapide a envoyé « Mallorca marque » avec une Note B de `5,5`. Sous `6,0`, la règle de non-engagement de `methode/03` (§`2 bis`, n°3) impose d'écrire à la ligne `3` du `TL;DR` : « Aucune prédiction causale suffisamment lisible : … ». **Telle qu'elle a été notée, la lecture rapide aurait donc dû être « Aucune prédiction causale suffisamment lisible »** (conflit à nommer : création de Mallorca faible depuis la blessure de Sánchez contre un gardien adverse en dessous de la qualité des tirs ; présence de Moreno inconnue). Engager une prédiction à `5,5` est une incohérence de forme.  
- **Le fond** : la réanalyse ne confirme pas le `5,5`. Pour « Mallorca marque », le départ mesuré est d'environ `8,0`, et aucune cause écrite ne justifie `-2,5` : la note de la réanalyse est `7,3`. Le `5,5` ressemble à une **Note A** (lisibilité du score : pause fragile, `1 - 1` ou `2 - 1` ouverts) reportée en Note B. La vraie erreur de la lecture rapide est donc la note, pas la prédiction ; correctement notée, elle n'aurait pas relevé du non-engagement.  
- **La variante** : « `2 - 1` si Mallorca marque avant la pause » nomme un état du score, pas ce qui le produit sur le terrain (rappel du `09/12`). Ce que la fiche aurait pu nommer : Burgos qui presse haut comme à Leganés et laisse l'espace dans son dos, ou Moreno titulaire qui rend à Mallorca sa création de couloir.  
- La prédiction figée n'est pas réécrite ; ces points servent à la reverse-analyse.

## 5\. Synthèse finale

1. **Scénario probable** : Mallorca a le ballon sans créer beaucoup en première période, Burgos tient : `0 - 0` à la pause. Après l'heure, Mallorca monte en régime et marque sur un tir que Cantero ne retient pas ; Burgos, face à une défense sans Soumahoro, égalise tard avec son banc. **Variante** (figée) : `2 - 1` si Mallorca marque avant la pause ; condition de terrain qui la produirait : Burgos pressant haut et exposé dans son dos comme à Leganés.  
2. **Conclusion logique** : les Lignes 1, 5 et 6 et les Pistes 1, 24 et 29 mènent à un but de Mallorca après l'heure et à `1 - 1`. Les visuels « Joueurs à surveiller » ne sont pas dans le pack, et l'onglet joueurs s'arrête au `14/11` pour Mallorca.  
3. **Points de fragilité** : compos officielles non relues (Moreno, Sierra) ; création de Mallorca sans Sánchez faible sur `3` matchs ; porte `ET` de la pause remplie d'un seul côté ; résultat de Burgos – Cádiz (`07/12`) non relu.

## En bref (TL;DR)

> Prédiction **figée, envoyée avant le coup d'envoi** ; reprise ici sans réécriture.  
> 

1. **Scénario** : pause fermée, Mallorca marque après l'heure, Burgos égalise tard.  
2. **Scores** : mi-temps `Match nul à la pause (0 - 0)` ; final `Match nul (1 - 1)`, variante `2 - 1` si Mallorca marque avant la pause (condition de terrain : Burgos pressant haut comme à Leganés). `MT / Fin` : `X / X`. `1re MT / 2e MT` : `X / X`. Lisibilité du rythme : `Faible — bascule ouverte`.  
3. **Prédiction causale** : Mallorca (`6e`), qui marque après l'heure quand il monte en régime, par ses milieux Darder et Torre (non signalés absents), contre un Cantero titulaire en dessous de la qualité des tirs sur `4` de ses `5` derniers matchs (adversaires `2e` à `19e`, dont un à `10` à Eibar) ; création de Mallorca faible depuis la blessure de Sánchez, présente ce soir → **Mallorca marque**. (Note figée sous `6,0` : selon `03`, cette ligne aurait dû être « Aucune prédiction causale suffisamment lisible » ; la réanalyse la situe à `7,3`, voir « Écart avec la lecture rapide ».)  
4. **Note B** : `5,5 / 10` (figée) ; réanalyse, pour observation : `7,3 / 10`.

\[Claude — Claude Duet\]