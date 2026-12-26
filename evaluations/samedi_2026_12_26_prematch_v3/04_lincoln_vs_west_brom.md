# Analyse pré-match (04) — Lincoln City vs West Bromwich Albion

- **Compétition** : Championship anglaise 2026/2027, 23e journée. Ligue éligible ([`09`](../../methode/09_registre_ligues_eligibles.md), 1.A). Historique : `22` matchs chacun, `11` à domicile pour Lincoln, `11` à l'extérieur pour West Brom.
- **Date et coup d'envoi** : samedi `26 décembre 2026`, `15 h 00` UTC, Sincil Bank (LNER Stadium).
- **Classement** : Lincoln `19e` (`21` points, `22` - `37`), West Brom `3e` (`42` points, `34` - `20`).
- **Météo et arbitre** : `null`.
- **Compositions** : statut avant `H-1`. Onzes probables et absents : *The Stats Zone* (lu le `24/12`), *Squawka* (lu le `23/12`).
- **Planches, pack, joueurs à surveiller** : `null` (FotMob inaccessible ; commande locale : `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py`).
- **Scores** : soccerstats.com (lu le `25/12`), domicile - extérieur.
- **Mémoire `acteurs/` lue** : [`west_bromwich_albion`](../../acteurs/equipes/west_bromwich_albion.md) ; reverse du `08/12` [West Brom `1 - 1` Cardiff](../../evaluations/reverse_analyse_mardi_2026_12_08_championnats/05_reverse_west_brom_vs_cardiff.md). Pas de fiche Lincoln (créée à la fin de ce travail).
- **Garantie Double-Aveugle** : `0` cote.

---

## 0. Lecture d'entraîneur (Piste 35)

### Alan Sheehan (Lincoln)
- **Calendrier** : dernier match le `19/12` (`1 - 1` à Derby, égalisation adverse dans le temps additionnel), `7` jours de repos.
- **État des joueurs** : absents `McGrandles`, `Thorn`, `Collins`, `Darikwa`, `Elerewe` ; `Wheatley` malade selon *Squawka*.
- **Onze probable (3-4-3)** : Wickens ; Hamer, Bradley, Coubis ; Oyegoke, Varfolomeev, Bayliss, Reach ; Hackett (`7` buts), Draper, House.
- **Penser comme lui** : peu de ballon (`38,3 %` sur la saison), bloc bas à cinq quand il défend, ballons longs vers `Hackett`. C'est ce plan qui a tenu Wolves (`0 - 0`) et battu Stoke (`2 - 0`) chez lui fin novembre et début décembre.

### James Morrison (West Brom)
- **Calendrier** : dernier match le `18/12` (`2 - 0` contre Sheffield United), `8` jours de repos.
- **État des joueurs** : absents `Collyer`, `Townsend`, `Galves`, `Diakité`, `Pereira` ; `Isaac Price` (`7` buts) blessé au genou depuis le `21/11`, statut flou (« incertain » mais « blessé »).
- **Onze probable (4-4-2)** : O'Leary ; Campbell, Mepham, Phillips, Styles ; Whitwell, Nzingoula, Molumby, Bany ; Morgan (`7` buts), Myhre (`4`). `Heggebø` (`6` buts) en alternative.
- **Penser comme lui** : possession (`56,7 %`) et pressing ; sa création monte après la pause, quand ses remplaçants entrent vers la `63e` (mémoire `acteurs`).

---

## 1. Check-list Active

### Ligne 1 — Domicile contre extérieur
- **État du signal** : allumé pour West Brom.
- **Preuve** : Lincoln à domicile : `2` victoires, `4` nuls, `5` défaites (`12` - `19`). West Brom à l'extérieur : `6` victoires, `2` nuls, `3` défaites (`17` - `12`). Le rendement de West Brom dehors vient de son pressing et de sa défense (`20` buts encaissés en `22` matchs, la deuxième meilleure du championnat).

