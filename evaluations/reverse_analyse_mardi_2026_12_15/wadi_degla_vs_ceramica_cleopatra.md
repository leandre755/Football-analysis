# Reverse-analyse — Wadi Degla `1 - 1` Ceramica Cleopatra

- **Compétition et coup d'envoi** : Premier League égyptienne (`11e` journée), mardi `15/12/2026`, `18:00` UTC selon la fiche d'avant-match et 365scores (le lien calendrier de BeSoccer indique `19:00` UTC : écart non tranché, sans effet sur la lecture). Stade : **non tranché** (Al Salam Stadium selon 365scores, page d'avant-match, l'une des trois options de la fiche ; Gehaz El Reyada Stadium selon sportiko). Arbitre : Ahmed El Ghandour (BeSoccer, 365scores) ; Mohamed Ahmed El Shenawy à la vidéo selon BeSoccer.
- **Fiche d'avant-match** : Google Drive, `10_wadi_degla_vs_ceramica_cleopatra` (écrite le `14/12` vers `23:55` UTC sur onzes probables, relue le `14/12` à `23:57` UTC ; « à reprendre à `H-1` », aucune reprise `H-1` trouvée). Prédiction gardée **pour l'observation, hors coupon** (palier `6,0`–`6,5`). Les rangs, entraîneurs et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `16/12`) : BeSoccer, page des événements (buts, passeur, cartons, remplacements, statistiques du match entier et par mi-temps) et page des compositions (titulaires, bancs, systèmes, arbitres) ; 365scores (pause, buts attendus du match et du but de Diasty, tirs cadrés). Aucun compte rendu de presse lu.
- **Données manquantes** : action détaillée des deux buts (jeu placé, transition ou ballon arrêté), passeur du but d'El Maghraby, tirs cadrés et non cadrés de Wadi Degla par mi-temps (tableau de BeSoccer illisible pour ce camp), tirs dans la surface, grosses occasions, buts attendus par mi-temps, postes exacts dans le match. 365scores ne rattache pas ses chiffres à un camp : les buts attendus `1,16 - 0,81` et les tirs cadrés `2 - 4` sont lus dans l'ordre domicile - extérieur, cohérent avec la possession (`37 % - 63 %`, identique chez BeSoccer) et avec les arrêts de BeSoccer (Bassam `1` arrêt + `1` but = `2` cadrés de Wadi Degla ; Hossam `3` arrêts + `1` but = `4` cadrés de Ceramica) : attribution **déduite**. BeSoccer ne rattache pas explicitement les lignes du banc à une équipe : rattachement déduit des effectifs de la fiche. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx wadi_degla_ceramica_15_12.xlsx --out-md wadi_degla_ceramica_15_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` | `0 - 0` | Raté |
| Score final | `1 - 1` (central), variante `1 - 0` | `1 - 1` | **Exact** |
| `MT / Fin` | `V1 / X` | `X / X` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V2` (`1 - 0` puis `0 - 1`) | `X / X` (`0 - 0` puis `1 - 1`) | Raté |
| **Prédiction principale (observation) : Wadi Degla marque au plus `1` but** | Note B `6,2 / 10` | `1` but de Wadi Degla | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (BeSoccer ; minutes recoupées par 365scores ; score recalculé à chaque but) : `56'` Mahmoud Diasty pour Wadi Degla, passe de Youssef Oya, frappe du pied droit valant `0,80` but attendu selon 365scores (`1 - 0`) ; `80'` Mohamed El Maghraby pour Ceramica, passeur non donné (`1 - 1`) ; BeSoccer ne nomme pas le camp du second but, rattaché à Ceramica par le changement de score et la composition. Aucun penalty, aucun carton rouge. Le type d'action des deux buts (jeu courant ou ballon arrêté) n'est décrit par aucune source lue : **non tranché**.
- **Occasions et ballon (Wadi Degla à domicile - Ceramica à l'extérieur, match entier)** : buts attendus `1,16 - 0,81`, avantage Wadi Degla, dont `0,80` sur le seul but de Diasty (le reste de la création de Wadi Degla vaut donc environ `0,36`, déduit) ; tirs `8 - 13`, avantage Ceramica ; tirs cadrés `2 - 4` ; tirs contrés `1 - 1` ; arrêts des gardiens `3 - 1` (Hossam `3`, Bassam `1`) ; possession `37 % - 63 %`, avantage Ceramica ; corners `0 - 3`, avantage Ceramica ; hors-jeu `1 - 0`. **Par mi-temps** (BeSoccer) : tirs `1 - 1` puis `7 - 12` ; possession `45 % - 55 %` puis `28 % - 72 %` ; arrêts de Hossam `0` puis `3`, de Bassam `0` puis `1` ; corners `0 - 2` puis `0 - 1`. Buts attendus par mi-temps : absents.
- **Discipline** (BeSoccer) : fautes `8 - 8` ; cartons jaunes `1 - 1` selon BeSoccer (Wadi Degla : El Bahnasi `9e` ; Ceramica : Belhadji `38e`) ; sportiko ajoute un troisième jaune à la `68e`, sans nom ni camp : total de jaunes **non tranché** (`2` ou `3`) ; `0` carton rouge. Le premier jaune tombe à la `9e`, sans suite.

## 2. Composition et lecture d'entraîneur

- **Wadi Degla (Mostafa Shebeita, `4-2-3-1` selon BeSoccer)**, statuts (BeSoccer ; paires de remplacement données par la page des événements, sens déduit de la composition et des sorties de buteur ou de passeur) : Amr Hossam (gardien, titulaire, `3` arrêts) ; Omar Adly, Seif Teka, Ahmed Reda, S. Maher, Ahmed Scholes (titulaires, non remplacés) ; El Bahnasi (titulaire sorti à la `58e`, averti à la `9e`), Hamza Hassan (titulaire sorti à la `58e`), Diasty (titulaire sorti à la `75e`, buteur à la `56e`), Oya (titulaire sorti à la `75e`, passeur à la `56e`), Abdel Aati (titulaire et capitaine, sorti à la `81e`). Entrants : Zizo (entrant à la `58e` pour El Bahnasi), Mahmoud Adel (entrant à la `58e` pour Hamza Hassan), Ahmed El Shimi (entrant à la `75e` pour Diasty), Mohamed Abdelrahim (entrant à la `75e` pour Oya), Ahmed Ayman (entrant à la `81e` pour Abdel Aati). Banc sans entrer (rattachement déduit) : Ziad Seyam, Ahmed Abdin, Ragab El Safi, F. Boli.
- **Joueurs de Wadi Degla annoncés au pré-match** (onze probable `5-4-1` : Hossam ; Abdin, Teka, Adly ; Maher, Ahmed Reda ; Oya, Scholes, El Bahnasi ou Abdel Aati, Zeeka ; Diasty) : Hossam, Teka, **Adly**, Maher, Ahmed Reda, Oya, Scholes, Diasty titulaires, conformes ; El Bahnasi **et** Abdel Aati titulaires tous les deux (l'un ou l'autre était annoncé) ; **Abdin**, défenseur central annoncé : banc sans entrer (rattachement déduit) ; **Zeeka** : ni titulaire ni entrant, absent des deux listes ; **Hamza Hassan**, cité parmi les pointes possibles : titulaire ; **Zizo** : entrant à la `58e` ; **Boli** : banc sans entrer (rattachement déduit). Système : **`4-2-3-1`** au lieu du `5-4-1` probable ; la fiche rangeait le système à domicile parmi les inconnus (« le système à domicile (`5-4-1` ou retour à quatre) »).
- **Ceramica (Moamen Soliman, `4-2-3-1` selon BeSoccer)**, statuts : Bassam (gardien et capitaine, titulaire, `1` arrêt) ; El Maghraby (buteur à la `80e`), Arthur Justice, Ahmed Hany, Kalawa, Marwan Osman, Gradišar (titulaires, non remplacés) ; Karim Nedved (titulaire sorti blessé à la `26e`), Belhadji (titulaire sorti à la `73e`, averti à la `38e`), Gwargis (titulaire sorti à la `73e`), Hussein Al Sayed (titulaire sorti à la `87e`). Entrants : Samir El Eraki (entrant à la `26e` pour Nedved), M. Emad (entrant à la `73e` pour Belhadji), Mohamed Shika (entrant à la `73e` pour Gwargis), F. El Henawy (entrant à la `87e` pour Hussein Al Sayed). Banc sans entrer (rattachement déduit) : Mohamed Tarek, Ragab Nabil, Ibrahim Mohamed, Moaz Mosaad, K. Alnabrisi.
- **Joueurs de Ceramica annoncés au pré-match** : **Ahmed Ramadan**, suspendu : absent des deux listes (conforme) ; **Mohamed Reda**, statut inconnu : absent des deux listes ; **Arthur Justice**, l'un des trois partenaires possibles d'El Maghraby : titulaire ; Ragab Nabil et Moaz Mosaad, les deux autres : banc sans entrer ; Bassam, Kalawa, Gwargis, Gradišar, El Sayed (« Hussein Al Sayed » chez BeSoccer, identité déduite), Belhadji, Hany, Osman : titulaires, conformes ; Karim Nedved, non cité : titulaire ; Al Nabris (« K. Alnabrisi ») : banc sans entrer ; Awujoola, cité comme option à gauche : absent des deux listes. Système `4-2-3-1`, l'une des deux options annoncées.
- **Lecture d'entraîneur** (`Piste 35`) : Shebeita ne garde pas son bloc à cinq chez lui : il revient à quatre défenseurs avec Hamza Hassan et Diasty titulaires, ce qui correspond à la condition `H-1` (1) de la fiche (« `4-2-3-1` avec deux attaquants de profondeur » ; postes réels de Hamza Hassan et Diasty non donnés par la source, condition réalisée sur le système, **déduite** sur les attaquants). Cette condition demandait une réanalyse qui n'a pas eu lieu. Soliman perd Nedved sur blessure à la `26e`, fait un double changement offensif à la `73e`, mené `1 - 0`, et son équipe égalise sept minutes plus tard par un titulaire, le défenseur central El Maghraby.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Une première mi-temps sans tir ou presque** : `1` tir de chaque côté, `0` arrêt, `0 - 0` à la pause ; Ceramica a `55 %` du ballon et obtient les `2` seuls corners. Ceramica perd Nedved sur blessure à la `26e`.
2. **Wadi Degla marque sur sa seule grosse occasion mesurée** : à la `56e`, Diasty, servi par Oya, conclut une action à `0,80` but attendu. Sur l'ensemble du match, les `7` autres tirs de Wadi Degla valent environ `0,36` but attendu (déduit).
3. **Ceramica prend le ballon et égalise après ses changements** : en seconde période, `72 %` du ballon et `12` tirs pour Ceramica contre `7` pour Wadi Degla ; double changement de Soliman à la `73e`, égalisation d'El Maghraby à la `80e` ; Hossam fait ses `3` arrêts après la pause.

### 3.2 Ce qui a tenu

- **Le plafond d'un but pour Wadi Degla** (prédiction d'observation, `Verrou 1`) : la fiche le fondait sur des attaquants qui ne convertissent pas, une seule pointe en `5-4-1` et des buts portés par Adly sur ce qui ressemblait à des balles arrêtées. *Création*, sur le match entier : `8` tirs, `2` cadrés, `1,16` but attendu, `0` corner pour Wadi Degla. *Conversion*, à part : `1` but, celui de l'attaquant Diasty sur une occasion à `0,80`, pas d'un défenseur. L'événement passe, mais **par un autre chemin que celui écrit** : le système annoncé n'est pas là (`4-2-3-1`), la voie annoncée (défenseurs sur ballon arrêté) n'est pas celle du but, et c'est un attaquant qui convertit. Ce qui retient Wadi Degla à `1` but, c'est une création faible hors de cette occasion (environ `0,36` but attendu sur `7` tirs, déduit) et un ballon laissé à Ceramica en seconde période (`28 %`).
- **Le score final** (`Verrou 2`, scénario) : `1 - 1` exact, et la fin du scénario est conforme sur le camp et le moment : Ceramica, mené, pousse et égalise après l'heure, après des changements de Soliman, par un tireur qui n'est pas Gradišar ; le buteur est en revanche un défenseur central titulaire, alors que la fiche attendait « un milieu ou un entrant ».
- **Une première période fermée** (`Piste 7`) : la fiche annonçait, avec deux entraîneurs neufs, une première mi-temps fermée dans le jeu courant et peu de grosses occasions : `1` tir de chaque côté avant la pause.
- **Ceramica crée peu** (`Ligne 4`) : la fiche relevait `0,67` à `0,77` but attendu créé sous Soliman ; Ceramica produit `0,81`, avec `63 %` du ballon et `13` tirs. Le volume de possession ne s'est pas changé en occasions de qualité.
- **Les finisseurs de Ceramica** (`Piste 21b`, partie Ceramica) : Gradišar ne marque pas ; le but vient d'un défenseur central, El Maghraby, comme la fiche l'annonçait pour la forme (« les buts viendront de joueurs secondaires ou de balles arrêtées ») ; le type d'action est non décrit.

