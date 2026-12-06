# Synthèse de reverse-analyse — vendredi `04/12/2026`

- **Périmètre** : les `31` matchs de la journée, tous terminés ; `29` matchs de championnat comptés et `2` matchs de coupe d'Angleterre (expérimentation, hors décompte).
- **Résultats** : pages publiques FotMob relevées après les matchs ([données brutes](data_postmatch/resultats_vendredi_04_12.json)).
- **Contenu** : prédictions, scores, compositions et note, puis les critères et les pistes jugés un par un (`6`).
- **Fiches d'avant-match** : [`vendredi_2026_12_04_prematch_v1`](../vendredi_2026_12_04_prematch_v1/SYNTHESE_PREMATCH_31_MATCHS_VENDREDI_04_12_2026.md). Analyse sportive seule : aucune cote, aucun conseil.

## 1. L'essentiel

- **La prédiction principale a réussi `19` fois sur `29` (`66 %`)**. Les mêmes événements arrivent d'habitude `64 %` du temps : sur `29` matchs, cet écart est trop petit pour dire que notre lecture a ajouté quelque chose.
- **La note annonçait `75 %` en moyenne.** Les notes de `8` et plus ont réussi `7` fois sur `11` (`64 %`), les notes de `7` à `7,5` `9` fois sur `15` (`60 %`), les notes sous `7` `3` fois sur `3`.
- **Aucun score final exact** (`0` sur `29`), `6` scores à la pause exacts.
- **Les pistes qui annonçaient la suite par mi-temps ou selon le score ont trompé plus souvent que les autres** (voir `6`).
- **Les scores annoncés étaient trop serrés** : `72` buts prévus contre `86` marqués.

## 2. Match par match

