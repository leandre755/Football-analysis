> **Note d'archive (`2026-11-25`)** — Ce document conserve à titre de référence historique la spécification mathématique et le script Python `MatchIndexEngine` (`vitibet_engine.py`) transmis par le mainteneur. Son fonctionnement concret de terrain a été extrait en français simple dans [`../methode/02_checklist_active.md`](../methode/02_checklist_active.md) (Lignes 1 et 2), sans formules figées, sans probabilités polynomiales et sans conseils de pari ni cotes (règle du Double-Aveugle).
>
> **Limites techniques relevées lors de l'audit (`5` points)** :
> 1. À équilibre parfait (`INDEX = 0.00`), le polynôme cubique produit `37 %` pour l'extérieur contre `36 %` pour le domicile alors que `classify_tip` affiche `1X`.
> 2. `power_away = -power_home` réduit les deux équipes à un simple écart relatif, masquant la différence entre un duel de grosses attaques et un duel stérile.
> 3. Ajouter un bonus fixe `home_advantage_goals = 0.22` par-dessus la fenêtre domicile/extérieur (`45 %`) recompte partiellement l'avantage du terrain une seconde fois.
> 4. Les compteurs bruts de buts et de points ignorent les scores trompeurs (carton rouge précoce, finition extrême, gardien) et le niveau des adversaires affrontés.
> 5. Les modules `tip` (`1`/`1X`/`X2`/`2`) et `Value Bet` (`best_edge > 0.04` sans retrait explicite d'*overround*) relèvent de la couche pronostics facultative et sont exclus de l'analyse sportive pure.

---

# Documentation Technique & Mathématique Exhaustive — Moteur `MatchIndexEngine`

Ce document constitue la référence technique, mathématique et algorithmique complète de notre méthode de modélisation prédictive footballistique (`MatchIndexEngine`). Il détaille l'intégralité du pipeline, depuis la collecte et la validation des données brutes jusqu'au calcul des sous-indices de force et de dynamique récente, la synthèse des buts attendus ($\hat{G}_H, \hat{G}_A$), la dérivation de l'**INDEX**, la projection des probabilités ($1 / X / 2$), l'attribution du score exact, la détection de *Value Bets*, ainsi que toutes les subtilités, cas limites et réglages avancés à connaître.

---

## 1. Philosophie Générale et Architecture du Modèle

Le football est un sport à faible score (*low-scoring game*) où la variance à court terme et l'asymétrie du terrain (avantage à domicile) faussent régulièrement les moyennes globales sur une saison entière.

Pour neutraliser ces biais tout en restant 100 % déterministe et explicable, notre méthode décompose l'évaluation d'une affiche opposant une équipe hôte ($H$, *Home*) à une équipe visiteuse ($A$, *Away*) selon **trois fenêtres d'observation complémentaires** :

1. **La Force Spécifique au Terrain (`venue`, poids par défaut $w_{\text{venue}} = 45\%$)** : évalue l'équipe $H$ *exclusivement sur ses matchs joués à domicile* et l'équipe $A$ *exclusivement sur ses matchs joués à l'extérieur*.
2. **La Dynamique Récente (`form`, poids par défaut $w_{\text{form}} = 35\%$)** : évalue l'état de forme immédiat des deux clubs sur leurs **6 derniers matchs disputés** (tous terrains confondus).
3. **La Puissance Structurelle de Saison (`overall`, poids par défaut $w_{\text{overall}} = 20\%$)** : stabilise l'estimation à l'aide du bilan global cumulé depuis le début du championnat.

Sur chacune de ces trois fenêtres, la méthode ne se contente pas de regarder les buts : elle croise **la capacité offensive et la perméabilité défensive** (en buts par match) avec **l'efficacité compétitive réelle** (en points pris par match).

---

## 2. Prérequis et Règle de Validité Statistique (Le Seuil des 6 Matchs)

Avant tout calcul, le moteur applique un filtre de sécurité statistique (`is_valid`) pour éviter les extrapolations aberrantes en tout début de saison (journées 1 à 5).

### 2.1. Les 4 conditions cumulatives de validité
Un match est déclaré statistiquement valide (`is_valid = True`) si et seulement si :
$$\text{all\_p}_H \ge 6 \quad \text{et} \quad \text{all\_p}_A \ge 6 \quad \text{et} \quad \text{home\_p}_H \ge 3 \quad \text{et} \quad \text{away\_p}_A \ge 3$$

| Variable | Signification | Seuil minimum requis | Justification statistique |
| :--- | :--- | :--- | :--- |
| `all_p_H` | Matchs totaux joués par l'équipe à domicile | $\ge 6$ matchs | Permet de remplir intégralement la fenêtre de forme de 6 matchs. |
| `all_p_A` | Matchs totaux joués par l'équipe à l'extérieur | $\ge 6$ matchs | Permet de remplir intégralement la fenêtre de forme de 6 matchs. |
| `home_p_H` | Matchs joués à domicile par l'équipe qui reçoit | $\ge 3$ matchs | Évite qu'un seul carton ou carton rouge à domicile ne déforme le taux `GF/GA` terrain. |
| `away_p_A` | Matchs joués à l'extérieur par l'équipe visiteuse | $\ge 3$ matchs | Évite qu'un seul déplacement extrême ne fausse la moyenne extérieure. |

### 2.2. Comportement en cas d'échantillon insuffisant
- Si l'une de ces 4 conditions n'est pas remplie (`is_valid = False`), le moteur signale que l'échantillon est partiel (`?` ou avertissement de faible confiance).
- Dans le code, un garde-fou mathématique `max(1, p)` empêche toute division par zéro même si un utilisateur force une simulation avec `0` match joué.

---

## 3. Structure des Données d'Entrée (`TeamStats`)

Pour chaque équipe, le moteur requiert exactement **12 compteurs entiers** répartis sur les 3 tables de championnat (Global, Domicile/Extérieur, Forme 6 derniers matchs) :

| Fenêtre | Matchs joués ($P$) | Buts marqués ($GF$) | Buts encaissés ($GA$) | Points cumulés ($PTS$) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Bilan Global Saison** | `all_p` | `all_gf` | `all_ga` | `all_pts` |
| **2a. Bilan à Domicile** (utilisé si l'équipe reçoit) | `home_p` | `home_gf` | `home_ga` | `home_pts` |
| **2b. Bilan à l'Extérieur** (utilisé si l'équipe se déplace) | `away_p` | `away_gf` | `away_ga` | `away_pts` |
| **3. Forme Récente (6 derniers matchs)** | `form_p` ($\le 6$) | `form_gf` | `form_ga` | `form_pts` ($\le 18$) |

### Détail important à savoir sur les données d'entrée
- **Points vs Victoires/Nuls/Défaites** : Il n'est pas nécessaire de saisir séparément les victoires ($W$), nuls ($D$) et défaites ($L$), car la variable $\text{PTS} = 3W + 1D$ condense déjà parfaitement l'information de rendement compétitif.
- **Pénalités administratives** : Si un club subit un retrait de points administratif par la fédération (ex. $-3$ points sur tapis vert), il faut toujours renseigner dans le moteur les **points sportifs réellement acquis sur le terrain** ($3W + D$), sinon la puissance sportive de l'équipe sera artificiellement sous-évaluée.

---

## 4. Étape 1 : Normalisation en Taux par Match

Le calendrier d'un championnat comporte souvent des matchs en retard (une équipe a joué $5$ matchs à domicile tandis que son adversaire a joué $6$ matchs à l'extérieur). Le moteur commence donc par ramener tous les compteurs à des **moyennes par match disputé** sur chaque fenêtre $k \in \{\text{venue}, \text{form}, \text{all}\}$.

