# Reverse-analyse — Crewe Alexandra `1 - 1` Salford City

- **Compétition et coup d'envoi** : League Two anglaise (`20e` journée selon sportsmole.co.uk), jeudi `17/12/2026`, `20:00` UTC, Mornflake Stadium (Gresty Road), Crewe. Classement avant le match selon la fiche d'avant-match : Crewe `11e`, Salford `2e`. Arbitre : non nommé par les sources lues (la fiche annonçait Stephen Parkinson, non confirmé).
- **Fiche d'avant-match** : `analyses/2026-12-17/championnats/11_crewe_alexandra_vs_salford_city.md` (compositions `null`, aucune reprise `H-1` datée avant le coup d'envoi trouvée, ni dans la fiche ni dans l'index du `17/12`). Les rangs, entraîneurs, chiffres de saison et noms de joueurs annoncés cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : sportsmole.co.uk (score à la pause et final, minutes et buteurs, cartons), ontourfootball.com (onzes et systèmes, remplacements, passe décisive du but de Salford, cartons, possession, tirs, cadrés, non cadrés, contrés, corners, fautes, hors-jeu, arrêts, buts attendus). Les deux sources concordent sur le score, les buteurs et les cartons. Les pages ESPN et Sky Sports trouvées renvoyaient au Crewe `1 - 0` Salford du `06/04/2026` : écartées.
- **Données manquantes** : action de chacun des deux buts (jeu courant ou coup de pied arrêté), arbitre, vent réel au coup d'envoi, grosses occasions, découpage par mi-temps des statistiques, bancs (seuls les entrants sont connus), postes exacts dans le match, cause des remplacements de la `31e` et de la `34e`. ontourfootball.com ne marque pas le sens des remplacements : les paires sortant-entrant ci-dessous sont **déduites** de l'ordre de la page. Postes déduits de l'ordre des onzes. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx crewe_salford_17_12.xlsx --out-md crewe_salford_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (Salford devant) | `0 - 1` | **Exact** |
| Score final | `1 - 2` (central), variantes `2 - 2` (banc de Crewe en fin de match) et `1 - 1` avec `0 - 0` à la pause (Salford stérile avant le repos) | `1 - 1` | Raté (score de la variante `1 - 1` atteint, condition non réalisée : `0 - 1` à la pause) |
| `MT / Fin` | `V2 / V2` | `V2 / X` | Raté |
| `1re MT / 2e MT` séparées | `V2 / X` (`0 - 1` puis `1 - 1`) | `V2 / V1` (`0 - 1` puis `1 - 0`) | Raté |
| **Prédiction principale : Crewe marque au moins un but** | Note B `7,4 / 10` | but de Lankester à la `90+2e` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `38'` Will Aimson pour Salford, passe décisive de Taylor Allen selon ontourfootball.com (`0 - 1`) ; `90+2'` Jack Lankester pour Crewe, entrant à la `72e` (paire déduite : pour Tabiner), sans passeur indiqué (`1 - 1`). Aucune source lue ne décrit l'action des deux buts ; aucune n'indique de penalty, sans que cela suffise à l'exclure. Aimson est un défenseur central (trio arrière selon la fiche et l'ordre de la page) servi par un autre défenseur central, Allen : un coup de pied arrêté est possible, **non tranché**.
- **Occasions et ballon (Crewe à domicile - Salford à l'extérieur, match entier, ontourfootball.com)** : buts attendus `1,94 - 0,83`, avantage Crewe ; tirs `19 - 15`, avantage Crewe (cadrés `5 - 4`, non cadrés `7 - 5`, contrés `7 - 6`) ; possession `59 % - 41 %`, avantage Crewe ; corners `8 - 4`, avantage Crewe ; arrêts `3 - 4` (Lawlor `3`, Norris `4`) ; hors-jeu `6 - 2`. Part de ces totaux après le but de la `38e` : non isolable au dossier.
- **Discipline** : fautes `10 - 12`, Salford en commet le plus ; cartons jaunes `1 - 2` (Crewe : Gibson `65e` ; Salford : Oluwo `77e`, Scarr `90+1e`) ; `0` carton rouge.

## 2. Composition et lecture d'entraîneur

- **Crewe Alexandra (Lee Bell, `4-2-3-1` selon ontourfootball.com)** : Lawlor (gardien, titulaire) ; Offord, Stephenson, Hutchinson (titulaires) ; Billington (titulaire sorti à la `87e`) ; White (titulaire) ; Tabiner (titulaire sorti à la `72e`) ; Holíček (titulaire) ; Lunt (titulaire sorti à la `31e`) ; March (titulaire sorti à la `87e`) ; McNeill (titulaire sorti à la `72e`). Entrants (paires déduites) : Gibson (entrant à la `31e` pour Lunt, averti à la `65e`), Thibaut (entrant à la `72e` pour McNeill), Lankester (entrant à la `72e` pour Tabiner, buteur à la `90+2e`), Agius (entrant à la `87e` pour Billington), Demetriou (entrant à la `87e` pour March). Par l'ordre de la page, McNeill est la pointe seule, March, Lunt et Holíček derrière lui (déduit).
- **Joueurs de Crewe annoncés au pré-match** : Lawlor, Billington, Stephenson, Hutchinson, White, Holíček (« sûrs » : titulaires, conformes) ; Offord, Lunt, McNeill (« probables » : titulaires, conformes) ; Gibson (« probable » : entrant à la `31e` pour Lunt, **écart de lecture**) ; la pointe « Thibaut ou March » (March titulaire, mais dans la ligne de trois selon l'ordre de la page ; Thibaut entrant à la `72e`) ; McNeill « ailier droit ou axial » (axial, déduit de l'ordre de la page) ; Lankester, carte d'après l'heure (entrant à la `72e`, buteur) ; Booth (ni titulaire ni entrant ; banc non lu) ; Agius (entrant à la `87e`). Tabiner, titulaire, n'était pas cité par la fiche.
- **Salford City (Peter Cklamovski, `3-4-2-1` selon ontourfootball.com)** : Norris (gardien, titulaire) ; Allen, Scarr, Aimson (titulaires ; Scarr averti à la `90+1e`, Aimson buteur à la `38e`) ; N'Mai (titulaire sorti à la `63e`) ; Graydon (titulaire sorti à la `77e`) ; Odoh (titulaire sorti à la `63e`) ; Powell, Asiimwe (titulaires) ; Bonds (titulaire sorti à la `34e`) ; Langstaff (titulaire sorti à la `77e`). Entrants (paires déduites) : Butcher (entrant à la `34e` pour Bonds), Oluwo (entrant à la `63e` pour Odoh, averti à la `77e`), Grant (entrant à la `63e` pour N'Mai), Udoh (entrant à la `77e` pour Langstaff), Molyneux (entrant à la `77e` pour Graydon). La page liste dix joueurs de champ entre Norris et Langstaff : la répartition exacte dans le `3-4-2-1` n'est pas donnée.
- **Joueurs de Salford annoncés au pré-match** : Norris, Aimson, Scarr, Allen, Langstaff (« sûrs » : titulaires, conformes) ; Sarpong-Wiredu (« sûr » : ni titulaire ni entrant ; banc non lu, **écart de lecture**) ; Asiimwe, Odoh, Powell (« probables » : titulaires, conformes) ; Cesay (« probable » : ni titulaire ni entrant ; banc non lu, **écart de lecture**) ; Bonds, « autre onze possible » (titulaire, sorti à la `34e`, cause non donnée) ; « N'Mai ou Grant » (N'Mai titulaire, Grant entrant à la `63e`) ; Udoh et Butcher, rotations offensives (entrants). Graydon, titulaire, n'était pas cité par la fiche. Système : `3-4-2-1`, l'une des deux options annoncées.
- **Lecture d'entraîneur** (section `0` de la fiche, `Pistes 25` et `35`) : la fiche annonçait des changements groupés de Bell vers la `58e`. Hors le remplacement de la `31e` (cause non donnée), Bell fait son premier changement groupé à la `72e` (Thibaut, Lankester), puis un second à la `87e` : plus tard que la fenêtre annoncée, mais l'un de ces entrants égalise. Cklamovski, annoncé « tard (`61e`) » : hors le remplacement de la `34e` (cause non donnée), premier double changement à la `63e`, conforme.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Deux remplacements avant la demi-heure de jeu passée** : Lunt sort à la `31e` côté Crewe, Bonds à la `34e` côté Salford ; la cause (blessure ou choix) n'est pas donnée.
2. **Salford ouvre le score à la `38e`** : Aimson, sur une passe d'Allen, dans la fenêtre de fin de première mi-temps où, selon la fiche, Crewe encaissait chez lui (`6` de ses `8` buts encaissés avant la pause à domicile entre la `31e` et la `45e`). `0 - 1` à la pause.
3. **Crewe a davantage le ballon et les tirs sur le match entier** (`59 %`, `19` tirs, `1,94` but attendu) sans convertir pendant plus de `50` minutes de jeu après la `38e` ; Norris fait `4` arrêts. La part de ces totaux après la pause n'est pas isolable au dossier.
4. **Crewe égalise à la `90+2e`** par Lankester, entré à la `72e`.