La colonne « habituel » est la fréquence ordinaire de l'événement prédit. La « boussole neutre » est la chance tirée des seuls buts attendus des matchs passés, sans aucun ajustement du jour. La colonne « nouveau départ » est le point de départ de la nouvelle règle de notation, recalculé après coup avec les seuls chiffres d'avant-match (milieu entre l'habitude et la boussole neutre).

| `#` | Match | Pause / Fin | Prédiction principale | Note B | Habituel | Nouveau départ | Résultat |
|:---:|---|---|---|:---:|:---:|:---:|---|
| `01` | [Sheffield United – West Ham United](01_reverse_sheffield_united_vs_west_ham.md) | `1 - 0` / `1 - 1` | West Ham marque après la pause | `7,0` | `52 %` | `57 %` | Réussie |
| `02` | [Wimborne Town – Bradford City](02_reverse_wimborne_town_vs_bradford.md) (coupe) | `0 - 1` / `0 - 2` | Bradford marque et peut gagner | `4,0` | — | — | « marque » réussie (hors décompte) |
| `03` | [Wycombe Wanderers – Milton Keynes Dons](03_reverse_wycombe_wanderers_vs_mk_dons.md) (coupe) | `0 - 1` / `0 - 2` | Les deux équipes marquent | `4,0` | — | — | **Ratée** (hors décompte) |
| `04` | [Deportivo Alavés – Espanyol](04_reverse_deportivo_alaves_vs_espanyol.md) | `1 - 1` / `2 - 2` | Espanyol marque au plus un but | `8,0` | `62 %` | `67 %` | **Ratée** |
| `05` | [Bologna – Roma](05_reverse_bologna_vs_roma.md) | `1 - 0` / `1 - 0` | Roma marque avant la pause | `7,5` | `43 %` | `52 %` | **Ratée** |
| `06` | [Pisa – Sampdoria](06_reverse_pisa_vs_sampdoria.md) | `0 - 0` / `2 - 0` | Sampdoria encaisse avant la pause | `7,0` | `50 %` | `54 %` | **Ratée** |
| `07` | [Bayern München – Paderborn](07_reverse_bayern_munchen_vs_paderborn.md) | `1 - 0` / `1 - 0` | Paderborn ne marque pas | `7,5` | `28 %` | `37 %` | Réussie |
| `08` | [Arminia Bielefeld – Dynamo Dresden](08_reverse_arminia_bielefeld_vs_dynamo_dresden.md) | `0 - 0` / `0 - 0` | Arminia marque après la pause | `7,5` | `59 %` | `66 %` | **Ratée** |
| `09` | [Energie Cottbus – VfL Osnabrück](09_reverse_energie_cottbus_vs_vfl_osnabruck.md) | `1 - 1` / `2 - 1` | au moins 2 buts | `6,0` | `79 %` | `81 %` | Réussie |
| `10` | [Toulouse – Paris Saint-Germain](10_reverse_toulouse_vs_psg.md) | `0 - 2` / `0 - 2` | PSG marque après la pause | `7,5` | `52 %` | `64 %` | **Ratée** |
| `11` | [Annecy FC – Laval](11_reverse_annecy_fc_vs_laval.md) | `1 - 1` / `3 - 3` | Annecy marque | `8,0` | `78 %` | `81 %` | Réussie |
| `12` | [Boulogne – Pau](12_reverse_boulogne_vs_pau.md) | `3 - 2` / `4 - 3` | au plus 3 buts | `8,0` | `66 %` | `72 %` | **Ratée** |
| `13` | [Clermont Foot – Metz](13_reverse_clermont_foot_vs_metz.md) | `0 - 1` / `0 - 3` | Metz pas mené à la pause | `8,5` | `66 %` | `73 %` | Réussie |
| `14` | [Dijon – Sochaux](14_reverse_dijon_vs_sochaux.md) | `0 - 0` / `0 - 0` | Dijon pas mené à la pause | `8,5` | `73 %` | `77 %` | Réussie |
| `15` | [Grenoble – Guingamp](15_reverse_grenoble_vs_guingamp.md) | `1 - 2` / `1 - 2` | but après la pause | `8,0` | `82 %` | `83 %` | **Ratée** |
| `16` | [Montpellier – Nantes](16_reverse_montpellier_vs_nantes.md) | `0 - 1` / `1 - 1` | Montpellier marque après la pause | `7,5` | `59 %` | `59 %` | Réussie |
| `17` | [Sporting CP – Marítimo](17_reverse_sporting_cp_vs_maritimo.md) | `1 - 2` / `3 - 2` | Marítimo encaisse avant la pause | `8,0` | `50 %` | `57 %` | Réussie |
| `18` | [Telstar – FC Groningen](18_reverse_telstar_vs_fc_groningen.md) | `0 - 1` / `1 - 1` | au moins 3 buts | `8,5` | `56 %` | `70 %` | **Ratée** |
| `19` | [Galatasaray – Rizespor](19_reverse_galatasaray_vs_rizespor.md) | `2 - 0` / `3 - 2` | au moins 2 buts | `7,0` | `79 %` | `78 %` | Réussie |
| `20` | [Altach – Salzburg](20_reverse_altach_vs_salzburg.md) | `1 - 4` / `1 - 6` | Salzburg pas mené à la pause | `8,0` | `66 %` | `70 %` | Réussie |
| `21` | [Molde – Viking](21_reverse_molde_vs_viking.md) | `2 - 2` / `3 - 5` | au moins 2 buts | `8,5` | `79 %` | `82 %` | Réussie |
| `22` | [Wieczysta Kraków – Korona Kielce](22_reverse_wieczysta_krakow_vs_korona_kielce.md) | `2 - 1` / `2 - 3` | au moins 2 buts | `7,0` | `79 %` | `80 %` | Réussie |
| `23` | [Zagłębie Lubin – Wisła Kraków](23_reverse_zaglebie_lubin_vs_wisla_krakow.md) | `1 - 0` / `1 - 0` | Wisła encaisse avant la pause | `7,0` | `50 %` | `49 %` | Réussie |
| `24` | [Dynamo Makhachkala – Krylya Sovetov Samara](24_reverse_dynamo_makhachkala_vs_krylya_sovetov.md) | `1 - 1` / `1 - 2` | Makhachkala ne mène pas à la pause | `7,5` | `66 %` | `71 %` | Réussie |
| `25` | [Monterrey – Chivas](25_reverse_monterrey_vs_chivas.md) | `0 - 0` / `0 - 0` | Chivas ne perd pas à la pause | `7,0` | `66 %` | `71 %` | Réussie |
| `26` | [Neom SC – Al Kholood](26_reverse_neom_sc_vs_al_kholood.md) | `0 - 1` / `1 - 3` | au moins 2 buts | `6,5` | `79 %` | `81 %` | Réussie |
| `27` | [Al Khaleej – Al Ittihad](27_reverse_al_khaleej_vs_al_ittihad.md) | `1 - 1` / `2 - 2` | Al Ittihad ne perd pas à la pause | `6,5` | `66 %` | `73 %` | Réussie |
| `28` | [Al Ahli – Al-Faisaly](28_reverse_al_ahli_vs_al_faisaly.md) | `2 - 0` / `2 - 1` | victoire Al Ahli | `7,0` | `44 %` | `59 %` | Réussie |
| `29` | [Al Nassr FC – Al Qadsiah](29_reverse_al_nassr_fc_vs_al_qadsiah.md) | `0 - 0` / `1 - 0` | au moins 2 buts | `7,0` | `79 %` | `83 %` | **Ratée** |
| `30` | [FC Tokyo – Kawasaki Frontale](30_reverse_fc_tokyo_vs_kawasaki_frontale.md) | `1 - 0` / `1 - 0` | au moins 2 buts | `7,0` | `79 %` | `79 %` | **Ratée** |
| `31` | [Marumo Gallants – Chippa United](31_reverse_marumo_gallants_vs_chippa_united.md) | `0 - 0` / `1 - 0` | Chippa pas mené à la pause | `8,0` | `66 %` | `70 %` | Réussie |

## 3. La note contre la réalité

| Note B | Vendredi `04/12` | Annoncé par la note | Habituel des mêmes événements | Cumul depuis le `28/11` | Annoncé (cumul) |
|---|---:|---:|---:|---:|---:|
| `8` et plus | `7 / 11` = `64 %` | `82 %` | `68 %` | `13 / 21` = `62 %` | `82 %` |
| `7` à `7,5` | `9 / 15` = `60 %` | `72 %` | `59 %` | `39 / 54` = `72 %` | `72 %` |
| `6` à `6,5` | `3 / 3` = `100 %` | `63 %` | `75 %` | `26 / 29` = `90 %` | `64 %` |

- **Le haut du classement ne tient pas** : sur `104` prédictions, les notes les plus hautes réussissent le moins souvent.
- **La marge d'incertitude reste large** : avec `21` cas, la réussite réelle des notes de `8` et plus peut se situer entre environ `40 %` et `80 %`. Le défaut de classement est répété, sa taille exacte ne l'est pas.
- **Les verdicts des campagnes précédentes** viennent des synthèses déjà stockées, écrites par les agents ; ils n'ont pas été recontrôlés ici. La fréquence habituelle de leurs événements n'a pas été mesurée.

## 4. Scores et mi-temps (`29` championnats)

| Repère | Juste |
|---|---:|
| Score final exact | `0 / 29` |
| Score à la pause exact | `6 / 29` |
| Vainqueur ou nul à la pause | `14 / 29` |
| Vainqueur ou nul à la fin | `10 / 29` |
| `MT / Fin` | `7 / 29` |
| `1re MT / 2e MT` séparées | `3 / 29` |

- **`1 - 1` annoncé `11` fois**, arrivé `3` fois. **`0 - 0` à la pause annoncé `15` fois**, arrivé `6` fois.
- **Matchs à `4` buts ou plus** : `3` annoncés, `10` joués.

## 5. Ce qui a fait défaut

### Les conditions d'avant-match n'ont pas été contrôlées

Les conditions des `29` fiches de championnat ont été comparées aux compositions réelles. Quatre annonçaient une baisse de note pour un fait qui s'est bien produit, et la note n'a pas bougé :

| `#` | Fait | Effet prévu par la fiche | Résultat |
|:---:|---|---|---|
| `05` | `Malen` ne débute pas | `7,5` → `6,5` | Ratée |
| `07` | `Díaz` ne débute pas | `7,5` → sous `6,5` | Réussie |
| `08` | `Dresde` très remanié (et `Grodowski` absent) | `7,5` → `7,0` | Ratée |
| `30` | `Nakagawa` ne débute pas | `7,0` → `6,5` | Ratée |

La méthode demande de réanalyser le match dans ce cas (`Cause n°15`). Quatre cas ne mesurent pas une règle, mais ils montrent qu'une condition écrite sans personne pour la vérifier ne protège rien. Une condition de `#25` (`Monterrey`) est trop ambiguë pour être tranchée, et une partie de celle de `#17` ne peut pas se vérifier avec nos données.

### Les titulaires annoncés « sûrs »

`274` joueurs sur `323` ont débuté (`85 %`). Sur les `49` absents du onze, `39` étaient sur le banc, `9` n'étaient pas sur la feuille et `1` était blessé.

- **Les onze les plus éloignés de l'annonce** : `Dresde` `2` sur `6`, `Molde` `1` sur `3`, `Sochaux` `2` sur `5`, `Roma` `4` sur `8`, `PSG` `6` sur `11`.
- **Avant la Ligue des champions du `08/12`** : `Roma` (`4` sur le banc), `PSG` (`4` sur le banc, `1` blessé) et `Sporting` (`4` sur le banc) tournent ; le `Bayern` garde `4` sur `5`. C'est une observation d'un soir, pas une règle.

### Défauts d'écriture repérés dans les fiches (non corrigés : elles restent figées)

- `#06` : la prédiction dit que la Sampdoria encaisse la première, le score de pause écrit dit qu'elle mène. C'est la seule fiche des `29` dont les scores contredisent la prédiction principale.
- `#05`, `#06`, `#23` : le champ « `1re MT / 2e MT` séparées » ne correspond pas aux scores annoncés par la même fiche.
- `#10` : `Nuno Mendes`, déclaré blessé et compté comme absent dans la note, a débuté. Il n'est pas seul : voir `6`, point `5`.
- `#21` : l'arbitre annoncé (`Espen Eskås`) n'est pas celui qui a sifflé (`Sigurd Smehus Kringstad`).
- `#06` : deux gardiens de la `Sampdoria` annoncés « sûrs » alors qu'un seul peut jouer ; l'un des `49` absents vient de là.
- `#04` : la fiche signale trois matchs d'`Espanyol` « à reconfirmer » et annonce pourtant `8,0`.
- `#01` : un camp « prend le ballon » et « joue un bloc bas » dans la même phrase.
- `#03` : le résumé cite un avantage lu dans une boussole que la fiche déclare inexploitable.

### La seconde analyse de Molde – Viking

La fiche [`21_molde_vs_viking_gemini.md`](../vendredi_2026_12_04_prematch_v1/21_molde_vs_viking_gemini.md) (« les deux équipes marquent », `7,5`) est réussie (`3 - 5`). Elle n'est pas comptée : un seul verdict par match.

### Les vraies causes des écarts (fiches relues le `06/12/2026`)

Chaque fiche dit maintenant, en section `3`, comment le match s'est joué et pourquoi la prédiction a tenu ou manqué, à partir des comptes rendus de presse et de l'historique des matchs. Les mêmes causes reviennent :

1. **Une série portée par un joueur absent ce soir** (Cause n°16) : `Malen` et `Soulé` sur le banc (`11` des `19` buts de la Roma avant la pause, `#05`), `Grodowski` blessé (`#08`), Sochaux sans ses buteurs (`#14`), `Owusu` absent (`#18`), `Jordi Sánchez` absent (`#23`), Monterrey sans `Cuypers` ni `Rossi` (`#25`), NEOM sans `Benrahma` ni `Koné` (`#26`), Al Qadsiah sans `Retegui` (`#29`).
2. **Une série qui dépend du score à la pause** (Cause n°19) : `9` des `13` buts du PSG après la pause à l'extérieur venaient quand il était mené ou à égalité (`#10`) ; Grenoble (`#15`) ; Espanyol, dont les matchs à un but s'étaient joués fermés (`#04`) ; Tokyo, qui marque tard quand c'est `0 - 0` et défend quand il mène (`#30`).
3. **Une série construite sous un autre entraîneur ou un autre système** : `7` des `8` buts encaissés avant la pause par la Sampdoria dataient d'avant `D'Angelo` (`#06`) ; la série d'Espanyol, bâtie surtout en `4-2-3-1` alors qu'il jouait à trois centraux depuis trois matchs (`#04`).
4. **Une « panne » qui était une panne de finition, pas de création** : Osnabrück (`#09`), Korona (`#22`).
5. **Une série « peu de buts » faite d'attaques faibles, pas de défenses solides** : Boulogne (`#12`) ; Chippa, dont le bloc bas ferme les premières mi-temps sans le faire marquer (`#31`).
6. **Le gardien du soir** : `Koeman` (`#18`), `Cárdenas` (`#25`), `Casteels` (`#29`) ; une réussite chanceuse au Bayern, Paderborn ayant créé autant (`#07`).
7. **Les penalties lus par l'action qui les a produits** (règle du `06/12`, [`methode/03`](../../methode/03_synthese_et_rendu.md)) : action décrite à Alavés (`#04`), au Sporting (`#17`), à Galatasaray (`#19`), à Altach pour la main de `Jäger` (`#20`, le penalty arrêté de `Diawara` n'étant pas décrit) ; action non décrite, donc part de hasard non tranchée, à Boulogne, Clermont, Montpellier, NEOM, Al Ahli et Marumo (`#12`, `#13`, `#16`, `#26`, `#28`, `#31`).

