# Fiche des erreurs — samedi `12/12/2026` (`11` matchs)

Les causes renvoient à `methode/07_index_erreurs_predictions.md`. Rien n'a été écrit dans le dépôt.

## 1\. Les erreurs du jour

| \# | Match | Erreur | Cause |
| :---- | :---- | :---- | :---- |
| `01` | Dortmund `4 - 2` Augsburg | Pause `0 - 0` et score `2 - 1` alors que trois signaux forts allaient vers une large victoire de Dortmund | **Nouvelle cause proposée n°21 : poids des signaux** |
| `01` | Dortmund – Augsburg | Coups de pied arrêtés lus dans un seul sens (`4` buts de Dortmund sur ballons arrêtés) | Cause n°20 proposée le `11/12` (ballons arrêtés) |
| `02` | Cologne `4 - 1` Leipzig | Absences anciennes lues comme nouvelles ; fatigue de Leipzig sous-pesée | **Nouvelle cause proposée n°22 : absents anciens** ; Cause n°2 |
| `03` | Paderborn `1 - 4` Elversberg | Prédiction faite sans données sur Paderborn | §2 bis non appliqué (« aucune prédiction lisible ») |
| `05` | Blackburn `0 - 1` Derby | Série « marque à chaque match » prise sans vérifier ses porteurs ; forme de Derby ignorée | Cause n°19 (habitude sans moteur) |
| `06`, `09`, `01`, `02` | Cardiff, Sheffield, Dortmund, Cologne | Écarts larges non vus (`4 - 1`, `3 - 0`, `4 - 0` à la pause, `3 - 1` à la pause) | Cause n°18 déplacée : le `2 - 1` a remplacé le `1 - 1` |
| `07` | Charlton `1 - 1` Swansea | Score tranché fondé sur « jamais de nul dehors » | Cause n°19 |
| `08` | Portsmouth `0 - 1` Birmingham | Réussite par un contre-son-camp à la `85e` ; absences anciennes | Cause n°22 proposée |
| `10` | West Ham `2 - 0` Bristol | Mécanisme faux (corners), pause contraire à la mémoire `acteurs/` | Piste 25 sous-pesée |
| `11` | Wolves `1 - 1` Millwall | Score appuyé sur un faux changement du jour (gardien de Millwall) | Cause n°22 proposée |

## 2\. Causes nouvelles proposées (à valider par le mainteneur)

### Cause n°21 — Signaux faibles qui déplacent un score porté par des signaux forts

- **Cas** : `#01` Dortmund – Augsburg. Signaux forts : Dortmund `4V 1N 1D` à domicile ; Augsburg `13` buts encaissés en `5` déplacements ; Augsburg battu `5 - 2` à Leipzig, seul déplacement chez un club du haut. Signaux faibles : fatigue européenne, série de buts d'Augsburg, entame prudente de Kovač (vraie seulement à l'extérieur). Score retenu `0 - 0` / `2 - 1` ; réel `4 - 0` / `4 - 2`.  
- **Même erreur ailleurs** : `#09` (Burnley `2` victoires en `19`, `3 - 0` à la pause) et `#06` (Southampton fatigué, `4 - 1`).  
- **Mécanisme** : la fiche donne à chaque ligne et piste une voix égale ; plusieurs petits signaux contraires « moyennent » le score vers un écart d'un but.  
- **Correction proposée** : écrire d'abord une lecture d'ensemble (score et total de buts) à partir des signaux forts, puis exiger un mécanisme écrit et présent ce soir pour qu'un signal faible la déplace.

### Cause n°22 — Absent ancien compté comme absent du jour

- **Cas** : `#02` Cologne, `#08` Portsmouth, `#11` Millwall (et `#04` Union). La liste « indisponibles » du pack contient des joueurs absents depuis des semaines. Leur absence est déjà dans la forme récente.  
- **Correction proposée** : avant de compter un absent, vérifier qu'il figurait sur une des trois dernières feuilles de match du pack.