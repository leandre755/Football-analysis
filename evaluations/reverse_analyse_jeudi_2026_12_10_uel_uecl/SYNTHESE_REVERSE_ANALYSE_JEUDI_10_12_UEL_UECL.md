# Synthèse Reverse-Analyse — Jeudi 10/12/2026, coupes européennes UEL + UECL (`35` fiches)

- **Campagne** : les `35` fiches pré-match du jeudi `10/12/2026` (`evaluations/jeudi_2026_12_10_uel_uecl_prematch_v3/`, `16` Ligue Europa + `19` Ligue Conférence) confrontées aux résultats réels des pages publiques FotMob relues les `12`–`13/12/2026` (Branche A pure, `0` cote).
- **Fiches reverse** : une fiche par match dans ce dossier (`NN_reverse_<slug>.md`), en `4` lots (`_resume_batch_uel1.json`, `_resume_batch_uel2.json`, `_resume_batch_uecl1.json`, `_resume_batch_uecl2.json`). Tous les matchs ont été joués : aucun report dans cette campagne.
- **Dossiers de travail** : `dossiers/<slug>_dossier_reverse.md` (prédit contre réel ligne à ligne, régénérés avec `goalDescription` et situations des tirs buteurs), `data_previsions/predictions.json`, `data_resultats/` et l'agrégat automatique [`agregat_campagne.md`](data_previsions/agregat_campagne.md), régénéré après les derniers correctifs.
- **Double-Aveugle** : `0` cote lue ou citée dans cette campagne.
- **Conventions de comptage** : `MT / Fin` et les issues par mi-temps sont comptés par l'agrégat selon le premier code listé (et dérivés des scores annoncés quand le `MT / Fin` n'était pas annoncé) ; les fiches peuvent annoncer « une des deux annonces ». « Écart final d'un seul but » = somme des écarts par équipe égale à `1`. Les paliers de note de l'agrégat sont des regroupements par décennie (`6,x` sous `6.0–6.5`, `7,x` sous `7.0–7.5`, `8,x` sous `8.0+`), pas des bornes littérales. L'erreur moyenne sur le score final se calcule sur les matchs ayant un score final annoncé: `74` écarts cumulés sur `34` matchs (la fiche Ararat-Armenia–NEC est en `Sans prédiction`, sans score final annoncé), soit `2,18` ; elle n'inclut pas ce match non prédit.
- **Statut de clôture, honnête** : le plafond de `5` tours décidé par le mainteneur est atteint pour les deux volets (Ligue Europa au tour `29`, Ligue Conférence au tour `16`). Les rapports sont conservés dans `.GCC/branches/verrou3_reverse110/` (`uel_tour29.md`, `uecl_tour16.md` pour les derniers tours complets). Les défauts listés au dernier tour de chacun ont été corrigés, mais ils n'ont pas été re-relus par un tour vierge après correction : la campagne n'est **pas** présentée comme validée à zéro défaut final, et ses caches ne sont pas purgés tant qu'un zéro défaut final manque.

---

## 1. Les chiffres de la campagne

| Mesure | Résultat | Base de comparaison |
|---|---:|---|
| Événement principal réussi | **`25 / 34` (`73,5 %`)**, plus `1` partiel et `8` échecs | `1` fiche en Sans prédiction (Ararat-Armenia–NEC, bloquée côté receveur) |
| Score final exact | **`2 / 35` (`5,7 %`)** | Aucun repère pratique : deux matchs seulement |
| Score à la pause exact | **`12 / 35` (`34,3 %`)** | — |
| Issue finale (`1 / N / 2`) juste | **`15 / 35` (`42,9 %`)** | Fréquence habituelle ([`methode/03` §2 bis.4](../../methode/03_synthese_et_rendu.md), `1 789` matchs) : domicile `44 %`, extérieur `31 %` |
| Issue à la pause juste | **`18 / 35` (`51,4 %`)** | — |
| `MT / Fin` juste | **`7 / 35` (`20,0 %`)** | Au comptage de l'agrégat automatique |
| `1re MT / 2e MT` juste | **`7 / 35` (`20,0 %`)** | Au comptage de l'agrégat automatique |
| Buts annoncés au total | **`86` contre `119` réels** | Écart final d'un seul but : `10 / 35` matchs |
| Erreur moyenne sur le score final | **`2,18` buts** | Somme des écarts par équipe `74` sur `34` matchs |