## 6. Les critères et les pistes, jugés un par un

Le détail est au bas de chaque fiche de championnat (section `6`). Règles suivies :

- un critère qui penchait vers une équipe : gagné = juste, nul = à affiner, perdu = trompeur ; une erreur de fait est signalée à côté ;
- `Ligne 7` : l'équipe annoncée en obtient plus = juste, autant = à affiner, moins = trompeur ;
- boussole des corners (`Piste 34`) : trompeur si l'autre équipe en obtient le plus, à affiner si les deux en ont autant ; sinon juste si le total tombe à `2,5` près, à affiner s'il en est plus loin ; moins d'un demi-corner d'écart annoncé = pas d'équipe désignée ;
- arbitre (`Piste 8`) : seul compte ce qui est annoncé fermement ; un penalty « possible » ou « aucun effet » ne se juge pas ; les associations (`Piste 22`) et la rotation (`Piste 5`) se vérifient sur la composition de départ ;
- « rien à juger » : aucune annonce vérifiable, condition non réalisée ou donnée absente.

**Critères** : `114` verdicts, `60` justes, `30` à affiner, `24` trompeurs. **Pistes** : `202` verdicts, `78` justes, `59` à affiner, `65` trompeuses ; `156` applications ne laissaient rien à juger (en comptant séparément les pistes `5` et `20` quand une fiche les cite ensemble).

