# Verrou 3 — tour 8 — Reverse-analyses Ligue Europa du jeudi 10/12/2026 (16 fiches)

## Verdict général
DÉFAUTS : 4 (0 bloquant, 4 non bloquants)

## Défauts bloquants
- Aucun.

## Défauts non bloquants

- [01_reverse_az_alkmaar_vs_sk_sturm_graz.md] §6 tableau, ligne « Ligne 2 » : le verdict « Juste » est justifié par « AZ renverse tard comme annoncé », alors qu'AZ n'a jamais été menée ni renversé quoi que ce soit — le score est resté 0-0 jusqu'au but de Kovács à la 82e, et le §3.3 de la même fiche l'écrit lui-même (« AZ reste à 0 - 0 jusqu'à son but de la 82e, jamais menée »). Preuve dossier : pause 0-0, final 1-0, but unique 82'. Le verdict de forme (AZ gagne, Sturm perd) reste juste ; c'est la description du mécanisme qui est fausse.

- [06_reverse_marseille_vs_celta_vigo.md] §1 (« Penalty manqué : 29' Borja Iglesias ... tir arrêté ») et §3.1 : le penalty manqué à la 29e par Iglesias (Celta) est bien dans le JSON brut (`MissedPenalty`, 29, Borja Iglesias, `home: false`), mais ni le dossier ni le JSON ne décrivent le tir ; « tir arrêté » (arrêt du gardien) n'est étayé par aucune source lue et devrait rester « non tranché ».

- [14_reverse_lech_poznan_vs_ferencvaros.md] §2, phrase « Lech marque ses deux buts sans un seul tir cadré de jeu ouvert avant le `1 - 0` du `5e` (but contre son camp) » : contradictoire en chronologie (le `1 - 0` est à la 5e) et non étayée sur l'origine du seul tir cadré polonais. Preuve dossier : buts 5' csc Zohoré et 56' csc Raemaekers, 1 tir cadré pour Lech au total (0 en 1re MT), sans indication qu'il soit ou non de jeu ouvert.

- [15_reverse_levski_sofia_vs_lillestrom.md] §1 et §3.1 (« 60' Ruben Gabrielsen ... tir arrêté ») : le `MissedPenalty` de la 60e par Gabrielsen (Lillestrøm) est bien dans le JSON brut, mais là encore le tir n'est pas décrit par l'oracle ; « tir arrêté » est une précision absente du dossier et du brut, à laisser non tranchée.

## Points vérifiés sans défaut
- Les 16 tableaux 1 (scores pause/final, `MT / Fin`, `1re / 2e MT`) et toutes les statistiques citées (xG, xGOT, tirs, cadrés, grosses occasions, corners, cartons, fautes, possession, touches dans la surface) ont été confrontés un à un aux dossiers : aucun écart.
- Les 16 listes de buts (minutes, joueurs, camps, csc, penaltys, origines corner/coup de pied arrêté) et les compositions/remplacements cités en section 2 correspondent aux dossiers et au JSON brut ; les penaltys manqués de 06 et 15 sont nommés, et les buts sur coup de pied arrêté sont traités avec leur origine puis « non tranchée » quand l'action n'est pas décrite.
- Les verdicts, scores annoncés/réels, Notes B, causes et pistes trompeuses des 16 entrées des `_resume_batch_uel1.json` / `_resume_batch_uel2.json` correspondent aux fiches ; les 16 fiches respectent la structure en 6 sections, le lien pré-match existe et pointe la bonne fiche, et la signature modèle/harnais est présente en bas.
