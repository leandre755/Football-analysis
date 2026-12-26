# Reverse-analyse — FC Midtjylland `0 - 0` Hajduk Split

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` et dernière journée, jeudi `17/12/2026`, `20:00` UTC, MCH Arena, Herning. Arbitre : Elchin Məsiyev (t-online ; celui qu'annonçait la fiche d'avant-match), `7 705` spectateurs (t-online, Sky Sport Allemagne).
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/06_fc_midtjylland_vs_hajduk_split.md` (composition officielle `null`, aucune reprise `H-1` datée trouvée dans le dossier). Les rangs (`21e` contre `22e`), chiffres de la compétition et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026` vers `11:00` UTC) : Sky Sport Allemagne onglets « Daten » (possession, tirs, tirs cadrés, grosses occasions manquées, corners, fautes, hors-jeu, cartons, arrêts, passes) et « Aufstellung » (onzes et **bancs complets**), t-online (téléscripteur : pause, cartons, onzes et systèmes, remplacements), Total Croatia News (occasions minute par minute, cartons, onzes disposés par ligne), karlobag.eu (récit des occasions et arrêts).
- **Données manquantes** : buts attendus ; découpage par mi-temps des tirs et des corners ; postes exacts et systèmes : t-online écrit `3-4-1-2` pour Midtjylland et `4-2-3-1` pour Hajduk, Total Croatia News dispose Midtjylland à quatre derrière et Hajduk à trois derrière (systèmes **non tranchés**). Le tableau statistique de t-online est incohérent (`1` tir pour Midtjylland contre `15` pour Hajduk, démenti par son propre récit) : les chiffres retenus sont ceux de Sky, cohérents entre tirs cadrés et arrêts. Petites divergences sur les minutes des cartons (`10e`, `11e`, `29e` chez t-online ; `11e`, `12e`, `30e` chez Sky). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx midtjylland_hajduk_17_12.xlsx --out-md midtjylland_hajduk_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Midtjylland devant) | `0 - 0` | Raté |
| Score final | `2 - 0` (central), variante `3 - 0` | `0 - 0` | Raté |
| `MT / Fin` | `V1 / V1` | `X / X` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V1` (`1 - 0` puis `1 - 0`) | `X / X` (`0 - 0` puis `0 - 0`) | Raté |
| **Prédiction principale : Hajduk marque au plus `1` but** | Note B `7,0 / 10` | `0` but d'Hajduk | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : aucun. Aucun penalty sifflé ; à la `39e`, Carlos Martín (Hajduk) réclame un penalty pour une main d'Erlić, le jeu continue (Total Croatia News).
- **Occasions** (Total Croatia News, karlobag) : `3'` Cho, seul face à Dendoncker, tire à côté (Midtjylland) ; `7'` del Moral rate une occasion bien placée (Hajduk) ; Gogorza arrêté par Silić (minute non donnée) ; `17'` Pajaziti frappe le poteau de `18` mètres (Hajduk) ; `27'` Erlić contre une frappe de Pajaziti de `7`-`8` mètres (Hajduk) ; `49'` Iheanacho, entré à la pause, manque de `4`-`5` mètres, au-dessus (Midtjylland) ; `60'` Šego manque un but presque vide après un centre de Carlos Martín, frappe déviée par Erlić selon karlobag (Hajduk).
- **Occasions et ballon (Midtjylland à domicile - Hajduk à l'extérieur, match entier, Sky)** : tirs `15 - 11`, avantage Midtjylland ; tirs cadrés `2 - 1` ; grosses occasions manquées `3 - 1`, avantage Midtjylland ; arrêts `1` pour Ólafsson, `2` pour Silić (cohérent avec les tirs cadrés) ; possession `47,4 % - 52,6 %`, avantage Hajduk ; corners `7 - 2`, avantage Midtjylland ; passes réussies `308` sur `405` contre `345` sur `460` (`76 % - 75 %`) ; hors-jeu `1 - 2`. Buts attendus : absents.
- **Discipline** : fautes `17 - 8` (Midtjylland - Hajduk), Midtjylland en commet le plus ; jaunes `2 - 2` : Etim (`10e` ou `11e`) et Kristensen (`78e`, contestation selon Total Croatia News) pour Midtjylland, Marešić (`11e` ou `12e`) et del Moral (`29e` ou `30e`, « intervention trop dure » selon t-online) pour Hajduk ; `0` rouge.

## 2. Composition et lecture d'entraîneur

- **Midtjylland (Mike Tullberg ; `3-4-1-2` selon t-online, quatre défenseurs selon Total Croatia News : non tranché)**, onze et banc selon Sky : Ólafsson (gardien, titulaire) ; Kristensen (titulaire, capitaine, averti à la `78e`), Bak Jensen, Bech, Erlić, M. Jensen (titulaires) ; Billing (titulaire sorti à la `72e`), Wätjen (titulaire sorti à la `54e`), Gogorza (titulaire sorti à la `45e`) ; Etim (titulaire sorti à la `84e`, averti), Cho (titulaire sorti à la `45e`). Entrants : Rajović (entrant à la `45e` pour Cho), Iheanacho (entrant à la `45e` pour Gogorza), Bravo (entrant à la `54e` pour Wätjen), Johannesen (entrant à la `72e` pour Billing), Castillo (entrant à la `84e` pour Etim). Banc sans entrer : Diao, B. Junior, Uhre, Bakker, Ejeheri, Ndiaye, Emefile.
- **Joueurs de Midtjylland annoncés au pré-match** : Ólafsson, gardien « sûr » (titulaire, conforme) ; Bech, Bak, Etim, Gogorza, Kristensen (titulaires, conformes ; poste de Kristensen non donné par les sources) ; Cho ou Rajović en pointe (Cho titulaire sorti à la `45e`, Rajović entrant à la `45e`) ; Diao, « probable » (banc sans entrer : **écart**) ; Bravo, « probable » (entrant à la `54e` : **écart**) ; Billing (titulaire) ; Maxsø, présence sur la liste UEFA inconnue (absent des deux listes) ; Castillo, « blessé » (entrant à la `84e` : **écart**) ; Martínez, blessé (absent des deux listes) ; Iheanacho, Johannesen (entrants) ; Hong, cité en `Piste 21b` (absent des deux listes) ; Ndiaye, Emefile, Bakker (banc sans entrer) ; Erlić, M. Jensen, Wätjen, sur le banc du dernier onze connu (titulaires).
- **Hajduk Split (Gonzalo García ; `4-2-3-1` selon t-online, trois défenseurs selon Total Croatia News : non tranché)**, onze et banc selon Sky : Silić (gardien, titulaire) ; Marešić (titulaire sorti à la `75e`, averti), Hrgović (titulaire sorti à la `88e`), Pajaziti, Dendoncker, Raçi (titulaires) ; Melnjak (titulaire, capitaine), del Moral (titulaire, averti), Fayad (titulaire sorti à la `88e`) ; Šego (titulaire sorti à la `88e`), Carlos Martín (titulaire). Entrants : Van Hoorenbeeck (entrant à la `75e` pour Marešić), Dalisson (« Dali » chez t-online et Sky, « Dalisson » chez Total Croatia News ; entrant à la `88e` pour Šego), Ugwuodo (entrant à la `88e` pour Hrgović), Acapandié (entrant à la `88e` pour Fayad). Banc sans entrer : Gabrić, Šutalo, Brruti, Huram, Hodak, Stipica, Fesiuk.
- **Joueurs d'Hajduk annoncés au pré-match** : Hadžikadunić, suspension attendue (absent des deux listes ; motif non donné par les sources) ; Marešić, suspension attendue (titulaire sorti à la `75e` : **écart**, il n'était pas suspendu) ; Livaja, Sanyang, Šotiček, blessés ou incertains (absents des deux listes) ; Pukštas, Sigur (absents des deux listes) ; Ivušić, Brajković, blessés (absents des deux listes) ; Silić, « probable » (titulaire, conforme) ; Acapandié, latéral « sûr » (entrant à la `88e` : **écart**) ; Hrgović, latéral « sûr » (titulaire, poste exact non donné) ; Fayad (titulaire), del Moral, cité dans le double pivot (titulaire) ; Dalisson, `10` « probable » (entrant à la `88e` : **écart**) ; Šego ou Carlos Martín en pointe (les deux titulaires) ; Dendoncker, possible central (titulaire, poste non donné ; Total Croatia News le place derrière, face à Cho à la `3e`) ; Van Hoorenbeeck et Raçi, options de charnière (Raçi titulaire, Van Hoorenbeeck entrant à la `75e`) ; Brruti, Huram, Melnjak, trio du dernier onze connu (Melnjak titulaire, Brruti et Huram banc sans entrer) ; Stipica (banc sans entrer).
- **Lecture d'entraîneur** (`Pistes 25, 35`) : Tullberg fait un double changement offensif à la pause (Rajović, Iheanacho), comme annoncé (« change tôt et offensivement ») ; García fait son premier changement à la `75e` et un triple changement à la `88e`, tard comme annoncé.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Un match ouvert dès les premières minutes, sans but** : Cho manque à la `3e`, del Moral à la `7e`, Pajaziti frappe le poteau à la `17e`. Hajduk a un peu plus le ballon sur le match entier (`52,6 %`), loin des `28,8 %` à `31,4 %` de territoire que la fiche relevait contre l'Ajax et Nordsjælland.
2. **Midtjylland relance à la pause avec deux attaquants, sans conversion** : Iheanacho manque de `4`-`5` mètres à la `49e`. Sur le match entier, Midtjylland tire `15` fois pour `2` tirs cadrés et `3` grosses occasions manquées.
3. **Hajduk a la dernière grosse occasion** : Šego manque un but presque vide à la `60e`. Hajduk finit à `11` tirs, `1` cadré.