### Ligne 2 — Forme récente
- **Lincoln** : défaite `4 - 0` à Charlton, `0 - 0` contre Wolves, défaite `3 - 2` à Cardiff, victoire `2 - 0` contre Stoke, `2 - 2` contre Norwich, `1 - 1` à Derby. Une victoire sur les dix derniers matchs (*The Stats Zone*).
- **West Brom** : victoire `3 - 1` à Bolton, victoire `1 - 0` contre Bristol City, victoire `2 - 0` à Portsmouth, `1 - 1` contre Cardiff, défaite `1 - 0` à Stoke, victoire `2 - 0` contre Sheffield United.

### Ligne 3 — Cloisonnement
- Championship uniquement.

### Ligne 4 — Pondération selon l'adversaire
- **West Brom à l'extérieur** : Norwich `9e` victoire `2 - 1`, Derby `21e` victoire `1 - 0`, Middlesbrough `1er` défaite `3 - 1`, Wolves `2e` défaite `1 - 0`, Wrexham `12e` victoire `2 - 1`, Preston `24e` nul `1 - 1`, West Ham `8e` victoire `3 - 1`, Bolton `13e` victoire `3 - 1`, Portsmouth `14e` victoire `2 - 0`, Stoke `4e` défaite `1 - 0`, plus un nul dont le score n'est pas lu (`null`). Ses trois défaites dehors viennent toutes contre le top `4`. Contre les autres, `6` victoires et `2` nuls. Pourquoi : contre les équipes du haut, son pressing est contourné ; contre les autres, il impose son rythme et sa défense tient.
- **Lincoln à domicile** : Portsmouth `14e` défaite `1 - 3`, Blackburn `15e` `0 - 0`, Southampton `6e` `1 - 1`, Swansea `7e` défaite `1 - 2`, West Ham `8e` défaite `0 - 6`, Burnley `23e` victoire `4 - 1`, Birmingham `5e` défaite `1 - 3`, Wolves `2e` `0 - 0`, Stoke `4e` victoire `2 - 0`, Norwich `9e` `2 - 2`, plus un match non lu (`null`). Résultats hors norme : West Ham `0 - 6` (écart de `6`) et Burnley `4 - 1` (écart de `3`) ; le `0 - 6` vient contre une équipe du haut qui joue, profil proche de West Brom : il est gardé comme repère de plafond mais pas comme cas central.
- **Match de référence** : Lincoln `0 - 0` Wolves (`2e`, le `28/11`), adversaire du haut qui a la possession, comme West Brom. Le bloc bas de Lincoln a tenu ce jour-là.

### Ligne 5 — Scores trompeurs
- Données `null`. Mémoire `acteurs` : `Morgan` sous ses occasions (`2` buts pour `3,19` attendus début décembre), `Heggebø` et `Myhre` au-dessus.

### Ligne 6 — Feuille de match
- **West Brom** : sans `Price` depuis le `21/11`, il a pris `13` points sur `18` (victoires contre Bolton, Bristol City, Portsmouth, Sheffield United ; nul contre Cardiff ; défaite à Stoke). Son plan tient sans lui, mais il convertit moins (reverse du `08/12` : `18` tirs et `4` grosses occasions pour `1` but contre Cardiff). `Diakité` et `Collyer` absents au milieu.
- **Lincoln** : `Hackett` présent ; cinq absents dont `Darikwa` et `McGrandles`.

### Ligne 7 — Corners
- West Brom `139`, Lincoln `87`. Pas de prédiction corners.

---

## 2. Pistes à l'essai appliquées
- **Piste 16 (bloc bas)** : allumée côté Lincoln. Annonce : peu d'espaces, une première période fermée.
- **Piste 21b / 12 (finition)** : allumée côté West Brom sans `Price` : il crée sans toujours convertir. C'est le frein principal à sa victoire, pas à son « ne perd pas ».
- **Piste 5** : sans effet (`7` et `8` jours de repos).

---

## 3. Audit des 5 derniers matchs, dynamiques et tactique