### 4.1. Fenêtre Terrain Spécifique ($k = \text{venue}$)
Pour l'équipe $H$ (observée uniquement à domicile) :
$$\text{GF}_{H,\text{venue}} = \frac{\text{home\_gf}_H}{\max(1, \text{home\_p}_H)}, \quad \text{GA}_{H,\text{venue}} = \frac{\text{home\_ga}_H}{\max(1, \text{home\_p}_H)}, \quad \text{PTS}_{H,\text{venue}} = \frac{\text{home\_pts}_H}{\max(1, \text{home\_p}_H)}$$

Pour l'équipe $A$ (observée uniquement à l'extérieur) :
$$\text{GF}_{A,\text{venue}} = \frac{\text{away\_gf}_A}{\max(1, \text{away\_p}_A)}, \quad \text{GA}_{A,\text{venue}} = \frac{\text{away\_ga}_A}{\max(1, \text{away\_p}_A)}, \quad \text{PTS}_{A,\text{venue}} = \frac{\text{away\_pts}_A}{\max(1, \text{away\_p}_A)}$$

### 4.2. Fenêtre Dynamique Récente ($k = \text{form}$, 6 derniers matchs)
Pour l'équipe $H$ :
$$\text{GF}_{H,\text{form}} = \frac{\text{form\_gf}_H}{\max(1, \text{form\_p}_H)}, \quad \text{GA}_{H,\text{form}} = \frac{\text{form\_ga}_H}{\max(1, \text{form\_p}_H)}, \quad \text{PTS}_{H,\text{form}} = \frac{\text{form\_pts}_H}{\max(1, \text{form\_p}_H)}$$

Pour l'équipe $A$ :
$$\text{GF}_{A,\text{form}} = \frac{\text{form\_gf}_A}{\max(1, \text{form\_p}_A)}, \quad \text{GA}_{A,\text{form}} = \frac{\text{form\_ga}_A}{\max(1, \text{form\_p}_A)}, \quad \text{PTS}_{A,\text{form}} = \frac{\text{form\_pts}_A}{\max(1, \text{form\_p}_A)}$$

### 4.3. Fenêtre Bilan Global Saison ($k = \text{all}$)
Pour l'équipe $H$ et l'équipe $A$ sur l'ensemble du championnat :
$$\text{GF}_{H,\text{all}} = \frac{\text{all\_gf}_H}{\max(1, \text{all\_p}_H)}, \quad \text{GA}_{H,\text{all}} = \frac{\text{all\_ga}_H}{\max(1, \text{all\_p}_H)}, \quad \text{PTS}_{H,\text{all}} = \frac{\text{all\_pts}_H}{\max(1, \text{all\_p}_H)}$$
$$\text{GF}_{A,\text{all}} = \frac{\text{all\_gf}_A}{\max(1, \text{all\_p}_A)}, \quad \text{GA}_{A,\text{all}} = \frac{\text{all\_ga}_A}{\max(1, \text{all\_p}_A)}, \quad \text{PTS}_{A,\text{all}} = \frac{\text{all\_pts}_A}{\max(1, \text{all\_p}_A)}$$

---

## 5. Étape 2 : Calcul des Buts Attendus Croisés et de l'Efficacité en Points

C'est ici que réside le cœur mathématique de l'évaluation de la **Force** et de la **Dynamique Récente**.

### 5.1. Le Croisement Attaque vs Défense ($\text{EG}_{H,k}$ et $\text{EG}_{A,k}$)
Le nombre de buts qu'une équipe $H$ est susceptible de marquer contre une équipe $A$ dépend à parts égales de la **capacité offensive de $H$** ($\text{GF}_{H,k}$) et de la **vulnérabilité défensive de $A$** ($\text{GA}_{A,k}$). Inversement, les buts attendus pour $A$ croisent l'attaque de $A$ ($\text{GF}_{A,k}$) et les buts concédés par la défense de $H$ ($\text{GA}_{H,k}$).

Pour chacune des trois fenêtres $k \in \{\text{venue}, \text{form}, \text{all}\}$ :
$$\text{EG}_{H,k} = \frac{\text{GF}_{H,k} + \text{GA}_{A,k}}{2.0}$$
$$\text{EG}_{A,k} = \frac{\text{GF}_{A,k} + \text{GA}_{H,k}}{2.0}$$

#### Propriété algébrique remarquable à retenir
Si l'on calcule la différence entre les buts attendus croisés de $H$ et de $A$ sur une fenêtre $k$ :
$$\text{EG}_{H,k} - \text{EG}_{A,k} = \frac{\text{GF}_{H,k} + \text{GA}_{A,k} - \text{GF}_{A,k} - \text{GA}_{H,k}}{2} = \frac{(\text{GF}_{H,k} - \text{GA}_{H,k}) - (\text{GF}_{A,k} - \text{GA}_{A,k})}{2}$$
Autrement dit :
- Le **total** $\text{EG}_{H,k} + \text{EG}_{A,k}$ mesure le **rythme offensif du match** (match ouvert à $3.5$ buts ou match fermé à $1.8$ but).
- L'**écart** $\text{EG}_{H,k} - \text{EG}_{A,k}$ mesure exactement la **demi-différence des goal-averages par match** entre les deux équipes.