| Critère | Juste | À affiner | Trompeur | Rien à juger |
|---|---:|---:|---:|---:|
| Ligne 1 — domicile contre extérieur | `14` | `5` | `8` | `2` |
| Ligne 2 — forme récente | `10` | `6` | `3` | `10` |
| Ligne 4 — poids des adversaires | `10` | `6` | `2` | `11` |
| Ligne 5 — scores trompeurs | `9` | `7` | `3` | `10` |
| Ligne 6 — absents | `8` | `5` | `2` | `14` |
| Ligne 7 — corners | `9` | `1` | `6` | `13` |

La `Ligne 3` (ne pas mélanger les compétitions) est une règle de tri : elle n'annonce rien.

Les pistes jugées au moins `5` fois (les `3` pistes de finition, citées ensemble, tiennent sur une ligne) :

| Piste | Juste | À affiner | Trompeur | Rien à juger |
|---|---:|---:|---:|---:|
| `29` — régime de 1re mi-temps | `6` | `9` | `13` | `1` |
| `13` — tendances par mi-temps | `3` | `12` | `9` | `0` |
| `19` — mentalité selon le score | `2` | `5` | `8` | `14` |
| `34` — boussole des corners | `12` | `10` | `7` | `0` |
| `22` — associations de joueurs (au sens des fiches) | `16` | `2` | `3` | `6` |
| `8` — météo et arbitre | `5` | `3` | `5` | `12` |
| `5` — enchaînement de matchs | `7` | `6` | `2` | `12` |
| `17` — contrecoup moral | `1` | `3` | `3` | `2` |
| `1` — défense recomposée | `3` | `1` | `2` | `11` |
| `15` — corners | `4` | `1` | `3` | `4` |
| `23` — frein aux corners | `2` | `1` | `2` | `5` |
| `24` — scénario du `0 - 0` | `2` | `1` | `2` | `3` |
| `11`, `12`, `21b` — finition | `2` | `2` | `1` | `24` |

