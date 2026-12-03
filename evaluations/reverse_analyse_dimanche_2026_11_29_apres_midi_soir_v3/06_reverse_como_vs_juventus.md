# Reverse-analyse (06) — Como `3 - 0` Juventus (`1 - 0` MT · `2 - 0` `2e` MT)

- **Fiches pré-match de référence** : [01_como_vs_juventus_h1.md](../dimanche_2026_11_29_soir_h1/01_como_vs_juventus_h1.md) (`Note `H-1` initiale : 7,0 / 10` → déclassée en `5,5 / 10 PASSE TON TOUR` lors de l'audit `H-1` de `19 h 25` UTC dans [SYNTHESE_SOIR_3_MATCHS_H1.md](../dimanche_2026_11_29_soir_h1/SYNTHESE_SOIR_3_MATCHS_H1.md)).
- **Date et score réel** : Dimanche `29 novembre 2026` — **`Como 3 - 0 Juventus`** (`1 - 0` à la pause, `2 - 0` en `2e` mi-temps).
  - *Faits et buts* : `5e` **carton rouge direct pour `Randal Kolo Muani`** (`Juventus` à dix) ; `45+1'` `Nico Paz` (`1 - 0`, coup franc direct, `0,047` avant frappe → `0,105` cadré) ; `64e` `Anastasios Douvikas` (`2 - 0`, sur corner, `0,613` avant frappe → `0,411` cadré) ; `80e` `Anastasios Douvikas` (`3 - 0`, passe décisive `Nico Paz`, `0,043` avant frappe → `0,566` cadré).
- **Comparaison prédit vs réel** :
  - **Mi-temps** : prédit `Match nul (0 - 0)` (`1 - 0` / `1 - 1` après audit) vs réel **`Avantage Como (1 - 0)`** → Écart d'un but (`45+1e` sur coup franc à `11` contre `10`).
  - **Score final** : prédit `Victoire Como (1 - 0)` (`1 - 1` indicatif après audit) vs réel **`Victoire Como (3 - 0)`** → Vainqueur et cage inviolée de Como justes, écart de `2` buts expliqué par l'expulsion de la `5e` minute.
  - **Repères de rythme** : prédit `MT / Fin : X / V1` · `1re MT / 2e MT : X / V1` (audit `X / X`) vs réel **`MT / Fin : V1 / V1` · `1re MT / 2e MT : V1 / V1`**.
  - **Prédiction causale initiale (`7,0 / 10`)** : `Como ne perd pas` + levier secondaire **`Ligne 7` (volume élevé de corners : `11 - 3` = `14` corners)** → **VALIDÉS tous les deux** *(mais affiche classée `PASSE TON TOUR` par l'audit `H-1`)*.

---

## 1. Dissection symétrique (`Cas B`) : comment le rouge dès la `5e` minute écrase l'énigme `H-1` et amplifie le scénario Como

### A. Ce qui était juste avant le coup d'envoi
1. **La forteresse locale de Como (`Ligne 1`) et l'écart de fraîcheur (`119,8` h vs `71,8` h, `Piste 5`)** : privé de jeu dès la `5e` minute, Turin n'a jamais pu compenser `48` heures de récupération en moins, encaissant `75 %` de possession (`696` passes réussies à `93 %`, `33` touches dans la surface adverse) et `0` tir cadré en seconde période.
2. **Le moteur de corners (`Ligne 7`)** : annoncé comme levier secondaire majeur (`6,8` + `9,2`), le match livre **`14` corners (`11` pour Como, `3` pour la Juventus)**, dont **`8` pour Como après la pause** jusqu'au `3 - 0` de la `80e` minute.
3. **La lecture des absences turinoises (`Ligne 6`)** : sans `Kenan Yıldız`, `Manuel Locatelli` ni `Khéphren Thuram-Ulien`, la Juventus n'a plus eu aucune maîtrise au milieu une fois réduite à dix (`195` passes réussies à `77 %`, `1` seul tir cadré sur `90` minutes).

### B. Pourquoi `3 - 0` au lieu de `1 - 0` (et pourquoi l'audit `H-1` avait douté à `11` contre `11`)
1. **Carton rouge direct dès la `5e` minute (`Cause n°7`)** : l'expulsion immédiate de **`Randal Kolo Muani`** (`5e`) rend impossible toute vérification du scénario à `11` contre `11` où `Francisco Conceição`, `Douglas Luiz`, `Edon Zhegrova` et `Jérémie Boga` devaient peser en seconde période. À `10` contre `11` dès l'entame après `71,8` heures de Ligue Europa, le trio `Kalulu (5,9) – Bremer (5,7) – Lucumí (6,1)` et `Guglielmo Vicario (6,1)` ont fini par céder sur phases arrêtées (`0,76` attendu sur coups de pied arrêtés pour Como, `0,71` rien qu'en `2e` mi-temps !).
2. **Résistance réelle de la Juve en `1re` période malgré l'infériorité** : jusqu'à la `45+1e` minute, la Juventus tient même le danger dans le jeu courant (`0,57` attendu contre `0,53`), `Nick Woltemade` ratant une énorme occasion (`0,514` hors cadre à la `33e`). C'est le coup franc direct de **`Nico Paz` (`8,9`)** dans le temps additionnel (`45+1e`) qui fait sauter le `0 - 0` à la pause.
3. **Explosion d'`Anastasios Douvikas` (`8,7`) en `2e` mi-temps** : le buteur grec double la mise sur corner (`64e`, `0,613`) puis scelle le `3 - 0` à la `80e` sur une frappe en angle fermé servie par `Nico Paz` (`0,043` → `0,566` cadré).

---

## 2. Enseignements pour la méthode

1. **Ne pas sur-corriger à la baisse un favori reposé à domicile lorsque les deux arguments s'équilibrent** : à `11` contre `11`, l'audit `H-1` avait raison de signaler le banc turinois (`Conceição`, `Boga`) et la qualité relative des victoires maison de Como (`Ligne 4`), mais le coussin `Como ne perd pas` + `Ligne 7` (`14` corners) restait très cohérent.
2. **Trace `acteurs/`** : créer les fiches `Como`, `Nico Paz`, `Anastasios Douvikas`, `Randal Kolo Muani` et `Maurizio Mariani` (rouge direct dès la `5e` minute).
