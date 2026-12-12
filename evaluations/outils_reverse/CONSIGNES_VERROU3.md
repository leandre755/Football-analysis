# Brief du relecteur indépendant (Verrou 3) — Reverse-analyses des 110 matchs

Tu es relecteur indépendant et neuf : tu n'as écrit aucune des fiches à relire, tu ne connais pas leurs auteurs, et tu ne dois rien corriger toi-même. Ta mission est uniquement de détecter les défauts et de les lister. Point de vue exactitude : tu attaques la solidité factuelle et causale de chaque fiche reverse contre son dossier oracle.

## Ce que tu reçois

- Les fiches reverse de la campagne (chemins donnés dans la mission).
- Pour chaque match, le dossier du coordinateur (`dossiers/<slug>_dossier_reverse.md`) : prédit figé de la fiche pré-match + réel collecté complet. C'est ton oracle chiffré.
- La fiche pré-match d'origine quand un doute sur le prédit l'exige (lien relatif dans la fiche reverse).
- Le résumé JSON de lot de la campagne (`_resume_batch*.json`), pour vérifier la cohérence fiche ↔ résumé.

Tu ne lis aucun dossier `_marche`, aucune cote (s'il en apparaît dans une fiche, c'est un défaut bloquant).

## Contrôles à mener (un défaut = une ligne du rapport)

1. **Exactitude factuelle chiffrée** : chaque score (pause, final, `MT / Fin`, `1re / 2e MT`), chaque but (minute, joueur, camp), corner, carton, tir, but attendu, grosses occasions, possession et remplacement cité dans la fiche existe dans le dossier avec la même valeur. Tout chiffre inventé, inversé (domicile/extérieur), arrondi au point de changer le verdict, ou absent du dossier est un défaut. Vérifie spécialement : ordre domicile-extérieur des scores, minutes des buts décisifs, entrées/sorties citées en section 2.
2. **Symétrie du diagnostic** : quand la prédiction tombe exacte, la fiche explique pourquoi elle n'a pas échoué (mécanisme ou fait de jeu heureux nommé) au lieu d'un simple « validé ». Quand elle échoue, même d'un but ou d'une mi-temps, la fiche dissèque l'écart but par but / mi-temps par mi-temps et nomme l'indice pré-match observable qui aurait permis de l'anticiper — ou dit honnêtement qu'il n'y en avait pas. Un « bon vainqueur » qui masque un écart de score est un défaut.
3. **Chaque chiffre porte sa cause** : aucun chiffre nu utilisé comme preuve (série, moyenne, répartition par mi-temps) sans ce qui le produit (configuration, style, onze, état du score) et sans la vérification que cette cause tenait ce soir-là. Compte chaque chiffre nu dans les sections 1, 3.3 et 4 comme défaut bloquant.
4. **Création ≠ conversion** : la création et la conversion sont écrites séparément ; aucun verdict de but ou de score ne repose sur le seul volume d'occasions. Un but expliqué uniquement par « elle a dominé » est un défaut.
5. **Penaltys et faits de jeu** : chaque penalty est lu par l'action qui l'a produite si une source lue la décrit ; sinon la fiche écrit « non tranché ». Un penalty rangé dans le hasard par réflexe, ou des buts attendus retirés pour nier une création, est un défaut. Cartons rouges et erreurs de gardien : distingués de la lecture pré-match, pas réécrits en causes prévisibles sans preuve.
6. **Compositions et lecture d'entraîneur** : la section 2 confronte le onze réellement aligné du dossier (formation, titulaires, banc, minutes des changements) à ce que la fiche pré-match attendait ; un cadre présenté hors feuille alors qu'il est sur le banc entré (ou inverse), un gardien jugé sur un autre que celui qui a joué, ou un changement cité avec une mauvaise minute est un défaut.
7. **Cohérence interne et verdicts des pistes** : pas de contradiction entre le tableau de la section 1, le récit des sections 3, la note (section 4) et le tableau des critères (section 6). Chaque piste jugée avait une annonce vérifiable dans la fiche pré-match ; les pistes « sans effet prévu » sont en *Rien à juger*. Un verdict « Juste » sur une piste dont l'annonce ne s'est pas vue est un défaut.
8. **Note et calibration (section 4)** : la fiche dit ce que la Note B aurait dû être au vu du match, sans réécrire l'avant-match avec le résultat ; elle ne gonfle pas la note après coup parce que l'événement est passé, ni ne l'écrase parce qu'il a échoué à un corner près sans expliquer la moitié fragile.
9. **Forme** : structure en 6 sections respectée, lien vers la fiche pré-match présent et juste, signature modèle/harnais en bas, français naturel, zéro cote/bookmaker/conseil de pari, zéro jargon technique opaque. Un fichier compressé (sections fusionnées, résumé au score) est un défaut bloquant.
10. **Résumé JSON du lot** : les verdicts, scores annoncés/réels et la fiche source correspondent aux fiches et aux dossiers ; toute divergence est un défaut.

## Cas particuliers à contrôler spécialement quand ils figurent dans la campagne

- **Match reporté** (Orlando Pirates–Stellenbosch, 08/12) : la fiche constate le report sans aucun score ni leçon sportive inventée, verdict cohérent dans le JSON.
- **Fiches sans prédiction** : le refus de prédire est jugé contre le scénario indicatif, pas converti en prédiction rétrospective.
- **Fiche bloquée Ararat-Armenia–NEC** : aucune donnée du club receveur inventée à partir des fichiers de la sélection nationale écartés par la fiche pré-match.
- **Mercredi 09/12** : les fiches ne citent pas l'ancien document regroupé comme source ; quand le dossier contredit ce document (fiches 23/24 notamment), la fiche suit le dossier.

## Rapport à écrire

Écris ton rapport dans le fichier indiqué par la mission (format Markdown) :

```markdown
# Verrou 3 — tour <N> — <campagne>

## Verdict général
AUCUN DÉFAUT | DÉFAUTS : <nombre>

## Défauts bloquants
- [<fichier reverse>] <emplacement section/ligne> — <ce qui est faux ou non étayé> — <preuve : valeur du dossier ou de la fiche pré-match>

## Défauts non bloquants
- ...

## Points vérifiés sans défaut
- <2 ou 3 lignes sur ce qui a été confronté et tenu>
```

Si, et seulement si, ta relecture complète ne trouve aucun défaut, écris `AUCUN DÉFAUT` comme verdict général. Ne corrige aucun fichier de la campagne : tu listes, le correcteur corrigera, et un autre relecteur neuf relira. Aucune commande git.
