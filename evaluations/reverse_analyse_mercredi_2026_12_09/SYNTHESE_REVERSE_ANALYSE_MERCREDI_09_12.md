# Synthèse Reverse-Analyse — Mercredi 09/12/2026, refonte (`22` fiches)

- **Campagne** : les `22` fiches pré-match avec fiche du mercredi `09/12/2026` (`evaluations/mercredi_2026_12_09_prematch_v3/`) confrontées aux résultats réels des pages publiques FotMob relues le `12/12/2026` (Branche A pure, `0` cote).
- **Fiches reverse** : une fiche par match dans ce dossier (`NN_reverse_<slug>.md`), en `3` lots (`_resume_batch1.json` à `_resume_batch3.json`). Cette refonte remplace le document regroupé court du `10/12/2026` (`REVERSE_ANALYSE_2026_12_09.md`), conservé dans ce dossier comme archive de l'ancien format et jamais cité comme source par les fiches : sur les fiches `23` et `24`, les dossiers donnent des scores finaux avec des buts après la pause (`2 - 2`, `2 - 0`) là où l'ancien relevé affichait `0 - 0` sans métriques, et sur la fiche `03`, les six buts du match tombent tous en première période au brut (minutes `2'` à `45+3'`), soit une pause à `2 - 4`.
- **Dossiers de travail** : `dossiers/<slug>_dossier_reverse.md` (prédit contre réel ligne à ligne, régénérés avec `goalDescription` et situations des tirs buteurs), `data_previsions/predictions.json`, `data_resultats/`, et l'agrégat automatique [`agregat_campagne.md`](data_previsions/agregat_campagne.md), régénéré après corrections.
- **Double-Aveugle** : `0` cote lue ou citée dans cette campagne.
- **Limite honnête à garder en tête** : les fiches pré-match ont été écrites avant `H-1`, sur compositions attendues. Plusieurs écarts viennent d'un onze réel différent de celui analysé (gardien réel de Santa Fe lu sur la feuille du soir, `Bandinelli` absent du onze et du banc d'Empoli au dossier alors qu'il était annoncé titulaire, `Goffi` et `Marconi` sur les bancs de Lille et d'Entella sans entrer alors qu'ils étaient annoncés titulaires). Aucun compte rendu de presse n'est cité dans les dossiers : les récits reposent sur les statistiques, le déroulé et les situations de tirs des pages et données brutes.
- **Relecture indépendante (Verrou 3)** : boucle de relecteurs neufs jusqu'à zéro défaut sur les fiches — tour 1 : `44` défauts, tour 2 : `8`, tour 3 : `9`, tour 4 : `7`, tour 5 : `13`, tour 6 : `2`, tour 7 : `11`, tour 8 : `9`, tour 9 : `6`, tour 10 : `7`, tour 11 : **`AUCUN DÉFAUT`** (rapports dans `.GCC/branches/verrou3_reverse110/mercredi09_tour*.md`). Les premiers tours ont surtout relevé des penaltys et coups de pied arrêtés jamais nommés par les fiches écrites depuis les dossiers d'origine, qui ne remontaient ni `goalDescription` ni les situations de tirs — les dossiers ont été régénérés avec ces champs avant les corrections des tours suivants, et les relectures ont ensuite porté sur des résidus de formulation (mécanismes affirmés sans source, verdicts rendus sur des conditions de score jamais réalisées).

---

## 1. Les chiffres de la campagne