### 3.2 Ce qui a tenu

- **Hajduk ne marque pas** (`Verrou 1`, Hajduk : plancher `0`, central `0`, plafond `1` ; Note B) : la fiche fondait la prédiction sur une attaque croate sans convertisseur, ses buteurs de l'été et ses deux ailiers buteurs de phase absents. Les absences se confirment : Livaja, Sanyang, Šotiček, Pukštas et Sigur sont absents des deux listes. *Création* croate, sur le match entier : `11` tirs, un poteau (Pajaziti, `17e`), `1` grosse occasion manquée (Šego, `60e`), une réclamation de penalty (`39e`). *Conversion*, à part : `1` tir cadré, `0` but ; Šego, que la fiche notait à `0` but pour `1,57` but attendu, manque la plus grosse occasion. Le mécanisme de la conversion est conforme ; celui de la création ne l'est pas (voir 3.3).
- **Les changements des deux entraîneurs** (`Piste 25`) : Tullberg double à la pause avec deux attaquants ; García attend la `75e` puis la `88e`.
- **Les absences offensives croates** (`Ligne 6`, partie Hajduk) : les `2` des `3` buteurs de phase que la fiche craignait de perdre (Sanyang, Šotiček) sont absents des deux listes, ainsi que Livaja.
- **Midtjylland crée au moins `3` grosses occasions** (`Piste 1`) : `3` grosses occasions manquées selon Sky, face à une défense croate sans Hadžikadunić (absent des deux listes) mais avec Marešić titulaire jusqu'à la `75e` ; la condition de la piste (les deux suspendus) n'était réalisée qu'à moitié.

