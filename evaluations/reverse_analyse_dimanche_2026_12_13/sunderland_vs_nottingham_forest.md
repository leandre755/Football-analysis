# Reverse-analyse — Sunderland `2 - 2` Nottingham Forest

- **Compétition et coup d'envoi** : Premier League (`15e` journée selon la fiche d'avant-match), dimanche `13/12/2026`, `14:00` UTC, Stadium of Light. Arbitre : non nommé par les sources lues.
- **Fiche d'avant-match** : Google Doc « 03_sunderland_vs_nottingham » (dossier Drive « 2026-12-13 »), écrite le `13/12` vers `05:50` UTC (« moins de `3` buts », `0 - 0` / `0 - 1`), **réanalysée à `06:45`** (« Forest marque »), corrigée à `07:35` (`1 - 1` / `1 - 2`, Note B `7,0`), **reprise à `13:35` UTC** avec les compositions officielles (feuille premierleague.com reprise par onsidearena.com, lue à `13:29`). L'INDEX du jour (« Reprise du 13/12 à 13h30 ») donne la même version que la fiche reprise : « Forest marque (inchangée) », Note B `7,0 → 7,3`, pause / fin `1-1 / 1-2 → 0-1 / 1-2`. La reprise est antérieure au coup d'envoi : c'est la **prédiction de référence**. La version de `07:35` (`1 - 1` / `1 - 2`) est jugée aussi au §1 ; la toute première (« moins de `3` buts ») avait été remplacée le matin, avant le coup d'envoi. Les rangs, onzes annoncés et chiffres d'avant-match cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : soccernews.com (page match datée « Sun 13 Dec 2026 » : pause, buts, passes décisives, cartons, onzes, systèmes, remplacements, possession, tirs, tirs cadrés, arrêts, corners) ; Flashscore (compte rendu du `13/12/2026` : action de chaque but, arrêt de Sels) ; The Irish News (article du `13/12/2026` à `17:36` : sortie de Talbi sur blessure, Isidor touché).
- **Données manquantes** : buts attendus, grosses occasions, découpage des statistiques par mi-temps, côté des actions de Forest hors buts, nombre de centres de Muñoz, fautes (soccernews affiche `0 - 0`, valeur inexploitable), arbitre, bancs complets (seuls les entrants sont donnés). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx sunderland_forest_13_12.xlsx --out-md sunderland_forest_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (reprise) ; `1 - 1` (version de `07:35`) | `1 - 1` | Raté (reprise) ; **exact** (`07:35`) |
| Score final | `1 - 2` (central), variantes `0 - 1` et `1 - 1` | `2 - 2` | Raté |
| `MT / Fin` | `V2 / V2` | `X / X` | Raté |
| `1re MT / 2e MT` séparées | `V2 / X` (`0 - 1` puis `1 - 1`) | `X / X` (`1 - 1` puis `1 - 1`) | `1re MT` ratée ; `2e MT` **exacte** (`1 - 1`) |
| **Prédiction principale : Forest marque** | Note B `7,3 / 10` (était `7,0`) | `2` buts de Forest (`45+2e`, `52e`) | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant. La fiche ne donne pas de Note A ; elle classe la lisibilité du rythme « Faible — bascule ouverte ».

- **Buts** (soccernews pour minutes et passes, Flashscore pour les actions ; score recalculé à chaque but) :
  - `4'` Wilson Isidor pour Sunderland, passe de Trai Hume (`1 - 0`) : contre-attaque, Hume file sur la droite et centre, Isidor marque de près (à `3'51"` selon Flashscore). Jeu courant.
  - `45+2'` Dan Ndoye pour Forest (`1 - 1`) : Delap garde un long ballon, remet en retrait ; le ballon est dévié par Mukiele et rentre via Ndoye. Jeu courant ; Flashscore note que le dernier contact est flou, le buteur officiel peut différer.
  - `52'` Liam Delap pour Forest, passe de Ndoye (`1 - 2`) : Delap lobe la défense d'une passe, Muñoz, hors-jeu, ne suit pas, Ndoye remet le ballon de la tête ou du pied (« lifted back ») pour Delap qui conclut. Jeu courant.
  - `61'` Luke O'Nien pour Sunderland, passe de Nordi Mukiele (`2 - 2`) : longue touche de Kevin Danso, Mukiele maintient le ballon en vie, O'Nien marque de près. Origine : **touche longue** (ballon arrêté au sens large ; ni corner, ni tête, ni erreur selon Flashscore).
