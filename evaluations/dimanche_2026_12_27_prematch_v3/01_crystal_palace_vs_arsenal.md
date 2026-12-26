# Analyse pré-match (01) — Crystal Palace vs Arsenal

- **Compétition** : Premier League 2026/2027, 18e journée. Ligue éligible ([`09`](../../methode/09_registre_ligues_eligibles.md), 1.A). Historique : `16` matchs chacun, `7` à domicile pour Palace, `8` à l'extérieur pour Arsenal.
- **Date et coup d'envoi** : dimanche `27 décembre 2026`, `19 h 00` UTC, Selhurst Park.
- **Classement** : Palace `18e` (`12` points, `22` - `38`), Arsenal `1er` (`37` points, `28` - `14`).
- **Météo et arbitre** : `null`. **Entraîneurs** : noms non donnés par les sources lues (`null`).
- **Compositions** : statut avant `H-1`. Onzes probables et absents : *Squawka* (lu le `25/12`).
- **Planches, pack, joueurs à surveiller** : `null` (FotMob inaccessible ; commande locale : `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py`).
- **Scores** : soccerstats.com (lu le `25/12`), domicile - extérieur.
- **Mémoire `acteurs/` lue** : [`arsenal`](../../acteurs/equipes/arsenal.md). Pas de fiche Palace.
- **Garantie Double-Aveugle** : `0` cote.

---

## 0. Lecture d'entraîneur (Piste 35)

### Crystal Palace
- **Calendrier** : dernier match le `20/12` (`2 - 2` à Sunderland), `7` jours de repos ; le `30/12`, Bournemouth.
- **État des joueurs** : absents `Riad`, `Ahanor`, `Timber`, `Sarr`, `Mitchell`, `Doucouré` ; incertains `Benítez` (gardien), `Mateta` (`5` buts), `Canvot`.
- **Onze probable (3-4-2-1)** : D. Henderson ; Lerma, Disasi, Richards ; Chilwell, Kamada, Wharton, Mingueza ; Pino, Osorio ; Mateta.
- **Penser comme lui** : avec deux défenseurs centraux et un latéral absents, la défense à trois est faite de remplaçants (`Lerma`, milieu de formation, en défense). Il jouera bas et cherchera `Pino` (`3` buts, `3` passes) en contre.

### Arsenal
- **Calendrier** : dernier match le `20/12` (`3 - 2` contre Manchester United), `7` jours de repos ; le `30/12` à Fulham.
- **État des joueurs** : `Saka` absent, aucun autre absent signalé.
- **Onze probable (4-2-3-1)** : Raya ; Hincapié, Gabriel, Konsa, White ; Bruno Guimarães, Rice ; Tzolis, Ødegaard, Madueke ; Havertz (`6` buts).
- **Penser comme lui** : à l'extérieur, Arsenal gère : ses `4` victoires dehors sont toutes par `1` ou `2` buts d'écart sans encaisser.

---

## 1. Check-list Active

### Ligne 1 — Domicile contre extérieur
- **État du signal** : allumé pour Arsenal.
- **Preuve** : Palace à domicile : `2` victoires, `0` nul, `5` défaites (`11` - `17`) ; il a encaissé dans ses `6` réceptions lues et marqué dans `5`. Arsenal à l'extérieur : `4` victoires, `3` nuls, `1` défaite (`9` - `7`). Arsenal marque peu dehors (`9` buts en `8` matchs) parce qu'il gère ses avances au lieu d'attaquer en nombre, et encaisse peu.

### Ligne 2 — Forme récente
- **Palace** : `2 - 3` contre Hull, défaite `2 - 1` à Chelsea, `3 - 3` à Aston Villa, victoire `2 - 1` contre Manchester United, `2 - 2` à Sunderland (`5` matchs lus).
- **Arsenal** : `2 - 2` contre Manchester City, `1 - 1` à Brentford, `1 - 1` à Tottenham, victoire `4 - 1` contre Bournemouth, victoire `3 - 2` contre Manchester United.

### Ligne 3 — Cloisonnement
- Premier League uniquement.

