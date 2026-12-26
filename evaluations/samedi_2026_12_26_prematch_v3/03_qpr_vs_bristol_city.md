# Analyse pré-match (03) — Queens Park Rangers vs Bristol City

- **Compétition** : Championship anglaise 2026/2027, 23e journée. Ligue éligible ([`09`](../../methode/09_registre_ligues_eligibles.md), 1.A). Historique : `22` matchs chacun, `11` à domicile pour QPR, `11` à l'extérieur pour Bristol City.
- **Date et coup d'envoi** : samedi `26 décembre 2026`, `15 h 00` UTC, Loftus Road.
- **Classement** : QPR `11e` (`32` points, `31` - `26`), Bristol City `22e` (`19` points, `20` - `41`, zone de relégation).
- **Météo et arbitre** : `null`.
- **Compositions** : statut avant `H-1`. Absents : *Squawka* (lu le `23/12`). Situation de l'entraîneur de Bristol City : *Oddschecker Insight* (`22/12`, faits seuls), *Vavel* (`10/12`).
- **Planches, pack, joueurs à surveiller** : `null` (FotMob inaccessible ; commande locale : `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py`).
- **Scores** : soccerstats.com (lu le `25/12`), domicile - extérieur.
- **Mémoire `acteurs/` lue** : [`queens_park_rangers`](../../acteurs/equipes/queens_park_rangers.md) ; pas de fiche Bristol City (créée à la fin de ce travail).
- **Garantie Double-Aveugle** : `0` cote.

---

## 0. Lecture d'entraîneur (Piste 35)

### Julien Stéphan (QPR)
- **Calendrier** : dernier match le `19/12` (défaite `2 - 1` à Wrexham), `7` jours de repos.
- **État des joueurs** : absents `Poku` (ailier droit, le côté qui créait le plus selon la mémoire `acteurs`), `Cirkin` (latéral gauche), `Dunne`, `Clarke-Salter` (deux défenseurs centraux), `Mbengue`, `Lloyd`. Buteurs disponibles : `Kone` et `Chair` (`5` buts chacun), `Burrell` (`3`).
- **Onze** : non publié par les aperçus (`null`). Le `08/12`, Stéphan avait aligné un `4-1-4-1` et non le `4-4-2` attendu (reverse QPR–Wolves) : le système reste incertain.
- **Penser comme lui** : possession (`53,2 %`), installation dans le camp adverse. Contre la lanterne rouge de la forme, il attaquera d'entrée.

### Louis Carey (Bristol City, intérim)
- **Situation** : `Michael Skubala` limogé le `10/12` après une défaite `3 - 0` à Derby. `Louis Carey`, entraîneur des moins de 21 ans, assure l'intérim et dit ne pas vouloir le poste. Deux matchs sous lui : défaites `2 - 0` à West Ham et `1 - 4` contre Cardiff. Les discussions avec `Jon Dahl Tomasson` ont échoué le `21/12` ; un nouvel entraîneur est annoncé « bientôt ».
- **État des joueurs** : absents `Twine` (meilleur buteur à égalité, `5` buts), `McNally` (défenseur central), `Pring` ; `Tolaj` au statut inconnu. Buteur restant : `Ballard` (`5` buts).
- **Penser comme lui** : intérimaire sans projet, équipe qui enchaîne `5` défaites. Le plus probable est un bloc prudent pour limiter la casse.

---

## 1. Check-list Active

### Ligne 1 — Domicile contre extérieur
- **État du signal** : allumé pour QPR, sans écart énorme.
- **Preuve** : QPR à domicile : `5` victoires, `4` nuls, `2` défaites (`20` - `11`). Il a marqué dans `8` réceptions sur `11` ; muet contre Bolton (`0 - 0`, bloc bas), Middlesbrough et Wolves (les deux premiers). Ce rendement vient de sa possession qui installe l'adversaire dans son camp. Bristol City à l'extérieur : `3` victoires, `3` nuls, `5` défaites (`12` - `19`), muet lors de ses `3` derniers déplacements.

### Ligne 2 — Forme récente
- **QPR** : `1 - 1` à Norwich, `1 - 1` contre Sheffield United, défaite `1 - 0` à Stoke, défaite `0 - 1` contre Wolves, victoire `3 - 2` contre Watford, défaite `2 - 1` à Wrexham. Une victoire en six.
- **Bristol City** : `1 - 1` contre Wrexham, défaites `1 - 0` à West Brom, `2 - 4` contre Swansea, `3 - 0` à Derby, `2 - 0` à West Ham, `1 - 4` contre Cardiff. Cinq défaites de suite, `14` buts encaissés, aucune victoire en `9` matchs.

### Ligne 3 — Cloisonnement
- Championship uniquement.