- **Occasions et ballon (Sunderland à domicile - Forest à l'extérieur, match entier, soccernews)** : possession `42 % - 58 %`, avantage Forest ; tirs `9 - 10` ; tirs cadrés `3 - 4` ; tirs non cadrés `4 - 3` ; arrêts `2 - 1` (Roefs `2`, Sels `1`, dont une parade sur une frappe lointaine d'Ahoka selon Flashscore) ; corners `3 - 2` ; hors-jeu `1 - 1`. Buts attendus et grosses occasions : absents des sources lues. Découpage par mi-temps : non isolable au dossier.
- **Discipline** (soccernews) : O'Nien (Sunderland, `56e`), Diomande (Forest, `71e`), Murillo (Forest, `81e`), Mukiele (Sunderland, `86e`), Sangaré (Forest, `90e`) avertis ; `0` rouge.

## 2. Composition et lecture d'entraîneur

- **Sunderland (Le Bris selon la fiche, `3-4-2-1` selon soccernews)** : Roefs (gardien, titulaire) ; Reinildo, O'Nien, Danso, Mukiele (titulaires ; O'Nien buteur à la `61e`, Mukiele passe décisive) ; Hume (titulaire, passe décisive à la `4e`) ; Rigg, Ahoka (titulaires) ; Talbi (titulaire sorti à la `40e`, blessé en centrant, probable ischio selon The Irish News) ; Nilson Angulo (titulaire sorti à la `77e`) ; Isidor (titulaire sorti à la `46e`, buteur à la `4e`, touché à l'ischio selon The Irish News, « semble-t-il »). Entrants : Fofana (entrant à la `40e` pour Talbi), Brobbey (entrant à la `46e` pour Isidor), Diarra (entrant à la `77e` pour Angulo).
- **Joueurs de Sunderland annoncés au pré-match** : onze officiel conforme en noms à celui de la fiche. Le système diffère : `4-2-3-1` annoncé (Mukiele, O'Nien, Danso, Reinildo en défense ; Ahoka–Rigg ; Hume, Angulo, Talbi ; Isidor), `3-4-2-1` selon soccernews ; postes réels non donnés. Xhaka, Le Fée, Ballard, Mundle, Meunier, Sadiki, Alderete (annoncés absents ou hors du groupe) : ni titulaires ni entrants ; banc non lu. Ellborg, J. Angulo (banc annoncé) : ni titulaires ni entrants ; banc non lu. Brobbey, Diarra, Fofana : entrants (cf. ci-dessus).
- **Nottingham Forest (Oliver Glasner, `3-4-2-1` selon soccernews)** : Sels (gardien, titulaire) ; Williams, Murillo, Diomande, Jair (« Jair Paula » chez soccernews, « Jair Cunha » dans la fiche : même joueur probable, non tranché) ; Muñoz, Schlager (titulaires) ; Yates (titulaire sorti à la `62e`) ; Gibbs-White (titulaire) ; Ndoye (titulaire sorti à la `70e`, buteur à la `45+2e`, passe décisive à la `52e`) ; Delap (titulaire sorti à la `84e`, buteur à la `52e`, impliqué dans le premier but). Entrants : Sangaré (entrant à la `62e` pour Yates), Hudson-Odoi (entrant à la `70e` pour Ndoye), Wood (entrant à la `84e` pour Delap).
- **Joueurs de Forest annoncés au pré-match** : onze et système conformes (`3-4-2-1`, Diomande dans l'axe, Muñoz et Williams en pistons). Igor Jesus (hors du groupe), McAtee, Domínguez (absents) : ni titulaires ni entrants ; banc non lu. Milenković et Kalimuendo (banc annoncé) : ni titulaires ni entrants ; banc non lu. Wood, Hudson-Odoi, Sangaré : entrants.
- **Lecture d'entraîneur** : Le Bris perd deux titulaires avant ou à la pause (Talbi à la `40e`, Isidor à la `46e`), tous deux sur blessure probable selon The Irish News : deux changements subis, pas choisis. Glasner change Yates à la `62e`, juste après le `2 - 2`, puis Ndoye à la `70e`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Sunderland ouvre à la `4e` en contre-attaque** (Hume à droite, Isidor de près). Forest a ensuite le ballon (`58 %` sur le match entier ; part avant ou après l'ouverture non isolable au dossier).
2. **Sunderland perd Talbi à la `40e`** (blessé en centrant) ; Forest égalise à la `45+2e` sur un long ballon gardé par Delap, remise déviée par Mukiele, but de Ndoye.
3. **Forest passe devant à la `52e`** : passe lobée de Delap par-dessus la défense, remise de Ndoye, Delap conclut. Sunderland vient de remplacer Isidor par Brobbey.
4. **Sunderland égalise à la `61e`** sur une longue touche de Danso, prolongée par Mukiele, O'Nien de près. Plus de but ensuite ; Forest a mené `9` minutes (`52e`–`61e`).

### 3.2 Ce qui a tenu

- **Forest marque** (`Ligne 6`, `Piste 22`, Note B) : la fiche le fondait sur un milieu de Sunderland sans récupérateur (Ahoka–Rigg, sans Xhaka, Sadiki ni Diarra au coup d'envoi), qui avait concédé `1,98` but attendu par match dans les deux matchs les plus proches (à Liverpool `3e`, à Newcastle `12e`), et sur les joueurs de Forest qui exploitent cet espace (Gibbs-White, Ndoye, Delap, Muñoz). *Création* de Forest : `10` tirs dont `4` cadrés ; buts attendus absents. *Conversion*, à part : `2` buts sur `4` tirs cadrés, tous deux nés d'un ballon joué dans le dos ou au-dessus de la défense et d'une combinaison Delap–Ndoye. La prédiction passe, mais par Delap et Ndoye sur des ballons longs, pas par l'espace entre les lignes devant la défense que la fiche décrivait (rôle d'Ahoka et Rigg dans les deux buts : non décrit).
- **Delap frais, finisseur titulaire** (`Ligne 5`, Note B `+0,1`) : Delap marque et participe au premier but. La fiche refusait d'en faire un finisseur « en série » (`2` buts sur `0,24` attendu contre City, sur deux tirs) ; ce match ne fait pas une série, mais il confirme le rôle de pivot que la fiche lui prêtait.
- **Forest a le ballon** (Synthèse, « Forest, pistons hauts, prend le ballon ») : `58 %` de possession.
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : la porte `ET` était refusée sur mécanisme (milieu de Sunderland qui ne ferme pas l'axe, défense à trois de Forest qui avait cédé avant la pause à Bournemouth et à Hull) ; `1 - 1` à la pause.
- **La seconde mi-temps `1 - 1`** (`Verrou 2`) : exacte (Forest `52e`, Sunderland `61e`), dans l'ordre inverse de celui écrit (la fiche voyait Sunderland égaliser puis Forest reprendre l'avantage après l'heure).

### 3.3 Pourquoi `1 - 1` à la pause au lieu de `0 - 1`, et `2 - 2` au lieu de `1 - 2`

- **« Sunderland `1` au plus »** (`Verrou 1`) : la fiche limitait Sunderland à un but parce qu'Isidor n'avait marqué aucun but sur `0,58` attendu dans le pack (`100` minutes), que `2` des `3` buts de Sunderland sur `5` matchs venaient de penaltys, et que Sels était en forme. Elle prévoyait en revanche des transitions pour Talbi et Hume face à une défense à trois qui concède quand ses pistons montent. *Création* de Sunderland : `9` tirs, `3` cadrés. *Conversion* : `2` buts sur `3` tirs cadrés. Le premier but est exactement le mécanisme écrit (transition, Hume, à la `4e`) ; le second vient d'une longue touche, volet que la fiche n'avait pas regardé (« aucun but sur coup de pied arrêté des deux côtés » dans le pack). Le constat « pas de finisseur en forme » reposait sur `100` minutes d'Isidor : trop court pour peser sur un plafond.
- **Le `0 - 1` à la pause** (`Piste 29`, « brèche immédiate dans l'axe de Sunderland ») : Forest marque bien avant la pause, mais à la `45+2e`, et Sunderland a ouvert à la `4e`. La version de `07:35` (`1 - 1` à la pause) était exacte ; la reprise l'a déplacée vers Forest au nom du onze officiel (milieu sans récupérateur), sans écrire ce qui empêchait la transition de Sunderland qu'elle annonçait elle-même au `Verrou 1`.
- **Le côté droit de Forest contre Talbi** (`Piste 32`) : la fiche annonçait le danger de Forest « d'abord de ce côté, centres de Muñoz pour Delap », parce que Talbi revient peu. Talbi sort à la `40e` ; aucun des deux buts de Forest ne vient d'un centre de Muñoz (long ballon puis remise déviée ; passe lobée de Delap, Muñoz hors-jeu ne participe pas). Le côté des autres actions de Forest n'est pas donné.
- **Roefs fort sur les centres** (`Ligne 5`, frein à un deuxième but de Forest) : les deux buts de Forest ne viennent pas de centres ; le frein annoncé n'a pas été testé sur ces actions. Roefs fait `2` arrêts.
- **Le scénario après l'heure** (`Piste 5`) : la fiche voyait Sunderland, fatigué par Milan, baisser après l'heure et Forest reprendre l'avantage. Forest menait déjà à la `52e` ; c'est Sunderland qui égalise à la `61e`, puis aucun but. Le découpage des tirs par période manque : la baisse de Sunderland n'est pas mesurable au dossier. Les deux sorties sur blessure (Talbi, Isidor) avant ou à la pause sont un fait physique, mais leur lien avec le match de Milan n'est pas établi par les sources.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Forest marque (faiblesse du milieu de Sunderland, Delap et Ndoye titulaires), Forest a le ballon, but de Sunderland en transition par Hume, `1 - 1` en seconde mi-temps.
- **Lisible en partie** : la menace de Sunderland sur ballons arrêtés au sens large (touche longue de Danso) ; la fiche n'avait regardé que les coups de pied arrêtés et penaltys.
- **Hasard** : la déviation de Mukiele sur le premier but de Forest ; les blessures de Talbi et d'Isidor.
- **Non tranché** : le rôle d'Ahoka et Rigg dans les buts de Forest, et la fatigue de Sunderland après l'heure.

## 4. Ce que la note aurait dû dire

- **Note B `7,3 / 10` sur « Forest marque »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe avec un but de marge, le premier à la `45+2e` sur une remise déviée, le second à la `52e` en jeu courant ; il ne dépend pas d'un fait de fin de match. Les freins nommés (conversion faible de Forest dehors, Roefs sur centres) n'ont pas joué : Forest a marqué autrement que par les centres.
- **Le passage de `7,0` à `7,3`** reposait sur la confirmation du milieu sans récupérateur par le onze officiel. Le match ne permet pas de dire si cette cause a produit les buts (rôle du milieu non décrit) : la hausse n'est ni confirmée ni démentie.
- **Lisibilité « Faible — bascule ouverte »** : juste ; quatre buts et quatre changements de score (`1 - 0`, `1 - 1`, `1 - 2`, `2 - 2`).

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Ligne 1` | défense à trois de Forest qui laisse de l'espace derrière ses pistons dehors ; aucun chiffre de Sunderland à domicile ne passe le filtre | Sunderland marque en contre à la `4e` (Hume, Isidor) ; `2` buts encaissés par Forest | Juste |
| `Ligne 2` | forme de Sunderland lue sur Liverpool et Newcastle : peu de création, près de `2` buts attendus concédés | `9` tirs, `2` buts pour Sunderland ; `2` buts encaissés | Juste sur les buts encaissés ; faux sur la faible conversion |
| `Ligne 3` | Cloison vérifiée, Ligue Europa pour la fatigue seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | deux équipes du bas ; référence Forest à Hull `1 - 1` | `2 - 2` | Juste (match équilibré) |
| `Ligne 5`, Roefs | fort sur les centres, frein à un deuxième but de Forest | `2` arrêts ; aucun but de Forest sur centre | Rien à juger : condition jamais réalisée (aucun but ni centre décrit de Muñoz) |
| `Ligne 5`, Sels | en forme face à une attaque qui convertit peu | `1` arrêt, `2` buts sur `3` tirs cadrés | Faux sur le résultat ; part du gardien non mesurable au dossier (buts attendus cadrés absents) |
| `Ligne 5`, finisseurs | aucun finisseur en série ; Delap frais | Delap buteur, Ndoye buteur, Isidor buteur | Juste sur Delap ; faux sur Isidor (constat sur `100` minutes) |
| `Ligne 6` | milieu Ahoka–Rigg sans récupérateur (signal fort) | Forest marque `2` fois ; rôle du milieu dans les buts non décrit | Rien à juger : non mesurable au dossier (action du milieu dans les buts absente) |
| `Ligne 7` | corners neutres, non retenus | corners `3 - 2` | Rien à juger : sans effet prévu au pré-match |
| `Verrou 1` | Forest `2`, Sunderland `1` au plus | `2 - 2` | Juste pour Forest ; faux pour Sunderland |
| `Verrou 2` | `0 - 1` à la pause, `1 - 1` en seconde période | `1 - 1` à la pause, `1 - 1` en seconde période | Faux sur la pause ; seconde période exacte |
| `Piste 5` | Sunderland plus bas après l'heure ; Forest plus d'occasions en seconde période | Sunderland égalise à la `61e`, aucun but ensuite ; tirs par période absents | Rien à juger : non mesurable au dossier (tirs par période absents) |
| `Piste 7` | Glasner récent, incertitude dans la note, poids nul sur le score | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 22` | Forest se crée au moins `2` vraies occasions | `2` buts de Forest, `4` tirs cadrés | Juste (création) ; mécanisme « paire Ahoka–Rigg qui perd le ballon » non vérifiable |
| `Piste 29` | porte `ET` du `0 - 0` refusée ; brèche immédiate : `0 - 1` à la pause | `1 - 1` à la pause (Sunderland `4e`, Forest `45+2e`) | Juste sur le refus du `0 - 0` ; faux sur le sens |
| `Piste 32` | danger de Forest par Muñoz contre Talbi, centres pour Delap | Talbi sort à la `40e` ; aucun but de Forest sur centre de Muñoz | Faux sur les buts ; côté des autres actions non mesurable au dossier |
| Section `C`, buts par phase | aucun but sur coup de pied arrêté des deux côtés dans le pack | égalisation de Sunderland sur longue touche (`61e`) | Faux par omission |
| Autres pistes | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (section `C`, buts par phase, troisième cas du `13/12` avec Arsenal – Bournemouth et Brighton – Everton à surveiller)** : la revue des ballons arrêtés doit inclure les touches longues et nommer le lanceur (ici Danso) ; un « aucun but sur coup de pied arrêté » sur `5` matchs ne ferme pas ce volet.
- **Confirmation (règle des chiffres)** : « Isidor `0` but sur `0,58` attendu en `100` minutes » est un échantillon trop court pour plafonner une attaque ; il a marqué à la `4e` sur le mécanisme de transition que la même fiche annonçait.
- **Proposition (`Piste 32`)** : quand le danger annoncé passe par un couloir, écrire aussi la voie de secours de l'attaque visée (ici les ballons longs vers Delap) ; les deux buts de Forest sont venus de là.

## 7. À reporter dans `acteurs/`

- **equipes/sunderland.md** : `13/12/2026`, Sunderland `2 - 2` Forest (pause `1 - 1`) ; `3-4-2-1` selon soccernews avec le milieu Ahoka–Rigg ; but en contre à la `4e` (Hume, Isidor) et égalisation sur longue touche de Danso (`61e`) ; `42 %` de possession ; premier match avec au moins deux buts en championnat depuis septembre (Flashscore) ; deux sorties sur blessure probable (Talbi `40e`, Isidor `46e`), à `64` heures environ d'un match de Ligue Europa (selon la fiche).
- **equipes/nottingham_forest.md** : `13/12/2026`, à Sunderland : `3-4-2-1`, `58 %` de possession, `10` tirs dont `4` cadrés, `2` buts nés de ballons longs ou lobés travaillés par Delap et Ndoye ; mène `9` minutes puis rejoint ; `11` points perdus en position de mener cette saison selon Flashscore.
- **joueurs/liam_delap.md** (Forest, avant-centre) : `13/12/2026`, garde le long ballon du `1 - 1`, lobe la défense et marque à la `52e`, sorti à la `84e`, deuxième match après sa suspension (selon la fiche).
- **joueurs/dan_ndoye.md** (Forest) : `13/12/2026`, but à la `45+2e` (remise de Delap déviée par Mukiele, attribution à confirmer), passe décisive à la `52e`, sorti à la `70e`.
- **joueurs/wilson_isidor.md** (Sunderland, avant-centre) : `13/12/2026`, buteur à la `4e` sur centre de Hume, sorti à la `46e`, blessure à l'ischio probable (The Irish News).
- **joueurs/chemsdine_talbi.md** (Sunderland, ailier gauche) : `13/12/2026`, sorti à la `40e`, blessé en centrant, probable ischio (The Irish News).
- **joueurs/trai_hume.md** (Sunderland) : `13/12/2026`, passe décisive en contre sur la droite à la `4e` ; poste exact dans le `3-4-2-1` non donné.
- **joueurs/luke_onien.md** (Sunderland, défenseur) : `13/12/2026`, premier but en Premier League à la `61e`, de près après une longue touche de Danso ; averti à la `56e`.
- **joueurs/kevin_danso.md** (Sunderland, défenseur) : `13/12/2026`, lanceur de la longue touche du `2 - 2`.
- **joueurs/nordi_mukiele.md** (Sunderland) : `13/12/2026`, dévie le ballon du `1 - 1` de Forest, passe décisive à la `61e`, averti à la `86e`.
- **joueurs/** gardiens : Roefs (Sunderland), `2` arrêts, deux buts encaissés sans centre de Muñoz ; Sels (Forest), `1` arrêt (frappe lointaine d'Ahoka), deux buts encaissés de près.
- **entraineurs/regis_le_bris.md** : `13/12/2026`, deux changements subis sur blessure (`40e`, `46e`), Diarra entré à la `77e`.
- **entraineurs/oliver_glasner.md** : `13/12/2026`, quatrième match selon la fiche ; `3-4-2-1` avec Diomande dans l'axe ; premier changement à la `62e` (Sangaré pour Yates), juste après le `2 - 2`.
- **arbitres/** : arbitre non nommé par les sources lues ; `5` jaunes, `0` rouge, `0` penalty relevé.

[Claude — Claude Duet]
