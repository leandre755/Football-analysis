# Synthèse Reverse-Analyse — Dimanche 06/12/2026 (`77` matchs)

- **Campagne** : les `77` fiches pré-match du dimanche `06/12/2026` (`evaluations/dimanche_2026_12_06_prematch_v3/`) confrontées aux résultats réels lus après le coup de sifflet sur la page publique FotMob de chaque match (Branche A pure, `0` cote).
- **Fiches reverse** : une fiche par match dans ce dossier (`NN_reverse_<slug>.md`, même numérotation que l'avant-match), regroupées en `8` lots (`_resume_batch1.json` à `_resume_batch8.json`).
- **Dossiers de travail** : `dossiers/NN_dossier_reverse.md` (prédit contre réel ligne à ligne), `data_previsions/predictions.json`, `data_resultats/`, et l'agrégat automatique [`agregat_campagne.md`](data_previsions/agregat_campagne.md).
- **Double-Aveugle** : `0` cote lue ou citée dans cette campagne.
- **Limite honnête à garder en tête** : la plupart des fiches pré-match ont été écrites **avant `H-1`**, sur compositions attendues non officielles. Une partie des écarts vient d'un onze réel différent de celui analysé (`Cause n°2`), et non d'un raisonnement faux sur le onze attendu.

---

## 1. Les chiffres de la campagne

| Mesure | Résultat | Base de comparaison |
|---|---:|---|
| Événement principal réussi | **`54 / 77` (`70,1 %`)** | Note B moyenne annoncée : `6,8 / 10` |
| Score final exact | **`7 / 77` (`9,1 %`)** | — |
| Score à la pause exact | **`17 / 77` (`22,1 %`)** | Base documentée des récits passés : `43,5 %` d'issue exacte à la pause |
| Issue finale (`1 / N / 2`) juste | **`41 / 77` (`53,2 %`)** | Gagne à domicile `44 %`, gagne à l'extérieur `31 %` |
| Issue à la pause juste | **`28 / 77` (`36,4 %`)** | — |
| `MT / Fin` juste | **`19 / 77` (`24,7 %`)** | Campagnes passées : `21,7 %` sur `46` matchs |
| `1re MT / 2e MT` juste | **`13 / 77` (`16,9 %`)** | Campagnes passées : `15,2 %` sur `46` matchs |
| Buts annoncés au total | **`171` contre `224` réels** | Sous-estimation de `53` buts (`-24 %`) |
| Écart final d'un seul but | **`17 / 77`** | — |
| Erreur moyenne sur le score final (somme des écarts par équipe) | **`2,19` buts** | — |

**Ce que ça dit.** La prédiction d'événement est, en moyenne, à sa hauteur : `70,1 %` de réussite pour une Note B moyenne de `6,8`. Mais cette moyenne cache deux faits nets : la note **ne départage pas** les matchs (voir section 2), et le **score exact reste hors de portée** : `9,1 %` en final, `22,1 %` à la pause, et le découpage par mi-temps est notre point le plus faible (`16,9 %`). Le système lit mieux **ce qui arrive** que **quand et dans quel ordre** ça arrive. Enfin, il **sous-produit les buts** : `171` annoncés contre `224` réels, exactement le biais de lissage déjà documenté (`Causes n°9` et `n°18`).

## 2. Calibration de la Note B : le signal inversé continue

| Palier annoncé | Réussites réelles | Fréquence habituelle moyenne des événements choisis |
|---|---:|---:|
| `6.0–6.5 / 10` (piégeux) | **`30 / 42` (`71,4 %`)** | `58 %` sur `41` matchs mesurables |
| `7.0–7.5 / 10` (lisible) | **`23 / 34` (`67,6 %`)** | `66 %` sur `29` matchs mesurables |
| `8.0+ / 10` (limpide) | `1 / 1` | non mesurée |

Le palier annoncé **le plus faible réussit mieux** que le palier supérieur (`71,4 %` contre `67,6 %`), alors même que ses événements avaient une fréquence habituelle **plus basse** (`58 %` contre `66 %`). C'est la deuxième campagne consécutive qui mesure cette inversion après le `04/12/2026` (`Cause n°17`) : la Note B reste correcte en moyenne mais **ne classe pas les matchs**. Aucun seuil n'est modifié ce soir : le protocole exige `>= 3` cas répétés pour toucher à la notation, et ce constat est consigné pour la prochaine fois.

## 3. Où la lecture tient et où elle lâche, par famille d'événement

| Famille d'événement prédit | Réussites | Lecture |
|---|---:|---|
| Issue / `1N2` (« ne perd pas », « gagne ») | `16 / 20` (`80 %`) | Le point fort de la campagne |
| Total de buts (« au moins `N` », « moins de `N` », « `N` ou moins ») | `21 / 27` (`78 %`) | Solide, mais sous-estime les matchs ouverts |
| Corners | `3 / 4` (`75 %`) | Petit échantillon, direction souvent juste |
| Plancher/plafond d'une équipe | `5 / 8` (`62 %`) | Correct, dépend du finisseur |
| Événement lié à une mi-temps précise | `5 / 10` (`50 %`) | Point faible structurel |
| **Les deux équipes marquent** | **`3 / 7` (`43 %`)** | **La famille la plus fragile** |

La famille « les deux équipes marquent » échoue plus d'une fois sur deux (`#43` Marseille `1 - 0` Nice, `#56` Cruz Azul `2 - 0`, `#64` Piast `0 - 1`, `#71` Krasnodar `1 - 0`) : elle empile deux conditions (que l'un marque ET que l'autre marque) sans mécanisme commun, exactement le piège de la `Cause n°19`. À l'inverse, les événements d'issue et de total de buts tiennent leur promesse.

## 4. Les causes, croisées avec les chiffres

Ces compteurs viennent des diagnostics écrits dans les `77` fiches reverse : une cause citée est un faisceau d'explication, pas une preuve mathématique. Mais le croisement avec les scores exacts montre où chaque cause coûte le plus.

| Cause | Matchs | Événements `R / E` | Score final exact | MT exacte | `MT/Fin` juste | Note B moyenne |
|---|---:|---:|---:|---:|---:|---:|
| `n°19` habitude prise pour un mécanisme | **`38`** | `26 / 12` | `2` | `7` | `9` | `6.8` |
| `n°3` siège sans finition | **`21`** | `7 / 14` | `0` | `6` | `6` | `6.8` |
| `n°5` soirée du gardien | **`19`** | `7 / 12` | `0` | `4` | `3` | `6.9` |
| `n°13` régimes de `1re` mi-temps | `17` | `13 / 4` | `5` | `0` | `2` | `6.7` |
| `n°12` addition des deux mi-temps | `11` | `11 / 0` | `0` | `0` | `1` | `7.0` |
| `n°7` variance d'exécution (rouges, penaltys, blessures) | `9` | `7 / 2` | `0` | `2` | `1` | `7.0` |
| `n°2` onze `H-1` réel non lu | `9` | `8 / 1` | `0` | `3` | `2` | `6.6` |
| `n°9` plafond à `1` but en `1re` MT | `7` | `5 / 2` | `0` | `0` | `3` | `6.8` |
| `n°18` score central « moyen » de la boussole | `6` | `6 / 0` | `0` | `2` | `2` | `6.6` |
| `n°4` mirage défensif / sentinelle absente | `2` | `1 / 1` | `0` | `0` | `0` | `7.5` |
| `n°8` score MT incompatible avec la fin | `1` | `1 / 0` | `0` | `0` | `0` | `6.5` |
| `n°10` série brute sans pondérer l'adversaire | `1` | `1 / 0` | `0` | `0` | `0` | `7.5` |
| `n°11` corners contradictoires | `1` | `1 / 0` | `0` | `0` | `0` | `8.0` |
| `n°17` note qui mesure le récit | `1` | `0 / 1` | `0` | `0` | `0` | `7.5` |

**Les quatre lectures dominantes :**

1. **`n°19` (38 matchs) est la cause n°1 de la campagne, comme le `05/12`.** Exemples d'école : `#06` Magdeburg, « muet en `2e` MT dehors », marque à la `46e` ; `#07` Fulham, plafonné à `1` but dehors, en marque `2` ; `#29` Nordsjælland, « marque en `1re` MT », reste à `0 - 0` ; `#35` le Betis, « `0` but en `4` premières périodes dehors », mène `2 - 1` à la pause ; `#40` Girona, réputé « `7:1` en `1re` MT », cadre `0` tir avant la pause. Une habitude est un résultat répété sans moteur compris : elle tombe dès que le contexte change.
2. **`n°3` (21 matchs, `7` réussites pour `14` échecs) est la cause la plus coûteuse en événements** : quand la fiche parie sur un volume de tirs pour annoncer des buts, elle se trompe deux fois sur trois. `#08` Newcastle `20` tirs et `16` corners à `0` pour `0` but ; `#29` `20` tirs et `8` cadrés pour `0` but ; `#34` Getafe `19` tirs mais `4` cadrés et `0 - 3` ; `#47` Milan `19` tirs pour `1,26` attendu et `1` but ; `#52` Sanfrecce `20` tirs et `2,12` attendus pour `0` but.
3. **`n°5` (19 matchs, `7 / 12`) reste un facteur de premier ordre et quasi indomptable** : `#11` Peacock-Farrell `5` arrêts et cage inviolée ; `#23` Chaux `8` tirs cadrés subis et `0` but sur `1,80` attendu ; `#29` Kochen `8` arrêts ; `#34` Soria `0` arrêt sur `3` tirs cadrés après `+2,92` annoncé ; `#38` Pedro López `7` arrêts. Un bilan de gardien est un état, jamais une garantie.
4. **`n°12` (11 matchs) : `11` réussites d'événement, `0` score exact, `0` MT exacte, `1` seul `MT/Fin`.** Même quand l'événement principal passe, notre découpage entre les deux mi-temps reste faux : c'est la mesure la plus nette de notre angle mort chronologique, cohérente avec les `24,7 %` de `MT/Fin`.

## 5. Les pistes les plus mises en défaut

`N` matchs où la fiche reverse a jugé la piste trompeuse. Un compteur élevé ne veut pas dire « piste à retirer » : une piste peut être trompeuse sur un aspect et utile sur un autre. Le retrait reste soumis à l'accord du mainteneur.

| Piste | Matchs jugés trompeurs | Événements `R / E` | Score final exact | `MT/Fin` juste |
|---|---:|---:|---:|---:|
| `Piste 13` tendances par mi-temps | **`42`** | `24 / 18` | `4` | `9` |
| `Piste 29` régimes d'entame | `34` | `22 / 12` | `1` | `3` |
| `Piste 24` mécanisme d'un `0 - 0` | `30` | `17 / 13` | `0` | `3` |
| `Piste 19` mentalité selon le score | `30` | `20 / 10` | `0` | `5` |
| `Piste 34` rythme corners | `28` | `19 / 9` | `0` | `4` |
| `Piste 21b` finition tir par tir | `15` | `11 / 4` | `0` | `5` |
| `Piste 12` crise d'efficacité | `8` | `3 / 5` | `0` | `2` |
| `Piste 1` défense recomposée | `8` | `4 / 4` | `0` | `2` |
| `Piste 11` petits tirs contre grosses occasions | `7` | **`2 / 5`** | `0` | `1` |
| `Piste 22` équilibre du onze | `7` | `6 / 1` | `0` | `0` |
| `Piste 16` mutation `5-4-1` | `6` | `5 / 1` | `1` | `2` |
| `Piste 5` fatigue | `6` | `1 / 5` | `0` | `1` |
| `Piste 31` gardien et centres | `4` | `3 / 1` | `0` | `1` |
| `Piste 2` face-à-face | `4` | `2 / 2` | `0` | `0` |
| `Piste 23` freins aux corners | `4` | `2 / 2` | `0` | `0` |

- **`Piste 13` reste la plus fragile** (`42` fois trompeuse) : elle est trop souvent invoquée comme une tendance mécanique par moitié de match alors que le score de la pause en détermine le déroulé (`Cause n°12`). Son moteur doit être écrit à chaque fois.
- **`Piste 11` a le pire ratio** (`2` réussites pour `5` échecs) : le volume de petits tirs n'a presque jamais annoncé les buts ; c'est exactement ce que la `Cause n°3` mesure.
- **`Piste 29`** : classer un match en « verrou frais » ou « sprinter d'entame » sans mécanisme du onze n'apporte rien : sur `34` applications jugées trompeuses, `22` réussites d'événement mais seulement `3` `MT/Fin` justes.
- **`Piste 34`, `Piste 19`, `Piste 24`, `Piste 21b`** : à conserver comme observation, mais leurs annonces restent indicatives, jamais des leviers de score.

## 6. Réussites d'école : pourquoi c'est tombé juste

1. **`#26` Gangwon `1 - 1` FC Seoul** : l'un des `2` seuls doubles scores exacts de la campagne (`0 - 0` MT annoncé et réel, `1 - 1` final annoncé et réel) sur « au moins `2` buts ». Un match fermé, un événement large, une structure de périodes réellement lisible.
2. **`#49` Cremonese `1 - 1` Catanzaro** : autre double exact (`0 - 0` MT puis `1 - 1`), sur « Cremonese ne perd pas ». La ne-perd-pas d'une équipe à domicile contre plus faible est l'événement le mieux calibré de la méthode (`69 %` de base).
3. **`#42` Rennes `4 - 3` Brest** : la seule Note B `8.0` de la campagne, sur « Rennes obtient plus de corners que Brest », et elle passe. Le seul cas « limpide » du lot est un levier corners, pas un score.
4. **`#02` Schalke `0 - 1` Dortmund** : le score final exact (`0 - 1`) tient à la `1re` MT de Dortmund et à Kobel (`1,26` de buts attendus cadrés subis en `2e` MT sans encaisser), malgré `4` grosses occasions manquées par Schalke. Réussite, mais fragile : elle dépend du gardien et de la maladresse adverse.
5. **`#23` Medellín `2 - 0` Nacional** : « moins de `3` buts » passe grâce à Chaux (`8` tirs cadrés subis, `0` but sur `1,80` attendu) et malgré `35 %` de possession. C'est une réussite de l'événement, pas du score annoncé (`1 - 0`).

## 7. Échecs d'école : pourquoi ça a manqué

1. **`#35` Atlético `5 - 6` Betis** (annoncé : `3` buts ou moins, Note B `7.0`) : `11` buts réels, `6` encaissés par `Oblak` sur `9` tirs cadrés et `5` par `Vallés` sur `7`, pour `5,06` de buts attendus cumulés. Le Betis, mené, a abandonné son bloc bas (cas fondateur de la `Piste 36`) ; `Abde` et `Isco`, donnés en panne de finition, ont marqué. La fiche avait raison des `4` premières périodes extérieures du Betis, tort de croire ce visage stable une fois mené.
2. **`#46` Juventus `4 - 0` Udinese** (annoncé : `3` buts ou moins, Note B `7.5`) : la fiche avait elle-même écrit la signature turinoise (« marque après le repos chez elle ») avant de l'annuler par un raisonnement de fatigue à `69` heures. Deux matchs de bloc bas de `Zanetti` ont été traités comme un mécanisme installé (`Cause n°19`), et le plafond à `1` but en `1re` MT a sauté (`Cause n°9`).
3. **`#47` Milan `1 - 0` Parme** (annoncé : Milan `2` buts ou plus, Note B `7.5`) : `19` tirs mais `1,26` attendu et `1` but. Le volume ne s'est pas transformé (`Cause n°3`), malgré un onze milanais annoncé au complet.
4. **`#29` Nordsjælland `0 - 0` Lyngby** (annoncé : marque en `1re` MT, Note B `6.5`) : `20` tirs, `8` cadrés, `1,88` attendu, `0` but ; Kochen signe `8` arrêts. Un exemple complet de `Cause n°3` + `n°5`.
5. **`#52` Sanfrecce `0 - 1` Kobe** (annoncé : marque en `2e` MT, Note B `7.0`) : `20` tirs, `2,12` attendus, `0` but. Même famille.
6. **`#78` Gençlerbirliği `0 - 0` Eyüpspor` et `#82` Dallas `0 - 2` St. Louis** : les deux échecs du lot 8 cumulent un siège sans finition et un grand soir du gardien adverse.

## 8. Ce que cette campagne change dans la méthode

- **`Cause n°19` passe en tête confirmée** (déjà n°1 le `05/12`). Rien à changer dans la règle, mais chaque piste tirée d'une série par mi-temps ou d'une habitude de score doit désormais écrire son moteur, la condition qui la ferait cesser, et vérifier cette condition sur le onze du jour.
- **La Note B ne classe pas les matchs** (`71,4 %` au palier `6.0-6.5` contre `67,6 %` au palier `7.0-7.5`). C'est le deuxième signal consécutif : à surveiller pour un recalibrage après un `3e` cas, sans toucher aux seuils ce soir.
- **Les familles d'événement ne se valent pas** : l'issue et le total de buts tiennent (`80 %` et `78 %`), « les deux équipes marquent » (43 %) et les événements liés à une mi-temps précise (50 %) sont les plus fragiles. Orient un match là où la lecture est structurelle, pas sur une double condition.
- **Le découpage par mi-temps reste notre plafond** (`MT/Fin` `24,7 %`, `1re/2e MT` `16,9 %`, et `0` score exact à la pause sur les `11` matchs où la `Cause n°12` a été citée). La lecture du score à la pause doit être traitée comme une sortie à part entière avec sa propre incertitude, jamais comme une simple étape vers le score final.
- **Le `H-1` réel reste indispensable** : `9` matchs citent la `Cause n°2` (onze réel non lu), et plusieurs plafonds ou planchers tombaient sur un gardien ou un finisseur finalement titulaire qui n'était pas celui analysé.
- **La sous-production de buts** (`171` annoncés contre `224` réels) confirme qu'il faut continuer à assumer les matchs ouverts, sans raboter vers `2 - 1` / `1 - 1`.

## 9. Ce qui reste à vérifier

- Les compositions officielles `H-1` n'ont pas été relues pour la grande majorité de ces `77` matchs : une part des échecs serait peut-être évitée par la réanalyse `H-1` prévue par la méthode, mais elle n'a pas eu lieu. À tester sur la prochaine campagne où le `H-1` est disponible.
- La fréquence habituelle par événement est un ordre de grandeur (`1 789` matchs documentés) : le palier `8.0+` ne compte qu'un match, rien n'en est conclu.
- Les verdicts par piste sont des jugements d'analyste relus par échantillon, pas une mesure automatique : leur comptage est un indice de fiabilité, pas une preuve.

---

## Annexe A. Tableau complet des `77` matchs

| # | Match | Prédiction | Verdict | MT prédit | MT réel | Fin prédite | Fin réelle | Note B |
|---|---|---|---|---|---|---|---|---:|
| 01 | TS Galaxy - Richards Bay | moins de `3` buts dans le match | Réussite | 0-0 | 1-0 | 0-0 | 1-1 | 6.5 |
| 02 | Schalke 04 - Borussia Dortmund | `Borussia Dortmund ne perd pas` | Réussite | 0-0 | 0-1 | 0-1 | 0-1 | 7.5 |
| 03 | Elversberg - VfB Stuttgart | `Au moins 3 buts dans le match` | Réussite | 1-1 | 3-0 | 1-2 | 5-2 | 7.0 |
| 04 | Darmstadt - Eintracht Braunschweig | Eintracht Braunschweig ne mène pas à la mi-temps | Réussite | 1-0 | 1-0 | 2-1 | 1-0 | 7.5 |
| 05 | St. Pauli - FC Heidenheim | au moins `3` buts dans le match | Réussite | 1-1 | 0-1 | 2-1 | 2-1 | 6.0 |
| 06 | Wolfsburg - Magdeburg | Magdeburg ne marque pas en seconde mi-temps | Échec | 1-1 | 0-2 | 2-1 | 0-3 | 6.5 |
| 07 | Everton - Fulham | `Fulham marque au plus 1 but` | Échec | 0-0 | 1-1 | 1-1 | 2-2 | 7.0 |
| 08 | Newcastle United - Sunderland | `Sunderland marque au plus 1 but` | Réussite | 1-0 | 0-1 | 2-0 | 0-1 | 7.5 |
| 09 | Tottenham Hotspur - Arsenal | `Tottenham obtient plus de corners qu'Arsenal` | Échec | 0-1 | 1-0 | 1-1 | 1-1 | 7.0 |
| 11 | Salisbury - Blackpool | Blackpool marque au moins un but | Réussite | 0-0 | 0-1 | 1-2 | 0-3 | 7.0 |
| 12 | AFC Fylde - Luton Town | Luton marque avant la pause | Réussite | 0-1 | 1-2 | 0-2 | 2-4 | 6.0 |
| 13 | Crewe Alexandra - Plymouth Argyle | Crewe Alexandra marque au moins un but | Réussite | 0-1 | 1-0 | 1-1 | 3-2 | 7.5 |
| 14 | Plymouth Parkway - Barnet | Barnet gagne le match | Réussite | 0-0 | 0-0 | 0-2 | 0-1 | 7.5 |
| 17 | Sydney FC - Melbourne Victory | Sydney FC marque en 2e mi-temps | Réussite | 0-0 | 0-2 | 1-1 | 2-2 | 6.8 |
| 18 | Ried - WSG Tirol | les deux équipes marquent | Réussite | 1-0 | 1-1 | 2-1 | 4-2 | 6.5 |
| 19 | Wolfsberger AC - Austria Lustenau | au moins `3` buts dans le match | Réussite | 1-0 | 2-1 | 2-1 | 5-1 | 6.5 |
| 20 | Sturm Graz - Austria Wien | au moins `3` buts dans le match | Échec | 1-1 | 0-0 | 2-1 | 1-0 | 6.5 |
| 21 | Bucaramanga - Millonarios | moins de `3` buts dans le match | Réussite | 0-0 | 0-0 | 1-1 | 1-0 | 6.5 |
| 22 | Deportivo Cali - América de Cali | l'América de Cali ne perd pas | Réussite | 0-0 | 2-1 | 0-0 | 2-2 | 6.5 |
| 23 | Independiente Medellín - Atlético Nacional | moins de `3` buts dans le match | Réussite | 0-0 | 1-0 | 1-0 | 2-0 | 6.5 |
| 24 | Once Caldas - Santa Fe | moins de `3` buts dans le match | Réussite | 0-0 | 0-1 | 1-0 | 0-1 | 6.5 |
| 25 | Daejeon Hana Citizen - Ulsan HD FC | les deux équipes marquent | Réussite | 0-1 | 3-1 | 2-1 | 3-1 | 6.5 |
| 26 | Gangwon FC - FC Seoul | au moins `2` buts dans le match | Réussite | 0-0 | 0-0 | 1-1 | 1-1 | 7.5 |
| 27 | Jeonbuk Hyundai Motors FC - Incheon United | Jeonbuk marque au moins `1` but | Réussite | 0-0 | 1-0 | 1-0 | 2-1 | 7.0 |
| 29 | Nordsjælland - Lyngby | Nordsjælland marque en 1re mi-temps | Échec | 1-0 | 0-0 | 2-1 | 0-0 | 6.5 |
| 30 | Brøndby IF - OB | Brøndby obtient plus de corners qu'OB | Réussite | 0-0 | 0-0 | 1-1 | 2-2 | 7.0 |
| 31 | AC Horsens - FC København | Horsens ne perd pas | Réussite | 0-0 | 1-1 | 1-1 | 2-2 | 6.5 |
| 32 | Osasuna - Elche | `3 buts ou moins dans le match` | Réussite | 0-0 | 1-0 | 1-0 | 2-0 | 7.5 |
| 33 | Athletic Club - Real Madrid | `Le Real Madrid ne perd pas` | Réussite | 0-1 | 0-0 | 1-2 | 1-1 | 7.5 |
| 34 | Getafe - Valencia | `3 buts ou moins dans le match` | Réussite | 0-0 | 0-0 | 0-1 | 0-3 | 7.5 |
| 35 | Atlético Madrid - Real Betis | `3 buts ou moins dans le match` | Échec | 0-0 | 2-1 | 1-0 | 5-6 | 7.0 |
| 36 | Celta Fortuna - Mallorca | moins de `3` buts dans le match | Réussite | 0-0 | 0-0 | 1-0 | 0-1 | 6.0 |
| 37 | Castellón - Almería | Castellón encaisse au plus un but | Réussite | 1-0 | 0-0 | 2-1 | 2-0 | 6.5 |
| 38 | AD Ceuta FC - Albacete | au moins `3` buts dans le match | Échec | 0-1 | 0-0 | 1-2 | 0-0 | 6.5 |
| 39 | Sporting Gijón - Granada | Granada ne perd pas | Réussite | 0-1 | 0-0 | 1-2 | 0-0 | 7.0 |
| 40 | Girona - Real Valladolid | Girona marque en 1re mi-temps | Échec | 1-0 | 0-0 | 2-1 | 2-0 | 6.0 |
| 41 | Troyes - Lyon | `3 buts ou moins dans le match` | Réussite | 0-0 | 0-1 | 1-1 | 1-2 | 6.5 |
| 42 | Rennes - Brest | `Rennes obtient plus de corners que Brest` | Réussite | 0-1 | 2-1 | 1-1 | 4-3 | 8.0 |
| 43 | Marseille - Nice | `Les deux équipes marquent` | Échec | 1-0 | 0-0 | 2-2 | 1-0 | 7.5 |
| 44 | Genoa - Torino | `3 buts ou moins dans le match` | Échec | 1-0 | 1-1 | 1-0 | 2-2 | 7.0 |
| 45 | Lazio - Atalanta | `La Lazio ne perd pas` | Réussite | 1-0 | 1-2 | 2-1 | 2-2 | 7.5 |
| 46 | Juventus - Udinese | `3 buts ou moins dans le match` | Échec | 0-0 | 1-0 | 1-0 | 4-0 | 7.5 |
| 47 | Milan - Parma | `L'AC Milan marque au moins 2 buts` | Échec | 2-0 | 0-0 | 3-1 | 1-0 | 7.5 |
| 48 | Avellino - Südtirol | Avellino gagne le match | Échec | 1-0 | 0-0 | 2-1 | 1-1 | 6.0 |
| 49 | Cremonese - Catanzaro | Cremonese ne perd pas | Réussite | 0-0 | 0-0 | 1-1 | 1-1 | 7.0 |
| 50 | Hellas Verona - Palermo | les deux équipes marquent | Réussite | 1-0 | 0-1 | 1-1 | 2-2 | 6.5 |
| 51 | Virtus Entella - Empoli | Virtus Entella ne perd pas | Réussite | 1-0 | 0-0 | 1-1 | 1-1 | 6.5 |
| 52 | Sanfrecce Hiroshima - Vissel Kobe | Sanfrecce Hiroshima marque en 2e mi-temps | Échec | 0-0 | 0-0 | 2-1 | 0-1 | 7.0 |
| 53 | Gamba Osaka - Yokohama F.Marinos | Gamba Osaka ne mène pas à la mi-temps (nul ou avantage Yokohama à la p | Réussite | 0-0 | 0-0 | 1-1 | 0-0 | 7.0 |
| 54 | Kashiwa Reysol - Avispa Fukuoka | Kashiwa Reysol marque au moins un but en seconde mi-temps | Échec | 1-0 | 1-0 | 2-0 | 1-0 | 7.0 |
| 55 | Machida Zelvia - Fagiano Okayama FC | Fagiano Okayama ne marque pas en 1re mi-temps | Réussite | 0-0 | 0-0 | 1-0 | 1-1 | 7.0 |
| 56 | Cruz Azul - Toluca | les deux équipes marquent | Échec | 1-0 | 0-0 | 2-1 | 2-0 | 6.5 |
| 57 | Sarpsborg 08 - Brann | au moins `3` buts dans le match | Réussite | 0-1 | 1-1 | 1-2 | 3-2 | 7.5 |
| 58 | KFUM - Fredrikstad | au moins `3` buts dans le match | Réussite | 1-1 | 0-0 | 2-1 | 2-1 | 6.5 |
| 59 | Kristiansund - Lillestrøm | Lillestrøm marque au moins `1` but en `2e` mi-temps | Échec | 1-0 | 2-0 | 1-2 | 4-0 | 6.5 |
| 60 | Tromsø - Start | Tromsø marque au moins `2` buts | Réussite | 1-0 | 2-0 | 2-1 | 5-0 | 6.5 |
| 61 | Hamarkameratene - Sandefjord | au moins `3` buts dans le match | Réussite | 0-1 | 1-2 | 1-2 | 3-3 | 6.5 |
| 62 | Radomiak Radom - Raków Częstochowa | `3` buts ou plus dans le match | Réussite | 0-0 | 0-2 | 1-2 | 0-5 | 6.5 |
| 63 | Pogoń Szczecin - Górnik Zabrze | Górnik Zabrze ne perd pas (nul ou victoire) | Réussite | 0-0 | 0-0 | 1-1 | 0-2 | 6.5 |
| 64 | Piast Gliwice - Jagiellonia Białystok | les deux équipes marquent | Échec | 1-0 | 0-0 | 2-1 | 0-1 | 6.5 |
| 65 | Estrela da Amadora - Gil Vicente | Gil Vicente marque au moins un but | Échec | 0-1 | 1-0 | 1-2 | 1-0 | 7.5 |
| 66 | Rio Ave - Casa Pia AC | Casa Pia marque au moins un but | Réussite | 0-0 | 2-1 | 0-1 | 2-2 | 7.0 |
| 67 | Estoril - Vitória de Guimarães | moins de `3` buts dans le match | Réussite | 0-0 | 0-0 | 1-1 | 0-0 | 6.0 |
| 68 | Famalicão - Académico Viseu | Académico Viseu ne perd pas | Échec | 0-0 | 1-0 | 0-1 | 3-1 | 6.5 |
| 69 | Fakel - FC Rostov | Rostov ne perd pas | Réussite | 0-0 | 1-1 | 0-1 | 2-2 | 6.5 |
| 70 | Spartak Moscow - Dynamo Moscow | Spartak Moscow termine avec plus de corners que Dynamo Moscow | Réussite | 1-0 | 0-0 | 2-1 | 1-3 | 7.5 |
| 71 | FC Krasnodar - Rubin Kazan | les deux équipes marquent | Échec | 1-1 | 1-0 | 2-1 | 1-0 | 6.5 |
| 73 | Basel - Servette | Servette ne perd pas | Réussite | 0-0 | 0-0 | 0-1 | 1-1 | 6.0 |
| 74 | Lausanne - Sion | au moins `3` buts dans le match | Réussite | 0-1 | 1-0 | 1-2 | 2-2 | 6.5 |
| 75 | St. Gallen - Grasshopper | St. Gallen gagne le match | Réussite | 1-0 | 3-0 | 2-0 | 3-1 | 6.5 |
| 76 | Erzurumspor FK - Kocaelispor | Kocaelispor ne perd pas | Réussite | 0-1 | 0-0 | 0-1 | 2-2 | 6.5 |
| 78 | Gençlerbirliği - Eyüpspor | Gençlerbirliği gagne le match | Échec | 1-0 | 0-0 | 2-0 | 0-0 | 6.5 |
| 79 | Trabzonspor - Çorum FK | Trabzonspor marque au moins `2` buts | Réussite | 1-0 | 2-0 | 2-1 | 3-0 | 6.5 |
| 80 | New England Revolution - Columbus Crew | au moins `2` buts dans le match | Réussite | 1-1 | 1-1 | 1-2 | 2-1 | 7.0 |
| 81 | Charlotte FC - FC Cincinnati | Charlotte ne perd pas | Réussite | 1-0 | 0-0 | 2-1 | 3-1 | 7.0 |
| 82 | FC Dallas - St. Louis City | FC Dallas marque en 2e mi-temps | Échec | 0-0 | 0-0 | 2-0 | 0-2 | 7.0 |
| 83 | Vancouver Whitecaps - San Jose Earthquakes | Vancouver marque en 1re mi-temps | Réussite | 1-0 | 1-2 | 2-0 | 3-2 | 6.5 |

---

[SubQ Savant 1.4 Free - OpenCode]

---

**Note du `15/12/2026` (`Règle coupe R2`)** : depuis cette date, les annonces de coupe se jugent sur la `90e` ([`methode/05`](../../methode/05_protocole_reverse_analyse.md), point `6`). Sur cette base, `#14 Plymouth Parkway – Barnet` (`0 - 0` à la `90e`, but de Barnet à la `112e`) serait un échec ; cette synthèse garde ses comptes d'origine à titre historique, et le recomptage des coupes se trouve dans le [registre des coupes](../coupes/registre_validation.md).

[modèle non exposé — Claude Code]
