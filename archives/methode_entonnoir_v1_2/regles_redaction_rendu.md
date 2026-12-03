# Règles de Rédaction du Fichier Final de Rendu d'Analyse (v1.3)

*Retour à la vue globale : [methode_analyse_pure.md](methode_analyse_pure.md) · Étape productrice du verdict : [etape_4_coherence_scenario.md](etape_4_coherence_scenario.md).*

**Loi fondamentale** : la rigueur vit dans le calcul vérifié en amont, jamais dans une accumulation de symboles ou de jargon. Dans toute fiche destinée au lecteur, chaque conclusion repose sur une cause prouvée avant le coup d'envoi, mais s'exprime en **phrases françaises fluides, bien formées et faciles à lire, avec uniquement les chiffres qui comptent vraiment**.

---

## 1. La chaîne de preuve causale (4 maillons)

Toute explication dans une fiche respecte cet enchaînement logique, même si les calculs bruts restent dans les annexes techniques :

1. **Fait vérifié avant le coup d'envoi** : donnée datée et sourcée (bilan, occasions réelles créées hors penalty, composition, absence confirmée).
2. **Mécanisme sur le terrain** : pourquoi ce fait pèse concrètement sur le jeu, l'attaque, la défense ou l'équilibre d'une équipe.
3. **Effet mesuré et borné** : hausse ou baisse contrôlée des buts attendus et du niveau de prudence du modèle, jamais d'ajout arbitraire.
4. **Conséquence sur le verdict** : traduction claire sur les chances `1 / N / 2`, le score logique, la physionomie attendue et la note de confiance.

## 2. Séparation entre fait prouvé, supposition et donnée manquante

- **Fait prouvé** : seule une donnée vérifiée avant le match modifie les buts attendus ou l'incertitude.
- **Simple supposition** : toute idée non déclarée ou non vérifiée (par exemple supposer qu'un entraîneur ménage un cadre sans l'avoir dit) pèse **zéro** dans le calcul et ne sert pas d'argument.
- **Donnée manquante** : une information absente ou une composition incertaine ne s'invente jamais ; elle abaisse la note de confiance et s'explique simplement au lecteur.

## 3. Interdictions de mise en forme dans les fiches humaines

Pour garder une lecture fluide et éviter tout bruit illisible :
- **Bannir** les lettres grecques et variables internes (`α`, `β`, `λ`, `σ`, `q`, `R`, `VORP`), les noms de code (`OFFICIAL_PRE_MATCH`, `TRUE_ABSENCE_A_TO_B`, `started_at_freeze`), les étiquettes entre crochets (`[PROUVÉ]`, `[NULL]`, `[INFÉRÉ]`) et les listes de chiffres à 4 décimales.
- **Remplacer** les sigles techniques bruts (`npxG`, `PSxG`, `MT/FM`) par du français naturel (*occasions franches hors penalty*, *arrêts décisifs du gardien*, *scénario mi-temps / fin de match*), n'écrire les probabilités qu'en pourcentages entiers, les occasions et buts attendus à `1` décimale (`2,5` ; `4,3`), et **encadrer chaque nombre de preuve retenu entre apostrophes inversées** (`` `12` ``, `` `2,5` ``, `` `82 %` ``, `` `3-1` ``) pour le rendre immédiatement repérable à l'œil nu.
- **Proscrire** les tournures robotiques (`absence(s)`, `match(s)`) au profit d'accords français propres.

## 4. Gabarit d'une fiche de match lisible (4 blocs clairs)

1. **En-tête simple** : nom du match, compétition, date et heure du coup d'envoi, origine des données d'avant-match et périmètre actif (par exemple Moteur 1 seul, sans tactique, météo ni cotes).
2. **Dynamique et vrai niveau des deux équipes** : deux paragraphes courts résumant la forme récente, les buts marqués et encaissés face aux vraies occasions créées et concédées, ainsi que l'apport ou la méforme du gardien.
3. **État des compositions au coup d'envoi** : deux paragraphes précisant l'entraîneur en place, le caractère officiel ou probable du onze, et uniquement les absences notables face à l'équipe habituelle de la saison avec leur impact concret.
4. **Verdict de puissance, déroulé attendu et retour terrain** : buts attendus (`1` décimale), chances estimées en `%`, score logique et variantes proches, scénario entre la première et la seconde mi-temps en une phrase, note de confiance `/10` et, si le match est joué, comparaison honnête avec le score réel.

## 5. Exemple conforme vs exemple rejeté

- **À éviter ❌** : *« `[PROUVÉ]` `α_1=2.4077`, `VORP=-0.1099`, `TRUE_ABSENCE_A_TO_B`, `Régime 2`, `σ=0.20`, `MT/FM=2/2`, `λ1=(1.08, 2.00)` → `55.9 %`. »*
- **À rédiger ✅** : *« Le Bayern arrive très diminué devant : sans Harry Kane ni Michael Olise, le club perd son avant-centre et son meilleur créateur, ce qui fait reculer son attaque attendue de `3,1` à environ `2,0` buts. Malgré ces absences qui abaissent la confiance à `4,4 / 10`, la différence de niveau reste suffisante pour laisser les Allemands favoris (`56 %` de chances de l'emporter, score logique `0-1`) après avoir pris l'avantage dès la pause. »*