### Ligne 4 — Pondération selon l'adversaire
- **Arsenal à l'extérieur** : Aston Villa `7e` victoire `1 - 0`, Sunderland `16e` victoire `2 - 0`, Brighton `3e` défaite `3 - 0`, Nottingham Forest `13e` victoire `1 - 0`, Liverpool `4e` victoire `1 - 0`, Newcastle `8e` nul `2 - 2`, Brentford `6e` nul `1 - 1`, Tottenham `12e` nul `1 - 1`. Contre la moitié basse (Sunderland, Forest, Tottenham) : `2` victoires, `1` nul. Ses trois derniers déplacements sont des nuls.
- **Palace à domicile** : Ipswich `19e` défaite `2 - 3`, Nottingham Forest `13e` victoire `3 - 1`, Newcastle `8e` défaite `0 - 2`, Liverpool `4e` défaite `1 - 3`, Hull `9e` défaite `2 - 3`, Manchester United `20e` victoire `2 - 1`, un `7e` match perdu non lu (`null`). Contre les équipes du haut reçues (Newcastle, Liverpool), deux défaites.
- **Match de référence** : Palace `1 - 3` Liverpool (`4e`, le `08/11`).

### Ligne 5 — Scores trompeurs
- Données `null`. Gardien de Palace incertain (`Benítez`) : si `Henderson` joue, pas de mesure de forme disponible.

### Ligne 6 — Feuille de match
- **Palace** : défense à trois de remplacement (`Riad`, `Mitchell` absents, `Lerma` reculé), milieu sans `Doucouré`. Perte réelle de solidité.
- **Arsenal** : sans `Saka`, son meilleur créateur de la droite ; `Madueke` et `Tzolis` sur les côtés.

### Ligne 7 — Corners
- Pas de prédiction corners.

---