| Mesure | Résultat | Base de comparaison |
|---|---:|---|
| Événement principal réussi | **`14 / 22` (`63,6 %`)** | Note B moyenne des événements engagés : ~`7,4 / 10` sur les causes citées |
| Score final exact | **`3 / 22` (`13,6 %`)** | `#04` Dortmund `2 - 1`, `#08` PSV `1 - 1`, `#21` Zamalek `1 - 1` |
| Score à la pause exact | **`3 / 22` (`13,6 %`)** | `#02`, `#08`, `#17` |
| Issue finale (`1 / N / 2`) juste | **`8 / 22` (`36,4 %`)** | Fréquence habituelle ([`methode/03` §2 bis.4](../../methode/03_synthese_et_rendu.md), `1 789` matchs) : domicile `44 %`, extérieur `31 %` |
| Issue à la pause juste | **`5 / 22` (`22,7 %`)** | — |
| `MT / Fin` juste | **`4 / 22` (`18,2 %`)** | Au comptage de l'agrégat automatique (premier code listé) |
| `1re MT / 2e MT` juste | **`1 / 22` (`4,5 %`)** | Au comptage de l'agrégat automatique |
| Buts annoncés au total | **`58` contre `60` réels** | Écart final d'un seul but (somme des écarts par équipe égale à `1` : un camp exact, l'autre décalé d'un but — `#05`, `#16`, `#17`, `#18`, `#24`) : `5 / 22` matchs |
| Erreur moyenne sur le score final | **`2,09` buts** | — |

**Ce que ça dit.** Les totaux sont bien lus au soir (`58` buts annoncés pour `60` réels, `14` événements sur `22`), mais ni les issues ni les scores ne suivent : `36,4 %` d'issues finales justes pour des événements choisis largement prudents (« ne perd pas », « marque au moins un but »), `1` seul découpage `1re MT / 2e MT` juste sur `22`, et `0` score final exact parmi les `12` matchs cités en Cause n°19. La campagne a lu les volumes sans lire les issues : les fiches savaient quelles équipes allaient produire, pas lesquelles allaient fermer l'entame, tenir un avantage ou convertir leurs rares occasions nettes — exactement le point faible des campagnes précédentes, ici mesuré sur `22` matchs.

## 2. Calibration de la Note B

