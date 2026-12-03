# Partie 2 — Interaction Tactique (Match-up) & Filtre H2H Reproductible (`Étape 2` — v1.1)

*Retour à la vue globale : [methode_analyse_pure.md](methode_analyse_pure.md) · Étape précédente : [etape_1_socle_hybride.md](etape_1_socle_hybride.md) · Étape suivante : [etape_3_contexte_humain.md](etape_3_contexte_humain.md).*

**Objectif** : répondre à la question centrale de terrain — **la force calculée à l'Étape 1 peut-elle réellement s'exprimer contre le style précis de cet adversaire aujourd'hui ?**

---

## 1. Entrées requises (strictement pré-match)

- Sorties de l'Étape 1 : $(\lambda_{\text{dom}}^1, \lambda_{\text{ext}}^1)$, $(\sigma_{\text{dom}}^1, \sigma_{\text{ext}}^1)$ et profils des absences.
- Profils tactiques récents des deux équipes : formations habituelles et formation probable du jour, `PPDA` (intensité du pressing), *field tilt* (domination territoriale dans le dernier tiers), `npxG / tir` (qualité moyenne des occasions), `sp_xG` créés et concédés (coups de pied arrêtés).
- Confrontations directes passées (`H2H`, `match_date < target_kickoff`) : scores réels, `npxG`, lieux, formations, entraîneurs et noyaux d'effectifs de l'époque.

---

## 2. Grille de match-up tactique (4 axes causaux)

Tu croises les deux équipes sur **4 interactions physiques concrètes** plutôt que de lire des statistiques isolées :

| Axe | Ce que tu croises | Règle causale & effet attendu |
|---|---|---|
| **1. Territoire vs Profondeur** | Pressing (`PPDA`), *field tilt* et hauteur de bloc de l'équipe dominante contre vitesse de transition / profondeur adverse | Possession haute + `npxG/tir` bas face à un bloc bas discipliné sans créateur → baisse de $\lambda$ du favori (possession stérile). Si le bloc bas dispose d'attaquants rapides dans le dos d'une ligne haute → hausse de $\lambda$ de l'outsider en transition. |
| **2. Couloirs & Duel clé** | Largeur offensive (ailiers, pistons, 4-3-3) contre structure défensive adverse (losange étroit, 3 centraux, latéral lent ou bricolé) | Isoler et entourer le **maillon faible** exact (ex. milieu défensif replacé latéral face au meilleur ailier adverse) → hausse ciblée de $\lambda$ de l'équipe qui exploite cette zone. |
| **3. Coups de pied arrêtés (CPA)** | `sp_xG` offensifs (corners, coups francs, jeu aérien) d'une équipe face aux `sp_xGA` concédés par l'autre | Déséquilibre net sur CPA → ajustement direct de $\lambda$ (levier particulièrement décisif dans les matchs fermés ou face à un bloc bas). |
| **4. Tempo & Dynamique de score (Game State)** | Capacité de chaque équipe à gérer un avantage ou à renverser un bloc si l'adversaire marque en premier | Identifier qui est exposé si l'outsider ouvre le score (favori incapable de percer un bloc regroupé, ou outsider qui recule trop tôt). |

**Bornes d'ajustement (`[P]`)** : chaque axe actif module $\lambda$ entre `-12 %` et `+12 %`, avec un **plafond cumulé pour l'Étape 2 de `[-20 %, +20 %]`**. Chaque ajustement exige une phrase de justification causale liée aux chiffres observés.

---

## 3. Test de reproductibilité H2H (3 filtres anti-récit)

L'historique direct corrige le biais de récence, mais il piège l'analyste s'il est lu comme un récit figé (leçons Wolves–Chelsea `§9.2` et Inter–Sassuolo `§9.4`). Tu appliques `3` verrous dans l'ordre :

1. **Vérification brute obligatoire** : lire les scores réels, les `npxG` et les lieux des confrontations passées **avant** toute interprétation (« bête noire », « match historiquement fermé »). Rejeter immédiatement tout récit contredit par les données brutes.
2. **Seuil minimal d'échantillon et validité structurelle** :
   - Si **1 seul duel** récent est disponible : classer le H2H `insuffisant` (**poids quantitatif = `0`**, simple note qualitative).
   - À partir de **`>= 2` duels** dans les `24` derniers mois : classer le H2H `reproductible` uniquement si **au moins `2` des `3` conditions** tiennent aujourd'hui :
     1. Même entraîneur ou même philosophie tactique des deux côtés.
     2. Noyau d'au moins `50 %` des titulaires clés conservé.
     3. Contexte de lieu et d'enjeu comparable.
   - Sinon, classer le H2H `non_reproductible` (**poids = `0`**).
3. **Effet autorisé** : un H2H validé `reproductible` module $\lambda$ au maximum de **`±8 %`** (`[P]`) ou renforce un axe précis de la grille tactique `2.1` (sans double comptage).

---

## 4. Sorties transmises à l'Étape 3

- Espérances ajustées tactiquement $(\lambda_{\text{dom}}^2, \lambda_{\text{ext}}^2)$.
- Liste des duels clés entourés, déséquilibres CPA et scénario d'ouverture du score.
- Statut H2H explicite (`reproductible`, `non_reproductible` ou `insuffisant`) et justification brute.
