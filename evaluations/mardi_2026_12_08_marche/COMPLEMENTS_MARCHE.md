# Compléments marché — mardi `08/12/2026` (Branche B)

Ce dossier reprend l'archive Drive `Mardi_2026-12-08_Marche_Cotes.zip` (relevé `1xBet` du `06/12/2026` à `13 h 00` UTC). Quatre classeurs y ont été ajoutés ou remplacés le `06/12/2026` vers `19 h 48` UTC avec la commande locale `odds-1xbet` : ils sont donc postérieurs de près de sept heures au reste du dossier (`13 h 00` contre `19 h 48` UTC).

| Match | Classeur | Origine | Rencontre `1xBet` |
|---|---|---|---|
| `10_carrarese_vs_pisa` | `cotes_10_carrarese_vs_pisa.xlsx` | Remplacé (le relevé Drive était `NOT_FOUND`) | `775795621` — Carrarese Calcio - Pise, `14 h 00` UTC |
| `15_national_bank_vs_el_gouna` | `cotes_15_national_bank_vs_el_gouna.xlsx` | Ajouté (match absent de la collecte Drive) | `775812295` — Banque nationale d'Égypte - El Gouna, `15 h 00` UTC |
| `16_ceramica_vs_al_mokawloon` | `cotes_16_ceramica_vs_al_mokawloon.xlsx` | Remplacé (le relevé Drive était `NOT_FOUND`) | `775856589` — Ceramica Cleopatra - Al-Moqaouloun, `18 h 00` UTC |
| `17_al_ittihad_alex_vs_enppi` | `cotes_17_al_ittihad_alex_vs_enppi.xlsx` | Ajouté (match absent de la collecte Drive) | `775856586` — Al Ittihad Alexandria - ENPPI, `18 h 00` UTC |

## Ce qui reste incomplet

- `18_orlando_pirates_vs_stellenbosch` : aucune ligne ouverte sur `1xBet` au `06/12/2026` `19 h 48` UTC (la recherche ne renvoie qu'un match d'Orlando Pirates le `20/12`). Les fichiers `cotes_18_*` restent ceux du relevé Drive, à `NOT_FOUND`.
- `cotes_causales_10_*.json` et `cotes_causales_16_*.json` restent les fiches vides du relevé Drive : le format « causal » est produit par la chaîne de collecte Gemini, pas par l'outil local. Pour ces deux matchs, seul le classeur `.xlsx` contient les cotes.
- Aucun fichier `cotes_causales_*.json` ni `raw_1xbet/` pour `15` et `17`, pour la même raison.

## Pourquoi le relevé Drive avait échoué

`1xBet` publie ses lignes en français : `Pise` pour Pisa, `Al-Moqaouloun` pour Al Mokawloon, `Banque nationale d'Égypte` pour National Bank. Avec les noms anglais, la recherche ne trouvait pas la rencontre. Il faut chercher avec le nom publié par `1xBet`.