| Palier annoncé | Réussites réelles | Fréquence habituelle moyenne des événements choisis |
|---|---:|---|
| `7.0–7.5 / 10` (lisible) | **`11 / 17` (`64,7 %`)** | `71 %` sur `15` matchs mesurables (regroupement `< 8,0` de l'agrégat, `12 / 19`) |
| `8.0+ / 10` (limpide) | **`2 / 3` (`66,7 %`)** | `70 %` sur `3` matchs mesurables |
| Hors palier littéral : `7,6` (#16, Réussite), `7,9` (#20, Échec) | **`1 / 2` (`50,0 %`)** | — |

Sur cette campagne, la réussite réelle passe **en dessous** de la fréquence habituelle moyenne des événements choisis aux deux paliers affichés : convention de comptage littérale, le palier `7,0–7,5 / 10` (bornes incluses, `11 / 17`, `64,7 %`) n'a pas de fréquence habituelle propre publiée ; c'est le regroupement `< 8,0` de l'agrégat (`12 / 19`, qui l'inclut avec #16 et #20) qui est comparé à `71 %` sur `15` matchs mesurables, et sa réussite réelle est de `63,2 %`. Les notes `7,6` (#16, Réussite) et `7,9` (#20, Échec) sont hors palier littéral `7,0–7,5` et hors palier `8,0+` : elles sont comptées à part dans le tableau (`1 / 2`) pour totaliser `22 / 22` matchs, sans créer de palier nouveau ; l'agrégat automatique, qui regroupe `< 8,0` (`12 / 19`), les inclut dans son regroupement `< 8,0`, d'où l'écart de surface entre `11 / 17` (palier littéral) et `12 / 19` (regroupement de l'agrégat). L'échantillon reste petit (`22` matchs) pour conclure seul, mais la direction est nette et convergente avec les Causes n°19 et n°17 déjà mesurées les `04/12`, `06/12` et `07/12` : la note surévalue les habitudes converties en mécanismes.

## 3. Match par match

| # | Match | Prédiction (Note B) | Réel | Verdict |
|---|---|---|---|---|
| `01` | Betis–Como | Les deux marquent (`7,2`) | `0 - 0` (MT `0 - 0`) | Échec |
| `02` | Slovan–Shakhtar | Shakhtar ne perd pas (`7,1`) | `0 - 3` (MT `0 - 1`) | Réussite |
| `03` | Arsenal–Real | Real marque au moins `1` but (`7,4`) | `2 - 4` (MT `2 - 4`) | Réussite |
| `04` | Dortmund–Inter | Inter marque au moins `1` but (`7,5`) | `2 - 1` (MT `0 - 1`) | Réussite |
| `05` | LASK–Fenerbahçe | Plus de `2,5` buts (`7,0`) | `2 - 2` (MT `0 - 1`) | Réussite |
| `06` | Lens–Bodø/Glimt | Bodø marque au moins `1` but (`8,0`) | `4 - 0` (MT `2 - 0`) | Échec |
| `07` | Liverpool–Porto | Plus de `2,5` buts (`7,0`) | `1 - 2` (MT `0 - 0`) | Réussite |
| `08` | PSV–Atlético | Atlético marque au moins `1` but (`7,0`) | `1 - 1` (MT `0 - 1`) | Réussite |
| `09` | Stuttgart–Lille | Stuttgart ne perd pas (`7,5`) | `0 - 1` (MT `0 - 1`) | Échec |
| `10` | Derby–Bristol | Bristol marque au moins `1` but (`7,3`) | `3 - 0` (MT `1 - 0`) | Échec |
| `11` | Lincoln–Stoke | Stoke marque au moins `1` but (`7,5`) | `2 - 0` (MT `2 - 0`) | Échec |
| `14` | Verona–Avellino | Verona ne perd pas (`7,0`) | `1 - 0` (MT `1 - 0`) | Réussite |
| `15` | Arezzo–Cesena | Plus de `1,5` buts (`7,0`) | `2 - 1` (MT `1 - 1`) | Réussite |
| `16` | Catanzaro–Entella | Catanzaro marque au moins `1` but (`7,6`) | `3 - 1` (MT `0 - 0`) | Réussite |
| `17` | Empoli–Südtirol | Plus de `1,5` buts (`7,3`) | `0 - 2` (MT `0 - 0`) | Réussite |
| `18` | Palermo–Cremonese | Palermo ne perd pas (`8,0`) | `2 - 2` (MT `1 - 1`) | Réussite |
| `19` | Rayo–Athletic | Rayo marque au moins `1` but (`7,4`) | `0 - 5` (MT `0 - 2`) | Échec |
| `20` | Granada–Tenerife | Granada marque au moins `1` but (`7,9`) | `0 - 2` (MT `0 - 1`) | Échec |
| `21` | Zamalek–Al Masry | Al Masry marque au moins `1` but (`7,0`) | `1 - 1` (MT `1 - 1`) | Réussite |
| `22` | Modern Sport–El Qanah | Modern Sport marque au moins `1` but (`7,4`) | `0 - 0` (MT `0 - 0`) | Échec |
| `23` | Nacional–Once Caldas | Nacional ne perd pas (`8,0`) | `2 - 2` (MT `0 - 0`) | Réussite |
| `24` | Santa Fe–Medellín | Santa Fe marque au moins `1` but (`7,5`) | `2 - 0` (MT `0 - 0`) | Réussite |

## 4. Les causes, croisées avec les chiffres

| Cause | Matchs | Événements `R / E` | Lecture |
|---|---:|---:|---|
| `n°19` habitude prise pour un mécanisme | **`12`** | `4 / 8` | La plus citée et la plus coûteuse de la soirée : les habitudes de surface payées au prix fort (Bristol qui « poussera » mené, Stoke qui marque dehors, Rayo qui marque chez lui, Palermo qui gagne ses `7` réceptions à domicile) tombent dans les deux tiers des cas, avec `0` score exact sur les `12`. |
| `n°3` siège sans finition | `12` | `5 / 7` | Deuxième poche de l'échec : convertir le volume en buts attendus sans vérifier qui finit ni qui garde en face (Liverpool–Porto, fiche `07` : deux buts portuais lus en transitions alors qu'un seul est classé `FastBreak` au brut, l'autre en `RegularPlay`). |
| `n°12` mi-temps additionnées sans rétroaction | `11` | `11 / 0` | Citée sur `11` événements, tous réussis (`11/11` événements cités réussis), mais `3` réussites ne la citent pas (`#04`, `#17`, `#24`), et sur `2` des `3` scores exacts : lire ce que le score de pause change à la seconde période est le ressort qui a le mieux tenu de la soirée. |
| `n°5` soirée du gardien | `6` | `2 / 4` | Les gardiens en surrégime annoncés ont cédé dans la majorité des cas cités (`Del Frate` subit `8` tirs dont `2` cadrés sans encaisser avant la pause à Catanzaro, puis concède les `3` buts après le repos ; `Audero` dans le `0 - 5` du Rayo). |
| `n°2` feuille officielle / listes figées | `3` | `2 / 1` | Écarts de feuille officielle lus en §2 des trois fiches comptées : gardien annoncé remplacé au banc à Arezzo (#15, `Seculin` titulaire, `Nunziante` sur le banc), créateur annoncé titulaire retrouvé remplaçant à Granada (#20, `Gumbau` remplaçant jusqu'à la `57e`), absents annoncés bien absents à Medellín (#23, `Morelos`, `Campuzano`, `Cabrera`, `Cardona` hors feuille). |

**Pistes jugées trompeuses** sur cette campagne (depuis les tableaux de section 6 des fiches) : Piste `29` (`16` matchs, événements `8` réussites / `8` échecs), Piste `13` (`11` matchs, `4 / 7`), Piste `21b` (`9` matchs, `3 / 6`), Piste `24` (`6` matchs, `5 / 1`), Piste `1` (`4` matchs, `0 / 4`). La Piste `29` reste le point le plus coûteux : son étiquette de régime lue sur la série ne tient que si le moteur du verrou ou du sprint est écrit et vérifié sur le onze du soir — les tours de relecture ont dû la recadrer fiche par fiche.

## 5. Ce que cette campagne change

- **Nommer l'origine de chaque but avant de le lire** : sur les `22` matchs, les penaltys marqués (`04`, `08`, `15`) et manqués (`18`, `24`) et les coups de pied arrêtés (`02`, `03`, `11`, `19`, `23`) ont dû être restitués depuis le brut aux premiers tours, parce que les dossiers d'origine ne remontaient ni `goalDescription` ni les situations de tirs. Un but sur coup de pied arrêté ou sur penalty ne prouve ni un volume de jeu courant ni une faillite de finition : il se nomme d'abord, se compte à part, et son action au-delà de l'origine reste « non tranchée » quand aucune source ne la décrit.
- **Une condition de score non réalisée ne se juge pas** : quand le score qui déclenchait les Pistes `36` et `19` (mené à la pause, menant après le repos) ne s'est jamais présenté, le volet concerné est ramené à « Rien à juger » — sans effacer l'autre volet quand il s'est réalisé : en `#06` et `#17`, le verdict Piste `19` ne tient que sur le volet « mené » réalisé (Bodø mené, Empoli mené), l'autre volet (« mené » jamais réalisé pour Lens et Südtirol) étant « Rien à juger » — juger la piste sur le déroulé réel sans sa condition, c'est réécrire l'annonce avec le résultat.
- **Les variantes se restituent avec leur condition figée exacte** : à Empoli, les deux couples annoncés (corps `0 - 1` → `1 - 2`, TL;DR `0 - 0` → `1 - 2`) supposaient tous deux un but empolais après la pause ; les fondre en un seul découpage a produit `0 - 2` en seconde période là où les deux couples donnent `1 - 1` ou `1 - 2`. Chaque variante se cite avec ses deux scores et sa condition, jamais résumée de mémoire.

Aucune piste n'est promue ni retirée sur cette campagne : les observations sont consignées pour la capitalisation centrale après les `110` matchs. Le cache des pages de cette campagne sera supprimé après la relecture finale de cette synthèse (zéro défaut exigé), selon la règle de purge par campagne close ; l'ancien document regroupé du `10/12/2026` reste en archive dans ce dossier, hors périmètre des fiches refaites.

[Muse Ember 1.1 Free — OpenCode]
