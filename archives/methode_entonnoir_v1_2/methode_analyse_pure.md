# Méthode d'Analyse Pure du Football — Vue Globale & Orchestration (v1.2)

*Fichier maître d'orchestration — Cœur d'analyse sportive pure uniquement (zéro dépendance aux cotes, bookmakers ou paris). La couche Pronostics/Marché reste un module applicatif facultatif strictement externe.*

*Conventions épistémiques : `[A]` principe auteur, `[R]` fait vérifié, `[P]` règle ou paramètre calibrable hors échantillon (jamais codé en loi absolue). Toute donnée non vérifiée reste à `null`.*

---

## 1. Architecture modulaire (`1` fichier global + `5` fichiers d'étapes + `1` fichier de règles de rendu)

Chaque partie de l'analyse possède son propre fichier dédié (source unique de vérité pour ses règles et formules) :

| Ordre | Partie | Fichier dédié | Sortie transmise à l'étape suivante |
|---|---|---|---|
| **1** | Socle de Base Hybride Emboîté | [etape_1_socle_hybride.md](etape_1_socle_hybride.md) | $(\lambda_{\text{dom}}^1, \lambda_{\text{ext}}^1)$, transition signée (`A→A`/`B→A`/`A→B`), régimes `(0/1/2)`, $(\sigma_{\text{dom}}^1, \sigma_{\text{ext}}^1)$ |
| **2** | Interaction Tactique & Filtre H2H | [etape_2_tactique_h2h.md](etape_2_tactique_h2h.md) | $(\lambda_{\text{dom}}^2, \lambda_{\text{ext}}^2)$, duels clés entourés, statut H2H (`reproductible` / `insuffisant` / `non_reproductible`) |
| **3** | Érosion Contextuelle & Couche Humaine | [etape_3_contexte_humain.md](etape_3_contexte_humain.md) | $(\lambda_{\text{dom}}^3, \lambda_{\text{ext}}^3)$, $(\sigma_{\text{dom}}^3, \sigma_{\text{ext}}^3)$, profils temporels $(q_{\text{dom}}, q_{\text{ext}})$ |
| **4** | Contrôle de Cohérence & Scénario Final | [etape_4_coherence_scenario.md](etape_4_coherence_scenario.md) | `1/N/2`, score exact cohérent, `MT/FM`, scénario `6×15` min, `confidence_10` (figés pré-match) |
| **5** | Analyse Inversée & Registre `CC-xxxx` | [etape_5_analyse_inversee.md](etape_5_analyse_inversee.md) | Post-mortem factuel, entrées `CC-xxxx` (`hypothese`/`validee`/`expiree`), scores Brier / Log-Loss |
| **Rendu** | Règles de Rédaction du Fichier Final | [regles_redaction_rendu.md](regles_redaction_rendu.md) | Gabarit obligatoire, chaîne de preuve en `4` maillons (`[PROUVÉ]`/`[INFÉRÉ — poids 0]`/`[NULL]`) et exemples |

---

## 2. Flux complet de l'information (A → Z)

```text
Données pré-match vérifiées (match_date < target_kickoff, zéro cote, champs manquants = null)
   │
   ▼
[Étape 1 : etape_1_socle_hybride.md]       Force du XI & coach (double réf. XI-Type Saison vs XI récent) → (λ¹, σ¹)
   │
   ▼
[Étape 2 : etape_2_tactique_h2h.md]        Expression réelle face au style & H2H vérifié → (λ², duels clés)
   │
   ▼
[Étape 3 : etape_3_contexte_humain.md]     Érosion physique, environnement, enjeu, mental → (λ³, σ³, timing)
   │
   ▼
[Étape 4 : etape_4_coherence_scenario.md]  Audit anti-biais + matrice Gamma-Poisson → Verdict figé pré-match
   │
   ▼  (mis en forme selon regles_redaction_rendu.md : 100 % causes logiques prouvées)
[Rendu Final Figé Pré-Match]
   │
   ▼  (après le coup de sifflet final uniquement)
[Étape 5 : etape_5_analyse_inversee.md]    Confrontation au match réel → Apprentissage CC-xxxx & preuve
```

---

## 3. Invariants globaux non négociables (transversaux aux 5 parties)

1. **Zéro contamination marché** : aucune cote du jour, aucun conseil de pari et aucune probabilité implicite de bookmaker n'entrent dans les Étapes 1 à 5.
2. **Zéro contamination post-match** : toute donnée d'entrée doit vérifier strictement `match_date < target_kickoff`.
3. **Règle du `null` honnête** : une donnée absente ou non sourcée reste `[NULL]` (jamais remplacée silencieusement par `0`). Son absence est tracée et augmente l'incertitude $\sigma_{\text{équipe}}$ concernée.
4. **Règle de preuve causale obligatoire (ajout v1.2)** : chaque affirmation et chaque prédiction repose sur une **cause logique prouvée** (`[PROUVÉ]`), explicitée selon les `4` maillons définis dans [regles_redaction_rendu.md](regles_redaction_rendu.md). Toute hypothèse contextuelle sans preuve directe est étiquetée `[INFÉRÉ — poids 0]` et **interdite d'ajuster $\lambda$ ou le régime**.
5. **Données + Raisonnement causal** : le calcul fournit une colonne vertébrale reproductible ; le raisonnement causal structuré intervient là où les moyennes sont aveugles (rupture de rôle, clash tactique, défense recomposée, enjeu asymétrique), toujours adossé à une preuve factuelle.
6. **Plafond d'érosion global** : le contexte affine la force brute sans l'effacer aveuglément. L'ajustement cumulé des Étapes 2 + 3 par rapport au socle de l'Étape 1 est borné à `[-35 %, +35 %]` (`[P]`), hors bascule justifiée en Mode Rupture.
7. **Séparation stricte du module Pronostics/Marché** : toute exploitation face aux cotes (retrait d'*overround*, calcul `EV`, filtres de mises) vit dans un module applicatif externe qui consomme uniquement le verdict figé en sortie de l'Étape 4.

---

## 4. Historique de version

- **v1.0 (2026-11-24)** : première version complète testée à l'aveugle par `2` sous-agents isolés sur `6` matchs réels anonymisés (`StatsBomb Open Data`, `Run 5` dans `.GCC/branches/test.md`).
- **v1.1 (2026-11-24)** : découpage modulaire en `1` fichier global + `5` fichiers d'étapes, et `4` correctifs issus du post-mortem v1.0 (suppression du double avantage domicile, *shrinkage* ancré sur le niveau saisonnier en `npxG`, incertitudes séparées $\sigma_{\text{dom}}/\sigma_{\text{ext}}$, cohérence modale du score exact).
- **v1.2 (2026-11-24)** : ajout de la **double référence d'effectif** (`XI-Type Saison` vs `XI récent` avec direction signée `A→B` vs `B→A` pour éliminer l'illusion de remaniement), ajout de l'**Invariant #4 de preuve causale obligatoire** (`[PROUVÉ]` / `[INFÉRÉ — poids 0]` / `[NULL]`) et création du fichier dédié [regles_redaction_rendu.md](regles_redaction_rendu.md) avec exemples.
