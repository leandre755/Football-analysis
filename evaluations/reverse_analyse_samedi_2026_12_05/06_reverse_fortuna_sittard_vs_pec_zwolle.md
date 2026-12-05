# Reverse-analyse (06) — Fortuna Sittard 0 - 0 PEC Zwolle

- **Résultat réel** : `0 - 0` (`0 - 0` MT), terminé. Tirs `15 - 13`, buts attendus `1.38 - 0.56`, cadrés attendus `0.48 - 0.99`, corners `6 - 8` (**`14` au total**), passes `402 - 362`.
- **Prédiction figée avant match** : MT `0 - 0`, final `1 - 2`, prédiction causale `Plus de 9,5 corners dans le match`, Note A `3.5`, Note B `7.5`.
- **Verdict** : `RÉUSSITE` de la prédiction causale (`14` corners) et de la mi-temps exacte (`0 - 0`), `ÉCHEC` du score final.

## Diagnostic (Cas A et B)
- **Pourquoi la prédiction corners tient** : les deux équipes concédaient `7.86` et `7.29` corners sur leur terrain du jour ; le total réel (`14`) est même au-dessus de la boussole (`12.6`). C'est le mécanisme le plus robuste de la fiche.
- **Pourquoi le score final diffère** : PEC a tiré `13` fois pour `0.56` attendu (tirs de mauvaise qualité, `xGOT 0.99` : son gardien a même mieux fait que les frappes adverses), et Fortuna `15` fois pour `1.38` avec `0.48` après cadrage : `Schendelaar` a été décisif. Mon scénario `1 - 2` supposait que la fraîcheur de PEC et l'effondrement physique de Fortuna produiraient des buts en `2e` MT : la `2e` MT fut `0 - 0`.
- **Ce qui était juste** : `0 - 0` à la pause, le volume de corners, la lecture d'un match où les défenses concèdent mais les gardiens tiennent.

## Jugement des lignes et pistes
- `Ligne 7` : juste (le meilleur signal de la fiche).
- `Ligne 5` : partiellement juste (les gardiens ont bien été les facteurs).
- `Piste 5` : fausse dans sa conséquence (la fraîcheur de PEC n'a pas produit de but).
- `Piste 19` : fausse (PEC à `1 - 1+` / `0 - 0` n'a pas accéléré comme prévu).

## Ce qui change dans la méthode
Les prédictions de volume (corners) résistent mieux que les prédictions de score quand les deux équipes se neutralisent : c'est le bon réflexe du « coussin anti-bruit irréductible » (`methode/03`).
