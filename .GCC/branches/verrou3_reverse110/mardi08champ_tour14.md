# Verrou 3 — tour 14 — championnats du mardi 08/12/2026

Relecteur indépendant neuf : 17 fiches relues (`01` à `14`, `16`, `18`, `19`) contre leurs dossiers, leurs JSON bruts, les fiches pré-match (lecture seule) et les deux `_resume_batch`. Aucun dossier `_marche` lu.

## Verdict général
DÉFAUTS : 6

## Défauts bloquants
- Aucun.

## Défauts non bloquants
- [04_reverse_swansea_vs_bolton.md] §2, ligne 29 : « Les quatre joueurs déclarés indisponibles avant le match (`Hardie`, `Erhahon`, `Toal`, `Nelson`) figurent tous sur le banc ». La fiche pré-match en déclarait cinq : « Indisponibles : `Jayden Nelson`, `Eoin Toal`, `Ryan Hardie`, `John McAtee`, `Ethan Erhahon` ». `McAtee` ne figure ni dans le onze ni sur le banc du dossier (banc réel : Hardie, Erhahon, Watson, Bonham, Toal, Brunt, Nelson, Gale, Lott). La phrase devrait dire « quatre des cinq » et nommer `McAtee`.
- [14_reverse_talaea_el_geish_vs_wadi_degla.md] §6, Piste 24 : « Le `0 - 0` final était chiffé à `11 %` par la boussole ». La fiche pré-match (Piste 24) donne « Un `0 - 0` est possible (`9` à `10 %` selon la boussole), pas central » ; `11 %` n'apparaît nulle part dans la pré-match.
- [03_reverse_qpr_vs_wolves.md] §3.2, premier bullet : « Le volume annoncé (`plus de trois grosses occasions par réception`) s'est bien produit ce soir-là ». Le dossier donne exactement `3` grosses occasions pour QPR (`Big chances` `3 - 2`), donc pas « plus de trois » ; l'annonce pré-match était `3,11` par match.
- [14_reverse_talaea_el_geish_vs_wadi_degla.md] §6, Piste 36 : « ... contrairement à l'annonce d'un risque de deux buts ». La Piste 36 de la fiche pré-match annonce l'inverse : « un but de Tala'ea tôt ne lui donnerait pas un deuxième ». Le « risque de deux buts » vient d'une autre section de la pré-match (« si Tala'ea pousse plus que d'habitude, il peut marquer deux fois »), pas de cette piste.
- [10_reverse_carrarese_vs_pisa.md] §6, Ligne 1 : « ... contre les deux visiteurs du haut précédents ». La fiche pré-match (Ligne 4) écrit : « Les trois visiteurs de la première moitié du classement (Mantova, Modena, Benevento) ont tous marqué » à Carrarese ; la fiche reverse en compte deux.
- [13_reverse_sampdoria_vs_modena.md] §3.3, second bullet : « au lieu d'un titulaire épuisé attraqué à froid » — coquille : « attraqué » n'est pas un mot ; lire « attrapé » (ou « lancé à froid »).

## Points vérifiés sans défaut
- Les 17 scores (pause et final), buts (minute, joueur, camp), corners, cartons, tirs, buts attendus, grosses occasions, possession et remplacements cités dans les fiches correspondent aux dossiers et aux JSON bruts ; les deux penalties (Swansea `88'`, Mantova `45+1'`) et le contre-son-camp de `Del Lungo` (`11`) sont traités avec leur action « non tranchée » ou décrite, et les buts sur coup de pied arrêté citent leur situation du brut (`FromCorner` pour `Darling`, `Arblaster`, `Tanganga`, `Krejcí`, `Thomason`, `Brunori`, `Delli Carri` ; `SetPiece` pour `Kayembe` ; `FreeKick` pour `Lankshear`).
- Les prédits (scores MT/final, `MT / Fin`, `1re / 2e MT`, Notes A et B) des 17 fiches correspondent aux dossiers, et les 17 entrées des deux `_resume_batch` donnent les mêmes verdicts, scores annoncés/réels et fiches sources ; la fiche 18 (match reporté) ne fabrique aucun score ni leçon sportive et reste `Sans prédiction` dans le JSON.
- La séparation création / conversion est écrite dans les 17 fiches, et les freins déjà écrits dans les pré-match (finition sous les occasions, défense solide sur balles arrêtées, `0 - 0` écarté) sont repris avec leur cause et leur vérification du soir.
