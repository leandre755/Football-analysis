# Partie 4 — Contrôle de Cohérence Factuel & Synthèse du Scénario (`Étape 4` — v1.1)

*Retour à la vue globale : [methode_analyse_pure.md](methode_analyse_pure.md) · Étape précédente : [etape_3_contexte_humain.md](etape_3_contexte_humain.md) · Étape suivante : [etape_5_analyse_inversee.md](etape_5_analyse_inversee.md).*

**Objectif** : auditer ton propre raisonnement contre les biais cognitifs (sans aucune cote), puis convertir $(\lambda_{\text{dom}}^3, \sigma_{\text{dom}}^3)$ et $(\lambda_{\text{ext}}^3, \sigma_{\text{ext}}^3)$ en sorties sportives **mathématiquement cohérentes entre elles** et figées avant le coup d'envoi.

---

## 1. Les 3 vérifications bloquantes de cohérence interne

### 1.1 Détecteur de variance (Finition & Gardien)
- Calculer sur les `5` derniers matchs de chaque équipe :
  - Delta offensif : `buts_marqués − npxG_créés`
  - Delta défensif : `buts_encaissés − npxG_concédés`
  - Performance gardien : `PSxG +/-` (si disponible ; sinon noter `null`).
- Si une équipe cumule une forte sur-réussite (attaque clinique improbable et/ou gardien ou défense en sur-performance massive), émettre une alerte **`regression_attendue`**.
- **Règle v1.1 (leçon `M6`)** : si le favori présente simultanément une forte sur-réussite offensive ET défensive, revérifier que ses victoires récentes n'ont pas biaisé positivement son évaluation psychologique ou contextuelle à l'Étape 3.

### 1.2 Audit anti-contradiction & Avocat du diable sportif (zéro cote)
- Énoncer explicitement la **faille n°1 du scénario favori** (symétriquement pour domicile et extérieur, sans référence aux bookmakers) : quel mécanisme concret ferait échouer le favori ? (possession stérile `npxG/tir` bas, série sans victoire, vulnérabilité CPA, ligne haute exposée, enjeu asymétrique).
- Vérifier qu'aucune phrase du scénario ne contredit les données brutes des Étapes 1 à 3.

### 1.3 Contrôle d'écart à l'ancre
- Comparer $(\lambda^3)$ aux espérances hybrides de l'Étape 1 $(\lambda^1)$.
- Si l'écart relatif $|\lambda^3 - \lambda^1| / \lambda^1$ dépasse **`20 %`** (`[P]`) hors Mode Rupture, exiger une justification causale majeure écrite et ajouter `+0,05` à $\sigma_{\text{équipe}}$ (`[P]`).

---

## 2. Conversion en livrables sportifs cohérents

### 2.1 Distribution de scores exacts (Gamma-Poisson indépendante par équipe)
Chaque équipe suit sa propre loi **Gamma-Poisson (Binomiale négative)** pilotée par son espérance $\lambda_{\text{équipe}}$ et sa propre incertitude $\sigma_{\text{équipe}}$ :
- Moyenne = $\lambda_{\text{équipe}}$, variance = $\lambda_{\text{équipe}} + \sigma_{\text{équipe}} \cdot \lambda_{\text{équipe}}^2$.
- Si $\sigma_{\text{équipe}} = 0$, la loi coïncide exactement avec une loi de Poisson.
- **Avantage clé (correctif v1.1)** : une équipe en **État 0 Stable** conserve une distribution nette ($\sigma \approx 0,04$) même si son adversaire est en **Mode Rupture** ($\sigma \approx 0,36$).

### 2.2 Probabilités `1 / N / 2` et Score exact prédit
- **Probabilités `1 / N / 2`** : somme exacte des probabilités de la matrice de scores $P(H = i, A = j)$ pour $i > j$ (`1`), $i = j$ (`N`) et $i < j$ (`2`). Total strictement égal à `100 %`.
- **Score exact prédit (correctif modal v1.1)** :
  - À fort $\sigma$, la sur-dispersion peut faire passer `0-0` en cellule brute n°1 même quand `P(1) > 50 %`.
  - Tu publies donc systématiquement : (a) le **score exact prédit cohérent avec l'issue dominante `1 / N / 2`** (cellule de plus forte probabilité dans l'issue dominante), et (b) le **Top 3 brut** de la matrice pour transparence totale.

### 2.3 Résultat Mi-Temps / Fin de Match (`MT / FM`)
- Pour chaque cellule $(i, j)$ de la matrice finale, conditionner les buts de 1re mi-temps selon deux lois **Binomiales indépendantes** $\text{Bin}(i, q_{\text{dom}})$ et $\text{Bin}(j, q_{\text{ext}})$ (`q = 0,44` par défaut `[P]`, ajusté par l'Étape 3).
- Ce théorème garantit que la somme des issues `MT / FM` terminant par `1`, `N` ou `2` égale **exactement** les probabilités `1 / N / 2`, quel que soit le niveau de $\sigma$.

### 2.4 Scénario chronologique en `6` tranches de `15` minutes
Décrire la dynamique attendue sur les `6` séquences (`0–15'`, `16–30'`, `31–45'`, `46–60'`, `61–75'`, `76–90+'`) : intensité d'entame, installation du match-up tactique, fenêtres CPA, bascule physique/remplacements et gestion de fin de match.

### 2.5 Indice de confiance `/10` (formule explicite)
$$\text{Confiance}_{/10} = \text{clip}_{[1,0 ; 9,5]}\!\left(10 \times \left[0,45 \cdot \left(1 - \frac{H(p)}{\ln 3}\right) + 0,55 \cdot \frac{1}{1 + 2,2 \cdot \bar{\sigma}}\right]\right)$$
avec $H(p) = -\sum_{c \in \{1,N,2\}} p_c \ln p_c$ (entropie des probabilités `1/N/2`) et $\bar{\sigma} = (\sigma_{\text{dom}}^3 + \sigma_{\text{ext}}^3) / 2$.

---

## 3. Gel horodaté obligatoire (Sortie vers Étape 5 et éventuel module externe)

Avant le coup d'envoi (`timestamp < target_kickoff`), tu figes de façon immuable :
1. Le dossier de données d'entrée (avec tous les champs `null` conservés).
2. Les résultats intermédiaires des Étapes 1 à 3 et les alertes de l'Étape 4.
3. Le verdict sportif final (`1/N/2`, score exact, Top 3 brut, `MT/FM`, scénario `6×15` min, `confidence_10`).