**Ce que ça dit.** Les événements causaux réussissent nettement (`73,5 %`), mais le score est presque constamment sous-évalué : `86` buts annoncés pour `119` réels, soit `33` buts manquants, et seulement `2` scores exacts sur `35`. La lecture de l'entame est la plus solide (`12` pauses exactes, `51,4 %` d'issues justes à la pause), pour seulement `20 %` de `MT / Fin` justes : c'est la seconde période et l'enchaînement entre les deux mi-temps qui échappent le plus, comme dans les campagnes précédentes. Les événements prudent (« X marque », « moins de N buts ») réussissent souvent sans que le scénario global suive.

## 2. Calibration de la Note B

| Palier annoncé | Réussites réelles | Fréquence habituelle moyenne des événements choisis |
|---|---:|---|
| `6.0–6.5 / 10` (piégeux) | **`8 / 12` (`66,7 %`)** | `63 %` sur `10` matchs mesurables |
| `7.0–7.5 / 10` (lisible) | **`17 / 21` (`81,0 %`)** | `72 %` sur `18` matchs mesurables |
| `8.0+ / 10` (limpide) | **`0 / 1` (`0 %`)** | `79 %` sur `1` match mesurable |

Contrairement aux campagnes domestiques, ici le palier `7.0–7.5` fait mieux que sa fréquence habituelle (`81 %` contre `72 %`) et le palier `6.0–6.5` à peine mieux (`66,7 %` contre `63 %`) : la note intermédiaire a plutôt bien trié cette fois. Le seul match du palier `8.0+` a échoué (KuPS–CSKA Sofia `8,3` : `au moins 2 buts` annoncé, `0 - 1` réel) : la note n'a pas protégé, et un unique match ne permet aucune conclusion sur ce palier. La Cause n°19 (habitude prise pour un mécanisme) reste la plus citée avec `17` matchs à parts égales (`9` réussites / `8` échecs) : la note et la cause invoquée ne décident pas seules de l'issue.

## 3. Match par match

