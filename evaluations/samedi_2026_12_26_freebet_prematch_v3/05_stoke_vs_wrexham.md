# Analyse pré-match (05) — Stoke City vs Wrexham

- **Compétition** : Championship anglaise 2026/2027, 23e journée. Ligue éligible ([`09`](../../methode/09_registre_ligues_eligibles.md), 1.A). Historique : `22` matchs chacun, `11` à domicile pour Stoke, `11` à l'extérieur pour Wrexham.
- **Date et coup d'envoi** : samedi `26 décembre 2026`, `15 h 00` UTC, bet365 Stadium.
- **Classement** : Stoke `4e` (`42` points, `32` - `25`, `8` cages inviolées), Wrexham `12e` (`32` points, `26` - `24`).
- **Météo, arbitre** : `null`. **Entraîneur de Stoke** : non donné par les sources lues (`null`). **Wrexham** : `Phil Parkinson` (mémoire `acteurs`, `07/12`).
- **Compositions** : statut avant `H-1`. Absents : *Squawka* (lu le `23/12`).
- **Planches, pack, joueurs à surveiller** : `null` (FotMob inaccessible ; commande locale : `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py`).
- **Scores** : soccerstats.com (lu le `25/12`), domicile - extérieur.
- **Mémoire `acteurs/` lue** : [`wrexham`](../../acteurs/equipes/wrexham.md). Pas de fiche Stoke.
- **Garantie Double-Aveugle** : `0` cote.

---

## 0. Lecture d'entraîneur (Piste 35)

### Stoke City
- **Calendrier** : dernier match le `19/12` (`3 - 3` à Burnley), `7` jours de repos.
- **État des joueurs** : absents `Soumaré`, `Cissé` ; `Ampah` et `Bocat` au statut inconnu. Buteurs : `Hirst` et `McGlynn` (`5` chacun), `Galbraith` et `Wilmot` (`4`).
- **Onze** : non publié (`null`).
- **Penser comme lui** : peu de ballon (`46,5 %`), bloc solide, victoires étroites chez lui (`1 - 0` contre Norwich, QPR et West Brom). Il gagne par la défense plus que par le volume.

### Phil Parkinson (Wrexham)
- **Calendrier** : dernier match le `19/12` (`2 - 1` contre QPR), `7` jours de repos.
- **État des joueurs** : absents `O'Hare`, `Windass`, `Revan` ; `Vyner`, `Rathbone`, `Sam Smith` (ligament croisé) touchés ; `Sheaf` au statut inconnu. Les trois attaquants créatifs manquent déjà depuis début décembre (mémoire `acteurs`) : Wrexham a gagné trois fois chez lui sans eux.
- **Penser comme lui** : `3-4-2-1` direct vers `Kieffer Moore` (`6` buts), seconds ballons et balles arrêtées (trait durable `acteurs`). Dehors, il se replie et prend des points par le nul.

---

## 1. Check-list Active

### Ligne 1 — Domicile contre extérieur
- **État du signal** : allumé pour Stoke en défense, pas en attaque.
- **Preuve** : Stoke à domicile : `8` victoires, `1` nul, `2` défaites, `7` buts encaissés en `11` matchs. Ce rendement vient de sa défense : il gagne le plus souvent par un but d'écart (`1 - 0` contre Norwich, QPR et West Brom, `2 - 1` contre Sheffield United et Millwall), une fois largement (`4 - 0` contre Charlton). Son système et son entraîneur ne sont pas donnés par les sources lues (`null`) : la solidité est constatée, pas expliquée. Wrexham à l'extérieur : `2` victoires, `5` nuls, `4` défaites (`8` - `14`), muet dans `5` déplacements sur `11`.

### Ligne 2 — Forme récente
- **Stoke** : `2 - 1` contre Millwall, défaite `1 - 0` à West Ham, `1 - 0` contre QPR, défaite `2 - 0` à Lincoln, `1 - 0` contre West Brom, `3 - 3` à Burnley.
- **Wrexham** : `1 - 1` à Bristol City, `1 - 0` contre Portsmouth, `1 - 1` à Norwich, `2 - 0` contre Charlton, défaite `1 - 0` à Bolton, `2 - 1` contre QPR.

### Ligne 3 — Cloisonnement
- Championship uniquement.

