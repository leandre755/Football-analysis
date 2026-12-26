# Reverse-analyse — Stellenbosch FC `0 - 0` Milford FC

- **Compétition et coup d'envoi** : Premier Soccer League sud-africaine (Betway Premiership, `13e` journée selon la fiche d'avant-match et VAVEL ; la consigne reçue parlait de coupe, la fiche et les sources lues disent championnat), mardi `15/12/2026`, `17:30` UTC, Danie Craven Stadium (VAVEL, footlive ; la fiche laissait le stade non tranché entre Danie Craven et Parow Park). Arbitre : non nommé par les sources lues.
- **Fiche d'avant-match** : Google Doc `07_stellenbosch_vs_milford` (dossier Drive « 2026-12-15 »), écrite selon son texte le `14/12` vers `23:50` UTC, relue le `14/12` à `23:57` UTC, onzes **probables** déduits des dernières feuilles. La copie Drive date du `15/12` à `18:11` UTC (pendant le match), mais son contenu est daté d'avant le match et annonce une reprise `H-1` ; **aucune reprise `H-1` trouvée** dans le dossier. Les rangs, entraîneurs, chiffres antérieurs et joueurs annoncés viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : VAVEL (direct commenté daté du `15/12/2026` : pause, score, cartons avec minutes, onzes et systèmes, remplacements avec minutes, possession, tirs, tirs cadrés, grosses occasions, corners, fautes, hors-jeu, arrêts, statistiques à la pause), footlive (date, pause, score, onzes, recoupés). Aucun compte rendu de presse lu.
- **Données manquantes** : buts attendus ; description des occasions (la grosse occasion de Milford n'est pas décrite) ; motif de la sortie de Matlou à la `6e` ; deux cartons sans nom dans le direct de VAVEL (le tableau des joueurs les attribue à T. Mthethwa pour Stellenbosch et à Nomandela pour Milford, minutes non confirmées) ; noms des remplaçants non entrés (bancs non lus). Les minutes d'entrée viennent du direct VAVEL ; le tableau de VAVEL donne pour les entrants des minutes jouées qui recoupent ces entrées (par exemple Butsaka `84` minutes, entré à la `6e`), lecture **déduite**. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx stellenbosch_milford_15_12.xlsx --out-md stellenbosch_milford_15_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `0 - 0` | **Exact** |
| Score final | `1 - 0` (central), variante `0 - 0` | `0 - 0` | Raté au centre, **variante exacte** |
| `MT / Fin` | `X / V1` | `X / X` | Raté |
| `1re MT / 2e MT` séparées | `X / V1` (`0 - 0` puis `1 - 0`) | `X / X` (`0 - 0` puis `0 - 0`) | Raté sur la seconde période |
| **Prédiction principale : au plus `2` buts dans le match** (observation) | Note B `6,4 / 10` | `0` but | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : aucun.
- **Occasions et ballon (Stellenbosch à domicile - Milford à l'extérieur, match entier, VAVEL)** : possession `38 % - 62 %`, avantage Milford ; tirs `3 - 12`, avantage Milford ; tirs cadrés `0 - 1`, avantage Milford ; grosses occasions `0 - 1`, avantage Milford ; arrêts des gardiens `1 - 0` (Garrow `1`, Hleza `0`) ; corners `2 - 3` ; hors-jeu `7 - 3`, Stellenbosch pris `7` fois ; passes `314 - 539` (réussite `69 % - 82 %`). Buts attendus : absents des sources lues.
- **Par mi-temps** (direct VAVEL) : Stellenbosch a `79 %` du ballon vers la `10e` ; à la pause, Milford a `60 %` du ballon et les tirs sont à `1 - 5` (Stellenbosch - Milford), avantage Milford, le seul tir de Stellenbosch venant en fin de première mi-temps. Seconde période déduite par différence : tirs `2 - 7` (Stellenbosch - Milford).
- **Discipline** : `7` cartons jaunes, `3 - 4` (Stellenbosch - Milford) : Mthabela (Milford) `4e`, Mdluli (Milford) `10e`, un joueur de Stellenbosch `25e` (T. Mthethwa selon le tableau), Nkwali (Stellenbosch) `34e`, Butsaka (Stellenbosch) `51e`, Cele (Milford) `73e`, un joueur de Milford `82e` (Nomandela selon le tableau) ; `0` rouge. Fautes `13 - 7`, Stellenbosch en commet le plus. Arbitre non nommé.

## 2. Composition et lecture d'entraîneur

- **Stellenbosch (Gavin Hunt, `4-1-4-1` selon VAVEL)**, titulaires selon VAVEL et footlive : Garrow (gardien, `90` minutes), Nkwali, Msimango, Vena, Mashego (`90` minutes chacun) ; T. Mthethwa (titulaire sorti à la `78e`), Daniels (titulaire sorti à la `66e`), Palace (`90` minutes), Matlou (titulaire sorti à la `6e`, motif non donné), Lateef (titulaire sorti à la `66e`, déduit : VAVEL écrit « Balemo Kazeem », footlive « Kazeem Adeyanju » et le tableau « Adeyanju Lateef »), Kwayiba (titulaire sorti à la `78e`). Entrants : Butsaka (entrant à la `6e` pour Matlou), Lebitso (entrant à la `66e` pour Daniels), Du Preez (entrant à la `66e` pour Lateef, déduit), Obus Arigo et Matsheke (entrants à la `78e` pour Kwayiba et T. Mthethwa, paire exacte non tranchée).
- **Joueurs de Stellenbosch annoncés au pré-match** (onze probable : Garrow ou Stephens ; Nkwali, Msimango, Vena, Mashego ; Blom, Matlou ou Palace, Butsaka ; Daniels ou Plaatjies ; Obus ou Grobler, Kwayiba) : Garrow, l'une des deux options, titulaire ; Stephens ni titulaire ni entrant (banc non lu) ; la défense à quatre annoncée, **conforme** ; Matlou et Palace titulaires (tous deux, la fiche donnait l'un ou l'autre) ; Butsaka entrant à la `6e` ; Blom ni titulaire ni entrant (banc non lu) ; Daniels, blessé le `27/11` au statut inconnu, **titulaire** jusqu'à la `66e` ; Plaatjies et Grobler ni titulaires ni entrants (banc non lu) ; Obus entrant à la `78e` ; Kwayiba titulaire. **Écarts** : T. Mthethwa, non cité par la fiche, titulaire en sentinelle (poste « MF », position en sentinelle déduite du système `4-1-4-1` de VAVEL) ; Lateef, annoncé comme entrant habituel vers l'heure, titulaire. Système : `4-1-4-1`, l'une des options citées par la fiche (`Piste 22`).
- **Milford (entraîneur non vérifié par la fiche, `4-2-3-1` selon VAVEL)**, titulaires selon VAVEL et footlive : Hleza (gardien), Mdluli, Mbhele, Bhengu, Cele (`90` minutes chacun) ; Mabena (titulaire sorti à la `75e`), Jwara (titulaire sorti à la `46e`), Mthabela (`90` minutes), Nomandela (`90` minutes), Zikakayo (titulaire sorti à la `81e`), Ndlabi (`90` minutes). Entrants : Masilela (entrant à la `46e` pour Jwara), Chili (entrant à la `75e` pour Mabena), Mthethwa (entrant à la `81e` pour Zikakayo).
- **Joueurs de Milford annoncés au pré-match** (onze probable en `4-1-4-1` : Hleza ; Bhengu ou Khwanya, Cele, Mbhele, Mdluli ; Mthethwa ; Nomandela, Chili, Zikakayo ; Ndlabi) : Hleza, Bhengu, Cele, Mbhele, Mdluli, Nomandela, Zikakayo, Ndlabi titulaires, conformes ; Khwanya ni titulaire ni entrant (banc non lu) ; **Mthethwa**, sentinelle annoncée comme pièce du bloc, entrant à la `81e` pour Zikakayo ; **Chili**, incertain, entrant à la `75e` pour Mabena ; Mbunga ni titulaire ni entrant (banc non lu). **Écarts** : Mabena et Jwara, non cités, titulaires au milieu ; Mthabela, cité par la fiche comme défenseur central du match de Chippa, titulaire dans la ligne des trois derrière Ndlabi selon VAVEL (poste exact non confirmé). Système : `4-2-3-1`, déjà vu à AmaZulu selon la fiche, au lieu du `4-1-4-1` annoncé.
- **Lecture d'entraîneur** (`Piste 35`) : côté Stellenbosch, défense et système justes, deux titulaires non annoncés. Côté Milford, la structure annoncée (`4-1-4-1` bas avec sentinelle) n'a pas été alignée : `4-2-3-1` sans Mthethwa, ce qui réalisait la condition `H-1` n°2 de la fiche (réanalyser si « Milford change de structure pour un `4-4-2` ou un `4-2-3-1` offensif sans sentinelle »). Les premiers changements de Hunt, annoncés entre la `57e` et la `63e`, sont venus à la `6e` (Matlou, motif non donné) puis à la `66e` (double changement).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Stellenbosch commence avec le ballon puis le perd** : `79 %` de possession vers la `10e`, `40 %` à la pause (déduit des `60 %` de Milford, direct VAVEL). Matlou sort dès la `6e`, remplacé par Butsaka.
2. **Milford prend le ballon et tire plus, sans danger** : à la pause, tirs `1 - 5` (Stellenbosch - Milford), avantage Milford ; sur le match entier, `12` tirs, `1` cadré, `1` grosse occasion. Hleza ne fait aucun arrêt de tout le match.
3. **Stellenbosch ne cadre aucun tir** : `3` tirs, `0` cadré, `7` hors-jeu. Les changements de Hunt à la `66e` (Lebitso, Du Preez) et à la `78e` (Obus Arigo, Matsheke) ne changent pas ce bilan : `2` tirs en seconde période (déduit par différence).
4. **Un match haché** : `20` fautes, `7` cartons jaunes, dont `4` avant la `35e`.

### 3.2 Ce qui a tenu

- **« Au plus `2` buts »** (`Note B`) : la fiche reposait sur deux attaques sans finisseur au-dessus de leurs occasions et sur des petits scores dans la configuration du jour. *Création*, sur le match entier : `3` tirs pour Stellenbosch, `12` pour Milford, `1` seul tir cadré au total. *Conversion*, à part : `0` but, sans qu'un gardien ait eu à briller (Garrow `1` arrêt, Hleza `0`). L'événement passe avec deux buts de marge.
- **Stellenbosch à un but au plus** (`Ligne 1`, cause (b) de la Note B) : la fiche écrivait qu'en défense à quatre, Stellenbosch ne marque pas plus d'un but par match, sans finisseur au-dessus de ses occasions. La défense à quatre annoncée était alignée ; Stellenbosch ne cadre aucun tir.
- **Milford muet à l'extérieur** (`Verrou 1`, Milford `0`) : `1` tir cadré sur `12`. La conversion de Milford reste celle que la fiche décrivait (« `1` but en `6` déplacements »).
- **Le `0 - 0` à la pause** (`Piste 29`) : exact. La porte `ET` était remplie des deux côtés selon la fiche ; le `0 - 0` est tenu avec `6` tirs au total en première mi-temps.
- **La variante `0 - 0`** : la fiche la plaçait « si le bloc de Milford tient comme à Polokwane et Chippa et que Kwayiba ne convertit pas ». Kwayiba ne convertit pas (aucun tir cadré pour Stellenbosch) ; le bloc bas de Milford, lui, n'est pas le chemin du match (voir 3.3).

### 3.3 Pourquoi `0 - 0` au lieu de `1 - 0`, et pourquoi le mécanisme est inversé

- **Le moteur central de la fiche était faux** (`Ligne 1`, `Piste 16`, section `C`) : la fiche voyait Stellenbosch avec le ballon (« `52` à `64 %` du terrain à domicile ») face à un Milford en `4-1-4-1` bas qui « attend et sort par Zikakayo et Ndlabi ». Le match a montré l'inverse : Milford `62 %` du ballon et `12` tirs, Stellenbosch `38 %` et `3` tirs. Cause écrite au dossier : Milford n'a pas aligné le bloc annoncé (`4-2-3-1`, sans la sentinelle Mthethwa, entré à la `81e`), une configuration que la fiche avait mise en condition `H-1` sans qu'une reprise ait lieu. La part de l'état du score dans la possession est nulle ici (score `0 - 0` de bout en bout) ; la part du plan de Hunt (laisser le ballon) n'est pas tranchée par les sources lues.
- **Le but de Stellenbosch après l'heure ne vient pas** (`Verrou 2`) : la fiche le plaçait « au moment où Hunt fait entrer ses attaquants » et parce que Milford encaisse après la pause chez les équipes qui poussent. Stellenbosch n'a pas poussé : `2` tirs en seconde période (déduit), `0` cadré. Les entrées de la `66e` (Lebitso, Du Preez) et de la `78e` n'ont produit aucun tir cadré. Les références de la fiche pour ce but (Sekhukhune, TS Galaxy) étaient des matchs où Stellenbosch avait le ballon ; ce n'était pas le cas ici.
- **Les `18` jours sans match de Stellenbosch** (`Piste 5`, effet laissé inconnu par la fiche) : le dossier ne permet pas de dire s'ils ont pesé (rythme perdu) ; `7` hors-jeu et `0` tir cadré sont compatibles avec une attaque mal réglée, sans que la cause soit tranchée.
- **Chili** (`Piste 30`) : absent du onze, entré à la `75e`. Sans lui pendant `75` minutes, Milford a eu le ballon et tiré, mais n'a cadré qu'une fois ; le rôle de Mdluli, que la fiche désignait comme créateur de secours, n'est pas mesurable au dossier.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le peu de buts (deux attaques sans finisseur), le `0 - 0` à la pause, Milford muet à l'extérieur.
- **Lisible à `H-1`** : le changement de structure de Milford (`4-2-3-1` sans sentinelle), prévu comme condition de reprise par la fiche elle-même.
- **Non tranché** : le plan de Hunt (laisser le ballon ou subir), le motif de la sortie de Matlou à la `6e`, l'effet des `18` jours de repos, la grosse occasion de Milford.

## 4. Ce que la note aurait dû dire

- **Note B `6,4 / 10` sur « au plus `2` buts »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe largement, mais la cause (a) (`+0,6`, « Milford dehors : `4-1-4-1` bas avec sentinelle ») ne s'est pas réalisée sous la forme écrite : Milford a eu le ballon. Ce qui a porté l'événement, c'est la faible conversion des deux côtés, que la fiche écrivait aussi. Le palier « piégeux / partagé » était prudent ; ce match ne dit pas s'il était trop bas.
- **Note A `4,0 / 10`** : juste. Le score central (`1 - 0`) est raté, la variante écrite (`0 - 0`) est tombée.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` (valeur centrale) | Stellenbosch `1`, Milford `0`, variante `0 - 0` | `0 - 0` | Partiel (Milford `0` juste ; Stellenbosch `1` faux ; variante exacte) |
| `Verrou 2` (scénario) | `0 - 0` à la pause, but de Stellenbosch après l'heure par son banc | `0 - 0` à la pause, aucun but, `2` tirs de Stellenbosch en seconde période (déduit) | Faux sur la seconde période |
| `Ligne 1` | deux styles à petits scores, présents ; match fermé sans écart net | `0 - 0`, `1` tir cadré au total ; mais Milford a le ballon (`62 %`) | Juste sur le résultat, mécanisme faux (styles annoncés non alignés côté Milford) |
| `Ligne 2` | régime de petits scores des deux côtés | `0` but | Juste |
| `Ligne 3` | cloisonnement (barrages et coupe écartés) | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | Milford tient contre le milieu de tableau (référence Chippa) | Milford garde sa cage ; Stellenbosch `0` tir cadré | Juste |
| `Ligne 5` | gardiens neutres, poids nul | Garrow `1` arrêt, Hleza `0` | Rien à juger : sans effet prévu au pré-match |
| `Ligne 6` | aucune absence nouvelle confirmée ; Daniels et Chili inconnus | Daniels titulaire ; Chili entrant à la `75e` | Rien à juger : sans effet prévu au pré-match (signal neutre ; Chili jugé à la `Piste 30`) |
| `Ligne 7` | corners non retenus | corners `2 - 3` (Stellenbosch - Milford) | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | aucune défense recomposée | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 5` | `18` jours de repos de Stellenbosch, effet inconnu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 7` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 14` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 16` | Milford en bloc bas ; peu de grosses occasions pour Stellenbosch avant l'heure | `0` grosse occasion et `1` tir pour Stellenbosch avant la pause ; mais Milford `60 %` du ballon à la pause | Trompeur (fait juste, mécanisme du bloc bas faux) |
| `Piste 19/36` volet « Milford mène » | garde l'avance en restant bas | Milford jamais devant | Rien à juger : condition jamais réalisée (Milford devant) |
| `Piste 19/36` volet « Milford mené » | ne revient pas | Milford jamais mené | Rien à juger : condition jamais réalisée (Milford mené) |
| `Piste 19/36` volet « Stellenbosch mène » | garde `1 - 0`, Hunt ferme | Stellenbosch jamais devant | Rien à juger : condition jamais réalisée (Stellenbosch devant) |
| `Piste 21b` | aucun finisseur ne transforme des demi-occasions | `0` but, `1` tir cadré sur `15` tirs au total | Juste |
| `Piste 22` | losange ou `4-1-4-1`, sans effet si `4-1-4-1` | `4-1-4-1` (VAVEL) | Rien à juger : sans effet prévu au pré-match |
| `Piste 24` | `0 - 0` possible, pas central ; deux verrous sur trois présents, gardien décisif imprévisible | `0 - 0` sans gardien décisif (`1` arrêt au total), par deux attaques presque sans tir cadré | Juste sur les deux verrous présents ; le troisième n'a pas été nécessaire |
| `Piste 29` | `0 - 0` à la pause, porte `ET` remplie | `0 - 0` à la pause | Juste |
| `Piste 30` | sans Chili, Milford perd son passeur ; création par les montées de Mdluli | Chili entrant à la `75e` ; Milford `12` tirs dont `1` cadré ; rôle de Mdluli non décrit | Rien à juger : non mesurable au dossier (origine des tirs de Milford absente) |
| `Piste 32` | croisement faible, sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 35`, onzes et systèmes | `4-1-4-1` bas de Milford avec Mthethwa ; défense à quatre de Stellenbosch | Milford en `4-2-3-1`, Mthethwa entrant à la `81e`, Mabena et Jwara titulaires ; Stellenbosch conforme derrière, T. Mthethwa et Lateef titulaires | Faux (côté Milford) ; juste sur la défense de Stellenbosch |
| `Piste 35`, premiers changements de Hunt | entre la `57e` et la `63e` | `6e` (Matlou, motif non donné), puis `66e` | Faux sur la fenêtre (le changement de la `6e` n'est pas tranché comme choix ou blessure) |
| Section `C` (ballon) | Stellenbosch aura le ballon | `38 %` sur le match entier | Faux |
| `Pistes 8, 11, 12, 13, 17, 18, 20, 21a, 23, 25, 31, 33, 34` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (reprise `H-1`)** : comme pour Kruger - Siwelele le même soir, la fiche avait écrit la bonne condition de reprise (Milford en `4-2-3-1` sans sentinelle) et la reprise n'a pas eu lieu. La prédiction a tenu pour une autre raison que celle écrite.
- **Proposition (qui aura le ballon)** : une annonce de possession bâtie sur une fourchette globale de l'équipe à l'extérieur (Milford à « `42` à `56 %` du terrain à l'extérieur » selon la fiche, sans découpage par adversaire ni par système) ne se reporte pas sur un adversaire du milieu de tableau sans vérifier ses matchs contre ce profil et dans le système aligné.
- **Confirmation (Cause n°3, création contre conversion)** : Milford a `62 %` du ballon et `12` tirs pour `1` tir cadré ; le volume ne s'est pas transformé, comme la fiche l'écrivait pour ses déplacements.

## 7. À reporter dans `acteurs/`

- **equipes/stellenbosch.md** : `15/12/2026`, Stellenbosch `0 - 0` Milford (pause `0 - 0`), Danie Craven ; `4-1-4-1` avec la défense Nkwali, Msimango, Vena, Mashego et T. Mthethwa en sentinelle ; sur le match entier, `38 %` du ballon, `3` tirs, `0` cadré, `7` hors-jeu, `13` fautes (VAVEL) ; premier match après `18` jours sans compétition.
- **equipes/milford.md** (à créer) : `15/12/2026`, `4-2-3-1` à l'extérieur (Mabena, Jwara au milieu ; Mthethwa remplaçant), `62 %` du ballon et `12` tirs pour `1` cadré contre un adversaire du milieu de tableau ; septième déplacement, sixième sans marquer (un seul but en six déplacements avant ce match selon la fiche).
- **joueurs/menzi_chili.md** (à créer) : `15/12/2026`, entrant à la `75e` pour Mabena, six jours après sa sortie sur blessure du `09/12`.
- **joueurs/lehlogonolo_matlou.md** (Stellenbosch, à créer) : `15/12/2026`, titulaire sorti à la `6e`, motif non donné.
- **joueurs/raoul_daniels.md** (à créer) : `15/12/2026`, titulaire jusqu'à la `66e` après sa sortie sur blessure du `27/11`.
- **joueurs/nathan_garrow.md** : `15/12/2026`, titulaire, `1` arrêt.
- **joueurs/siphamandla_hleza.md** (Milford, à créer) : `15/12/2026`, titulaire, `0` arrêt (aucun tir cadré subi).
- **joueurs/** cartons (VAVEL) : Mthabela (Milford) `4e`, Mdluli (Milford) `10e`, Nkwali (Stellenbosch) `34e`, Butsaka (Stellenbosch) `51e`, Cele (Milford) `73e` ; T. Mthethwa (Stellenbosch) et Nomandela (Milford) avertis selon le tableau, minutes non confirmées.
- **entraineurs/gavin_hunt.md** : `15/12/2026`, `4-1-4-1` contre Milford, ballon laissé à l'adversaire (`38 %`) ; double changement à la `66e`, double changement à la `78e` ; aucun tir cadré.
- **entraineurs/** (Milford) : entraîneur toujours non vérifié ; `4-2-3-1` sans sentinelle titulaire, Mthethwa et Chili gardés pour la fin de match.
- **arbitres/** : arbitre non nommé par les sources lues ; `7` jaunes, `0` rouge, `20` fautes.

[Claude — Claude Duet]
