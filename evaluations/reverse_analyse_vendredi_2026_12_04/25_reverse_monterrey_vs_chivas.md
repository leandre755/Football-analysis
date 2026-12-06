# Reverse-analyse (`#25`) — Monterrey `0 - 0` Chivas

- **Compétition et coup d'envoi** : Liga MX, vendredi `04/12/2026`, `03 h 00` UTC.
- **Fiche d'avant-match** : [`25_monterrey_vs_chivas.md`](../vendredi_2026_12_04_prematch_v1/25_monterrey_vs_chivas.md) (retouchée après le coup d'envoi ; le journal des retouches ne montre aucune note ni prédiction modifiée).
- **Sources du match** : premier relevé du `05/12` (`resultats_vendredi_04_12.json`, match `1000022860`, retiré avec les données brutes de la campagne et lisible dans l'historique du dépôt), puis [page publique FotMob](https://www.fotmob.com/match/1000022860) relue le `06/12` (buts attendus révisés). Comptes rendus : [Telemundo](https://www.telemundo.com/deportes/liga-mx/monterrey-no-puede-sacar-ventaja-y-chivas-es-favorito-para-llegar-a-la-rcna612745), [Récord](https://www.record.com.mx/historia/sigue-imbatible-luis-cardenas-brilla-ante-chivas-y-rayados-resiste-en-la-semifinal-de-ida-2026120405130534748), [Claro Sports](https://www.clarosports.com/futbol/liga-mx/la-moneda-sigue-en-el-aire-monterrey-y-chivas-no-se-hacen-dano-y-se-dejan-todo-para-la-vuelta/).

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `0 - 0` | **EXACT** |
| Score final | `1 - 1` | `0 - 0` | Issue juste, score différent |
| `MT / Fin` | `X / X` | `X / X` | Juste |
| `1re MT / 2e MT` séparées | `X / X` | `X / X` | Juste |
| **Prédiction principale : Chivas ne perd pas à la pause** | Note B `7,0 / 10` | fréquence habituelle `66 %` | **VALIDÉE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : aucun but.
- **Occasions (domicile - extérieur)** : buts attendus `0,91 - 1,67` (1re MT `0,30 - 0,69`, 2e MT `0,61 - 0,98`), tirs `17 - 17` dont cadrés `5 - 5`, grosses occasions `0 - 3` (toutes manquées), arrêts des gardiens `5 - 5`.
- **Corners et discipline** : corners `6 - 5` (1re MT `0 - 1`, 2e MT `6 - 4`), cartons jaunes `3 - 2`, rouges `0 - 0`, fautes `14 - 13`.

## 2. Composition et lecture d'entraîneur (`Piste 35`)

- **Le contexte** : demi-finale aller de la phase finale, au stade de Monterrey. Selon la presse, en cas d'égalité sur les deux matchs, Chivas, premier de la saison régulière, se qualifie : Monterrey devait gagner l'un des deux matchs, Chivas pouvait se contenter de deux nuls.
- **Monterrey (`Almeyda`, `3-4-2-1`)** : sans `Guzmán`, `Pineda` ni `Andrada`, comme prévu, et sans ses deux buteurs `Cuypers` (`4` buts) et `Rossi` (`2`). En pointe, `Orellano` ; `de la Rosa` et `Corona` derrière.
- **Chivas (`Milito`, `3-4-2-1`)** : `Rangel` au but, `Alvarado`, `Sandoval` (`6` buts et passes), `Marín` et `Sepúlveda` titulaires ; `Bryan González` absent.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Une première mi-temps fermée** : `0,30` contre `0,69` but attendu. La seule grosse occasion est pour Chivas : `Sandoval` en contre à la `31e` (`0,46`), arrêté par `Cárdenas`.
2. **Après la pause, le jeu s'ouvre un peu** : Chivas contre et a deux grosses occasions (`Ledezma` `68e`, `Brian Gutiérrez` `78e`, `0,35`), toutes deux arrêtées par `Cárdenas`, que la presse désigne comme l'homme du match. Monterrey pousse en fin de match sans occasion nette.
3. **`0 - 0`** : la presse mexicaine parle d'une demi-finale fermée, voire ennuyeuse, chacun laissant tout pour le retour.

### 3.2 Ce qui a tenu : « Chivas ne perd pas à la pause »

- **La cause écrite a tenu** : Monterrey, privé de ses deux buteurs et de trois titulaires, n'avait pas marqué avant la pause lors de ses `5` derniers matchs ; ce soir encore, `0,30` but attendu avant la pause, aucune grosse occasion. Chivas n'avait pas encaissé avant la pause lors de ses déplacements (`6` selon la fiche d'avant-match, `5` dans les données relues).
- **Le règlement renforçait la prudence** : un nul arrangeait Chivas, qui n'avait aucune raison de se découvrir avant la pause.

### 3.3 Pourquoi `0 - 0` et pas le `1 - 1` prévu

- **Le but de Monterrey n'avait pas d'auteur** : sans `Cuypers` ni `Rossi`, il ne crée aucune grosse occasion de tout le match. La fiche s'appuyait sur une habitude (« Monterrey marque après un `0 - 0` »), construite avec ses buteurs.
- **Le but de Chivas a été empêché par `Cárdenas`** : trois grosses occasions, trois arrêts. C'est lui qui fait passer le score de `0 - 1` à `0 - 0`.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : un Monterrey sans buteurs et un match aller où le nul arrange l'un des deux.
- **Hasard** : la soirée de `Cárdenas`.

## 4. Ce que la note aurait dû dire

Une équipe visiteuse ne perd pas à la pause dans environ `66 %` des matchs. La note `7,0` était proche de cette fréquence : la lecture du rythme était juste, mais elle ajoutait peu à la chance elle-même.

Point de départ avec la nouvelle règle, recalculé après le match avec les seuls chiffres d'avant-match : fréquence habituelle `66 %`, boussole neutre `75 %` (chance calculée avec les seuls buts attendus tirés des matchs passés, sans ajustement), milieu `71 %`.

## 5. Leçon

Dans un match à élimination directe, le règlement est une cause à part entière : l'équipe à qui le nul suffit ne se découvre pas. Et un but annoncé pour une équipe privée de ses buteurs doit avoir un auteur probable, sinon il ne faut pas l'écrire.

## 6. Critères et pistes, un par un

Jugé après le match : `4` justes, `3` à affiner, `1` trompeur. Un verdict dit si l'annonce s'est vue ce soir-là, pas que la cause est prouvée.

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |
| Ligne 1 | Juste | `Chivas` n'encaisse pas avant la pause et `Monterrey` ne marque pas après. |
| Ligne 2 | À affiner | `Monterrey` reste muet avant la pause (juste) ; `Chivas` ne marque plus. |
| Ligne 5 | À affiner | Les deux gardiens signalés comme porteurs des résultats tiennent encore (`8,0` et `7,7`). |
| Ligne 6 | Juste | Attaque de `Monterrey` amputée : aucun but, aucune grosse occasion. |
| Piste 19 | Trompeur | `Monterrey` marquait tard après un `0 - 0` : rien. |
| Piste 28 | Juste | Match aller prudent donné en hypothèse : `0 - 0`. |
| Piste 29 | À affiner | Classement « sprinteur d'entame » démenti (`0 - 0`) ; la nuance écrite par la fiche était juste. |
| Piste 34 | Juste | Total annoncé autour de `10` : `11` corners. |

- **Rien à juger** (aucune annonce vérifiable, condition non réalisée ou donnée absente) : lignes 3, 4, 7 ; pistes 1, 5 et 20, 12 et 21b, 14, 21a, 27.
- **Pistes 25 et 35** : voir la section `2`.

`[Claude Sonnet 5.5 — Claude Code]` (première version) · `[Claude Opus 5.5 — Claude Code]` (causes ajoutées le `06/12/2026`)
