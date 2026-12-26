# Reverse-analyse — Córdoba CF `1 - 4` CD Castellón

- **Compétition et coup d'envoi** : LaLiga Hypermotion (`18e` journée), dimanche `13/12/2026`, `17:30` UTC (`18:30` en Espagne), Estadio Nuevo Arcángel, Córdoba (`18 198` spectateurs selon LaLiga). Arbitre : Iosu Galech Apezteguía (LaLiga).
- **Fiche d'avant-match** : Google Doc « 14_cordoba_vs_castellon » (dossier « Soir » du `13/12`), documentation après coup d'une prédiction **figée et envoyée avant le coup d'envoi** : « moins de `3,5` buts », Note B `7,0 / 10`, `0 - 0` à la pause, `1 - 1` à la fin, variante `2 - 1` Córdoba. L'INDEX du soir confirme « Moins de 3,5 buts (figée) », `7,0`, `0-0 / 1-1`, aucune reprise. Note figée : jugée telle quelle. Les rangs, absences, entraîneurs et chiffres d'avant-match cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : laliga.com (page officielle du match, saison 2026-2027, `18e` journée : pause, buts, minutes, passes décisives, penalty et faute, cartons et minutes, remplacements, onze et banc de Córdoba, systèmes, arbitre, possession, tirs, fautes, hors-jeu, corners) ; elgoldigital.com (chronique datée du `13/12/2026` : buts, passes décisives, penalty, remplacements, possession, tirs, tirs cadrés, arrêts des gardiens, carton d'Álex Martín sur le banc) ; officialpress.es (article daté du `13/12/2026` : action du but de Nieto, de celui de Jakobsen, du penalty, blessure d'Orozco, arrêt de Matthys sur Gutiérrez). Les pages ESPN `748561` lues concernaient le match de septembre `2025` : écartées.
- **Données manquantes** : onze de Castellón non publié par LaLiga : les titulaires de Castellón ci-dessous sont **déduits** (joueurs nommés sur la page qui ne sont pas des entrants), banc de Castellón non lu ; postes des joueurs non donnés. Buts attendus, grosses occasions, découpage par mi-temps des statistiques, action des buts de Percan et de Camara, action qui précède la main du penalty : absents. **Conflits entre sources** : tirs `16 - 16` (LaLiga) contre `13 - 15` (elgoldigital) ; buteur du `1 - 0` : Percan (LaLiga, elgoldigital) contre Ghailan (officialpress) — Percan retenu, deux sources dont l'officielle ; but de Jakobsen à la `71e` (LaLiga, elgoldigital) ou à la `70e` (officialpress) — `71e` retenue ; penalty pour une main de Budesca (LaLiga, officialpress), « faute » chez elgoldigital. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx cordoba_castellon_13_12.xlsx --out-md cordoba_castellon_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `1 - 1` | Raté (issue « nul » juste) |
| Score final | `1 - 1` (central), variante `2 - 1` Córdoba | `1 - 4` | Raté |
| `MT / Fin` | `X / X` | `X / V2` | Raté |
| `1re MT / 2e MT` séparées | `X / X` (`0 - 0` puis `1 - 1`) | `X / V2` (`1 - 1` puis `0 - 3`) | Juste sur la 1re MT, raté sur la 2e |
| **Prédiction principale : moins de `3,5` buts** | Note B `7,0 / 10` | `5` buts | **ÉCHEC** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (LaLiga ; score recalculé à chaque but) : `43'` Diego Percan pour Córdoba, passe décisive de Cristian Carracedo (`1 - 0`) ; `45+2'` Juanjo Nieto pour Castellón, passe décisive d'Iñigo Córdoba, lob de l'extérieur de la surface par-dessus Iker Álvarez selon officialpress (`1 - 1`) ; `52'` Israel Suero sur **penalty**, entrant à la `24e` (`1 - 2`) ; `71'` Adam Jakobsen, passe décisive de Suero, frappe croisée selon officialpress (`1 - 3`) ; `86'` Ousmane Camara, passe décisive de Barri (`1 - 4`). Le penalty : main de Daniel Budesca dans la surface notée à la `48e`, signalée par la vidéo (LaLiga, officialpress) ; l'action qui amène la main n'est pas décrite : sa part de hasard reste **non tranchée**. Les actions des buts de Percan et de Camara ne sont pas décrites : origine **non tranchée**.
- **Occasions et ballon (Córdoba à domicile - Castellón à l'extérieur, match entier)** : possession `56,6 % - 43,4 %` (LaLiga ; elgoldigital : `56 %` pour Córdoba), avantage Córdoba ; tirs `16 - 16` selon LaLiga, `13 - 15` selon elgoldigital (conflit non tranché) ; tirs cadrés `5 - 5` (elgoldigital) ; arrêts : Matthys (Castellón) `4`, Iker Álvarez (Córdoba) `1` (elgoldigital ; cohérent avec `5` cadrés et `1` but pour Córdoba, `5` cadrés et `4` buts pour Castellón) ; corners `7 - 2`, avantage Córdoba ; hors-jeu `2 - 3`. Occasion nommée : arrêt de Matthys devant Juan Gutiérrez qui empêche le `2 - 0` (officialpress ; LaLiga note un tir arrêté de Gutiérrez à la `45e`). Part de ces totaux après le `1 - 2` de la `52e` : non isolable au dossier. Buts attendus : absents des sources lues.
- **Discipline (LaLiga)** : fautes `17 - 13` (Córdoba - Castellón) ; jaunes `6 - 1` : Córdoba : Rubén Alves (`5e`), Eder García (`19e`), Ghailan (`33e`), Carracedo (`35e`), Álex Martín (`42e`, sur le banc selon elgoldigital) et un sixième non nommé par la page ; Castellón : Iñigo Córdoba (`6e`). `0` carton rouge.

## 2. Composition et lecture d'entraîneur

- **Córdoba (Iván Ania, `4-2-3-1` selon LaLiga)** : Iker Álvarez (gardien, titulaire), Budesca, Rubén Alves, Ghailan, Ismael Ruiz, Percan (titulaires, sans remplacement noté) ; Juan Gutiérrez (titulaire sorti à la `45e`), Eder García (titulaire sorti à la `75e`), Albarrán (titulaire sorti à la `75e`), Diego Bri (titulaire sorti à la `82e`), Carracedo (titulaire sorti à la `86e`). Entrants : Nélson Monte (entrant à la `45e` pour Gutiérrez), Youssouf Diarra (entrant à la `75e` pour Eder García), Enol Rodríguez (entrant à la `75e` pour Albarrán), Kevin Medina (entrant à la `82e` pour Diego Bri), Víctor Sánchez (entrant à la `86e` pour Carracedo).
- **Joueurs de Córdoba annoncés au pré-match** : Iker Álvarez, Budesca, Gutiérrez, Rubén Alves, Ismael Ruiz, Ghailan, Eder García, Diego Bri, Percan : titulaires, conformes. Tasende, latéral gauche du onze probable : absent des deux listes (selon le banc publié par LaLiga) ; Albarrán, non cité dans le onze probable, titulaire. **Carracedo, donné « indisponible » au `07/12` et absent des feuilles depuis le `14/11` selon la fiche : titulaire sorti à la `86e`, passeur décisif du `1 - 0`** : écart de lecture : la fiche écrivait « **Inconnu** : l'ailier droit ». **Youssouf Diarra, « indisponible » au `07/12` : entrant à la `75e` pour Eder García.** Álex Martín, « indisponible » : banc sans entrer (averti sur le banc à la `42e`). Fomeyem, Jacobo Martí, Adilson : absents des deux listes (selon LaLiga). Guilherme Fernandes et El Jebari, cités par la fiche : banc sans entrer. Victor Sánchez, cité comme buteur à Celta Fortuna : entrant à la `86e`.
- **Castellón (Pablo Hernández selon elgoldigital ; `4-4-2` selon LaLiga, la fiche attendait une défense à trois)**, titulaires **déduits** : Matthys (gardien), Mellot, Alberto Jiménez, Álvaro Martín, Barri, Camara (titulaires, sans remplacement noté, déduit) ; Orozco (titulaire sorti à la `24e`, blessé selon officialpress), Nieto (titulaire sorti à la `45e`, buteur), Jakobsen (titulaire sorti à la `73e`, buteur), Sienra (titulaire sorti à la `89e`), Iñigo Córdoba (titulaire sorti à la `89e`, passeur). Entrants : Israel Suero (entrant à la `24e` pour Orozco, buteur sur penalty et passeur), Pablo Santiago (entrant à la `45e` pour Nieto), Lucas Alcázar (entrant à la `73e` pour Jakobsen), Ilias Kostis (entrant à la `89e` pour Sienra), Raúl Sánchez (entrant à la `89e` pour Iñigo Córdoba).
- **Joueurs de Castellón annoncés au pré-match** : Matthys, Mellot, Alberto Jiménez, Sienra, Barri, Iñigo Córdoba, Jakobsen, Ousmane Nana Camara : titulaires (déduit), conformes. « Álvaro Martín ou Orozco » : les deux titulaires (déduit). « Pablo Santiago ou Juanjo Nieto » : Nieto titulaire (déduit), Santiago entrant à la `45e`. Rodrigo Rêgo, Fran Castillo, Brignani : ni titulaires ni entrants ; banc non lu. Le système (`4-4-2` selon LaLiga) ne confirme pas la défense à trois sur laquelle reposait la Note B ; les postes réels ne sont pas donnés par la source, donc l'écart exact (défense à quatre ou étiquette d'affichage) est **non tranché**.
- **Lecture d'entraîneur** (`Piste 35`) : Hernández perd Orozco à la `24e` et l'entrant Suero décide le match (penalty, passe décisive). Ania change Gutiérrez à la pause à `1 - 1` (motif non donné : non tranché), puis fait entrer trois attaquants ou milieux entre la `75e` et la `86e`, mené.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Córdoba a plus le ballon** : `56,6 %` de possession et `7` corners contre `2` sur le match entier ; la fiche attendait l'inverse (Castellón avec le ballon). La part de cette possession après le `1 - 2` est non isolable au dossier.
2. **Castellón perd Orozco à la `24e`** ; Suero entre.
3. **Deux buts dans les arrêts de jeu de la première période** : Percan ouvre à la `43e` sur une passe de Carracedo ; Nieto égalise à la `45+2e` par un lob de l'extérieur de la surface. Entre-temps, Matthys arrête Gutiérrez.
4. **La main de Budesca (`48e`) bascule le match** : penalty après vidéo, Suero marque à la `52e` (`1 - 2`).
5. **Castellón, devant, marque encore deux fois** : Jakobsen à la `71e` sur une passe de Suero, Camara à la `86e` sur une passe de Barri. Córdoba, mené à partir de la `52e`, fait entrer Diarra, Enol, Medina et Víctor Sánchez et ne marque plus ; Matthys finit avec `4` arrêts.

### 3.2 Ce qui a tenu

- **Le but de Córdoba** (`Verrou 1` côté Córdoba : « `1` but, pas `0`, pas `2` ») : *création* : `13` à `16` tirs selon la source, `5` cadrés, `7` corners sur le match entier, avec ses ailiers titulaires (Carracedo, Diego Bri, Eder García). *Conversion*, à part : `1` but sur `5` tirs cadrés, Matthys en arrête `4`. Le nombre est exact ; la fiche l'appuyait sur le pressing d'Ania et des ailiers « moins Carracedo », alors que Carracedo a joué et donné la passe du but.
- **Le surplus de finition de Córdoba non reporté** (`Piste 21b`) : `1` but sur `5` cadrés, loin du `14` buts pour `8,18` attendus de ses `5` matchs précédents selon la fiche (adversaires classés `19e`, `22e`, `6e`, `12e` et `20e`). Le comment annoncé (une défense qui concède peu) est confirmé par les arrêts de Matthys, pas par un adversaire qui aurait privé Córdoba d'occasions.
- **Matthys au-dessus de la ligne** (`Ligne 5`, « neutre à léger ») : `4` arrêts sur `5` tirs cadrés de Córdoba. Le trait lu dans le pack (`+0,95` sur `5` matchs) s'est prolongé ; il ne suffisait pas à protéger le total, puisque les buts sont venus de l'autre surface.
- **Pas de fatigue de Castellón** (`Piste 5`) : `3` buts de Castellón en seconde période, après `7` jours de repos selon la fiche ; la variante fondée sur « Castellón fatigué » était déjà jugée non confirmée par la fiche elle-même.
- **Le refus du `0 - 0` comme profil d'entame** (`Piste 29`) : la fiche signalait la porte `ET` non remplie côté Córdoba ; la pause se termine sur `1 - 1`. Le `0 - 0` figé reste faux.

### 3.3 Pourquoi `5` buts au lieu de `3` au plus, et pourquoi `1 - 4` au lieu de `1 - 1`

- **La seule cause positive de la Note B ne s'est pas vérifiée au match** : la fiche donnait `+0,3` à la défense à trois de Castellón (Mellot, Jiménez, Sienra) avec Barri devant elle et à « un plan de possession qui prive l'adversaire du ballon ». Au match : `4-4-2` selon LaLiga (postes exacts non tranchés), `43,4 %` du ballon pour Castellón, `5` tirs cadrés et `13` à `16` tirs concédés à Córdoba. Les compositions officielles n'avaient pas été consultées ; la note reposait donc sur une configuration non contrôlée. Ce qui a protégé le but de Castellón, c'est Matthys (`4` arrêts), pas le plan.
- **La conversion de Castellón a fait sauter le plafond** : *création* de Castellón, sur le match entier : `15` ou `16` tirs selon la source, `5` cadrés, `2` corners, sans le ballon. *Conversion*, à part : `4` buts sur `5` tirs cadrés, dont un penalty, un lob de l'extérieur de la surface (Nieto) et deux buts d'un entrant ou servis par lui (Suero). La fiche limitait Castellón à `1` but, `2` « si la relance de Córdoba est prise par le pressing » ; aucune source ne décrit une relance perdue, et les buts décrits viennent d'un geste rare (lob), d'une main dans la surface et d'une frappe croisée après une passe. La fiche notait pourtant le risque de l'autre côté : Córdoba concède `1,5` à `2,1` buts attendus contre le bas et le milieu de tableau. Contre le `2e`, ce risque n'avait aucune raison de baisser.
- **Le volet « score » de la `Piste 19` a manqué la situation qui s'est produite** : la fiche écrivait « si Córdoba mène, il peut se découvrir ; si Castellón mène, il gère », d'où « un seul but d'écart au plus ». Castellón mène dès la `52e` et marque encore deux fois au lieu de gérer ; Córdoba, mené, fait entrer des joueurs offensifs. Un lien entre la poussée de Córdoba et les buts de Castellón de la `71e` et de la `86e` est possible (déduit), non établi : les actions ne sont pas décrites et la possession par période est non isolable au dossier.
- **Des absents qui ne l'étaient plus** (`Ligne 6`) : Carracedo (titulaire, passeur) et Youssouf Diarra (entrant) étaient « indisponibles » au `07/12` ; Álex Martín était sur le banc. Ce n'est pas ce qui a coûté le total (Córdoba n'a marqué qu'une fois), mais cela montre que la lecture des onzes du `07/12` n'était plus valable le `13/12`.
- **La part de hasard** : le lob de Nieto à la `45+2e` et la main de Budesca à la `48e` sont deux faits rares qui retournent le match entre la `45+2e` et la `52e` ; le hasard du penalty reste non tranché (action non décrite). Le `1 - 4` ne se lit pas sans eux ; le dépassement de `3,5` buts en dépend aussi en partie.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le but de Córdoba, Matthys au-dessus de la ligne, l'absence de fatigue de Castellón ; le risque d'une défense de Córdoba qui concède (noté par la fiche, non pesé).
- **Lisible si les onzes avaient été lus** : le système de Castellón (`4-4-2` selon LaLiga) et le retour de Carracedo.
- **Hasard en partie** : le lob de Nieto, la blessure d'Orozco qui fait entrer Suero.
- **Non tranché** : l'action qui amène la main de Budesca, celles des buts de Percan et de Camara.

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « moins de `3,5` buts » (figée)** : échec. Un échec reste compatible avec une chance estimée à `70 %` (un seul match ne calibre pas une note, `05` §1.5). Mais la seule cause positive (`+0,3`) portait sur une configuration de Castellón que personne n'avait vérifiée (compositions officielles non consultées) et qui ne s'est pas vue au match (`43,4 %` du ballon, `4-4-2` selon LaLiga). Sans cette cause, la note tombait sous le point de départ (`7,0 - 0,1 - 0,2 = 6,7`), et l'irrégularité « compositions non consultées » aurait dû peser plus que `-0,2` pour une prédiction de total qui dépendait d'une défense précise.
- **Note A** : absente de la fiche ; « Lisibilité du rythme : Faible — bascule ouverte ». Le rythme réel (deux buts en fin de première période, trois de Castellón en seconde) confirme cette faible lisibilité, et la bascule a été plus forte que le plafond ne le permettait.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` côté Córdoba | `1` but | `1` but (Percan, `43e`) | Juste |
| `Verrou 1` côté Castellón | `1` but, `2` si la relance de Córdoba est prise | `4` buts (penalty, lob, deux buts après passe) | Faux |
| `Verrou 1` plafond | `3` buts au plus | `5` buts | Faux |
| `Verrou 2` (scénario) | `0 - 0` à la pause, `1 - 1` en seconde période | `1 - 1` à la pause, `0 - 3` en seconde période | Faux |
| `Ligne 1` | plan et défense de Castellón présents ; Córdoba crée chez lui | Córdoba crée (`5` tirs cadrés) ; Castellón sans le ballon, `4-4-2` selon LaLiga | Juste côté Córdoba, faux côté Castellón |
| `Ligne 2` | Castellón en série de matchs fermés avec sa configuration ; matchs ouverts de Córdoba contre le bas | match ouvert (`5` buts) contre le `2e` | Faux |
| `Ligne 3` | Copa pour la fatigue seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | l'écart de classement pèse vers un Castellón qui contrôle, pas vers un match large | Castellón gagne largement sans le ballon | Faux sur le contrôle, juste sur la supériorité de Castellón |
| `Ligne 5` | Matthys léger surplus ; Álvarez proche de la ligne hors Ceuta | Matthys `4` arrêts ; Álvarez `1` arrêt, `4` buts encaissés | Juste pour Matthys ; Álvarez sans effet prévu |
| `Ligne 6` | configuration habituelle, Carracedo absent, absences anciennes | Carracedo titulaire et passeur, Diarra entrant, Álex Martín au banc, Tasende absent des deux listes | Faux |
| `Ligne 7` | corners non retenus | corners `7 - 2` (Córdoba - Castellón) | Rien à juger : sans effet prévu au pré-match |
| `Piste 35` | Castellón avec le ballon et un pressing haut ; Córdoba presse et cherche les transitions | Córdoba `56,6 %` du ballon ; pressing non mesuré | Faux sur le ballon ; pressing non mesurable au dossier |
| `Piste 5` | pas de fatigue de Castellón ; au plus une gestion de fin de match s'il mène | `3` buts de Castellón en seconde période ; pas de gestion, buts à la `71e` et à la `86e` | Juste sur la fatigue ; faux sur la gestion |
| `Piste 29` | porte `ET` non remplie ; pause serrée (`0 - 0` ou `1 - 0`) | `1 - 1` à la pause | Juste sur le refus du `0 - 0`, faux sur la fourchette |
| `Piste 32` | but de Castellón plutôt par son côté gauche, face au remplaçant de Carracedo et à Budesca | Iñigo Córdoba passeur du `1 - 1` ; Carracedo titulaire ; main de Budesca sur le penalty | Rien à juger : non mesurable au dossier (côté des actions absent ; prémisse « remplaçant de Carracedo » fausse) |
| `Piste 19` volet « Córdoba mène » | il peut se découvrir | Córdoba mène de la `43e` à la `45+2e`, égalisation concédée sur un lob | Juste sur le fait, mécanisme non mesurable au dossier |
| `Piste 19` volet « Castellón mène » | il gère, un seul but d'écart au plus | Castellón mène dès la `52e` et marque encore deux fois | Faux |
| `Piste 19` volet « Córdoba mené » | a marqué après avoir été mené (Albacete, Cádiz) | `0` but de Córdoba de la `52e` à la fin, Matthys `4` arrêts sur le match | Faux |
| `Piste 21b` | surplus de finition de Córdoba non reporté | `1` but sur `5` tirs cadrés | Juste |
| `Piste 14` | presse hors sujet, sans effet chiffré | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 24, 36, 8` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| Boussole | `3` buts ou plus à `48 %`, `1 - 1` à `12 %` ; repère critiqué (« plutôt prudente sur le total ») | `5` buts | Rien à juger : sans effet prévu au pré-match (repère sans poids causal) |
| Autres pistes | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (Note B sur un total de buts)** : quand la seule cause positive d'une note de total est une configuration défensive précise (système, joueurs, plan de possession), la note ne peut pas dépasser le point de départ tant que la feuille officielle n'a pas confirmé cette configuration ; « compositions non consultées » doit alors retirer la cause, pas seulement `0,2`.
- **Proposition (`Piste 19`, volets)** : chaque volet se vérifie contre l'adversaire précis. « Castellón mène, il gère » était posé sans moteur ; un `2e` qui mène face à un adversaire qui pousse peut marquer en transition. Le volet doit écrire comment l'équipe qui mène gère (bloc, possession) et si ce comment est présent.
- **Confirmation (Cause n°3, création contre conversion)** : Córdoba crée autant que Castellón (`5` tirs cadrés chacun) et marque trois fois moins ; la conversion (gardien, penalty, geste rare) fait l'écart, ce qui confirme qu'un total de buts ne se lit pas seulement par la création concédée.
- **Absences datées** : trois joueurs « indisponibles » au `07/12` (Carracedo, Youssouf Diarra, Álex Martín) étaient sur la feuille du `13/12` ; une liste d'absences vieille de six jours se revérifie avant d'écrire que l'ailier droit est inconnu.

## 7. À reporter dans `acteurs/`

- **equipes/cordoba_cf.md** : `13/12/2026`, `1 - 4` contre Castellón (pause `1 - 1`) ; `4-2-3-1` (LaLiga) ; `56,6 %` du ballon, `5` tirs cadrés, `7` corners ; `6` jaunes dont un sur le banc ; mené dès la `52e`, `0` but ensuite.
- **equipes/cd_castellon.md** : `13/12/2026`, victoire `1 - 4` à Córdoba avec `43,4 %` du ballon ; `4-4-2` selon LaLiga (défense à trois attendue par la fiche) ; `4` buts sur `5` tirs cadrés ; `1` but encaissé.
- **joueurs/cristian_carracedo.md** (Córdoba, ailier droit) : `13/12/2026`, de retour titulaire alors qu'indisponible au `07/12` ; passe décisive pour Percan ; averti à la `35e` ; sorti à la `86e`.
- **joueurs/diego_percan.md** : `13/12/2026`, titulaire, buteur à la `43e` (Ghailan selon officialpress, conflit noté).
- **joueurs/daniel_budesca.md** (Córdoba, défenseur) : `13/12/2026`, main dans la surface (`48e`), penalty après vidéo.
- **joueurs/juan_gutierrez.md** (Córdoba) : `13/12/2026`, tir arrêté par Matthys à la `45e`, remplacé à la pause.
- **joueurs/israel_suero.md** (Castellón) : `13/12/2026`, entrant à la `24e` pour Orozco (blessé), tireur du penalty de la `52e` (marqué), passe décisive pour Jakobsen.
- **joueurs/juanjo_nieto.md** (Castellón) : `13/12/2026`, titulaire (déduit), buteur à la `45+2e` d'un lob de l'extérieur de la surface, sorti à la pause.
- **joueurs/adam_jakobsen.md** : `13/12/2026`, titulaire (déduit), buteur à la `71e` d'une frappe croisée, sorti à la `73e`.
- **joueurs/ousmane_camara.md** : `13/12/2026`, titulaire (déduit), buteur à la `86e` (passe de Barri).
- **joueurs/matias_orozco.md** : `13/12/2026`, sorti blessé à la `24e`.
- **joueurs/** gardiens : Matthys (Castellón) `4` arrêts, `1` but encaissé ; Iker Álvarez (Córdoba) `1` arrêt, `4` buts encaissés dont `1` penalty et `1` lob de loin.
- **entraineurs/pablo_hernandez.md** (Castellón) : `13/12/2026`, `4-4-2` selon LaLiga ; Orozco remplacé tôt par Suero, décisif ; Santiago pour Nieto à la pause.
- **entraineurs/ivan_ania.md** : `13/12/2026`, `4-2-3-1` ; Gutiérrez remplacé à la pause à `1 - 1` ; trois entrants entre la `75e` et la `86e`, mené, sans but.
- **arbitres/iosu_galech_apezteguia.md** : `13/12/2026`, `7` jaunes (`6 - 1`), `0` rouge, `1` penalty pour main après vidéo.

[Claude — Claude Duet]
