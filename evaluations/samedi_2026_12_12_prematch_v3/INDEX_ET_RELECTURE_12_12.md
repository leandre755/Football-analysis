# Samedi 12/12/2026 — 11 matchs (Bundesliga 14h30 UTC, Championship 15h00 UTC)

Branche A, zéro cote. Prédictions envoyées à `14h05` UTC, avant les coups d'envoi, puis fiches complètes écrites à partir des seules informations d'avant-match et relues de façon indépendante (corrections de chiffres appliquées ; prédictions et notes laissées telles qu'envoyées).

| \# | Match | Prédiction | Note B | MT / Fin |
| :---- | :---- | :---- | ----: | :---- |
| 01 | Dortmund – Augsburg | Augsburg marque | 6,5 | 0-0 / 2-1 |
| 02 | Cologne – Leipzig | Leipzig marque | 7,5 | 0-1 / 1-2 |
| 03 | Paderborn – Elversberg | Paderborn ne perd pas (lecture faible) | 6,0 | 1-0 / 2-1 |
| 04 | Stuttgart – Union Berlin | Stuttgart marque | 7,5 | 1-0 / 2-0 |
| 05 | Blackburn – Derby | Blackburn marque | 7,5 | 0-0 / 2-0 |
| 06 | Cardiff – Southampton | Les deux équipes marquent | 7,0 | 1-1 / 2-2 |
| 07 | Charlton – Swansea | Charlton ne perd pas | 6,5 | 0-0 / 2-1 |
| 08 | Portsmouth – Birmingham | Birmingham marque | 7,0 | 1-1 / 1-2 |
| 09 | Sheffield United – Burnley | Sheffield ne perd pas | 7,0 | 1-0 / 2-1 |
| 10 | West Ham – Bristol City | West Ham marque | 7,5 | 1-0 / 3-1 |
| 11 | Wolves – Millwall | Wolves marque | 8,0 | 1-0 / 2-0 |

## Ce que la relecture a montré

- **Données** : pack Drive du samedi (`Lot3_v2`, `Lot4_v2`, `Lot5_v2`, parts 1), collecté le `07/12` : il ignore les matchs des `08` et `09/12`, ajoutés depuis des sources publiques. Le match `#32` a pris la **réserve** de Paderborn (`0` match) : boussole écartée.  
- **Absents** : la plupart des joueurs listés absents dans les packs le sont depuis des semaines (Cologne, Union, Portsmouth, gardien de Millwall). Je les ai d'abord lus comme des absences du jour, ce qui a gonflé la Ligne 6 dans `02`, `04`, `08` et `11`. À retenir : comparer la liste d'absents aux feuilles de match du pack avant d'en faire une cause.  
- **Erreur de copie** : les boussoles de `09`, `10` et `11` avaient été décalées d'un match ; corrigé.  
- **Contrôle anti-lissage** : `2 - 1` ×4, `2 - 0` ×3, `1 - 2` ×2 ; `7` scores sur `11` à exactement `3` buts, aucun match à `0` ou `1` but. Le `1 - 1` a été évité (Cause n°18), mais le `2 - 1` a pris sa place. Piste pour la méthode : vérifier le total de buts du lot, pas seulement le score le plus fréquent.  
- **Coups de pied arrêtés** : utilisés comme mécanisme dans `01`, `05`, `08`, `10` grâce aux phases de jeu du fichier `phases_and_rest` (la colonne `buts_cpa` du pack reste à `0`).  
- **Non fait** : compositions officielles (sources en cache) ; planches PNG et visuels « Joueurs à surveiller » non relus ; rien écrit dans le dépôt GitHub ni dans le Drive.

\[Claude (modèle non précisé) — Claude Duet\]