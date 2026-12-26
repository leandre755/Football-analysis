# Reverse-analyse (`#02`) — Cardiff City `0 - 1` Millwall

- **Compétition et coup d'envoi** : Championship anglaise 2026/2027, `23e` journée, samedi `26/12/2026`, `15 h 00` UTC, Cardiff City Stadium, `24 967` spectateurs (Sky Sport Allemagne). Arbitre : Simon Hooper (Southwark News), celui qu'annonçait le pack du `25/12`.
- **Fiche d'avant-match** : [`02_cardiff_vs_millwall.md`](../samedi_2026_12_26_prematch_v3/02_cardiff_vs_millwall.md), écrite le `25/12` sur onzes probables, avec la mise à jour du pack Gemini du `25/12` à `13 h 45` UTC (section 7). Aucune reprise `H-1` datée : la section `## 6` est restée à « inconnu ».
- **Sources du match** (lues le `26/12/2026` entre `17 h 30` et `18 h 10` UTC, date vérifiée) : Southwark News, compte rendu de Rob Cole (but et action, onzes et systèmes, remplacements, occasions, arrêts, arbitre, absence de l'entraîneur de Cardiff) ; Sky Sport Allemagne (score, buteur et minute, spectateurs, deux avertissements) ; soccerstats.com (score).
- **Données manquantes** : possession, tirs, tirs cadrés, grosses occasions, corners, fautes et buts attendus (aucune source lue ne les donne) ; découpage par mi-temps ; minute de l'entrée d'Isaac Davies. Conflits entre sources : minute du but (`18e` chez Sky, `19e` chez Southwark News). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Pour compléter en local : `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx cardiff_millwall_26_12.xlsx --out-md cardiff_millwall_26_12.md`.
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` | `0 - 1` | Raté |
| Score final | `2 - 1` (central), variantes `1 - 1`, `2 - 2` | `0 - 1` | Raté |
| Fourchettes | Cardiff `1` à `4`, Millwall `0` à `2`, total `1` à `5` | Cardiff `0`, Millwall `1`, total `1` | **Hors fourchette** (Cardiff sous son plancher) |
| `MT / Fin` | `V1 / V1` | `V2 / V2` | Raté |
| `1re MT / 2e MT` séparées | `V1 / X` (`1 - 0` puis `1 - 1`) | `V2 / X` (`0 - 1` puis `0 - 0`) | Raté sur la `1re` période, juste sur la `2e` |
| **Prédiction principale : les deux équipes marquent** | Note B `6,6 / 10`, Note A `5,0 / 10` | Cardiff muet | **ÉCHEC** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **But** (Southwark News pour l'action, Sky pour la minute) : `18'` (`19'` chez Southwark News) Mathis Servais pour Millwall (`0 - 1`) : une-deux d'Arconte avec Leonard sur le côté droit, centre en retrait d'Arconte devant le but, Servais conclut. Jeu courant, attaque placée par le couloir droit de Millwall.
- **Occasions** (Southwark News, sans chiffres d'ensemble) : côté Millwall, Trott réalise quatre arrêts importants sur le match, dont un arrêt maladroit sur Neghli vers la `30e`, plus des arrêts sur Metcalfe et Servais avant la pause. Côté Cardiff, premier tir à la `33e` (Moylan, largement à côté) ; après la pause, tirs de Rubin Colwill, de Turnbull de loin, de Moylan du gauche à la `59e`, de Tanner (entré) à la `70e`, tous arrêtés par Jensen ; Cardiff fait monter son gardien sur deux corners en fin de match. Possession, tirs, cadrés et buts attendus : absents des sources lues.
- **Discipline** : deux avertissements selon Sky, Cooper (`84e`) et Crama (`90e`), tous deux joueurs de Millwall d'après les onzes de Southwark News ; aucun carton rouge mentionné. Fautes et corners : absents des sources lues.

## 2. Composition et lecture d'entraîneur

- **Cardiff (`4-1-4-1`, Southwark News)**, sur le banc : l'adjoint Lee Riley, Brian Barry-Murphy ayant été renvoyé chez lui, malade. Trott (gardien, titulaire, tout le match) ; Joel Colwill (titulaire sorti à la `81e`), Bielik, Bagan, Scanlon (titulaires, tout le match) ; Turnbull (titulaire sorti à la `66e`) ; Ashford (titulaire, sorti à une minute non donnée) ; Rubin Colwill, Moylan (titulaires, tout le match) ; Willock (titulaire sorti à la `67e`) ; Salech (titulaire, tout le match). Entrants : Robertson (entrant à la `66e` pour Turnbull), Tanner (entrant à la `67e` pour Willock), Kpakio (entrant à la `81e` pour Joel Colwill), I. Davies (entrant pour Ashford, minute non donnée). Banc sans entrer : J. Davies, Holt, Perrett, Tankiewicz, Tyrer.
- **Joueurs de Cardiff annoncés au pré-match** (onze : Trott ; J. Colwill, Bielik, Bagan, Scanlon ; Turnbull ; Ashford, R. Colwill, Moylan, Willock ; Salech) : **les onze titulaires, exactement**. `Moylan` et `Salech`, finisseurs obligatoires de la première condition de la section `## 6` : **titulaires, tout le match** ; défense de remplacement (troisième condition) : alignée comme annoncé ; `Fish`, `Ng`, `Lawlor`, `Osho`, `Chambers` : absents des deux listes.
- **Millwall (Alex Neil, `4-2-3-1` selon Southwark News)** : Jensen (gardien, titulaire, tout le match) ; Leonard (titulaire sorti à la `61e`), Cooper (titulaire, averti), Crama (titulaire, averti), Osei-Tutu (titulaires, tout le match) ; De Norre (titulaire sorti à la `82e`), Metcalfe (titulaire, tout le match) ; Sykes (titulaire sorti à la `73e`), Servais (titulaire sorti à la `61e`, buteur), Neghli (titulaire, tout le match) ; Arconte (titulaire sorti à la `73e`, passeur). Entrants : Doughty (entrant à la `61e` pour Leonard), Cundle (entrant à la `61e` pour Servais), Lisbie (entrant à la `73e` pour Sykes), Dykes (entrant à la `73e` pour Arconte), Mazou-Sacko (entrant à la `82e` pour De Norre). Banc sans entrer : Crocombe, Ivanovic, Esse, Baggott.
- **Joueurs de Millwall annoncés au pré-match** (onze `4-4-2` : Jensen ; Sykes, Taylor, Cooper, Osei-Tutu ; Neghli, Metcalfe, De Norre, Cundle ; Dykes, Arconte) : `Dykes`, pointe annoncée et finisseur obligatoire de la deuxième condition de la section `## 6` : **entrant à la `73e`** pour Arconte ; `Cundle`, annoncé titulaire : **entrant à la `61e`** pour Servais ; `Taylor`, annoncé en défense : **absent des deux listes** ; `Sykes`, annoncé latéral : **titulaire sorti à la `73e`**, aligné en ailier droit selon le système de Southwark News ; `Servais`, `Leonard` et `Crama`, non annoncés : **titulaires** ; `Coburn`, `Kelly`, `Luongo`, `Marschall` (absents annoncés) : absents des deux listes ; `Sturge` (incertain) : absent des deux listes.
- **Lecture d'entraîneur (`Piste 35`)** : la quatrième condition de la section `## 6` (« Millwall en `4-4-2`, pas en `5-4-1` ») n'est pas réalisée au sens strict : ni `4-4-2` ni `5-4-1`, mais un `4-2-3-1` avec Servais derrière Arconte et deux milieux défensifs (De Norre, Metcalfe). La deuxième condition (« `Dykes` titulaire ») n'est pas réalisée : la fiche prévoyait de réanalyser dans ce cas. Côté Cardiff, l'entraîneur annoncé n'était pas sur le banc ; aucun changement de plan n'est décrit, l'adjoint fait ses premiers changements à la `66e` et la `67e`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Millwall marque tôt sur une attaque placée par la droite** (`18e`/`19e`) : une-deux Arconte - Leonard, centre en retrait, Servais.
2. **Millwall a les meilleures occasions de la première période** : Trott arrête Neghli vers la `30e`, puis Metcalfe et Servais ; Cardiff ne tire pas avant la `33e`.
3. **Après la pause, Cardiff pousse** : Rubin Colwill, Turnbull, Moylan (`59e`), Tanner (`70e`), tous arrêtés par Jensen.
4. **Millwall ferme le match** avec cinq changements entre la `61e` et la `82e` et tient jusqu'au bout, malgré le gardien de Cardiff monté sur deux corners.

### 3.2 Ce qui a tenu

- **Millwall marque** (`Piste 1`, `Ligne 6`) : la fiche annonçait que la défense de remplacement de Cardiff offrirait à Millwall « au moins une occasion franche », en transition ou sur balle arrêtée ; Millwall en a plusieurs avant la pause et marque une fois. *Création* : attaque placée par le couloir droit (une-deux, centre en retrait) et trois tirs qui obligent Trott à de gros arrêts avant la pause. *Conversion* : un but sur ces situations, par Servais, que la fiche n'avait pas annoncé dans le onze ; elle le citait d'ailleurs (« Cundle et Servais le `08/12` ») comme preuve que Millwall marque avec d'autres buteurs que Coburn.
- **Le côté droit de Millwall** : la fiche citait la mémoire `acteurs` (« le côté droit de Millwall était le plus poreux le `08/12` ») ; ce soir c'est le même côté droit qui produit le but, mais en attaque. Rien à juger au sens strict : l'annonce portait sur la défense de ce couloir.
- **La `2e` période à égalité** (`1re MT / 2e MT`, volet `2e` période : `X`) : `0 - 0` après la pause, conforme au volet annoncé, mais sur un score différent (`1 - 1` annoncé).

### 3.3 Pourquoi `0 - 1` au lieu de `2 - 1`

- **Cardiff ne marque pas, avec ses deux finisseurs sur le terrain tout le match** (Verrou 1, conversion, plancher `1`) : *création* : Cardiff ne tire pas avant la `33e` et ses tirs de seconde période (Rubin Colwill, Turnbull de loin, Moylan à la `59e`, Tanner à la `70e`) sont des tirs arrêtés par Jensen ; le nombre total de tirs, de tirs cadrés et de grosses occasions n'est pas donné. *Conversion* : `0` but, Moylan (`16` buts selon la fiche) et Salech (`8`) muets, Jensen décisif. Sans les chiffres d'occasions, on ne peut pas dire si Cardiff a créé assez pour marquer (Cause n°5, gardien adverse) ou s'il a été privé d'occasions franches (Cause n°3, volume sans finition) : **non tranché**.
- **Millwall n'a pas joué le match que la fiche décrivait** : la fiche annonçait un `4-4-2` compact qui « attendra pour lancer Dykes et ses ailiers ». Millwall aligne un `4-2-3-1` avec deux milieux défensifs et un milieu offensif (Servais) en plus, sans Dykes, et marque par une attaque placée. Le plan qui laissait les espaces derrière le milieu de Millwall « aux équipes qui attaquent en nombre » (Southampton `5 - 1`, Blackburn, Birmingham, West Brom à `3`) reposait sur un milieu à deux dans un `4-4-2` ; hypothèse non vérifiée : le milieu à trois de ce soir a fermé l'axe (aucune donnée de tirs ni d'occasions pour le mesurer). La fiche l'avait elle-même noté pour les deux déplacements muets de Millwall (« deux défenses du haut qui ferment l'axe ») mais pas pour la défense de Millwall ce soir.
- **Le score a changé le match tôt** (`Piste 19`) : la fiche n'avait écrit que deux volets : « si Cardiff mène » et « si Millwall mène, Cardiff pousse avec Moylan et Salech ». Le second s'est réalisé dès la `18e` : Cardiff a poussé, sans marquer. La fiche prolongeait la série « marque dans `9` réceptions sur `10` » sans écrire ce qui la produisait ni ce qui la ferait cesser (Cause n°19). Hypothèse non vérifiée : cette série dépendait d'adversaires qui sortaient ; ni la possession de ce match ni celle des réceptions passées de Cardiff ne sont relevées dans les sources lues, donc le lien n'est pas établi. Ce qui est établi : Millwall mène dès la `18e` avec un milieu à trois, et Cardiff ne marque pas (Cause n°3 ou Cause n°5, non tranché, voir plus haut).
- **L'absence de l'entraîneur de Cardiff** : Barry-Murphy, malade, n'était pas sur le banc. Ce que cela a changé dans les consignes n'est pas décrit : **non tranché**, et ce fait n'était pas connaissable avant le jour du match.
- **Les conditions de la section `## 6` n'ont pas été relues** : le onze de Millwall (sans Dykes, avec Servais et un milieu à trois) aurait déclenché la réanalyse prévue par la fiche. C'est la Cause n°2 (feuille `H-1` non lue) et la Cause n°15 (ne pas refaire la prédiction quand une condition change).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible à l'`H-1`** : Dykes sur le banc et le `4-2-3-1` de Millwall, qui retiraient le premier mécanisme de la fiche (espaces derrière un milieu à deux) ; la règle écrite dans la fiche imposait de réanalyser.
- **Lisible dans la fiche** : « `Coburn` absent : Millwall peut rester muet comme à Birmingham et West Brom si Cardiff tient mieux que prévu » visait le mauvais camp ; aucun point de fragilité ne disait que Cardiff pouvait rester muet. `vu_dans_fiche` : **non**.
- **Non connaissable avant le jour du match** : l'absence de Barry-Murphy.
- **Part de hasard** : le soir de Jensen (arrêts sur Moylan, Rubin Colwill, Turnbull et Tanner), sans chiffres pour en mesurer le poids.

## 4. Ce que la note aurait dû dire

- **Note B `6,6 / 10` sur « les deux équipes marquent »** : l'échec reste dans la part d'échec qu'admet une note de `6,6` (un seul match ne calibre pas une note, `05` §1.5). La fiche avait déjà écrit, à l'irrégularité, que notre bilan du `15/12` montre les prédictions « une équipe marque » sous leur fréquence habituelle et qu'il faut ici « deux buteurs différents ». L'apport `−0,6` portait tout entier sur le côté Millwall (Coburn absent) ; le côté Cardiff était pris comme acquis. Cet échec va dans le même sens que le carnet de calibration (« les deux équipes marquent » : `56 %` de réussite sur `25` prédictions après versement de cette campagne, autant que sa fréquence habituelle).
- **Note A `5,0 / 10`** : juste. Aucun des trois scores écrits (`2 - 1`, `1 - 1`, `2 - 2`) n'est tombé, et la fiche disait le vainqueur illisible.

## 5. Leçon

Un « les deux équipes marquent » se juge sur ses deux moitiés : la fiche a cherché le risque du côté de l'équipe affaiblie (Millwall sans Coburn) et a pris l'autre moitié comme acquise sur une série. La série de buts à domicile d'une équipe qui attaque en nombre ne se prolonge que si l'adversaire sort ; un visiteur qui mène tôt avec un milieu à trois peut la couper. Il faut écrire, pour chaque moitié, ce qui la fait tomber, et relire la feuille à l'`H-1`.

## 6. Critères et pistes, un par un

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |
| Ligne 1 (domicile contre extérieur) | Trompeur | Annonce « match ouvert » : un seul but, et Cardiff muet chez lui malgré ses deux finisseurs. |
| Ligne 2 (forme récente) | Rien à juger | Sans effet prévu : constat de forme sans annonce sur le match. |
| Ligne 3 (cloisonnement) | Rien à juger | Uniquement des matchs de championnat, sans effet prévu. |
| Ligne 4 (pondération selon l'adversaire) | À affiner | Le repère « Cardiff `3 - 2` Lincoln » (bas de tableau qui joue en bloc et contre) ne disait rien d'un visiteur qui mène dès la `18e` avec un milieu à trois. |
| Ligne 5 (scores trompeurs) | Rien à juger | Non mesurable : buts attendus et arrêts du match absents des sources lues (l'annonce sur les finisseurs de Cardiff au-dessus de leurs occasions ne peut pas être vérifiée). |
| Ligne 6 (feuille de match) | À affiner | Volet Cardiff juste : la défense de remplacement concède les occasions annoncées et le but. Volet Millwall : le onze réel (sans Dykes, Servais titulaire) n'a pas été relu à l'`H-1`. |
| Ligne 7 (corners) | Rien à juger | Pas de prédiction corners ; chiffres absents des sources lues. |
| Piste 1 (défense recomposée) | À affiner | Annonce « Millwall a des occasions en transition et sur balles arrêtées, au moins une franche » : plusieurs occasions franches avant la pause et un but, mais sur attaque placée ; ni transition ni balle arrêtée décrites. |
| Piste 12 (efficacité) | Trompeur | Annonce « attaquants de Millwall sous leurs occasions, principal frein au "les deux équipes marquent" » : Millwall marque ; c'est Cardiff qui ne convertit pas. |
| Piste 19 (mentalité selon le score) | À affiner | Volet « si Millwall mène, Cardiff pousse avec Moylan et Salech » : réalisé, Cardiff pousse mais ne marque pas. Volet « si Cardiff mène » : condition jamais réalisée, Rien à juger. |
| Piste 35 (lecture d'entraîneur) | À affiner | Plan de Cardiff aligné comme prévu, mais l'entraîneur n'était pas là ; Millwall en `4-2-3-1` sans Dykes, alors que la fiche le voyait en `4-4-2` direct vers Dykes. |

- **Rien à juger** : `Piste 7` (sans effet prévu au pré-match) ; `Piste 5` (sans effet prévu au pré-match).

[modèle non exposé — Claude Code (Claude Duet)]
