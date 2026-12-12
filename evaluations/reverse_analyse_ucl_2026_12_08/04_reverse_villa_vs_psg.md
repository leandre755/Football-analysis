# Reverse-analyse (04) — Aston Villa vs Paris Saint-Germain

- **Fiche figée** : MT `1 - 1`, Final `2 - 2`, événement `Plus de 2,5 buts` (`7,7 / 10`).
- **Réel** : mi-temps `1 - 0`, final **`1 - 1`**. Buts : Goretzka `35e` (Villa), Pacho `89e` (PSG, égalisation tardive).
- **Verdict événement : ÉCHOUÉ** (`2` buts au total, sous la ligne `2,5`). Mi-temps manquée (`1 - 1` prédit, `1 - 0` réel), final manqué d'un but de chaque côté ; `MT / Fin` (`X / X` prédit, `V1 / X` réel) et `1re / 2e MT` (`X / X` prédit, `V1 / V2` réel : Villa mène la première période, le PSG gagne la seconde) manqués.

## Pourquoi (Cas B — un match fermé là où deux machines étaient attendues)

- **Ce qui s'est passé** : Villa marque avant la pause par son milieu (`Goretzka`, titulaire surprise confirmé à `H-1`), puis tient le `1 - 0` jusqu'à la `89e` minute, quand `Pacho` égalise. Le PSG, pourtant privé de `Kvaratskhelia` et `Doué` mais avec `Dembélé` et `Hakimi` titulaires, n'a jamais imposé son rythme habituel à l'extérieur.
- **L'erreur de lecture** : la fiche a additionné deux moyennes à domicile/extérieur exceptionnelles (Villa `9` buts en `2` réceptions contre Fener et Viking ; PSG `10` buts en `2` déplacements contre City et Villarreal) sans assez pondérer que les adversaires de réception de Villa étaient du milieu de tableau (`16e`, `26e`) — la `Ligne 4` le signalait, mais le `Verrou 1` a quand même posé `2` buts centraux de chaque côté. Contre un vrai top 8 chez lui, Villa a joué pour tenir, pas pour exploser.
- **Indice manqué avant coup d'envoi** : Villa en `4-2-3-1` avec `Goretzka`–`Kamara` devant une charnière inédite (`Harwood-Bellis` titulaire) a défendu en bloc medium plutôt qu'en pressing haut ; le PSG en gestion (mémoire acteurs : menant, il gère) n'a pas eu besoin de forcer avant la `89e`. Le scénario « les deux attaques se répondent » supposait deux équipes à l'abordage, alors qu'une seule — le PSG — devait ouvrir, et elle l'a fait trop tard pour faire plus d'un but.
- **Note sur la prédiction** : `7,7` était trop haute pour un événement dont la fréquence habituelle est `56 %` et dont la boussole (`83 %`) reposait sur des conditions non constantes (adversaires de réception de Villa). Cas de sur-évaluation par agrégats non pondérés — le même défaut que le `Verrou 3` a relevé dans le `TL;DR`.

[Muse Ember 1.1 Free — OpenCode]
