# Reverse-analyse (03) — Brentford 1 - 1 Manchester City

- **Résultat réel** : `1 - 1` (`0 - 1` MT), terminé. `Haaland` `45e` (penalty), `Igor Thiago` `88e`. Tirs `14 - 17`, buts attendus `2.03 - 2.30`, cadrés attendus `1.84 - 1.50`, corners `7 - 4`.
- **Prédiction figée avant match** : MT `1 - 0`, final `2 - 2`, prédiction causale `Les deux équipes marquent`, Note A `3.5`, Note B `6.5`.
- **Verdict** : `RÉUSSITE` de la prédiction causale (`Les deux équipes marquent`), `ÉCHEC` du score exact (`1 - 1` réel), MT inexacte.

## Diagnostic (Cas A et B)
- **La prédiction passe et pourquoi elle n'a pas échoué** : les deux attaques ont marqué, mais par des chemins différents de mon scénario. City a ouvert sur penalty juste avant la pause (alors que je la disais lente en `1re` MT dehors), Brentford a égalisé à la `88e` par `Igor Thiago`, exactement dans le temps fort final que je décrivais (`5 : 1` en `76'-90+'` à domicile).
- **Pourquoi le score exact diffère** : `2 - 2` supposait deux buts de chaque côté ; il en manque un à chacun, malgré `2.03` et `2.30` attendus (les deux gardiens ont été bons : `Kelleher` `6.8`, `Donnarumma` `7.2`). La MT était inversée : `0 - 1` au lieu de `1 - 0`.
- **Ce qui était juste** : la lecture « match ouvert, buts des deux côtés », la réaction finale du receveur et l'état mené à la pause (`2e` MT `1 : 0`, exactement le profil documenté sur `1` match).
- **Ce qui était faux** : mon « sprinter d'entame » à domicile a échoué en `1re` MT (`Haaland` avant la pause), et le levier corners penchait du mauvais côté (`7 - 4` pour Brentford alors que j'annonçais City devant).

## Jugement des lignes et pistes
- `Ligne 1` : juste (deux équipes ouvertes).
- `Ligne 7` : fausse sur l'avantage corners.
- `Piste 19` : juste sur la `2e` mi-temps en état « mené » du receveur.
- `Piste 13` : partiellement juste (but tardif brentfordais), fausse sur l'entame cityenne.

## Ce qui change dans la méthode
Quand la Note B est basse (`6.5`) et que le match est un pile ou face, la prédiction d'un événement binaire (les deux marquent) survit mieux que le score exact : la séparation entre `Note A` (score) et `Note B` (événement) fonctionne comme prévu.
