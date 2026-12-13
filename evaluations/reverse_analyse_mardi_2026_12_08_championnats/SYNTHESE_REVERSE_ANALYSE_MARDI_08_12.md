# Synthèse Reverse-Analyse — Mardi 08/12/2026 championnats (`17` fiches)

- **Campagne** : les `17` fiches pré-match du mardi `08/12/2026` (`evaluations/mardi_2026_12_08_prematch_v3/`) confrontées aux résultats réels des pages publiques FotMob relues le `12/12/2026` (Branche A pure, `0` cote).
- **Fiches reverse** : une fiche par match dans ce dossier (`NN_reverse_<slug>.md`), en `2` lots (`_resume_batch1.json`, `_resume_batch2.json`). Une seule fiche sans match joué : Orlando Pirates–Stellenbosch, reporté, traité en `Sans prédiction` : scores réels `null`, aucune leçon sportive inventée (les scores annoncés du pré-match restent lisibles dans son JSON).
- **Dossiers de travail** : `dossiers/<slug>_dossier_reverse.md` (prédit contre réel ligne à ligne, régénérés avec `goalDescription` et situations des tirs buteurs), `data_previsions/predictions.json`, `data_resultats/`, et l'agrégat automatique [`agregat_campagne.md`](data_previsions/agregat_campagne.md), régénéré après la clôture des fiches.
- **Double-Aveugle** : `0` cote lue ou citée dans cette campagne.
- **Conventions de comptage** : `MT / Fin` et l'issue finale peuvent différer entre l'agrégat automatique (premier code listé) et les fiches (« une des deux annonces »). « Écart final d'un seul but » = somme des écarts par équipe égale à `1` (un camp exact, l'autre décalé d'un but). Les paliers de note de l'agrégat sont des regroupements par décennie (`6,x` sous `6.0–6.5`, `7,x` sous `7.0–7.5`, `8,x` sous `8.0+`), pas des bornes littérales. La fréquence habituelle affichée par l'agrégat pour le palier `6.0–6.5` (`25 %`) est le complément d'un événement « marque », pas la fréquence des événements négatifs réellement choisis (la fiche 14 écrit `53 %`, et `62 %` est la fréquence du pré-match de la 19, soit `57,5 %` en moyenne) : elle est écartée ici et à revoir à la capitalisation.
- **Relecture indépendante (Verrou 3)** : boucle de relecteurs neufs jusqu'à zéro défaut sur les fiches — tour final après corrections successives de comptabilité des pistes, statuts de feuille, paires domicile-extérieur, fenêtres minutées et origines de buts ; le tour `30` rend **`AUCUN DÉFAUT`** (rapport `.GCC/branches/verrou3_reverse110/mardi08champ_tour30.md`). La règle d'écriture stricte établie pendant la boucle (paires toujours `<domicile> - <extérieur>` avec camps nommés, fenêtres seulement découpées à la minute au brut, statuts de joueurs au vocabulaire fermé) est inscrite dans [`methode/03`](../../methode/03_synthese_et_rendu.md) §3 et dans [`methode/07`](../../methode/07_index_erreurs_predictions.md) comme famille d'erreur récurrente.

---

## 1. Les chiffres de la campagne

| Mesure | Résultat | Base de comparaison |
|---|---:|---|
| Événement principal réussi | **`11 / 16` (`68,8 %`)** | Note B moyenne des événements engagés : ~`7,6 / 10` (`121,2 / 16`) |
| Score final exact | **`0 / 16`** | Aucun match |
| Score à la pause exact | **`4 / 16` (`25,0 %`)** | Blackburn–Norwich, West Brom–Cardiff, West Ham–Boro, Ceramica–Al Mokawloon |
| Issue finale (`1 / N / 2`) juste | **`5 / 16` (`31,2 %`)** | Fréquence habituelle ([`methode/03` §2 bis.4](../../methode/03_synthese_et_rendu.md), `1 789` matchs) : domicile `44 %`, extérieur `31 %` |
| Issue à la pause juste | **`7 / 16` (`43,8 %`)** | — |
| `MT / Fin` juste | **`2 / 16` (`12,5 %`)** | Au comptage de l'agrégat automatique (premier code listé) |
| `1re MT / 2e MT` juste | **`1 / 16` (`6,2 %`)** | Au comptage de l'agrégat automatique |
| Buts annoncés au total | **`40` contre `46` réels** | Écart final d'un seul but : `7 / 16` matchs |
| Erreur moyenne sur le score final | **`1,88` buts** | Somme des écarts par équipe `30` sur `16` matchs |

