# Verrou 3 — tour final 3 de campagne — reverse-analyses mardi 08/12/2026 championnats (17 fiches + synthèse)

## Verdict général
DÉFAUTS : 2

## Défauts bloquants
Aucun.

## Défauts non bloquants
- [06_reverse_wrexham_vs_charlton.md] §3.3 « Conversion » (ligne 47) et §6 Piste 32 (ligne 79) / Piste 36 (ligne 81) — la fiche affirme « `46'` `Coventry`, tir arrêté … **seul tir cadré visiteur du match** », « aucun tir cadré visiteur avant la pause, et un seul sur tout le match » : la carte des tirs du brut lié contient aussi `7'` `Karlan Grant`, `AttemptSaved` (`0,077` but attendu), en première période. Les statistiques agrégées du dossier (`Shots on target` extérieur `1`, `Keeper saves` domicile `1`) ne comptent qu'un tir cadré visiteur : la fiche réconcilie les deux sources sans le dire et présente comme unique un tir que le brut liste. Cela ne change pas les verdicts de fenêtre (après la `61e` : seul `74'` `Ramsay`), mais l'affirmation « seul … du match » est fausse au brut.
- [SYNTHESE_REVERSE_ANALYSE_MARDI_08_12.md] §4, paragraphe « Pistes jugées trompeuses » (ligne 74) — « La Piste 13 reste la plus citée : ses tendances par mi-temps se vérifient souvent quand elles sont lues avec le régime propre de chaque période » : dans cette campagne, la Piste 13 est jugée `12` fois dans les tableaux §6 (`8` Trompeur, `4` À affiner, `0` Juste), donc aucune vérification positive n'est établie ; le « `6` réussites / `2` échecs » qui lui est attribué juste avant compte les issues des événements des matchs où elle est jugée Trompeur (colonne « croisées aux verdicts » de l'agrégat), pas les verdicts de la piste. En outre, « la plus citée » n'est vrai que dans cette liste restreinte : au total des §6, la Piste 34 est jugée `16` fois et la Piste 21b `15` fois, contre `12` pour la Piste 13.

## Points vérifiés sans défaut
- Les `17` fiches relues en entier contre leurs `17` dossiers : scores (pause, final, `MT / Fin`, `1re / 2e MT`), buts (minute, joueur, camp), tirs, cadrés, grosses occasions, manquées, possession, corners, cartons, fautes et ballons dans la surface concordent ; aucune valeur inversée domicile-extérieur, compositions réelles, minutes des remplacements, statuts de feuille au vocabulaire fermé et listes complètes de la Piste 21b retrouvés au dossier pour chaque joueur annoncé.
- Carte des tirs du brut lié : sommes des fenêtres après borne recalculées (05, 08, 09, 10, 12, 13, 19), origines des buts (`FromCorner`, `FastBreak`, `RegularPlay`, `SetPiece`, `Penalty`), arrêts des gardiens et buts attendus cadrés concédés recoupés avec `Keeper saves` et `xG on target` pour les `17` matchs ; le cas reporté (18) ne contient aucun score ni leçon sportive inventée.
- Synthèse : `11/16` événements, `4/16` pauses exactes, `5/16` issues finales, `2/16` `MT / Fin`, `1/16` découpage par mi-temps, `40` buts annoncés contre `46` réels, `30` écarts par équipe (moyenne `1,88`), tableau match par match, causes (`9` lignes) et `15` pistes trompeuses recalculés depuis les §6 et les JSON de lots ; paliers de Note B, moyenne `121,2/16 = 7,6` et convention `57,5 %` explicitée contre le `25 %` de l'agrégat (vérifié dans `agregat_campagne.py` : complément de « marque » appliqué à « ne marque pas plus d'un but ») ; `17` liens pré-match justes, `18` signatures modèle/harnais présentes, `0` cote.

[SubQ Savant 1.4 Free — OpenCode]