### 3.3 Pourquoi `0 - 0` au lieu de `1 - 0` puis `2 - 0`

- **La conversion danoise s'est éteinte** (`Verrou 1`, Midtjylland : plancher `1`, central `2`, plafond `3`) : la fiche écrivait que les finisseurs danois « ont converti au dernier match » et que Gogorza « cadre au-dessus de ses occasions ». *Création* danoise, sur le match entier : `15` tirs, `7` corners, `3` grosses occasions manquées. *Conversion* : `2` tirs cadrés, `0` but : Cho seul à la `3e` (à côté), Gogorza arrêté par Silić, Iheanacho de `4`-`5` mètres à la `49e` (au-dessus). La fiche avait elle-même relevé le déficit de la phase (`8` buts pour `12,5` buts attendus) et le `0 - 1` contre St.Truiden perdu « sur la finition » ; elle a fait passer les deux derniers matchs convertis (contre Pafos et Lincoln) avant ce déficit plus long. Le plancher à `1` reposait sur une habitude (« le seul match à `0` à domicile est la défaite contre le `2e` »), pas sur un mécanisme ; un plancher de création ne garantit pas un plancher de buts (Cause n°3, création contre conversion).
- **Le sprint d'entame danois ne s'est pas produit** (`Piste 29`, `Verrou 2`) : la fiche classait l'affiche en « « sprint d'entame » danois probable, sans certitude », sur `3` réceptions sur `4` avec but avant la pause. Le `0 - 0` à la pause vient d'une grosse occasion manquée dès la `3e`, pas d'une entame fermée ; la porte `ET` du `0 - 0` (`Piste 24`), refusée parce que Midtjylland n'avait jamais été à `0 - 0` à la pause chez lui avec ses attaquants titulaires, s'est ouverte par la finition. Une série de `4` réceptions ne ferme pas une porte.
- **Hajduk n'a pas attendu bas** (`Piste 36`, partie « à `0 - 0` », `Piste 1`) : la fiche voyait à `0 - 0` un Hajduk qui « laisse le ballon » (`28,8 %` à `31,4 %` de territoire). Hajduk a eu `52,6 %` du ballon et `11` tirs ; la défense danoise dont la fiche écrivait qu'elle « concède peu à un adversaire hors du haut de tableau » (`+0,4` à la Note B, `0,32` à `0,81` but attendu concédé) a laissé un poteau, une occasion presque immanquable et une réclamation de penalty. Le système croate du jour est non tranché (quatre ou trois derrière selon les sources) : le pourquoi de ce changement de visage reste **non tranché**.
- **Les statuts disciplinaires** (`Piste 35`) : la fiche attendait Hadžikadunić et Marešić suspendus ; Marešić a débuté. La variante `3 - 0` (« si `Hadžikadunić` et `Marešić` sont tous deux absents ») avait donc une condition non remplie. Castillo, annoncé blessé, est entré à la `84e`.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Hajduk muet (absences confirmées, finisseurs restants en déficit), les profils de changements des deux entraîneurs.
- **Lisible mais sous-pesé** : le déficit de finition de Midtjylland sur la phase (`8` buts pour `12,5` attendus selon la fiche), que la fiche a fait passer derrière deux matchs convertis.
- **Hasard** : le poteau de Pajaziti (`17e`) et l'occasion manquée de Šego (`60e`), sans lesquels la prédiction pouvait se jouer à un but près.
- **Non tranché** : le système des deux équipes, la raison pour laquelle Hajduk a eu le ballon.

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « Hajduk marque au plus `1` but »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). La prédiction passe avec un but de marge sous le plafond, par la conversion croate nulle (`+0,7` de la fiche : « l'attaque croate n'a plus de convertisseur » ; `+0,8` : porteurs absents), pas par la cause `+0,4` (« la défense danoise à onze concède peu ») : Hajduk a eu un poteau, une grosse occasion manquée et `11` tirs. L'apport affiché (`+1,7`) repose donc pour une part sur une cause que le match n'a pas confirmée.
- **Note A `6,0 / 10`** : trop haute au regard du réel sur ce match (sans recalibrage sur un seul match). La fiche écrivait « la victoire danoise est lisible » ; elle n'est pas venue, et le nul, que son estimation sur `10` matchs plaçait à `2` ou `3` fois (`1 - 1`, `0 - 0`), est arrivé par la finition danoise, un risque que la fiche avait elle-même relevé (« échec de finition face au `2e` »).

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Hajduk | plancher `0`, central `0`, plafond `1` | `0` but, `1` tir cadré sur `11` | Juste |
| `Verrou 1`, Midtjylland | plancher `1`, central `2`, plafond `3` | `0` but, `2` tirs cadrés sur `15`, `3` grosses occasions manquées | Faux (sous le plancher) |
| `Verrou 2` | `1 - 0` à la pause, `1 - 0` en `2e` MT | `0 - 0` puis `0 - 0` | Faux |
| `Piste 29` | sprint d'entame danois probable (sans certitude) | `0 - 0` à la pause, occasion de Cho à la `3e` manquée | Faux |
| `Piste 24` | `0 - 0` refusé (jamais `0 - 0` à la pause à domicile avec les attaquants titulaires) | `0 - 0` à la pause et à la fin | Faux |
| `Piste 1` | si Hadžikadunić et Marešić suspendus, Midtjylland crée au moins `3` grosses occasions | Hadžikadunić absent des deux listes, Marešić titulaire ; `3` grosses occasions manquées (Sky) | Juste sur l'événement ; condition à moitié réalisée |
| `Pistes 11 et 12` | Hajduk en crise d'efficacité, ne dépasse pas `1` but ; Midtjylland a retrouvé sa conversion | Hajduk `0` but ; Midtjylland `0` but sur `3` grosses occasions | Juste sur Hajduk ; faux sur Midtjylland |
| `Piste 21b`, Hajduk | Šego et Carlos Martín en déficit | Šego manque un but presque vide (`60e`), Carlos Martín `0` but | Juste |
| `Piste 21b`, Midtjylland | Gogorza clinique, Etim et Rajović en conversion récente | Gogorza arrêté, Cho et Iheanacho manquent, Etim et Rajović `0` but | Faux |
| `Piste 36`, à `0 - 0` | Hajduk garde son bloc et laisse le ballon | `52,6 %` du ballon pour Hajduk, `11` tirs | Faux |
| `Piste 19/36` volet « Midtjylland mène » | continue d'attaquer, garde trois attaquants | — | Rien à juger : condition jamais réalisée (Midtjylland jamais devant) |
| `Piste 19/36` volet « Hajduk mené » | aucune réaction | — | Rien à juger : condition jamais réalisée (Hajduk jamais mené) |
| `Piste 19/36` volet « Midtjylland mené » | peu d'information | — | Rien à juger : condition jamais réalisée (Midtjylland jamais mené) |
| `Piste 13` | Hajduk encaisse après la pause s'il est mené à la pause | `0 - 0` à la pause | Rien à juger : condition jamais réalisée (Hajduk non mené à la pause) |
| `Piste 25` | Tullberg change tôt et offensivement ; García tard et sans effet | Rajović et Iheanacho à la pause ; García à la `75e` puis `88e` | Juste |
| `Piste 35`, onzes annoncés | Midtjylland à trois avec Diao et Bravo ; Hajduk en `4-2-3-1` avec Acapandié, Dalisson ; charnière croate suspendue | Diao banc sans entrer, Bravo et Castillo entrants ; Acapandié et Dalisson entrants à la `88e` ; Marešić titulaire ; systèmes non tranchés | Faux |
| `Piste 22` | trio Brruti-Huram-Melnjak, combinaison jamais alignée | Brruti et Huram banc sans entrer | Rien à juger : condition jamais réalisée (trio non aligné) |
| `Lignes 1, 2, 4` | Midtjylland à onze supérieur ; Hajduk en panne contre plus fort | Hajduk `0` but (quatrième match de suite sans marquer, avec les `3` de la fiche) ; Midtjylland ne gagne pas, `47,4 %` du ballon | Juste sur Hajduk ; faux sur la supériorité danoise |
| `Ligne 6` | producteurs croates absents ; producteurs danois présents | Livaja, Sanyang, Šotiček absents des deux listes ; Etim, Gogorza, Cho titulaires, Rajović et Iheanacho entrants, `0` but | Juste sur Hajduk ; faux dans l'effet côté danois |
| `Ligne 5` | gardiens neutres | Silić `2` arrêts, Ólafsson `1` | Rien à juger : non mesurable au dossier (buts attendus cadrés absents) |
| `Ligne 7` | neutre, pas de prédiction corners | corners `7 - 2` (Midtjylland - Hajduk), alors que la boussole penchait pour Hajduk | Rien à juger : sans effet prévu au pré-match |
| `Pistes 23, 34` | non activées (`Ligne 7` neutre) | — | Rien à juger : non activée au pré-match |
| `Piste 21a` | Hajduk mené peut empiler les fautes, sans prédiction | Hajduk `8` fautes, Midtjylland `17` | Rien à juger : sans effet prévu au pré-match |
| `Piste 8` | météo et arbitre sans effet prévu (`0` penalty en `6` matchs pour l'arbitre) | `0` penalty, une réclamation à la `39e` | Rien à juger : sans effet prévu au pré-match |
| `Piste 16` | Hajduk jamais à cinq, sans effet prévu | système croate non tranché (trois derrière selon Total Croatia News) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison des compétitions | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 2, 5, 6, 7, 14, 20` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 17, 18, 30, 31, 32, 33` | non activées | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (Cause n°3, création contre conversion)** : le plancher danois à `1` but reposait sur la création et sur une série (« jamais à `0` à domicile sauf contre le `2e` ») ; la fiche avait pourtant relevé un déficit de conversion sur la phase (`8` buts pour `12,5` attendus). Deux matchs convertis ne suffisent pas à effacer un déficit plus long quand les mêmes finisseurs jouent.
- **Proposition (`Piste 24` et `Piste 29`)** : une porte `ET` du `0 - 0` refusée sur une série de réceptions (`0` sur `4`) doit aussi examiner la conversion de l'équipe qui doit marquer ; une finition en déficit est un des trois verrous du `0 - 0`, au même titre qu'un visiteur inoffensif.
- **Proposition (`Piste 36`)** : le « bloc qui laisse le ballon » se vérifie selon l'enjeu ; ici, les deux équipes jouaient leur place dans les `24` (selon la fiche), et Hajduk a eu le ballon. Une part de territoire relevée contre l'Ajax et Nordsjælland ne se prolonge pas d'office contre un adversaire de même rang.
- **Point de collecte** : Marešić (`3e` jaune relevé par la fiche) a débuté ; Castillo, donné blessé, est entré. Un statut tiré du barème ou d'une liste de blessés non datée ne fixe pas un onze.

## 7. À reporter dans `acteurs/`

- **equipes/fc_midtjylland.md** (à créer) : `17/12/2026`, `0 - 0` contre Hajduk ; `15` tirs, `2` cadrés, `3` grosses occasions manquées, `7` corners sur le match entier ; `47,4 %` du ballon ; `17` fautes ; système non tranché (`3-4-1-2` selon t-online) ; qualifié pour les barrages selon karlobag.
- **equipes/hajduk_split.md** (à créer) : `17/12/2026`, `0` but pour la quatrième fois de suite en Ligue Conférence (avec les `3` matchs relevés par la fiche) ; `52,6 %` du ballon, `11` tirs, `1` cadré, un poteau (Pajaziti, `17e`) ; sans Livaja, Sanyang, Šotiček, Hadžikadunić (absents des deux listes) ; éliminé (`26e` selon karlobag et Total Croatia News).
- **joueurs/michele_sego.md** (à créer) : `17/12/2026`, titulaire sorti à la `88e`, manque un but presque vide à la `60e` ; toujours sans but en phase de ligue.
- **joueurs/adrion_pajaziti.md** (à créer) : `17/12/2026`, titulaire, poteau de `18` mètres à la `17e`, frappe contrée par Erlić à la `27e`.
- **joueurs/dario_maresic.md** (à créer) : `17/12/2026`, titulaire malgré un `3e` jaune de phase relevé par la fiche d'avant-match (pas suspendu) ; averti à la `11e` ou `12e`, sorti à la `75e`.
- **joueurs/dennis_hadzikadunic.md** : `17/12/2026`, absent des deux listes (suspension probable après son exclusion du `10/12`, motif non donné par les sources).
- **joueurs/stanley_iheanacho.md** : `17/12/2026`, entrant à la `45e` pour Gogorza, manque de `4`-`5` mètres à la `49e`.
- **joueurs/martin_erlic.md** (à créer) : `17/12/2026`, titulaire ; contre Pajaziti (`27e`), dévie la frappe de Šego (`60e`) ; main réclamée par Hajduk à la `39e`, non sifflée.
- **joueurs/** gardiens : Midtjylland, Ólafsson titulaire, `1` arrêt, `0` but encaissé ; Hajduk, Silić titulaire, `2` arrêts (dont Gogorza), `0` but encaissé.
- **joueurs/denil_castillo.md** (à créer) : `17/12/2026`, entrant à la `84e` pour Etim, alors que le pack le donnait blessé.
- **entraineurs/mike_tullberg.md** (à créer) : `17/12/2026`, double changement offensif à la pause à `0 - 0` (Rajović, Iheanacho), puis Bravo (`54e`), Johannesen (`72e`), Castillo (`84e`).
- **entraineurs/gonzalo_garcia.md** (à créer) : `17/12/2026`, premier changement à la `75e` (Van Hoorenbeeck pour Marešić), triple changement à la `88e`.
- **arbitres/elchin_masiyev.md** (à créer) : `17/12/2026`, Midtjylland - Hajduk ; `4` jaunes, `0` rouge, `0` penalty (main d'Erlić réclamée à la `39e`, non sifflée), `25` fautes au total (Sky).

[Claude — Claude Duet]