**Ce que ça dit.** Les événements causaux réussissent (`11` sur `16`), mais ils sont presque tous d'un type prudent (« X marque », « X ne marque pas plus d'un but ») : aucun score final n'est exact sur `16`, `31 %` d'issues finales justes seulement, et `1` seul découpage par mi-temps juste. C'est la même signature que les campagnes précédentes : les fiches savent qu'une équipe va produire, pas comment le score se referme ou se renverse. Le `4 / 16` de pauses exactes (contre `0 / 16` de finaux) montre que la lecture de l'entame est le point relativement le plus solide ; la seconde période reste ce qui échappe le plus.

## 2. Calibration de la Note B

| Palier annoncé | Réussites réelles | Fréquence habituelle moyenne des événements choisis |
|---|---:|---|
| `6.0-6.5 / 10` (piégeux) | **`2 / 2` (`100 %`)** | `57,5 %` (fiches ; le `25 %` de l'agrégat est écarté, voir conventions) |
| `7.0–7.5 / 10` (lisible) | **`6 / 11` (`54,5 %`)** | `71 %` sur `11` matchs mesurables |
| `8.0+ / 10` (limpide) | **`3 / 3` (`100 %`)** | `78 %` sur `3` matchs mesurables |

Sur cette campagne, le palier `7.0–7.5` réussit moins (`54,5 %`) que la fréquence habituelle de ses événements (`71 %`) : les notes y promettaient des événements déjà fréquents par nature, et le soir a fait moins bien que cette nature. À l'inverse, les paliers `6.0–6.5` et `8.0+` font mieux que leur fréquence habituelle (`2 / 2` et `3 / 3`), mais sur `2` et `3` matchs seulement, ce qui ne permet pas de conclure seul. La lecture cohérente avec les Causes n°19 et n°17 déjà mesurées dans les autres campagnes : la note ne prédit pas la réussite, c'est le mécanisme du match qui décide, et un petit échantillon par palier ne suffit pas à retourner un palier.

## 3. Match par match

| # | Match | Prédiction (Note B) | Réel | Verdict |
|---|---|---|---|---|
| `01` | Blackburn–Norwich | Norwich marque (`7,9`) | `2 - 2` (MT `0 - 1`) | Réussite |
| `02` | Millwall–Sheffield | Sheffield marque (`7,6`) | `2 - 2` (MT `1 - 0`) | Réussite |
| `03` | QPR–Wolves | QPR marque (`7,8`) | `0 - 1` (MT `0 - 0`) | Échec |
| `04` | Swansea–Bolton | Swansea marque (`8,1`) | `1 - 2` (MT `0 - 1`) | Réussite |
| `05` | West Brom–Cardiff | West Brom marque (`8,3`) | `1 - 1` (MT `1 - 0`) | Réussite |
| `06` | Wrexham–Charlton | Wrexham marque (`7,9`) | `2 - 0` (MT `0 - 0`) | Réussite |
| `07` | Birmingham–Watford | Birmingham marque (`8,2`) | `3 - 3` (MT `2 - 0`) | Réussite |
| `08` | West Ham–Boro | West Ham marque (`7,5`) | `0 - 2` (MT `0 - 1`) | Échec |
| `09` | Benevento–Padova | Padova ≤ 1 but (`7,2`) | `3 - 1` (MT `1 - 1`) | Réussite |
| `10` | Carrarese–Pisa | Pisa marque (`7,2`) | `2 - 0` (MT `0 - 0`) | Échec |
| `11` | Vicenza–Mantova | Mantova marque (`7,9`) | `1 - 4` (MT `0 - 4`) | Réussite |
| `12` | Ascoli–Juve Stabia | Ascoli marque (`7,8`) | `3 - 3` (MT `1 - 1`) | Réussite |
| `13` | Sampdoria–Modena | Modena marque (`7,5`) | `1 - 0` (MT `0 - 0`) | Échec |
| `14` | Tala'ea El Gaish–Wadi Degla | Tala'ea ≤ 1 but (`6,0`) | `1 - 1` (MT `1 - 1`) | Réussite |
| `16` | Ceramica–Al Mokawloon | Ceramica marque (`7,5`) | `0 - 0` (MT `0 - 0`) | Échec |
| `18` | Orlando Pirates–Stellenbosch | Reporté | non joué | Sans prédiction |
| `19` | Siwelele–Durban City | Durban ≤ 1 but (`6,8`) | `2 - 0` (MT `2 - 0`) | Réussite |

## 4. Les causes, croisées avec les chiffres

| Cause | Matchs | Événements `R / E` | Lecture |
|---|---:|---:|---|
| `n°19` habitude prise pour un mécanisme | **`6`** | `3 / 3` | La plus citée, à parts égales réussie et ratée : citer une habitude sans son moteur ne suffit ni à réussir ni à échouer seul, c'est le mécanisme vérifié du match qui tranche. |
| `n°12` mi-temps additionnées sans rétroaction | `5` | `4 / 1` | Deuxième meilleur taux : lire ce que le score de pause change à la seconde période a payé quatre fois sur cinq. |
| `n°13` régimes propres de la 1re MT | `4` | `4 / 0` | Le mieux tenu de la campagne : la lecture du piège optique d'entame a payé à chaque citation. |
| `n°3` siège sans finition | `4` | `1 / 3` | La plus coûteuse : convertir le volume en buts attendus sans vérifier qui finit ni qui garde en face (quatre matchs, trois échecs). |
| `n°2` feuille officielle / listes figées | `2` | `1 / 1` | Les écarts de feuille (absent retrouvé entrant, « Sûr » démenti) expliquent une partie des bascules. |
| `n°9` paresse d'ajustement à la mi-temps | `2` | `2 / 0` | La correction de mi-temps a porté. |
| `n°10` série brute sans pondérer la force des adversaires | `1` | `0 / 1` | Échec sur la seule série non pondérée citée. |
| `n°8` plafonnement prudent sans vérifier qui tient la défense | `1` | `1 / 0` | Le plafond a tenu sur ce match. |
| `n°7` variance d'exécution (rouges, penaltys, blessures) | `1` | `0 / 1` | Le fait de jeu a décidé contre l'annonce. |

**Pistes jugées trompeuses** sur cette campagne (depuis les tableaux de section 6 des fiches, les `15` pistes comptées : Piste `13` (`8` matchs, `6` réussites / `2` échecs), Piste `34` (`7`, `6 / 1`), Piste `29` (`5`, `2 / 3`), Piste `32` (`4`, `2 / 2`), Piste `21b` (`4`, `2 / 2`), Piste `7` (`4`, `4 / 0`), Piste `31` (`4`, `1 / 3`), Piste `19` (`3`, `2 / 1`), Piste `5` (`2`, `2 / 0`), Piste `36` (`2`, `1 / 1`), Piste `1` (`2`, `2 / 0`), Piste `12` (`2`, `1 / 1`), Piste `3` (`1`, `0 / 1`), Piste `16` (`1`, `1 / 0`), Piste `11` (`1`, `0 / 1`). Les plus coûteuses : la `29` et la `31`. Ces splits comptent les issues des événements ; sur les verdicts de §6, la Piste `13` est la plus jugée de la campagne avec un bilan majoritairement trompeur (`8` Trompeur, `4` À affiner, `0` Juste sur `12` jugements), et c'est la Piste `34` qui totalise le plus de jugements (`16` contre `12` pour la `13`).

## 5. Ce que cette campagne change

- **Aucune piste promue ni retirée** : les observations sont consignées pour la capitalisation centrale après les `110` matchs (promotion seulement sur Double Preuve complète ; retrait soumis à l'accord du mainteneur).
- **Écrire le score au moment de chaque fait dans l'ordre de l'affiche** : les tours de relecture ont repris plusieurs passages où une équipe était dite « devant `2 - 0` » alors que l'affiche se lit `0 - 2` domicile-extérieur, et où un but contre son camp ou une égalisation était daté au mauvais score. La convention est désormais imposée dans [`methode/03`](../../methode/03_synthese_et_rendu.md) §3.
- **Une fenêtre n'existe que si le brut la découpe** : plusieurs totaux de mi-temps avaient été prêtés à la seule période suivant un but, une exclusion ou une entrée. La carte des tirs minutée du brut permet de trancher à la minute, et ce qui n'est pas isolable se dit mot pour mot plutôt que de se prêter.
- **Les statuts de feuille se lisent dans un vocabulaire fermé** : quatre statuts seulement (`titulaire` avec sa sortie, `entrant à la X pour Y`, `banc sans entrer`, `absent des deux listes`), chaque joueur annoncé au pré-match retrouvé avec le sien et le même repris dans chaque cellule qui en dépend.
- **Comptabilité des pistes** : chaque piste annoncée une seule fois, jugée ou motivée, sans en-tête collectif, sans motif-jugement, sans double inscription ni renvoi nu.

Le cache des pages de cette campagne sera supprimé après la relecture finale de cette synthèse (zéro défaut exigé), selon la règle de purge par campagne close.

[SubQ Savant 1.4 Free — OpenCode]
