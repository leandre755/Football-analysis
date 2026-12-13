# Verrou 3 — tour 14 — Reverse 110, lot UECL/UEL du jeudi 10/12/2026 (19 fiches)

Relecture indépendante des 19 fiches du périmètre contre leurs dossiers, les données brutes liées et les fiches pré-match en lecture seule. Aucune fiche n'a été corrigée ; je liste seulement.

## Verdict général
DÉFAUTS : 9

## Défauts bloquants
- [10_reverse_trabzonspor_vs_jablonec.md] §3.2, phrase « La variante `2 - 0` était écrite au centre de la fiche » — le prédit figé du dossier donne `Victoire de Trabzonspor (2 - 1)` avec la variante `2 - 0` conditionnée (« si le bloc tchèque ne trouve pas sa réaction habituelle d'après-repos »), et la fiche elle-même écrit en §1 « `2 - 1` (variante `2 - 0`) … Raté au centre, variante exacte » : contradiction interne et prédit réécrit après coup.

## Défauts non bloquants
- [03_reverse_getafe_vs_inter_d_escaldes.md] §3.1 point 2 et Piste `20` (« Getafe produit encore `9` tirs à partir de la `77e` ») — au brut lié, il y a `11` tirs à partir de la `77e` (77e ×3, 78e ×2, 83e, 84e, 90e ×4), pas `9` ; la conclusion « aucune baisse dans le dernier quart d'heure » n'est pas changée.
- [10_reverse_trabzonspor_vs_jablonec.md] §3.3 (« La fiche tir par tir inverse les deux noms de buteurs ») — la Piste 21b du pré-match nomme `Salah`, `Franculino`, `Saviolo` et `Onuachu`, et ne nomme jamais `Fabinho` comme finisseur : il n'y a pas deux noms à inverser, le second buteur est hors liste.
- [05_reverse_kups_kuopio_vs_cska_sofia.md] Rien à juger, Pistes `22` et `23` rangées sous « non mesurable au dossier » avec les motifs « aucune annonce de composition énoncée au pré-match » et « aucun total de corners promis énoncé au pré-match » — ces motifs relèvent de « sans effet prévu au pré-match », pas d'une donnée absente du dossier (les compositions réelles et les corners `2 - 8` sont au dossier).
- [07_reverse_riga_fc_vs_atalanta.md] Rien à juger, « Pistes `30` et `32` (localisation par couloir des tirs absente du dossier) » — la donnée absente citée ne concerne pas la Piste `30` (lanceur invisible), dont l'annonce porte sur la relance et non sur la localisation des tirs.
- [11_reverse_agf_vs_fc_twente.md] §2, onze d'AGF écrit « `5-3-2` : `Christiansen` ; `Callø`, `Rösler`, `Kahl`, `Andersen` ; `Links`, `Solbakken`, `Knudsen`, `Arnstad` ; `Bech`, `Bogere` » — la répartition en lignes est celle d'un `4-4-2` (`Links` en milieu), pas du `5-3-2` annoncé par le dossier (`Links` latéral/piston du bloc à cinq).
- [14_reverse_fc_thun_vs_kaa_gent.md] §3.1 (« Thun change ses deux attaquants à la `79e` (`Gutbub`, `Mambwa`) ») — à la `79e`, les sortants au dossier sont `Nico Maier` et `Tom Strannegård` (remplacés par `Gutbub` et `Mambwa`), pas deux attaquants.
- [18_reverse_real_sociedad_vs_torreense.md] Piste `34`, verdict « À affiner » alors que la ligne constate que le repère `V1 / V1` est reproduit aux deux périodes (« avantage basque aux deux périodes comme au repère ») : verdict en contradiction avec son propre contenu.
- [18_reverse_sint_truidense_vs_ajax_amsterdam.md] §3.4 (« Ajax n'en obtient que `2` au total (`1 - 1` par période domicile-extérieur) ») — les corners réels sont `1 - 2` au total (`0 - 1` en `1re MT` puis `1 - 1` en `2e MT`) : la paire `1 - 1` est fausse pour la première période.

## Points vérifiés sans défaut
- Les 19 tableaux §1 confrontés aux dossiers : scores à la pause et finaux, `MT / Fin`, `1re MT / 2e MT`, minutes/joueurs/camps des buts, buts attendus et buts attendus cadrés, tirs, corners, cartons et fautes identiques partout, ordre domicile-extérieur respecté.
- Les 19 entrées des résumés de lot `_resume_batch_uecl1.json` / `_resume_batch_uecl2.json` confrontées aux fiches (contrôle 10) : verdicts, scores annoncés/réels, exactitude MT/Fin et par période, notes B, étiquettes `causes` et `pistes_trompeuses` cohérents avec §1, §3.3 et §6.
- Fenêtres minutées recalculées au brut quand elles étaient citées (Rennes, Brighton, Nordsjælland, Real Sociedad, Sint-Truiden, Lincoln, Riga, Ararat), liens vers les fiches pré-match tous résolus, aucune cote, signature modèle/harnais présente, et comptabilité §6 couverte pour toutes les pistes déclarées des 19 dossiers.
