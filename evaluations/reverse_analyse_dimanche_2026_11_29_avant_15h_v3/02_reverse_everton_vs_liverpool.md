# Reverse-analyse (02) — Everton `1 - 1` Liverpool (`1 - 1` MT · `0 - 0` `2e` MT)

- **Fiche pré-match de référence** : [02_everton_vs_liverpool.md](../dimanche_2026_11_29_avant_15h_prematch_v3/02_everton_vs_liverpool.md) + [complément `H-1`](../dimanche_2026_11_29_avant_15h_prematch_v3/COMPLEMENT_H1_LINEUPS_5_MATCHS_RETENUS.md).
- **Date et score réel** : Dimanche `29 novembre 2026` — **`Everton 1 - 1 Liverpool`** (`1 - 1` à la pause, `0 - 0` en `2e` mi-temps).
  - *Buts* : `5e` `Dominik Szoboszlai` (`0 - 1`, frappe lointaine à `0,042` avant frappe → `0,16` cadré) ; `25e` contre-son-camp de `Jeremie Frimpong` (`1 - 1`, sur coup de pied arrêté, `0,00` attendu pour Everton).
- **Comparaison prédit vs réel** :
  - **Mi-temps** : prédit `Match nul (0 - 0)` vs réel `Match nul (1 - 1)` → **Issue MT juste (`X`), écart d'un but de chaque côté**.
  - **Score final** : prédit `Victoire Liverpool (0 - 2)` vs réel `Match nul (1 - 1)` → **Échec sur l'issue finale et le score**.
  - **Repères de rythme** : prédit `MT / Fin : X / V2` · `1re MT / 2e MT : X / V2` vs réel **`MT / Fin : X / X` · `1re MT / 2e MT : X / X`**.
  - **Prédiction causale principale** : `Victoire de Liverpool` → **Échec**.
  - **Levier secondaire (`Ligne 7`)** : `Fort volume de corners pour Liverpool` → **Validé (`9` corners à `5`, dont `4` en `1re` MT et `5` en `2e` MT)**.

---

## 1. Dissection symétrique : pourquoi ça a tenu d'un côté et divergé de l'autre

### A. Ce que l'analyse avait vu juste à `100 %`
1. **Stérilité complète d'Everton dans le jeu courant** : Everton termine à **`0,28` but attendu dans le jeu ouvert sur `90` minutes** (`0,08` en `1re` mi-temps, `0,20` en `2e` mi-temps) et **`0` but marqué par un de ses joueurs** (`Thierno Barry` à `6,3`). Son unique but est un contre-son-camp de `Jeremie Frimpong` sur coup de pied arrêté (`25e`).
2. **Mécanisme `Ligne 7` (Corners)** : bloqué à `1 - 1` face au bloc bas de `David Moyes` (`64 %` de possession), Liverpool a empilé **`9` corners** (`4` avant la pause, `5` après), confirmant que les corners d'une attaque dominante bloquée résistent bien mieux aux aléas du score que la victoire sèche.

### B. Dissection but par but et mi-temps par mi-temps des écarts (`0 - 2` prédit vs `1 - 1` réel)
1. **Pourquoi Everton marque `1` but au lieu de `0` (`1re` mi-temps `1 - 1` vs `0 - 0`)** :
   - Sur le fond, la lecture `0` but d'Everton dans le jeu était exacte (`0,08` attendu en jeu ouvert avant la pause). Le but vient d'une **variance pure d'exécution (`Cause n°7`)** : un contre-son-camp de `Jeremie Frimpong` (`6,1`) sur coup de pied arrêté à la `25e`.
   - Côté Liverpool, le `0 - 1` dès la `5e` vient d'une frappe improbable de `Szoboszlai` (`0,042` avant frappe → `0,16` cadré), confirmant qu'en jeu ouvert le match restait pourtant très fermé (`1` seule grosse occasion en `1re` MT : `Isak` à la `36e`, `0,475` attendu envoyé hors cadre).
2. **Pourquoi Liverpool reste bloqué à `1` but (`0 - 0` en `2e` mi-temps malgré `14` tirs !)** :
   - **Signal pré-match présent mais sous-pesé (`Piste 5` par ligne + `Cause n°3`)** : les `3` titulaires offensifs majeurs de Liverpool (`Isak`, `Wirtz`, `Barcola`) sortaient tous de **`86` à `90` minutes mercredi soir à Bruges** (`88` heures de repos). En seconde mi-temps, Liverpool a tiré `14` fois mais n'a créé **`0` grosse occasion et cadré `1` seul tir (`0,41` attendu dans le jeu courant !)** — exactement le même effondrement offensif en `2e` période que le Betis contre le Rayo hier (`Betis 0 - 1 Rayo`).
   - **Signal `H-1` sous-estimé (`Ligne 6` + `Piste 21b`)** : le meilleur finisseur récent de Liverpool, **`Víctor Muñoz`**, a débuté sur le banc (et n'est entré qu'à la **`74e`** minute !), remplacé au coup d'envoi par le jeune **`Rio Ngumoha` (`5,8`)**, lui-même remplacé à la `59e` par un milieu (`Trey Nyoni`), retirant encore un attaquant face au mur `Keane` (`6,6`) – `Branthwaite` (`7,0`) pendant que `Barcola` prolongeait sa panne de finition.
   - **Lecture en direct validée par le mainteneur** : à `1 - 1` dès la `25e` (avec un csc déjà tombé, un Everton inoffensif dans le jeu et un Liverpool incapable d'accélérer sans `Muñoz`), le match s'est figé sous le plafond de `2` buts (`Total moins de 3 buts` pris en direct à la `30e` minute validé sur `1 - 1` final).

---

## 2. Enseignements pour la méthode

1. **Ne pas surestimer la bascule de `2e` mi-temps quand les `3` attaquants titulaires ont joué `86–90'` `88` h plus tôt (`Piste 5` par ligne)** : même avec `Van Dijk`, `Mac Allister` et `Szoboszlai` frais derrière, la fatigue des `3` finisseurs (`Isak`, `Wirtz`, `Barcola`) + l'absence de `Muñoz` au départ et l'entrée de `Ngumoha` plafonnaient Liverpool à `1` but face au bloc bas de `Moyes`.
2. **Hiérarchie entre levier `Ligne 7` (Corners) et victoire sèche** : quand un favori fatigué devant affronte un bloc bas très discipliné à l'extérieur, **`Ligne 7` (corners du favori — ici `9` corners)** protège beaucoup mieux du `1 - 1` qu'une victoire sèche.
3. **Cause d'erreur à retenir** : cumul `Cause n°3` (fatigue ciblée des attaquants + `14` tirs pour `0` grosse occasion et `1` cadré en `2e` MT) + `Cause n°7` (csc de `Frimpong` sur CPA à la `25e`).
