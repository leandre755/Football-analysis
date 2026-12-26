# Synthèse reverse-analyse — `4` matchs du samedi soir `12/12/2026`

- **Campagne** : LaLiga (`20:00` UTC), LaLiga Hypermotion (`20:00` UTC), Liga Portugal (`20:30` UTC), finale de la Conférence Est de MLS (`23:30` UTC). Méthode du dépôt, commit `e37026e`, analyse pure.  
- **Fiches reverse** : `01` à `04` dans ce dossier, et la [fiche des erreurs](http://ERREURS_SAMEDI_SOIR_12_12.md).  
- **Sources des résultats** : Infobae, sportschau et depor (Betis) ; FotMob et VAVEL (Las Palmas) ; FotMob et Maisfutebol (Gil Vicente) ; ESPN, ABC News / AP et Boston.com (New England). Deux sources concordantes au moins pour chaque score final et chaque score à la pause.  
- **Réserve** : `4` matchs, c'est très peu. Rien ici ne suffit à promouvoir ou retirer une piste.

## 1\. Tableau récapitulatif

| \# | Match | Prédiction | Réel | Verdict | MT prévue / réelle | Fin prévue / réelle | Note B |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | ----: |
| `01` | Betis – Racing | Betis gagne | `1 - 1` | Échec | `1 - 0` / `0 - 1` | `3 - 1` / `1 - 1` | `6,5` |
| `02` | Las Palmas – Celta Fortuna | Las Palmas ne perd pas | `1 - 1` | Réussite (égalisation `90e`) | `1 - 0` / `0 - 0` | `2 - 1` / `1 - 1` | `7,0` |
| `03` | Gil Vicente – Sporting | Sporting marque | `0 - 4` | Réussite | `0 - 0` / `0 - 0` | `0 - 1` / `0 - 4` | `7,0` |
| `04` | New England – Charlotte | Les deux équipes marquent | `2 - 0` | Échec | `1 - 0` / `2 - 0` | `2 - 1` / `2 - 0` | `6,5` |

## 2\. Chiffres de la campagne

- **Prédictions principales** : `2 / 4`. La réussite de Las Palmas est fragile (but à la `90e`, Celta supérieur en buts attendus).  
- **Par palier** : `6,5` : `0 / 2` ; `7,0` : `2 / 2`.  
- **Mi-temps exactes** : `1 / 4` (Gil Vicente). **Orientation à la pause** : `2 / 4` (Gil Vicente, New England).  
- **Scores finaux exacts** : `0 / 4`. **Orientation finale** : `2 / 4` (Gil Vicente, New England). **`MT / Fin` exacts** : `2 / 4` (Gil Vicente, New England).  
- **Buts** : `11` annoncés, `10` réels, mais mal répartis : `+2` de trop au Betis, `+1` à Las Palmas, `-3` pour Sporting, `+1` pour Charlotte.

## 3\. Ce que la méthode a manqué

1. **La création prise pour des buts** (`#01`) : la fiche a donné `3` buts au Betis sur ses occasions et sur un gardien adverse « en déficit ». Agirrezabala arrête `7` des `8` tirs cadrés. Une prédiction qui ne dépend pas de la conversion, comme un but du Betis, aurait tenu.  
2. **Une absence lue sans refaire l'analyse** (`#02`) : Miyashiro absent a changé le système de Las Palmas. La règle du `12/12` (« quand les données changent, on refait l'analyse et c'est la prédiction qui change ») a été appliquée à Gil Vicente mais pas à Las Palmas.  
3. **Des séries prises pour des mécanismes** (`#02`, `#04`) : entame de Celta, buts de Charlotte à l'extérieur. Deux fois, la série ne s'est pas répétée parce que son moteur manquait ce soir (Cause n°19).  
4. **L'écart sous-lu quand le bloc cède** (`#03`) : `0 - 1` prévu, `0 - 4` réel. Le banc de Sporting (Zalazar) n'était pas lu (Cause n°23 proposée).  
5. **La note** : les deux échecs étaient à `6,5`, les deux réussites à `7,0`. Sur `4` matchs, c'est seulement une indication que le palier `6,5` était trop haut pour Betis et New England.

## 4\. Avis sur les pistes

| Piste ou ligne | Bilan (juste / à affiner / trompeur) | Avis |
| :---- | :---: | :---- |
| **Piste 1** (défense recomposée) | `4 / 0 / 0` | Juste partout : création du Betis et de New England, occasions de Celta à Las Palmas, penalty de Gil Vicente |
| **Piste 29** (entame) | `2 / 0 / 2` | Juste à Gil Vicente et New England, où elle reposait sur un mécanisme présent ce soir ; fausse à Betis (mécanisme surpesé) et à Las Palmas (série) |
| **Ligne 6** (absences) | `2 / 1 / 1` | Juste à Gil Vicente (Quaresma) et New England (Ream) ; à affiner à Betis ; trompeuse à Las Palmas (Miyashiro lu sans être exploité, Óscar Marcos surpesé) |
| **Ligne 4** (confrontations) | `0 / 1 / 0` | À New England, écartée comme datée alors que son moteur revenait |
| **Verrou 1** (buts par équipe) | `0 / 0 / 4` par match | Juste pour `4` équipes sur `8` (Racing, Celta, Gil Vicente, New England) ; trop haut pour Betis, Las Palmas et Charlotte, trop bas pour Sporting |

## 5\. Pistes de travail proposées (rien n'est écrit dans le dépôt)

- Comparer trois prédictions candidates avant de choisir, en préférant celle qui ne dépend pas de la conversion quand le gardien adverse est le point faible supposé.  
- Refaire l'analyse dès qu'un titulaire offensif clé manque, pas seulement baisser l'irrégularité.  
- Lire le banc de l'équipe forte dans les matchs prévus fermés à la pause.