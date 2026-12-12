# Synthèse Reverse-Analyse — Jeudi 10/12/2026 domestique (`8` matchs)

- **Campagne** : les `8` fiches pré-match domestiques du jeudi `10/12/2026` (`evaluations/jeudi_2026_12_10_prematch_v3/` : `1` League One, `3` Saudi Pro League, `4` Premier League égyptienne) confrontées aux résultats réels des pages publiques FotMob relues le `12/12/2026` (Branche A pure, `0` cote).
- **Fiches reverse** : une fiche par match dans ce dossier (`NN_reverse_<slug>.md`), lot unique (`_resume_batch1.json`).
- **Dossiers de travail** : `dossiers/<slug>_dossier_reverse.md` (prédit contre réel ligne à ligne, régénérés avec `goalDescription` et situations des tirs buteurs), `data_previsions/predictions.json`, `data_resultats/`, et l'agrégat automatique [`agregat_campagne.md`](data_previsions/agregat_campagne.md), régénéré après corrections.
- **Double-Aveugle** : `0` cote lue ou citée dans cette campagne.
- **Limite honnête à garder en tête** : les fiches pré-match ont été écrites avant `H-1`, sur compositions attendues. Plusieurs écarts viennent d'un onze réel différent de celui analysé (`Barry` seulement « probable » avec une cheville à revérifier à Leicester, `Rafaat Khalil` entré à la `88e` à Asyut et non titulaire testé, `Zizo` entré à la `46e` à Ghazl, les deux tirs arrêtés de la `50e` à Abu Qair lus sur le brut). Aucun compte rendu de presse n'est cité dans les dossiers : les récits reposent sur les statistiques, le déroulé et les situations de tirs de la page du match.
- **Relecture indépendante (Verrou 3)** : boucle de relecteurs neufs jusqu'à zéro défaut sur les fiches — tour 1 : `23` défauts, tour 2 : `8`, tour 3 : `4`, tour 4 : `7` non bloquants, tour 5 : **`AUCUN DÉFAUT`** (rapports dans `.GCC/branches/verrou3_reverse110/jeudi10_tour*.md`). Les corrections ont porté surtout sur des penaltys et coups de pied arrêtés jamais nommés par les fiches écrites depuis les dossiers d'origine (qui ne remontaient pas `goalDescription` ni les situations), des totaux de période confondus avec des segments, et la complétude des verdicts de pistes.

---

## 1. Les chiffres de la campagne

| Mesure | Résultat | Base de comparaison |
|---|---:|---|
| Événement principal réussi | **`7 / 8` (`87,5 %`)** | Palier `7,0-7,5` : fréquence habituelle moyenne `70 %` sur `2` matchs mesurables seulement |
| Score final exact | **`0 / 8`** | — |
| Score à la pause exact | **`1 / 8` (`12,5 %`)** | Seul `#07` Abu Qair–Smouha (`0 - 0`) |
| Issue finale (`1 / N / 2`) juste | **`5 / 8` (`62,5 %`)** | Fréquence habituelle ([`methode/03` §2 bis.4](../../methode/03_synthese_et_rendu.md), `1 789` matchs) : domicile `44 %`, extérieur `31 %` |
| Issue à la pause juste | **`4 / 8` (`50,0 %`)** | — |
| `MT / Fin` juste | **`2 / 8` (`25,0 %`)** | Au comptage de l'agrégat automatique (premier code listé) |
| `1re MT / 2e MT` juste | **`2 / 8` (`25,0 %`)** | Au comptage de l'agrégat automatique |
| Buts annoncés au total | **`15` contre `16` réels** | Écart final d'un seul but : `5 / 8` matchs |
| Erreur moyenne sur le score final | **`1,38` buts** | — |