### Ligne 4 — Pondération selon l'adversaire
- **Stoke à domicile (lus)** : Swansea `7e` défaite `1 - 2`, Norwich `9e` `1 - 0`, Charlton `17e` `4 - 0`, Sheffield United `10e` `2 - 1`, Middlesbrough `1er` défaite `2 - 3`, Bristol City `22e` `0 - 0`, Millwall `18e` `2 - 1`, QPR `11e` `1 - 0`, West Brom `3e` `1 - 0` ; deux victoires de plus dont le score n'est pas lu (`null`). Contre le milieu de tableau (Norwich, Sheffield United, QPR), trois victoires par un but.
- **Wrexham à l'extérieur (lus)** : Cardiff `16e` `1 - 1`, Millwall `18e` victoire `3 - 0`, Swansea `7e` `0 - 0`, West Ham `8e` défaite `6 - 0`, Derby `21e` `1 - 1`, Bristol City `22e` `1 - 1`, Norwich `9e` `1 - 1`, Bolton `13e` défaite `1 - 0` ; trois déplacements non lus (`null`). West Ham `6 - 0` (écart de `6`, adversaire très offensif, autre profil que Stoke) est écarté. Cinq nuls sur huit lus : son repli et ses balles arrêtées lui prennent des points sans gagner.
- **Match de référence** : Stoke `1 - 0` QPR (`11e`, `05/12`).

### Ligne 5 — Scores trompeurs
- Gardien de Wrexham `Patterson` en surrégime sur deux matchs début décembre (mémoire `acteurs`) : il peut retenir un résultat serré.

### Ligne 6 — Feuille de match
- **Wrexham** : sans `O'Hare` ni `Windass`, sa création dehors repose sur `Moore` et les balles arrêtées.
- **Stoke** : `Soumaré` et `Cissé` absents ; effet sur le onze inconnu (onze non publié).

### Ligne 7 — Corners
- Pas de prédiction corners.

---

## 2. Pistes à l'essai appliquées
- **Piste 16 (bloc bas)** : allumée côté Wrexham dehors. Annonce : match fermé, peu de buts.
- **Piste 12** : Stoke gagne avec peu de buts ; un gardien adverse chaud suffit à le priver de victoire.
- **Pistes 5, 7** : sans effet.

---

## 3. Audit des 5 derniers matchs, dynamiques et tactique

### A. Matchs récents
- **Stoke, M-1** : Burnley `3 - 3` Stoke (`23e`, match très ouvert, rare pour Stoke). **M-2** : Stoke `1 - 0` West Brom (`3e`), victoire de défense contre une équipe qui a le ballon. M-3 : Lincoln `2 - 0` Stoke (défaite contre un bloc bas). M-4 : Stoke `1 - 0` QPR. M-5 : West Ham `1 - 0` Stoke.
- **Wrexham, M-1** : Wrexham `2 - 1` QPR. **M-2** : Bolton `1 - 0` Wrexham, muet dehors. M-3 : Wrexham `2 - 0` Charlton. M-4 : Norwich `1 - 1` Wrexham. M-5 : Wrexham `1 - 0` Portsmouth. Ses trois victoires de la période sont à domicile, sans `O'Hare` ni `Windass`.

### B. Dynamiques
| Continuent | S'arrêtent |
|---|---|
| Stoke solide chez lui (`7` buts encaissés en `11`) | — |
| Wrexham prend des nuls dehors par le repli (`5` sur `8` lus) | |

### C. Tactique
1. **Systèmes** : bloc de Stoke contre `3-4-2-1` direct.
2. **Ailes** : données `null`.
3. **Buts par phase de jeu** : `null` ; balles arrêtées fortes chez Wrexham (`6` de `20` buts début décembre).

---

## 4. Garde-fou, verrous et notes

- **Verrou 1, création** : création proche des deux côtés sur la saison (`194` occasions pour Stoke, `173` pour Wrexham, totaux contre tous les adversaires ; données du jour `null`). Wrexham crée surtout par les remises de `Moore` et les balles arrêtées.
- **Verrou 1, conversion** : Stoke a des buteurs répartis (`Hirst`, `McGlynn` `5`, `Galbraith`, `Wilmot` `4`), pas de finisseur dominant : plancher `0`, plafond `2` dans le scénario courant (`4` contre Charlton, adversaire plus faible). Wrexham dehors : `8` buts en `11` déplacements, gardien adverse non mesuré : plancher `0`, plafond `1`.
- **Verrou 2** : score central `1 - 0`, pause `0 - 0`, `2e` mi-temps `1 - 0`.
- **Boussole** : `null`.
- **Note A** : `4,5 / 10` (le nul est très présent).
- **Note B — « Stoke ne perd pas »** :
  1. *Point de départ* : `8,2 / 10` (`9` matchs sans défaite sur `11` à domicile).
  2. *Causes* : la défense de Stoke a tenu chez lui contre le milieu et le haut du tableau (Norwich, QPR, West Brom battus `1 - 0`) ; ses deux défaites à domicile sont venues contre Swansea et Middlesbrough. Wrexham dehors joue en repli et long vers `Moore` ; il a été muet `5` fois sur `11` (dont Swansea `0 - 0`, West Ham `6 - 0`, Bolton `1 - 0` parmi les déplacements lus), et ses créateurs `O'Hare` et `Windass` manquent toujours ce soir.
  3. *Irrégularité* : balles arrêtées de Wrexham et `Moore`.
  4. *Résultat* : `7,8 / 10`. Apport `−0,4`. Après le pack Gemini (section 7) : `7,5 / 10`, apport `−0,7`.
  5. *Fluidité* : `Note A` sous `5`, prédiction en observation, hors coupon.
