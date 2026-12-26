# Agrégat automatique — samedi 26/12

## Chiffres automatiques (prédit figé vs réel collecté)

- Matchs joués confrontés : `5` · non joués/reportés : `0`
- Score final exact : `0/5` (0.0 %)
- Score à la mi-temps exact : `3/5` (60.0 %)
- Issue finale juste : `0/5` (0.0 %)
- Issue à la pause juste : `3/5` (60.0 %)
- `MT / Fin` juste : `0/5` (0.0 %)
- `1re MT / 2e MT` juste : `0/5` (0.0 %)
- Buts annoncés au total : `9` contre `10` réels
- Écart final d'un seul but : `3/5` matchs
- Buts annoncés avant la pause : `2` contre `4` réels (sur `5` matchs avec score MT)

### Comparaison aux réflexes sans analyse (methode/05, `15/12/2026`)

- Score de pause exact : nous `60.0 %` · « toujours `0 - 0` » `40.0 %`
- Score final exact : nous `0.0 %` · « toujours `1 - 1` » `20.0 %`
- Issue finale : nous `0.0 %` · « toujours domicile » `0.0 %`
- Erreur moyenne sur le score final (somme des écarts par équipe) : `1.40` (somme des écarts `7` sur `5` matchs)

## Verdict des prédictions causales (résumés de lots)

- Réussite : `2` (40.0 %)
- Échec : `3` (60.0 %)

### Calibration par palier de Note B

- `6.0-6.5 (piégeux)` : `0/2` réussites (0.0 %) · `56 %` de fréquence habituelle moyenne sur `1` matchs mesurables
- `7.0-7.5 (lisible)` : `2/3` réussites (66.7 %) · `62 %` de fréquence habituelle moyenne sur `2` matchs mesurables

### Causes invoquées dans les fiches reverse

- `Cause n°19` : `3` matchs · événements `0` réussites / `3` échecs · score final exact `0` · Note B moyenne `6.8`
- `Cause n°21` : `2` matchs · événements `0` réussites / `2` échecs · score final exact `0` · Note B moyenne `6.9`
- `Cause n°2` : `1` matchs · événements `0` réussites / `1` échecs · score final exact `0` · Note B moyenne `6.6`
- `Cause n°15` : `1` matchs · événements `0` réussites / `1` échecs · score final exact `0` · Note B moyenne `6.6`
- `Cause n°10` : `1` matchs · événements `1` réussites / `0` échecs · score final exact `0` · Note B moyenne `7.6`
- `Cause n°16` : `1` matchs · événements `1` réussites / `0` échecs · score final exact `0` · Note B moyenne `7.6`
- `Cause n°3` : `1` matchs · événements `0` réussites / `1` échecs · score final exact `0` · Note B moyenne `7.5`

### Pistes jugées trompeuses (croisées aux verdicts)

- `Piste 16` : `2` matchs · événements `1` réussites / `1` échecs
- `Piste 19` : `1` matchs · événements `0` réussites / `1` échecs
- `Piste 12` : `1` matchs · événements `0` réussites / `1` échecs
- `Piste 17` : `1` matchs · événements `1` réussites / `0` échecs

## Bilan de calibration de la campagne (repères fixes, methode/05 §1)

### Cette campagne

- Prédictions jugées : `5` · réussite `40 %` pour `71 %` annoncés en moyenne

| Note B | Prédictions | Annoncé | Réel | Fréquence habituelle |
|---|---:|---:|---:|---:|
| 6,0 à 6,4 | 1 | 63 % | 0 % | n/a |
| 6,5 à 6,9 | 1 | 66 % | 0 % | 56 % |
| 7,0 à 7,4 | 1 | 74 % | 100 % | 56 % |
| 7,5 à 7,9 | 2 | 76 % | 50 % | 69 % |

- Score de Brier de la note : `0.304` · « toujours la moyenne » : `0.240` (plus bas = mieux)
- Pouvoir de tri de la note : `0.83` (`0,50` = pile ou face)
- Selon la Note A : `5` ou plus `33 %` sur `3` · sous `5` `50 %` sur `2`

| Type d'événement | Prédictions | Annoncé | Réel | Fréquence habituelle |
|---|---:|---:|---:|---:|
| Ne perd pas / pas mené à la pause | 3 | 75 % | 67 % | 62 % |
| Les deux équipes marquent | 1 | 66 % | 0 % | 56 % |
| Victoire sèche | 1 | 63 % | 0 % | n/a |

- Échecs dont la cause était déjà écrite dans la fiche (Cause n°21) : `2`

Versé au [carnet de calibration](../../outils_reverse/carnet_calibration.md) (`280` prédictions au total).

## Tableau des matchs

| Match | Prédiction | Verdict | MT prédit | MT réel | Fin prédite | Fin réelle | Note B |
|---|---|---|---|---|---|---|---:|
| Wolverhampton Wanderers - Swansea City | Wolves gagne le match | Échec | 1-0 | 1-0 | 2-1 | 2-2 | 6.3 |
| Cardiff City - Millwall | Les deux équipes marquent | Échec | 1-0 | 0-1 | 2-1 | 0-1 | 6.6 |
| Queens Park Rangers - Bristol City | QPR ne perd pas | Réussite | 0-0 | 0-0 | 1-0 | 1-1 | 7.6 |
| Lincoln City - West Bromwich Albion | West Brom ne perd pas | Réussite | 0-0 | 0-0 | 0-1 | 0-0 | 7.4 |
| Stoke City - Wrexham | Stoke ne perd pas | Échec | 0-0 | 0-2 | 1-0 | 1-2 | 7.5 |