| # | Match (compétition) | Prédiction (Note B) | Réel | Verdict |
|---|---|---|---|---|
| `01` | AZ Alkmaar–Sturm Graz (UEL) | prédiction causale (`7,0`) | `1 - 0` (MT `0 - 0`) | Réussite |
| `02` | Anderlecht–Hoffenheim (UEL) | prédiction causale (`6,7`) | `1 - 4` (MT `0 - 3`) | Réussite formelle |
| `02` | København–Lugano (UECL) | les deux marquent (`6,8`) | `1 - 1` (MT `1 - 1`) | Réussite |
| `03` | Ararat-Armenia–NEC (UECL) | `Sans prédiction` (`3,0`) | `2 - 3` (MT `2 - 1`) | Sans prédiction |
| `03` | Getafe–Escaldes (UECL) | Getafe ≥ 2 buts (`6,5`) | `4 - 1` (MT `0 - 1`) | Réussite |
| `04` | Hapoel Beer Sheva–Juventus (UEL) | Juventus marque (`7,1`) | `1 - 5` (MT `0 - 3`) | Réussite |
| `04` | Iberia 1999–Crvena Zvezda (UECL) | ≤ 3 buts dans le match (`7,0`) | `0 - 1` (MT `0 - 0`) | Réussite |
| `05` | Jagiellonia–Crystal Palace (UEL) | Palace marque (`7,4`) | `2 - 2` (MT `2 - 1`) | Réussite |
| `05` | KuPS–CSKA Sofia (UECL) | au moins 2 buts (`8,3`) | `0 - 1` (MT `0 - 1`) | Échec |
| `06` | Lincoln–Midtjylland (UECL) | prédiction causale (`7,0`) | `0 - 4` (MT `0 - 1`) | Réussite |
| `06` | Marseille–Celta Vigo (UEL) | prédiction causale (`7,0`) | `1 - 1` (MT `0 - 0`) | Réussite |
| `07` | Celje–Olympiacos (UEL) | prédiction causale (`7,0`) | `1 - 1` (MT `1 - 0`) | Réussite |
| `07` | Riga–Atalanta (UECL) | Atalanta marque (`7,0`) | `1 - 6` (MT `0 - 2`) | Partiel |
| `08` | Omonia–Celtic (UEL) | prédiction causale (`6,5`) | `2 - 3` (MT `2 - 1`) | Réussite |
| `08` | Freiburg–Panathinaikos (UECL) | les deux marquent (`7,0`) | `2 - 1` (MT `0 - 1`) | Réussite |
| `09` | Brann–Braga (UECL) | ≤ 3 buts (`6,8`) | `1 - 0` (MT `0 - 0`) | Réussite |
| `09` | Rennes–Dinamo Zagreb (UEL) | prédiction causale (`7,5`) | `2 - 1` (MT `0 - 1`) | Réussite |
| `10` | Milan–Sunderland (UEL) | prédiction causale (`7,0`) | `3 - 0` (MT `3 - 0`) | Réussite |
| `10` | Trabzonspor–Jablonec (UECL) | au moins 2 buts (`7,4`) | `2 - 0` (MT `1 - 0`) | Réussite |
| `11` | Bournemouth–Plzeň (UEL) | prédiction causale (`6,5`) | `2 - 3` (MT `2 - 1`) | Réussite |
| `11` | AGF–Twente (UECL) | prédiction causale (`7,2`) | `1 - 0` (MT `0 - 0`) | Échec |
| `12` | Leverkusen–Beşiktaş (UEL) | prédiction causale (`7,5`) | `4 - 0` (MT `1 - 0`) | Réussite |
| `12` | Brighton–Monaco (UECL) | plus de corners que Monaco (`7,5`) | `2 - 2` (MT `1 - 0`) | Réussite |
| `13` | Benfica–OFI Crete (UEL) | prédiction causale (`6,0`) | `6 - 1` (MT `3 - 0`) | Réussite |
| `13` | Egnatia–Kauno Žalgiris (UECL) | Egnatia ne perd pas (`7,8`) | `3 - 1` (MT `1 - 0`) | Réussite |
| `14` | Thun–Gent (UECL) | Thun ≥ 1 but (`7,0`) | `2 - 3` (MT `2 - 2`) | Réussite |
| `14` | Lech Poznań–Ferencváros (UEL) | prédiction causale (`7,5`) | `2 - 1` (MT `1 - 1`) | Réussite |
| `15` | Hajduk Split–Nordsjælland (UECL) | Hajduk ne perd pas (`7,0`) | `0 - 4` (MT `0 - 2`) | Échec |
| `15` | Levski Sofia–Lillestrøm (UEL) | prédiction causale (`6,5`) | `3 - 3` (MT `1 - 1`) | Échec |
| `16` | Hearts–Borac Banja Luka (UECL) | les deux marquent (`6,5`) | `1 - 0` (MT `0 - 0`) | Échec |
| `16` | Lyon–Union St.Gilloise (UEL) | au moins 2 buts (`7,5`) | `2 - 2` (MT `1 - 1`) | Réussite |
| `17` | Mjällby–Pafos (UECL) | Mjällby gagne (`6,0`) | `0 - 1` (MT `0 - 1`) | Échec |
| `17` | Salzburg–Sparta Prague (UEL) | Salzburg marque en 2e MT (`7,0`) | `1 - 0` (MT `1 - 0`) | Échec |
| `18` | Real Sociedad–Torreense (UECL) | prédiction causale (`6,2`) | `3 - 2` (MT `0 - 1`) | Réussite |
| `18` | St.Truiden–Ajax (UECL) | les deux marquent (`6,5`) | `2 - 0` (MT `0 - 0`) | Échec |

## 4. Les causes, croisées avec les chiffres

