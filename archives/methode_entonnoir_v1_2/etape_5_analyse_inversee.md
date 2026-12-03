# Partie 5 — Moteur de Découverte Perpétuelle : Analyses dans les Deux Sens & Banc d'Essai des Causalités (`Étape 5` — v1.2)

*Retour à la vue globale : [methode_analyse_pure.md](methode_analyse_pure.md) · Étape précédente : [etape_4_coherence_scenario.md](etape_4_coherence_scenario.md) · Règles de rendu : [regles_redaction_rendu.md](regles_redaction_rendu.md).*

**Objectif (cœur philosophique de la méthode `[A]`)** : ne jamais figer l'analyse à la seule puissance et à la tactique, mais mener en continu des **analyses dans les deux sens** (pré-match → réel, puis réel → causes manquées) afin de **découvrir de nouvelles causalités / nouveaux moteurs** qui comptent réellement sur le terrain et de **tester empiriquement toutes les causalités candidates** (notamment celles du dossier maître) pour séparer les vraies lois causales des illusions.

---

## 1. Précondition absolue

Ne jamais conduire une validation sur une prédiction écrite après le coup d'envoi ou contaminée par des données post-match (leçon Metz–Lille `§9.1`). Le sens aller (**pré-match → réel**) exige un dossier **figé et horodaté avant coup d'envoi** (`timestamp < target_kickoff`) ou un test aveugle anonymisé strictement pré-match.

---

## 2. L'analyse dans les deux sens (Découverte + Validation)

### Sens 1 — Pré-match → Match réel (Test des moteurs et causalités connues)
Appliquer les moteurs actifs (Moteur 1 Puissance, puis + Moteur 2 Tactique, puis + Moteur 3 Contexte, puis + nouvelles causalités) sur des matchs vierges, figer le rendu `[PROUVÉ]`, puis mesurer l'écart au match réel.

### Sens 2 — Match réel → Causes cachées (Découverte de nouvelles causalités)
Une fois le match terminé, remonter du résultat et de la physionomie réels (`score`, `MT/FM`, chronologie des buts, **`npxG` réels du match**) vers les données disponibles **avant coup d'envoi** en répondant à `4` questions factuelles :
1. **Erreur causale vs Variance de jeu** : si les `npxG` et la physionomie confirment ta lecture mais qu'un rouge précoce, un pénalty ou une finition hors norme inverse le score (ex. `M1` Everton `1-2` Swansea pour `1,55` vs `0,47` `npxG`), classe l'écart en **variance** sans tordre la méthode. Si les `npxG` réels contredisent ta lecture, tu tiens une vraie **erreur causale**.
2. **Moteur en cause ou moteur manquant** : l'erreur vient-elle d'un moteur existant mal calibré (Puissance / Tactique / Contexte), ou d'une **nouvelle causalité absente** de la méthode ?
3. **Formulation testable pré-match** : traduire la causalité découverte en règle vérifiable avant le coup d'envoi (`Si [cause prouvable avant match], alors [conséquence observable]`).
4. **Entrée au banc d'essai (`CC-xxxx`)** : toute nouvelle causalité ou hypothèse du dossier maître commence au statut `hypothese` et doit prouver son gain réel hors échantillon avant d'être intégrée comme moteur actif.

---

## 3. Banc d'essai des causalités du dossier maître (à vérifier : réel vs illusion)

Toute causalité listée dans `dossier-maitre-prediction-football.md` passe par ce filtre empirique avant d'entrer durablement dans la méthode :
- **Patterns d'expérience `[A]` (`§4.2`)** : dynamique H2H mentale (bête noire), match-up tactique extrême, signal caché dans un `1-0` serré après larges victoires, dégradation défensive masquée dans un score fleuve (`5-2`), défense centrale recomposée face à une équipe en forme, effet de calendrier / double compétition, régularités propres à un championnat ou une équipe.
- **Facteurs & hypothèses `[D]` / `[P]` (`§5.1`, `§5.3`, `§5.5`, `§9.5`)** : tirs sur contre-attaque, `PPDA` (`< 10` / `> 15`), `PSxG +/-` gardien, `Zone 14` / *deep completions*, possession stérile (`npxG/tir < 0,10`), poids réel des CPA (`30 %` ?), timing des remplacements (`F10`), corrélation arbitre × style (`F22`), vent/pluie/pelouse, fatigue/repos (`120 h` ?), changement d'entraîneur (`+15 %` ?), situation contractuelle (`F16`), derby/rivalité, *look-ahead spot*, et règles candidates `CC-001` à `CC-004`.

---

## 4. Schéma et cycle de vie chiffré du registre `CC-xxxx`

```yaml
id: CC-0001
cause: "Condition factuelle vérifiable avant le coup d'envoi"
consequence: "Effet sportif attendu (sur λ, σ, timing ou match-up)"
perimetre: "Championnat, profil d'équipe ou contexte tactique précis"
cree_le: "YYYY-MM-DD"
observations: 0
confirmations: 0
contradictions: 0
invalide_si: "Changement d'entraîneur, mercato transformant le noyau, changement de division"
statut: hypothese # hypothese | validee | rejetee | expiree
```

### Règles de transition (`[P]`)
- **`hypothese`** : statut obligatoire à la création. Sert de signal suivi ou de test contrôlé ; interdit d'écraser le socle.
- **`hypothese → validee`** : uniquement sur matchs **nouveaux hors échantillon de découverte**, si `observations >= 15` (`[P]`), amélioration mesurée du *Brier score* et du *Log-Loss* avec la causalité par rapport à la méthode sans elle, et aucune invalidation active.
- **`hypothese → rejetee`** : si les tests hors échantillon prouvent que la causalité n'apporte aucun gain ou dégrade la précision (mythe éliminé).
- **`validee → expiree`** : si un déclencheur `invalide_si` survient (départ d'entraîneur, refonte d'effectif — leçon Inter–Sassuolo `§9.4`) ou si la règle dégrade le *Brier score* sur les `10` dernières occurrences (`[P]`).

---

## 5. Mesure objective de l'efficacité (Validation incrémentale & hors échantillon)

Chaque moteur et chaque nouvelle causalité se prouve par **test incrémental** (méthode avec vs sans la brique, et face à la base naïve) sur `3` mesures :
1. **Brier Score (`1/N/2`)** : $\text{BS} = \frac{1}{N} \sum_{i=1}^N \sum_{c \in \{1,N,2\}} (p_{i,c} - y_{i,c})^2$ (hasard uniforme = `0,6667`).
2. **Log-Loss (`1/N/2`)** : $-\frac{1}{N} \sum_{i=1}^N \ln(p_{i, y_i})$ (hasard uniforme = `1,0986` ; sanctionne la sur-confiance et valide directement $\sigma_{\text{dom}}, \sigma_{\text{ext}}$).
3. **Lecture du jeu & Précision directionnelle** : taux de bonne issue `1/N/2`, alignement sur la domination réelle en `npxG`, précision `MT / FM` et `MAE` sur l'écart de buts.
