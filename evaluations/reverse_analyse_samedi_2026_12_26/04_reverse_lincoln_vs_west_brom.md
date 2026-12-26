# Reverse-analyse (`#04`) — Lincoln City `0 - 0` West Bromwich Albion

- **Compétition et coup d'envoi** : Championship anglaise 2026/2027, `23e` journée, samedi `26/12/2026`, `15 h 00` UTC, stade de Lincoln City (Sincil Bank). Arbitre annoncé par le pack du `25/12` : Will Finnie (non confirmé par les sources lues).
- **Fiche d'avant-match** : [`04_lincoln_vs_west_brom.md`](../samedi_2026_12_26_prematch_v3/04_lincoln_vs_west_brom.md), écrite le `25/12` sur onzes probables, Note B ramenée de `7,8` à `7,4 / 10` par la mise à jour du pack Gemini du `25/12` (section 7). Aucune reprise `H-1` datée : la section `## 6` est restée à « inconnu ».
- **Sources du match** (lues le `26/12/2026` entre `17 h 30` et `18 h 10` UTC, date vérifiée) : soccerstats.com (score final `0 - 0`) ; VAVEL (onzes, systèmes, cartons, remplacements, statistiques **arrêtées à la `74e`**, dernière mise à jour de la page) ; Stacey West, blog de supporters de Lincoln (première période : occasions, buts refusés, changement de onze).
- **Données manquantes et conflits** : statistiques et événements après la `74e` (remplacements, cartons, occasions) ; buts attendus ; découpage par mi-temps au-delà des chiffres de la pause. Le chapeau de l'article de Stacey West évoque un carton rouge tardif que le texte lu ne décrit pas : **non tranché** (ni camp, ni minute, ni joueur). La page VAVEL se contredit sur la possession (`23 % - 77 %` dans le tableau, `24 % - 76 %` dans le texte à la `58e`) et sur certaines minutes de remplacement ; le texte en direct est retenu. VAVEL donne à la pause `9 - 5` tirs pour Lincoln (chiffre non recoupé par une autre source) ; le découpage par mi-temps reste donc **non tranché**. La collecte n'est **pas complète** au sens de `05` (règle bloquante n°1). Pour compléter en local : `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx lincoln_westbrom_26_12.xlsx --out-md lincoln_westbrom_26_12.md`.
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `0 - 0` | **Exact** |
| Score final | `0 - 1` (central), variante `0 - 0` | `0 - 0` | Raté sur le central, variante nommée |
| Fourchettes | Lincoln `0` à `1`, West Brom `0` à `2`, total `0` à `3` | `0`, `0`, total `0` | Dans la fourchette |
| Trois scores probables | `0 - 1`, `0 - 0`, `1 - 1` | `0 - 0` | Deuxième des trois |
| `MT / Fin` | `X / V2` | `X / X` | Raté |
| `1re MT / 2e MT` séparées | `X / V2` (`0 - 0` puis `0 - 1`) | `X / X` (`0 - 0` puis `0 - 0`) | Raté sur la `2e` période |
| **Prédiction principale : West Brom ne perd pas** | Note B `7,4 / 10`, Note A `5,0 / 10` | nul `0 - 0` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : aucun. Deux buts de Lincoln refusés pour hors-jeu en première période (Hackett, puis Draper), selon Stacey West.
- **Occasions (Lincoln à domicile - West Brom à l'extérieur, statistiques VAVEL arrêtées à la `74e`)** : possession `23 % - 77 %`, avantage West Brom ; tirs `10 - 13`, avantage West Brom ; tirs cadrés `1 - 3`, avantage West Brom ; grosses occasions `0 - 1`, avantage West Brom ; passes `174 - 590` (`59 %` contre `88 %` de réussite), avantage West Brom ; arrêts `2 - 1`, avantage Lincoln (Wickens `2`, O'Leary `1`). Après la `74e` : non isolable aux sources lues. Occasions décrites en première période (Stacey West) : côté Lincoln, volée de House au-dessus, un ballon sauvé sur la ligne, une tête arrêtée par O'Leary, volée de Hamer à côté, deux buts refusés ; côté West Brom, volée de Nzingoula au-dessus de `25` mètres, frappe de Horn Myhre au-dessus dans un angle fermé, frappe de Morgan détournée, tête de Phillips arrêtée par Wickens dans le temps additionnel. Morgan finit avec `3` tirs dont `2` cadrés à la `74e` (VAVEL).
- **Corners et discipline (Lincoln - West Brom, à la `74e`)** : corners `1 - 5`, avantage West Brom ; fautes `16 - 8`, Lincoln en commet le double ; cartons jaunes `1 - 3` (Lincoln : Coubiș `41e` ; West Brom : Bany `24e`, Horn Myhre `39e`, Nzingoula `70e`) ; hors-jeu `4 - 1`, Lincoln plus souvent signalé ; carton rouge tardif : **non tranché**.