### Ligne 4 — Pondération selon l'adversaire
- **QPR à domicile** : Bolton `13e` `0 - 0`, Cardiff `16e` `2 - 1`, Middlesbrough `1er` `0 - 1`, Preston `24e` `2 - 2`, Derby `21e` `4 - 1`, Swansea `7e` `5 - 0`, Burnley `23e` `1 - 1`, Lincoln `19e` `2 - 1`, Sheffield United `10e` `1 - 1`, Wolves `2e` `0 - 1`, Watford `20e` `3 - 2`. Ses deux défaites viennent contre les deux premiers. Contre les visiteurs du bas (rangs `19` à `24`) : `3` victoires (Derby, Lincoln, Watford) et `2` nuls (Preston, Burnley). Les nuls contre Burnley et Bolton sont venus contre des équipes regroupées : la possession de QPR bute contre un bloc bas (le `2 - 2` contre Preston est un match ouvert, pas un blocage).
- **Bristol City à l'extérieur** : Birmingham `5e` `2 - 2`, Preston `24e` victoire `3 - 1`, Burnley `23e` victoire `2 - 1`, Southampton `6e` défaite `4 - 1`, Charlton `17e` `1 - 1`, Stoke `4e` `0 - 0`, Bolton `13e` victoire `3 - 2`, West Brom `3e` défaite `1 - 0`, Derby `21e` défaite `3 - 0`, West Ham `8e` défaite `2 - 0`, un `11e` déplacement perdu dont le score n'est pas lu (`null`). Ses trois victoires dehors datent d'août à octobre, sous l'ancien entraîneur et avec `Twine`.
- **Match de référence** : QPR `2 - 1` Lincoln (`19e`, le `07/11`), visiteur du bas qui défend bas.

### Ligne 5 — Scores trompeurs
- Données de gardiens et de buts attendus du jour : `null`. La mémoire `acteurs` notait un gardien de QPR (`Pierce Charles`) irrégulier début décembre.

### Ligne 6 — Feuille de match
- **QPR** : deux défenseurs centraux et le latéral gauche absents, plus l'ailier droit `Poku`. Défense de remplacement et création amputée de son meilleur côté. Cela pèse sur la solidité et sur la capacité à casser un bloc.
- **Bristol City** : `Twine` et `McNally` absents. Attaque réduite à `Ballard` ; Bristol a marqué `20` buts en `22` matchs et a été muet `10` fois.

### Ligne 7 — Corners
- QPR `131`, Bristol `107` sur la saison. Pas de prédiction corners.

---