**Ce que ça dit.** Les événements choisis passent presque tous (`7/8`), mais ce sont des événements prudents — plafonds de buts, « au moins un but avant la pause », « Al Ahly marque » — adossés à des fréquences habituelles élevées, et l'agrégat ne peut en mesurer que `2` sur `8` au palier le plus haut. Aucun score final exact sur `8` matchs, une seule mi-temps exacte : la soirée a bien lu les totaux (les matchs fermés annoncés le sont restés, `15` buts annoncés pour `16` réels), mais pas les scores ni le découpage par mi-temps. Comme au lundi `07/12`, la réussite d'événement ne valide pas le score — ici à l'inverse du lundi, les totaux n'étaient pas sous-estimés, parce que les événements choisis étaient eux-mêmes des plafonds bas sur des matchs fermés.

## 2. Calibration de la Note B

| Palier annoncé | Réussites réelles | Fréquence habituelle moyenne des événements choisis |
|---|---:|---|
| `6.0–6.5 / 10` (piégeux) | **`1 / 1`** | non mesurée |
| `7.0–7.5 / 10` (lisible) | **`6 / 7` (`85,7 %`)** | `70 %` sur `2` matchs mesurables |

Échantillon trop petit et événements trop faciles pour conclure quoi que ce soit sur la calibration : le seul échec de la soirée est au palier le plus haut (`#01` Leicester, « au moins un but avant la pause » noté `7,3 / 10`, pause `0 - 0` réelle), et les deux événements dont la fréquence habituelle est mesurable au palier `7,0-7,5` valaient `70 %` en moyenne — la réussite observée (`85,7 %`) dépasse cette base sur `7` matchs, sans valeur de preuve.

## 3. Match par match

| # | Match | Prédiction (Note B) | Réel | Verdict |
|---|---|---|---|---|
| `01` | Leicester–Sheffield Wed | Au moins un but avant la pause (`7,3`) | `2 - 0` (MT `0 - 0`) | Échec |
| `02` | Abha–Al Riyadh | `3` buts maximum, moins de `3,5` (`7,0`) | `0 - 0` (MT `0 - 0`) | Réussite |
| `03` | Al-Faisaly–Al Khaleej | Au moins un but avant la pause (`7,0`) | `3 - 1` (MT `2 - 0`) | Réussite |
| `04` | Al Diriyah–Al Fayha | `3` buts ou moins (`7,4`) | `1 - 1` (MT `1 - 1`) | Réussite |
| `05` | Petrojet–Pyramids | Au moins un but avant la pause, pas de `0 - 0` MT (`7,1`) | `0 - 2` (MT `0 - 2`) | Réussite |
| `06` | Asyut–ZED | Moins de `2,5` buts (`7,0`) | `0 - 2` (MT `0 - 1`) | Réussite |
| `07` | Abu Qair–Smouha | Au plus `2` buts (`6,5`) | `1 - 0` (MT `0 - 0`) | Réussite |
| `08` | Ghazl–Al Ahly | Al Ahly marque au moins `1` but (`7,2`) | `1 - 2` (MT `1 - 1`) | Réussite |

## 4. Les causes, croisées avec les chiffres

