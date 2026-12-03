# Synthèse Action 1b — Banc d'Essai Isolé du Moteur 1 (Puissance Pure)

**Date d'exécution** : 25 novembre 2026 · **Périmètre** : test du **Moteur 1 seul** (puissance offensive, solidité défensive et absences comparées au onze habituel de la saison). La tactique, l'historique des face-à-face, la météo, l'arbitre, le mental et les cotes des bookmakers sont maintenus à zéro pour juger uniquement ce premier moteur.

---

## Comment la Puissance Globale est calculée (les `4` étapes)

1. **Mesurer le vrai jeu récent (et non les buts chanceux)** : sur les `6` derniers matchs de championnat avant le match, nous relevons les occasions franches créées et concédées sans penalty, corrigées selon le lieu (`+10 %` à domicile, `-10 %` à l'extérieur) et selon la valeur réelle des adversaires affrontés.
2. **Lisser avec toute la saison** : ce niveau récent corrigé est fondu dans la moyenne de toute la saison en championnat afin d'éviter qu'un carton ou une contre-performance isolée fausse la note.
3. **Corriger selon l'équipe alignée aujourd'hui** : nous comparons le onze du jour au onze habituel de la saison ; une rotation entre habitués ne change rien, tandis qu'une vraie absence d'un buteur, d'un créateur ou d'un pilier défensif abaisse l'attaque ou fragilise la défense (et un nouvel entraîneur à moins de `5` matchs réduit le poids du passé).
4. **Croiser les deux équipes** : l'attaque finale de l'équipe qui reçoit est croisée avec la fragilité défensive de l'équipe en déplacement (et inversement), avec l'avantage du terrain et l'écart moyen entre championnats si besoin, ce qui donne les buts attendus, les chances de victoire, le score logique et la note de confiance.


## 1. Bilan sur les 5 matchs déjà joués (`P1` à `P5`)

Pour ne jamais tricher avec des résultats déjà connus, toutes les statistiques, minutes jouées et classements adverses ont été arrêtés strictement avant l'heure de chaque match, et les absences clés ont été jugées à l'aveugle sans connaître les noms ni les scores.

| Modèle testé (sur `5` matchs) | Précision globale (Brier, plus bas = mieux) | Qualité des chances (Log-Loss, plus bas = mieux) | Bons vainqueurs (`1 / N / 2`) | Bons scénarios mi-temps / fin de match | Bonne équipe dominante aux occasions | Erreur sur l'écart d'occasions |
|---|---|---|---|---|---|---|
| **Moteur 1 complet (données + absences clés à l'aveugle)** | `0,58` | `0,99` | **`3` sur `5`** | **`3` sur `5`** | **`4` sur `5`** | **`0,64` but** |
| Moteur 1 sans analyse des rôles clés | `0,58` | `0,98` | **`3` sur `5`** | **`3` sur `5`** | **`4` sur `5`** | `0,65 but` |
| Calcul simple sur les buts récents (base naïve) | **`0,58`** | **`0,95`** | `2` sur `5` | `2` sur `5` | `3` sur `5` | `0,90 but` |
| Hasard complet (`33 %` par issue) | `0,67` | `1,10` | — | — | — | — |

### Ce que montrent ces 5 premiers matchs

- **Plus juste sur le jeu réel** : le Moteur 1 bat nettement le hasard et fait mieux que le calcul simple sur les buts récents en trouvant **`3` bons vainqueurs sur `5`** (contre `2` sur `5`) et **`4` fois sur `5` l'équipe la plus dangereuse dans le jeu** (contre `3` sur `5`), avec une erreur moyenne réduite sur les occasions (`0,64` but contre `0,90`).
- **Où il gagne clairement** : sur *Eintracht Frankfurt – Hoffenheim* (`1-0`), les buts bruts annonçaient Hoffenheim favori alors que le Moteur 1 donnait bien Francfort gagnant. Sur *Lazio – Lecce* (`3-0`), l'absence d'un défenseur central clé à Lecce renforce le bon verdict.
- **Où il bute logiquement sans les autres moteurs** : sur *Rayo Vallecano – Valence* (`0-1`), le Rayo domine réellement aux occasions mais perd sur un but contre le cours du jeu (variance normale). Sur *Lorient – Rennes* (`1-1`), le bonus fixe accordé au jeu à domicile laisse Lorient devant alors que Rennes s'est créé plus d'occasions.
- **Prudence statistique** : sur seulement `5` matchs, les notes moyennes restent très proches de la base naïve (qui prend un gros avantage grâce à un score tranché sur *Lazio – Lecce*) ; un échantillon beaucoup plus large reste nécessaire pour trancher statistiquement.

---

## 2. Les 5 matchs à venir verrouillés avant coup d'envoi (`U1` à `U5`)

Les `5` analyses d'avant-match ont été gelées le **25 novembre à 19h51 UTC** (avant le coup d'envoi de 20h00 UTC des matchs européens) et leurs empreintes numériques restent intactes dans [SHA256SUMS.txt](file:///c:/Users/OmniM/Code/Football-analysis/evaluations/moteur_1_v1_2/SHA256SUMS.txt).

| Match | Puissance globale | Forme récente | Domicile vs Extérieur | Buts attendus | Chances `1 / N / 2` | Score logique | Confiance | Fiche détaillée |
|---|---|---|---|---|---|---|---|---|
| **U1** · Inter vs VfB Stuttgart | Inter | Inter | Inter | `4,3` – `1,3` | `82 %` / `9 %` / `9 %` | **`3-1`** | `6,5 / 10` | [U1_6106253.md](file:///c:/Users/OmniM/Code/Football-analysis/evaluations/moteur_1_v1_2/reports/U1_6106253.md) |
| **U2** · Lille vs Bayern München | Bayern | Bayern | Bayern | `1,1` – `2,0` | `23 %` / `21 %` / `56 %` | **`0-1`** | `4,4 / 10` | [U2_6106310.md](file:///c:/Users/OmniM/Code/Football-analysis/evaluations/moteur_1_v1_2/reports/U2_6106310.md) |
| **U3** · Paris Saint-Germain vs Roma | PSG | PSG (serré) | Léger PSG | `2,5` – `1,6` | `57 %` / `18 %` / `25 %` | **`2-1`** | `4,9 / 10` | [U3_6106235.md](file:///c:/Users/OmniM/Code/Football-analysis/evaluations/moteur_1_v1_2/reports/U3_6106235.md) |
| **U4** · Angers vs Lens | Lens | Lens | Léger Lens | `1,3` – `2,5` | `22 %` / `18 %` / `59 %` | **`1-2`** | `4,7 / 10` | [U4_5803000.md](file:///c:/Users/OmniM/Code/Football-analysis/evaluations/moteur_1_v1_2/reports/U4_5803000.md) |
| **U5** · Mainz 05 vs Union Berlin | Mainz 05 | Mainz 05 | Mainz 05 | `2,3` – `0,9` | `67 %` / `18 %` / `15 %` | **`2-0`** | `5,3 / 10` | [U5_5881238.md](file:///c:/Users/OmniM/Code/Football-analysis/evaluations/moteur_1_v1_2/reports/U5_5881238.md) |

Tu peux consulter toutes les fiches détaillées réunies dans [FICHES_ANALYSE_PUISSANCE_10_MATCHS.md](file:///c:/Users/OmniM/Code/Football-analysis/evaluations/moteur_1_v1_2/FICHES_ANALYSE_PUISSANCE_10_MATCHS.md), et lancer la vérification des résultats finaux après le 28 novembre avec :
```powershell
.\.venv\Scripts\python.exe evaluations\moteur_1_v1_2\run_action_1b.py score-prospective
```

---

## 3. Points importants observés pour la suite de la méthode

1. **Écart offensif extrême sur Inter – Stuttgart** : quand une très grosse attaque rencontre une défense très perméable, multiplier simplement les deux indices monte l'espérance de l'Inter jusqu'à `4,3` buts (`82 %`). Ce point mérite qu'on discute d'un frein progressif sur les valeurs extrêmes avant de passer au Moteur 2.
2. **Distinguer un intérimaire d'un nouvel entraîneur** : sur le terrain, un adjoint qui assure l'intérim `2` ou `3` matchs (comme au Bayern sous Vincent Kompany) ne constitue pas un changement d'entraîneur, contrairement à l'arrivée réelle de Didier Digard à Lens. Cette distinction fonctionne désormais proprement sur les données d'avant-match.
3. **Dettes hors périmètre repérées pour plus tard** : l'ancien collecteur `fbref.py` (`505` lignes, repli Wayback qui casse son test d'erreur attendue) et la recherche Wikipédia de Stuttgart dans `local_press.py` (qui pointait sur la réserve `VfB Stuttgart II`) resteront à corriger lors d'une passe dédiée aux collecteurs.
