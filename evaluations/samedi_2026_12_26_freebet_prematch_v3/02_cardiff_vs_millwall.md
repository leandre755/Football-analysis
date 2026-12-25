# Analyse pré-match (02) — Cardiff City vs Millwall

- **Compétition** : Championship anglaise 2026/2027, 23e journée. Ligue éligible ([`09`](../../methode/09_registre_ligues_eligibles.md), 1.A). Historique : `22` matchs chacun, `11` à domicile pour Cardiff, `11` à l'extérieur pour Millwall.
- **Date et coup d'envoi** : samedi `26 décembre 2026`, `15 h 00` UTC, Cardiff City Stadium.
- **Classement** : Cardiff `16e` (`28` points, `40` buts marqués, `41` encaissés, une seule cage inviolée sur la saison), Millwall `18e` (`24` points, `30` - `36`).
- **Météo et arbitre** : `null` (non relevés).
- **Compositions** : statut avant `H-1`. Onzes probables et absents : *The Stats Zone* (lu le `24/12`), *Squawka* (lu le `25/12`).
- **Planches, pack `22` métriques, joueurs à surveiller** : `null` (FotMob inaccessible depuis ce cloud ; commande locale du collecteur : `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py`).
- **Scores** : soccerstats.com (lu le `25/12`), écrits domicile - extérieur.
- **Mémoire `acteurs/` lue** : [`cardiff_city`](../../acteurs/equipes/cardiff_city.md), [`millwall`](../../acteurs/equipes/millwall.md) ; reverses du `08/12` [West Brom `1 - 1` Cardiff](../../evaluations/reverse_analyse_mardi_2026_12_08_championnats/05_reverse_west_brom_vs_cardiff.md) et [Millwall `2 - 2` Sheffield United](../../evaluations/reverse_analyse_mardi_2026_12_08_championnats/02_reverse_millwall_vs_sheffield_utd.md).
- **Garantie Double-Aveugle** : `0` cote dans cette fiche.

---

## 0. Lecture d'entraîneur (Piste 35)

### Brian Barry-Murphy (Cardiff)
- **Calendrier** : dernier match le `19/12` (victoire `4 - 1` à Bristol City), `7` jours de repos.
- **État des joueurs** : absents `Fish`, `Ng`, `Lawlor`, `Osho`, `Chambers` (cinq défenseurs) ; `Joel Colwill` incertain mais annoncé titulaire. Attaque complète : `Moylan` (`16` buts), `Salech` (`8`).
- **Onze probable (4-1-4-1)** : Trott ; J. Colwill, Bielik, Bagan, Scanlon ; Turnbull ; Ashford, R. Colwill, Moylan, Willock ; Salech. C'est la défense de remplacement déjà alignée le `08/12` à West Brom.
- **Penser comme lui** : relance courte depuis le gardien et matchs ouverts (trait durable `acteurs`), `59,4 %` de possession sur la saison. Il ne change pas de plan chez lui.

### Alex Neil (Millwall)
- **Calendrier** : dernier match le `19/12` (`1 - 1` contre Charlton), `7` jours de repos.
- **État des joueurs** : absents `Coburn` (meilleur buteur, `4` buts), `Kelly`, `Luongo` ; `Sturge` et `Marschall` incertains.
- **Onze probable (4-4-2)** : Jensen ; Sykes, Taylor, Cooper, Osei-Tutu ; Neghli, Metcalfe, De Norre, Cundle ; Dykes (`4` buts), Arconte.
- **Penser comme lui** : `4-4-2` compact, moins de ballon (`47,4 %`), attaque directe vers `Dykes`. Trois nuls de suite, dont un `1 - 1` à Wolves.

---

## 1. Check-list Active