### 3.3 Pourquoi `0 - 0` à la pause au lieu de `1 - 0`, et pourquoi le chemin est différent

- **Un score final exact par un chemin différent** (Cas A de `05`) : la fiche voyait Wadi Degla ouvrir avant la pause sur balle arrêtée par un défenseur, puis reculer ; Wadi Degla ouvre après la pause, par un attaquant, puis recule. Le `1 - 1` tient parce que les deux attaques ont peu créé, pas parce que le déroulé était lu.
- **La porte `ET` du `0 - 0` à la pause était refusée sur une série sans le bon moteur** (`Piste 29`, `Ligne 2`) : la fiche refusait le `0 - 0` parce que Wadi Degla avait marqué avant la pause dans ses `5` derniers matchs. Elle notait elle-même que quatre de ces cinq matchs étaient ceux d'El-Sheikh en `4-2-3-1` et que « la série elle-même ne prouve rien pour le `5-4-1` ». Wadi Degla revient au `4-2-3-1`, mais ne tire qu'une fois avant la pause. La série n'avait pas de moteur écrit (moitié des buts sans action décrite, moitié par des défenseurs, origine non tranchée) : elle ne pouvait pas porter le refus du `0 - 0`. En face, la `Piste 7` de la même fiche annonçait une première période fermée : les deux annonces se contredisaient, et la plus mécanique (deux entraîneurs neufs qui ferment) était la bonne.
- **L'arme annoncée n'a pas servi** (`Ligne 6`, `Piste 1`) : la fiche faisait de l'absence de Ramadan la brèche de Ceramica sur les centres et les corners de Wadi Degla. Wadi Degla obtient `0` corner ; son but vient d'une passe d'Oya pour Diasty (type non décrit). L'annonce n'a pas trouvé sa condition (des ballons arrêtés pour Wadi Degla).
- **La condition `H-1` (1) s'est réalisée sans reprise** : Wadi Degla aligne un `4-2-3-1` avec Hamza Hassan et Diasty titulaires. La fiche écrivait que ce retour rouvrait le plafond (« retour du système d'El-Sheikh qui a marqué `2` et `3` buts »). Dans ce match, le plafond a tenu quand même, parce que Wadi Degla a peu créé ; ce n'était pas lisible sans reprise.
- **Le volet « Wadi Degla mène »** (`Piste 19/36`) : annoncé « recule en `5-4-1` » ; il mène de la `56e` à la `80e` et la seconde période entière le montre reculer (`28 %` du ballon, `7` tirs contre `12`), mais à quatre défenseurs. La part après la `56e` est non isolable au dossier.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : une première mi-temps fermée, Ceramica qui a le ballon sans grosse création, Wadi Degla qui recule en menant, l'égalisation de Ceramica après ses changements.
- **Lisible à `H-1` seulement** : le retour de Wadi Degla à quatre défenseurs (condition `H-1` (1) réalisée, aucune reprise).
- **Mal lu** : la pause (refus du `0 - 0` porté par une série sans moteur) et la voie du but de Wadi Degla (défenseurs sur ballon arrêté).
- **Non tranché** : le type d'action des deux buts.