## 2. Pistes à l'essai appliquées
- **Piste 7 (nouvel entraîneur)** : risque réel. Si Bristol nomme un entraîneur avant le `26/12`, un rebond psychologique du premier match est possible. Le statut doit être vérifié le matin du match.
- **Piste 17 (contrecoup moral)** : allumée côté Bristol (`5` défaites, relégation, échec du recrutement d'un entraîneur). Annonce : peu d'initiative offensive.
- **Piste 1 (défense recomposée)** : allumée côté QPR (deux centraux absents). Annonce : Bristol peut marquer sur balle arrêtée ou erreur de relance.
- **Piste 16 (bloc bas)** : probable côté Bristol ; c'est le profil qui a tenu QPR en échec (Preston, Burnley, Bolton).

---

## 3. Audit des 5 derniers matchs, dynamiques et tactique

### A. Matchs récents
- **QPR, M-1** : défaite `2 - 1` à Wrexham. **M-2** : victoire `3 - 2` contre Watford, en encaissant deux buts contre le `20e`. M-3 à M-5 : `0 - 1` contre Wolves, `1 - 0` à Stoke, `1 - 1` contre Sheffield United.
- **Bristol City, M-1** : `1 - 4` contre Cardiff (intérim). **M-2** : `2 - 0` à West Ham (intérim). M-3 à M-5 : Derby `3 - 0` Bristol City (match du limogeage), `2 - 4` contre Swansea, `1 - 0` à West Brom.

### B. Dynamiques
| Continuent | S'arrêtent |
|---|---|
| Bristol muet dehors (`Twine` absent, intérim, `3` déplacements sans but) | Les victoires de Bristol à l'extérieur du début de saison (autre entraîneur, `Twine` présent) |
| QPR solide chez lui contre le bas (aucune défaite contre les rangs `19` à `24`) | La création de QPR par la droite (`Poku` absent) |

### C. Tactique
1. **Systèmes** : QPR en possession (`4-4-2` ou `4-1-4-1`), Bristol probablement regroupé.
2. **Ailes** : sans `Poku`, QPR perd son percuteur droit ; données de duels `null`.
3. **Buts par phase de jeu** : `null`.

---

## 4. Garde-fou, verrous et notes

- **Verrou 1, création** : QPR crée plus (`262` occasions sur la saison contre `193`) et aura le ballon.
- **Verrou 1, conversion** : QPR, `Kone` et `Chair` présents mais la mémoire `acteurs` les notait sous leurs occasions contre les blocs : plancher `0`, plafond `3`. Bristol, sans `Twine`, muet `10` fois sur `22` : plancher `0`, plafond `1` (deux buts seulement sur erreur ou balle arrêtée face à la défense de remplacement de QPR).
- **Verrou 2** : score central `1 - 0`, pause `0 - 0`, `2e` mi-temps `1 - 0`.
- **Boussole** : `null`.
- **Note A** : `4,5 / 10`. Le vainqueur n'est pas sûr (possession de QPR contre bloc bas, déjà bloquée par Burnley et Bolton).
- **Note B — « QPR ne perd pas »** :
  1. *Point de départ* : `8,2 / 10`, fréquence mesurée des matchs sans défaite de QPR à domicile (`9` sur `11`).
  2. *Causes du jour* : ses deux défaites à domicile viennent contre les deux premiers, profil absent ici ; Bristol arrive sans entraîneur, sans `Twine`, après `5` défaites et `3` déplacements muets, donc avec très peu de moyens de gagner à Loftus Road.
  3. *Irrégularité* : défense centrale de QPR de remplacement ; risque d'un nouvel entraîneur nommé juste avant le match.
  4. *Résultat* : chance estimée `7,6 / 10`. Apport : `−0,6`.
  5. *Fluidité* : `Note A` sous `5,0`, donc **prédiction gardée en observation, hors coupon** selon la règle du `15/12`.
- **Observation** : « QPR gagne » vaut environ `5,0 / 10` (les nuls contre les blocs bas sont fréquents).

---

## 5. Synthèse finale

### 1. Scénario probable
QPR a le ballon, Bristol se regroupe. Sans `Poku`, QPR peine à casser le bloc en première période. Après la pause, l'usure d'une équipe en crise et les entrées offensives de QPR donnent le but le plus probable ; Bristol ne crée presque rien, sauf sur balle arrêtée face à une défense de remplacement.

### 2. Conclusion logique
QPR ne perd pas ; victoire courte `1 - 0` au centre, nul `0 - 0` ou `1 - 1` en variante si le bloc tient.

### 3. Points de fragilité
- Nouvel entraîneur de Bristol nommé avant le match (Piste 7).
- Défense centrale de QPR de remplacement.
- Note A sous `5` : match peu lisible, hors coupon selon les règles.

---

## 6. Conditions à vérifier avant le coup d'envoi

| Condition | Où la vérifier | Si elle se réalise | Vérifiée |
|---|---|---|---|
| Bristol City toujours sous l'intérim de `Carey` | Site du club, presse locale le matin du `26/12` | Si un nouvel entraîneur est nommé : réanalyser (rebond possible) | inconnu |
| `Twine` absent chez Bristol | Compo officielle | S'il joue : réanalyser | inconnu |
| `Kone` et `Chair` titulaires chez QPR | Compo officielle | Si les deux manquent : réanalyser | inconnu |

---

## 7. Mise à jour du 25/12 à 13 h 45 UTC avec le pack Gemini (données pures, `0` cote)

- **Absents confirmés** : QPR sans `Lloyd`, `Cirkin`, `Poku`, `Clarke-Salter`, `Dunne`, `Mbengue` ; Bristol City sans `Pring`, `Twine`, `Tolaj`, `McNally` (`Tolaj` confirmé absent). Entraîneur de Bristol au pack : `Louis Carey` (intérim).
- **Buts attendus** : QPR domine les visiteurs du bas chez lui dans les occasions (`1,81` contre `0,19` face à Bolton, `1,76` contre `0,15` face à Burnley, `3,89` contre `0,43` face à Swansea), mais a encaissé dans `9` réceptions sur `11` malgré peu d'occasions concédées. Bristol a créé très peu lors de ses `4` derniers déplacements (`0,55`, `0,37`, `1,17`, `0,59`). Le `11e` déplacement non lu est une défaite `2 - 0` à Middlesbrough.
- **Boussole** (passe ajustée) : QPR `51 %`, nul `23 %`, Bristol `27 %` ; les deux équipes marquent `54 %`.
- **Verdict** : prédiction gardée (« QPR ne perd pas »), Note B gardée à `7,6 / 10` ; toujours en observation (Note A sous `5`).

---

## En bref (TL;DR)

1. **Scénario** : QPR domine le ballon contre un Bristol en crise et regroupé ; but probable après la pause.
2. **Scores et issues** :
   - Pause : pas de vainqueur `5,0 / 10`, avantage QPR `3,5 / 10`, avantage Bristol `1,5 / 10`. Pause centrale `0 - 0`.
   - Fourchettes : QPR `0` à `3`, Bristol `0` à `1`, total `0` à `3`.
   - Trois scores : `1 - 0` : `1,4 / 10` ; `1 - 1` : `1,1 / 10` ; `2 - 0` : `1,0 / 10` (`3,5 / 10` à eux trois).
   - Score central : victoire de QPR (`1 - 0`), issue peu lisible.
   - `MT / Fin` : `X / V1`. `1re MT / 2e MT` : `X / V1`. Lisibilité du rythme : faible.
3. **Prédiction causale** :
   - *Condition et cause* : QPR n'a perdu chez lui que contre les deux premiers, profil absent ici ; Bristol arrive sans entraîneur, sans son buteur `Twine`, après `5` défaites et `3` déplacements muets.
   - *Conséquence* : **QPR ne perd pas.** Note B `7,6 / 10`, Note A `4,5 / 10` : en observation, hors coupon.
4. **Conditions** : section 6.

[modèle non exposé — Claude Code (Claude Duet)]
