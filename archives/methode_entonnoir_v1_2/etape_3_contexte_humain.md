# Partie 3 — Érosion Contextuelle & Couche Humaine (`Étape 3` — v1.1)

*Retour à la vue globale : [methode_analyse_pure.md](methode_analyse_pure.md) · Étape précédente : [etape_2_tactique_h2h.md](etape_2_tactique_h2h.md) · Étape suivante : [etape_4_coherence_scenario.md](etape_4_coherence_scenario.md).*

**Objectif** : intégrer les causes physiques, environnementales et humaines du jour qui modifient la capacité d'exécution **et la répartition temporelle des buts** (sans jamais recomptabiliser les absences déjà traitées à l'Étape 1).

---

## 1. Les 4 couches contextuelles épurées (accessibles et vérifiables)

### 1.1 Charge physique, calendrier & profondeur de banc
- **Observables** : heures/jours de repos depuis le dernier match officiel, enchaînement rapproché (`3` matchs en `7–8` jours), déplacement lointain (vol/coupe d'Europe), **look-ahead spot** (match mineur 3 jours avant une affiche capitale), timing moyen des remplacements et profondeur de banc.
- **Effet causal double** :
  1. Sur la force globale : un déséquilibre net de repos ou une congestion unilatérale réduit l'intensité de `-4 %` à `-10 %` (`[P]`).
  2. Sur le timing (`q_dom`, `q_ext`) : déporte une partie du risque défensif vers les **30 dernières minutes** (`61–75'` et `76–90+'`), surtout si le banc est court ou les changements tardifs.

### 1.2 Environnement physique (Arbitre, Météo, Pelouse)
- **Corrélation arbitre × style (`F22`)** : un arbitre strict (taux élevé de fautes/cartons) freine une équipe basée sur le duel physique et augmente les CPA ; un arbitre permissif favorise les transitions rapides et pénalise une équipe fatiguée. Si seul le nombre de matchs arbitrés est disponible sans stats de fautes/cartons : champ `null`, effet = `0`.
- **Météo active & Pelouse** : vent fort, pluie battante ou pelouse dégradée compriment l'écart technique (baisse modérée du jeu combiné et hausse de variance sur ballons longs/CPA). Si `weather_and_pitch` est `null` : effet moyen = `0`, trace `null` enregistrée et `+0,01` sur $\sigma$ (`[P]`).

### 1.3 Enjeu asymétrique (Urgence de points)
- Classifier l'enjeu de chaque équipe avant coup d'envoi :
  - `critique` : lutte directe pour le maintien, le titre, une qualification européenne immédiate ou un match à élimination directe.
  - `standard` : saison ouverte sans pression extrême immédiate.
  - `faible` : équipe déjà championne, déjà reléguée ou en milieu de tableau sans objectif concret en fin de saison (cf. Sassuolo 1–0 Inter en mai 2024 `§9.4`).
- **Effet** : si les deux équipes partagent le même niveau d'enjeu (`critique` vs `critique`, `standard` vs `standard`), ajustement = `0`. En cas d'asymétrie nette (`critique` contre `faible`), ajuster de `±6 %` à `±12 %` (`[P]`) et ajouter `+0,04` à $\sigma_{\text{dom}}$ et $\sigma_{\text{ext}}$ (`[P]`).

### 1.4 Dynamique psychologique & Signaux cachés (`[A]` `§4.2`)
- **Audit des séries de méforme (`>= 3` matchs sans victoire)** :
  - *Méforme malchanceuse* : `npxG` créés/concédés positifs malgré de mauvais scores → **aucune pénalité psychologique lourde** (éviter de sur-réagir aux résultats bruts).
  - *Crise structurelle* : `npxG` en chute libre match après match, tirs cadrés en berne, vestiaire fissuré ou pression interne vérifiée → malus offensif/défensif (`-4 %` à `-10 %` `[P]`) et risque accru d'effondrement après le premier but encaissé.
- **Lecture chronologique des `5` derniers matchs (`seq 1` = le plus récent)** :
  - Détecter les **signaux cachés `[A]`** invisibles dans une moyenne : un `1-0` poussif après une série de larges victoires, une dégradation progressive des `npxGA`, ou un score fleuve masquant `2` buts encaissés tôt par le onze titulaire.
  - Observer aussi la répartition `1re MT` vs `2e MT` des buts marqués et encaissés sur les `6` derniers matchs pour calibrer les paramètres temporels $(q_{\text{dom}}, q_{\text{ext}})$ utilisés à l'Étape 4.

---

## 2. Garde-fou d'érosion cumulée

L'effet cumulé des **Étapes 2 + 3** par rapport aux espérances $(\lambda_{\text{dom}}^1, \lambda_{\text{ext}}^1)$ issues de l'Étape 1 reste strictement plafonné à **`[-35 %, +35 %]`** (`[P]`) afin d'empêcher le contexte d'effacer la force brute.

---

## 3. Sorties transmises à l'Étape 4

- Espérances finales pré-audit $(\lambda_{\text{dom}}^3, \lambda_{\text{ext}}^3)$ et incertitudes mises à jour $(\sigma_{\text{dom}}^3, \sigma_{\text{ext}}^3)$.
- Parts estimées de buts en 1re mi-temps propres à chaque équipe $(q_{\text{dom}}, q_{\text{ext}})$ (`0,44` par défaut `[P]`, modulées par fatigue et tendances MT/2e MT).
- Fenêtres de risque temporel (`0–45'` vs `61–90+'`), alertes psychologiques et liste des champs `null`.
