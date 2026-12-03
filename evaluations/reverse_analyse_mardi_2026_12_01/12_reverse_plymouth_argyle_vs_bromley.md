# Reverse-analyse (`#12`) — Plymouth Argyle `2 - 2` Bromley

- **Compétition & Date** : `League One` (`18e` journée) — Mardi `01 décembre 2026`, coup d'envoi `19 h 45` UTC (`Home Park`, Plymouth).
- **Fiche figée avant coup d'envoi** : [`12_plymouth_argyle_vs_bromley_h1.md`](../mardi_2026_12_01_h1/12_plymouth_argyle_vs_bromley_h1.md) (promue de `7,5` à `8,0 / 10` à `19 h 10` UTC, `0` cote).
- **Sources brutes post-match** : [`final_results_24_mardi_2026_12_01.json`](data/final_results_24_mardi_2026_12_01.json) et [`events_remaining_8.json`](data/events_remaining_8.json).

---

## 1. Confrontation directe : Prédit (`H-1`) vs Réel (`FT`)

| Repère | Prédit (`H-1`, `19 h 10` UTC) | Réel (`FT`) | Verdict |
| :--- | :--- | :--- | :---: |
| **Mi-temps (`1re` MT)** | `Avantage Plymouth Argyle (1 - 0)` | **`2 - 0`** (`Mathias Ross 2e`, `Aribim Pepple 24e`) | **ISSUE `V1` EXACTE** *(écart `2 - 0` vs `1 - 0`, `Cause n°9`)* |
| **Score final (`90'`)** | `Victoire Plymouth (2 - 0)` *(var. `2 - 1`)* | **`2 - 2`** (`Omar Sowunmi 64e`, `86e`) | **ÉCART (`2 - 2` vs `2 - 0`)** |
| **`MT / Fin`** | `V1 / V1` | **`V1 / X`** | **MANQUÉ** |
| **`1re MT / 2e MT` séparées** | `V1 / V1` *(var. `V1 / X`)* | **`V1 / V2`** (`2 - 0` puis `0 - 2`) | **MANQUÉ** |
| **Prédiction causale principale (`8,0 / 10`)** | **Domination nette de Plymouth aux corners** *(couplée à `Plymouth ne perd pas` et `2+ buts locaux`)* | **Corners `4 - 4` (ÉCHEC)** · `Plymouth ne perd pas` et `2+ buts locaux` VALIDÉS (`2 - 2`) | **ÉCHEC CORNERS (`Cause n°11`)** |

- **Faits de match clés** : Possession `47,7 %` – `52,3 %` · Tirs `12` (`4` cadrés) – `11` (`4` cadrés) · Corners **`4 - 4`** · Fautes **`16 - 14` (`30` au total)** · Cartons jaunes **`3 - 5` (`8` au total)** · Cartons rouges `0 - 0` · Rafales `51,1` km/h.

---

## 2. Dissection symétrique (`Cas A` sur les `2` buts rapides de Plymouth + `Cas B` sur l'échec corners `4 - 4` et le relâchement `2 - 2`)

### A. Ce qui a exactement fonctionné dès l'entame (`Ligne 6` + `Piste 1` : `2 - 0` en `24` minutes)
1. **Explosion immédiate des `4` retours titulaires face au `4/11` de Bromley** : Plymouth a immédiatement puni la défense improvisée de Bromley (`Deon Woodman` + `George Saville` arrière droit) avec `Mathias Ross` dès la **`2e` minute** puis **`Aribim Pepple` (`24e`)**, validant à la fois `Plymouth ne perd pas` et `Plymouth marque 2+ buts` avant même la demi-heure de jeu.

### B. Pourquoi le levier corners à `8,0 / 10` a échoué (`4 - 4`) et pourquoi Bromley a remonté `2 - 2`
1. **Cas d'école fondateur de la `Cause n°11` (contradiction avance précoce ↔ corners)** : en prédisant `V1 / V1` et `2+` buts locaux face à une défense à `4/11`, il était **logiquement contradictoire** de placer les corners de Plymouth en prédiction principale à `8,0 / 10`. Menant `2 - 0` dès la `24e`, Plymouth a cessé d'assiéger les couloirs (`47,7 %` de possession, **`4` corners seulement**), laissant Bromley revenir à **`4 - 4` aux corners**.
2. **Relâchement à `+2` (`Piste 19` Profil `3`) × triple changement de `Karl Robinson` (`45e`) × `Murphy Cooper` (`-2,64`)** : dès la pause (`45e`), `Karl Robinson` opère un **triple changement** (`Mickel Miller`, `Chanse Headman`, `Freddie Cowin`), puis lance `Victor Adeboyejo` (`82e`). Face à un Plymouth en gestion qui concède `16` fautes et `4` corners, Bromley retrouve sa seule arme majeure (`60,0 %` de ses buts extérieurs sur ballons arrêtés) : le défenseur central **`Omar Sowunmi`** signe un doublé (`64e`, `86e`) devant `Murphy Cooper` (`-2,64`, `2` buts encaissés sur `4` tirs cadrés).

---

## 3. Bilan des lignes et pistes appliquées

- **`Ligne 6` (`4` retours locaux vs `4/11` visiteur) et `Cause n°9`** : **confirmées** sur le `2 - 0` en `24` minutes.
- **`Ligne 7` × `Cause n°11` (Verrou bloquant Corners)** : **échec majeur à `8,0 / 10`** qui a conduit directement à interdire toute prédiction corners principale lorsqu'une équipe favorite est attendue devant dès la `1re` MT contre une défense affaiblie.
- **`Piste 19` (relâchement à `+2`) + `Ligne 5` (`Murphy Cooper` `-2,64`)** : **confirmées** sur le `0 - 2` concédé en `2e` MT.

---

## 4. Enseignement concret à retenir

- **Ne jamais préférer les corners à `2+ buts` ou `double chance` quand le scénario prévoit un `2 - 0` précoce (`Cause n°11`)** : sur ce match précis, `Plymouth ne perd pas` et `Plymouth marque 2+ buts` étaient tous deux gagnants dès la `24e` minute — seuls les corners ont cassé le scénario.
- **Ne pas enterrer les ballons arrêtés de Bromley (`60,0 %` dehors) même sans `Kamarl Grant`** : le géant **`Omar Sowunmi`** reste une menace aérienne directe dès que l'adversaire recule à `+2` devant un gardien en déficit (`Murphy Cooper`).