| Cause | Matchs | Événements `R / E` | Lecture |
|---|---:|---:|---|
| `n°19` habitude prise pour un mécanisme | **`17`** | `9 / 8` | La plus citée, à parts égales : citer une habitude sans son moteur ne suffit ni à réussir ni à échouer seul. |
| `n°3` siège sans finition | `10` | `6 / 4` | Deuxième poche : convertir le volume en buts attendus sans vérifier qui finit ni qui garde en face (Mjällby `0 - 1`, St.Truiden `2 - 0` contre Ajax). |
| `n°2` feuille officielle / listes figées | `9` | `6 / 2` | Les écarts de feuille (annoncé titulaire retrouvé entrant ou au banc) expliquent une partie des bascules. |
| `n°5` soirée du gardien | `9` | `4 / 4` | Les gardiens en surrégime annoncés ont tenu une fois sur deux. |
| `n°12` mi-temps additionnées sans rétroaction | `7` | `7 / 0` | Le mieux tenu des causes fréquentes : lire ce que le score de pause change à la seconde période a payé à chaque citation. |
| `n°13` régimes propres de la 1re MT | `6` | `3 / 2` | Mitigé sur ce lot européen. |
| `n°10` série brute sans pondérer la force des adversaires | `6` | `3 / 3` | Mitigé. |
| `n°1` lecture hémiplégique des distributions | `5` | `5 / 0` | Cinq réussites : la symétrie domicile-extérieur par mi-temps lue avec le régime propre de chaque période a porté. |

**Pistes jugées trompeuses** sur cette campagne (depuis les tableaux de section 6 des fiches, les `15` pistes comptées : Piste `13` (`15` matchs, `7` réussites / `7` échecs), Piste `29` (`12`, `6 / 5`), Piste `21b` (`8`, `6 / 1`), Piste `8` (`7`, `6 / 1`), Piste `12` (`5`, `5 / 0`), Piste `21a` (`4`, `3 / 1`), Piste `36` (`4`, `2 / 2`), Piste `1` (`3`, `2 / 1`), Piste `11` (`3`, `3 / 0`), Piste `34` (`3`, `1 / 2`), Piste `19` (`2`, `1 / 1`), Piste `33` (`2`, `1 / 1`), Piste `31` (`2`, `1 / 0`), Piste `24` (`2`, `1 / 1`), Piste `20` (`1`, `1 / 0`). Les plus coûteuses en échecs : la `29` (`5` échecs) et la `13` (`7` échecs). La Piste `12` (rebond conditionné aux finisseurs présents) réussit `5 / 5` : ses conditions écrites ont tenu.

## 5. Ce que cette campagne change

- **Aucune piste promue ni retirée** : les observations sont consignées pour la capitalisation centrale (promotion seulement sur Double Preuve complète ; retrait soumis à l'accord du mainteneur).
- **Un but se nomme par son origine avant d'être lu** : sur les `35` matchs, penaltys (marqués et manqués), corners, coups de pied arrêtés, contres et contre-son-camp ont été restitués depuis le brut à des tours nombreux où les récits les comptaient en jeu courant. La convention d'écriture est désormais imposée dans [`methode/03`](../../methode/03_synthese_et_rendu.md) §3 et l'erreur récurrente consignée dans [`methode/07`](../../methode/07_index_erreurs_predictions.md).
- **Une fenêtre n'existe que si le brut la découpe** : les totaux de mi-temps prêtés à la séquence après un but, une exclusion ou une entrée ont été repris à chaque tour ; la carte des tirs minutée tranche, et ce qui n'est pas isolable se dit mot pour mot.
- **Un volet ne se juge que sous sa condition annoncée** : les Pistes `19` et `36` ont dû être scindées à chaque tour (état **et** période du score annoncés), et un volet annoncé « inconnu » au pré-match ne porte aucun verdict.
- **Les statuts de feuille se lisent dans un vocabulaire fermé** : quatre statuts seulement, chaque joueur annoncé retrouvé avec le sien et le même repris dans chaque cellule qui en dépend.
- **Une donnée présente au brut ne peut pas être déclarée absente** : les passes réussies par mi-temps, les arrêts des gardiens et la carte des tirs sont lus avant tout « le dossier ne donne pas ».

Le cache des pages de cette campagne est conservé : la règle de purge exige un zéro défaut final que la campagne n'a pas obtenu dans son plafond de tours.

[SubQ Savant 1.4 Free — OpenCode]
