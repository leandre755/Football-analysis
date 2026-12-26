# Reverse-analyse — RCD Mallorca `1 - 0` Burgos CF

- **Compétition et coup d'envoi** : LaLiga Hypermotion (`18e` journée selon LaLiga et BeSoccer), dimanche `13/12/2026`, `17:30` UTC, Estadi Mallorca Son Moix (`11 978` spectateurs selon LaLiga et 365scores). Arbitre : Manuel Ángel Pérez Hernández (LaLiga, statz.ai). Entraîneurs : Luis García (Mallorca) et Sergio Francisco (Burgos), selon BeSoccer.
- **Fiche d'avant-match** : Google Doc `15_mallorca_vs_burgos`, dossier Drive « 2026-12-13 / Soir ». La prédiction de référence est la **lecture rapide figée, envoyée avant le coup d'envoi** : « Mallorca marque », Note B `5,5 / 10`. La fiche complète a été écrite vers `17:50` UTC, **après le coup d'envoi** (sans regarder le score, selon elle) : sa réanalyse à `7,3 / 10` ne compte pas comme prédiction et n'est citée ici que pour observation. L'INDEX du soir ne donne aucune reprise datée avant le coup d'envoi pour ce match (« figée ; < 6 : non-engagement aurait dû s'appliquer »). Compositions de la fiche : **probables** ; les rangs, la forme et les chiffres d'avant-match cités ci-dessous viennent de la fiche.
- **Sources du match** (lues le `20/12/2026`) : LaLiga.com (pause, but et action du but, onze de Mallorca, remplacements avec paires, cartons, possession, tirs, corners, fautes, hors-jeu, arbitre), BeSoccer (`/lineups` : onzes des deux équipes, bancs, entraîneurs, systèmes ; page d'avant-match : indisponibles), 365scores (score à la pause, buts attendus, tirs, tirs cadrés, but attendu du tir du but), statz.ai (score, systèmes, exclusion, arbitre), El Gol Digital (compte rendu : exclusion pour « faute grave », arrêts de Tenas). Date du `13/12/2026` vérifiée sur chaque page.
- **Données manquantes** : action précise ayant conduit au carton rouge de Fuentes (seulement « faute grave ») ; découpage par mi-temps des tirs et des buts attendus ; grosses occasions ; arrêts de Cantero ; buts attendus cadrés. Deux sources divergent sur les tirs (LaLiga `14 - 16`, El Gol Digital `12 - 15`) : les chiffres de LaLiga, recoupés par statz.ai et 365scores, sont retenus. 365scores n'étiquette pas les équipes : l'attribution des buts attendus (`0,88 - 1,34`) suit l'ordre de sa possession (`56 % - 44 %`, identique à LaLiga), **déduite**. Le buteur s'appelle « John Donald » chez LaLiga et 365scores, « John Chetauya » chez BeSoccer et El Gol Digital (même joueur, même minute, même passeur : **déduit**). La collecte n'est donc **pas complète** au sens de `05`. Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx mallorca_burgos_13_12.xlsx --out-md mallorca_burgos_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `1 - 0` (Mallorca devant) | Raté |
| Score final | `1 - 1` (central), variante `2 - 1` si Mallorca marque avant la pause | `1 - 0` | Raté (variante : condition réalisée, score raté) |
| `MT / Fin` | `X / X` | `V1 / V1` | Raté |
| `1re MT / 2e MT` séparées | `X / X` (`0 - 0` puis `1 - 1`) | `V1 / X` (`1 - 0` puis `0 - 0`) | Raté |
| **Prédiction principale : Mallorca marque** | Note B `5,5 / 10` (figée) | but de John Donald à la `22e` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **But** : `22'` John Donald pour Mallorca (`1 - 0`), **de la tête** depuis le centre de la surface, tir bas près du poteau gauche, sur **corner** tiré par Pablo Torre (LaLiga, passe décisive confirmée par 365scores et El Gol Digital). `0` penalty pour les deux équipes (LaLiga). 365scores donne `0,10` but attendu à ce tir : un tir de faible qualité moyenne, transformé.
- **Occasions et ballon (Mallorca à domicile - Burgos à l'extérieur, match entier)** : possession `56,4 % - 43,6 %` (LaLiga), avantage Mallorca ; tirs `14 - 16` (LaLiga, statz.ai), avantage Burgos ; tirs cadrés `4 - 4` (365scores, statz.ai) ; buts attendus `0,88 - 1,34` (365scores, attribution déduite), avantage Burgos ; corners `5 - 5` ; hors-jeu `2 - 0` ; Tenas (gardien de Mallorca) fait `4` arrêts selon El Gol Digital, soit tous les tirs cadrés de Burgos. Arrêts de Cantero : absents des sources lues (déduit : `3` tirs cadrés de Mallorca non convertis). Part de ces totaux jouée à `10` contre `11` (de la `70e` à la fin) : non isolable au dossier.
- **Discipline** : fautes `17 - 16` ; cartons jaunes `3 - 3` chez les joueurs (Mallorca : John Donald `23e`, Calatayud `80e`, Buksa `83e` ; Burgos : Brais Martínez `37e`, Forés `81e`, Sergio González `90+7e`) ; LaLiga liste en plus des avertissements à la `42e` et à la `86e` aux noms des deux entraîneurs, hors du total des joueurs (statut non tranché). **Carton rouge** : Adrián Fuentes (Mallorca) à la `70e`, à `1 - 0`, pour une « faute grave » (El Gol Digital). Ajout de la relecture : le Majorca Daily Bulletin (`13/12/2026`) décrit un ciseau de Fuentes dans une mêlée devant le but, pied haut au visage de Vilarrasa (entrant de Burgos), mais place l'exclusion à la `78e` ; minute retenue : `70e` (LaLiga, statz.ai), description sur une seule source, à confirmer. Mallorca joue donc à `10` pendant au moins `20` minutes plus le temps additionnel (au moins `7` minutes, d'après le carton de la `90+7e`).

## 2. Composition et lecture d'entraîneur

- **Mallorca (Luis García, `4-4-2` selon LaLiga, BeSoccer et statz.ai)**, onze lu chez LaLiga, recoupé par BeSoccer : Arnau Tenas (gardien, titulaire) ; Calatayud, John Donald (buteur), Valjent (capitaine), Alberto Moreno (titulaire sorti à la `90+2e`) ; Darder (titulaire sorti à la `90+6e`), Pablo Torre (titulaire sorti à la `73e`, passeur du but), Álex Sala (titulaire sorti à la `90+2e`), Josep Cerdà (titulaire sorti à la `73e`) ; Buksa, Fuentes (titulaire exclu à la `70e`). Entrants (paires LaLiga) : Liso (entrant à la `73e` pour Cerdà), Antonio Sánchez (entrant à la `73e` pour Pablo Torre), Orejuela (entrant à la `90+2e` pour Sala), David López (entrant à la `90+2e` pour Moreno), Luvumbo (entrant à la `90+6e` pour Darder). Banc sans entrer (BeSoccer) : Bergström, Cuéllar, Toni Lato, Guille Fernández, Jandro, Abdón Prats, Puigmal. La page BeSoccer mêle les minutes d'entrée et de sortie des titulaires ; les paires viennent de LaLiga.
- **Joueurs de Mallorca annoncés au pré-match** :
  - **Alberto Moreno**, présence inconnue selon la fiche (« présence d'Alberto Moreno (moteur de la création, Ligne 6) » parmi les inconnues) : **titulaire (sorti à la `90+2e`)**. La principale inconnue de la fiche s'est résolue dans le sens de plus de création.
  - **Soumahoro**, suspendu (absence nouvelle) : absent des deux listes ; suspension confirmée par l'avant-match de BeSoccer.
  - **Antonio Sánchez**, « (latéral droit, blessé) : **absence ancienne** » selon la fiche : **entrant à la `73e` pour Pablo Torre**. **Écart de lecture** : la fiche (et l'avant-match de BeSoccer, « blessure musculaire ») le donnaient absent.
  - **Donald**, blessé ancien selon la fiche (« Morlanes, Donald, Roca, Jan Salas blessés : **anciens** ») : un « John Donald » est **titulaire et buteur**. Identité avec le Donald de la fiche **déduite** (même nom, aucun autre Donald dans les feuilles) ; l'avant-match de BeSoccer ne le mettait pas parmi les indisponibles. **Écart de lecture**.
  - **Morlanes, Roca, Jan Salas**, blessés anciens : absents des deux listes.
  - **Darder** (titulaire sorti à la `90+6e`), **Pablo Torre** (titulaire sorti à la `73e`), **Fuentes** (titulaire exclu à la `70e`), **Valjent** (titulaire), **Liso** (entrant à la `73e` pour Cerdà), **Luvumbo** (entrant à la `90+6e` pour Darder).
- **Burgos (Sergio Francisco, `4-4-2` selon BeSoccer, LaLiga et statz.ai)**, onze lu chez BeSoccer (titulaires marqués) : Ander Cantero (gardien, titulaire, match complet) ; Del Cerro (titulaire sorti blessé à la `76e`), Sergio González, Brais Martínez (titulaire sorti à la `65e`), Lizancos ; Galdames (titulaire sorti à la `86e`), Vencedor, Llabrés, Dadie (titulaire sorti à la `86e`) ; Curro Sánchez (capitaine, titulaire sorti à la `76e`), Karrikaburu (titulaire sorti à la `65e`). Entrants (paires LaLiga) : Vilarrasa (entrant à la `65e` pour Brais Martínez), Forés (entrant à la `65e` pour Karrikaburu), Lencina (entrant à la `76e` pour Curro Sánchez), Marcelo Expósito (entrant à la `76e` pour Del Cerro), Fermín García (entrant à la `86e` pour Galdames), Mollejo (entrant à la `86e` pour Dadie). Banc sans entrer : Iribarne, Monedero, Iván Martínez, Mario Cantero, Gragera.
- **Joueurs de Burgos annoncés au pré-match** : **Grego Sierra**, incertain : absent des deux listes (« blessure musculaire » selon l'avant-match de BeSoccer) ; **David González**, blessé ancien : absent des deux listes ; **Cantero**, titulaire attendu : titulaire ; **Dadie**, porteur du couloir droit : titulaire (sorti à la `86e`) ; **Ribas**, entrant et buteur à Leganés selon la fiche : absent des deux listes ; **Lencina** : entrant à la `76e` pour Curro Sánchez.
- **Système** : Mallorca à quatre défenseurs, conforme ; Burgos à quatre défenseurs (`4-4-2`), l'une des deux options annoncées (« alterne `3` centraux avec pistons (Castellón) et `4` défenseurs (Leganés) »).
- **Lecture d'entraîneur** (section `0`) : sur les absences, la fiche avait juste pour Soumahoro et pour Burgos (Sierra, David González), faux pour Antonio Sánchez (entrant) et pour Donald (titulaire). Luis García a gardé ses titulaires jusqu'à la `73e` malgré l'exclusion de la `70e`, puis a fait entrer Liso et Antonio Sánchez ; le poste occupé par chacun n'est pas donné par les sources lues.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Un corner à la `22e`** : Pablo Torre tire, John Donald marque de la tête (`1 - 0`). La fiche relevait `0` but avant la pause pour Mallorca dans ses `5` derniers matchs et `0` but sur coup de pied arrêté dans les `10` matchs détaillés des deux équipes : ce but est d'un type que la fiche n'avait pas.
2. **Burgos tire plus, sans marquer** : sur le match entier, `16` tirs de Burgos contre `14`, `4` cadrés de chaque côté, `1,34` but attendu contre `0,88` (attribution déduite). Les `4` tirs cadrés de Burgos sont arrêtés par Tenas (El Gol Digital). La répartition des tirs entre les deux mi-temps est non isolable au dossier.
3. **Mallorca à `10` à partir de la `70e`** (Fuentes, « faute grave », action non décrite), toujours à `1 - 0`. Sergio Francisco avait déjà fait entrer Vilarrasa et Forés à la `65e`, puis Lencina et Expósito à la `76e`, Fermín García et Mollejo à la `86e`. Burgos ne marque pas : la part de ses tirs et de ses buts attendus produite en supériorité numérique est non isolable au dossier.

### 3.2 Ce qui a tenu

- **Le but de Mallorca** (prédiction principale, `Verrou 1` côté Mallorca : « Mallorca `1` ») : le compte exact de buts de Mallorca est juste. *Création*, sur le match entier : `14` tirs, `4` cadrés, `0,88` but attendu (attribution déduite), dans la fourchette que la fiche donnait sans Antonio Sánchez (« de `0,3` à `1,1` »), avec Moreno titulaire. *Conversion*, à part : `1` but sur `4` tirs cadrés, venu d'un tir à `0,10` but attendu face à Cantero. Le but arrive à la `22e`, sans dépendre d'un fait tardif.
- **Cantero laisse passer un tir de faible qualité** (`Ligne 5`, côté Mallorca) : la fiche écrivait que Cantero, en dessous de la qualité des tirs sur `4` de ses `5` matchs, rendait « un seul tir bien cadré suffisant ». Le but vient d'une tête basse près du poteau, à `0,10` but attendu ; sans buts attendus cadrés, savoir si l'arrêt était faisable reste **non tranché**. Le fait observé est compatible avec le trait annoncé ; un seul but ne le prouve pas.
- **Tenas au-dessus de la qualité des tirs** (`Ligne 5`, côté Burgos) : `0` but encaissé sur `4` tirs cadrés et `1,34` but attendu au total (attribution déduite), `4` arrêts. Conforme au trait relevé sur ses `3` derniers matchs (adversaires `2e`, `15e`, `19e` selon la fiche), sans que ce match isolé en fasse un mécanisme.

### 3.3 Pourquoi `1 - 0` à la pause au lieu de `0 - 0`, et pourquoi Burgos n'a pas égalisé

- **La porte `0 - 0` à la pause tombe sur un corner** (`Piste 29`, côté Mallorca) : la fiche fondait « Mallorca `0` avant la pause » sur une création de première période faible (`0,13` à `0,63` but attendu dans `4` de ses `5` derniers matchs) et sur une montée en régime « après l'heure ». Ce mécanisme décrit le jeu courant. Elle avait écrit aussi « `0` but sur coup de pied arrêté et `0` penalty pour les deux équipes dans les `10` matchs détaillés : aucun déclencheur arrêté à compter » ; mais `0` but sur corner ne dit pas pourquoi (absence de tireur, de cible aérienne, ou hasard) et ne vérifie pas si les porteurs (Torre comme tireur, un défenseur central comme cible) étaient là. Ils l'étaient : Torre titulaire, Donald titulaire alors que la fiche le croyait blessé. La fiche voyait le danger avant la pause du côté de Burgos (« fragile si Burgos presse haut comme à Leganés ») ; le but est venu d'un ballon arrêté de Mallorca.
- **Les finisseurs désignés n'ont pas marqué** (`Verrou 1`, conversion de Mallorca) : la fiche nommait Darder et Torre comme finisseurs et attendait le but après l'heure : Mallorca « marque sur un tir que Cantero ne retient pas ». Le buteur est un joueur que la fiche croyait absent, sur corner, à la `22e`. La prédiction passe, mais pas par le chemin écrit (but juste, mécanisme faux).
- **Burgos ne marque pas malgré la supériorité numérique** (`Verrou 1` côté Burgos, `Piste 1`, scénario « Burgos égalise tard avec son banc ») : la fiche annonçait `1` but de Burgos, tard, face à une défense de Mallorca sans Soumahoro. *Création*, match entier : `16` tirs, `4` cadrés, `1,34` but attendu (attribution déduite) ; à partir de la `70e`, Burgos joue à `11` contre `10`, avec quatre entrants entre la `76e` et la `86e` (postes non donnés). *Conversion*, à part : `0` but sur `4` tirs cadrés, tous arrêtés par Tenas. La création annoncée par la `Piste 1` est compatible avec les totaux, mais la partie produite après l'heure n'est pas isolable au dossier ; la conversion a échoué sur le gardien que la fiche avait elle-même noté au-dessus de la qualité des tirs. La fiche avait retenu `1` but pour Burgos en écrivant « Tenas au-dessus de la qualité des tirs », puis ne s'en était pas servie pour fixer le plancher de Burgos à `0`.
- **La variante `2 - 1`** : sa condition (« Mallorca marque avant la pause ») s'est réalisée, mais la fiche n'en avait pas nommé le mécanisme (elle le note elle-même dans « Écart avec la lecture rapide ») ; la condition de terrain citée après coup (Burgos pressant haut et exposé dans son dos) n'est pas celle qui a produit le but (un corner). Le score `2 - 1` ne s'est pas produit.
- **L'exclusion de Fuentes** : aucune annonce de la fiche ne la couvrait (aucune piste de discipline activée) ; elle a placé Mallorca en infériorité pendant au moins `27` minutes temps additionnel compris, ce qui rend plus difficile encore de lire la seconde période avec les annonces d'avant-match.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : un but de Mallorca face à Cantero ; Tenas qui retient les tirs cadrés de Burgos ; l'absence de Sierra et de Soumahoro.
- **Lisible en partie, manqué** : la présence de Donald et d'Antonio Sánchez (données d'absence fausses ou périmées dans le pack) ; un but sur corner, que la fiche avait écarté sur un simple compte nul, sans en chercher la cause.
- **Non tranché** : l'action du carton rouge, la répartition des tirs de Burgos entre la période à `11` contre `11` et la période en supériorité.

## 4. Ce que la note aurait dû dire

- **Note B `5,5 / 10` (figée) sur « Mallorca marque »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement arrive à la `22e`, sans dépendre d'un fait tardif, mais par un déclencheur (corner, buteur jugé absent) que la note ne contenait pas. La fiche elle-même jugeait ce `5,5` mal posé : sous `6,0`, la règle de non-engagement imposait « Aucune prédiction causale suffisamment lisible » ; et le chiffre ressemblait, selon elle, à une Note A reportée en Note B. Le passage de la prédiction ne règle pas cette incohérence de forme.
- **Réanalyse `7,3 / 10`** (écrite après le coup d'envoi, observation seulement) : le résultat ne la contredit pas ; ses causes écrites (Cantero, création de Mallorca faible sans Antonio Sánchez) ne sont ni confirmées ni infirmées par un match où le but vient d'un ballon arrêté.
- **Lisibilité (« Faible — bascule ouverte », aucune Note A chiffrée)** : juste. Pause, score final, chemin et scénario sont tous faux.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Mallorca | `1` but, par Darder ou Torre, après l'heure | `1` but de John Donald à la `22e`, sur corner de Torre | Juste sur le compte, faux sur le mécanisme |
| `Verrou 1`, Burgos | « Burgos `1` » (« `1` but au plus, plutôt tard, avec le banc ») | `0` but ; `4` tirs cadrés arrêtés par Tenas | Faux (le trait de Tenas, écrit par la fiche, laissait ouvert un plancher à `0`) |
| `Verrou 2` (scénario) | `0 - 0` à la pause, puis `1 - 1` | `1 - 0` à la pause, `0 - 0` en seconde période | Faux |
| `Piste 29`, côté Mallorca | `0` but de Mallorca avant la pause (création d'entame faible) | but sur corner à la `22e` | Trompeur (mécanisme de jeu courant, déclencheur sur ballon arrêté non couvert) |
| `Piste 29`, côté Burgos | Burgos encaisse avant la pause, porte `ET` remplie d'un seul côté | Burgos encaisse à la `22e` | Juste sur le fait (le refus d'un côté tenait) ; cause annoncée (pressing haut de Burgos) non vérifiable, but sur corner |
| `Piste 1`, Mallorca sans Soumahoro | Burgos obtient une ou deux occasions nettes, plutôt après l'heure, avec son banc | `16` tirs, `1,34` but attendu (attribution déduite), `0` but ; part après l'heure non isolable ; Ribas absent des deux listes, Lencina entrant à la `76e` | Rien à juger : non mesurable au dossier (tirs et buts attendus par période absents) |
| `Piste 1`, Burgos sans Sierra | même lecture, en faveur de Mallorca | Sierra absent des deux listes ; but de Mallorca sur corner | Rien à juger : non mesurable au dossier (lien entre l'absence de Sierra et le but sur corner non décrit) |
| `Piste 24` | le mécanisme du `0 - 0` existe si Moreno ne joue pas | Moreno titulaire | Rien à juger : condition jamais réalisée (Moreno titulaire) |
| `Piste 5` | sans effet (repos de `6` et `7` jours) | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 1` | Mallorca marque après l'heure à domicile quand ses deux latéraux offensifs jouent ; trait en partie présent | Moreno titulaire, Antonio Sánchez entrant à la `73e` ; but à la `22e`, rien après | Faux sur le moment du but |
| `Ligne 2` | création de Mallorca faible depuis la blessure d'Antonio Sánchez | `0,88` but attendu sur le match entier (attribution déduite), avec Moreno, Sánchez entrant à la `73e`, à `10` dès la `70e` | Compatible ; condition modifiée (Sánchez présent dans le dernier quart d'heure) |
| `Ligne 3` | Coupe du Roi cloisonnée | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | neutre ; référence Córdoba `3 - 3` surestime la création de Mallorca | `1` but, `0,88` but attendu (attribution déduite) | Juste (la référence surestimait bien) |
| `Ligne 5` | Cantero laisse passer un tir bien cadré ; Tenas au-dessus de la qualité des tirs | but sur un tir à `0,10` but attendu ; Tenas `4` arrêts, `0` but sur `1,34` but attendu | Juste sur les deux côtés (un match, sans buts attendus cadrés) |
| `Ligne 6` | Antonio Sánchez absent, Moreno inconnu, Soumahoro suspendu, Sierra incertain | Sánchez entrant à la `73e`, Moreno titulaire, Soumahoro et Sierra absents des deux listes, Donald titulaire et buteur | Partiel (juste sur Soumahoro et Sierra ; faux sur Sánchez et Donald) |
| `Ligne 7` | corners non retenus comme prédiction | corners `5 - 5` ; le but vient d'un corner | Rien à juger : sans effet prévu au pré-match |
| Section `0`, lecture d'entraîneur | onzes probables, Burgos à `3` ou `4` défenseurs | `4-4-2` des deux côtés ; Donald titulaire, Sánchez entrant | Partiel (systèmes conformes ; deux absences annoncées fausses) |
| Autres pistes | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (`Piste 29`, affinage déjà proposé à la reverse El Gouna – Abo Qir du `15/12`)** : une porte `0 - 0` fondée sur une création d'entame faible en jeu courant doit nommer les déclencheurs hors jeu courant. Ici, un compte de `0` but sur coup de pied arrêté a servi de preuve d'absence sans cause : il faut écrire qui tire les corners et qui les reprend, et vérifier qu'ils jouent.
- **Proposition (absences)** : une absence « ancienne » du pack doit être revérifiée le jour du match (Donald, Antonio Sánchez) ; ici, un buteur et un entrant étaient annoncés blessés.
- **Proposition (`Verrou 1`, plancher adverse)** : quand la fiche écrit qu'un gardien est au-dessus de la qualité des tirs sur ses derniers matchs, ce trait doit être pesé dans le plancher de l'attaque adverse, pas seulement cité.
- **Confirmation (Cause n°3, création contre conversion)** : Burgos crée davantage (`16` tirs, `1,34` but attendu) et ne marque pas, même en supériorité numérique pendant au moins `20` minutes.

## 7. À reporter dans `acteurs/`

- **equipes/rcd_mallorca.md** : `13/12/2026`, Mallorca `1 - 0` Burgos (pause `1 - 0`) ; `4-4-2` ; but sur corner (tête de John Donald, passe de Torre) ; à `10` dès la `70e` (Fuentes) ; `0` but encaissé sur `4` tirs cadrés et `1,34` but attendu concédés (attribution déduite).
- **equipes/burgos_cf.md** : `13/12/2026`, `4-4-2` à Son Moix ; `16` tirs, `4` cadrés, `0` but, dont au moins `20` minutes en supériorité numérique ; encaisse avant la pause sur corner.
- **joueurs/john_donald.md** (Mallorca, nommé « John Chetauya » chez BeSoccer ; à créer) : `13/12/2026`, titulaire, but de la tête sur corner à la `22e`, averti à la `23e` ; annoncé blessé par le pack d'avant-match ; poste exact non donné (aligné dans la ligne défensive chez LaLiga, déduit).
- **joueurs/pablo_torre.md** : `13/12/2026`, tireur du corner du but (passe décisive), sorti à la `73e`.
- **joueurs/adrian_fuentes.md** : `13/12/2026`, titulaire, exclu à la `70e` pour une « faute grave » (action non décrite).
- **joueurs/antonio_sanchez.md** : `13/12/2026`, entrant à la `73e` pour Torre alors qu'il était annoncé blessé (pack, BeSoccer).
- **joueurs/arnau_tenas.md** (gardien de Mallorca) : `13/12/2026`, `4` arrêts, `0` but encaissé sur `4` tirs cadrés (El Gol Digital, 365scores).
- **joueurs/ander_cantero.md** (gardien de Burgos) : `13/12/2026`, encaisse `1` but sur un tir à `0,10` but attendu (tête basse près du poteau, sur corner).
- **joueurs/grego_sierra.md** : `13/12/2026`, absent des deux listes (blessure musculaire selon BeSoccer).
- **entraineurs/luis_garcia.md** (Mallorca) : `13/12/2026`, `4-4-2` ; premiers changements à la `73e`, trois minutes après l'exclusion (Liso, Antonio Sánchez).
- **entraineurs/sergio_francisco.md** (Burgos) : `13/12/2026`, `4-4-2` ; deux entrants dès la `65e`, six remplacements au total (deux à la `65e`, deux à la `76e` dont un sur blessure, deux à la `86e`).
- **arbitres/manuel_angel_perez_hernandez.md** (à créer) : `13/12/2026`, Mallorca - Burgos ; `6` jaunes aux joueurs, `1` rouge (`70e`), `0` penalty, `33` fautes.

[Claude — Claude Duet]