### 5.2. Le Différentiel d'Efficacité Compétitive en Points ($\Delta\text{Pts}_k$)
Pourquoi le goal-average seul est-il insuffisant ?
Prenons deux équipes sur leurs 6 derniers matchs :
- **Équipe 1** : gagne un match $5\text{-}0$, fait un nul $0\text{-}0$ et perd quatre matchs $0\text{-}1$. Bilan : $5$ buts marqués, $4$ encaissés ($\text{Diff} = +1$), mais seulement **$4$ points sur $18$** ($1\text{V}, 1\text{N}, 4\text{D}$).
- **Équipe 2** : gagne quatre matchs $1\text{-}0$, fait un nul $0\text{-}0$ et perd un match $0\text{-}3$. Bilan : $4$ buts marqués, $3$ encaissés ($\text{Diff} = +1$), mais **$13$ points sur $18$** ($4\text{V}, 1\text{N}, 1\text{D}$).

Si un algorithme ne regardait que les buts marqués et encaissés, il jugerait ces deux équipes identiques ($\text{Diff} = +1$). Pour corriger ce piège classique, notre moteur calcule sur chaque fenêtre $k$ l'écart de rendement en points par match, divisé par $3.0$ (le maximum de points par match) afin de le normaliser sur l'intervalle $[-1.00, +1.00]$ :
$$\Delta\text{Pts}_k = \frac{\text{PTS}_{H,k} - \text{PTS}_{A,k}}{3.0}$$

- Si $H$ a gagné tous ses matchs ($3.0\text{ pts/m}$) et $A$ a tout perdu ($0.0\text{ pt/m}$), alors $\Delta\text{Pts}_k = +1.00$.
- Si les deux équipes prennent le même nombre de points par match, $\Delta\text{Pts}_k = 0.00$.

### 5.3. Formules des Sous-Indices (`power_home`, `power_away`, `form_diff`)
Le moteur expose trois indicateurs diagnostiques directement lisibles :

1. **Force Terrain Domicile (`power_home`)** :
$$\text{power\_home} = \text{round}\Big(\left(\text{EG}_{H,\text{venue}} - \text{EG}_{A,\text{venue}}\right) + 0.65 \times \Delta\text{Pts}_{\text{venue}}, \; 2\Big)$$
2. **Force Terrain Extérieur (`power_away`)** :
$$\text{power\_away} = -\text{power\_home} = \text{round}\Big(\left(\text{EG}_{A,\text{venue}} - \text{EG}_{H,\text{venue}}\right) - 0.65 \times \Delta\text{Pts}_{\text{venue}}, \; 2\Big)$$
3. **Différentiel de Dynamique Récente sur 6 Matchs (`form_diff`)** :
$$\text{form\_diff} = \text{round}\Big(\left(\text{EG}_{H,\text{form}} - \text{EG}_{A,\text{form}}\right) + 0.75 \times \Delta\text{Pts}_{\text{form}}, \; 2\Big)$$

> **Astuce à savoir** : Pourquoi le coefficient des points est-il de **$0.75$** sur la forme récente contre **$0.65$** sur le terrain ? Parce que sur une fenêtre courte de 6 rencontres, la dynamique psychologique (enchaîner des victoires et engranger des points) est un prédicteur plus fort que l'ampleur brute des scores.

---

## 6. Étape 3 : Synthèse des Buts Attendus Finaux ($G_H$ et $G_A$) et de l'INDEX

Une fois les trois fenêtres évaluées, le moteur les fusionne pour calculer l'espérance de buts finale de l'équipe à domicile ($G_H$) et de l'équipe à l'extérieur ($G_A$).

### 6.1. Pondération multi-fenêtres et avantage du terrain
Avec les poids par défaut ($w_{\text{venue}} = 0.45$, $w_{\text{form}} = 0.35$, $w_{\text{overall}} = 0.20$, dont la somme vaut $1.00$) et le paramètre d'avantage intrinsèque à domicile $h_{\text{adv}} = 0.22$ :

1. **Différentiel de points combiné** :
$$\Delta\text{Pts}_{\text{comb}} = w_{\text{venue}}\,\Delta\text{Pts}_{\text{venue}} + w_{\text{form}}\,\Delta\text{Pts}_{\text{form}} + w_{\text{overall}}\,\Delta\text{Pts}_{\text{all}}$$

2. **Buts attendus finaux pour l'équipe à domicile ($G_H$)** :
$$G_H = \max\Big(0.35, \; w_{\text{venue}}\,\text{EG}_{H,\text{venue}} + w_{\text{form}}\,\text{EG}_{H,\text{form}} + w_{\text{overall}}\,\text{EG}_{H,\text{all}} + 0.50\,h_{\text{adv}} + 0.18\,\max(0, \Delta\text{Pts}_{\text{comb}})\Big)$$

3. **Buts attendus finaux pour l'équipe à l'extérieur ($G_A$)** :
$$G_A = \max\Big(0.30, \; w_{\text{venue}}\,\text{EG}_{A,\text{venue}} + w_{\text{form}}\,\text{EG}_{A,\text{form}} + w_{\text{overall}}\,\text{EG}_{A,\text{all}} - 0.25\,h_{\text{adv}} + 0.18\,\max(0, -\Delta\text{Pts}_{\text{comb}})\Big)$$

#### Les 3 subtilités techniques de cette équation
- **Répartition asymétrique de l'avantage domicile ($+0.50\,h_{\text{adv}}$ vs $-0.25\,h_{\text{adv}}$)** : Avec $h_{\text{adv}} = 0.22$, l'équipe qui reçoit bénéficie d'un bonus structurel de $+0.11$ but et le visiteur subit une pénalité de $-0.055$ but (soit un écart net de $+0.165$ but à statistiques strictement identiques, ce qui équivaut à un $\text{INDEX}$ de base de $+0.33$ reflétant l'avantage historique du terrain au football).
- **Bonus unilatéral de domination en points ($\max(0, \pm\Delta\text{Pts}_{\text{comb}})$)** : Le bonus de $+0.18\,\Delta\text{Pts}_{\text{comb}}$ est attribué **uniquement** au compteur de buts de l'équipe qui domine au rendement en points. Cela évite de réduire artificiellement le score attendu de l'outsider en dessous des seuils réalistes tout en creusant l'écart en faveur du favori.
- **Planchers de sécurité ($0.35$ et $0.30$)** : En football professionnel, aucune équipe n'a une espérance de buts nulle ou négative avant le coup d'envoi. Les bornes inférieures $G_H \ge 0.35$ et $G_A \ge 0.30$ garantissent la stabilité des calculs même face à des défenses invaincues ($0$ but encaissé en 5 matchs).

### 6.2. L'Équation Fondamentale de l'INDEX
L'**INDEX** est défini comme **le double de la différence de buts prédite** entre l'équipe à domicile et l'équipe à l'extérieur :
$$\Delta G = G_H - G_A$$
$$\text{INDEX} = \text{round}\big(2.0 \times (G_H - G_A), \; 2\big)$$

