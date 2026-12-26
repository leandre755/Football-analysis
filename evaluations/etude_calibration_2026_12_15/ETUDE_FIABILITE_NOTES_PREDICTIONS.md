# Rendre les notes et les prédictions plus fiables

Étude du 15/12/2026 sur le dépôt Football-analysis. **Décision du mainteneur le 15/12/2026 : toutes les propositions sont intégrées**, plus la règle P11 demandée le même soir. Les règles écrites sont dans `methode/02` à `07` ; le carnet de calibration est dans `evaluations/outils_reverse/`.

## 1. Ce que disent les résultats

### D'où viennent les chiffres

J'ai relu toutes les reverse-analyses notées avec la règle actuelle de la Note B (celle du 04/12 : on part de la fréquence habituelle, puis on monte ou on baisse pour des causes nommées). Ça fait **219 prédictions** du 04/12 au 10/12, dans 9 campagnes : vendredi 04/12, samedi 05/12, dimanche 06/12, lundi 07/12, mardi 08/12 (championnats et Ligue des champions), mercredi 09/12, jeudi 10/12 (championnats, Ligue Europa et Ligue Conférence). **215** ont un verdict net (réussite ou échec) ; 3 n'avaient pas de prédiction, 1 était partielle.

Les matchs du 15/12 et du 16/12 n'ont pas encore de reverse : ils serviront de premier test aux propositions.

### La note est juste en moyenne, mais elle ne trie pas les matchs

En moyenne, la Note B annonce **71 %** de réussite et on réussit **70 %** du temps. Le niveau général est donc bon. Le problème est ailleurs : une note haute ne réussit pas plus souvent qu'une note basse.

| Note B | Prédictions | Annoncé | Réel | Fréquence habituelle des événements choisis |
|---|---:|---:|---:|---:|
| 6,0 à 6,4 | 15 | 60 % | **80 %** | 56 % |
| 6,5 à 6,9 | 54 | 65 % | **72 %** | 57 % |
| 7,0 à 7,4 | 76 | 71 % | **70 %** | 65 % |
| 7,5 à 7,9 | 49 | 76 % | **65 %** | 67 % |
| 8,0 et plus | 21 | 81 % | **67 %** | 71 % |

Les notes de 7,5 et plus réussissent **66 %** (46 sur 70) ; celles sous 7,5 réussissent **72 %** (104 sur 145). L'ordre est même légèrement inversé. Ce n'est pas nouveau : la méthode l'avait déjà vu le 04/12 (ancienne règle : 62 % au palier 8 et plus pour 82 % annoncés) et le 06/12 (Cause n°17), en se donnant rendez-vous au 3e cas avant de toucher au calcul. Avec 215 prédictions sous la nouvelle règle, on y est.

Deux mesures pour le dire autrement :

- **Score de Brier** (l'écart moyen au carré entre la chance annoncée et ce qui arrive, plus il est bas mieux c'est) : 0,221 pour notre note, contre 0,214 si on avait annoncé « 70 % » à chaque match sans réfléchir.
- **Pouvoir de tri** (la probabilité qu'une prédiction réussie ait eu une note plus haute qu'une prédiction ratée ; 0,50 veut dire « pile ou face ») : **0,45**.

Concrètement, sur ces 215 prédictions, la note n'aurait pas aidé à choisir les paris d'un coupon.

### Ce qui trie vraiment : le type d'événement et la lisibilité du match

Le type d'événement choisi pèse bien plus que la note :

| Type de prédiction | Nombre | Annoncé | Réel | Fréquence habituelle |
|---|---:|---:|---:|---:|
| Ne perd pas / pas mené à la pause | 36 | 71 % | **89 %** | 63 % |
| Plafond de buts (au plus 2 ou 3 buts, équipe à 1 but max) | 26 | 68 % | **81 %** | 58 % |
| Au moins 2 ou 3 buts | 31 | 71 % | **74 %** | 67 % |
| Une équipe marque | 50 | 74 % | **64 %** | 74 % |
| Les deux équipes marquent | 23 | 66 % | **57 %** | 56 % |
| Événement de mi-temps (but avant ou après la pause, 0 - 0 à la pause) | 27 | 71 % | **48 %** | 56 % |
| Corners | 9 | 73 % | 78 % | non mesurée |
| Victoire sèche | 7 | 65 % | 57 % | 40 % |

Trois lectures :

