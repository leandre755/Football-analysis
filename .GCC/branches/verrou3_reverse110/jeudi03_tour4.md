# Verrou 3 — tour 4 — jeudi 03/12/2026

## Verdict général
DÉFAUTS : 5

## Défauts bloquants
- [01_reverse_tottenham_hotspur_vs_fulham.md] §3.3, ligne 48 — le moteur du « verrou » Fulham est présenté comme un bloc bas sans son détonateur droit qui « laissait déjà passer `0,85` but attendu final chez le visiteur » : le chiffre est inversé et les deux mécanismes sont confondus — preuve : le dossier donne les buts attendus domicile-extérieur à `0,49 - 0,85`, donc `0,85` est la création de Fulham et `0,49` celle concédée par son bloc, pendant que la §5 de la même fiche distingue le verrou frais (Piste 29) du débouché droit coupé par la perte de `Bobb` (Piste 30) et constate `0` grosse occasion concédée par Fulham.
- [01_reverse_tottenham_hotspur_vs_fulham.md] §5, ligne 64, et §6 Piste 11, ligne 78, contre §6 Piste 21b, ligne 77 — la fiche affirme d’un côté que le but de `Muniz` est « celle du but » parmi les `2` grosses occasions visiteuses avant la pause et qu’il « convertit sa grosse occasion », et de l’autre que « l'attribution de ce but à sa "seule grosse occasion" n'est pas établie par l'oracle » ; le résumé JSON reprend la première version — preuve : le dossier compte en `1re` MT extérieur `2` grosses occasions dont `1` manquée sans nommer les tireurs (`_resume_batch1.json`, ligne 26 : « sur l'une des 2 grosses occasions visiteuses de 1re MT »).

## Défauts non bloquants
- [02_reverse_al_shabab_vs_al_ettifaq.md] §6 Ligne 6, ligne 74 — « Effectifs au complet des deux côtés comme annoncé » supprime le « presque » de l’annonce — preuve : la fiche pré-match, Ligne 6, annonce des « Effectifs presque au complet des deux côtés » avec « Un seul absent mineur par camp (`Hurbush`… `Rayane Messi`) », absents des feuilles du dossier, et la §2 de la reverse, ligne 28, écrit elle-même « effectif presque au complet ».
- [03_reverse_al_taawoun_vs_abha.md] §2 Lecture, ligne 30 — les « trois buteurs du soir » dont `N'Koudou` sont dits sortir du « régime collectif » juste défini comme le régime muet de l’équipe receveuse (`83 %` de réceptions sans but), ce qui rattache le buteur visiteur au régime d'Al-Taawoun — preuve : la fiche pré-match réserve les `83 %` à Al-Taawoun à domicile (`1` but en `6` réceptions) et donne à Abha un régime distinct (`4` buts en `6` déplacements, `0 : 6` en `1re` MT dehors), correctement séparé ensuite en §3.3.
- [04_reverse_al_hilal_vs_al_diriyah.md] §6 Piste 29, ligne 78 — « ni visitée dans le volume annoncé » est une formulation opaque qui ne dit pas intelligiblement le volume visiteur annoncé alors que les chiffres de la ligne sont exacts — preuve : le dossier donne bien `2` tirs et `0,10` but attendu extérieur en `1re` MT, mais aucune lecture naturelle de « visitée » ne porte ce volume.

## Points vérifiés sans défaut
- Les tableaux de §1, les buts et minutes, les corners/cartons/statistiques par mi-temps et les remplacements cités des 4 fiches concordent avec les dossiers, domicile-extérieur compris.
- La symétrie est traitée dans les 4 fiches : écart de pause et de score disséqué à Tottenham, surrégime visiteur et conversion locale tardive à Al Shabab, refus jugé contre le scénario indicatif à Al-Taawoun–Abha, variante `3 - 0`, marge gardien et conversions de seconde période à Al Hilal.
- Aucun penalty ni carton rouge ne figure dans les dossiers des 4 matchs et aucune fiche n’en invente ; les scores, verdicts d’événement, notes et couples `MT / Fin` du résumé JSON concordent avec les fiches et les dossiers.
