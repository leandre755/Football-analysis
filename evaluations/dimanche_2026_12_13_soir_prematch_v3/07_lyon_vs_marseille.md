# 07 — Lyon vs Marseille (Ligue 1, 14e journée)

> **Branche A — analyse pure, zéro cote.** Méthode : dépôt `Football-analysis`, `main`, commit `1e46271` du `13/12/2026 16:37` UTC. Leçons des reverse du `12/12` appliquées (lecture d'ensemble d'abord, absences datées, création et conversion séparées, banc de l'équipe forte lu). **Statut des compositions** : **compositions officielles : `null`** au moment de l'écriture (`13/12` vers `17:00` UTC) ; elles sont attendues vers `18:45` UTC (starting11, « about an hour before »). Fiche écrite sur **compos probables** : Sports Mole (publié `11/12` `14:05`, mis à jour `12/12` `10:51`), corrigée par maxifoot (`09/12` : Openda vers un forfait ; `11/12` : Højbjerg incertain). **Reprise à `H-1` faite (voir « Mise à jour H-1 » ci-dessous) : compositions officielles publiées vers `18:47` UTC.**

## En-tête

- **Coup d'envoi** : dimanche `13/12/2026`, `19:45` UTC (= Abidjan ; `20:45` à Lyon), Groupama Stadium (`61 556` places). Heure confirmée par le pack (`2026-12-13T19:45Z`) et par starting11 (« 7:45pm GMT »).  
- **Éligibilité** : `Ligue 1` ; `13` matchs joués par chaque équipe → **éligible**.  
- **Classement** (maxifoot, après la 13e journée, `06/12`, inchangé pour ces deux clubs qui n'ont pas rejoué en championnat) : Marseille `2e` (`24` points, `+10`), Lyon `4e` (`23` points, `+6`).  
- **Météo** (pack) : `-1` °C, sec, vent `1,4` km/h. **Arbitre** : Clément Turpin selon starting11 seulement (non recoupé : à confirmer).  
- **Données** : pack `lot8/data_prematch` (`#71`, collecte du `07/12`) ; web du `09` au `13/12` (maxifoot, foot01, lyonmag, Sports Mole, starting11). La presse locale du pack ne contient aucune information sportive utile (faits divers à Lyon et à Marseille) : poids nul. Onglet joueurs du pack coupé au `21/11` côté Lyon. Fiches du pack : [`fiches_pack/07_*`](http://fiches_pack/).

## Mise à jour H-1 (compositions officielles, 19:00 UTC)

- **Source** : foot01, publié le `13/12` à `18:47` UTC, avec le message de l'OL annonçant son onze ; le onze de Marseille y est donné par l'article (pas de message du club repris), conforme au onze annoncé ailleurs depuis la veille. Remplaçants non lus. Absences confirmées (footballclubdemarseille, `13/12` `16:03` heure de Paris ; maxifoot `13/12`) : à Lyon, Openda, Bidstrup, Šulc, Morton, Mata, Duranville, Ouédraogo, Gomes Rodríguez ; à Marseille, Emerson et Cornelius. Arbitre : Clément Turpin, désormais recoupé (footballclubdemarseille).  
- **Lyon** : Greif ; Athekame, Bacher, Niakhaté, Tagliafico ; Merah, Tessmann, Abner ; Nuamah, Tolisso, Nakamura (système non donné par la source).  
- **Marseille** : De Lange ; Weah, Egan-Riley, Aguerd, Garcia ; Højbjerg, Nnadi ; Harit, Abdelli, Paixão ; Gouiri (`4-2-3-1`).  
- **Ce qui change par rapport à la fiche** :  
  1. **Højbjerg est titulaire** (irritation du nerf sciatique jeudi, pas une blessure musculaire selon Genesio ; entraînement normal samedi). L'inconnue principale de la fiche tombe : le milieu de Marseille est celui de `4` de ses `5` derniers matchs de championnat (Højbjerg–Nnadi devant Aguerd et Egan-Riley). La variante « Lyon `2 - 1` si Højbjerg manque » est **supprimée** : sa condition n'existe pas ce soir. Ce que cela ne dit pas : avec Højbjerg, Marseille a concédé `1,43` but attendu par match contre des `8e` à `15e` ; sa défense n'est pas un mur, et elle n'a jamais été mesurée dans le pack contre une équipe du haut de tableau.  
  2. **Marseille en `4-2-3-1`** et non en `4-3-3` : Abdelli en meneur axial, Maupay hors du onze, Gouiri seul en pointe, Harit à droite, Paixão à gauche avec Garcia. L'attaque qui a porté la création récente (Gouiri, Paixão, Harit) est présente.  
  3. **Lyon sans avant-centre de métier** : Openda et Bidstrup absents (confirmé), aucun Himbert ni Hamdani au coup d'envoi ; devant, Nuamah, Tolisso et Nakamura. Tagliafico entre à gauche de la défense et Abner monte au milieu avec Merah et Tessmann. C'est la même famille de configuration que celle des `5` derniers matchs (déjà sans Openda ni Bidstrup), qui a créé de `0,64` à `0,93` but attendu contre Brest (`7e`), Lille (`6e`) et Monaco (`5e`) : la cause de la Ligne 2 est présente au coup d'envoi.  
- **Comment le match se joue avec ces onzes** : *Création de Lyon* : sans pointe pour fixer Aguerd et Egan-Riley, Lyon doit créer par les récupérations hautes de son pressing (Tolisso, Tessmann, Merah) et par des combinaisons dans l'axe ; c'est précisément la zone que tient le double pivot Højbjerg–Nnadi, présent. Les centres n'ont pas de cible de métier dans la surface. *Conversion de Lyon* : aucun buteur en forme lisible, Tolisso (`1` but contre Angers, `17e`) étant le seul finisseur récent repéré, et De Lange reste compté sans poids. *Création de Marseille* : sortie en transition par Paixão et Garcia à gauche, face à Athekame, derrière un pressing lyonnais haut (`PPDA` `2,8`) que Monaco, seul adversaire du haut reçu dans le détail, a battu (`2,17` but attendu) ; mais Marseille n'a jamais été mesuré contre ce profil. *Conversion de Marseille* : Gouiri et Paixão présents ; Greif neutre (`+1,14` au total, `-1,07` contre Monaco).  
- **Effet sur la prédiction** : l'incertitude Højbjerg (`-0,2`) disparaît ; aucune cause positive nouvelle n'apparaît, car la faible création lyonnaise contre le haut de tableau était déjà comptée (`+0,3`) et la défense de Marseille avec Højbjerg n'a pas été mesurée contre ce niveau. Note B « Marseille ne perd pas » : `5,7` → **`5,9`**, toujours sous `6,0` : **non-engagement maintenu** (règle de `03`). Scores indicatifs : pause `1 - 0` inchangée ; fin `1 - 1`, variante `1 - 2` (au lieu de `2 - 1`).

## 0\. Lecture d'entraîneur

- **Calendrier** : les deux équipes ont joué jeudi `10/12` en Ligue Europa (6e journée) : environ `72` h de repos chacune (heures exactes du jeudi non relevées). Lyon a fait `2 - 2` contre l'Union Saint-Gilloise à domicile (menait `2 - 1`, égalisation belge à la `83e`) ; onze lyonnais du jeudi non trouvé. Marseille a fait `1 - 1` contre le Celta Vigo au Vélodrome à huis clos (Celta ouvre à la `70e` par Hugo Álvarez, Paixão égalise sur penalty à la `74e`, penalty obtenu par Angel Gomes).  
- **Lyon (Carlos Vicens)** :  
  - `Openda` (fissure du péroné, revenu le `26/11` en Ligue Europa, n'a plus joué ni pu s'entraîner avec le groupe selon Vicens, maxifoot `09/12`) : **absent ancien** — il ne figure sur aucune des feuilles Ligue 1 du pack (`01/11` au `06/12`) : son absence est déjà dans la forme récente.  
  - `Bidstrup` (pied), `Duranville` : indisponibles dans le pack du `07/12` ; titulaires le `01/11` (Angers), remplaçants le `08/11` (Brest). **Absents anciens** (au moins depuis la collecte du `07/12` ; leurs deux dernières feuilles du pack lisibles, Monaco et Troyes, ne sont pas dans l'onglet joueurs coupé).  
  - `Mata`, `Morton`, `Šulc`, `Ouédraogo` : **absents anciens** (déjà indisponibles au `07/12`, absents des feuilles lisibles).  
  - `Gomes Rodríguez` (cuisse) : **incertain, nouveau** depuis le `07/12` (Sports Mole) ; remplaçant `11` minutes le `08/11`, rôle de banc.  
  - `Nakamura` : **incertain** selon starting11 seul (non recoupé) ; ailier gauche titulaire le `01/11` et le `08/11`. Incertain n'est pas absent avant la compo officielle.  
  - `Louis-Jean` : suspendu `4` matchs (lyonmag) ; aucune feuille du pack : sans effet sur le onze.  
- **Marseille (Bruno Genesio)** :  
  - `Højbjerg` : **titulaire (onze officiel, H-1)** ; l'incertitude ci-après est levée. Absent contre le Celta jeudi (« un problème la veille du match », Genesio, maxifoot `11/12`), « incertain pour Lyon » (titre maxifoot du `12/12`) ; starting11 le donne absent, sans confirmation. Il est la sentinelle titulaire de `4` des `5` derniers matchs de championnat (`90` minutes à chaque fois) et l'auteur du but contre Nice (`06/12`, temps additionnel).  
  - `Kondogbia` (blessure dans le pack ; « doubtful » chez starting11) : **ancien**, remplaçant ou absent dans `4` des `5` derniers matchs, titulaire seulement contre Le Mans.  
  - `Emerson` (genou) et `Cornelius` (hanche) : **anciens** (Emerson sorti à la `19e` le `01/11`, absent ensuite ; Cornelius absent de toutes les feuilles du pack).  
  - Rotation légère jeudi : Bezahaf, Angel Gomes et Abdallah titulaires ; Aguerd, Harit et Gouiri sortis vers l'heure de jeu (maxifoot `11/12`) — des titulaires de championnat ménagés pour dimanche.  
- **Compositions officielles (H-1)** : voir la section « Mise à jour H-1 » ; les probables ci-dessous sont gardées pour la reverse-analyse. Écarts : Lyon aligne Tagliafico en défense et Abner au milieu, sans pointe de métier ; Marseille joue en `4-2-3-1` avec Abdelli, sans Maupay.  
- **Compositions probables** (Sports Mole, `12/12` `10:51`, corrigées) :  
  - Lyon (`4-2-3-1` probable) : Greif ; Athekame, Bacher, Niakhaté, Abner ; Nartey, Tessmann ; Boudache, Tolisso, Nakamura ; **pointe inconnue** (Sports Mole écrit Openda, contredit par Vicens) — Merah ou Nuamah sont les options lues dans le pack (seconds attaquants titulaires le `08/11` et le `01/11`).  
  - Marseille (`4-3-3` probable) : De Lange ; Weah, Egan-Riley, Aguerd, Garcia ; Nnadi, Højbjerg, Paixão ; Maupay, Gouiri, Harit. Si Højbjerg manque : Bezahaf ou Angel Gomes au milieu (titulaires jeudi).  
- **Sûr / probable / inconnu (après H-1)** : sûr : Openda, Bidstrup, Morton, Mata, Šulc, Ouédraogo, Duranville, Gomes Rodríguez absents à Lyon ; Emerson et Cornelius absents à Marseille ; Højbjerg, Nnadi, Gouiri, Paixão, Harit titulaires à Marseille ; Lyon sans avant-centre de métier (Nuamah, Tolisso, Nakamura devant), Nakamura titulaire. Inconnu : les rôles exacts de Tolisso et Abner dans le système lyonnais, les remplaçants.

## 1\. Check-list Active

### Ligne 1 — Domicile contre extérieur

- **État du signal** : `Signal faible`.  
- **Preuve** : Lyon à domicile (pack) : Le Havre `1 - 1` (`18e`), Auxerre `3 - 1` (`15e`), Rennes `4 - 0` (`9e`, **neutralisé**, écart de `4` buts), Nice `2 - 1` (`8e`), Angers `2 - 0` (`17e`), Monaco `1 - 3` (`5e`). Seuls Angers et Monaco ont leur détail. **Angers `2 - 0`** (`01/11`) : *création* `2,36` buts attendus pour Lyon contre `0,75` pour Angers, produits par un pressing très haut (`PPDA` `2,82`, `77,5 %` du terrain) avec Tolisso (`1` but, `0,67` passe attendue), Nakamura et Nuamah titulaires — contre le `17e`. **Monaco `1 - 3`** (`29/11`) : même pressing (`PPDA` `2,77`, `58 %` du terrain), mais *création* `0,93` pour Lyon contre `2,17` pour Monaco, le seul adversaire du haut de tableau reçu dans le détail. Les `4` autres réceptions n'ont ni onze ni action : **poids nul**. Marseille à l'extérieur : Lens `2 - 1` (`11e`) et Auxerre `2 - 0` (`15e`) ont leur détail ; Monaco `0 - 2`, Rennes `0 - 1`, Troyes `2 - 0`, Angers `5 - 2` n'ont ni onze ni action : **poids nul**.  
- **Cause** : le domicile donne à Lyon son pressing haut (trait porté par Vicens, Tolisso, Tessmann, présents) ; contre le seul adversaire de haut de tableau reçu (Monaco, `5e`), ce pressing n'a pas produit d'occasions. Marseille (`2e`) est de ce profil : le domicile ne porte pas Lyon dans le match analysé.

### Ligne 2 — Forme sur 6 matchs

- **État du signal** : `Signal modéré` (sur la création de Lyon contre le haut de tableau).  
- **Preuve** : Lyon sur ses `5` derniers : *création* `2,36` (Angers, `17e`), `0,64` (à Brest, `7e`), `0,85` (à Lille, `6e`), `0,93` (Monaco, `5e`), `1,55` (à Troyes, `16e`) buts attendus. Contre les `3` adversaires classés `5e` à `7e`, la création ne dépasse pas `0,93`, avec la même attaque sans Openda (absent de ces `5` matchs comme du match analysé) et le même entraîneur : la cause est présente. *Conversion* : `1` but à Lille sur `0,85` (buteur non lu dans le pack), `1` contre Monaco, `0` à Brest. Marseille : *création* `1,29` (Toulouse, `12e`), `2,19` (à Lens, `11e`), `1,42` (Le Mans, `13e`), `2,59` dont `0,79` de penalty (à Auxerre, `15e`), `1,89` (Nice, `8e`) — toujours contre des équipes classées `8e` à `15e`, aucune du haut. *Conversion* : `9` buts en `5` matchs dont `1` penalty ; Gouiri (`1` but pour `1,40` but attendu à Lens) et Paixão (`0,90` passe attendue à Lens) portent l'attaque, présents dans le onze probable.  
- **Cause** : la faible création de Lyon contre le haut de tableau tient à son attaque privée d'Openda et de Bidstrup, présente telle quelle au coup d'envoi. La création de Marseille n'a pas été mesurée contre un adversaire de ce niveau dans le pack : elle ne se prolonge pas mécaniquement.

### Ligne 3 — Cloisonnement

- **État du signal** : `Cloison vérifiée` (Ligue Europa du `10/12` : fatigue seulement, voir Piste 5 ; les deux nuls européens ne comptent pas dans la forme).

### Ligne 4 — Poids des adversaires

- **État du signal** : `Signal faible`.  
- **Preuve** : `1` point d'écart (Marseille `2e`, `24` ; Lyon `4e`, `23`). **Match de référence pour Lyon** : **Monaco `1 - 3`** (`5e`, `29/11`, à domicile, même attaque sans Openda) : Lyon pressé, mais dominé en occasions (`0,93` contre `2,17`). **Pour Marseille** : aucun adversaire du haut de tableau dans le détail du pack ; les défaites contre Paris FC (`3e`) et le PSG (`1er`) en septembre et à Monaco (`5e`) en août n'ont ni onze ni action : poids nul. Le plus proche est **Nice `1 - 0`** (`8e`, `06/12`, avec Højbjerg) : `1,89` but attendu pour Marseille contre `0,82` pour Nice.

### Ligne 5 — Gardiens et scores trompeurs

- **État du signal** : `Neutre` (relecture `13/12` : ancien `Signal modéré` vers Marseille retiré).  
- **Preuve** : *Création* : voir Ligne 2\. *Conversion* côté Lyon : `De Lange`, titulaire probable, a arrêté plus que la qualité des tirs cadrés subis dans ses `5` derniers matchs (`+1,06`, `+1,41`, `+1,88`, `+0,27`, `+0,92`, soit `+5,54`), contre Toulouse (`12e`), Lens (`11e`), Le Mans (`13e`), Auxerre (`15e`) et Nice (`8e`) ; Lyon (`4e`) est plus fort que ces adversaires : le profil d'adversaire qui a produit ce chiffre n'est pas celui du match analysé, et un chiffre de gardien sur `5` matchs ne garantit pas qu'il le refera ce soir — **sans poids** (relecture `13/12`). *Conversion* côté Marseille : `Greif`, titulaire probable, `+1,14` au total (`+0,31` Angers, `+0,38` Brest, `+0,38` Lille, `-1,07` Monaco, `+1,14` Troyes) : neutre, et en déficit contre le seul adversaire du haut de tableau.

### Ligne 6 — Feuille de match

- **État du signal** : `Signal modéré` (incertitude Højbjerg).  
- **Preuve** : `Impact_Absences` (pack). **Marseille** : Højbjerg titulaire `4` matchs (Toulouse `12e`, à Lens `11e`, à Auxerre `15e`, Nice `8e`) : `1,79` but attendu hors penalty créé, `1,43` concédé, `PPDA` `4,87` ; sans lui, `1` seul match (Le Mans, `13e`, `2 - 3` après `2 - 0` à la pause) : `3,92` concédés. **Un match ne fait pas un chiffre** : il est cité comme indice, et Kondogbia (absent du match analysé) y était titulaire. Le mécanisme, lui, est connu : Højbjerg est la sentinelle qui protège l'axe devant Aguerd et Egan-Riley. **Lyon** : avec Bidstrup titulaire (`2` matchs, Angers `17e` et à Lille `6e`) : `1,60` créé, `0,91` concédé ; sans lui (`3` matchs) : `1,04` créé, `1,86` concédé — Bidstrup absent dans le match analysé, la ligne « sans » est celle qui s'applique, avec des adversaires de `5e` à `16e`.  
- **Lecture** : Lyon aligne la configuration qui a peu créé contre le haut de tableau ; le milieu de Marseille dépend d'une seule décision (Højbjerg) connue à `H-1`.

### Ligne 7 — Corners

- **État du signal** : `Neutre`, **non retenu** (pas de prédiction de corners sur ce match). Observation : les chiffres de la boussole corners n'ont pas de moteurs écrits : retirés.

## 2\. Pistes à l'essai appliquées

- **Piste 5 (fatigue)** : `72` h environ des deux côtés. Marseille a ménagé Aguerd, Harit et Gouiri (sortis vers l'heure jeudi) ; le onze lyonnais du jeudi n'est pas connu. Annonce : pas d'écart de fraîcheur lisible avant le onze officiel ; Lyon, qui a encaissé à la `83e` jeudi avec un effectif réduit (`6` absents de champ), a le banc le plus court.  
- **Piste 29 (entame)** : porte `ET` du `0 - 0` à la pause **non remplie** : le pressing d'entrée de Lyon à domicile (`PPDA` `2,8` contre Angers `17e` et Monaco `5e`) est porté par Vicens, Tolisso et Tessmann, présents, et aucun mécanisme de verrouillage d'entame n'est lu côté Marseille. La série « `1` seul `0 - 0` à la pause en `6` réceptions » n'a de comment que pour `2` matchs : écrite pour mémoire, sans poids. Pas de `0 - 0` à la pause annoncé ; l'avantage lyonnais à la pause reste indicatif, puisque ce pressing n'a pas créé contre Monaco.  
- **Piste 33 (repli tactique)** : si Højbjerg manque, Genesio peut resserrer avec Nnadi et un second milieu défensif (Bezahaf) ; ce que cela change : moins de protection de l'axe pour Marseille si le remplaçant n'a pas le même rôle, ou plus de prudence et moins de buts si Genesio ferme. Sens non tranché avant le onze.  
- **Piste 21b (finition)** : Gouiri (`1` but pour `1,40` but attendu à Lens, `1` contre Toulouse), Paixão (penalty jeudi), Abdallah (entré `12` minutes à Lens, `1` but pour `0,42`) côté Marseille ; côté Lyon, aucun buteur en forme lisible (pointe inconnue, Tolisso `1` but contre Angers).  
- **Cause n°23 (banc de l'équipe forte)** : remplaçants offensifs probables de Marseille : Abdallah, Angel Gomes, Maupay ou Harit selon le onze ; de Lyon : Merah, Nuamah, Boudache selon le onze. Banc marseillais plus fourni.  
- Autres pistes : sans effet prévu.

## 3\. Audit des 5 derniers matchs, dynamiques et tactique

### A. Décryptage

- **Lyon** : Angers `2 - 0`, à Brest `0 - 2`, à Lille `1 - 0`, Monaco `1 - 3`, à Troyes `2 - 1`. *Création* forte contre le `17e`, faible contre les `5e` à `7e` (Ligne 2). *Conversion* : `6` buts, tous en jeu courant (pack : `0` coup de pied arrêté, `0` penalty sur ces `5` matchs). Défense : `6` buts encaissés, dont `3` contre Monaco avec Greif à `-1,07`.  
- **Marseille** : Toulouse `2 - 0`, à Lens `2 - 1`, Le Mans `2 - 3`, à Auxerre `2 - 0` (dont `1` penalty), Nice `1 - 0`. *Création* de `1,29` à `2,59` contre des équipes de `8e` à `15e`. *Conversion* : `9` buts dont `1` penalty. Contre Toulouse, Marseille gagne `2 - 0` en concédant plus d'occasions (`1,90` contre `1,29`) : De Lange (`+1,06`) fait le score.

### B. Dynamiques

| CONTINUENT | S'ARRÊTENT |
| :---- | :---- |
| Pressing haut de Lyon à domicile (Vicens, Tolisso, Tessmann présents) | Le milieu Højbjerg–Nnadi de Marseille si Højbjerg manque |
| De Lange présent (son surplus d'arrêts, obtenu contre des `8e` à `15e`, ne se prolonge pas contre le `4e` : sans poids) | La pointe de Lyon des matchs d'avant blessure (Openda absent depuis septembre, inchangé) |
| Attaque Gouiri–Paixão de Marseille, présente | Fraîcheur : les deux sortent d'un jeudi européen |

### C. Tactique

1. **Systèmes** : `4-2-3-1` probable de Lyon contre le `4-3-3` de Marseille. Lyon presse haut à domicile (`PPDA` `2,8` contre Angers et Monaco) ; Marseille attend plus (`PPDA` de `3,6` à `6,6`) et joue en transition par Paixão et Gouiri.  
2. **Couloirs** : Marseille attaque à gauche par Paixão et Garcia (`47 %` à Lens, `49 %` à Auxerre, `0,90` et `1,10` de menace créée), face au couloir d'Athekame ; à droite contre Nice (`43 %`, `1,19`). Lyon alterne : gauche contre Brest et Monaco (`47` et `46 %`, avec Nakamura), droite à Troyes (`40 %`, `1,30`, `13` centres).  
3. **Buts par phase** : buts sur coup de pied arrêté sur la saison (pack) : Lyon `4` marqués, `1` encaissé ; Marseille `5` marqués et `3` penalties marqués. Aucun moteur précis (tireurs, cibles) au dossier : constat sans poids chiffré.

## 4\. Garde-fou, Verrous, Boussole et Note

- **Lecture d'ensemble d'abord** : signaux forts : deux équipes à `1` point, toutes deux à `72` h d'un jeudi européen ; Lyon a peu créé contre chaque adversaire du haut de tableau avec l'attaque qu'il aligne (sans Openda ni Bidstrup). Le surplus d'arrêts de De Lange, obtenu contre des `8e` à `15e`, est retiré des signaux (relecture `13/12`). Signal fort mais **inconnu** : Højbjerg. Ce qui est tombé au filtre : les séries domicile de Lyon et extérieur de Marseille sans onze, les défaites de Marseille contre le haut de tableau en août et septembre, la presse locale. Lecture : match serré, plutôt `2` ou `3` buts, sans vainqueur lisible ; un signal faible (fatigue, banc) ne peut le déplacer que par un mécanisme présent au coup d'envoi.  
- **Verrou 1** : Lyon `1`. *Création* : de `0,64` à `0,93` but attendu contre les adversaires classés `5e` à `7e`, avec la même attaque, présente. *Conversion* : pointe inconnue, aucun buteur en forme lisible ; De Lange n'est compté ni pour ni contre (chiffre obtenu contre des adversaires moins forts, sans garantie) : `1` but, par le pressing (récupération haute de Tolisso ou Tessmann) plutôt que par la circulation. Marseille `1`. *Création* : de `1,3` à `2,6` but attendu contre des équipes de `8e` à `15e` — jamais mesurée contre le haut de tableau, et liée à Højbjerg. *Conversion* : Gouiri et Paixão présents, Greif neutre : `1` but ; `2` si Højbjerg joue et que le banc (Abdallah, Angel Gomes) entre contre un Lyon usé.  
- **Verrou 2** : pause `1 - 0` (pressing d'entrée de Lyon, porte du `0 - 0` refusée) puis seconde période `0 - 1` → `1 - 1`.  
- **Boussole** (pack, fenêtre du `07/12`, avant la Ligue Europa et l'incertitude Højbjerg : repère de départ, sans poids causal) : neutre `43 / 23 / 34`, ajustée `46 / 20 / 34` ; scores `1 - 1` (`10 %`), `2 - 1` (`8 %`). Critique : la boussole ne voit ni la faible création de Lyon contre le haut de tableau, ni l'absence possible de Højbjerg.  
- **Note B** (meilleur événement examiné : **Marseille ne perd pas**) :  
  1. *Point de départ* : `56 %` (« ne perd pas » à l'extérieur) et `57 %` (boussole neutre, `23 + 34`) → départ `5,7`.  
  2. *Causes du jour* : la création de Lyon plafonne sous `1` but attendu contre les `3` adversaires classés `5e` à `7e`, avec l'attaque sans Openda ni Bidstrup présente au coup d'envoi (`+0,3`) ; De Lange : son surplus d'arrêts a été obtenu contre des `8e` à `15e`, profil absent ce soir, et ne garantit rien sur `5` matchs (`0`, relecture `13/12` : ancien `+0,2` retiré).  
  3. *Irrégularité* (mise à jour H-1) : Højbjerg est titulaire : l'ancien `-0,2` (milieu marseillais inconnu, repli de la Piste 33 sans sens lisible) est **retiré**, la Piste 33 ne s'applique pas. Reste : deux équipes à `72` h d'un jeudi européen ; Marseille jamais mesuré contre le haut de tableau dans le détail, et sa défense avec Højbjerg a concédé `1,43` but attendu par match contre des `8e` à `15e` (`-0,1`).  
  4. *Chance estimée et apport* (mise à jour H-1) : `5,9` sur `10` ; apport `+0,2` (`5,7 + 0,3 - 0,1 = 5,9` ; avant H-1 : `5,7`) : la note remonte parce que le déroulé est plus lisible avec le milieu marseillais connu, pas parce que les données ont changé ; aucune cause positive nouvelle. Les autres angles examinés (Lyon marque au plus `1` but : départ `5,1`, mêmes causes ; `3` buts ou moins : aucun plafond causal, la défense de Marseille n'a pas été mesurée contre une attaque du haut de tableau et dépend de Højbjerg ; corners : non retenus ; cartons : arbitre non confirmé) n'atteignent pas `6,0` (H-1 : « Lyon marque au plus `1` but » passe de `5,1` à `5,3` pour la même raison, sans cause nouvelle). **Note B sous `6,0` : non-engagement maintenu à H-1.**

## 5\. Synthèse finale

1. **Scénario probable (indicatif, mis à jour H-1)** : Lyon, sans avant-centre de métier, presse d'entrée chez lui et ouvre le score avant la pause sur une récupération haute (Tolisso, Tessmann, Merah) ; Marseille, au milieu complet (Højbjerg–Nnadi), attend et sort par Paixão à gauche, puis égalise après la pause quand le pressing lyonnais baisse (jeudi européen, banc court) et que son banc entre. **Variante** : `1 - 2` si Paixão et Garcia prennent le couloir d'Athekame en transition et que le banc marseillais (Abdallah, Angel Gomes) entre contre un Lyon usé. L'ancienne variante `2 - 1` (Højbjerg absent) est supprimée : Højbjerg est titulaire.  
2. **Conclusion logique** : la Ligne 2 (création de Lyon contre le haut de tableau, cause présente au coup d'envoi) penche vers Marseille, et la Ligne 6 n'est plus une inconnue (Højbjerg titulaire) ; mais la défense marseillaise n'a jamais été mesurée contre une équipe du haut, la Ligne 5 est neutre, et les Pistes 5 et 29 laissent un match serré ; aucun événement n'atteint `6` chances sur `10` (meilleur : `5,9`).  
3. **Points de fragilité** (mis à jour H-1) : onze de Marseille lu dans la presse (pas de message du club repris) ; rôles exacts de Tolisso et Abner inconnus ; remplaçants non lus ; état physique de Højbjerg (nerf sciatique jeudi) ; onzes du jeudi européen non lus ; onglet joueurs du pack coupé au `21/11` pour Lyon. Reprise H-1 faite : « Marseille ne perd pas » revu à `5,9`, non engagé.

## En bref (TL;DR)

1. **Scénario** (H-1) : Lyon, sans avant-centre, presse et marque avant la pause ; Marseille, Højbjerg titulaire, égalise après la pause par sa gauche et son banc (indicatif).  
2. **Scores** : mi-temps `Avantage domicile à la pause (1 - 0)` ; final `Match nul (1 - 1)`, variante `1 - 2` si Paixão et Garcia prennent le couloir d'Athekame en transition et que le banc marseillais entre contre un Lyon usé (l'ancienne variante `2 - 1` tombe : Højbjerg titulaire). `MT / Fin` : `V1 / X`. `1re MT / 2e MT` : `V1 / V2`. Lisibilité du rythme : `Faible — bascule ouverte`.  
3. **Prédiction causale** : **Aucune prédiction causale suffisamment lisible** : la faible création de Lyon contre le haut de tableau (`0,64` à `0,93` but attendu contre Brest `7e`, Lille `6e` et Monaco `5e`, avec la même attaque sans Openda ni Bidstrup, présente au coup d'envoi) penche vers Marseille (le surplus d'arrêts de De Lange, obtenu contre des `8e` à `15e`, n'est pas retenu : profil d'adversaire absent ce soir), et Højbjerg est titulaire (H-1), ce qui lève l'inconnue du milieu marseillais ; mais la défense de Marseille avec lui a concédé `1,43` but attendu par match contre des `8e` à `15e` et n'a jamais été mesurée contre une équipe du haut de tableau, et les deux équipes sortent d'un jeudi européen : aucune cause nouvelle ne porte l'événement à `6` chances sur `10`.  
4. **Note B** : `5,9 / 10` (« Marseille ne perd pas », non engagée ; `5,7` avant H-1).

Relecture indépendante (13/12, 17:00 UTC) : 4 défauts corrigés ; non-engagement inchangé, Note B `5,9` → `5,7` (surplus d'arrêts de De Lange obtenu contre des `8e` à `15e` retiré), scores indicatifs inchangés (`1 - 0` / `1 - 1`).

\[Claude — Claude Duet\]

Mise à jour H-1 (13/12, 19:00 UTC) : onze officiel lu (foot01, 18:47 UTC) ; Højbjerg titulaire, Lyon sans avant-centre ; Note B `5,7` → `5,9`, non-engagement maintenu ; variante `2 - 1` remplacée par `1 - 2`.