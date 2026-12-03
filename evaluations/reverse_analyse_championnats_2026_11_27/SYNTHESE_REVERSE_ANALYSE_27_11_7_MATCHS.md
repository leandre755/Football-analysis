# Synthèse de Reverse-analyse symétrique — Les `7` matchs du vendredi `27/11/2026` (`v1` vs `v2` vs Réalité)

Ce document confronte nos deux bancs scellés avant coup d'envoi — [`v1` (`J-1`)](../championnats_2026_11_27_prematch/SYNTHESE_PREMATCH_7_MATCHS.md) et [`v2` (presse locale + feuilles `H-1` + planches de pression)](../championnats_2026_11_27_prematch_v2/SYNTHESE_PREMATCH_7_MATCHS_V2.md) — aux résultats réels des `7` rencontres du `27/11/2026`, et s'appuie sur les **`21` planches témoins** générées dans [`planches_temoins/`](planches_temoins/) par le nouvel outil obligatoire `prematch_visuals.py` pour alimenter [`07_index_erreurs_predictions.md`](../../methode/07_index_erreurs_predictions.md).

---

## 1. Tableau bilan complet (`v1` vs `v2` vs Réalité)

| # | Affiche | `v1` (`MT` / `Fin`) | `v2` (`MT` / `Fin`) | **Réel (`MT` / `Fin`)** | Danger réel (`hors pen.`) & Corners / Cartons | Verdict Prédiction Causale `v2` | Fiche après-match |
|---|---|---|---|---|---|---|---|
| `01` | **Nottingham Forest – Chelsea** | `1 - 0` / `2 - 1` | `0 - 0` / `2 - 1` | **`1 - 0` / `3 - 2`** | `0.66` vs `1.22` (`2` gr. occ. partout) · `1-2` corners · `5` j. | **EXACTE** (*Les deux marquent + Forest `>= 1` but* + vainqueur & écart `+1`) | [Reverse 01](01_nottingham_forest_vs_chelsea.md) |
| `02` | **Werder Bremen – M'gladbach** | `0 - 0` / `2 - 0` | `0 - 0` / `2 - 0` | **`1 - 1` / `3 - 3`** | `1.74` vs `1.97` (`4` gr. occ. partout) · `7-4` corners · `5` j. | **EXACTE** (*Werder marque en `2e` MT et plus qu'en `1re` : `2` vs `1`*), mais **échec score** | [Reverse 02](02_werder_bremen_vs_borussia_monchengladbach.md) |
| `03` | **Levante – Racing Santander** | `1 - 1` / `2 - 2` | `0 - 1` / **`1 - 2`** | **`1 - 0` / `1 - 3`** | `1.38` vs `1.79` (`3` vs `2` gr. occ.) · `9-5` corners · `4` j. | **EXACTE** (*Les deux marquent + `>= 3` buts*) + **vainqueur `v2` gagné sur `v1`** | [Reverse 03](03_levante_vs_racing_santander.md) |
| `04` | **Venezia – Bologna** | `0 - 0` / `0 - 2` | **`0 - 0`** / `0 - 2` | **`0 - 0` / `0 - 0`** | `1.29` vs `1.01` (`5` gr. occ. ratées) · `3-6` corners · `6` j. | **EXACTE** (*Venezia muet en `1re` MT* + MT `0-0` + `6` corners Bologne + `6` jaunes) | [Reverse 04](04_venezia_vs_bologna.md) |
| `05` | **Brest – Paris FC** | `0 - 0` / `0 - 1` | `0 - 0` / `1 - 1` | **`1 - 0` / `1 - 0`** | `1.48` vs `1.83` (`8` arrêts `Selvik` !) · `3-5` corners · `5` j. | **EXACTE** (*`1re` MT fermée `< 2` buts*) + **`Doumbia` (trouvé en `v2`) passeur décisif !** | [Reverse 05](05_brest_vs_paris_fc.md) |
| `06` | **Marítimo – Nacional** | `0 - 0` / `1 - 0` | `0 - 0` / `1 - 0` | **`0 - 1` / `1 - 2`** | `0.95` vs `0.54` (`2` buts sur `0.54` !) · `9-1` corners · `8` j. `2` r. | **Échec** (`3e` but à la `90e+3` ; mais `9-1` corners et `10` cartons justes) | [Reverse 06](06_maritimo_vs_nacional.md) |
| `07` | **FC Groningen – Willem II** | `2 - 0` / `3 - 1` | `2 - 0` / `3 - 0` | **`0 - 1` / `1 - 1`** | `2.95` vs `0.54` (`31` tirs à `8`, `4` gr. occ. ratées) · `6-1` corners | **Échec** (`1 - 1` malgré `2.95` attendu ; `6` corners Groningen juste) | [Reverse 07](07_groningen_vs_willem_ii.md) |

---

## 2. Enseignements majeurs : ce que la `v2` a apporté et ce que les `3` nouvelles planches corrigent

1. **`5 / 7` (`71 %`) de prédictions causales `v2` validées et `2` corrections décisives de feuilles de match** :
   - Sur **Levante `1 - 3` Racing (`03`)**, lire à `H-1` la mise sur le banc de `Roger Brugué` et `Etta Eyong` combinée aux `96` heures de repos de Levante a fait passer la `v2` du nul `2 - 2` à la **victoire visiteuse** (`0 - 3` encaissé par Levante après la `66e` minute, doublé du joker `Pablo García` sur passe d'`André Almeida`).
   - Sur **Brest `1 - 0` Paris FC (`05`)**, la presse locale (`Ouest-France`) a sauvé l'analyse d'une fausse absence de **`Kamory Doumbia` — auteur de la passe décisive du `1 - 0`** !
   - Sur les **corners et cartons (`Pistes 8 et 15`)**, le bilan est remarquable : `6` corners pour Bologne (`04`), `5 - 3` pour le Paris FC (`05`), `9 - 5` pour Levante mené (`03`), `9 - 1` pour Marítimo mené (`06`), `6 - 1` pour Groningen (`07`), `6` jaunes à Venise (`04`) et `8` jaunes + `2` rouges dans le derby de Madère (`06`).
2. **La cause n°1 des erreurs de score (`02`, `06`, `07`) est désormais verrouillée par `prematch_visuals.py`** :
   - Sur **Werder `3 - 3` Gladbach (`02`)**, **Groningen `1 - 1` Willem II (`07`)** et **Marítimo `1 - 2` Nacional (`06`)**, annoncer des cages inviolées (`2 - 0`, `3 - 0`, `1 - 0`) ou un `0 - 0` à la pause venait d'une **lecture partielle qui ignorait les buts encaissés par mi-temps, le découpage Domicile/Extérieur et le taux de cages inviolées** (`10 %` sur la saison et `80 %` de premières périodes en encaissant chez soi pour Marítimo avec un gardien à `-3.29`, `8 %` de cages inviolées pour Groningen à `92 %` de matchs avec buts des deux côtés, `0 %` de cages inviolées à l'extérieur et `5 / 5` premières périodes ouvertes pour Gladbach).
   - Désormais inscrite dans [`01_philosophie_et_fonctionnement.md`](../../methode/01_philosophie_et_fonctionnement.md), [`02_checklist_active.md`](../../methode/02_checklist_active.md) et [`07_index_erreurs_predictions.md`](../../methode/07_index_erreurs_predictions.md), l'obligation de générer et lire les **`3` planches PNG** avant toute analyse rend cet angle mort visuellement impossible à manquer.
