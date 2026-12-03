# Reverse-analyse (`#17`) — Once Caldas `2 - 1` Independiente Medellín

- **Compétition & Date** : `Primera A` (`Cuadrangulares`, `4e` journée) — Mercredi `02 décembre 2026`, coup d'envoi `23 h 20` UTC (`Estadio Palogrande`, Manizales).
- **Fiche figée avant coup d'envoi** : [`17_once_caldas_vs_independiente_medellin.md`](../mercredi_2026_12_02_prematch_v3/17_once_caldas_vs_independiente_medellin.md) (`avant H-1`, `0` cote).
- **Source brute post-match** : [`17_once_caldas_vs_independiente_medellin.md`](data_postmatch/17_once_caldas_vs_independiente_medellin.md) (match `1000024576`).

---

## 1. Confrontation directe : Prédit (`avant H-1`) vs Réel (`FT`)

| Repère | Prédit (`avant H-1`) | Réel (`FT`) | Verdict |
| :--- | :--- | :--- | :---: |
| **Mi-temps (`1re` MT)** | `Match nul (0 - 0)` | **`1 - 0`** (`Once Caldas`) | **ÉCHOUÉ (`1` but local avant la pause)** |
| **Score final (`90'`)** | `Victoire Once Caldas (1 - 0)` | **`2 - 1`** (`Once Caldas`) | **VAINQUEUR EXACT (`V1`), ÉCHOUÉ sur le total (`3` buts)** |
| **`MT / Fin`** | `X / V1` | **`V1 / V1`** | **ÉCHOUÉ (`1re` MT)** |
| **`1re MT / 2e MT` séparées** | `X / V1` | **`V1 / X`** (`1 - 0` puis `1 - 1`) | **ÉCHOUÉ (`1re` MT)** |
| **Prédiction causale principale (`7,5 / 10` `Noyau Fort`)** | **Moins de `2,5` buts inscrits dans le match** | **`2 - 1`** (`3` buts) | **ÉCHOUÉ (ALERTE `H-1` `Pipe Gómez` NON RESPECTÉE)** |

- **Faits de match clés** : Pression dans les trente derniers mètres `51,1 %` – `48,9 %` · Buts attendus hors penalty `1,44` – `1,18` (`2,23` avec penalty pour Once Caldas) · Duels aériens `58,3 %` – `41,7 %` · Cartons jaunes `2` – `1` · Cartons rouges `0 - 0` · **`2` buts dans le jeu courant + `1` penalty transformé (`Michael Barrios`)**.

---

## 2. Dissection symétrique (`Cas A` sur l'échec du `Moins de 2,5` à `7,5 / 10` + `Cas B` sur la victoire `V1`)

### A. Pourquoi le match a basculé à `2 - 1` (`3` buts) au lieu de `1 - 0`
1. **Violation directe de notre condition `H-1` sur `Pipe Gómez` (`Ligne 6` & `Point de contrôle H-1`)** : notre fiche pré-match et notre feuille de suivi `H-1` (`22 h 20` UTC) posaient explicitement comme condition impérative le **forfait confirmé de `Pipe Gómez`** ! Or **`Pipe Gómez` a été titularisé d'entrée (`77'` jouées)**, il a **inscrit `1` but** (`0,54` cadré) et délivré **`3` passes clés (`0,33` d'occasions créées)** — invalidant à lui seul l'hypothèse d'une attaque locale sans créateur !
2. **Un penalty accordé à Once Caldas (`Michael Barrios` `1,04` attendu dont `0,79` penalty, `Cause n°7`)** : alors que le jeu courant ne produisait que `1,44` attendu pour Once Caldas, le penalty transformé par **`Michael Barrios`** a ajouté le but décisif qui fait sauter le seuil des `2,5` buts.
3. **Les entrants de Medellín à la pause (`45'`)** : mené `1 - 0` à la pause, Medellín lance dès la `46e` minute **`Juan Quintero`** (`45'`, `5` passes clés !) et **`Jackson Martínez`** (`45'`, `0,25` attendu), permettant à **`Jeison Medina`** (`0,41` attendu, `0,56` cadré) de marquer devant `Joan Parra` (`+0,34`).

### B. Pourquoi la victoire locale (`V1`) annoncée à `1 - 0` a tout de même tenu (`2 - 1`)
1. **Tenue de `Joan Parra` (`+0,34`) et domination aérienne (`58,3 %`)** : malgré la poussée de `Quintero` en `2e` période, Once Caldas a conservé son avance grâce au bloc porté par `Andrés Colorado` et `Jefry Zapata` (`0,62` attendu).

---

## 3. Bilan des lignes, pistes et duels individuels

- **`Ligne 6` (`Condition H-1`)** : **preuve chirurgicale** — ne jamais maintenir un `Moins de 2,5` à `7,5 / 10` si le créateur annoncé forfait (`Pipe Gómez`) réapparaît dans le onze à `22 h 20` UTC !
- **`Ligne 5` (Gardiens)** : `Eder Chaux` (`+0,52` but évité) et `Joan Parra` (`+0,34`) ont tous deux fait un bon match, mais ne pouvaient pas compenser `1` penalty + la titularisation de `Pipe Gómez`.