#### Comment lire instantanément n'importe quelle valeur d'INDEX :
- **Signe `+` (positif)** : avantage à l'équipe à **domicile**.
- **Signe `-` (négatif)** : avantage à l'équipe à **l'extérieur**.
- **Valeur absolue $|\text{INDEX}|$** : divisez par $2$ pour connaître l'écart de buts exact attendu :
  - $\text{INDEX} = 0.00 \implies$ écart de $0.00$ but (équilibre parfait).
  - $\text{INDEX} = +1.00 \implies$ domicile favori de $+0.50$ but (bascule vers la victoire sèche `1`).
  - $\text{INDEX} = +2.00 \implies$ domicile favori de $+1.00$ but franc.
  - $\text{INDEX} = +3.50 \implies$ domicile favori de $+1.75$ but (domination écrasante, score type $3\text{:}1$).
  - $\text{INDEX} = -4.00 \implies$ extérieur favori de $-2.00$ buts (score type $1\text{:}3$ ou $0\text{:}2$).

---

## 7. Étape 4 : Conversion de l'INDEX en Probabilités ($1 / X / 2$)

Pour convertir l'indice continu $\text{INDEX}$ en pourcentages de probabilité de victoire à domicile ($P_1$), de match nul ($P_X$) et de victoire à l'extérieur ($P_2$), le moteur utilise un **modèle polynomial cubique borné et normalisé**.

### 7.1. Pourquoi un polynôme de degré 3 plutôt qu'une droite linéaire ?
La relation entre l'écart de buts attendu et la probabilité de victoire n'est pas linéaire :
- Autour de $\text{INDEX} = 0$, chaque dixième d'INDEX fait varier rapidement les probabilités $P_1$ et $P_2$ ($\approx 11.4\%$ par point d'INDEX), tandis que la probabilité de match nul $P_X$ atteint son sommet ($\approx 27\text{--}30\%$).
- Aux valeurs fortes ($|\text{INDEX}| > 3.0$), la courbe s'infléchit en forme de « S » (sigmoïde) pour approcher asymptotiquement $85\text{--}90\%$ sans jamais dépasser $100\%$, tandis que la probabilité de match nul chute vers $8\text{--}13\%$.

### 7.2. Équations exactes de projection
Soit $x = \max(-6.5, \min(6.5, \text{INDEX}))$ l'INDEX borné dans l'intervalle de sécurité $[-6.5, +6.5]$ :

$$P_{1,\text{raw}}(x) = -0.1106\,x^3 + 0.4768\,x^2 + 11.3845\,x + 35.9907$$
$$P_{X,\text{raw}}(x) = -0.0175\,x^3 - 0.9314\,x^2 - 0.1838\,x + 27.1726$$
$$P_{2,\text{raw}}(x) = +0.1281\,x^3 + 0.4546\,x^2 - 11.2006\,x + 36.8367$$

### 7.3. Bornage de sécurité et normalisation exacte à $100\%$
Pour garantir qu'aucune probabilité ne sorte des limites physiques lors d'écarts historiques ($|\text{INDEX}| > 5$), chaque valeur brute est bornée :
$$P_{1,\text{clamp}} = \text{clamp}(P_{1,\text{raw}}, \; 2.0, \; 92.0)$$
$$P_{X,\text{clamp}} = \text{clamp}(P_{X,\text{raw}}, \; 5.0, \; 33.0)$$
$$P_{2,\text{clamp}} = \text{clamp}(P_{2,\text{raw}}, \; 2.0, \; 92.0)$$

Puis normalisée à une somme entière strictement égale à $100\%$ :
$$S = P_{1,\text{clamp}} + P_{X,\text{clamp}} + P_{2,\text{clamp}}$$
$$P_1 = \text{round}\left(\frac{100 \times P_{1,\text{clamp}}}{S}\right), \quad P_2 = \text{round}\left(\frac{100 \times P_{2,\text{clamp}}}{S}\right), \quad P_X = 100 - P_1 - P_2$$

### 7.4. Table de correspondance rapide INDEX $\leftrightarrow$ Probabilités

