# Verrou 3 — tour 25 — Reverse-analyses Ligue Europa du jeudi 10/12/2026 (16 fiches du lot UEL)

## Verdict général
DÉFAUTS : 11 (4 bloquants, 7 non bloquants)

## Défauts bloquants

- [05_reverse_jagiellonia_bialysto_vs_crystal_palace.md] §6, ligne Piste 36 — « Jagiellonia n'est jamais menée dans le match analysé » est faux, et le volet annoncé « quand elle est menée contre un bon bloc elle s'éteint » a été réalisé puis renvoyé en « Rien à juger » comme condition jamais réalisée. Preuve : le dossier donne les buts `16` E Jørgen Strand Larsen puis `22` D Ousmane Sow, donc Jagiellonia (domicile) est menée `0 - 1` de la 16e à la 22e ; la séquence que la fiche cite elle-même commence par `0 - 1` (`0 - 1`, `1 - 1`, `2 - 1`, `2 - 2`), et le Jagiellonia a égalisé à la 22e, ce qui est exactement le comportement à juger.
- [02_reverse_anderlecht_vs_tsg_hoffenheim.md] §6, ligne Ligne 1 (l. 71) — paire « (`2,40` contre `0,50`) » sans camps nommés, et c'est le camp du chiffre le plus faible (`0,50`) qui est nommé juste après la paire (`Hoffenheim`), alors que le format imposé demande `<domicile> - <extérieur>` avec les deux camps nommés et le camp au chiffre le plus élevé nommé juste après. Preuve fiche pré-match, Ligne 1 : Anderlecht à domicile `2,40` (buts marqués et points par match), Hoffenheim à l'extérieur `0,50`.
- [06_reverse_marseille_vs_celta_vigo.md] §3.3 (l. 51) — paires de corners `0 - 2` à la pause, `3 - 3` au final, `3 - 1` en seconde mi-temps sans camps nommés à la première citation (seul « Marseille » apparaît en fin de parenthèse) ; la paire « (`25 - 18` ballons touchés dans la surface adverse pour Marseille) » ne nomme pas le camp extérieur. Preuve dossier : corners `1re` MT `0 - 2`, `2e` MT `3 - 1`, total `3 - 3` ; `Touches in opposition box` 25 - 18.
- [06_reverse_marseille_vs_celta_vigo.md] §6, ligne Piste 34 (l. 83) — « `0 - 2` avant le repos, `3 - 1` après, total `3 - 3` » : paires nues sans camps. Preuve dossier : corners `1re` MT Marseille `0` – Celta `2` ; `2e` MT Marseille `3` – Celta `1` ; total `3 - 3`.

## Défauts non bloquants

- [05_reverse_jagiellonia_bialysto_vs_crystal_palace.md] §6, lignes Pistes 19 et 25 — même affirmation fausse « n'est jamais menée » (elle est menée `0 - 1` de la 16e à la 22e) ; les verdicts restent justifiés car les conditions réellement visées (menée après le repos, menée à la pause) ne sont, elles, jamais réalisées, mais le motif entre parenthèses est faux.
- [01_reverse_az_alkmaar_vs_sk_sturm_graz.md] §6, ligne Piste 21a — verdict « Juste » alors que l'annonce ne s'est pas vue : `Hoedt` et `Chávez`, les deux joueurs nommés, ne prennent aucun carton au dossier, et un rouge survient (`Daal`, `51e`, second jaune après la `26e`), ce qui contredit le « sans plus » annoncé. Preuve dossier, cartons : `26` Daal jaune, `29` Byskov jaune, `31` Koopmeiners jaune, `33` Stankovič jaune, `51` Daal jaune-rouge, `72` Koller jaune, `88` Rózga jaune.
- [01_reverse_az_alkmaar_vs_sk_sturm_graz.md] §3.2, puce « La victoire d'AZ en seconde période » — référence « (`Lignes 1, 2, 13`) » erronée : il n'existe pas de Ligne 13, la 13e est une Piste (Piste 13, tendances par mi-temps).
- [04_reverse_hapoel_be_er_vs_juventus.md] §3.2 et §3.3 — « `4,67` attendus concédés pour `2` encaissés » puis « concédait `4,67` attendus en première mi-temps pour `2` buts encaissés » sans dire qu'il s'agit d'un cumul sur `5` entames. Preuve fiche pré-match : « `4,67` buts attendus concédés en `5` entames pour `2` seuls encaissés ». Tel qu'écrit, le chiffre se lit comme un chiffre par match (magnitude multipliée par cinq).
- [14_reverse_lech_poznan_vs_ferencvaros.md] fin de fiche — la ligne `[Causes de l'index : ...]` présente dans les quinze autres fiches du lot est absente, alors que §3.3 cite bien `Cause n°7`, `Cause n°3` et `Cause n°5`, exactement le champ `causes` du résumé JSON.
- [02_reverse_anderlecht_vs_tsg_hoffenheim.md] §3.3 (l. 48) — paire « (`2,40` contre `1,00`) » sans identifier qu'il s'agit de l'attaque et de la défense d'Anderlecht chez elle (fiche pré-match, Ligne 1 : « l'attaque d'Anderlecht chez lui (`2,40`) ... la défense d'Anderlecht chez lui (`1,00`) ») ; la lecture croisée avec le `1,50` de Hoffenheim devient ambiguë.
- [10_reverse_ac_milan_vs_sunderland.md] §3.2, ligne Ligne 7 (l. 45) — « (`5`-`6` espérés, `4` réels) » ne dit pas que le `4` est le volume de Sunderland (extérieur) : le total réel des corners est `6` (`2 - 4` au dossier), donc la paire se lit comme fausse si on l'applique au total.

## Points vérifiés sans défaut

- Les 16 tableaux §1 (pause, final, `MT / Fin`, `1re / 2e MT`, verdict de l'événement principal) et les 16 blocs statistiques (buts attendus, tirs cadrés, grosses occasions, possession, corners, cartons, fautes, par mi-temps) correspondent aux dossiers et aux `_resume_batch_uel1.json` / `_resume_batch_uel2.json`.
- Origine de chaque but relue au brut quand elle est affirmée (penalty, corner, csc, contre-attaque : tir de la 55e à `0,879` attendu pour le triplé d'Asllani en 02, `0,7538` pour Kolo Muani en 04), buts sur coup de pied arrêté et penalties tenus hors conversion de jeu courant.
- Fenêtres de sous-période correctement découpées au brut quand elles sont affirmées (01, 06, 11, 14, 16), listes de joueurs de la Piste 21b complètes face aux pré-matchs partout où elle est détaillée, et notes révisées chiffrées accompagnées d'une somme exacte ou d'un trou signalé.

[SubQ Savant 1.4 Free — OpenCode]
