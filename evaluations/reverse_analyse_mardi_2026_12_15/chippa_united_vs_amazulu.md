# Reverse-analyse — Chippa United `0 - 1` AmaZulu

- **Compétition et coup d'envoi** : Premier Soccer League (Betway Premiership, `13e` journée selon la fiche et starting11), mardi `15/12/2026`, `17:30` UTC. Arbitre : Tshidiso Mkwanazi (starting11). **Stade non tranché** : Nelson Mandela Bay Stadium selon starting11 et Fox Sports (EWN écrit « à Gqeberha »), Buffalo City Stadium selon le résumé SuperSport repris par Head Topics, Pan Africa Football et FARPost. La fiche laissait déjà ce point non tranché ; c'est une réception de Chippa dans l'Eastern Cape dans tous les cas.
- **Fiche d'avant-match** : Google Doc « 03_chippa_united_vs_amazulu » du dossier Drive « 2026-12-15 » (onzes probables ; relecture indépendante datée du `14/12`, `23:59` UTC, prédiction inchangée). La copie Drive a été créée le `15/12` à `18:10` UTC, après le coup d'envoi, mais son texte est daté du `14/12` : c'est cette version qui est jugée. **Aucune reprise `H-1`** trouvée dans le dossier (ni fichier, ni mention dans « INDEX_15_12 »). Rangs, entraîneurs, chiffres de saison et onzes probables cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : EWN (compte rendu du `16/12` : score, buteur, minute) ; starting11.com (page du match mise à jour le `17/12` : score, minute du but, onzes et systèmes, arbitre, minutes des changements) ; Fox Sports (feuille datée du `15/12/2026` : score à la pause, paires des remplacements, cartons et minutes) ; Pan Africa Football (`15/12`, `19:49` UTC : but de la tête sur un service de Hanamub, double arrêt de Mzimela dans le temps additionnel) ; résumé SuperSport via Head Topics (`15/12` : arrêts de Nwabili à la `28e` et dans le temps additionnel de la première mi-temps, arrêt de Mzimela à la pause) ; FARPost (`15/12`, `22:13` : pause `0 - 0`, but de la tête sur un centre de Hanamub, classement après le match). Les pages ESPN, goal.com et PSL trouvées par recherche montrent d'**anciens** matchs entre les mêmes équipes (`05/03/2023`, `01/11/2025`, `25/04/2026`) et ont été écartées. soccerstats.com n'a pas pu être lu depuis ce poste.
- **Données manquantes** : tirs, tirs cadrés, buts attendus, possession, corners, fautes, nombre d'arrêts et découpage par mi-temps des statistiques absents des sources lues ; nature exacte du service de Hanamub (jeu courant ou coup de pied arrêté) non donnée ; bancs non lus (raison de l'absence de Mobara, Mosele et Matrose inconnue) ; « B. Mohlometsi », averti à la `50e` côté Chippa selon Fox, n'apparaît dans aucune liste lue. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx chippa_amazulu_15_12.xlsx --out-md chippa_amazulu_15_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `0 - 0` (Fox Sports) | **Exact** |
| Score final | `0 - 1` (central), variante `1 - 1`, plancher `0 - 0`, plafond `1 - 2` | `0 - 1` | **Exact** |
| `MT / Fin` | `X / V2` | `X / V2` | Juste |
| `1re MT / 2e MT` séparées | `X / V2` (`0 - 0` puis `0 - 1`) | `X / V2` (`0 - 0` puis `0 - 1`) | Juste |
| **Prédiction principale : Chippa n'est pas mené à la pause** | Note B `7,9 / 10` | `0 - 0` à la pause | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **But** : `48'` Athini Maqokola pour AmaZulu (`0 - 1`), titulaire, de la tête au centre de la surface sur un service de Riaan Hanamub (Pan Africa Football), un centre selon FARPost. Hanamub est un défenseur central dans le onze probable de la fiche ; que ce centre vienne d'un coup de pied arrêté ou du jeu courant n'est pas dit par les sources lues : origine **non tranchée**. Aucune source n'indique de penalty.
- **Occasions et ballon (Chippa à domicile - AmaZulu à l'extérieur)** : tirs, tirs cadrés, buts attendus, possession et corners absents des sources lues. Faits d'occasions décrits : Nwabili (Chippa) arrête Ngwenya à la `28e` et Hanamub dans le temps additionnel de la première mi-temps ; Mzimela (AmaZulu) arrête Figuareido juste avant la pause (SuperSport via Head Topics) ; dans le temps additionnel de la fin, Mzimela fait un double arrêt devant Makara et Sithole (Pan Africa Football). Ces cinq faits ne mesurent ni le volume ni la qualité des occasions de chaque camp.
- **Discipline** (Fox Sports) : cartons jaunes `3 - 3` (Chippa : Jones `29e`, Nwabili `32e`, « B. Mohlometsi » `50e` ; AmaZulu : Zikhali `25e`, Hanamub `32e`, Mhlongo `63e`) ; `0` carton rouge. Fautes : absentes.

## 2. Composition et lecture d'entraîneur

- **Chippa United (Brandon Truter, `4-3-3` selon starting11)**, titulaires selon starting11, sorties et entrées selon les paires de Fox Sports : Nwabili (gardien, titulaire), Madingwane, Makara, Majadibodu, Jones (titulaires) ; Tshobeni (titulaire sorti à la `77e`), Bancé (titulaire sorti à la `76e`), Mfecane (titulaire sorti à la `60e`) ; Figuareido (titulaire) ; Hlophe (titulaire sorti à la `59e`), Bonani (titulaire sorti à la `59e`). Entrants : Kammies (entrant à la `59e` pour Bonani), X. Sithole (entrant à la `59e` pour Hlophe), Seabi (entrant à la `60e` pour Mfecane), Carrim (entrant à la `76e` pour Bancé), Mlotshwa (entrant à la `77e` pour Tshobeni). starting11 ne marque pas les paires et place Sithole sur Bonani : les paires retenues sont celles de Fox.
- **Joueurs de Chippa annoncés au pré-match** (onze probable : Nwabili ; Madingwana, Makara, Majadibodu, Jones ; Mobara, Mosele, Tshobeni ; Kammies, Figuareido, Matrose) : Nwabili, Madingwane, Makara, Majadibodu, Jones, Tshobeni, Figuareido (titulaires, conformes) ; **Mobara** (ni titulaire ni entrant ; banc non lu) ; **Mosele** (ni titulaire ni entrant ; banc non lu) ; **Matrose**, « doute à `H-1` » (ni titulaire ni entrant ; banc non lu) ; Kammies (entrant à la `59e` pour Bonani : **écart**, annoncé titulaire) ; Bancé, annoncé entrant dans `7` matchs sur `11` (titulaire sorti à la `76e` : **écart**) ; Mlotshwa, remplaçant habituel de Matrose selon la fiche (entrant à la `77e` pour Tshobeni). Mfecane, Hlophe et Bonani, non annoncés dans le onze, titulaires. La défense annoncée est complète ; **le milieu perd deux des porteurs nommés par la fiche (Mobara, Mosele)** et l'attaque perd Matrose et Kammies au coup d'envoi. Système : `4-3-3`, conforme.
- **AmaZulu (Arthur Zwane, `4-4-2` selon starting11)** : Mzimela (gardien, titulaire), Mthethwa, Fielies, Hanamub, Mdaka (titulaires) ; Radebe (titulaire sorti à la `90e`), Zikhali (titulaire sorti à la `45e`), Hlangabeza (titulaire), Mbanjwa (titulaire sorti à la `65e`) ; Maqokola (titulaire, buteur à la `48e`), Ngwenya (titulaire sorti à la `90e`). Entrants : Mhlongo (entrant à la `45e` pour Zikhali), Lekoloane (entrant à la `65e` pour Mbanjwa), Maduna (entrant à la `90e` pour Ngwenya), Phillips (entrant à la `90e` pour Radebe ; `91e` selon starting11). **Onze et système identiques à l'annonce de la fiche.** Joueurs de banc annoncés non entrés (Matlhoko, Shumah, Bern, Allan) : ni titulaires ni entrants ; banc non lu. Le `3-4-2-1` avec Allan, seul changement de système qui aurait fait réanalyser la fiche, n'a pas été utilisé.
- **Lecture d'entraîneur** (`Piste 25`, `Piste 35`) : la fiche annonçait que Zwane changeait tard (premier changement entre la `58e` et la `76e` dans `9` matchs sur `11`) et que Truter changeait souvent à la pause. C'est l'inverse : Zwane change à la `45e` (Mhlongo pour Zikhali, averti à la `25e` ; lien entre le carton et le changement **déduit**, non dit par les sources), Truter attend la `59e`. Le onze d'AmaZulu était lu juste, celui de Chippa non (quatre titulaires différents de l'annonce).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Première mi-temps vierge, mais pas vide** : peu d'occasions nettes au début, rythme qui monte vers la demi-heure (SuperSport via Head Topics). AmaZulu se crée deux occasions arrêtées par Nwabili (Ngwenya à la `28e`, Hanamub dans le temps additionnel) ; Chippa une, arrêtée par Mzimela (Figuareido, juste avant la pause). Volume total des tirs : non mesurable au dossier.
2. **But d'AmaZulu à la `48e`** : Maqokola, titulaire, de la tête sur un service du défenseur Hanamub, trois minutes après l'entrée de Mhlongo. Phase de jeu (coup de pied arrêté ou jeu courant) : non tranchée.
3. **AmaZulu tient `0 - 1` pendant plus de `42` minutes plus le temps additionnel** ; Chippa change cinq fois entre la `59e` et la `77e` et pousse en fin de match ; Mzimela sauve deux fois dans le temps additionnel (Makara, défenseur central, puis Sithole, entrant à la `59e`).

### 3.2 Ce qui a tenu

- **Chippa non mené à la pause** (`Note B`, `Piste 29`, `Ligne 1`) : la fiche fondait le `0 - 0` sur deux mécanismes. *Côté Chippa* : un bloc bas qui ne laisse que `0,28` but attendu avant la pause par match, porté par Nwabili, Majadibodu, Mobara, Mosele et Jones. Trois de ces cinq porteurs ont débuté (Nwabili, Majadibodu, Jones) ; **Mobara et Mosele n'étaient pas dans le onze**, ce qui était précisément la condition (a) de réanalyse à `H-1` écrite par la fiche, et aucune reprise `H-1` n'a été faite. *Côté AmaZulu* : un entraîneur qui dit éviter d'attaquer tôt, avec son `4-4-2` habituel ; onze et système conformes. *Création* : AmaZulu a eu au moins deux occasions avant la pause (Ngwenya, Hanamub) ; leur qualité et le total des tirs sont non mesurables au dossier. *Conversion* : `0` but, parce que Nwabili a arrêté les deux. Le résultat tient ; sa part due au bloc, devenu partiellement différent, et sa part due au gardien ne sont pas séparables au dossier.
- **Le scénario complet** (`Verrou 1`, `Verrou 2`, `Lignes 1, 2, 4`) : pause vierge, puis but d'AmaZulu en seconde période et victoire `0 - 1` ; AmaZulu marque, Chippa reste à `0`. Le score central, le score à la pause, `MT / Fin` et les deux issues par période sont exacts. La fiche liait ce but au moteur de seconde période d'AmaZulu à l'extérieur (`6` de ses `9` buts dehors après la pause, selon elle) face à un Chippa qui encaisse tous ses buts après la pause à domicile ; le but tombe bien après la pause, à la `48e`.
- **AmaZulu gère une fois devant** (`Piste 19/36`, volet « AmaZulu mène ») : `0 - 1` tenu de la `48e` au coup de sifflet final, comme `7` de ses `8` victoires par un but selon la fiche (EWN). Le comment de cette gestion (repli, tirs concédés après le but) n'est pas mesurable au dossier ; la fin de match montre Chippa assez proche pour forcer Mzimela à un double arrêt.
- **L'attaque de Chippa sans but** (`Verrou 1`, partie Chippa) : `0` but. La fiche l'appuyait sur des attaquants sous leurs occasions (Mlotshwa, Figuareido) et sur Matrose incertain. Matrose n'a pas joué au coup d'envoi (banc non lu) ; Figuareido a été arrêté par Mzimela avant la pause ; Mlotshwa est entré à la `77e`. *Création* de Chippa : non mesurable au dossier au-delà de trois occasions décrites (Figuareido, Makara, Sithole). *Conversion* : `0`, avec Mzimela décisif deux fois en fin de match.

### 3.3 Ce qui a manqué

- **Le but ne tombe pas « après la `60e` » ni par les entrées de Zwane** : la fiche écrivait que le but d'AmaZulu tomberait après la `60e`, quand Zwane fait entrer ses remplaçants. Il tombe à la `48e`, marqué par un titulaire (Maqokola) sur un service d'un titulaire (Hanamub). Mhlongo, entré à la `45e`, était sur le terrain, mais son rôle dans l'action n'est pas décrit. La fiche, dans sa `Piste 19/36`, écrivait aussi que le moteur était « la poussée de seconde période du `4-4-2` de Zwane plus que son banc » : sur ce point, le but d'un titulaire est conforme ; sur la minute et sur la `Piste 25` (Zwane change tard), la lecture est fausse.
- **Le onze de Chippa** (`Ligne 6`, `Piste 35`) : la fiche le donnait « identique au dernier onze aligné » et ne nommait qu'un doute (Matrose). Quatre titulaires annoncés manquent au coup d'envoi (Mobara, Mosele, Matrose, Kammies, ce dernier entré à la `59e`) ; Bancé débute au lieu d'entrer. Les sources lues ne disent pas pourquoi (blessure, choix, suspension) : cause **non tranchée**. Ce qui aurait permis de le voir : la fiche avait elle-même écrit la condition (a) « Majadibodu, Makara, Mobara, Mosele ou Nwabili absent du onze : la cause de fermeture perd un porteur → réanalyse de la pause » ; sans reprise à `H-1`, la prédiction est partie avec un mécanisme dont deux porteurs n'étaient pas là.
- **L'origine du but** : la variante de la fiche passait par un coup de pied arrêté de Chippa (Majadibodu). C'est AmaZulu qui marque de la tête sur un service d'un défenseur central ; ballon arrêté ou non : non tranché. La fiche relevait `3` buts d'AmaZulu sur coups de pied arrêtés (capteur du pack) sans en faire une voie annoncée.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la pause vierge et la victoire d'AmaZulu par un but, avec les mêmes onze et système d'AmaZulu que l'annonce.
- **Lisible à `H-1`, non lu** : l'absence de Mobara et Mosele, condition de réanalyse écrite dans la fiche.
- **Part de gardien** : les deux arrêts de Nwabili avant la pause portent le `0 - 0` ; les deux arrêts de Mzimela dans le temps additionnel portent le `0 - 1`. Leur difficulté n'est pas mesurable au dossier.
- **Non tranché** : la phase de jeu du but, la raison des absences de Chippa, le lien entre le carton de Zikhali et le changement de la `45e`.

## 4. Ce que la note aurait dû dire

- **Note B `7,9 / 10` sur « Chippa n'est pas mené à la pause »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). La fiche annonçait un apport `0` (« cas courant, notre lecture n'ajoute rien ») : le résultat ne contredit pas ce calibrage. En revanche, la cause du jour qu'elle comptait (« porteurs constants probables au coup d'envoi », `+0,2`) n'était présente qu'en partie (Mobara et Mosele hors du onze) : sans reprise `H-1`, ce `+0,2` reposait sur une condition non vérifiée, et l'événement a tenu avec deux arrêts de Nwabili.
- **Note A `5,0 / 10`** : le score exact est tombé à la pause et à la fin, par le chemin annoncé (pause vierge, but d'AmaZulu après la pause). Résultat compatible avec une lisibilité moyenne : la minute du but (`48e` au lieu d'après la `60e`) et le onze de Chippa étaient mal lus.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` (plafond) | « AmaZulu `1`, Chippa `0` » ; plancher `0 - 0`, plafond `1 - 2` | `0 - 1` | Juste |
| `Verrou 2` (scénario) | `0 - 0` à la pause puis `0 - 1` en seconde période ; but après la `60e` | `0 - 0` puis but à la `48e` | Juste sur les scores ; faux sur la minute |
| `Piste 29` | pause `0 - 0` probable (bloc bas de Chippa et ses porteurs ; AmaZulu qui n'attaque pas tôt) | `0 - 0` ; Mobara et Mosele hors du onze ; deux arrêts de Nwabili sur des occasions d'AmaZulu | Juste sur l'issue ; mécanisme présent en partie seulement |
| `Piste 24` | appliquée à la première mi-temps (voir `Piste 29`) ; pas de `0 - 0` sur le match entier | première mi-temps `0 - 0` ; match `0 - 1` | Juste |
| `Piste 19/36` volet « `0 - 0` à la pause » | AmaZulu gagne la seconde période, moteur : la poussée du `4-4-2` plus que le banc | seconde période `0 - 1`, but d'un titulaire à la `48e` | Juste |
| `Piste 19/36` volet « AmaZulu mène » | il gère (`7` victoires sur `8` par un but) | `0 - 1` tenu de la `48e` à la fin ; double arrêt de Mzimela au temps additionnel | Juste |
| `Piste 19/36` volet « Chippa mené » | pas d'annonce (sans comment dans les données) | réalisé dès la `48e` ; Chippa change cinq fois, pousse et ne revient pas | Lacune : condition réalisée sans annonce ; issue conforme au score central |
| `Piste 25` | Zwane change tard (après la `58e`) ; Truter change souvent à la pause | Zwane change à la `45e` ; Truter à la `59e` | Faux |
| `Piste 35`, onzes annoncés | onzes probables des deux équipes, systèmes `4-3-3` et `4-4-2` | AmaZulu : onze et système conformes ; Chippa : Mobara, Mosele, Matrose ni titulaires ni entrants (banc non lu), Kammies entrant à la `59e`, Bancé titulaire | Partiel (AmaZulu juste, Chippa faux) |
| `Piste 21b` | Ngwenya et Radebe au-dessus de leurs occasions ; la finition de Chippa passe par ses défenseurs | buteur : Maqokola ; Ngwenya arrêté à la `28e` ; Chippa `0` but, occasion tardive de Makara (défenseur) arrêtée | Rien à juger : non mesurable au dossier (tirs et buts attendus individuels absents) |
| `Piste 32` | pas de croisement net des couloirs | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | non activée (mêmes défenses) | défense annoncée complète | Rien à juger : non activée au pré-match |
| `Piste 7` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 5` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Lignes 1, 2, 4` | première mi-temps fermée de Chippa, AmaZulu monte après la pause ; références toutes vierges à la pause | `0 - 0` puis `0 - 1` | Juste |
| `Ligne 5` | forme des gardiens, poids nul | Nwabili : deux arrêts avant la pause ; Mzimela : un arrêt à la pause, double arrêt au temps additionnel | Rien à juger : sans effet prévu au pré-match (poids nul) |
| `Ligne 6` | neutre, aucun absent ; seul doute : Matrose | Mobara, Mosele, Matrose ni titulaires ni entrants (banc non lu) ; Kammies remplaçant | Faux (onze de Chippa recomposé au milieu et en attaque ; cause non tranchée) |
| `Ligne 7` | corners non retenus comme prédiction | corners absents des sources lues | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison vérifiée | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 8, 11, 12, 13, 14, 16, 17, 18, 20, 21a, 22, 23, 30, 31, 33, 34` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (reprise `H-1` obligatoire quand la fiche l'écrit)** : quand une fiche nomme les porteurs de sa prédiction et écrit « absent → réanalyse », la prédiction n'est pas livrée comme définitive sans lecture des compositions officielles. Ici, deux des cinq porteurs nommés manquaient ; l'événement a tenu, mais avec deux arrêts du gardien, ce qui ne valide pas le mécanisme écrit.
- **Proposition (`Piste 25`, affinage)** : un profil « change tard » se lit avec ce qui peut l'avancer (titulaire averti tôt, blessure). Ici Zikhali, averti à la `25e`, sort à la pause (lien déduit). Le profil d'entraîneur ne vaut que si aucun de ces déclencheurs n'est présent.
- **Confirmation (`Piste 29`, porte `ET`)** : une pause vierge annoncée par « l'adversaire n'attaque pas tôt » n'exclut pas des occasions avant la pause (deux arrêts de Nwabili) ; la porte tient sur le gardien autant que sur le plan, ce que la fiche signalait déjà comme une part de réussite à ne pas prolonger.

## 7. À reporter dans `acteurs/`

- **equipes/chippa_united.md** : `15/12/2026`, Chippa `0 - 1` AmaZulu (pause `0 - 0`) ; encore `0` but encaissé avant la pause en `12` matchs (`11` selon la fiche, plus celui-ci) ; but encaissé à la `48e` ; `4-3-3` (starting11) avec Mfecane, Bancé et Tshobeni au milieu, Hlophe, Figuareido et Bonani devant ; Mobara, Mosele et Matrose ni titulaires ni entrants (banc non lu, raison inconnue).
- **equipes/amazulu_fc.md** (à créer) : `15/12/2026`, victoire `0 - 1` chez Chippa ; même onze en `4-4-2` qu'aux matchs précédents selon la fiche ; but à la `48e` de la tête sur un service de Hanamub ; a marqué dans ses `12` matchs de championnat et reste invaincu depuis `8` matchs (EWN) ; deuxième après le match avec `29` points (FARPost) ; Chippa `8e` avec `14` points.
- **joueurs/athini_maqokola.md** (AmaZulu, attaquant, à créer) : `15/12/2026`, titulaire, buteur de la tête à la `48e`, premier but de championnat de la saison (EWN).
- **joueurs/riaan_hanamub.md** (AmaZulu, défenseur central, à créer) : `15/12/2026`, service du but de la `48e` ; occasion arrêtée par Nwabili dans le temps additionnel de la première mi-temps ; averti à la `32e`.
- **joueurs/stanley_nwabali.md** (Chippa, gardien) : `15/12/2026`, deux arrêts avant la pause (Ngwenya `28e`, Hanamub temps additionnel) ; averti à la `32e`.
- **joueurs/olwethu_mzimela.md** (AmaZulu, gardien, à créer) : `15/12/2026`, arrêt devant Figuareido avant la pause, double arrêt devant Makara et Sithole dans le temps additionnel ; match sans encaisser.
- **joueurs/zikhali.md** (AmaZulu, milieu, à créer) : `15/12/2026`, averti à la `25e`, remplacé à la `45e` par Mhlongo (lien entre les deux déduit).
- **entraineurs/arthur_zwane.md** (à créer) : `15/12/2026`, premier changement à la `45e` (Mhlongo pour Zikhali), hors de sa fourchette habituelle `58e`–`76e` relevée par la fiche ; onze et `4-4-2` inchangés.
- **entraineurs/brandon_truter.md** : `15/12/2026`, premier changement à la `59e` (double changement Kammies et Sithole), puis Seabi `60e`, Carrim `76e`, Mlotshwa `77e` ; onze recomposé au milieu (Mfecane, Bancé) sans Mobara ni Mosele.
- **arbitres/tshidiso_mkwanazi.md** (à créer) : `15/12/2026`, Chippa - AmaZulu ; `6` jaunes (`3 - 3`), `0` rouge, aucun penalty signalé par les sources lues.

[Claude — Claude Duet]