| Valeur INDEX | Écart de buts prédit ($\Delta G$) | $P_1$ (Domicile) | $P_X$ (Match Nul) | $P_2$ (Extérieur) | Conseil (`tip`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **$-4.50$** | $-2.25$ buts | $5\%$ | $9\%$ | $86\%$ | **`2`** |
| **$-3.00$** | $-1.50$ but | $11\%$ | $19\%$ | $70\%$ | **`2`** |
| **$-2.00$** | $-1.00$ but | $16\%$ | $24\%$ | $60\%$ | **`2`** |
| **$-1.00$** | $-0.50$ but | $25\%$ | $27\%$ | $48\%$ | **`2`** |
| **$-0.50$** | $-0.25$ but | $30\%$ | $27\%$ | $43\%$ | **`X2`** |
| **$0.00$** | $0.00$ but | $36\%$ | $27\%$ | $37\%$ | **`1X`** |
| **$+0.50$** | $+0.25$ but | $42\%$ | $27\%$ | $31\%$ | **`1X`** |
| **$+1.00$** | $+0.50$ but | $48\%$ | $26\%$ | $26\%$ | **`1`** |
| **$+2.00$** | $+1.00$ but | $60\%$ | $23\%$ | $17\%$ | **`1`** |
| **$+3.00$** | $+1.50$ but | $71\%$ | $18\%$ | $11\%$ | **`1`** |
| **$+4.50$** | $+2.25$ buts | $87\%$ | $7\%$ | $6\%$ | **`1`** |

---

## 8. Étape 5 : Règles de Décision (`tip`), Codes Couleurs et Score Exact

### 8.1. Matrice des Conseils (`classify_tip`)
Le moteur classe chaque rencontre dans l'une des **4 catégories de décision** selon la valeur de l'INDEX :

| Intervalle d'INDEX | Conseil (`tip`) | Code Couleur (`tip_color`) | Probabilité associée | Interprétation tactique |
| :--- | :--- | :--- | :--- | :--- |
| **$\text{INDEX} \ge +1.00$** | **`1`** | `DARK_GREEN` (Vert foncé) | $P_1 \ge 48\%$ | **Victoire sèche à domicile** : avantage franc d'au moins $+0.50$ but attendu. |
| **$0.00 \le \text{INDEX} < +1.00$** | **`1X`** | `LIGHT_GREEN` (Vert clair) | $P_1 + P_X \ge 63\%$ | **Double chance Domicile ou Nul** : match équilibré avec léger avantage local. |
| **$-1.00 < \text{INDEX} < 0.00$** | **`X2`** | `LIGHT_RED` (Ambre / Rouge clair) | $P_2 + P_X \ge 63\%$ | **Double chance Extérieur ou Nul** : visiteur supérieur mais marge inférieure à $0.50$ but. |
| **$\text{INDEX} \le -1.00$** | **`2`** | `DARK_RED` (Bordeaux / Rouge foncé) | $P_2 \ge 48\%$ | **Victoire sèche à l'extérieur** : le visiteur surpasse l'avantage du terrain d'au moins $0.50$ but. |

### 8.2. Algorithme d'Attribution du Score Exact Prédit
Un piège fréquent des modèles naïfs consiste à arrondir séparément $G_H$ et $G_A$ à l'entier le plus proche (`round(G_H)` et `round(G_A)`). Or, si $G_H = 1.48$ et $G_A = 0.92$ (soit $\Delta G = +0.56$ et $\text{INDEX} = +1.12$, donnant le conseil `1`), un arrondi indépendant donnerait $1\text{:}1$ (match nul), ce qui entrerait en **contradiction directe** avec l'INDEX et le conseil `1` !

Pour garantir une **cohérence mathématique totale entre l'INDEX, le conseil et le score exact**, notre moteur construit le score exact à partir de deux grandeurs conjointes :
1. **L'écart de buts entier cible** : $\text{margin} = \max\big(1, \text{round}(|\text{INDEX}| / 2.0)\big)$ dès que $|\text{INDEX}| \ge 0.45$.
2. **Le volume offensif total attendu du match** : $T = G_H + G_A$.

Voici l'arbre de décision exact exécuté par le moteur :

- **Cas 1 : Zone de Match Nul ($|\text{INDEX}| < 0.45$)**
  - Si $T \ge 3.35$ buts (match très ouvert) $\implies$ Score prédit **$2\text{:}2$**.
  - Sinon ($T < 3.35$ buts) $\implies$ Score prédit **$1\text{:}1$**.
  - *(Note importante : dans la zone $-0.45 < \text{INDEX} < +0.45$, le score exact le plus probable est un score nul $1\text{:}1$ ou $2\text{:}2$, tandis que le conseil sécurisé indique le côté légèrement favorisé `1X` ou `X2`).*

- **Cas 2 : Victoire à Domicile Prédite ($\text{INDEX} \ge +0.45$)**
  - Si $\text{margin} = 1$ ($+0.45 \le \text{INDEX} < +3.00$) :
    - Match fermé ($T < 2.15$) $\implies$ **$1\text{:}0$**
    - Match standard ($2.15 \le T < 3.80$) $\implies$ **$2\text{:}1$**
    - Match très prolifique ($T \ge 3.80$) $\implies$ **$3\text{:}2$**
  - Si $\text{margin} = 2$ ($+3.00 \le \text{INDEX} < +5.00$) :
    - Si $T \ge 3.00 \implies$ **$3\text{:}1$**, sinon **$2\text{:}0$**
  - Si $\text{margin} \ge 3$ ($\text{INDEX} \ge +5.00$) :
    - Si $T \ge 4.00 \implies$ **$4\text{:}1$**, sinon **$3\text{:}0$**

- **Cas 3 : Victoire à l'Extérieur Prédite ($\text{INDEX} \le -0.45$)**
  - Miroir exact du Cas 2 :
    - $\text{margin} = 1 \implies$ **$0\text{:}1$** (si $T < 2.15$), **$1\text{:}2$** (si $2.15 \le T < 3.80$), ou **$2\text{:}3$** (si $T \ge 3.80$).
    - $\text{margin} = 2 \implies$ **$1\text{:}3$** (si $T \ge 3.00$), sinon **$0\text{:}2$**.
    - $\text{margin} \ge 3 \implies$ **$1\text{:}4$** (si $T \ge 4.00$), sinon **$0\text{:}3$**.

---

## 9. Étape 6 : Détection Mathématique des *Value Bets*

Lorsque les cotes décimales d'un opérateur $(O_1, O_X, O_2)$ sont fournies à la méthode `compute_prediction`, le moteur calcule l'**Espérance Mathématique** (*Expected Value* ou *Edge*) de chaque issue :

$$\text{EV}_1 = \left(\frac{P_1}{100} \times O_1\right) - 1.0, \quad \text{EV}_X = \left(\frac{P_X}{100} \times O_X\right) - 1.0, \quad \text{EV}_2 = \left(\frac{P_2}{100} \times O_2\right) - 1.0$$

- **Seuil de déclenchement (`best_edge > 0.04`)** : Le moteur ne signale un `value_bet` que si la meilleure espérance mathématique dépasse **$+4.0\%$** ($\text{EV} > 0.04$). Ce tampon de $4\%$ absorbe la marge du bookmaker (*overround*, généralement de $4\%$ à $7\%$) ainsi que l'incertitude statistique d'échantillonnage.
- **Précaution essentielle sur les outsiders extrêmes** : Lorsqu'un favori est ultra-dominant mais que sa cote est très basse (ex. $O_1 = 1.25$) et que la cote de l'outsider est gigantesque (ex. $O_2 = 9.50$), même une probabilité résiduelle de $P_2 = 15\%$ génère mécaniquement un $\text{EV}_2 = 0.15 \times 9.50 - 1 = +42.5\%$. Pour filtrer ces faux positifs de queue de distribution (*longshot bias*), il est recommandé en production de ne retenir un *Value Bet* que s'il est **aligné avec la direction de l'INDEX** (c'est-à-dire issue `1` si $\text{INDEX} > 0$, ou issue `2` si $\text{INDEX} < 0$) et si la probabilité du modèle est d'au moins $P \ge 35\%$.

---

## 10. Tous les « Petits Trucs à Savoir » (Nuances, Limites & Bonnes Pratiques)

Voici l'ensemble des subtilités opérationnelles que tout utilisateur ou développeur du moteur doit connaître pour exploiter l'INDEX au maximum de sa précision :

### 10.1. Le Paradoxe du Score `1:1` avec un Conseil `1X` ou `X2`
Lorsque l'INDEX se situe entre $-0.44$ et $+0.44$ (par exemple $\text{INDEX} = -0.35$), le score exact affiché est **`1:1`**, mais le conseil est **`X2`** (ou **`1X`** si positif). Ce n'est pas un bug :
- L'écart de buts attendu est de $-0.175$ but, trop faible pour justifier un score entier de $1\text{:}2$ (qui suppose $\approx 1$ but d'écart). Le score individuel le plus probable est donc bien $1\text{:}1$.
- En revanche, en cumulé, la probabilité que l'équipe à l'extérieur gagne ou fasse match nul ($P_2 + P_X = 39\% + 30\% = 69\%$) domine largement la victoire domicile ($31\%$), d'où le conseil double chance `X2`.

### 10.2. L'Importance Cruciale de Séparer les Matchs de Coupe et d'Europe
La table `form` (6 derniers matchs) et les tables `home` / `away` doivent provenir **exclusivement du même championnat domestique**.
- Ne mélangez jamais un match de Coupe nationale contre une équipe de 4e division (gagné $6\text{-}0$) dans les 6 derniers matchs de championnat, car cela gonflerait artificiellement $\text{GF}_{\text{form}}$ de $+1.0$ but/match et ferait bondir l'INDEX de $+0.70$ point sans réalité sportive en ligue.

### 10.3. Quand et Comment Ajuster les Poids ($45\% / 35\% / 20\%$) ?
Les pondérations par défaut (`weight_venue=0.45`, `weight_form=0.35`, `weight_overall=0.20`) sont optimales entre la **10e et la 28e journée** de championnat. Vous pouvez toutefois les adapter selon la période de la saison :
- **Début de saison (Journées 6 à 9)** : Comme `home_p` et `away_p` ne comptent que 3 ou 4 matchs, la variance terrain est plus élevée. Passez à `weight_venue=0.35`, `weight_form=0.35`, `weight_overall=0.30`.
- **Sprint final / Après mercato d'hiver (Journées 29 à 38)** : Les équipes qui ont recruté en janvier ou qui luttent pour le maintien ont une dynamique récente très différente de leur moyenne d'août-octobre. Montez la forme récente à `weight_form=0.45`, `weight_venue=0.40`, `weight_overall=0.15`.
- **Championnats à fort avantage territorial** (ex. ligues sud-américaines, Ligues 1/2 africaines ou championnats avec altitude/longs déplacements) : augmentez `home_advantage_goals` de `0.22` à `0.32` et `weight_venue` à `0.55`.

### 10.4. Ce que le Moteur Mathématique Ignore Volontairement (Facteurs Exogènes)
Le moteur `MatchIndexEngine` est **purement statistique**. Il ne « sait » pas ce qui s'est passé entre la fin du dernier match et le coup d'envoi du suivant. Avant de valider une décision issue d'un INDEX élevé, vérifiez toujours ces 5 facteurs humains :
1. **Blessures ou suspensions de joueurs clés** : L'absence du meilleur buteur ou du gardien titulaire réduit en pratique l'espérance de buts $G_H$ de $0.20$ à $0.35$ but (soit $-0.40$ à $-0.70$ point d'INDEX).
2. **Rotation d'effectif pré/post Coupe d'Europe** : Un grand club qui joue un quart de finale de Ligue des Champions 3 jours plus tard fait souvent tourner son effectif en championnat.
3. **Changement d'entraîneur (*New Manager Bounce*)** : Lors des 2 premiers matchs d'un nouvel entraîneur, la fenêtre `form` (6 derniers matchs) reflète encore la crise de l'ancien coach.
4. **Asymétrie d'enjeu en fin de saison** : Une équipe classée 8e au ventre mou (sans rien à jouer) affrontant le 16e qui joue sa survie en 36e journée sous-performe régulièrement par rapport à son INDEX théorique.
5. **Conditions météorologiques extrêmes** : Pluie torrentielle, neige ou pelouse impraticable compressent mécaniquement $G_H$ et $G_A$ vers le bas et augmentent la probabilité de match nul ($P_X$) et d'*Under 2.5*.

### 10.5. Amélioration Possible : La Pondération Temporelle Dégressive (EMA) sur les 6 Matchs
Dans la structure standard où l'on utilise le bilan agrégé des 6 derniers matchs (`form_gf`, `form_ga`, `form_pts`), le match joué il y a 6 semaines ($M_{-6}$) a exactement le même poids ($16.67\%$) que le match joué il y a 4 jours ($M_{-1}$).
Si vous alimentez le moteur avec les résultats détaillés des 6 derniers matchs $[M_{-1}, M_{-2}, M_{-3}, M_{-4}, M_{-5}, M_{-6}]$, vous pouvez remplacer la moyenne arithmétique simple par une moyenne pondérée linéairement ou exponentiellement :
$$w_1 = \frac{6}{21}, \; w_2 = \frac{5}{21}, \; w_3 = \frac{4}{21}, \; w_4 = \frac{3}{21}, \; w_5 = \frac{2}{21}, \; w_6 = \frac{1}{21}$$
Ainsi, les 3 matchs les plus récents représentent $\frac{15}{21} = 71.4\%$ du score de dynamique récente (`form_diff`), ce qui permet au moteur de détecter un retournement de tendance (début de série ou début de crise) deux journées plus tôt.

---

## 11. Guide d'Utilisation Rapide de Notre Module Python (`vitibet_engine.py`)

```python
from vitibet_engine import MatchIndexEngine, TeamStats

# 1. Instanciation du moteur avec les pondérations par défaut (45% Terrain / 35% Forme / 20% Saison)
engine = MatchIndexEngine(
    weight_venue=0.45,
    weight_form=0.35,
    weight_overall=0.20,
    home_advantage_goals=0.22,
)

# 2. Définition des statistiques des deux équipes
home_team = TeamStats(
    name="Stade Brestois 29",
    league="Ligue 1",
    all_p=11,
    all_gf=19,
    all_ga=12,
    all_pts=18,
    home_p=5,
    home_gf=10,
    home_ga=6,
    home_pts=7,
    away_p=6,
    away_gf=9,
    away_ga=6,
    away_pts=11,
    form_p=6,
    form_gf=12,
    form_ga=4,
    form_pts=13,
    form_str="WWWLD",
)

away_team = TeamStats(
    name="Paris FC",
    league="Ligue 1",
    all_p=11,
    all_gf=21,
    all_ga=10,
    all_pts=23,
    home_p=6,
    home_gf=16,
    home_ga=5,
    home_pts=16,
    away_p=5,
    away_gf=5,
    away_ga=5,
    away_pts=7,
    form_p=6,
    form_gf=13,
    form_ga=7,
    form_pts=12,
    form_str="WWWLW",
)

# 3. Calcul de la prédiction complète (avec cotes optionnelles 1 / X / 2)
prediction = engine.compute_prediction(
    home=home_team,
    away=away_team,
    odds=(2.45, 3.30, 2.90),
)

# 4. Exploitation des sorties
print(f"Valide (>=6M) : {prediction.is_valid}")
print(f"Force Terrain : Dom={prediction.power_home:+.2f} | Ext={prediction.power_away:+.2f}")
print(f"Dynamique 6M  : {prediction.form_diff:+.2f}")
print(
    f"Buts Attendus : {prediction.expected_goals_home:.2f} : {prediction.expected_goals_away:.2f}"
)
print(f"INDEX         : {prediction.index:+.2f} (2 x {prediction.expected_goal_diff:+.2f})")
print(
    f"Probabilités  : 1={prediction.prob_home}% | X={prediction.prob_draw}% | 2={prediction.prob_away}%"
)
print(
    f"Score & Tip   : {prediction.predicted_score_home}:{prediction.predicted_score_away} -> Tip '{prediction.tip}'"
)
if prediction.value_bet:
    print(f"Value Bet     : Issue '{prediction.value_bet}' (Edge +{prediction.value_edge}%)")
```

## 12. Code de Référence (`vitibet_engine.py`)

```python
#!/usr/bin/env python3
"""
Moteur Algorithmique d'Index Prédictif Football (MatchIndexEngine)
==================================================================
Architecture mathématique et statistique du moteur de prédiction :
1. Prérequis de validité statistique :
   - Minimum 6 matchs joués au total pour chaque équipe, dont au moins
     3 matchs à domicile pour l'équipe qui reçoit et 3 matchs à l'extérieur
     pour l'équipe visiteuse.
2. Deux piliers statistiques combinés au bilan global :
   - Puissance spécifique Domicile / Extérieur (Power Home & Power Away) :
     évalue le potentiel offensif (buts marqués par match), la perméabilité
     défensive (buts encaissés par match) et le rendement en points par match
     sur le terrain concerné (pondération par défaut : 45%).
   - Forme actuelle (Recent Form - 6 derniers matchs) :
     évalue la dynamique sur les 6 dernières rencontres disputées via les
     buts marqués, buts encaissés et points pris (pondération par défaut : 35%).
   - Bilan global de la saison (pondération par défaut : 20%).
3. Calcul des Buts Attendus (Expected Goals G_H et G_A) et de l'INDEX :
   - INDEX = 2 * (G_H - G_A), soit le double de la différence de buts prédite
     entre le score attendu à domicile et le score attendu à l'extérieur.
   - Signe '+' en faveur de l'équipe à domicile, signe '-' en faveur du visiteur.
4. Conversion de l'INDEX en probabilités (1, X, 2), score exact (arrondi calibré)
   et recommandation codée par couleur (1, 1X, X2, 2).
"""

from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass
class TeamStats:
    """Statistiques complètes d'une équipe (Total, Domicile/Extérieur, et Forme 6 matchs)."""

    name: str
    league: str
    # Bilan global sur la saison
    all_p: int
    all_gf: int
    all_ga: int
    all_pts: int
    # Bilan à domicile
    home_p: int
    home_gf: int
    home_ga: int
    home_pts: int
    # Bilan à l'extérieur
    away_p: int
    away_gf: int
    away_ga: int
    away_pts: int
    # Forme sur les 6 derniers matchs
    form_p: int
    form_gf: int
    form_ga: int
    form_pts: int
    form_str: str = ""


@dataclass
class MatchPrediction:
    """Résultat complet généré par le moteur d'index prédictif."""

    home_team: str
    away_team: str
    league: str
    is_valid: bool
    power_home: float
    power_away: float
    form_diff: float
    expected_goals_home: float
    expected_goals_away: float
    expected_goal_diff: float
    index: float
    prob_home: int
    prob_draw: int
    prob_away: int
    predicted_score_home: int
    predicted_score_away: int
    tip: str
    tip_color: str
    value_bet: Optional[str] = None
    value_edge: Optional[float] = None


class MatchIndexEngine:
    """
    Moteur mathématique de calcul de l'INDEX prédictif, des buts attendus,
    des probabilités d'issues (1, X, 2), du score exact et de la détection de Value Bet.
    """

    def __init__(
        self,
        weight_venue: float = 0.45,
        weight_form: float = 0.35,
        weight_overall: float = 0.20,
        home_advantage_goals: float = 0.22,
    ):
        self.weight_venue = weight_venue
        self.weight_form = weight_form
        self.weight_overall = weight_overall
        self.home_advantage_goals = home_advantage_goals

    @staticmethod
    def index_to_probabilities(index: float) -> Tuple[int, int, int]:
        """
        Convertit l'INDEX en probabilités de victoire Domicile (1), Nul (X), Extérieur (2)
        via une projection polynomiale cubique normalisée à 100%.
        """
        x = max(-6.5, min(6.5, index))

        # Courbes cubiques de projection des probabilités selon la valeur de l'INDEX
        p1_raw = -0.1106 * (x**3) + 0.4768 * (x**2) + 11.3845 * x + 35.9907
        px_raw = -0.0175 * (x**3) - 0.9314 * (x**2) - 0.1838 * x + 27.1726
        p2_raw = 0.1281 * (x**3) + 0.4546 * (x**2) - 11.2006 * x + 36.8367

        # Bornage de sécurité pour les valeurs extrêmes (|INDEX| > 5.0)
        p1_clamped = max(2.0, min(92.0, p1_raw))
        px_clamped = max(5.0, min(33.0, px_raw))
        p2_clamped = max(2.0, min(92.0, p2_raw))

        total = p1_clamped + px_clamped + p2_clamped
        p1 = int(round(p1_clamped * 100.0 / total))
        p2 = int(round(p2_clamped * 100.0 / total))
        px = 100 - p1 - p2
        return p1, px, p2

    @staticmethod
    def classify_tip(index: float) -> Tuple[str, str]:
        """
        Détermine le conseil de pari (1, 1X, X2, 2) et le code couleur d'orientation :
        - Vert foncé (DARK_GREEN)  : INDEX >= +1.00       -> Tip '1' (Victoire Domicile)
        - Vert clair (LIGHT_GREEN) : 0.00 <= INDEX < 1.00 -> Tip '1X' (Domicile ou Nul)
        - Rouge clair (LIGHT_RED)  : -1.00 < INDEX < 0.00 -> Tip 'X2' (Extérieur ou Nul)
        - Rouge foncé (DARK_RED)   : INDEX <= -1.00       -> Tip '2' (Victoire Extérieur)
        """
        if index >= 1.00:
            return "1", "DARK_GREEN"
        elif index >= 0.00:
            return "1X", "LIGHT_GREEN"
        elif index > -1.00:
            return "X2", "LIGHT_RED"
        else:
            return "2", "DARK_RED"

    def compute_prediction(
        self,
        home: TeamStats,
        away: TeamStats,
        odds: Optional[Tuple[float, float, float]] = None,
    ) -> MatchPrediction:
        """
        Calcule les composantes Power Home, Power Away, Form Diff, Buts Attendus,
        l'INDEX (= 2 * différence de buts attendue), le score exact et les probabilités.
        """
        # Règle de validité statistique : au moins 6 matchs joués dont 3 à domicile et 3 à l'extérieur
        is_valid = home.all_p >= 6 and away.all_p >= 6 and home.home_p >= 3 and away.away_p >= 3

        # 1. Taux offensifs et défensifs par match (Domicile / Extérieur)
        h_gf_venue = home.home_gf / max(1, home.home_p)
        h_ga_venue = home.home_ga / max(1, home.home_p)
        h_pts_venue = home.home_pts / max(1, home.home_p)

        a_gf_venue = away.away_gf / max(1, away.away_p)
        a_ga_venue = away.away_ga / max(1, away.away_p)
        a_pts_venue = away.away_pts / max(1, away.away_p)

        # 2. Taux sur les 6 derniers matchs (Forme récente)
        h_gf_form = home.form_gf / max(1, home.form_p)
        h_ga_form = home.form_ga / max(1, home.form_p)
        h_pts_form = home.form_pts / max(1, home.form_p)

        a_gf_form = away.form_gf / max(1, away.form_p)
        a_ga_form = away.form_ga / max(1, away.form_p)
        a_pts_form = away.form_pts / max(1, away.form_p)

        # 3. Taux globaux sur la saison (Total)
        h_gf_all = home.all_gf / max(1, home.all_p)
        h_ga_all = home.all_ga / max(1, home.all_p)
        h_pts_all = home.all_pts / max(1, home.all_p)

        a_gf_all = away.all_gf / max(1, away.all_p)
        a_ga_all = away.all_ga / max(1, away.all_p)
        a_pts_all = away.all_pts / max(1, away.all_p)

        # 4. Calcul des Buts Attendus (Expected Goals) par croisement Attaque vs Défense
        eg_home_venue = (h_gf_venue + a_ga_venue) / 2.0
        eg_away_venue = (a_gf_venue + h_ga_venue) / 2.0

        eg_home_form = (h_gf_form + a_ga_form) / 2.0
        eg_away_form = (a_gf_form + h_ga_form) / 2.0

        eg_home_all = (h_gf_all + a_ga_all) / 2.0
        eg_away_all = (a_gf_all + h_ga_all) / 2.0

        # Intégration du différentiel de puissance en points (Bonus d'efficacité compétitive)
        pts_edge_venue = (h_pts_venue - a_pts_venue) / 3.0
        pts_edge_form = (h_pts_form - a_pts_form) / 3.0
        pts_edge_all = (h_pts_all - a_pts_all) / 3.0

        # Sous-indices de puissance et de forme (échelle INDEX)
        power_home = round(eg_home_venue - eg_away_venue + 0.65 * pts_edge_venue, 2)
        power_away = round(eg_away_venue - eg_home_venue - 0.65 * pts_edge_venue, 2)
        form_diff = round((eg_home_form - eg_away_form) + 0.75 * pts_edge_form, 2)

        # Buts attendus finaux (Expected Goals G_H et G_A)
        combined_pts_edge = (
            self.weight_venue * pts_edge_venue
            + self.weight_form * pts_edge_form
            + self.weight_overall * pts_edge_all
        )

        g_h = (
            self.weight_venue * eg_home_venue
            + self.weight_form * eg_home_form
            + self.weight_overall * eg_home_all
            + self.home_advantage_goals * 0.5
            + 0.18 * max(0.0, combined_pts_edge)
        )
        g_a = (
            self.weight_venue * eg_away_venue
            + self.weight_form * eg_away_form
            + self.weight_overall * eg_away_all
            - self.home_advantage_goals * 0.25
            + 0.18 * max(0.0, -combined_pts_edge)
        )

        g_h = max(0.35, g_h)
        g_a = max(0.30, g_a)

        # Définition fondamentale :
        # L'INDEX correspond au double de la différence de buts prédite entre domicile et extérieur.
        expected_diff = g_h - g_a
        index = round(2.0 * expected_diff, 2)

        # Probabilités 1 / X / 2
        p1, px, p2 = self.index_to_probabilities(index)

        # Conseil & Couleur
        tip, tip_color = self.classify_tip(index)

        # Score exact prédit cohérent avec l'INDEX et le total de buts attendu
        total_goals = g_h + g_a
        if abs(index) < 0.45:
            # Match nul prédit (1:1 ou 2:2 selon le volume offensif)
            base = 2 if total_goals >= 3.35 else 1
            score_h, score_a = base, base
        elif index >= 0.45:
            # Victoire à domicile prédite
            margin = max(1, int(round(abs(index) / 2.0)))
            if margin == 1:
                if total_goals < 2.15:
                    score_h, score_a = 1, 0
                elif total_goals >= 3.8:
                    score_h, score_a = 3, 2
                else:
                    score_h, score_a = 2, 1
            elif margin == 2:
                score_h, score_a = (3, 1) if total_goals >= 3.0 else (2, 0)
            else:
                score_h, score_a = (4, 1) if total_goals >= 4.0 else (3, 0)
        else:
            # Victoire à l'extérieur prédite
            margin = max(1, int(round(abs(index) / 2.0)))
            if margin == 1:
                if total_goals < 2.15:
                    score_h, score_a = 0, 1
                elif total_goals >= 3.8:
                    score_h, score_a = 2, 3
                else:
                    score_h, score_a = 1, 2
            elif margin == 2:
                score_h, score_a = (1, 3) if total_goals >= 3.0 else (0, 2)
            else:
                score_h, score_a = (1, 4) if total_goals >= 4.0 else (0, 3)

        # Détection de Value Bet si les cotes du bookmaker sont fournies
        value_bet = None
        value_edge = None
        if odds is not None:
            o1, ox, o2 = odds
            edges = [
                ("1", (p1 / 100.0) * o1 - 1.0),
                ("X", (px / 100.0) * ox - 1.0),
                ("2", (p2 / 100.0) * o2 - 1.0),
            ]
            best_outcome, best_edge = max(edges, key=lambda item: item[1])
            if best_edge > 0.04:  # Seuil Value Bet > +4% d'espérance mathématique
                value_bet = best_outcome
                value_edge = round(best_edge * 100.0, 1)

        return MatchPrediction(
            home_team=home.name,
            away_team=away.name,
            league=home.league,
            is_valid=is_valid,
            power_home=power_home,
            power_away=power_away,
            form_diff=form_diff,
            expected_goals_home=round(g_h, 2),
            expected_goals_away=round(g_a, 2),
            expected_goal_diff=round(expected_diff, 2),
            index=index,
            prob_home=p1,
            prob_draw=px,
            prob_away=p2,
            predicted_score_home=score_h,
            predicted_score_away=score_a,
            tip=tip,
            tip_color=tip_color,
            value_bet=value_bet,
            value_edge=value_edge,
        )
```
