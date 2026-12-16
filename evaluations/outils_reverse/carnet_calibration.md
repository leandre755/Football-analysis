# Carnet de calibration des prédictions (cumul)

Branche A : aucune cote. Tenu par `scripts/carnet_calibration.py` et `scripts/agregat_campagne.py`.
La ligne `1` de la Note B y lit la réussite passée du type d'événement prédit (methode/03).
Point de départ : étude du `15/12/2026` (campagnes du `04` au `10/12`, règle de la Note B du `04/12`).
Le type est rangé automatiquement à partir du texte de la prédiction : à quelques cas près, il peut différer du classement vérifié à la main de l'étude (ex. `43` « une équipe marque » ici, `50` dans l'étude).

### Toutes campagnes

- Prédictions jugées : `215` · réussite `70 %` pour `71 %` annoncés en moyenne

| Note B | Prédictions | Annoncé | Réel | Fréquence habituelle |
|---|---:|---:|---:|---:|
| 6,0 à 6,4 | 15 | 60 % | 80 % | 56 % |
| 6,5 à 6,9 | 54 | 65 % | 72 % | 57 % |
| 7,0 à 7,4 | 76 | 71 % | 70 % | 65 % |
| 7,5 à 7,9 | 49 | 76 % | 65 % | 67 % |
| 8,0 et plus | 21 | 81 % | 67 % | 71 % |

- Score de Brier de la note : `0.218` · « toujours la moyenne » : `0.211` (plus bas = mieux)
- Pouvoir de tri de la note : `0.45` (`0,50` = pile ou face)
- Selon la Note A : `5` ou plus `84 %` sur `49` · sous `5` `61 %` sur `44`

| Type d'événement | Prédictions | Annoncé | Réel | Fréquence habituelle |
|---|---:|---:|---:|---:|
| Ne perd pas / pas mené à la pause | 35 | 72 % | 89 % | 64 % |
| Plafond de buts | 29 | 69 % | 76 % | 59 % |
| Au moins 2 ou 3 buts | 31 | 71 % | 74 % | 67 % |
| Une équipe marque | 43 | 75 % | 67 % | 74 % |
| Les deux équipes marquent | 23 | 66 % | 57 % | 56 % |
| Événement de mi-temps | 31 | 70 % | 48 % | 58 % |
| Victoire sèche | 8 | 66 % | 62 % | 41 % |
| Corners | 9 | 73 % | 78 % | n/a |
| Équipe marque ou encaisse 2+ | 6 | 68 % | 83 % | n/a |

### Par campagne

| Campagne | Prédictions | Annoncé | Réel |
|---|---:|---:|---:|
| dimanche 06/12 | 77 | 68 % | 70 % |
| jeudi 10/12 UEL+UECL | 33 | 70 % | 76 % |
| jeudi 10/12 championnats | 8 | 71 % | 88 % |
| lundi 07/12 | 14 | 66 % | 79 % |
| mardi 08/12 Ligue des champions | 9 | 76 % | 56 % |
| mardi 08/12 championnats | 16 | 76 % | 69 % |
| mercredi 09/12 | 22 | 74 % | 64 % |
| samedi 05/12 | 7 | 70 % | 57 % |
| vendredi 04/12 | 29 | 75 % | 66 % |