La ligne `17` compte une annonce commune aux pistes `14` et `17` (`#11`).

### Ce qu'on en retient

1. **Les pistes qui tirent une annonce d'une série par mi-temps ou selon le score** (`13`, `19`, `29`) **ont trompé plus souvent que les autres** : `30` annonces trompeuses sur `67` (`45 %`), contre `35` sur `135` (`26 %`) pour toutes les autres pistes (`32` sur `114`, `28 %`, sans la `22`) ; `11` seulement ont été justes. La [`Piste 13`](../../methode/04_pistes_a_prouver.md) interdisait déjà de réutiliser un chiffre par mi-temps sans en expliquer le mécanisme, et la [`Cause n°16`](../../methode/07_index_erreurs_predictions.md) l'a rappelé le `04/12` : les fiches ont surtout recopié des chiffres.
2. **L'étiquette « verrou frais » n'a pas annoncé le `0 - 0`** : sur les `10` matchs où une fiche la colle à une équipe, `2` étaient à `0 - 0` à la pause (`20 %`), contre `28 %` d'habitude. Une seule (`#16`) la collait aux deux équipes, comme la méthode le demande pour annoncer `0 - 0` : `0 - 1` à la pause. Dix matchs, c'est peu.
3. **La `Piste 17` a été allumée sur de simples défaites ou mauvaises séries** (`9` fiches) alors qu'elle vise la perte d'un objectif majeur.
4. **Corners** : l'équipe annoncée devant l'a été `12` fois sur `20` ; le total est tombé à `2,5` près `14` fois sur `29`, avec `2,8` corners d'écart en moyenne.
5. **Des joueurs annoncés blessés étaient sur la feuille** : `14` joueurs dans `9` fiches, dont `Nuno Mendes` titulaire et `7` entrés en jeu. Dans les données gardées avant les matchs, la source disait « incertain » pour `4` d'entre eux et un retour début décembre pour `3` autres ; les fiches ont écrit « blessé ». Les `7` restants avaient un retour annoncé plus lointain ou aucune date : une liste d'absents peut donc aussi être périmée.
6. **Beaucoup de pistes sont recopiées sans rien annoncer** (finition, charge d'un joueur, couloirs d'attaque) : elles allongent la fiche sans pouvoir être mises à l'épreuve. Sous le numéro `22`, les fiches ont écrit « associations stables » : seul le départ de ces joueurs se vérifie, ce qui ne met pas à l'épreuve la [`Piste 22`](../../methode/04_pistes_a_prouver.md) de la méthode (équipe déséquilibrée par sa composition).

