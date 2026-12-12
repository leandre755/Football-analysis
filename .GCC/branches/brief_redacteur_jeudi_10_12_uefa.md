# Brief rédacteur UEFA (UEL / UECL) - jeudi `10/12/2026`, suite

Applique d'abord `C:\Users\OmniM\Code\Football-analysis\.GCC\branches\brief_redacteur_jeudi_10_12.md` (mêmes règles de structure canonique, d'écriture du chiffre, de création/conversion, de variantes, de Double-Aveugle, de compositions `null` avant `H-1`, de style français). Ce brief le complète pour les matchs de coupe d'Europe.

## Différences propres à ta mission

- **Dossier de données** : `evaluations\jeudi_2026_12_10_uel_uecl_prematch_v3\<LOT>\` (par exemple `UECL_Lot1`). Tous les fichiers du pack sont préfixés `<NN>_<slug>` : `data_prematch\facts_<NN>_<slug>.txt`, `data_prematch\boussoles_<NN>_<slug>.md`, `data_prematch\bundles\<NN>_<slug>.md`, `data_prematch\local_press\<NN>_<slug>.md`, `planches\<NN>_<slug>_01..05_*.png`, `players_to_watch\<NN>_<slug>\fiche_1..5_*.md`, `planches\passing_networks\<equipe>\`.
- **Fiche à écrire** : `evaluations\jeudi_2026_12_10_uel_uecl_prematch_v3\<NN>_<slug>.md` (à la racine de la campagne UEFA), signature `[SubQ Savant 1.4 Free — OpenCode]` en bas.
- **Compétition** : Europa League ou Conference League (`phase de ligue UEFA`). Les moyennes ne se lisent que dans CETTE compétition européenne (`Ligne 3`), jamais dans le championnat domestique.
- **Pas de protocole coupe à élimination directe** (`Pistes 26-28`) : la phase de ligue UEFA se joue comme un mini-championnat (points), donc `Lignes 1 à 7` standard. Le format européen et le contexte de déplacement international (voyage long) se lisent dans la fraîcheur (`Piste 5`) et la météo.
- **Rangs des équipes** : `Ranks:` du fichier facts donne le rang dans la compétition UEFA (poule), pas le rang domestique - cite-les comme rangs de la phase de ligue.
- **Données souvent incomplètes en UEFA** : composition officielle `null` avant `H-1`, arbitre parfois `null`, `unavailable` à recopier tel quel. Écris honnêtement `null` sans rien inventer.
- **Acteurs** : cherche avec grep dans `acteurs\` les fiches existantes des équipes, entraîneurs et joueurs clés listés dans `players_to_watch` ; lis celles qui existent, n'invente rien.

## Mode « échantillon court » (décision explicite du mainteneur, `10/12/2026`)

Le mainteneur a expressément demandé d'analyser aussi les matchs sous le seuil de `6` matchs. Applique-le honnêtement :

- Analyse avec ce qui existe réellement (souvent `4` à `5` matchs par équipe), en le disant dans l'en-tête : « échantillon court assumé sur décision du mainteneur - lecture fragile ».
- Ne remplis jamais un trou avec un autre championnat (`Ligne 3` intacte) : si une donnée manque, écris `null`.
- Chaque Ligne se juge sur ce qu'elle peut : `Ligne 1` avec `n` matchs du terrain du jour et une mention explicite de fragilité quand `n < 6` ou `n < 3` ; les autres Lignes avec les données du pack.
- La `Note B` intègre l'irrégularité d'un petit échantillon (elle revient vers le point de départ) ; ne surévalue jamais par optimisme.
- La structure canonique reste complète, mais une section peut légitimement conclure « données insuffisantes pour trancher » en expliquant pourquoi.
