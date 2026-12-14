# Verrou 3 — tour 29 — reverse-analyses du 10/12/2026 (Ligue Europa, 16 fiches)

Relecture indépendante des 16 fiches du périmètre contre leurs dossiers, données brutes liées et fiches pré-match. Aucun rapport de tour antérieur n'a été lu.

## Verdict général
DÉFAUTS : 8 (1 bloquant, 7 non bloquants)

## Défauts bloquants

- **[08_reverse_omonia_nicosia_vs_celtic.md] §6, Ligne 4, verdict « Juste »** — le verdict déclare vérifiée une annonce que le match démentit : le pré-match écrivait « Sur le profil “équipe du jour”, Omonia ne perd jamais contre un adversaire hors top 8, Celtic si » ; Omonia (`26e`) a perdu `2 - 3` contre Celtic (`25e`), hors top 8. La cellule reformule le critère en « Celtic mieux classé » pour conclure « Juste », au lieu de constater que l'annonce littérale ne s'est pas vue. Preuve : fiche pré-match 08, Ligne 4 ; dossier réel `2 - 3` (score final), Celtic rang `25e`, Omonia `26e`.

## Défauts non bloquants

- **[02_reverse_anderlecht_vs_tsg_hoffenheim.md] §6, Rien à juger, Piste 20** — motif « charge listée sans zone rouge annoncée » alors que la Piste 20 du pré-match annonce un effet : « le repos belge est un vrai atout ici ». La fiche juge d'ailleurs ce repos en §2/§3 (« dix jours de repos belge présentés comme un atout », « le repos belge ne produit aucun rythme en première mi-temps ») avant de le classer sans effet. Preuve : fiche pré-match 02, Piste 20.

- **[14_reverse_lech_poznan_vs_ferencvaros.md] §6, Rien à juger, renvoi de fin** — « comme le volet Ferencváros menant de la Piste 19 en fiche 12 traité en Rien à juger » : la fiche 12 de la campagne est Leverkusen – Beşiktaş, qui ne contient aucun volet Ferencváros ; le renvoi pointe un volet inexistant (probable coquille pour « fiche 14 »). Preuve : 12_reverse_bayer_leverkusen_vs_besiktas.md (aucune mention de Ferencváros).

- **[16_reverse_lyon_vs_union_st_gilloise.md] §1, ligne `MT / Fin`** — le tableau marque « `null` / Sans prédiction » alors que le pré-match annonçait `MT / Fin` `V1 / X` (TL;DR : « MT / Fin : V1 / X ; 1re MT / 2e MT séparées : V1 / V2 ») ; le verdict manquant serait « Raté » (réel `X / X`). Le dossier et le JSON portent `null` : contradiction amont entre dossier et fiche pré-match à trancher, mais l'élément prédit n'est pas jugé dans la fiche.

- **[17_reverse_rb_salzburg_vs_sparta_prague.md] §1, ligne `MT / Fin`** — même cas : « `null` / Sans prédiction » alors que le pré-match annonçait `MT / Fin` `X / V1` (TL;DR) ; verdict manquant « Raté » (réel `V1 / V1`). Preuve : fiche pré-match 17, TL;DR ; dossier « `MT / Fin` réel : `V1 / V1` ».

- **[02_reverse_anderlecht_vs_tsg_hoffenheim.md] §4** — aucune note révisée chiffrée ni trou signalé : la fiche conclut qu'« une note honnête aurait distingué la probabilité de l'événement étroit… et aurait baissé la confiance sur le score » sans valeur révisée de la Note B ni mention d'une composante manquante. Convention du jour : note révisée chiffrée avec somme exacte, ou trou signalé.

- **[08_reverse_omonia_nicosia_vs_celtic.md] §4** — « la probabilité de l'événement était manifestement supérieure à `6,5` » : révision non chiffrée, aucun trou signalé.

- **[09_reverse_sk_brann_vs_braga.md] §4** — « rétrospectivement, prudente » : révision non chiffrée, aucun trou signalé.

## Points vérifiés sans défaut

- 16 scores (pause, final, `MT / Fin`, `1re / 2e MT`), buts (minute, joueur, camp, origine au brut), corners, cartons, fautes et ballons dans la surface relus contre les 16 dossiers et les JSON bruts : `0` écart trouvé ; les 16 tableaux de §1 sont exacts.
- Statuts de feuille (titulaire, sorti à la X, entrant à la X pour Y, banc sans entrer, absent des deux listes) et listes nominatives de la Piste 21b vérifiés joueur par joueur contre les 16 fiches pré-match : listes complètes des deux camps, minutes de remplacement exactes, gardiens jugés sur buts attendus cadrés concédés et arrêts (`Keeper saves` brut recoupé pour les 15 fiches qui citent des arrêts).
- Fenêtres découpées au brut (après la `64e` en 14, après la `62e` en 16, après les `7e`/`17e`/`40e`/`46e` en 11) vérifiées sur la carte des tirs : sommes exactes (`0,362`, `0,203`, `1,380`) ; les périodes non isolables sont écrites avec la formulation imposée (totaux de mi-temps entières).
- Cohérence fiche ↔ résumé JSON du lot (verdicts, scores annoncés/réels, causes, pistes trompeuses, Note B) sur les 16 matchs : conforme, `0` divergence.