### Ligne 1 — Domicile contre extérieur
- **État du signal** : allumé dans le sens « match ouvert », pas dans le sens d'un vainqueur net.
- **Preuve** : Cardiff à domicile, `6` victoires, `4` nuls, `1` défaite, `28` buts marqués et `20` encaissés en `11` matchs. Il a marqué dans `9` des `10` réceptions dont le score est lu et encaissé dans `9` sur `10`. Ce double rendement vient de son plan : il relance court et attaque en nombre, ce qui laisse son camp ouvert quand il perd le ballon. Millwall à l'extérieur, `3` victoires, `2` nuls, `6` défaites (`12` - `22`) : il a marqué dans `9` de ses `11` déplacements et encaissé dans `9`, dont `5` buts à Southampton et `3` à Blackburn, Birmingham et West Brom, des équipes qui attaquent en nombre et trouvent les espaces derrière son milieu (« centre mou » selon la BBC, mémoire `acteurs`). Son `4-4-2` compact a mieux tenu récemment (`1` but encaissé à Wolves) ; Cardiff, qui attaque en nombre chez lui, est un adversaire du premier type.

### Ligne 2 — Forme récente (6 matchs)
- **Cardiff** : défaite `0 - 4` contre Preston (`24e`), défaite `3 - 0` à Swansea (`7e`), victoire `3 - 2` contre Lincoln (`19e`), `1 - 1` à West Brom (`3e`), victoire `4 - 1` contre Southampton (`6e`), victoire `4 - 1` à Bristol City (`22e`). Dix points sur les quatre derniers matchs.
- **Millwall** : défaite `2 - 1` à Stoke (`4e`), défaite `0 - 1` contre Burnley (`23e`), victoire `2 - 1` à Watford (`20e`), `2 - 2` contre Sheffield United (`10e`), `1 - 1` à Wolves (`2e`), `1 - 1` contre Charlton (`17e`). Millwall a marqué dans ses `4` derniers matchs.

### Ligne 3 — Cloisonnement
- Championship uniquement.

