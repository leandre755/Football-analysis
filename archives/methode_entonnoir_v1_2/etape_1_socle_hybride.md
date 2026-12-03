# Partie 1 — Socle de Base Hybride Emboîté (`Étape 1` — v1.2)

*Retour à la vue globale : [methode_analyse_pure.md](methode_analyse_pure.md) · Étape suivante : [etape_2_tactique_h2h.md](etape_2_tactique_h2h.md) · Règles de rendu : [regles_redaction_rendu.md](regles_redaction_rendu.md).*

**Objectif** : estimer la puissance offensive et défensive réelle de chaque équipe **pour le XI probable et l'entraîneur du jour**, en corrigeant les scores chanceux et les changements d'effectif **sans jamais confondre un affaiblissement (`A → B`) avec un retour des titulaires (`B → A`)**.

---

## 1. Entrées requises (strictement pré-match, symétriques domicile / extérieur)

- `6` à `10` derniers matchs de championnat (`match_date < target_kickoff`) : date, lieu, `npxG` créés/concédés, buts réels, `PSxG +/-` du gardien (si disponible), indices offensif/défensif de chaque adversaire affronté.
- Bilan saisonnier avant le match (pour ancrer le *prior* propre à l'équipe) et indice de force de ligue (si confrontation inter-championnats).
- Entraîneur du jour : ancienneté en nombre de matchs dirigés sur cette équipe, profil tactique historique vérifié (nullable).
- **Double référence d'effectif obligatoire (ajout v1.2)** :
  1. **XI-Type Saison (`Équipe A`)** : les `11` joueurs les plus titularisés / ayant le plus grand volume de minutes **en championnat + matchs majeurs sur toute la saison en cours** (jamais pollué par les coupes nationales secondaires).
  2. **XI de l'échantillon récent (`5` derniers matchs de championnat)** : pour savoir quels joueurs ont réellement produit les `npxG` récents.
  *(Si les minutes saisonnières ne sont pas vérifiables : marquer `xi_type_saison = null`, interdire tout diagnostic « équipe remaniée / équipe bis » et ajouter `+0,08` à $\sigma_{\text{équipe}}$ `[P]`.)*

---

## 2. Brique 1.1 — Socle collectif ajusté (base stable)

1. **Échelle homogène `npxG` + pénaltys séparés** :
   - Travailler en `npxG` (occasions hors pénalty) rapportés à la moyenne de ligue en `npxG` par équipe ($\mu_{\text{npxG}} \approx 1,20$ `[P]`).
   - Ajouter ensuite une constante séparée de pénaltys attendus ($\lambda_{\text{pen}} \approx 0,11$ par équipe `[P]`).
   - Si `npxG` est `null` sur un match passé : repli sur les buts réels + alerte `donnees_degradees` + `+0,06` sur $\sigma_{\text{équipe}}$ (`[P]`).
   - Relever séparément le `PSxG +/-` du gardien (audit variance Étape 4 et impact changement de gardien).
2. **Pondération temporelle SANS double avantage domicile** :
   - Décroissance temporelle par demi-vie $H = 45$ jours (`[P]`) : $w_k = 2^{-\Delta d_k / 45}$.
   - **Normalisation neutre** : normaliser chaque match passé selon le lieu où il a été joué (diviser les performances à domicile par `1,08` et celles à l'extérieur par `0,92` `[P]`), puis appliquer **une seule fois** l'avantage domicile du jour ($h_{\text{dom}} = 1,10$, $h_{\text{ext}} = 0,90$ `[P]`, ou `1,00 / 1,00` en terrain neutre).
3. **Ajustement à la force de l'adversaire (Strength of Schedule)** :
   - Diviser les `npxG` créés par l'indice défensif de l'adversaire ; diviser les `npxG` concédés par son indice offensif.
   - Si l'indice adversaire est `null` : estimer par tiers de classement (Top 6 ≈ `0,85` déf / `1,18` att ; Milieu ≈ `1,00` ; Bas 6 ≈ `1,15` déf / `0,85` att `[P]`) et le signaler.
4. **Régularisation bayésienne ancrée sur le niveau saisonnier de l'équipe** :
   - Calculer le *prior* saisonnier propre à l'équipe ($\alpha_{\text{saison}}, \beta_{\text{saison}}$ sur la saison en cours avant coup d'envoi, légèrement lissé vers $\mu_{\text{npxG}}$ si `< 8` matchs joués).
   - Ramener la forme récente vers ce **prior propre** avec $k_0 = 2,0$ (`[P]`) :
     $$\alpha_{\text{base}} = \frac{\sum w_k \cdot \text{att\_adj}_k + k_0 \cdot \alpha_{\text{saison}}}{W + k_0}, \qquad \beta_{\text{base}} = \frac{\sum w_k \cdot \text{def\_adj}_k + k_0 \cdot \beta_{\text{saison}}}{W + k_0}$$
5. **Échelle inter-championnats & espérances de référence** :
   - Entre deux ligues différentes, appliquer le ratio $R = L_{\text{dom}} / L_{\text{ext}}$ avec exposant $\gamma = 0,85$ (`[P]`).
   - Espérances de référence (onze type stable) :
     $$\lambda_{\text{dom}}^0 = \frac{\alpha_{\text{dom,base}} \cdot \beta_{\text{ext,base}}}{\mu_{\text{npxG}}} \cdot h_{\text{dom}} \cdot R^{\gamma} + \lambda_{\text{pen}}, \qquad \lambda_{\text{ext}}^0 = \frac{\alpha_{\text{ext,base}} \cdot \beta_{\text{dom,base}}}{\mu_{\text{npxG}}} \cdot h_{\text{ext}} \cdot R^{-\gamma} + \lambda_{\text{pen}}$$

---

## 3. Brique 1.2 — Détecteur de stabilité à double référence (corrigé v1.2)

Incertitude initiale par équipe : $\sigma_{0,\text{équipe}} = 0,04$ (`[P]`). Avant de classer une équipe en `0 / 1 / 2`, tu qualifies obligatoirement la **direction signée** de sa composition en croisant `XI du jour` avec `XI-Type Saison (A)` et `XI récent 5 matchs` :

| Transition | Ce que montrent les preuves (`[PROUVÉ]`) | Interprétation exacte | Régime déclenché |
|---|---|---|---|
| **`A → A`** | Le XI du jour correspond au XI-Type Saison (`0` absent majeur) et au XI récent. | Continuité pleine. | **État 0 — Stable** |
| **`B → A`** | Des joueurs changent vs les 5 derniers matchs, mais les entrants font partie du **XI-Type Saison** (retour de cadres après rotation/blessure). | **Renforcement / retour à la normale** (jamais un malus de remaniement !). | **État 0 ou 1 positif** (recalage sur le prior saisonnier `A`, pas de Mode Rupture négatif) |
| **`A → B` (léger)** | `1` à `3` titulaires du **XI-Type Saison** absents, remplacés par des joueurs hors XI-Type Saison (un remplacement entre deux co-titulaires de niveau équivalent ne compte pas comme rupture). | Affaiblissement ciblé. | **État 1 — Mode Normal (Forme faible)** |
| **`A → B` (lourd) ou Rupture** | Nouvel entraîneur (`< 5` matchs `[P]`), **ou** `>= 4` titulaires du **XI-Type Saison** remplacés par des joueurs secondaires (`[P]`), **ou** `3` titulaires absents pesant `>= 40 %` des `npxG + xA`, **ou** charnière centrale recomposée (`>= 2` axiaux du XI-Type Saison absents). | Rupture structurelle réelle. | **État 2 — Mode Rupture (Forme forte)** |

**Verrou anti-illusion (v1.2)** : un changement entre deux joueurs partageant régulièrement le temps de jeu sur la saison (rotation habituelle poste pour poste) est classé **`neutre` (`0`)** et **ne doit pas incrémenter le compteur de rupture**.

---

## 4. Brique 1.3 — Moteur de correction différentielle (Données + Raisonnement causal `[PROUVÉ]`)

### 4.1 En État 0 (`A → A`) ou Retour des cadres (`B → A`)
- En `A → A` : aucune correction d'effectif ; $\sigma_{\text{équipe}}^1 = 0,04$.
- En `B → A` : si les `5` derniers matchs contenaient des matchs joués en équipe B, réduire leur poids au profit du **prior saisonnier Équipe A** ($\alpha_{\text{saison}}, \beta_{\text{saison}}$) afin que le retour des cadres ne soit pas pénalisé par les chiffres de l'équipe B ; ajouter uniquement `+0,02` à $\sigma_{\text{équipe}}$ si un cadre revient de longue blessure sans rythme (`[P]`).

### 4.2 En État 1 (Mode Normal — `A → B` léger)
Pour chaque véritable absence prouvée d'un titulaire du XI-Type Saison (`sortant → entrant`) :
1. **Volet quantitatif (VORP régularisé)** : différence marginale `(entrant − sortant)` par 90 min pondérée par $s = m / (m + 900)$ (`[P]`). Si `m` ou VORP est `[NULL]` : ne rien inventer, relais au volet causal + `+0,06` sur $\sigma_{\text{équipe}}$ (`[P]`).
2. **Volet raisonnement causal (Matrice des 6 rôles structurels)** : `sole_pivot`, `primary_creator`, `primary_finisher`, `sweeper_gk`, `aerial_anchor`, `pace_outlet` — gravité `minor` (`±0,04`), `moderate` (`±0,09`), `structural` (`±0,16`) (`[P]`), **chaîne de preuve `[PROUVÉ]` obligatoire**.
3. **Anti-double comptage & plafond** : $\max(|d_{\text{data}}|, |d_{\text{causal}}|) + 0,35 \cdot \min(|d_{\text{data}}|, |d_{\text{causal}}|)$ (`[P]`), cumul plafonné à `[-35 %, +25 %]` (`[P]`).

### 4.3 En État 2 (Mode Rupture — `A → B` lourd ou Rupture coach/charnière)
1. **Repli fidèle à l'effectif** : si la note individuelle du XI aligné est `[NULL]`, replier vers le **prior saisonnier de l'équipe** ($\alpha_{\text{saison}}, \beta_{\text{saison}}$) — jamais vers $\mu_{\text{npxG}}$.
2. **Transition progressive d'entraîneur** : si le nouveau coach a déjà dirigé $n \in \{1, 2, 3, 4\}$ matchs, isoler son propre sous-échantillon avec poids croissant $w_{\text{nouveau}} = 0,20 \cdot n$ (`[P]`). À $n = 0$, combiner prior d'effectif + profil historique vérifié du coach (sans bonus `+15 %` non sourcé) + ruptures causales prouvées (dont `+0,22` sur $\beta$ si charnière recomposée `[P]`).
3. **Hausse ciblée de $\sigma_{\text{équipe}}$ uniquement** : `+0,22` (coach à `0` match, dégressif de `0,04` par match dirigé), `+0,16` (vraie rotation `A → B` `>= 4` cadres), `+0,14` (charnière recomposée), `+0,10` (prior XI absent) (`[P]`).

---

## 5. Sorties transmises à l'Étape 2

- Espérances hybrides $(\lambda_{\text{dom}}^1, \lambda_{\text{ext}}^1)$, ratings ajustés $(\alpha_1, \beta_1)$ et transition prouvée (`A→A`, `B→A`, `A→B`).
- Régime individuel de chaque équipe (`0`, `1` ou `2`) et incertitudes séparées $(\sigma_{\text{dom}}^1, \sigma_{\text{ext}}^1)$.
- Table des absences vérifiées (avec minutes saisonnières), justifications `[PROUVÉ]` et alertes `[NULL]`.