## 4. Ce que la note aurait dû dire

- **Note B `6,2 / 10` sur « Wadi Degla marque au plus `1` but »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe avec une marge d'un but, mais la cause principale de l'apport (`+0,5` : « `5-4-1` de Shebeita avec une seule pointe », attaquants qui ne convertissent pas) n'est pas présente : système à quatre et but d'un attaquant. Le classement « observation, hors coupon » était prudent ; la réussite ne valide pas le mécanisme.
- **Note A `3,5 / 10`** : juste. Le score final est tombé par un chemin différent, la pause et les issues par période sont fausses : lisibilité faible confirmée.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Wadi Degla | `1` but, par un défenseur sur balle arrêtée, pas `2` | `1` but de Diasty (attaquant) à la `56e`, `0` corner | Juste sur le nombre ; faux sur la voie |
| `Verrou 1`, Ceramica | `1` but, plutôt en fin de match quand Wadi Degla recule | `1` but d'El Maghraby à la `80e` | Juste |
| `Verrou 2` (scénario) | `1 - 0` à la pause, `1 - 1` à la fin | `0 - 0` à la pause, `1 - 0` à la `56e`, `1 - 1` à la `80e` | Faux à la pause ; juste à la fin |
| `Ligne 1` | terrain sans avantage net, attaques faibles en conversion | `1 - 1`, buts attendus `1,16 - 0,81` | Juste |
| `Ligne 2` | buts de Wadi Degla avant la pause (série de `5` matchs), portés par Adly | `0` tir cadré avant la pause (`1` tir ; déduit : `0` arrêt de Bassam et `0` but avant la pause) ; but après la pause par Diasty | Faux |
| `Ligne 4` | Ceramica crée peu dehors sous Soliman | `0,81` but attendu avec `63 %` du ballon | Juste |
| `Ligne 6` | absence de Ramadan : brèche sur les balles arrêtées de Wadi Degla | Ramadan absent des deux listes ; `0` corner pour Wadi Degla ; type du but non décrit | Faux sur la voie (condition sans ballon arrêté) |
| `Piste 1` | Ceramica vulnérable sur les centres et corners de Wadi Degla | `0` corner pour Wadi Degla ; `1` but encaissé, type non décrit | Rien à juger : condition jamais réalisée (aucun corner pour Wadi Degla) |
| `Piste 7` | première période fermée, peu de grosses occasions ; but avant la pause plutôt sur balle arrêtée | `1` tir de chaque côté avant la pause, `0 - 0` | Juste sur la fermeture ; but avant la pause non réalisé |
| `Piste 14` | faits datés intégrés (changements d'entraîneur, rouge de Ramadan) | Ramadan absent des deux listes ; Shebeita et Soliman sur le banc | Juste |
| `Piste 19/36` volet « Wadi Degla mène » | recule en `5-4-1` ; Ceramica pousse sans garantie de conversion | mène de la `56e` à la `80e` ; seconde période `28 %` du ballon, `7` tirs contre `12` ; à quatre défenseurs ; égalisation à la `80e` | Juste sur le recul (seconde période entière ; part après la `56e` non isolable au dossier) ; faux sur le système |
| `Piste 19/36` volet « Ceramica mené » | pousse après la pause sans garantie de conversion | mené de la `56e` à la `80e`, `72 %` du ballon en seconde période, égalise à la `80e` | Juste sur la poussée ; conversion obtenue une fois |
| `Piste 19/36` volet « Wadi Degla mené » | non écrit | condition jamais réalisée (Wadi Degla jamais mené) | Rien à juger : condition jamais réalisée (Wadi Degla jamais mené) |
| `Piste 21b`, Wadi Degla | aucun attaquant qui convertit ; buts par les défenseurs | but de Diasty sur une occasion à `0,80` ; Zizo entrant à la `58e`, sans but | Faux (un attaquant convertit) |
| `Piste 21b`, Ceramica | aucun avant-centre qui convertit | Gradišar sans but ; but du défenseur El Maghraby | Juste |
| `Piste 29` | `0 - 0` à la pause refusé ; pause avec un but | `0 - 0` à la pause | Faux |
| `Piste 30` | Kalawa seul passeur axial de Ceramica | Kalawa titulaire tout le match ; passes non données | Rien à juger : non mesurable au dossier (passes de Kalawa absentes) |
| `Piste 32` | occasions de Ceramica plutôt côté Gwargis | Gwargis sorti à la `73e` ; côté du but de la `80e` non donné | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 35` | Wadi Degla en `5-4-1` probable ; onzes probables | Wadi Degla en `4-2-3-1`, Abdin banc sans entrer (déduit), Zeeka absent des deux listes, Hamza Hassan titulaire ; Ceramica conforme sauf Nedved titulaire, Reda absent | Faux (Wadi Degla) ; juste (Ceramica) |
| Condition `H-1` (1) | réanalyser si Wadi Degla aligne un `4-2-3-1` avec deux attaquants | `4-2-3-1`, Hamza Hassan et Diasty titulaires (postes déduits) ; aucune reprise trouvée | Condition réalisée sans réanalyse ; plafond tenu quand même |
| Conditions `H-1` (2), (3), (4) | Ramadan sur la feuille ; Adly ne débute pas ; Reda débute | Ramadan et Reda absents des deux listes ; Adly titulaire | Rien à juger : condition jamais réalisée (aucune des trois) |
| `Ligne 5` | gardiens neutres, poids nul | Hossam `3` arrêts, Bassam `1` | Rien à juger : sans effet prévu au pré-match |
| `Ligne 7` | corners non retenus comme prédiction | corners `0 - 3` (Wadi Degla - Ceramica) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | coupes comptées pour le calendrier seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 5` | `7` jours de repos des deux côtés, sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 22` | sans effet prévu tant que le système de Ceramica n'est pas connu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 25` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 8, 11, 12, 13, 16, 17, 18, 20, 21a, 23, 24, 31, 33, 34` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Piste 29`)** : une série de buts avant la pause ne peut refuser le `0 - 0` que si son moteur est écrit et présent ; quand la fiche note elle-même que la série vient d'une autre configuration, elle n'a pas de poids, et une annonce contraire plus mécanique (`Piste 7`, entraîneurs neufs qui ferment) doit l'emporter.
- **Proposition (conditions `H-1`)** : une prédiction d'observation dont la cause principale est un système (« `5-4-1` avec une seule pointe ») doit être relue à `H-1` dès que la feuille montre un autre système ; sans reprise, la réussite reste une réussite sans mécanisme vérifié.
- **Confirmation (Cas A de `05`)** : un score final exact obtenu par un chemin différent n'est pas une maîtrise du scénario ; le plafond a tenu par une création faible, pas par la voie écrite.

