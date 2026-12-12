# Verrou 3 — relecture finale 3 — reverse-analyses jeudi 10/12/2026 domestique (`8` matchs)

## Verdict général
AUCUN DÉFAUT

## Défauts bloquants
- Aucun.

## Défauts non bloquants
- Aucun.

## Points vérifiés sans défaut
- Les `8` fiches ont été confrontées à leur dossier et au brut : scores de pause et finaux, minutes et camps des buts, statistiques par mi-temps, compositions et minutes des remplacements concordent partout, y compris les penaltys (`Keshim Al Qahtani` `90+6e` manqué, `El Saghiri` `49e` converti) et les buts sur coups arrêtés nommés avec action au-delà de l'origine « non tranchée » quand elle n'est pas décrite (`ThrowInSetPiece`, `FromCorner`, `FreeKick`, `SetPiece`).
- La cohérence interne tient sur les `8` fiches : tableau de section `1`, récits de section `3`, notes de section `4`, verdicts de section `6` et verdicts du résumé JSON concordent match par match, avec création et conversion écrites séparément et chaque écart disséqué but par but avec son indice pré-match observable.
- La synthèse concorde avec l'agrégat automatique et le résumé JSON : `7/8` événements, `0/8` score final exact, `1/8` à la pause, calibration `1/1` (`6,0-6,5`) et `6/7` (`7,0-7,5`), causes et pistes trompeuses recomptées depuis les sections `6` et le JSON, exemples vérifiés dans les fiches concernées, signature modèle/harnais présente en bas et zéro cote.