## 2. Pistes à l'essai appliquées
- **Piste 1 (défense recomposée)** : allumée côté Palace. Annonce : Arsenal a des occasions franches, notamment sur balles arrêtées (`Gabriel`).
- **Piste 19** : si Arsenal mène, il gère (victoires dehors par `1` ou `2` buts sans encaisser).
- **Piste 12** : sans effet mesurable (aucune donnée de création d'Arsenal dehors ; ses `9` buts en `8` déplacements sont un résultat, pas une mesure de conversion).

---

## 3. Audit des 5 derniers matchs, dynamiques et tactique

### A. Matchs récents
- **Palace, M-1** : Sunderland `2 - 2` Palace (mené `0 - 2` à la pause par Palace, rejoint). **M-2** : Palace `2 - 1` Manchester United (`20e`). M-3 : Aston Villa `3 - 3` Palace. M-4 : Chelsea `2 - 1` Palace. M-5 : Palace `2 - 3` Hull. Palace marque dans chacun de ces matchs et encaisse dans chacun.
- **Arsenal, M-1** : Arsenal `3 - 2` Manchester United. **M-2** : Arsenal `4 - 1` Bournemouth. M-3 : Tottenham `1 - 1` Arsenal. M-4 : Brentford `1 - 1` Arsenal. M-5 : Arsenal `2 - 2` Manchester City. Ses trois derniers déplacements : trois nuls.

### B. Dynamiques
| Continuent | S'arrêtent |
|---|---|
| Palace encaisse chez lui (défense de remplacement) | — |
| Arsenal ne perd pas dehors hors de Brighton | La série de victoires 1 - 0 d'Arsenal dehors s'est arrêtée (trois nuls) |

### C. Tactique
1. **Systèmes** : `3-4-2-1` bas contre `4-2-3-1`.
2. **Ailes** : `Madueke` et `Tzolis` contre `Chilwell` et `Mingueza`. Données `null`.
3. **Buts par phase de jeu** : `null`.

---

## 4. Garde-fou, verrous et notes

- **Verrou 1, création** : Arsenal aura le ballon contre un bloc bas.
- **Verrou 1, conversion** : Arsenal dehors, `9` buts en `8` matchs, sans `Saka` : plancher `0`, plafond `3` contre une défense de remplacement qui a encaissé dans toutes ses réceptions lues. Palace, `Mateta` incertain : plancher `0`, plafond `2`.
- **Verrou 2** : score central `1 - 2`, pause `0 - 1`, `2e` mi-temps `1 - 1`.
- **Boussole** : `null`.
- **Note A** : `5,5 / 10`.
- **Note B — « Arsenal ne perd pas »** :
  1. *Point de départ* : `8,8 / 10`, fréquence mesurée de ses matchs sans défaite à l'extérieur (`7` sur `8`).
  2. *Causes du jour* : Palace aligne une défense de remplacement (`Riad`, `Mitchell` absents) et n'a battu chez lui que Nottingham Forest et Manchester United ; Arsenal gère ses matchs dehors avec son double pivot (`Rice`, `Bruno Guimarães`, annoncés ce soir) : `4` victoires `1 - 0` ou `2 - 0` (Villa, Sunderland, Forest, Liverpool), puis des nuls `2 - 2`, `1 - 1`, `1 - 1`, et une seule défaite (`3 - 0` à Brighton, `3e`, profil absent ce soir).
  3. *Irrégularité* : `Saka` absent ; Palace marque dans presque toutes ses réceptions ; derby londonien.
  4. *Résultat* : chance estimée `8,2 / 10`. Apport : `−0,6`.
  5. *Fluidité* : `Note A` à `5,5`, chemin lisible.
- **Observation** : « Arsenal gagne » vaut environ `5,8 / 10` (trois nuls de suite à l'extérieur).

---

## 5. Synthèse finale

### 1. Scénario probable
Arsenal a le ballon face à un bloc bas recomposé, ouvre le score avant la pause dans le scénario le plus probable (balle arrêtée ou percée côté `Madueke`). Palace marque en contre ou sur balle arrêtée après la pause ; Arsenal reprend l'avantage ou tient.

### 2. Conclusion logique
Arsenal ne perd pas ; victoire `1 - 2` au centre, nul `1 - 1` en variante si sa finition dehors cale encore.

### 3. Points de fragilité
- Entraîneurs et arbitre non identifiés dans les sources lues.
- `Mateta` : s'il joue, Palace est plus dangereux.
- Aucune donnée de buts attendus du jour.

---

## 6. Conditions à vérifier avant le coup d'envoi

| Condition | Où la vérifier | Si elle se réalise | Vérifiée |
|---|---|---|---|
| Défense de Palace sans `Riad` ni `Mitchell` | Compo officielle, vers `18 h 00` UTC | Si l'un revient : réanalyser | inconnu |
| `Havertz`, `Ødegaard`, `Rice` titulaires | Compo officielle | Si deux manquent : réanalyser | inconnu |
| `Mateta` titulaire ou non | Compo officielle | S'il joue : Palace plus dangereux, nul plus probable | inconnu |

---

## En bref (TL;DR)

1. **Scénario** : Arsenal domine un Palace à la défense de remplacement ; victoire courte la plus probable, nul possible.
2. **Scores et issues** :
   - Pause : avantage Arsenal `4,0 / 10`, pas de vainqueur `4,5 / 10`, avantage Palace `1,5 / 10`. Pause centrale `0 - 1`.
   - Fourchettes : Palace `0` à `2`, Arsenal `0` à `3`, total `0` à `4`.
   - Trois scores : `1 - 2` : `1,1 / 10` ; `0 - 1` : `1,1 / 10` ; `1 - 1` : `1,1 / 10` (`3,3 / 10` à eux trois).
   - Score central : victoire d'Arsenal (`1 - 2`).
   - `MT / Fin` : `V2 / V2`. `1re MT / 2e MT` : `V2 / X`. Lisibilité du rythme : moyenne.
3. **Prédiction causale** :
   - *Condition et cause* : Palace joue avec une défense de remplacement et n'a gagné chez lui que contre Forest et Manchester United ; Arsenal gère ses déplacements avec son double pivot `Rice`–`Bruno Guimarães` (présent ce soir) et n'a perdu dehors qu'à Brighton (`3e`).
   - *Conséquence* : **Arsenal ne perd pas.** Note B `8,2 / 10`, Note A `5,5 / 10`.
4. **Conditions** : section 6.

[modèle non exposé — Claude Code (Claude Duet)]