- **Observation** : « Stoke gagne » vaut environ `5,0 / 10`.

---

## 5. Synthèse finale

### 1. Scénario probable
Match fermé. Stoke attend et cherche un but sur une transition ou une balle arrêtée ; Wrexham se replie et joue long vers `Moore`. Un but suffit.

### 2. Conclusion logique
Stoke ne perd pas ; `1 - 0` au centre, `0 - 0` ou `1 - 1` en variante.

### 3. Points de fragilité
- Le nul est fréquent des deux côtés.
- Onze de Stoke inconnu, entraîneur non vérifié (la section 0 ne peut pas « penser comme lui »).

---

## 6. Conditions à vérifier avant le coup d'envoi

| Condition | Où la vérifier | Si elle se réalise | Vérifiée |
|---|---|---|---|
| Charnière de Stoke habituelle (`Wilmot` titulaire) | Compo officielle | Sinon réanalyser | inconnu |
| `Moore` titulaire chez Wrexham | Compo officielle | S'il manque : Wrexham encore moins dangereux | inconnu |

---

## 7. Mise à jour du 25/12 à 13 h 45 UTC avec le pack Gemini (données pures, `0` cote)

- **Entraîneur de Stoke** : `Mark Robins` (`4-2-3-1` au dernier match ; `3-4-3` la majeure partie de la saison). **Arbitre** : `David Webb`, `2,71` cartons jaunes par match, sous la moyenne de `3,81`. **Météo** : `7 °C`, rafales à `38` km/h.
- **Absents confirmés** : Stoke sans `Soumaré`, `Cissé`, `Ampah` ; Wrexham sans `O'Hare`, `Smith`, `Windass`, `Revan`.
- **Buts attendus** : Stoke concède environ `1,0` but attendu par réception (`0,09` contre Preston, `0,36` contre Sheffield United, `0,61` contre Charlton) et en crée environ `1,3` ; Wrexham dehors crée environ `1,0` (`0,44` à West Ham, `0,64` à Sheffield United, `0,80` à Bolton) et concède autant. Match de peu d'occasions des deux côtés. Les `2` victoires non lues de Stoke à domicile sont `2 - 0` contre Preston et `1 - 0` contre Birmingham, sans but encaissé.
- **Boussole** (passe ajustée) : Stoke `46 %`, nul `27 %`, Wrexham `27 %` ; les deux équipes marquent `38 %`.
- **Verdict** : prédiction gardée (« Stoke ne perd pas »), Note B ramenée de `7,8` à `7,5 / 10` (la boussole donne `73 %`) ; toujours en observation (Note A sous `5`).

---

## En bref (TL;DR)

1. **Scénario le plus probable** : match fermé ; Stoke attend et cherche un but sur transition ou balle arrêtée, Wrexham se replie et joue long vers `Moore`. Un but peut suffire.
2. **Scores et issues** :
   - À la pause : pas de vainqueur `6,0 / 10`, avantage Stoke `2,5 / 10`, avantage Wrexham `1,5 / 10`. Pause centrale `0 - 0`.
   - Fourchettes : Stoke `0` à `2` buts, Wrexham `0` à `1`, total `0` à `3`.
   - Trois scores : `1 - 0` : `1,6 / 10` ; `0 - 0` : `1,3 / 10` ; `1 - 1` : `1,2 / 10` (`4,1 / 10` à eux trois).
   - Score central et issue : victoire de Stoke (`1 - 0`), issue peu lisible (`5,0 / 10`). Variante : `1 - 1` si Wrexham marque sur balle arrêtée.
   - `MT / Fin` : `X / V1`. `1re MT / 2e MT` : `X / V1`. Lisibilité du rythme : faible.
3. **Prédiction causale** :
   - *Condition et cause* : Stoke n'a perdu chez lui que contre Swansea et Middlesbrough, et a battu `1 - 0` des visiteurs du milieu et du haut ; Wrexham dehors se replie, joue long vers `Moore` et reste privé de ses créateurs `O'Hare` et `Windass`, comme lors de ses déplacements muets à Bolton et Swansea.
   - *Conséquence* : **Stoke ne perd pas.** Note B `7,5 / 10` (après le pack Gemini du `25/12`), Note A `4,5 / 10` : en observation, hors coupon.
4. **Conditions** : section 6, à revérifier environ une heure avant le coup d'envoi.

[modèle non exposé — Claude Code (Claude Duet)]
