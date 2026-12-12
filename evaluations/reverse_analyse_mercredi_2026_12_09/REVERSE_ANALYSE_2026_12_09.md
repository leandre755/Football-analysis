# REVERSE-ANALYSE — Campagne du mercredi 09/12/2026 (`24` matchs, `22` fiches)

> **Sources** : fiches scellées de `evaluations/mercredi_2026_12_09_prematch_v3/` (lecture seule, jamais réécrites) + résultats et métriques réels des pages publiques FotMob (l'API `matchDetails` renvoie `401` depuis ce poste : pas de contournement). Collecte du `10/12/2026`, après les rencontres.
> **Métriques récupérées** : score MT, score final, xG/xGA, xG hors penalty, xG sur coups de pied arrêtés, tirs, tirs cadrés, grosses occasions, corners, cartons, possession, arrêts du gardien. Non extraites pour `23` et `24` (structure de page différente) : marquées `n/e`.
> **Note de discipline (`10/12/2026`, rappel du mainteneur)** : ceci est la **dernière reverse-analyse livrée « fade »**, c'est-à-dire résumée au score. Les campagnes suivantes collectent **toutes** les métriques disponibles (xG, xGA, tirs cadrés, grosses occasions, corners, cartons) **avant** d'écrire la moindre ligne, et le document est rédigé avec elles dès le départ. Celle-ci a été réécrite avec les xG après coup : elle ne fait donc pas foi de méthode.
> **Méthode** : [`05_protocole_reverse_analyse.md`](../../methode/05_protocole_reverse_analyse.md) ; index des causes : [`07_index_erreurs_predictions.md`](../../methode/07_index_erreurs_predictions.md).

## 1. Résultats et métriques réels

| # | Match | MT | Final | xG (dom – ext) | Tirs cadrés | Grosses occ. | Corners | Jaunes |
|---|---|---|---|---|---|---|---|---|
| 01 | Betis – Como | `0 - 0` | **`0 - 0`** | `0,36 – 0,82` | `0 – 3` | `1 – 1` | `6 – 5` | `4 – 3` |
| 02 | Slovan – Shakhtar | `0 - 1` | **`0 - 3`** | `0,66 – 2,27` | `1 – 7` | `1 – 3` | `3 – 4` | `0 – 1` |
| 03 | Arsenal – Real | `2 - 3` | **`2 - 4`** | `1,21 – 1,96` | `3 – 6` | `4 – 6` | `9 – 4` | `3 – 2` |
| 04 | Dortmund – Inter | `0 - 1` | **`2 - 1`** | `1,85 – 2,14` | `5 – 4` | `2 – 4` | `4 – 6` | `1 – 3` |
| 05 | LASK – Fenerbahçe | `0 - 1` | **`2 - 2`** | `1,95 – 2,54` | `6 – 5` | `4 – 3` | `2 – 6` | `3 – 2` |
| 06 | Lens – Bodø/Glimt | `2 - 0` | **`4 - 0`** | `1,78 – 0,90` | `7 – 2` | `4 – 0` | `3 – 6` | `0 – 1` |
| 07 | Liverpool – Porto | `0 - 0` | **`1 - 2`** | `2,13 – 1,44` | `7 – 3` | `3 – 3` | `8 – 3` | `3 – 4` |
| 08 | PSV – Atlético | `0 - 1` | **`1 - 1`** | `0,78 – 1,84` | `2 – 5` | `2 – 3` | `3 – 4` | `3 – 2` |
| 09 | Stuttgart – Lille | `0 - 1` | **`0 - 1`** | `0,75 – 0,96` | `0 – 5` | `1 – 1` | `9 – 3` | `2 – 3` |
| 10 | Derby – Bristol City | `1 - 0` | **`3 - 0`** | `2,64 – 1,02` | `7 – 4` | `5 – 3` | `8 – 3` | `1 – 1` |
| 11 | Lincoln – Stoke | `2 - 0` | **`2 - 0`** | `1,15 – 0,52` | `8 – 3` | `2 – 1` | `2 – 9` | `1 – 3` |
| 12 | Preston – Portsmouth | `0 - 0` | **`0 - 1`** | `0,48 – 1,37` | `1 – 3` | `1 – 2` | `8 – 5` | `1 – 3` |
| 13 | Southampton – Burnley | `0 - 0`* | **`1 - 1`** | `2,73 – 1,32` | `4 – 6` | `4 – 0` | `8 – 3` | `3 – 2` |
| 14 | Verona – Avellino | `0 - 0`* | **`1 - 0`** | `1,79 – 1,38` | `7 – 4` | `2 – 2` | `8 – 7` | `3 – 0` |
| 15 | Arezzo – Cesena | `1 - 1` | **`2 - 1`** | `2,74 – 1,65` (npxG `1,95`) | `10 – 5` | `7 – 3` | `9 – 4` | `2 – 2` |
| 16 | Catanzaro – Entella | `0 - 0` | **`3 - 1`** | `1,50 – 0,48` | `6 – 1` | `2 – 1` | `3 – 1` | `3 – 2` |
| 17 | Empoli – Südtirol | `0 - 0` | **`0 - 2`** | `1,42 – 0,91` | `1 – 5` | `1 – 1` | `9 – 2` | `1 – 0` |
| 18 | Palermo – Cremonese | `1 - 1` | **`2 - 2`** | `2,42 – 1,35` | `8 – 5` | `2 – 2` | `2 – 4` | `2 – 2` |
| 19 | Rayo – Athletic | `0 - 1`* | **`0 - 5`** | `0,81 – 2,00` (CPA ext. `1,18`) | `6 – 6` | `1 – 4` | `3 – 7` | `1 – 2` |
| 20 | Granada – Tenerife | `0 - 1` | **`0 - 2`** | `1,09 – 1,39` | `5 – 6` | `1 – 4` | `5 – 6` | `1 – 4` |
| 21 | Zamalek – Al Masry | `1 - 1` | **`1 - 1`** | `0,80 – 0,57` | `5 – 2` | `1 – 1` | `7 – 5` | `2 – 4` |
| 22 | Modern Sport – El Qanah | `0 - 0` | **`0 - 0`** | `1,31 – 0,85` | `5 – 0` | `0 – 0` | `7 – 3` | `3 – 1` |
| 23 | Nacional – Once Caldas | `0 - 0` | **`0 - 0`** | `n/e` | `n/e` | `n/e` | `n/e` | `n/e` |
| 24 | Santa Fe – Medellín | `0 - 0`* | **`1 - 0`** | `n/e` | `n/e` | `n/e` | `n/e` | `n/e` |

`*` MT dérivée d'une extraction de buts incomplète : non vérifiée. Les matchs `12` et `13` n'avaient pas de fiche (bundle vide) : inclus pour mémoire, sans verdict.

## 2. Verdict des `22` fiches

| # | Note B | Événement prédit | Verdict | MT prédit / réel | Final prédit / réel | Variante couvrante ? | xG : qui a créé ? |
|---|---|---|---|---|---|---|---|
| 01 | 7,2 | Les deux marquent | **✗** | `0 - 1` / `0 - 0` | `1 - 2` / `0 - 0` | non | aucune création (`0,36 – 0,82`) |
| 02 | 7,1 | Shakhtar ne perd pas | **✓** | `0 - 1` / `0 - 1` **✓** | `0 - 1` / `0 - 3` | non | Shakhtar écrase (`2,27`) |
| 03 | 7,4 | Real marque | **✓** | `1 - 0` / `2 - 3` | `2 - 1` / `2 - 4` | non | Real out-crée (`1,96`) |
| 04 | 7,5 | Inter marque | **✓** | `0 - 0` / `0 - 1` (alt. écrite) | `2 - 1` / `2 - 1` **✓** | MT par l'alternative | Inter out-crée (`2,14`) |
| 05 | 7,0 | Plus de 2,5 buts | **✓** | `1 - 1` / `0 - 1` | `2 - 1` / `2 - 2` | **✓** `2 - 2` | Fener `2,54` |
| 06 | 8,0 | Bodø marque | **✗** | `0 - 1` / `2 - 0` | `1 - 2` / `4 - 0` | non | Bodø `0,90` seulement |
| 07 | 7,0 | Plus de 2,5 buts | **✓** | `1 - 1` / `0 - 0` | `2 - 1` / `1 - 2` | **✓** `1 - 2` | Liverpool `2,13` |
| 08 | 7,0 | Atlético marque | **✓** | `0 - 1` / `0 - 1` **✓** | `1 - 1` / `1 - 1` **✓** | — (exact) | Atlético `1,84` |
| 09 | 7,5 | Stuttgart ne perd pas | **✗** | `1 - 0` / `0 - 1` | `1 - 0` / `0 - 1` | non | Lille `0,96` > Stuttgart `0,75` |
| 10 | 7,3 | Bristol marque | **✗** | `0 - 1` / `1 - 0` | `1 - 2` / `3 - 0` | non | Derby écrase (`2,64`) |
| 11 | 7,5 | Stoke marque | **✗** | `0 - 1` / `2 - 0` | `1 - 2` / `2 - 0` | non | Stoke `0,52` |
| 14 | 7,0 | Verona ne perd pas | **✓** | `0 - 0` / `0 - 0`* **✓** | `2 - 1` / `1 - 0` | non (`1 - 0` exclu à tort) | Verona `1,79` > Avellino `1,38` |
| 15 | 7,0 | Plus de 1,5 buts | **✓** | `0 - 1` / `1 - 1` | `1 - 2` / `2 - 1` | non | Arezzo `2,74` |
| 16 | 7,6 | Catanzaro marque | **✓** | `1 - 0` / `0 - 0` | `2 - 1` / `3 - 1` | non | Catanzaro `1,50` |
| 17 | 7,3 | Plus de 1,5 buts | **✓** | `0 - 0` / `0 - 0` **✓** | `1 - 2` / `0 - 2` | non | Empoli `1,42`, Südtirol `0,91` |
| 18 | 8,0 | Palermo ne perd pas | **✓** | `1 - 0` / `1 - 1` | `2 - 1` / `2 - 2` | non | Palermo `2,42` |
| 19 | 7,4 | Rayo marque | **✗** | `0 - 0` / `0 - 1`* | `1 - 1` / `0 - 5` | non | Athletic `2,00` dont `1,18` CPA |
| 20 | 7,9 | Granada marque | **✗** | `1 - 0` / `0 - 1` | `2 - 1` / `0 - 2` | non | Tenerife `1,39` > Granada `1,09` |
| 21 | 7,0 | Al Masry marque | **✓** | `0 - 0` / `1 - 1` | `1 - 1` / `1 - 1` **✓** | non | `0,80 – 0,57` : deux buts sur peu |
| 22 | 7,4 | Modern marque | **✗** | `1 - 0` / `0 - 0` | `2 - 1` / `0 - 0` | non | Modern `1,31`, `0` but |
| 23 | 8,0 | Nacional ne perd pas | **✓** | `1 - 0` / `0 - 0` | `2 - 0` / `0 - 0` | non | `n/e` |
| 24 | 7,5 | Santa Fe marque | **✓** | `1 - 0` / `0 - 0`* | `2 - 1` / `1 - 0` | **✓** `1 - 0` | `n/e` |

## 3. Mesures de la campagne

- **Événements principaux : `14 / 22` = `63,6 %`**, pour une `Note B` moyenne de `7,05` (`70,5 %`). Réussite **inférieure** à la chance annoncée, et proche de la fréquence habituelle des événements choisis (« une équipe marque » ≈ `72 %`, « plus de 1,5 but » ≈ `72 %`, « ne perd pas » ≈ `69–75 %`) : **sur cette campagne, notre lecture n'a pas battu la fréquence de base**.
- **Scores finaux exacts : `3 / 22` (`13,6 %`)** : `04`, `08`, `21` — et les xG montrent que les `3` furent des coïncidences de conversion (voir §4).
- **Mi-temps exactes : `4 / 22` (`18,2 %`)** : `02`, `08`, `14`, `17`.
- **`MT / Fin` exact : `5 / 22` (`22,7 %`)** : `02`, `08`, `14`, `17`, `21`.
- **Variante explicite couvrante sur un score raté : `3 / 19`** : `05` (`2 - 2`), `07` (`1 - 2`), `24` (`1 - 0`).

### Calibration par palier de `Note B`

| Palier | Fiches | Réussites | Taux réel | Annoncé |
|---|---|---|---|---|
| `8,0` | 06, 18, 23 | 2 | `66,7 %` | `80 %` |
| `7,9` | 20 | 0 | `0 %` | `79 %` |
| `7,6` | 16 | 1 | `100 %` | `76 %` |
| `7,5` | 09, 11, 24 | 1 | `33,3 %` | `75 %` |
| `7,4` | 03, 19, 22 | 1 | `33,3 %` | `74 %` |
| `7,3` | 10, 17 | 1 | `50 %` | `73 %` |
| `7,2` | 01 | 0 | `0 %` | `72 %` |
| `7,1` | 02 | 1 | `100 %` | `71 %` |
| `7,0` | 05, 07, 08, 14, 15, 21 | 6 | **`100 %`** | `70 %` |

**Calibration inversée** : `6 / 6` au palier le plus bas, `5 / 13` aux paliers `7,4`–`8,0`. Deuxième campagne consécutive. Je ne renverse pas la notation : la variance sur `13` fiches hautes est énorme, et le protocole exige `>= 3` cas concordants par palier avant tout recalibrage.

### Par famille d'événement

| Famille | Fiches | Réussites |
|---|---|---|
| Total de buts (`plus de 1,5` / `2,5`) | 4 (05, 07, 15, 17) | **`4 / 4`** |
| Ne perd pas | 5 (02, 09, 14, 18, 23) | `4 / 5` |
| Une équipe marque | 11 (03, 04, 06, 08, 10, 11, 16, 19, 20, 22, 24) | **`5 / 11`** |
| Les deux marquent | 1 (01) | `0 / 1` |

### Boussole attendue vs xG réel (les `10` matchs où les deux chiffres sont documentés)

| # | Boussole ajustée (dom – ext) | xG réel | Verdict |
|---|---|---|---|
| 07 | `2,10 – 1,44` | `2,13 – 1,44` | quasi exact |
| 08 | `1,38 – 1,11` | `0,78 – 1,84` | **inversé** |
| 14 | `1,61 – 1,13` | `1,79 – 1,38` | proche, sous-estimé |
| 15 | `1,16 – 1,37` | `2,74 – 1,65` | **sous-estimé des deux côtés** |
| 16 | `1,36 – 1,37` | `1,50 – 0,48` | visiteur surestimé |
| 17 | `1,42 – 1,55` | `1,42 – 0,91` | domicile exact, visiteur surestimé |
| 18 | `1,76 – 1,11` | `2,42 – 1,35` | sous-estimé |
| 19 | `1,39 – 1,39` | `0,81 – 2,00` | **inversé** |
| 20 | `1,70 – 0,96` | `1,09 – 1,39` | **inversé** |
| 22 | `1,75 – 1,20` | `1,31 – 0,85` | surestimé |

La Boussole a donné la bonne direction `5` fois sur `10`, mais l'a **inversée** `3` fois (`08`, `19`, `20`) : elle reste un repère, jamais une preuve, et les `3` inversions correspondent à `3` fiches où nous avons été trop confiants.

## 4. Cas A — les réussites exactes, avec les xG

- **08 PSV – Atlético `1 - 1`, MT `0 - 1` et final exacts** : la fiche avait posé `0 - 1` à la pause puis `1 - 1` (le PSV marque dans chacune de ses réceptions en `2e` MT, l'Atlético ne double pas). Le déroulé réel : but atlético `20'`, égalisation PSV `86'`. **Mais xG `0,78 – 1,84`** : l'Atlético a créé beaucoup plus et n'a marqué qu'une fois, le PSV a marqué sur `0,78`. L'exactitude vient du bon découpage (ouverture visiteuse, égalisation unique), pas d'une maîtrise des xG. Réussite réelle, preuve partielle.
- **04 Dortmund – Inter `2 - 1`** : final exact et `0 - 1` à la pause par l'alternative écrite. **xG `1,85 – 2,14`** : l'Inter a créé plus et perdu. La lecture « l'Inter marque » était juste, le final exact est contre le terrain.
- **21 Zamalek – Al Masry `1 - 1`** : final exact. **xG `0,80 – 0,57`** : deux buts en `7` minutes sur très peu, puis `83` minutes sans but. Exactitude en grande partie fortuite, même si la prémisse (« Al Masry marque ») était solide.
- **14 et 17, MT `0 - 0` exactes** : deux entames verrouillées bien anticipées (verrou frais / gardiens en déficit). En `14`, xG final `1,79 – 1,38` : le `0 - 0` MT a tenu, la seconde période a été ouverte. En `17`, xG `1,42 – 0,91` : Empoli a créé sans cadrer (`1` tir cadré), Südtirol a cadré `5`.

## 5. Cas B — les `8` échecs, avec les xG

- **01 Betis – Como `0 - 0` (7,2) × les deux marquent** : xG `0,36 – 0,82`, `0` tir cadré bético. Aucune des deux attaques n'a créé : c'est un **échec de création**, pas de chance. La fiche avait écrit `0 - 0` comme variante MT (`3/5` entames de Betis) sans l'étendre au final.
- **06 Lens – Bodø `4 - 0` (8,0) × Bodø marque** : xG `1,78 – 0,90`. Bodø a créé modérément (`0,90`, `2` tirs cadrés) et marqué `0` ; Lens a converti `4` buts sur `1,78` avec `7` tirs cadrés. Entre **conversion** (Bodø) et **explosion** (Lens) : le `8,0` était trop haut sur la base d'un volume bodøien supposé, pas mesuré ce soir.
- **09 Stuttgart – Lille `0 - 1` (7,5) × Stuttgart ne perd pas** : xG `0,75 – 0,96`, `0` tir cadré stokois. Lille a créé plus et cadré `5` fois. **Création mal lue** en faveur du local.
- **10 Derby – Bristol `3 - 0` (7,3) × Bristol marque** : xG `2,64 – 1,02`. Derby a écrasé : **création mal lue.**
- **11 Lincoln – Stoke `2 - 0` (7,5) × Stoke marque** : xG `1,15 – 0,52`. Stoke n'a presque rien créé : **création mal lue**, note très surévaluée.
- **19 Rayo – Athletic `0 - 5` (7,4) × Rayo marque** : xG `0,81 – 2,00` dont `1,18` de CPA athlétiques. Rayo a créé `0,81` (donc le « Rayo marque » n'était pas absurde), mais la défense a totalement explosé, surtout sur coups de pied arrêtés. **Échec défensif et CPA**, pas seulement de finition. Les 25 % de buts athlétiques sur CPA figuraient dans la mémoire acteurs sans peser dans la note.
- **20 Granada – Tenerife `0 - 2` (7,9) × Granada marque** : xG `1,09 – 1,39`. Tenerife a créé plus que Granada : la fiche était **contre le terrain**, avec `69 %` de possession stérile pour le local.
- **22 Modern Sport – El Qanah `0 - 0` (7,4) × Modern marque** : xG `1,31 – 0,85`, `5` tirs cadrés, `0` but, **`4` arrêts** du gardien visiteur (`Shaaban`, en déficit `-1,92`). **Cause n°5 à l'état pur** : un gardien en déficit a sorti quatre arrêts.

### La leçon centrale création vs conversion

Sur les `8` échecs : **`5` sont des erreurs de lecture de la création** (`01`, `09`, `10`, `11`, `20`) où l'équipe qu'on croyait solide a été dominée ou stérile par construction ; **`2` sont des échecs de conversion malgré une création réelle** (`06`, `22`) ; **`1` est un effondrement défensif sur coups de pied arrêtés** (`19`). Autrement dit : la moitié de nos échecs vient de notre lecture du match, pas du hasard. Et à l'inverse, `3` des `4` exactitudes finales sont des hasards de conversion.

## 6. Pistes à l'essai : ce qu'elles ont éclairé

- **Piste 31 (gardien / bloc)** : la plus sollicitée, la plus traître. Elle a manqué sur `06` (Risser a tenu un `0` malgré `-4,28`), `20` (le gardien visiteur en déficit a tenu), `22` (4 arrêts pour `-1,92`). Un gardien en déficit n'est pas une promesse de buts : c'est une déviation qui peut durer toute la soirée.
- **Piste 29 (régimes d'entame)** : juste sur les entames vierges (`14`, `17`, `24`), fausse sur `21` (`0 - 0` prédit, `1 - 1` en `7` minutes). Utile pour expliquer, pas pour opposer deux profils mal documentés.
- **Piste 19 (mentalité selon le score)** : plusieurs renversements réels (Dortmund, Porto à Anfield, Rayo) n'étaient que des variantes chez nous. À travailler.
- **Pistes 11–12 (création vs conversion)** : elles ont bien décrit les volumes, mais n'ont pas suffi à transformer un volume en plancher de buts. C'est la leçon n°1 de la campagne.

## 7. Décisions

- Aucune promotion ni retrait de piste : une campagne ne suffit jamais ([`05`](../../methode/05_protocole_reverse_analyse.md) §2).
- **Observation à accumuler** : « X marque au moins un but » réussit `5 / 11` (`45 %`), les totaux de buts `4 / 4` (`100 %`). Tant que l'inversion se répète sur d'autres campagnes, elle plaide pour préférer un total bien justifié à un « X marque » quand la conversion de X n'est pas soutenue par un finisseur réellement en forme.
- **Cause n°19** la plus fréquente ; **Cause n°5** dans les deux sens ; **Cause n°4** citée (`09`).
- **Discipline de collecte** : à partir de la prochaine reverse, toutes les métriques sont récupérées avant rédaction (note en tête de ce document et dans `.GCC/branches/test.md`).
- Index mis à jour dans [`07_index_erreurs_predictions.md`](../../methode/07_index_erreurs_predictions.md).

[SubQ Savant 1.4 Free — OpenCode]