### 3.2 Ce qui a tenu

- **Le but de Crewe** (`Lignes 1, 2, 4`, Note B) : la fiche le fondait sur un Salford qui recule après le repos dehors et qui avait encaissé dans `5` de ses `6` déplacements chez des équipes classées `13e` ou plus bas, et sur le banc de Bell (« `Thibaut`, `March`, `Lankester` disponibles », `5` buts du banc sur `5` matchs). *Création*, sur le match entier : `19` tirs, `5` cadrés, `1,94` but attendu pour Crewe, au-dessus de sa moyenne de `1,18` par réception citée par la fiche, avec `59 %` du ballon et `8` corners. *Conversion*, à part : `1` but sur `5` tirs cadrés, à la `90+2e`, par un entrant ; Norris fait `4` arrêts. La prédiction passe par la voie annoncée (un entrant de Bell, après la `58e`), mais à la dernière minute du temps additionnel : elle a dépendu d'un fait tardif.
- **Le score et le moment du but de Salford avant la pause** (`Verrou 2`, `Ligne 1`, `Piste 29`) : `0 - 1` exact à la pause, but à la `38e`, dans la fenêtre `31'-45+'` désignée par la fiche ; le `0 - 0` à la pause refusé par la porte `ET` (Crewe ne l'avait connu qu'`1` fois en `9` réceptions selon la fiche). Le mécanisme écrit par la fiche (ballon perdu par le double pivot, centre mal négocié par Lawlor, penalty) n'est pas vérifiable : l'action du but n'est pas décrite.
- **Crewe mené revient au score** (`Piste 19/36`, volet « Crewe mené à la pause ») : la fiche annonçait qu'il était revenu au score dans ses `4` réceptions où il était mené à la pause, sans jamais les gagner. Il égalise et ne gagne pas.
- **Les deux équipes marquent, sans vainqueur net** (`Ligne 1`, croisement) : la fiche écrivait que ce terrain annonçait « des buts des deux côtés plutôt qu'un vainqueur ». C'est ce qui arrive.
- **McNeill axial** (`Piste 22`, `Ligne 6`) : la condition favorable de la fiche (McNeill axial plutôt qu'ailier droit) est réalisée (déduit de l'ordre de la page), et Crewe crée `1,94` but attendu ; la part de McNeill dans cette création n'est pas dans les sources lues.

