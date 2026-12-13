# Verrou 3 — tour 3 — Reverse-analyses Ligue Europa du jeudi 10/12/2026 (16 fiches)

## Verdict général
DÉFAUTS : 4

## Défauts bloquants
- [13_reverse_benfica_vs_ofi_crete.md] §2, ligne 29 (OFI Crete) — la fiche compte « les trois changements crétois de la `46e`–`83e` », alors que le dossier liste quatre remplacements crétois dans cette fenêtre — preuve : dossier `13_benfica_vs_ofi_crete`, remplacements `46` Karachalios -> Apostolakis, `46` Cantalapiedra -> Theodosoulakis, `73` Nuss -> Kanellopoulos, `83` Fountas -> Iseka (4 entrées, en 3 fenêtres).
- [14_reverse_lech_poznan_vs_ferencvaros.md] §2, ligne 28 (Lech Poznań) — la fiche écrit qu'`Ishak` « ne joue que `9` minutes » après une entrée à la `64e`, ce qui est arithmétiquement faux sur un match de `90` minutes et plus — preuve : dossier `14_lech_poznan_vs_ferencvaros`, remplacement `64` Agnero -> Ishak ; une entrée à la `64e` couvre le reste du match (au moins `26` minutes réglementaires), pas `9` minutes.

## Défauts non bloquants
- [02_reverse_anderlecht_vs_tsg_hoffenheim.md] §4, ligne 61 — « sur un match où la Belgique adverse a produit `15` tirs cadrés » : les `15` tirs cadrés sont ceux d'Hoffenheim, l'équipe extérieure, et non d'une « Belgique adverse » (Anderlecht, l'équipe belge, est à domicile) — preuve : dossier `02_anderlecht_vs_tsg_hoffenheim`, tirs cadrés domicile-extérieur `2 - 15` ; le chiffre est juste, l'attribution nominale est fausse.
- [14_reverse_lech_poznan_vs_ferencvaros.md] §3.4, ligne 56 — la parenthèse qui refuse le « pur hasard » des deux buts contre son camp invoque « une surface visitée `31` fois par Ferencváros », alors que les `31` ballons touchés par Ferencváros sont dans la surface de Lech, aux antipodes des deux contre-son-camp concédés dans la surface de Ferencváros — preuve : dossier `14_lech_poznan_vs_ferencvaros`, ballons touchés dans la surface adverse `27 - 31` (Lech à domicile `27`, Ferencváros `31`) ; la cause invoquée ne produit pas les faits qu'elle doit expliquer (les deux buts contre son camp favorables à Lech naissent dans la surface de Ferencváros).

## Points vérifiés sans défaut
- Scores de pause et finaux, découpages `MT / Fin` et par mi-temps, minutes et situations des buts sur coup de pied arrêté et sur penalty (y compris les deux penaltys manqués du brut, `Iglesias` `29e` et `Gabrielsen` `60e`, tous deux `AttemptSaved`), statistiques par mi-temps, corners, cartons et remplacements cités en §1-§3 des 16 fiches confrontés aux dossiers : conformes aux valeurs des oracles (hors les deux défauts bloquants ci-dessus).
- Cohérence fiche ↔ `_resume_batch_uel1.json` / `_resume_batch_uel2.json` : scores annoncés/réels, verdicts d'événement, `MT / Fin`, mi-temps séparées et Notes B concordent pour les 16 matchs ; les causes et pistes trompeuses des JSON recoupent les sections 3-6 des fiches.
- Symétrie, séparation création/conversion et traitement des coups de pied arrêtés/penaltys (`non tranchée` au-delà de l'origine du brut) tenus dans les sections 3-5 des 16 fiches, y compris pour le score exact de Marseille (06) et les écarts d'un but ou d'une mi-temps des autres fiches.
