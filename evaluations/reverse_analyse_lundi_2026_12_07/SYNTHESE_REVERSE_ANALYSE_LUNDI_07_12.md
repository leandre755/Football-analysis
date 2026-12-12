# Synthèse Reverse-Analyse — Lundi 07/12/2026 (`15` matchs)

- **Campagne** : les `15` fiches pré-match du lundi `07/12/2026` (`evaluations/lundi_2026_12_07_prematch_v3/`) confrontées aux résultats réels des pages publiques FotMob relues le `12/12/2026` (Branche A pure, `0` cote).
- **Fiches reverse** : une fiche par match dans ce dossier (`NN_reverse_<slug>.md`), en `2` lots (`_resume_batch1.json`, `_resume_batch2.json`).
- **Dossiers de travail** : `dossiers/<slug>_dossier_reverse.md` (prédit contre réel ligne à ligne), `data_previsions/predictions.json`, `data_resultats/`, et l'agrégat automatique [`agregat_campagne.md`](data_previsions/agregat_campagne.md), régénéré après corrections.
- **Double-Aveugle** : `0` cote lue ou citée dans cette campagne.
- **Limite honnête à garder en tête** : les fiches pré-match ont été écrites avant `H-1`, sur compositions attendues. Plusieurs écarts viennent d'un onze réel différent de celui analysé (charnière `Kirkegaard`-`Zaletel` à Viborg où `Damkjer` recule au milieu à la place de `Grønning`, entrées de Boca aux `46e`/`64e` lues sur les feuilles réelles). Aucun compte rendu de presse n'est cité dans les dossiers : les récits reposent sur les statistiques, le déroulé et les situations de tirs de la page du match.
- **Relecture indépendante (Verrou 3)** : boucle de relecteurs neufs jusqu'à zéro défaut sur les fiches — tour 1 : `28` défauts, tour 2 : `11`, tour 3 : `3`, tour 4 : `7`, tour 5 : `18`, tour 6 : `7`, tour 7 : `2`, tour 8 : `2`, tour 9 : `2`, tour 10 : `2`, tour 11 : `1`, tour 12 : `1`, tour 13 : `1`, tour 14 : **`AUCUN DÉFAUT`** (rapports dans `.GCC/branches/verrou3_reverse110/lundi07_tour*.md`). La boucle a convergé lentement parce que chaque relecteur neuf relevait surtout des résidus de formulation hérités des corrections précédentes (inversions domicile/extérieur, attributions par joueur absentes du dossier, mécanismes affirmés sans source) : c'est précisément ce que la boucle est censée attraper.

---

## 1. Les chiffres de la campagne

| Mesure | Résultat | Base de comparaison |
|---|---:|---|
| Événement principal réussi | **`11 / 14` prédictions engagées (`78,6 %`)** | Fréquence habituelle moyenne des événements mesurables : `59 %` au palier `6,0-6,5`, `63 %` au palier `7,0-7,5` |
| Sans prédiction (refus) | **`1 / 15`** (`#14` Alverca, jugé contre son scénario indicatif) | — |
| Score final exact | **`1 / 15` (`6,7 %`)** | Seul `#15` Kasımpaşa–Göztepe `1 - 1` |
| Score à la pause exact | **`3 / 15` (`20,0 %`)** | — |
| Issue finale (`1 / N / 2`) juste | **`8 / 15` (`53,3 %`)** au score central des fiches et des JSON (`#01`, `#04`, `#05`, `#07`, `#08`, `#10`, `#11`, `#15`) ; `9 / 15` au comptage de l'agrégat au premier code `MT / Fin` listé | Fréquence habituelle ([`methode/03` §2 bis.4](../../methode/03_synthese_et_rendu.md), `1 789` matchs) : domicile `44 %`, extérieur `31 %` |
| Issue à la pause juste | **`6 / 15` (`40,0 %`)** | — |
| `MT / Fin` juste | **`6 / 15` (`40,0 %`)** au comptage des fiches et des JSON (« une des deux annonces » : `#03`, `#04`, `#05`, `#06`, `#08`, `#15`) ; `5 / 15` au comptage strict du premier code listé par l'agrégat automatique | - |
| `1re MT / 2e MT` juste | **`3 / 15` (`20,0 %`)** | — |
| Buts annoncés au total | **`30` contre `53` réels** | Écart final d'un seul but : `7 / 15` matchs |
| Erreur moyenne sur le score final | **`2,20` buts** | — |