### 3.3 Pourquoi `1 - 1` au lieu de `1 - 2`

- **Le second but de Salford n'est pas venu** (`Verrou 1` côté Salford, centre `2`) : la fiche le fondait sur un Salford qui, devant à la pause, « continue de marquer en transition après le repos (`2e` MT `5 : 3` dans cet état dehors) pendant que Crewe se découvre ». *Création* : `0,83` but attendu sur le match entier pour Salford, sous sa moyenne de `1,24` par déplacement citée par la fiche (part après la pause non isolable au dossier). *Conversion* : `1` but sur `4` tirs cadrés, avant la pause ; Lawlor fait `3` arrêts. Le centre à `2` reposait sur un état de score et un résultat de seconde période (`5 : 3`), sans mécanisme vérifié contre ce Crewe-là ; le dossier ne montre pas les transitions annoncées.
- **Crewe a converti tard une création nettement supérieure** : la fiche prévoyait un but local « après la `58e` » ; il vient à la `90+2e`, avec `1,94` but attendu et `5` tirs cadrés. Les `4` arrêts de Norris, que la fiche plaçait en « surrégime exposé », ont tenu le `0 - 1` jusqu'au temps additionnel ; la part de chance ou de qualité de ces arrêts est non mesurable au dossier (buts attendus cadrés absents).
- **La stérilité d'entame de Salford n'a pas tenu** (`Piste 13`, partie Salford) : la fiche annonçait peu de création visiteuse avant la pause (« `6` premières mi-temps de suite sans marquer »). Salford marque à la `38e`. La création de Salford avant la pause n'est pas isolable au dossier ; un but de défenseur central servi par un autre défenseur central laisse ouverte la piste d'un coup de pied arrêté (non tranché), que la fiche notait (« Salford marque `5` buts sur coups de pied arrêtés ») sans l'annoncer.
- **La variante `1 - 1` ne peut pas être créditée** : la fiche la liait à un `0 - 0` à la pause par la stérilité de Salford ; la pause est à `0 - 1`. Le `1 - 1` vient d'une conversion de Crewe tardive et d'un second but de Salford absent, pas de la cause de la variante. La variante `2 - 2` (« si le banc de Crewe frappe en `76'-90+'` ») a vu sa première moitié se réaliser (but d'un entrant à la `90+2e`), pas le score.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Salford devant à la pause, but dans la fenêtre `31'-45+'`, le `0 - 0` refusé, un Crewe qui a le ballon et qui revient au score par un entrant, l'absence de vainqueur.
- **Hasard partiel** : le moment de l'égalisation (`90+2e`), qui fait passer la prédiction à la dernière minute.
- **Non tranché** : l'action des deux buts, la cause des remplacements de la `31e` et de la `34e`, le rôle du vent.

## 4. Ce que la note aurait dû dire

- **Note B `7,4 / 10` sur « Crewe marque au moins un but »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). La création annoncée a eu lieu, au-dessus de ce que la fiche attendait, et la voie annoncée (un entrant de Bell) est celle du but. Mais l'événement passe à la `90+2e` : les deux freins écrits (Norris capable de tenir un match à un but, création faible avant la pause) se sont manifestés jusqu'au bout. L'apport affiché (`-0,4`) correspond à la mention « cas courant : notre lecture n'ajoute rien ».
- **Note A `4,0 / 10`** : juste. Le score de la pause est exact, le score final non, et le vainqueur n'était pas lisible.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Crewe | plancher `1`, centre `1`, plafond `2` | `1` but à la `90+2e` | Juste |
| `Verrou 1`, Salford | plancher `1`, centre `2`, plafond `2` ; second but en transition | `1` but à la `38e`, aucun après | Faux sur le centre (juste sur le plancher) |
| `Verrou 2` (scénario) | `0 - 1` à la pause dans la fenêtre faible de Crewe, but local après la `58e`, second but de Salford en transition | `0 - 1` à la `38e`, égalisation à la `90+2e`, pas de second but de Salford | Partiel (pause et but local justes ; second but de Salford faux) |
| Variante `2 - 2` | si le banc de Crewe frappe en `76'-90+'` et que Norris sort de sa série | but d'un entrant à la `90+2e` ; `1 - 1` final | Partiel (condition du banc réalisée, score non atteint) |
| Variante `1 - 1` | si Salford reste stérile avant le repos (`0 - 0` à la pause) | `0 - 1` à la pause | Rien à juger : condition jamais réalisée (Salford a marqué avant la pause) |
| `Ligne 1` | buts des deux côtés plutôt qu'un vainqueur ; Crewe concède en `31'-45+'` | `1 - 1`, but de Salford à la `38e` | Juste |
| `Lignes 2, 4` | Salford encaisse chez les équipes classées `13e` ou plus bas ; Crewe marque contre tout profil | Crewe marque ; Salford encaisse | Juste |
| `Ligne 5` | Norris en surrégime exposé ; Crewe en surrégime de conversion ; Lawlor neutre | Norris `4` arrêts, `1` but encaissé à la `90+2e` ; Crewe `1` but pour `1,94` but attendu ; Lawlor `3` arrêts | Juste sur l'alerte de conversion de Crewe ; « surrégime exposé » de Norris contredit jusqu'à la `90+2e` (part de chance non mesurable au dossier) |
| `Ligne 6` | effectifs complets ; inconnue de placement de McNeill ; Bonds inconnu | McNeill axial (déduit) ; Bonds titulaire, sorti à la `34e` ; Sarpong-Wiredu et Cesay ni titulaires ni entrants (banc non lu) | Rien à juger : non mesurable au dossier (banc non lu ; absence de Sarpong-Wiredu et Cesay non établie) |
| `Ligne 7` | levier corners écarté par le vent | corners `8 - 4` (Crewe - Salford) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison des compétitions | — | Rien à juger : sans effet prévu au pré-match |
| Section `0` (lecture d'entraîneur) | onzes probables, `4-2-3-1` et `5-3-2` / `3-4-2-1`, changements de Bell vers la `58e` | systèmes conformes ; Gibson, Sarpong-Wiredu, Cesay non titulaires ; Tabiner, Graydon, Bonds titulaires ; premiers changements groupés de Bell à la `72e` | Partiel (systèmes et noyaux justes, plusieurs écarts de onze, changements plus tardifs) |
| `Piste 8` | rafales à `65,9` km/h : moins de centres propres, plus d'erreurs ; Parkinson siffle beaucoup | vent réel et arbitre absents des sources lues | Rien à juger : non mesurable au dossier (vent réel et arbitre absents) |
| `Piste 11` | Salford créera surtout après la pause | `0,83` but attendu sur le match entier, découpage absent | Rien à juger : non mesurable au dossier (statistiques par mi-temps absentes) |
| `Piste 13`, Crewe | Crewe marque après la pause par ses changements groupés | égalisation à la `90+2e` par un entrant de la `72e` | Juste |
| `Piste 13`, Salford | entame stérile, peu de création avant la pause | but à la `38e` | Faux (action du but non décrite) |
| `Piste 16` | si Salford mène à la pause, Crewe obtient le ballon et les corners en seconde période | `59 %` et `8` corners pour Crewe sur le match entier ; part de la seconde période non isolable | Rien à juger : non mesurable au dossier (statistiques par mi-temps absentes) |
| `Piste 19/36` volet « Crewe mené à la pause » | revient au score, ne gagne pas ; passe à deux pointes | égalise à la `90+2e`, ne gagne pas ; Thibaut entre pour McNeill (paire déduite), pas en plus | Juste sur le retour au score ; deux pointes non vérifié |
| `Piste 19/36` volet « Salford mène à la pause » | continue de marquer en transition tout en concédant ; ferme à cinq | aucun but de Salford après la pause, but concédé à la `90+2e` | Partiel (« concède » juste, « continue de marquer » faux) |
| `Piste 19/36` volet « Crewe mène » | recule | condition jamais réalisée (Crewe jamais devant) | Rien à juger : condition jamais réalisée (Crewe jamais devant) |
| `Piste 21a` | beaucoup de fautes, cartons dans la moyenne ; cibles Lunt, Thibaut, Sarpong-Wiredu, Cesay | `22` fautes, `3` jaunes (Gibson, Oluwo, Scarr), aucune cible avertie ; arbitre non confirmé | Partiel (cartons dans la moyenne ; « beaucoup de fautes » et cibles faux) |
| `Piste 21b` | but local d'abord par McNeill, but visiteur par Cesay | buteurs Lankester et Aimson ; McNeill sorti à la `72e` sans but ; Cesay ni titulaire ni entrant (banc non lu) | Faux |
| `Piste 22` | McNeill axial relève la création de Crewe | McNeill axial (déduit), `1,94` but attendu pour Crewe | Juste sur la création d'équipe ; part de McNeill non mesurable au dossier |
| `Piste 25` | Bell change tôt et en groupe, Cklamovski tard (`61e`) | Bell : `31e` (cause non donnée), puis groupes à la `72e` et `87e` ; Cklamovski : `34e` (cause non donnée), puis groupes à la `63e` et `77e` | Partiel (Cklamovski juste ; Bell groupé mais pas tôt) |
| `Piste 29` | `0 - 0` à la pause refusé | `0 - 1` à la pause | Juste |
| `Piste 31` | risque noté, pas annoncé | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 35` | section `0` | — | Rien à juger : annonce déjà jugée (section `0`, ligne ci-dessus) |
| `Piste 36` | si `0 - 1` à la pause, le match se joue dans la moitié de Salford après la `58e` | condition réalisée ; données territoriales par période absentes | Rien à juger : non mesurable au dossier (données territoriales par période absentes) |
| `Piste 34` | observation pure | corners `8 - 4` | Rien à juger : sans effet prévu au pré-match |
| `Piste 12` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 17` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 24` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 18` | dribbles subis absents du pack (`null`) | — | Rien à juger : non mesurable au dossier (dribbles subis absents) |
| `Pistes 1, 2, 5, 6, 7, 14, 20, 23, 30, 32, 33` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (prolongation d'un résultat sans mécanisme)** : le second but de Salford reposait sur un résultat de seconde période (`5 : 3` dehors en menant à la pause) prolongé sans vérifier que le mécanisme (transitions contre une défense découverte) serait présent ; Salford crée `0,83` but attendu sur le match entier.
- **Proposition (`Piste 13`, entame stérile)** : une série de premières mi-temps sans but appuyée sur le plan de l'entraîneur doit nommer les déclencheurs hors jeu courant de l'équipe (ici, `5` buts sur coups de pied arrêtés selon la fiche) avant d'annoncer la stérilité ; à vérifier quand l'action du but d'Aimson sera connue.
- **Confirmation (Cause n°3, création contre conversion)** : Crewe crée `1,94` but attendu et `5` tirs cadrés, et ne marque qu'à la `90+2e` ; une prédiction « X marque » portée par la création reste exposée au gardien adverse jusqu'au bout.

## 7. À reporter dans `acteurs/`

- **equipes/crewe_alexandra.md** : `17/12/2026`, Crewe `1 - 1` Salford (pause `0 - 1`) ; `4-2-3-1` avec McNeill en pointe (déduit) ; sur le match entier, `59 %` du ballon, `19` tirs, `5` cadrés, `1,94` but attendu, `8` corners ; but encaissé à la `38e`, dans la fenêtre `31'-45+'` déjà relevée à domicile ; égalisation à la `90+2e` par un entrant.
- **equipes/salford_city.md** (à créer) : `17/12/2026`, `3-4-2-1` ; `0,83` but attendu sur le match entier, but d'un défenseur central (Aimson) sur passe d'un autre (Allen) à la `38e`, première mi-temps avec but après les `6` sans but relevées par la fiche ; égalisation concédée à la `90+2e`.
- **joueurs/jack_lankester.md** (Crewe, à créer) : `17/12/2026`, entrant à la `72e` (paire déduite : pour Tabiner), buteur à la `90+2e`.
- **joueurs/charlie_mcneill.md** : `17/12/2026`, titulaire en pointe (déduit de l'ordre de la page), sorti à la `72e` sans but.
- **joueurs/ian_lawlor.md** : `17/12/2026`, titulaire, `3` arrêts, `1` but encaissé pour `0,83` but attendu adverse sur le match entier.
- **joueurs/will_aimson.md** (Salford, défenseur central, à créer) : `17/12/2026`, titulaire, buteur à la `38e` sur passe d'Allen ; action non décrite.
- **joueurs/will_norris.md** (Salford, gardien, à créer) : `17/12/2026`, titulaire, `4` arrêts, `1` but encaissé à la `90+2e` pour `1,94` but attendu adverse sur le match entier.
- **joueurs/elliot_bonds.md** (Salford, à créer) : `17/12/2026`, titulaire pour la première fois depuis son rouge du `21/11` selon la fiche, sorti à la `34e` (cause non donnée).
- **joueurs/owen_lunt.md** (Crewe, à créer) : `17/12/2026`, titulaire sorti à la `31e` (cause non donnée).
- **entraineurs/lee_bell.md** : `17/12/2026`, remplacement à la `31e` (cause non donnée), premier changement groupé à la `72e` (Thibaut, Lankester), second à la `87e` ; l'entrant Lankester égalise à la `90+2e`.
- **entraineurs/peter_cklamovski.md** (à créer) : `17/12/2026`, `3-4-2-1` avec Bonds et Graydon titulaires ; remplacement à la `34e` (cause non donnée), doubles changements à la `63e` et à la `77e`.
- **arbitres/** : arbitre non nommé par les sources lues (Stephen Parkinson annoncé par la fiche, non confirmé) ; `3` jaunes, `0` rouge, fautes `10 - 12`.

[Claude — Claude Duet]