Aucune piste n'est retirée ni promue : une seule soirée ne suffit pas, et un retrait demande l'accord du mainteneur.

## 7. La nouvelle règle de notation mise à l'épreuve

La règle réécrite le `04/12/2026` ([`03` §2 bis.4](../../methode/03_synthese_et_rendu.md)) fait de la note une chance sur `10`.

**Sur `246` matchs passés** (au moins `5` matchs de chaque équipe sur son terrain, même championnat) :

- les séries des deux équipes se trompent **plus** que la fréquence habituelle seule ; quand elles annoncent `92 %`, l'événement arrive `78 %` du temps ;
- la boussole seule annonce des chances proches du réel, sans faire mieux que l'habitude ; le milieu des deux se trompe le moins, de très peu.

**Sur les `29` matchs de championnat du jour** :

| Façon de noter | Chance moyenne annoncée | Erreur moyenne (plus bas = mieux) |
|---|---:|---:|
| Ancienne Note B | `75 %` | `0,247` |
| Fréquence habituelle seule | `64 %` | `0,236` |
| Boussole neutre seule | `74 %` | `0,255` |
| Nouveau point de départ (milieu) | `69 %` | `0,242` |
| *Réalité* | `66 %` | |

L'erreur moyenne est le carré de l'écart entre la chance annoncée et le résultat (`1` ou `0`). **Les quatre façons sont à égalité** à cette taille : la nouvelle règle annonce un niveau moins gonflé, mais **rien ne prouve encore qu'elle classe mieux les matchs**. La partie « causes du jour » de la règle ne peut pas être rejouée après coup sans tricher ; elle se jugera sur les prochaines fiches écrites avant les matchs.