1. **On sous-estime les prédictions de protection et de plafond.** Quand on dit qu'une équipe ne perdra pas, ou que le match restera sous un plafond de buts, on a raison presque 9 fois sur 10 et 8 fois sur 10, pour environ 7 annoncés.
2. **« Une équipe marque » est notre type le plus utilisé et il fait moins bien que la fréquence habituelle** (64 % contre 74 %). Ce n'est pas que l'événement soit dur : c'est qu'on le choisit dans des matchs où l'équipe crée mais ne convertit pas (voir la partie 2). Les fiches du 15/12 en contiennent encore beaucoup, notées entre 7,6 et 8,2.
3. **Les paris de mi-temps ratent plus d'une fois sur deux** (48 % pour 71 % annoncés). Un seul but décalé de cinq minutes autour de la pause suffit à les faire tomber.

La **Note A** (lisibilité du score et de l'issue), elle, trie bien. Sur les 93 prédictions où elle est enregistrée, quand la Note A vaut **5 ou plus**, la prédiction ciblée passe **84 %** du temps (41 sur 49) ; **sous 5**, elle passe **61 %** (27 sur 44). Son pouvoir de tri est de 0,66, contre 0,44 pour la Note B sur les mêmes matchs. Un écart de cette taille arrive par hasard environ 1 fois sur 80.

Le mécanisme est simple et colle à ta définition de la note (« la facilité de réalisation et la fluidité du scénario actuel ») : dans un match illisible, il y a plus de chemins par lesquels n'importe quelle prédiction peut tomber, même une prédiction ciblée qui paraît solide. Aujourd'hui la Note B ignore cette fluidité, alors que la Note A la mesure.

Pour donner un ordre de grandeur : une note qui part du taux de réussite de chaque type d'événement et ajuste selon la Note A (rejouée match par match, sans utiliser le match jugé) range les prédictions bien mieux. Son tiers le mieux noté réussit **84 %**, son tiers le moins bien noté **55 %**. Avec la Note B actuelle, c'est 71 % contre 77 %.

### Les scores exacts font moins bien qu'un réflexe

Sur les 172 matchs où les scores annoncés et réels sont tous enregistrés :

| Repère | Notre fiche | Réflexe sans analyse |
|---|---:|---:|
| Score exact à la pause | 23 % | 34 % en disant toujours 0 - 0 |
| Issue à la pause (1 / N / 2) | 40 % | 46 % en disant toujours nul |
| Score final exact | 8 % | 12 % en disant toujours 1 - 1 |
| Issue finale (1 / N / 2) | 48 % | 42 % en disant toujours domicile |
| MT / Fin | 22 % | 21 % en disant toujours X / X |

On sous-estime aussi les buts : **2,33 buts annoncés par match pour 2,98 réels**, et **0,76 avant la pause pour 1,22 réels**. Le score 2 - 1 sert de refuge : il représente 31 % des scores finaux annoncés.

Ce n'est pas une surprise : un score exact reste rare même pour les meilleurs modèles. Mais aujourd'hui, ces scores donnent une fausse impression de précision, et ils tirent le scénario vers des matchs trop fermés.

## 2. D'où viennent les erreurs

J'ai relu la leçon écrite pour chacune des 27 prédictions ratées parmi les 110 reverses les plus détaillées (matchs du 01/12 au 10/12), avec les causes de l'index (`07`). Cinq familles reviennent :

1. **Création prise pour conversion (environ 9 échecs sur 27).** L'équipe crée, mais ne marque pas : QPR (1,74 but attendu, 3 grosses occasions manquées), West Ham (12 tirs, 0,30 but attendu cadré), Pisa, Bodø/Glimt, Bristol City, Ipswich, Mjällby, Boca, Twente. C'est la Cause n°3, et c'est ce qui coule le type « une équipe marque ». La règle « création et conversion en deux phrases » existe depuis le 07/12, mais elle ne change pas l'événement choisi ni la note.
2. **Série prolongée sans ses porteurs (environ 7 échecs).** La série venait d'un joueur ou d'un entraîneur qui n'est plus là : Hajduk sans Livaja ni Pukštas, Stoke face à un Lincoln qui vient de changer d'entraîneur, Twente sans son finisseur, Sampdoria avec le retour de Delli Carri, Ceramica qui dépend d'un seul finisseur. C'est la Cause n°19 (une habitude prise pour un mécanisme), la plus citée dans les échecs (23 fois sur 27).
3. **Série construite contre plus faible (environ 4 échecs).** Betis – Como : les deux séries venaient d'adversaires classés entre 27e et 36e, et le premier match d'égal à égal a fini 0 - 0.
4. **La fiche savait, mais n'a rien changé (environ 5 échecs).** Le risque est écrit dans la fiche, puis la prédiction et la note restent telles quelles : Stuttgart « ne perd pas » à 7,5 avec une défense décrite comme démontée, Granada dont la fiche disait que l'absence du créateur ferait tomber l'événement, Boca décrit comme stérile mais au cœur d'un « les deux marquent ». Le 04/12 montrait déjà la même chose : 4 conditions d'avant-match se sont réalisées, la note n'a pas bougé, et 3 de ces 4 prédictions ont raté.
5. **Paris de timing trop fins (environ 3 échecs).** Salzburg « marque en 2e mi-temps » tombe sur un seul but avant la pause ; Leicester – Sheffield « but avant la pause » tombe sur l'absence du joueur qui portait les entames rapides.

Les pistes le plus souvent jugées trompeuses dans les échecs sont la Piste 29 (régimes de 1re mi-temps, 19 fois), la Piste 13 (mécanismes par mi-temps, 17 fois) et la Piste 21b (finition tir par tir, 10 fois). Ça confirme que la lecture par mi-temps est aujourd'hui notre point le plus faible.

Une dernière observation : chaque fiche applique en moyenne **24 pistes**. Les fiches avec 22 pistes ou plus réussissent 71 %, celles avec 15 à 21 pistes 77 %. L'écart est trop petit pour conclure. Il va quand même dans le sens d'un risque connu : plus on empile de signaux qui « convergent », plus le récit paraît sûr, sans que la chance monte.

## 3. Propositions

Chaque proposition dit ce qui la justifie et comment on saura si elle marche. Aucune n'ajoute de formule opaque : ce sont des garde-fous et des repères écrits, qui laissent le jugement causal au centre.

### P1. Faire entrer la fluidité du match dans la Note B

**Constat** : la Note A trie (84 % contre 61 %), la Note B ne trie pas.
**Proposition** : ajouter une 5e ligne sous la Note B, « Fluidité du scénario », qui reprend la Note A. Tant que la Note A est sous 5, la prédiction ciblée reste en observation et n'entre pas en coupon, quelle que soit la Note B. Ce n'est pas une baisse automatique : c'est ta définition même de la note (« la fluidité du scénario actuel »), appliquée avec la mesure qui la capte déjà.
**Test** : sur les 100 prochaines prédictions, celles avec Note A à 5 ou plus doivent réussir au moins 10 points de plus que les autres.

### P2. Un point de départ par type d'événement, tiré de notre propre bilan

**Constat** : selon le type, la réussite réelle va de 48 % à 89 %, alors que la note annonce partout autour de 70 %.
**Proposition** : tenir un carnet de bord par type (« ne perd pas », « plafond de buts », « une équipe marque », « mi-temps », etc.), mis à jour après chaque campagne par le script d'agrégat. La ligne « Point de départ » de la Note B cite deux chiffres : la fréquence habituelle de l'événement, et notre taux de réussite passé sur ce type. Les causes du jour partent de là.
**Test** : l'écart entre l'annoncé et le réel par type doit passer sous 8 points après deux campagnes.

### P3. Un verrou de conversion pour « une équipe marque » et « les deux marquent »

**Constat** : 64 % et 57 % de réussite, et la première cause d'échec est une équipe qui crée sans convertir.
**Proposition** : avant de retenir ces événements, trois cases obligatoires, chacune avec sa cause : (1) le finisseur qui porte la conversion est titulaire au coup d'envoi (pas « probable ») ; (2) sa finition récente, tir par tir, n'est pas en panne ; (3) le gardien adverse n'est pas en net surrégime. Si une case manque, on change d'événement (souvent un plafond ou un « ne perd pas ») au lieu de garder la prédiction avec une note plus basse.
**Test** : ce type doit remonter au moins au niveau de sa fréquence habituelle (environ 75 %).

### P4. Une règle « la fiche savait »

**Constat** : environ 5 échecs sur 27 avaient leur risque écrit noir sur blanc dans la fiche.
**Proposition** : avant la signature, une relecture qui liste chaque risque écrit dans « Points de fragilité » et dans les pistes. Pour chacun, la fiche répond en une phrase : soit ce risque est présent dans le match analysé et la prédiction change, soit il ne l'est pas et la fiche dit pourquoi. Le relecteur indépendant (Verrou 3) compte un risque laissé sans réponse comme un défaut bloquant.
**Test** : en reverse, plus aucun échec dont la cause était écrite dans la fiche sans réponse.

### P5. Des conditions d'avant-match vérifiées pour de vrai

**Constat** : le 04/12, 4 conditions se sont réalisées sans que la fiche bouge, et 3 de ces 4 prédictions ont raté. Hajduk, Granada et Ceramica ont raté pour la même raison.
**Proposition** : chaque fiche finit par un petit tableau « Conditions à vérifier », une ligne par condition : le fait à vérifier, où le vérifier, et ce qui change s'il arrive. Au contrôle d'avant-match, on remplit chaque ligne (oui / non / inconnu). Une ligne « oui » oblige à réécrire le match, comme ta règle le dit déjà. Une ligne « inconnu » sur une compétition sans composition avant le coup d'envoi garde le match hors coupon.
**Test** : le taux de conditions vérifiées doit atteindre 100 %, et les prédictions dont une condition s'est réalisée doivent avoir été réécrites.

### P6. Mettre les paris de mi-temps en observation

**Constat** : 48 % de réussite pour 71 % annoncés ; les Pistes 29 et 13 sont les plus trompeuses.
**Proposition** : les événements liés à un moment du match (but avant ou après la pause, 0 - 0 à la pause, MT / Fin) restent dans les fiches pour apprendre, mais sortent des coupons jusqu'à ce qu'ils atteignent leur note annoncée sur 30 cas.
**Test** : suivi séparé de ce type dans le carnet de bord.

### P7. Remplacer le score exact unique par des fourchettes et des probabilités

**Constat** : nos scores exacts font moins bien qu'un réflexe, et on sous-estime les buts de 0,65 par match (0,46 avant la pause).
**Proposition** : dans le TL;DR, à la place d'un seul score : (1) une fourchette de buts pour chaque équipe et pour le match (« Lens 1 à 3, Bodø 0 à 1, total 2 à 4 ») ; (2) les 3 scores les plus probables avec leur chance, pris dans la boussole puis corrigés par les causes du jour ; (3) à la pause, l'issue avec sa chance plutôt qu'un score. On garde un score central pour les verrous 1 et 2, mais il n'est plus la prédiction. Au bilan de chaque campagne, on compare aussi le total de buts annoncé au total réel, pour corriger le biais vers les matchs fermés.
**Test** : la fourchette de total doit contenir le vrai total au moins 70 % du temps (aujourd'hui, notre total à un but près ne tombe juste que 53 % du temps), et l'écart annoncé contre réel sur les buts doit passer sous 0,2 par match.

### P8. Des sorties plus détaillées, seulement là où on a de quoi les soutenir

- **Corners** : 9 prédictions, 78 % de réussite. C'est encourageant mais trop peu. Je propose de mesurer d'abord une fréquence habituelle des corners par ligue, avec l'outil de distribution des corners déjà dans le dépôt, puis de garder les corners en prédiction principale seulement quand une asymétrie de couloir est écrite (Ligne 7, Piste 32).
- **Cartons et fautes** : aucune mesure de réussite aujourd'hui. D'abord bâtir une fréquence habituelle par arbitre et par ligue dans `acteurs/arbitres/`, et rester en observation tant qu'on n'a pas 20 cas.
- **Buteurs** : pas de base dans la méthode pour l'instant. Je ne le propose pas en prédiction. Au mieux, un repère d'observation (« joueur impliqué dans un but ») pour un tireur de penalty titulaire, afin d'apprendre.
- **Mi-temps et scores** : sous forme de fourchettes et de probabilités (P7), pas de scores fixes.

### P9. Des fréquences habituelles par ligue quand on a les données

**Constat** : le tableau des fréquences mélange 1 789 matchs de toutes les ligues, alors que certaines ligues marquent nettement moins. Dans notre échantillon, les 8 matchs du championnat égyptien ont donné 1,5 but par match, contre près de 3 en moyenne sur tous les matchs relus. Deux « une équipe marque » ratés (Ceramica, Modern Sport) viennent de ce championnat, et les analyses du 15/12 en contiennent encore.
**Proposition** : utiliser l'option `--league` de l'outil des fréquences habituelles dès que la ligue compte au moins 150 matchs en cache, et écrire laquelle des deux fréquences a servi.
**Test** : comparer les deux fréquences sur les prochaines campagnes et garder celle qui colle le mieux.

### P10. Un bilan de calibration fixe à chaque campagne

**Proposition** : ajouter au script d'agrégat une section qui calcule toujours les mêmes repères : le tableau par palier (annoncé, réel, fréquence habituelle), le score de Brier de la note comparé à « toujours la moyenne », le pouvoir de tri, la réussite par type, et les scores comparés aux réflexes (0 - 0 à la pause, 1 - 1 à la fin). Les chiffres s'additionnent dans un seul fichier de suivi. Comme ça, la règle de recalibrage « au 3e cas » se lit dans un tableau au lieu d'être recomptée à la main.

### P11. Cohérence fiche → score (ajoutée le 15/12 à ta demande)

**Constat** : quand on avait le bon vainqueur (62 matchs du 04 au 10/12), on annonçait 1,18 but d'écart pour 2,11 réels, et 16 fois l'écart réel dépassait l'annoncé de 2 buts ou plus. Sur 172 matchs, 40 totaux réels s'écartaient de 3 buts ou plus du nôtre, dont 32 vers le haut. Cas d'école : Al Hazem 1 - 6 Al Qadsiah. La fiche avait relevé les 0 - 5 et 0 - 6 d'Al Qadsiah contre le bas du tableau, écrit qu'Al Hazem (14e) était plus faible que les adversaires de référence choisis, et noté qu'Al Qadsiah continuait de marquer quand il menait. Elle a pourtant écarté ces deux résultats comme « hors norme » et annoncé 0 - 2.
**Proposition** : (a) un résultat large n'est écarté que s'il a été obtenu contre un adversaire d'un autre profil ; contre le même profil, avec les mêmes porteurs, c'est un match de référence qui fixe le plafond de buts ; (b) avant d'écrire le score, la fiche liste chaque fait déjà écrit qui touche au nombre de buts et dit comment le score le porte, ou pourquoi il ne s'applique pas ; (c) un score plus serré que tout ce que la fiche décrit est un défaut bloquant en relecture.
**Test** : la reverse note, pour chaque score réel hors de notre fourchette et pour chaque échec, si la fiche contenait déjà le fait qui l'annonçait. Objectif : zéro.

## 4. Comment on valide

- **Premier test** : les 19 matchs déjà analysés du 15/12 et du 16/12, dès que leurs reverses sont faites. On les notera rétroactivement avec P1, P2 et P3, sans toucher aux fiches figées, pour voir si le tri aurait été meilleur.
- **Vrai test** : les 100 prochaines prédictions analysées avec les nouvelles règles, à peu près une à deux semaines de matchs. On garde une proposition si elle tient son critère de test. Sinon on la corrige ou on la retire, avec ton accord comme pour une piste.
- **Ce qu'on surveille en premier** : que les notes de 7,5 et plus réussissent enfin plus souvent que celles de 6,5 à 7,0, et que le score de Brier de la note passe sous celui de « toujours la moyenne ».

## 5. Ce qui a changé dans le dépôt

- `methode/03_synthese_et_rendu.md` : 5e ligne de la Note B (P1), point de départ par type (P2), tableau des conditions (P5), fourchettes et 3 scores probables dans le TL;DR (P7).
- `methode/02_checklist_active.md` ou `methode/04_pistes_a_prouver.md` : verrou de conversion (P3), sous forme de piste à l'essai si tu préfères qu'il fasse d'abord ses preuves.
- `methode/06_guide_coupons_marche.md` : Note A à 5 au minimum (P1) et événements de mi-temps hors coupon (P6).
- `methode/07_index_erreurs_predictions.md` : mesure à jour de la Cause n°17 et nouvelle cause « la fiche savait » (P4).
- `evaluations/outils_reverse/scripts/agregat_campagne.py` : bilan de calibration fixe et carnet de bord par type (P2, P10).
- `.GCC/main.md` : la décision et ses raisons.

- P11 : `methode/02` (Ligne 4, réflexe 4), `methode/03` (§2 ter, Verrou 1), `methode/05` (colonne « vu dans la fiche ») et `methode/07` (Cause n°21).

## Annexe : méthode de calcul

- Sources : les fichiers `_resume_batch*.json` et `predictions.json` des campagnes du 07/12 au 10/12, les tableaux des synthèses du 04/12, du 05/12 et de la Ligue des champions du 08/12, et l'agrégat du 06/12. Les campagnes du 01/12 et du 03/12 ont été écartées, parce qu'elles étaient notées avec l'ancienne règle.
- Fréquences habituelles : le tableau de `methode/03` (1 789 matchs), en tenant compte du côté domicile ou extérieur. Pour les synthèses qui l'imprimaient (04/12), j'ai repris leur chiffre.
- Classement par type : automatique à partir du texte de la prédiction, vérifié à la main sur les cas ambigus. Une poignée de prédictions peut être mal rangée, ce qui ne change pas les écarts.
- Les données et les scripts sont dans `recherche/donnees/` du canal.

[Claude Opus 5.5 — Claude Code]