### Ligne 4 — Pondération selon l'adversaire
- **Cardiff à domicile (rang de l'adversaire)** : Wrexham `12e` `1 - 1`, Sheffield United `10e` `2 - 2`, Stoke `4e` `1 - 1`, Charlton `17e` `3 - 1`, Watford `20e` `5 - 1`, Birmingham `5e` `1 - 0`, West Ham `8e` `3 - 3`, Preston `24e` `0 - 4`, Lincoln `19e` `3 - 2`, Southampton `6e` `4 - 1`, plus un `11e` match gagné dont le score n'a pas été lu (`null`). Les deux équipes ont marqué dans `8` des `10` matchs lus ; seules exceptions, Birmingham (`5e`, `1 - 0`) et Preston (`0 - 4`).
- **Profils** : contre les visiteurs du bas de tableau (Charlton, Watford, Lincoln, Preston), Cardiff a marqué `11` buts en `4` matchs et en a encaissé `8`. Preston `0 - 4` et Watford `5 - 1` sont des écarts de `4` buts contre le même profil que Millwall (bas de tableau) : ils sont gardés comme repères, pas écartés. Ils montrent que ces matchs partent dans les deux sens, mais que le visiteur marque presque toujours.
- **Match de référence** : Cardiff `3 - 2` Lincoln (`19e`, le `05/12`), visiteur du bas qui joue en bloc et contre, comme Millwall.
- **Millwall à l'extérieur** : Bristol City `22e` victoire `2 - 0`, Southampton `6e` défaite `5 - 1`, Blackburn `15e` défaite `3 - 1`, Middlesbrough `1er` nul `2 - 2`, Preston `24e` victoire `1 - 0`, Portsmouth `14e` défaite `2 - 1`, Birmingham `5e` défaite `3 - 0`, West Brom `3e` défaite `3 - 0`, Stoke `4e` défaite `2 - 1`, Watford `20e` victoire `2 - 1`, Wolves `2e` nul `1 - 1`. Ses deux matchs muets dehors viennent contre Birmingham et West Brom, deux défenses du haut qui ferment l'axe ; contre des défenses ouvertes, il a marqué. Southampton `5 - 1` (écart de `4` contre un adversaire du haut, autre profil que Cardiff) est écarté des moyennes.

### Ligne 5 — Scores trompeurs
- Buts attendus du jour `null`. La mémoire `acteurs` notait des attaquants de Millwall sous leurs occasions (`Coburn` `2` buts pour `3,40` attendus), ce qui va contre une explosion offensive de Millwall, et des finisseurs de Cardiff au-dessus (`Salech`, `Robertson`).

### Ligne 6 — Feuille de match (avant H-1)
- **Cardiff** : cinq défenseurs absents. La défense de remplacement (`J. Colwill`, `Bielik`, `Bagan`, `Scanlon`) a concédé `4` grosses occasions et `18` tirs à West Brom le `08/12` (reverse). Elle a encaissé ensuite `1` but contre Southampton et `1` à Bristol City. C'est la cause principale du « Millwall marque ».
- **Millwall** : sans `Coburn` ni `Kelly`, l'attaque repose sur `Dykes` (`4` buts), `Arconte`, `Cundle` et `Neghli`. Perte réelle de finition, pas de création : Millwall a marqué à Wolves et contre Sheffield United avec d'autres buteurs (`Cundle` et `Servais` le `08/12`).

### Ligne 7 — Corners
- Cardiff `145` corners en `22` matchs, Millwall `126`. Pas de prédiction corners (Piste 34 jugée trompeuse dans nos reverses).

---

## 2. Pistes à l'essai appliquées
- **Piste 1 (défense recomposée)** : allumée côté Cardiff. Annonce vérifiable : Millwall a des occasions en transition et sur balles arrêtées, au moins une franche.
- **Piste 12 (efficacité)** : allumée côté Millwall dans l'autre sens (attaquants sous leurs occasions, et `Coburn` absent) : c'est le principal frein au « les deux équipes marquent ».
- **Piste 19 (mentalité selon le score)** : si Cardiff mène, il continue d'attaquer (trait « matchs ouverts ») et laisse des espaces, ce qui garde Millwall dans le match ; si Millwall mène, Cardiff pousse avec `Moylan` et `Salech`.
- **Piste 7, Piste 5** : sans effet prévu (entraîneurs en place, `7` jours de repos).

---

## 3. Audit des 5 derniers matchs, dynamiques et tactique

### A. Matchs récents
- **Cardiff, M-1** : `4 - 1` à Bristol City (club en crise, sous entraîneur intérimaire). **M-2** : `4 - 1` contre Southampton (`6e`) avec la même défense de remplacement. M-3 à M-5 : West Brom `1 - 1` Cardiff, Cardiff `3 - 2` Lincoln, Swansea `3 - 0` Cardiff.
- **Millwall, M-1** : `1 - 1` contre Charlton. **M-2** : `1 - 1` à Wolves. M-3 à M-5 : `2 - 2` contre Sheffield United, `2 - 1` à Watford, `0 - 1` contre Burnley.

### B. Dynamiques
| Continuent | S'arrêtent |
|---|---|
| Cardiff marque chez lui (`Moylan`, `Salech` présents, plan inchangé) | Le « pas de cage inviolée » de Millwall s'est un peu calmé (`1` but encaissé à Wolves et contre Charlton) |
| Cardiff encaisse chez lui (défense de remplacement, relance courte) | La série de buts de `Coburn` : il est absent |
| Millwall marque face aux défenses ouvertes | |

### C. Tactique
1. **Systèmes** : `4-1-4-1` de possession contre `4-4-2` compact. Cardiff aura le ballon ; Millwall attendra pour lancer `Dykes` et ses ailiers.
2. **Ailes** : `Ashford` et `Willock` (ailiers de Cardiff) contre `Sykes` et `Osei-Tutu` (latéraux). Le côté droit de Millwall était le plus poreux le `08/12` (mémoire `acteurs`). Données de duels : `null`.
3. **Buts par phase de jeu** : `null`.

---

## 4. Garde-fou, verrous et notes

- **Verrou 1, création** : Cardiff crée beaucoup (`373` tirs, `296` occasions sur la saison, contre `301` et `215`, totaux contre tous les adversaires, données du jour `null`). Millwall crée moins, surtout en transition et sur `Dykes`.
- **Verrou 1, conversion** : Cardiff, `Moylan` et `Salech` présents, `28` buts en `11` réceptions contre des visiteurs de tous les rangs : plancher `1`, plafond `4` (Southampton, `6e`, et Watford, `20e`, reçus avec la même attaque). Millwall, sans `Coburn`, avec des attaquants qui convertissent sous leurs occasions : plancher `0`, plafond `2`. Sur la saison, Cardiff a encaissé dans `9` de ses `10` réceptions lues, dont `8` sur `9` avec sa défense titulaire ; sa défense de remplacement (depuis le `08/12`) a encaissé `1` but à chaque match (West Brom, Southampton, Bristol City) en concédant `4` grosses occasions à West Brom.
- **Verrou 2** : score central `2 - 1`, pause `1 - 0`, `2e` mi-temps `1 - 1`.
- **Boussole** : `null`.
- **Note A** : `5,0 / 10`. Le profil de buts (match ouvert) est lisible, le vainqueur ne l'est pas (`4` nuls de Cardiff à domicile).
- **Note B — « Les deux équipes marquent »** :
  1. *Point de départ* : `7,2 / 10`, moyenne des deux fréquences mesurées : les deux équipes ont marqué dans `8` des `10` réceptions lues de Cardiff et dans `7` des `11` déplacements de Millwall.
  2. *Causes du jour* : Cardiff marque parce que son plan de possession et ses deux finisseurs sont intacts face à un Millwall dont le milieu laisse des espaces aux équipes qui attaquent en nombre (`9` déplacements sur `11` avec au moins un but encaissé, dont `3` buts ou plus à Southampton, Blackburn, Birmingham et West Brom) ; Millwall marque parce que la défense de Cardiff est privée de cinq titulaires et que sa relance courte offre des ballons au pressing (`4` grosses occasions concédées à West Brom avec cette défense). Frein : `Coburn` absent et attaquants de Millwall sous leurs occasions.
  3. *Irrégularité* : notre bilan de calibration du `15/12` montre que les prédictions « une équipe marque » réussissent moins souvent que leur fréquence habituelle (`64 %` pour `74 %`). Ici il faut deux buteurs différents.
  4. *Résultat* : chance estimée `6,6 / 10`. Apport : `−0,6` (notre lecture retire de la confiance au point de départ à cause de l'absence de `Coburn`).
  5. *Fluidité* : `Note A` à `5,0`. Le chemin (match ouvert, deux défenses perméables) est lisible même si le vainqueur ne l'est pas.
- **Observation (hors prédiction)** : « Cardiff gagne » vaut environ `5,0 / 10` (vainqueur peu lisible) ; `5,2 / 10` après le pack Gemini (section 7).

---

## 5. Synthèse finale

### 1. Scénario probable
Cardiff prend le ballon et attaque en nombre. Il ouvre le score dans la plupart des scénarios, mais sa relance courte avec une défense de remplacement offre à Millwall des ballons à la récupération : `Dykes` ou un milieu (`Cundle`, `Neghli`) en profite. Le match reste ouvert après la pause parce que Cardiff ne ferme pas le jeu quand il mène.

### 2. Conclusion logique
Les deux équipes marquent ; score central `2 - 1` pour Cardiff, avec un nul `1 - 1` ou `2 - 2` tout aussi plausible.

### 3. Points de fragilité
- `Coburn` absent : Millwall peut rester muet comme à Birmingham et West Brom si Cardiff tient mieux que prévu.
- Défense de Cardiff : si `Fish` ou un autre titulaire revient, le « Millwall marque » perd une partie de sa cause.
- Aucune donnée de buts attendus du jour.

---

## 6. Conditions à vérifier avant le coup d'envoi

| Condition | Où la vérifier | Si elle se réalise | Vérifiée |
|---|---|---|---|
| `Moylan` et `Salech` titulaires (finisseurs obligatoires de Cardiff) | Compo officielle, vers `14 h 00` UTC | Prédiction gardée ; si l'un manque, réanalyser | inconnu |
| `Dykes` titulaire, avec `Arconte` ou `Cundle` (finisseurs obligatoires de Millwall) | Compo officielle | Si `Dykes` est absent : réanalyser, le « Millwall marque » s'affaiblit | inconnu |
| Défense de remplacement de Cardiff (`Fish`, `Ng`, `Chambers` absents) | Compo officielle | Si deux titulaires reviennent : réanalyser | inconnu |
| Millwall en `4-4-2`, pas en `5-4-1` défensif | Compo officielle | Si `5-4-1` : Millwall moins présent devant, réanalyser | inconnu |

---

## 7. Mise à jour du 25/12 à 13 h 45 UTC avec le pack Gemini (données pures, `0` cote)

- **Arbitre** : `Simon Hooper`, `4,49` cartons jaunes par match (au-dessus de la moyenne de `3,89`) et `9` penaltys en `35` matchs : un déclencheur de but possible des deux côtés. **Météo** : `9 °C`, rafales à `46` km/h, proches du seuil de `50` km/h (ballons longs de Millwall plus difficiles à contrôler).
- **Absents confirmés** : Cardiff sans `Fish`, `Ng`, `Lawlor`, `Chambers` ; Millwall sans `Coburn`, `Kelly`, `Marschall`.
- **Buts attendus de Cardiff à domicile** : il crée beaucoup chez lui (`3,61` contre Stoke, `3,78` contre Watford, `4,61` contre Burnley, `6,08` contre Southampton le `12/12` avec la défense de remplacement) et concède environ `1,5` but attendu par réception. Le `11e` match non lu est une victoire `5 - 4` contre Burnley : les deux équipes ont marqué dans `9` de ses `11` réceptions.
- **Millwall dehors** : environ `1,5` but attendu créé et `1,5` concédé par déplacement ; il a marqué dans `9` déplacements sur `11` avec d'autres buteurs que `Coburn`.
- **Boussole** (passe ajustée) : les deux équipes marquent `68 %` ; victoire de Cardiff `51 %`, nul `21 %`, Millwall `28 %`.
- **Verdict** : prédiction gardée (« les deux équipes marquent »), Note B gardée à `6,6 / 10`. L'observation « Cardiff gagne » passe de `5,0` à `5,2 / 10` (sa domination dans les occasions à domicile est plus nette que le seul score ne le montrait).

---

## En bref (TL;DR)

1. **Scénario le plus probable** : Cardiff domine et marque, mais sa défense de remplacement et sa relance courte laissent Millwall marquer en transition.
2. **Scores et issues** :
   - À la pause : avantage Cardiff `4,0 / 10`, pas de vainqueur `4,0 / 10`, avantage Millwall `2,0 / 10`. Pause centrale `1 - 0`.
   - Fourchettes : Cardiff `1` à `4` buts, Millwall `0` à `2`, total `1` à `5`.
   - Trois scores : `2 - 1` : `1,2 / 10` ; `1 - 1` : `1,1 / 10` ; `2 - 2` : `0,8 / 10` (`3,1 / 10` à eux trois).
   - Score central : victoire de Cardiff (`2 - 1`), issue peu lisible (`5,0 / 10`).
   - `MT / Fin` : `V1 / V1`. `1re MT / 2e MT` : `V1 / X`. Lisibilité du rythme : faible.
3. **Prédiction causale** :
   - *Condition et cause* : Cardiff marque chez lui grâce à un plan de possession intact et à `Moylan` (`16` buts) et `Salech`, contre un Millwall dont le milieu laisse des espaces aux équipes qui attaquent en nombre (au moins un but encaissé dans `9` de ses `11` déplacements, `3` ou plus à Southampton, Blackburn, Birmingham et West Brom) ; Millwall marque parce que la défense de Cardiff joue sans cinq titulaires et relance court, ce qui a déjà offert `4` grosses occasions à West Brom avec ces mêmes défenseurs.
   - *Conséquence* : **les deux équipes marquent.** Note B `6,6 / 10`, Note A `5,0 / 10`.
4. **Conditions** : section 6, à revérifier environ une heure avant le coup d'envoi.

[modèle non exposé — Claude Code (Claude Duet)]