**Ce que ça dit.** Les événements choisis passent souvent (`11/14`), mais ils étaient pour la plupart prudents — « ne perd pas », « marque », « au moins `N` corners/grosses occasions » — adossés à des fréquences habituelles déjà élevées (`59 %` et `63 %` en moyenne sur les matchs mesurables) : la réussite ne prouve donc pas un apport de lecture fort. Le fait net de la soirée est ailleurs : les scores centraux sont systématiquement trop bas (`30` buts annoncés pour `53` réels) et le découpage par mi-temps reste faux dans `12` cas sur `15`. Le système a lu les issues, pas les volumes : quand les deux attaques alignaient leurs finisseurs contre des défenses fragiles ou remaniées, les fiches plafonnaient encore les totaux au lieu d'assumer les explosions déjà visibles dans leurs propres lignes (Séville `6 - 1`, Guiseley `2 - 4`, Burgos `4 - 3`, Alverca `4 - 2`).

## 2. Calibration de la Note B

| Palier annoncé | Réussites réelles | Fréquence habituelle moyenne des événements choisis |
|---|---:|---|
| `6.0–6.5 / 10` (piégeux) | **`5 / 7` (`71,4 %`)** | `59 %` sur `7` matchs mesurables |
| `7.0–7.5 / 10` (lisible) | **`6 / 7` (`85,7 %`)** | `63 %` sur `5` matchs mesurables |

Ici l'ordre des paliers est respecté (le palier supérieur réussit mieux que l'inférieur), contrairement au signal inversé des campagnes des `04/12` et `06/12`. Mais l'échantillon reste petit (`14` prédictions engagées) et les deux paliers réussissent au-dessus de la fréquence habituelle de leurs événements : la soirée ne tranche rien sur la calibration, elle montre surtout que les événements choisis ce soir-là étaient faciles à réaliser.

## 3. Match par match

| # | Match | Prédiction (Note B) | Réel | Verdict |
|---|---|---|---|---|
| `01` | Guiseley–Notts County | Notts County gagne (`7,0`) | `2 - 4` (MT `0 - 3`) | Réussite |
| `02` | Abha–Al Kholood | Les deux marquent (`6,0`) | `1 - 1` (MT `0 - 0`) | Réussite |
| `03` | Rosario–Boca | Les deux marquent (`6,5`) | `2 - 0` (MT `1 - 0`) | Échec |
| `04` | Viborg–Sønderjyske | Sønderjyske encaisse au moins `2` buts (`7,0`) | `2 - 0` (MT `2 - 0`) | Réussite |
| `05` | Hibernian–Rangers | Rangers ne perd pas (`7,0`) | `1 - 2` (MT `0 - 1`) | Réussite |
| `06` | Sevilla–Málaga | Sevilla ne perd pas (`7,0`) | `6 - 1` (MT `2 - 1`) | Réussite |
| `07` | Burgos–Cádiz | Burgos au moins `5` corners (`7,0`) | `4 - 3` (MT `1 - 2`) | Réussite |
| `08` | Córdoba–Las Palmas | Córdoba au moins `6` corners (`7,0`) | `4 - 1` (MT `0 - 0`) | Échec |
| `09` | Rodez–Reims | Reims ne perd pas (`6,0`) | `0 - 1` (MT `0 - 1`) | Réussite |
| `10` | Venezia–Sassuolo | Venezia marque en `2e` MT (`6,5`) | `2 - 1` (MT `0 - 1`) | Réussite |
| `11` | Fiorentina–Cagliari | Les deux marquent (`6,5`) | `3 - 1` (MT `2 - 1`) | Réussite |
| `12` | Guadalajara–Monterrey | Chivas marque au moins `1` but (`7,0`) | `1 - 1` (MT `1 - 1`) | Réussite |
| `13` | Wisła–Śląsk | Les deux marquent (`6,5`) | `1 - 0` (MT `0 - 0`) | Échec |
| `14` | Alverca–Moreirense | Aucune prédiction (`5,5`) | `4 - 2` (MT `2 - 0`) | Sans prédiction |
| `15` | Kasımpaşa–Göztepe | Les deux marquent (`6,0`) | `1 - 1` (MT `0 - 0`) | Réussite |