### A. Matchs récents
- **Lincoln, M-1** : `1 - 1` à Derby. **M-2** : `2 - 2` contre Norwich. M-3 à M-5 : `2 - 0` contre Stoke, `3 - 2` à Cardiff (défaite), `0 - 0` contre Wolves.
- **West Brom, M-1** : `2 - 0` contre Sheffield United. **M-2** : défaite `1 - 0` à Stoke (`4e`). M-3 à M-5 : `1 - 1` contre Cardiff, `2 - 0` à Portsmouth, `1 - 0` contre Bristol City.

### B. Dynamiques
| Continuent | S'arrêtent |
|---|---|
| West Brom ne perd pas dehors hors du top `4` (plan intact sans `Price`) | — |
| Lincoln a tenu deux équipes du haut à domicile par son bloc (Wolves `0 - 0`, Stoke `2 - 0`), mais a perdu contre Birmingham `1 - 3`, Swansea `1 - 2` et West Ham `0 - 6` | |

### C. Tactique
1. **Systèmes** : `4-4-2` de pressing contre `3-4-3` qui se replie en `5-4-1`.
2. **Ailes** : `Whitwell` et `Bany` contre les pistons `Oyegoke` et `Reach`. Données `null`.
3. **Buts par phase de jeu** : `null`.

---

## 4. Garde-fou, verrous et notes

- **Verrou 1, création** : West Brom crée nettement plus (`230` occasions contre `174`, `98` tirs cadrés contre `71`, totaux de saison contre tous les adversaires ; données du jour `null`).
- **Verrou 1, conversion** : West Brom sans `Price`, `Morgan` sous ses occasions : plancher `0`, plafond `2`. Lincoln, `Hackett` seul buteur régulier face à la deuxième défense du championnat : plancher `0`, plafond `1`.
- **Verrou 2** : score central `0 - 1`, pause `0 - 0`, `2e` mi-temps `0 - 1`.
- **Boussole** : `null`.
- **Note A** : `5,0 / 10`.
- **Note B — « West Brom ne perd pas »** :
  1. *Point de départ* : `7,3 / 10`, fréquence mesurée de ses matchs sans défaite à l'extérieur (`8` sur `11`).
  2. *Causes du jour* : ses trois défaites dehors sont venues contre le top `4`, profil que Lincoln (`19e`) n'a pas ; Lincoln marque peu chez lui (`12` buts en `11` réceptions, muet contre Blackburn, West Ham, Wolves, et lors du match non lu, déduit des totaux comme une défaite `0 - 1`) parce qu'il joue sans le ballon (`38 %`) et vit des ballons longs vers `Hackett`, plan qu'il gardera ce soir ; en face, la défense de West Brom a encaissé `12` buts en `11` déplacements, dont `3` à Middlesbrough (`1er`) ; contre les équipes hors du top `4` (Norwich, Derby, Wrexham, Preston, West Ham, Bolton, Portsmouth), jamais plus d'`1` but, grâce à son pressing et à sa charnière habituelle (`Mepham`, `Phillips`), annoncée ce soir. Sans `Price`, il a pris `13` points sur `18` contre Bolton (`13e`), Bristol City (`22e`), Portsmouth (`14e`), Cardiff (`16e`), Stoke (`4e`, seule défaite) et Sheffield United (`10e`), des adversaires du même profil que Lincoln sauf Stoke. Son plan tient sans `Price` (`13` points sur `18`).
  3. *Irrégularité* : le bloc de Lincoln a tenu Wolves et battu Stoke chez lui en novembre et décembre ; un but sur balle arrêtée suffit à faire tomber West Brom.
  4. *Résultat* : chance estimée `7,8 / 10`. Apport : `+0,5`. Après le pack Gemini (section 7) : `7,4 / 10`, apport `+0,1`.
  5. *Fluidité* : `Note A` à `5,0`, chemin lisible (West Brom domine, Lincoln défend).
- **Observation** : « West Brom gagne » vaut environ `5,3 / 10` : le bloc de Lincoln et la finition sans `Price` laissent le nul très présent. Après le pack Gemini : `5,0 / 10`.

---

## 5. Synthèse finale

### 1. Scénario probable
West Brom a le ballon contre un bloc à cinq. Première période fermée. Après la pause, l'usure et les entrées de West Brom vers la `63e` donnent le but le plus probable. Lincoln reste dangereux sur ballons longs et balles arrêtées.