## 2. Composition et lecture d'entraîneur

- **Lincoln (Alan Sheehan, `4-2-3-1` selon le tableau et le message de coup d'envoi de VAVEL)** : Wickens (gardien, titulaire) ; Oyegoke (titulaire sorti à la `66e`) ; Hamer, Bradley (titulaires) ; Reach (titulaire) ; Varfolomeev (titulaire) ; Coubiș (titulaire, averti) ; Hackett (titulaire sorti à la `74e`) ; House (titulaire) ; Jefferies (titulaire sorti à la `66e`) ; Draper (titulaire sorti à la `66e`). Entrants : Honohan, Konak et Street (entrants à la `66e` pour Oyegoke, Jefferies et Draper), Ogbene (entrant à la `74e` pour Hackett). Au-delà de la `74e` : non isolable.
- **Joueurs de Lincoln annoncés au pré-match** (onze `3-4-3` : Wickens ; Hamer, Bradley, Coubis ; Oyegoke, Varfolomeev, Bayliss, Reach ; Hackett, Draper, House) : dix titulaires sur onze ; `Bayliss`, annoncé au milieu : **sur le banc** selon Stacey West, remplacé par `Jefferies` (titulaire sorti à la `66e`) ; son entrée éventuelle après la `74e` n'est pas connue. `Hackett`, dont la présence était la troisième condition de la section `## 6` : **titulaire sorti à la `74e`**. Système : `4-2-3-1` et non le `3-4-3` qui se replie à cinq annoncé (troisième condition réalisée pour `Hackett`, pas pour le système). `McGrandles`, `Thorn`, `Collins`, `Darikwa`, `Elerewe` (absents annoncés) et `Wheatley` (malade) : absents des deux listes lues.
- **West Brom (James Morrison, `4-4-2`, VAVEL)** : O'Leary (gardien, titulaire) ; Campbell, Mepham, Phillips, Styles (titulaires) ; Nzingoula (titulaire, averti) ; Molumby (titulaire) ; Whitwell (titulaire) ; Horn Myhre (titulaire, averti) ; Bany (titulaire sorti à la `63e`, averti) ; Morgan (titulaire). Entrant : Johnston (entrant à la `63e` pour Bany). Au-delà de la `74e` : non isolable ; Stewart et Heggebø étaient sur le banc (Stacey West).
- **Joueurs de West Brom annoncés au pré-match** (onze `4-4-2` : O'Leary ; Campbell, Mepham, Phillips, Styles ; Whitwell, Nzingoula, Molumby, Bany ; Morgan, Myhre) : **les onze titulaires, exactement**. `Mepham` et `Phillips`, charnière de la première condition de la section `## 6` : titulaires ; `Price`, dont l'absence était la deuxième condition : absent des deux listes lues ; `Collyer`, `Townsend`, `Galves`, `Diakité`, `Pereira` (absents annoncés) : absents des deux listes lues ; `Heggebø`, alternative annoncée : sur le banc, entrée non connue.
- **Lecture d'entraîneur (`Piste 35`)** : Morrison change pour la première fois à la `63e` (Johnston pour Bany), exactement la minute annoncée par la fiche (« ses remplaçants entrent vers la `63e` »). Sheehan fait un triple changement à la `66e`. Lincoln n'a pas défendu en bloc à cinq comme annoncé : il a joué en `4-2-3-1`, avec très peu de ballon (`23 %` en cumul à la `74e`), mais en poussant par les longues touches de Hamer et les centres d'Oyegoke (Stacey West).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Lincoln a les meilleures occasions de la première période** (Stacey West) : longues touches de Hamer, centres d'Oyegoke, deux buts refusés pour hors-jeu, un ballon sauvé sur la ligne. West Brom menace en contre (Morgan, Horn Myhre). Terrain glissant pour les deux équipes.
2. **`0 - 0` à la pause**, Wickens arrête une tête de Phillips dans le temps additionnel.
3. **West Brom a le ballon** (`77 %` de possession en cumul à la `74e`, `590` passes contre `174` ; part de la seule seconde période non isolable aux sources lues) sans créer plus d'une grosse occasion jusqu'à la `74e`. Lincoln fait trois changements à la `66e`.
4. **La fin du match n'est pas décrite** par les sources lues (après la `74e`).

### 3.2 Ce qui a tenu

- **West Brom ne perd pas** : l'événement passe, mais pas par le mécanisme écrit en premier. *Pourquoi il a passé* : la défense de West Brom (charnière `Mepham` - `Phillips`, alignée comme annoncé) a laissé Lincoln à `1` tir cadré à la `74e`, et O'Leary a arrêté la tête dangereuse de la première période ; Lincoln a marqué deux fois, buts refusés pour hors-jeu. La fiche écrivait que « Lincoln marque peu face à la deuxième défense du championnat » : vrai dans le score, mais avec deux buts refusés qui disent que la défense n'a pas tout fermé.
- **La pause `0 - 0`** (Verrou 2, `Piste 16`) : exacte. La fiche l'appuyait sur le bloc de Lincoln (« peu d'espaces, une première période fermée ») ; la première période n'a pas été fermée au sens de peu d'occasions (deux buts refusés, un sauvetage sur la ligne, une tête arrêtée de chaque côté). Le `0 - 0` tient aux hors-jeu et aux gardiens.
- **La finition de West Brom sans `Price`** (`Pistes 21b` et `12`) : la fiche écrivait « il crée sans toujours convertir. C'est le frein principal à sa victoire, pas à son "ne perd pas" ». *Création*, à la `74e` : `13` tirs, `3` cadrés, `1` grosse occasion, `77 %` de possession. *Conversion* : `0` but, Morgan (`3` tirs, `2` cadrés) muet ; la mémoire `acteurs` le notait sous ses occasions, ce qui ne se mesure pas ici sans buts attendus. C'est la phrase qui décrit le mieux le match.
- **Le changement de la `63e`** (`Piste 35`) : à la minute annoncée.

### 3.3 Pourquoi `0 - 0` au lieu de `0 - 1`

- **West Brom n'a pas trouvé le but en seconde période** : la fiche annonçait que « l'usure et les entrées de West Brom vers la `63e` donnent le but le plus probable ». West Brom a eu le ballon (`77 %` en cumul à la `74e`) mais `1` grosse occasion à la `74e`. Lincoln n'était pas en bloc à cinq mais en `4-2-3-1` avec très peu de ballon ; ce que West Brom a fait de ses temps forts après la `74e` n'est pas décrit : **non tranché**.
- **Lincoln plus dangereux que prévu en première période** : la fiche avait corrigé sa Note B après le pack (« Lincoln n'est pas aussi passif chez lui que sa possession le laisse croire : il a souvent créé autant ou plus que ses visiteurs ») ; c'est ce qui s'est vu avant la pause (deux buts refusés). La correction était juste, et elle allait dans le sens d'un nul plus probable.
- **Le volet « score central `0 - 1` »** reposait sur une victoire de West Brom estimée à `5,0 / 10` après le pack : la fiche elle-même jugeait le nul très présent. Le score réel était écrit comme variante (`0 - 0`, « si la finition sans `Price` cale encore ») ; le score est dans la fourchette et la prédiction a passé, donc la colonne `vu_dans_fiche` ne s'applique pas (`05` §1.5).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le nul (variante écrite), la finition de West Brom sans `Price`, la minute du changement de Morrison, la création de Lincoln à domicile signalée par le pack.
- **Lisible à l'`H-1`, non vérifié** : Lincoln en `4-2-3-1` et `Jefferies` à la place de `Bayliss`.
- **Part de hasard** : deux buts de Lincoln refusés pour hors-jeu, un ballon sauvé sur la ligne ; avec l'un d'eux validé, West Brom aurait dû marquer au moins une fois pour ne pas perdre.

## 4. Ce que la note aurait dû dire

- **Note B `7,4 / 10` sur « West Brom ne perd pas »** : réussite, compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). La baisse de `7,8` à `7,4` après le pack allait dans le bon sens : Lincoln a créé en première période. L'événement a tenu en partie par deux hors-jeu.
- **Note A `5,0 / 10`** : juste ; la pause est exacte, le score final était la variante écrite.

## 5. Leçon

Une « première période fermée » se juge au nombre d'occasions, pas au score de la pause : ici le `0 - 0` est venu avec deux buts refusés et un sauvetage sur la ligne. Quand le pack montre qu'une équipe à faible possession crée autant que ses visiteurs à domicile, le bloc bas n'est pas passif ; il faut lire ses voies d'occasion (longues touches, centres) et non seulement sa possession.

## 6. Critères et pistes, un par un

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |
| Ligne 1 (domicile contre extérieur) | Juste | West Brom ne perd pas dehors contre une équipe hors du top `4` ; sa défense tient. |
| Ligne 2 (forme récente) | Rien à juger | Sans effet prévu : constat de forme sans annonce sur le match. |
| Ligne 3 (cloisonnement) | Rien à juger | Uniquement des matchs de championnat, sans effet prévu. |
| Ligne 4 (pondération selon l'adversaire) | Juste | Le match de référence (Lincoln `0 - 0` Wolves, adversaire du haut qui a le ballon) a décrit exactement le résultat. |
| Ligne 5 (scores trompeurs) | Rien à juger | Non mesurable : buts attendus absents des sources lues ; Morgan, noté sous ses occasions par la mémoire `acteurs`, finit à `3` tirs, `2` cadrés, `0` but à la `74e`, sans mesure de la qualité de ses occasions. |
| Ligne 6 (feuille de match) | Juste | West Brom tient sans `Price` mais convertit moins, comme écrit. |
| Ligne 7 (corners) | Rien à juger | Pas de prédiction corners ; `1 - 5` à la `74e`. |
| Piste 16 (bloc bas) | À affiner | Annonce « peu d'espaces, une première période fermée » : `0 - 0` à la pause, mais Lincoln en `4-2-3-1` et non à cinq, et une première période riche en occasions de Lincoln. |
| Piste 21b (finition tir par tir) | Rien à juger | Non mesurable : finition tir par tir absente des sources lues. |
| Piste 12 (efficacité) | Juste | Annonce « West Brom crée sans toujours convertir, frein à sa victoire, pas à son "ne perd pas" » : `13` tirs, `0` but à la `74e`, nul. |
| Piste 35 (lecture d'entraîneur) | À affiner | Volet West Brom juste : premier changement de Morrison à la `63e` comme annoncé. Volet Lincoln : il n'a pas joué le `3-4-3` replié à cinq annoncé. |

- **Rien à juger** : `Piste 5` (sans effet prévu au pré-match).

[modèle non exposé — Claude Code (Claude Duet)]