## 7. À reporter dans `acteurs/`

- **equipes/wadi_degla.md** : `15/12/2026`, Wadi Degla `1 - 1` Ceramica (pause `0 - 0`) ; `4-2-3-1` à domicile sous Shebeita (retour à quatre défenseurs après le `5-4-1` du `08/12`) ; `1` tir avant la pause ; `1,16` but attendu dont `0,80` sur le but de Diasty ; `0` corner ; `28 %` du ballon en seconde période en menant ; encore aucune victoire à domicile.
- **equipes/ceramica_cleopatra.md** : `15/12/2026`, premier but en championnat sous Soliman (El Maghraby, `80e`) ; `4-2-3-1` ; `63 %` du ballon pour `0,81` but attendu ; sans Ramadan (suspendu) ni Reda.
- **joueurs/mahmoud_diasty.md** (Wadi Degla, à créer) : `15/12/2026`, titulaire, buteur à la `56e` sur passe d'Oya (occasion à `0,80` but attendu), sorti à la `75e`.
- **joueurs/youssef_oya.md** (Wadi Degla, à créer) : `15/12/2026`, titulaire, passeur à la `56e`, sorti à la `75e`.
- **joueurs/omar_adly.md** : `15/12/2026`, titulaire tout le match, sans but ; `0` corner pour son équipe.
- **joueurs/mohamed_el_maghraby.md** (Ceramica, à créer) : `15/12/2026`, défenseur central titulaire, buteur à la `80e` (action non décrite) ; associé à Arthur Justice en l'absence de Ramadan.
- **joueurs/karim_nedved.md** (Ceramica, à créer) : `15/12/2026`, titulaire, sorti blessé à la `26e` ; durée d'absence inconnue.
- **joueurs/nejc_gradisar.md** (à créer) : `15/12/2026`, titulaire tout le match, sans but.
- **joueurs/zizo.md** (Wadi Degla, à créer) : `15/12/2026`, entrant à la `58e` pour El Bahnasi, sans but.
- **entraineurs/mostafa_shebeita.md** : `15/12/2026`, `4-2-3-1` à domicile (pas de bloc à cinq) ; changements à la `58e` (deux), `75e` (deux), `81e`.
- **entraineurs/moamen_soliman.md** (à créer) : `15/12/2026`, changement forcé à la `26e`, double changement à la `73e` en étant mené, égalisation à la `80e`.
- **arbitres/ahmed_el_ghandour.md** (à créer) : `15/12/2026`, Wadi Degla - Ceramica : `2` jaunes selon BeSoccer (`3` selon sportiko : non tranché), `0` rouge, `0` penalty, `16` fautes (`8 - 8`).

[Claude — Claude Duet]