### 2. Conclusion logique
West Brom ne perd pas ; victoire `0 - 1` au centre, `0 - 0` comme variante si la finition sans `Price` cale encore.

### 3. Points de fragilité
- `Price` : s'il revient, la conversion de West Brom monte (et la victoire devient plus probable).
- Bloc de Lincoln qui a déjà tenu Wolves.
- Aucune donnée de buts attendus du jour.

---

## 6. Conditions à vérifier avant le coup d'envoi

| Condition | Où la vérifier | Si elle se réalise | Vérifiée |
|---|---|---|---|
| Défense centrale de West Brom habituelle (`Mepham`, `Phillips`) | Compo officielle | Si un des deux manque : réanalyser | inconnu |
| `Price` absent ou sur le banc | Compo officielle | S'il est titulaire : la victoire de West Brom devient plus probable, réanalyser | inconnu |
| Lincoln en `3-4-3` avec `Hackett` | Compo officielle | Si `Hackett` manque : Lincoln encore moins dangereux | inconnu |

---

## 7. Mise à jour du 25/12 à 13 h 45 UTC avec le pack Gemini (données pures, `0` cote)

- **Arbitre** : `Will Finnie` (`3,48` cartons jaunes par match, `3` rouges en `23` matchs). **Météo** : `9 °C`, rafales à `37` km/h.
- **Absents confirmés** : Lincoln sans `McGrandles`, `Darikwa` ; West Brom sans `Townsend`, `Collyer`, `Pereira`, `Price`, `Diakité`, `Galves`. `Price` est bien absent.
- **Buts attendus** : Lincoln n'est pas aussi passif chez lui que sa possession le laisse croire : il a souvent créé autant ou plus que ses visiteurs (`2,33` contre Portsmouth, `1,92` contre Southampton, `2,11` contre Swansea, `0,99` contre `0,95` face à Wolves), mais a converti peu (`12` buts). West Brom dehors crée beaucoup même sans `Price` (`4,21` à Swansea, `1,94` à Bolton, `1,77` à Portsmouth, `1,64` à Stoke). Le match non lu de Lincoln est une défaite `0 - 1` contre Wrexham.
- **Boussole** (passe ajustée) : West Brom `47 %`, nul `24 %`, Lincoln `29 %` ; les deux équipes marquent `57 %`.
- **Verdict** : prédiction gardée (« West Brom ne perd pas »), mais Note B ramenée de `7,8` à `7,4 / 10` : Lincoln crée plus chez lui que prévu, ce qui rend une victoire locale plus plausible. L'observation « West Brom gagne » passe de `5,3` à `5,0 / 10`.

---

## En bref (TL;DR)

1. **Scénario** : West Brom domine un Lincoln regroupé ; but probable après la pause, première période fermée.
2. **Scores et issues** :
   - Pause : pas de vainqueur `5,5 / 10`, avantage West Brom `3,0 / 10`, avantage Lincoln `1,5 / 10`. Pause centrale `0 - 0`.
   - Fourchettes : Lincoln `0` à `1`, West Brom `0` à `2`, total `0` à `3`.
   - Trois scores : `0 - 1` : `1,4 / 10` ; `0 - 0` : `1,1 / 10` ; `1 - 1` : `1,1 / 10` (`3,6 / 10` à eux trois).
   - Score central : victoire de West Brom (`0 - 1`).
   - `MT / Fin` : `X / V2`. `1re MT / 2e MT` : `X / V2`. Lisibilité du rythme : moyenne.
3. **Prédiction causale** :
   - *Condition et cause* : West Brom n'a perdu dehors que contre le top `4` parce que son pressing et sa défense tiennent contre les autres ; Lincoln (`19e`) n'a pas ce profil et marque peu face à la deuxième défense du championnat ; le plan de West Brom tient sans `Price`.
   - *Conséquence* : **West Brom ne perd pas.** Note B `7,4 / 10` (après le pack Gemini du `25/12`), Note A `5,0 / 10`.
4. **Conditions** : section 6.

[modèle non exposé — Claude Code (Claude Duet)]
