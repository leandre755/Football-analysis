# Carnet de calibration des prédictions (cumul)

Branche A : aucune cote. Tenu par `scripts/carnet_calibration.py` et `scripts/agregat_campagne.py`.
La ligne `1` de la Note B y lit la réussite passée du type d'événement prédit (methode/03).
Point de départ : étude du `15/12/2026` (campagnes du `04` au `10/12`, règle de la Note B du `04/12`).
Le type est rangé automatiquement à partir du texte de la prédiction : à quelques cas près, il peut différer du classement vérifié à la main de l'étude (ex. `43` « une équipe marque » ici, `50` dans l'étude).

### Toutes campagnes

- Prédictions jugées : `280` · réussite `72 %` pour `71 %` annoncés en moyenne

| Note B | Prédictions | Annoncé | Réel | Fréquence habituelle |
|---|---:|---:|---:|---:|
| < 6,0 | 2 | 52 % | 100 % | n/a |
| 6,0 à 6,4 | 24 | 61 % | 83 % | 56 % |
| 6,5 à 6,9 | 58 | 65 % | 71 % | 57 % |
| 7,0 à 7,4 | 103 | 71 % | 73 % | 64 % |
| 7,5 à 7,9 | 69 | 76 % | 68 % | 67 % |
| 8,0 et plus | 24 | 81 % | 71 % | 71 % |

- Score de Brier de la note : `0.208` · « toujours la moyenne » : `0.201` (plus bas = mieux)
- Pouvoir de tri de la note : `0.46` (`0,50` = pile ou face)
- Selon la Note A : `5` ou plus `81 %` sur `52` · sous `5` `61 %` sur `46`

| Type d'événement | Prédictions | Annoncé | Réel | Fréquence habituelle |
|---|---:|---:|---:|---:|
| Ne perd pas / pas mené à la pause | 46 | 72 % | 89 % | 64 % |
| Plafond de buts | 40 | 69 % | 78 % | 59 % |
| Au moins 2 ou 3 buts | 34 | 71 % | 76 % | 67 % |
| Une équipe marque | 69 | 74 % | 70 % | 74 % |
| Les deux équipes marquent | 25 | 66 % | 56 % | 56 % |
| Événement de mi-temps | 33 | 70 % | 52 % | 58 % |
| Victoire sèche | 16 | 66 % | 69 % | 41 % |
| Corners | 9 | 73 % | 78 % | n/a |
| Équipe marque ou encaisse 2+ | 8 | 68 % | 88 % | n/a |

### Par campagne

| Campagne | Prédictions | Annoncé | Réel |
|---|---:|---:|---:|
| dimanche 06/12 | 77 | 68 % | 70 % |
| dimanche 13/12 (canal) | 19 | 67 % | 95 % |
| jeudi 10/12 UEL+UECL | 33 | 70 % | 76 % |
| jeudi 10/12 championnats | 8 | 71 % | 88 % |
| jeudi 17/12 (canal) | 23 | 73 % | 78 % |
| lundi 07/12 | 14 | 66 % | 79 % |
| mardi 08/12 Ligue des champions | 9 | 76 % | 56 % |
| mardi 08/12 championnats | 16 | 76 % | 69 % |
| mardi 15/12 (canal) | 13 | 73 % | 77 % |
| mercredi 09/12 | 22 | 74 % | 64 % |
| mercredi 16/12 (canal) | 5 | 71 % | 80 % |
| samedi 05/12 | 7 | 70 % | 57 % |
| samedi 26/12 | 5 | 71 % | 40 % |
| vendredi 04/12 | 29 | 75 % | 66 % |