## 4. Les causes, croisées avec les chiffres

| Cause | Matchs | Événements `R / E` | Lecture |
|---|---:|---:|---|
| `n°13` confusion des régimes de `1re` MT | **`7`** | `6 / 0` | Citée sur les issues réussies, mais `0` score final exact dans ces `7` matchs : lire le régime d'entame ne suffit pas à lire le score. |
| `n°19` habitude prise pour un mécanisme | `4` | `1 / 2` | Citée sur `#05`, `#08`, `#13` et `#14` (agrégat : `1` réussite / `2` échecs) : les séries payées au prix fort sans moteur écrit sont celles qui tombent — `#13` Wisła (« les deux marquent » sur des habitudes de surface sans création vérifiée). Boca `#03` relève des Causes n°1 et n°3 (fiche et JSON concordants), pas de la Cause n°19. |
| `n°9` plafond psychologique à `1` but en `1re` MT | `3` | `3 / 0` | Présente sur des événements réussis où la pause réelle dépasse le plafond relu : `#04` pause réelle `2 - 0` contre `1 - 0` annoncé ; `#06` `2 - 1` contre `0 - 0` annoncé ; `#11` `2 - 1` contre `1 - 1` annoncé. |
| `n°18` score central « moyen par habitude » | `3` | `2 / 0` | Le lissage vers les petits scores est le moteur du déficit de buts annoncés (`30` contre `53`). |
| `n°3` siège sans finition | `1` | `0 / 1` | Rosario–Boca : `18` tirs, `4` grosses occasions, `40` touches dans la surface visiteuse pour `0` but — le cas d'école de la soirée (« les deux marquent » payé sur le volume). |

**Pistes jugées trompeuses** sur cette campagne (depuis les tableaux de section 6 des fiches) : Piste `29` (`9` matchs, événements `7` réussites / `1` échec mais scores le plus souvent faux), Piste `34` (`6` matchs), Pistes `24` et `13` (`4` matchs chacune). La Piste `29` reste à affiner : son étiquette de régime lue sur la série ne tient que si le moteur du verrou ou du sprint est écrit et vérifié sur le onze du soir.

## 5. Ce que cette campagne change

- **Les totaux prudents ne protègent pas le score** : annoncer `30` buts pour `53` réels, c'est appliquer le plafond réflexe aux matchs où les deux attaques alignaient leurs finisseurs. Le correctif est celui du Verrou 2 : quand l'attaque complète fait face à une défense amputée ou un gardien en déficit, assumer le palier supérieur dès la `1re` MT au lieu de lisser vers le petit écart.
- **Un événement réussi ne valide pas le score** : `11/14` événements passent, mais `1/15` scores finaux exacts et `3/15` mi-temps exactes. Les fiches qui se contentent du « bon événement » masquent l'écart réel, surtout quand l'événement choisi était facile (fréquence habituelle `59 %` à `63 %`).
- **Une série payée au prix fort exige son moteur écrit** : l'échec « les deux marquent » de `#13` reposait sur des habitudes de surface sans mécanisme de création/conversion vérifié ce soir-là (Cause n°19) ; celui de `#03` relevait d'une lecture incomplète des distributions jointe au siège sans finition (Causes n°1 et n°3, fiche et JSON concordants).

Aucune piste n'est promue ni retirée sur cette campagne : les observations sont consignées pour la capitalisation centrale après les `110` matchs. Le cache des pages de cette campagne sera supprimé après la relecture finale de cette synthèse (zéro défaut exigé), selon la règle de purge par campagne close.

[Muse Ember 1.1 Free — OpenCode]