## 8. Les fiches d'avant-match ont-elles bougé après les coups d'envoi ?

- `15` fiches de matchs joués après `18 h 37` UTC sont **identiques** à la version enregistrée à cette heure dans le dépôt ; les `2` fiches de coupe n'en diffèrent que par la signature.
- `6` fiches de matchs plus tôt n'ont plus été écrites après leur coup d'envoi (date du fichier).
- `8` fiches (`#09`, `#22`, `#25` à `#30`) ont été **réécrites après leur coup d'envoi**. Les journaux de session de l'agent `Codex` conservés sur cet ordinateur (hors dépôt) ne montrent aucune note ni prédiction modifiée. Une retouche faite par un autre outil sans journal ne serait pas visible.

## 9. Limites de ce bilan

- **Une seule journée** pour les chiffres du jour : `29` matchs ne départagent pas deux façons de noter.
- **Un verdict ne juge que l'événement prédit** ; une réussite peut tenir à peu (`#07` : l'adversaire a produit autant d'occasions que le Bayern).
- **Les verdicts des critères et des pistes sont donnés après le résultat**, par l'agent qui a écrit ce bilan : ils disent ce qui s'est vu, pas ce qui l'a causé. Une annonce peut tomber juste pour une autre raison.
- **Les paragraphes « ce que la note aurait dû dire »** sont un jugement écrit après le match, pas une mesure.
- Les fréquences habituelles de ce bilan viennent de `1 912` matchs terminés jusqu'au `30/11` ; le tableau de la méthode vient de `1 789` matchs. Les écarts sont d'environ un point.

## 10. Pour la prochaine campagne

1. Écrire les `4` lignes de la nouvelle Note B **avant** les matchs, puis comparer chaque palier à sa chance annoncée.
2. Contrôler chaque condition d'avant-match quand la composition sort, ou marquer la fiche « provisoire ».
3. Relire les scores dans l'ordre domicile - extérieur avant de valider.
4. Annoncer le score le plus probable, plus chaque variante qu'une condition réelle amène (aucune variante inventée), et ce qui ferait déborder au-delà de `3` buts.
5. Pour chaque piste appliquée, écrire ce qu'elle annonce sur le terrain ce soir ; sinon l'écrire « sans effet prévu ».
6. Recopier le statut exact d'un absent (« incertain », date de retour estimée) au lieu de « blessé », et le revérifier à la composition officielle.

`[Claude Sonnet 5.5 — Claude Code]` (première version) · `[Claude Opus 5.5 — Claude Code]` (causes ajoutées et décomptes mis à jour le `06/12/2026`)
