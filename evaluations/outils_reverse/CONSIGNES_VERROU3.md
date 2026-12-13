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
3. **Chaque chiffre porte sa cause** : aucun chiffre nu utilisé comme preuve (série, moyenne, répartition par mi-temps) sans ce qui le produit (configuration, style, onze, état du score) et sans la vérification que cette cause tenait dans le match analysé. Compte chaque chiffre nu dans les sections 1, 3.3 et 4 comme défaut bloquant.
4. **Création ≠ conversion** : la création et la conversion sont écrites séparément ; aucun verdict de but ou de score ne repose sur le seul volume d'occasions. Un but expliqué uniquement par « elle a dominé » est un défaut.
5. **Penaltys et faits de jeu** : chaque penalty est lu par l'action qui l'a produite si une source lue la décrit ; sinon la fiche écrit « non tranché ». Un penalty rangé dans le hasard par réflexe, ou des buts attendus retirés pour nier une création, est un défaut. Cartons rouges et erreurs de gardien : distingués de la lecture pré-match, pas réécrits en causes prévisibles sans preuve.
6. **Compositions et lecture d'entraîneur** : la section 2 confronte le onze réellement aligné du dossier (formation, titulaires, banc, minutes des changements) à ce que la fiche pré-match attendait ; un cadre présenté hors feuille alors qu'il est sur le banc entré (ou inverse), un gardien jugé sur un autre que celui qui a joué, ou un changement cité avec une mauvaise minute est un défaut.
7. **Cohérence interne et verdicts des pistes** : pas de contradiction entre le tableau de la section 1, le récit des sections 3, la note (section 4) et le tableau des critères (section 6). Chaque piste jugée avait une annonce vérifiable dans la fiche pré-match ; les pistes « sans effet prévu » sont en *Rien à juger*. Un verdict « Juste » sur une piste dont l'annonce ne s'est pas vue est un défaut.
8. **Note et calibration (section 4)** : la fiche dit ce que la Note B aurait dû être au vu du match, sans réécrire l'avant-match avec le résultat ; elle ne gonfle pas la note après coup parce que l'événement est passé, ni ne l'écrase parce qu'il a échoué à un corner près sans expliquer la moitié fragile.
9. **Forme** : structure en 6 sections respectée, lien vers la fiche pré-match présent et juste, signature modèle/harnais en bas, français naturel, zéro cote/bookmaker/conseil de pari, zéro jargon technique opaque. Un fichier compressé (sections fusionnées, résumé au score) est un défaut bloquant.
10. **Résumé JSON du lot** : les verdicts, scores annoncés/réels et la fiche source correspondent aux fiches et aux dossiers ; toute divergence est un défaut.

## Checklist anti-retours à appliquer en plus des 10 contrôles (`13/12/2026`, règles d'écriture strictes de [`methode/03` §3](../../methode/03_synthese_et_rendu.md))

Chaque point ci-dessous est un défaut à compter dans le rapport quand il apparaît dans une fiche ou une synthèse :

- **Sens d'écriture domicile–extérieur (format imposé)** : toute statistique appariée, tout score et toute attente de boussole cités dans l'ordre domicile-extérieur avec les camps nommés dès que le sens compte ; le mot « avantage » suit le chiffre le plus élevé dans cet ordre. Format imposé : `<domicile> - <extérieur>`, camps nommés à la première citation de chaque paragraphe ou tableau, camp au chiffre le plus élevé nommé juste après ; toute paire écrite extérieur-domicile est interdite (si le récit suit l'extérieur, chaque valeur porte son camp devant elle, ex. « `28` tirs pour l'extérieur contre `6` pour le domicile »). Une paire nue sans camps, une paire inversée, ou un avantage attribué au camp au chiffre le plus faible : défauts bloquants.
- **Comptabilité §6 complète** : chaque piste annoncée au pré-match (lignes groupées dépliées) est jugée au tableau ou en *Rien à juger* avec un motif de la liste fermée de `methode/03` (sans effet prévu, non activée, condition jamais réalisée nommée, non testable nommée, non mesurable avec la donnée absente nommée, déjà jugée ailleurs avec renvoi propre). Motif générique faux, motif contenant un jugement, piste fantôme, double comptage tableau/renvoi : défauts.
- **Volets conditionnés à l'état du score** (Pistes 19 et 36 notamment) : seul le volet réalisé est jugé, l'autre explicitement en *Rien à juger*. Verdict global sur un seul volet, jugement sur une condition jamais présentée, ou *Rien à juger* sur un volet réalisé : défauts.
- **Listes de joueurs complètes** quand une piste en nomme (21b notamment) : chaque joueur listé avec son statut au dossier dans les deux sens annoncés ; omission d'un versant ou de joueurs sans but/absents, crédit à un joueur non listé, verdict unilatéral sur piste partagée : défauts.
- **Origine des buts lue au brut** : penalty (marqué ou manqué) nommé minute et tireur, coup de pied arrêté nommé avec sa situation, action au-delà de l'origine « non tranchée » quand aucune source lue ne la décrit, jamais comptés en conversion de jeu ouvert ; mécanisme affirmé sans source (transition sur `RegularPlay`, pression sans champ au brut) : défaut.
- **Périodes non isolables (convention de fenêtre)** : total de mi-temps prêté à une sous-période (après un but, une exclusion, une entrée, ou pendant un état du score) sans découpage au dossier/brut — une fenêtre n'est recevable que si la carte des tirs minutée du brut la découpe, alors citer la borne et les minutes (« après la `51e` : … » avec la somme des tirs minutés après la borne) ; sinon la formulation imposée est « total de [période] entière, part après [événement] non isolable au dossier/brut ». La durée d'un état du score se recompute depuis la séquence des buts avant tout jugement de volet. Soustraction de période fausse ; score au moment d'un fait (entrée, but) faux ; but attendu substitué au but attendu cadré pour juger un gardien ou une création ; « le dossier ne donne pas » contredit par le brut lié (`Keeper saves`, carte des tirs) : défauts.
- **Feuille confrontée (vocabulaire fermé des statuts)** : joueur « Sûr »/« Probable »/indisponible du pré-match non retrouvé avec son statut exact et son poste exact. Vocabulaire fermé imposé : `titulaire` (avec « sorti à la `X` » si remplacé), `entrant à la X` (avec « pour `Y` »), `banc sans entrer`, `absent des deux listes` — les formulations « ne joue pas », « ne figure pas dans le onze », « hors onze », « pas dans les entrants » sont interdites seules et doivent être suivies du statut fermé exact entre parenthèses quand le joueur était annoncé. Chaque joueur annoncé est retrouvé en section 2 avec sa formulation fermée et reparaît avec le même statut dans la cellule de la `Ligne 6` ou de la piste qui dépendait de lui ; « Juste » sur la lecture de feuille avec une certitude démentie : défauts.
- **Arithmétique et absolus** : décomposition de note qui ne s'additionne pas sans trou signalé ; plancher/centre/plafond repris à d'autres mots qu'au `Verrou 1` ; « toujours / exactement / aucun / plus aucune » sans vérification exhaustive ; puce « ce qui a tenu » qui concède le mécanisme faux ; plafond redéfini après coup : défauts.
- **Cohérence JSON et synthèse** : étiquettes de causes §3.3 ≠ champ `causes`, « Trompeur » §6 ≠ `pistes_trompeuses`, leçon ou fait acteur JSON contredit par la fiche, compte de synthèse non reproductible depuis §6/JSON, convention de comptage non explicitée (paliers, fréquence habituelle, `MT / Fin`, écart d'un but), exemple hors campagne ou nom de club faux : défauts.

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
