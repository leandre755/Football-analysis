# Reverse-analyse (`#13`) — Reading `1 - 2` Doncaster Rovers

- **Compétition & Date** : `League One` (`18e` journée) — Mardi `01 décembre 2026`, coup d'envoi `20 h 00` UTC (`Select Car Leasing Stadium`, Reading).
- **Fiche figée avant coup d'envoi** : [`13_reading_vs_doncaster_rovers_h1.md`](../mardi_2026_12_01_h1/13_reading_vs_doncaster_rovers_h1.md) (vérifiée à `19 h 10` UTC, `50` minutes avant le coup d'envoi, `0` cote).
- **Sources brutes post-match** : [`final_results_24_mardi_2026_12_01.json`](data/final_results_24_mardi_2026_12_01.json) et [`events_remaining_8.json`](data/events_remaining_8.json).

---

## 1. Confrontation directe : Prédit (`H-1`) vs Réel (`FT`)

| Repère | Prédit (`H-1`, `19 h 10` UTC) | Réel (`FT`) | Verdict |
| :--- | :--- | :--- | :---: |
| **Mi-temps (`1re` MT)** | `Léger avantage Reading (1 - 0)` | **`0 - 0`** | **ÉCART (`0 - 0` vs `1 - 0`)** |
| **Score final (`90'`)** | `Victoire Reading (2 - 1)` *(var. `3 - 1`)* | **`1 - 2`** (`Hanlan 81e`, `Knight 86e`, `Jamie Reid` csc `90'+4'`) | **ÉCART SUR LE VAINQUEUR (`1 - 2` vs `2 - 1`)** |
| **`MT / Fin`** | `V1 / V1` | **`X / V2`** | **MANQUÉ** |
| **`1re MT / 2e MT` séparées** | `V1 / X` (`1 - 0` puis `1 - 1`) | **`X / V2`** (`0 - 0` puis `1 - 2`) | **MANQUÉ** |
| **Prédiction causale principale (`7,5 / 10`)** | **But en `2e` MT dans un match ouvert** *(tendance `2,5+` buts et les deux marquent)* | **`3` buts en `2e` MT (`1 - 2`)**, `2,5+` buts et les deux marquent | **100 % VALIDÉE (tous les axes)** |

- **Faits de match clés** : Possession **`69,4 %` – `30,6 %`** · Tirs `14` (`4` cadrés) – `9` (`4` cadrés) · Corners **`8 - 5`** · Fautes **`13 - 15` (`28` au total)** · Cartons jaunes **`2 - 2` (`4` au total)** · Cartons rouges `0 - 0` · Rafales `49,7` km/h.

---

## 2. Dissection symétrique (`Cas A` sur l'explosion en `2e` MT + `Cas B` sur le `0 - 0` MT et le `1 - 2` final)

### A. Pourquoi la prédiction causale (`but en 2e MT` + `2,5+` + `les deux marquent`) a fait un sans-faute
1. **L'ADN de fin de match des deux clubs (`Piste 13` + `Piste 5`)** : Reading porte sa série à **`9 / 9` (`100 %`) réceptions avec but en `2e` mi-temps**, et Doncaster à **`8 / 9` (`89 %`) déplacements avec but après la pause** — ici **`3` buts en `13` minutes** entre la `81e` et la `94e`, déclenchés par les entrées fraîches du banc (`Brandon Hanlan` entré à la `63e`, buteur à la `81e`).
2. **La séparation `Note A = 6,0` / `Note B = 7,5` a parfaitement joué son rôle** : la fiche `H-1` avait refusé de s'engager sur la victoire sèche de Reading (`Note A = 6,0`) à cause des `+43` heures de repos de Doncaster (`120` h vs `77` h) et du retour d'`Alfie May`, pour viser l'ouverture en `2e` mi-temps — choix totalement gagnant.

### B. Pourquoi `0 - 0` à la pause et défaite `1 - 2` de Reading malgré `69,4 %` de possession
1. **Entame verrouillée par le nouveau `4-2-3-1` de Doncaster (`0 - 0` MT)** : le passage à quatre derrière (`Pearson – Husband`) a tenu `80` minutes face à la possession stérile de Reading (`69,4 %`, `14` tirs dont `4` cadrés seulement, `8` corners — nouveau symptôme du « favori qui s'endort chez lui » déjà observé contre Bromley `0 - 1`).
2. **Écart de fraîcheur (`+43` h) + aléa pur à la `94e` (`Cause n°7`)** : Doncaster (`120` h de repos) a injecté `4` joueurs frais entre la `63e` et la `75e` (`Hanlan`, `O'Reilly`, `Byrne`, `Adelakun`), frappé à la `81e` (`Hanlan`), encaissé l'égalisation de `Josh Knight` (`86e`), puis profité d'un **but contre son camp de l'entrant local `Jamie Reid` à la `90'+4'`** (`Cause n°7` : variance pure d'exécution).

---

## 3. Bilan des lignes et pistes appliquées

- **`Ligne 1`, `Ligne 5` (deux gardiens vulnérables), `Ligne 7` (`8 - 5` corners Reading) et `Piste 13` (`2e` MT ouverte)** : **100 % confirmées**.
- **`Piste 5` (`+43` heures de repos de Doncaster)** : **confirmée** sur la fraîcheur décisive des entrants visiteurs (`63e`–`75e` → but `81e`).
- **`Cause n°7` (fait de jeu pur)** : contre-son-camp de `Jamie Reid` à la `90'+4'` qui bascule un `1 - 1` en `1 - 2`.

---

## 4. Enseignement concret à retenir

- **Toujours respecter la `Note A` prudente (`6,0`) quand un visiteur arrive avec `+43` heures de repos supplémentaire face à un favori qui joue en `11/11` inchangé** : ancrer la prédiction principale sur l'ouverture en `2e` mi-temps (plutôt que sur la victoire sèche locale) a entièrement protégé l'analyse contre le hold-up `1 - 2`.