| Cause | Matchs | Événements `R / E` | Lecture |
|---|---:|---:|---|
| `n°19` habitude prise pour un mécanisme | **`6`** | `6 / 0` | Citée sur `#02`, `#03`, `#04`, `#05`, `#06` et `#08` (`6` réussites / `0` échec sur l'événement à l'agrégat) : les habitudes payées au prix fort ont tenu sur l'événement choisi sans qu'aucun score exact ne s'ensuive. L'unique échec de la soirée, Leicester `#01`, relève des Causes n°2 et n°13 (JSON : `causes: ["2", "13"]`), pas de la Cause n°19. |
| `n°13` confusion des régimes de `1re` MT | `3` | `2 / 1` | L'échec `7,3 / 10` de Leicester est le cas d'école — sans double comptage : la fiche pré-match cote la ligne locale `0` (« je ne la recompte pas », la boussole `77-78 %` la prenant déjà en compte) et part de `7,5` entre fréquence habituelle `72 %` et boussole ; c'est l'absence de `Barry` (seulement « probable », cheville à revérifier) et l'entame sécurisée de Leicester qui font tomber le but avant la pause (fiche reverse §4-5), pas un recomptage. |
| `n°3` siège sans finition | `3` | `3 / 0` | Présente sur des matchs où le volume adverse n'a pas converti (Abha à `0 - 0` malgré le penalty manqué de `Keshim Al Qahtani` à la `90+6e`, tir `Penalty` arrêté au brut) sans faire échouer l'événement choisi. |
| `n°2` feuille officielle / listes figées | `2` | `1 / 1` | `Barry` seulement « probable » avec une cheville à revérifier à Leicester (échec `#01` de la cause) ; `Mohamed Shika` annoncé suspendu puis titulaire et invaincu à Abu Qair (`#07`, réussite de la cause). |
| `n°5` soirée du gardien | `2` | `2 / 0` | Citée sur `#03` et `#06` (JSON ; agrégat : `2` matchs, `2` réussites / `0` échec). |
| `n°1` lecture incomplète des distributions | `2` | `2 / 0` | Citée sur `#06` et `#08` (JSON ; agrégat : `2` matchs, `2` réussites / `0` échec). |
| `n°9` plafond psychologique à `1` but en `1re` MT | `1` | `1 / 0` | Citée sur `#05` (JSON ; agrégat : `1` match, `1` réussite / `0` échec). |

**Pistes jugées trompeuses** sur cette campagne (depuis les tableaux de section 6 des fiches) : Piste `34` (`5` matchs : le rythme des corners annoncé est égal ou inversé dans les fiches concernées — `#01` annoncée `V1 / V1` et `V1 / V2`, réelle `3 - 3` ; `#06` annoncée `V2 / V2`, réelle `5 - 4` ; `#07` annoncée `V1 / V1`, réelle `3 - 6` — ni la direction ni le volume par période ne tiennent dans ces cas), Piste `29` (`4` matchs), Piste `13` (`3` matchs), Pistes `23`, `32`, `24`, `7`, `19` (`1` match chacune). La Piste `34` reste une observation de rythme, pas un levier de volume : ses repères par mi-temps doivent rester lus comme des directions conditionnées au score, jamais comme des totaux attendus.

## 5. Ce que cette campagne change

- **Un penalty ne prouve ni un volume ni un déficit de gardien** : le second but de ZED à Asyut (`49e`, penalty converti) et le penalty manqué d'Abha à la `90+6e` ne valent ni preuve de domination ni preuve de faillite du gardien adverse — ils se lisent par l'action qui les produit quand une source la décrit, sinon « non tranché », et toujours séparés du jeu courant dans les volumes.
- **La fréquence habituelle ne se recompose pas avec l'échantillon local déjà pris par la boussole** : à Leicester, le `72 %` de départ était la fréquence habituelle d'au moins un but avant la pause, et l'échantillon local (`14/17`) était déjà dans la boussole (`77-78 %`) — la pré-match ne l'a pas recompté comme cause du jour (ligne locale cotée `0`) ; l'échec du soir tient à l'absence de `Barry` et à l'entame sécurisée de Leicester (fiche reverse §4-5), pas à un double comptage.
- **Les coups de pied arrêtés se nomment dès la section 1** : plusieurs buts décisifs de la soirée relèvent d'origines arrêtées au brut — `ThrowInSetPiece` à Abu Qair (`50e`, poteau puis but reconstitués), `FromCorner`/`FreeKick` à Ghazl (`11e`/`15e`, qui fixent la pause `1 - 1` sans décider du vainqueur, le but de la victoire de `Zizo` à la `69e` étant classé `RegularPlay`), `SetPiece` à Al-Faisaly (`74e`, alors que le receveur menait déjà `2 - 1`) — les lire en conversion de jeu courant fausse le diagnostic de finition des deux côtés.

Aucune piste n'est promue ni retirée sur cette campagne de `8` matchs : les observations sont consignées pour la capitalisation centrale après les `110` matchs. Le cache des pages de cette campagne sera supprimé après la relecture finale de cette synthèse (zéro défaut exigé), selon la règle de purge par campagne close.

[Muse Ember 1.1 Free — OpenCode]
