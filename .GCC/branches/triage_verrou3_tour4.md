# Triage coordinateur - defauts Verrou 3 tour 4 (01-08)

Regles pour le correcteur : verifier chaque point aux sources brutes avant d'appliquer, ne jamais changer une prediction pour faire coller une addition, corriger TOUTES les occurrences d'une meme erreur. A la fin, faire une PASSE SYSTEMATIQUE de convention sur chaque fiche touchee : chaque score ecrit doit etre en domicile - exterieur (ou explicitement attribue a une equipe avec son terrain), relu contre `facts_NN_*.txt` match par match.

## 01_leicester_vs_sheffield_wed.md
- n1 CONFIRME : TL;DR point 3 L240 - le `1/8` est le muet sur match complet (Oxford `0 - 4`), pas le muet avant la pause, qui est `3/8` a domicile (mi-temps `0 - 1`, `0 - 3`, `0 - 0`). Reecrire la phrase pour ne pas melanger les deux grandeurs.
- n2 CONFIRME : Piste 5 L101 - le texte « 9 jours depuis le 01/12 » ignore le match de FA Cup (`last_any 2026-12-05`, `rest_h 122,8` = ~5 jours). Aligner sur la version deja corrigee en §0.
- n3 CONFIRME : Tactique L169-170 - le partage defensif n'est pas `null` : phases_and_rest donne Leicester encaisses open `20`, set_piece `2`, penalty `0`, og `0` ; Sheffield open `14`, set_piece `4`, penalty `2`, og `2`. Les ecrire, et signaler les totaux non reconciles avec la ligue (`23`/`21`) comme une limite de la source.
- n4 CONFIRME : Synthese L206-207 - « ouvre avant la 15e » n'est pas « mene a la pause » ; a Oxford Sheffield a ouvert (19e) et etait `1 - 1` a la pause. Distinguer les deux etats.
- n5 CONFIRME : Dynamiques L160 - le moteur « banc creatif » a domicile n'est pas demontre par les buts du banc (`1` but en `8` matchs). Reformuler : le banc est creatif par ses entrees (minutes) mais son rendement a domicile reste faible ; ne pas le presenter comme moteur prouve.

## 02_abha_vs_al_riyadh.md
- n6 CONFIRME : §0 L26 - « bien meilleure dehors contre les faibles (`0 - 0` Al Khaleej, `1 - 1` Al-Fayha) » ignore les defaites `0 - 1` a Al Diriyah (`11e`) et Al Fateh (`16e`) : `2` points en `4` matchs contre ce groupe. Reecrire exactement.
- n7 CONFIRME : TL;DR L185, Piste 13 L83, Verrou 2 L149 - le `7 de ses 8 buts en 2e MT` est tous terrains ; a domicile c'est `2` de ses `3` buts en 2e MT. Qualifier le terrain.
- n8 CONFIRME : Verrou 1 L146, Synthese L166, TL;DR L188 - la variante `2 - 1` contredit le plafond « jamais 2 buts chez elle en 6 matchs » et n'apparait pas au TL;DR. Garder une seule version : supprimer la variante `2 - 1` ou la reecrire comme depassement explicite du plafond avec sa cause. Choisir la solution la plus honnete et l'appliquer partout.
- n9 CONFIRME : TL;DR L191 - « rien cote Al Riyadh n'annonce plus d'un but » est trop fort (il a marque 2 a Al-Ettifaq et 3 a Al Shabab dehors, et le Verrou 1 pose un plafond visiteur de 2 indicatif). Ecrire « rien n'assure plus d'un but » en gardant le plafond le plus probable a 2.
- n10 CONFIRME : Ligne 7 question 2 L69 - les `21` centres appartiennent a Abha contre Al-Faisaly, pas a Al Riyadh. Corriger ou retirer.
- n11 REJETE + precision : Tactique L135-136 - les `2` csc sont bien commis par chaque equipe et comptent en encaisse ; c'est la seule lecture qui reconcilie `8 : 22` et `13 : 32`. Ne rien changer au partage, mais ajouter une note explicite : « la source range ces csc dans le bloc `for` alors qu'ils comptent pour l'adversaire ; les totaux ne se reconcilient que comme cela ».
- n12 CONFIRME : Ligne 4 L51 - série visiteuse `Al-Ettifaq 2 - 4` -> `4 - 2` (domicile - extérieur). Faire la passe de convention sur toute la série.

## 03_al_faisaly_vs_al_khaleej.md
- n13 CONFIRME : L5 L77 - Pedro Rebocho est un joueur d'Al Khaleej, le sortir du paragraphe « Faisaly en sous-regime ».
- n14 CONFIRME : §0 L32 et L6 L86 - « 5 buts des remplacants contre 1 » : le chiffre Faisaly est `2` sur la saison (`4` contre `2` sur le terrain du jour). Corriger.
- n15 CONFIRME : L2 L56 - rang moyen `~11,5` -> moyenne exacte des `6` rangs cites (`9,8`).
- n16 CONFIRME (bloquant) : Verrou 2 L184 - `0 - 1` a Fateh et Al Ahli sont des matchs ou KHalEej etait MENE `0 - 1` a la pause (point de vue visiteur), pas des exemples ou il menait ; or la fiche pose `0 - 1` a la pause en faveur de Khaleej alors qu'il n'a JAMAIS mene a la pause dehors (`0/7`). Reecrire honnetement : soit garder `0 - 1` comme pari explicite d'arret de serie (dire pourquoi : porosite d'entame de Faisaly, `4/7` mene a la pause chez lui), soit changer de couple MT/Fin. Le choix doit etre coherent avec §5.1, TL;DR et la Note.
- n17 CONFIRME : Synthese L203 - le meilleur quart d'heure a domicile est `76'-90'` (`3` buts), `31'-45'` en a `2`. Corriger.
- n18 CONFIRME : Tactique L169-170 - le partage defensif existe : Al-Faisaly open `18`, set_piece `3`, penalty `5`, og `1` ; Al Khaleej open `18`, set_piece `3`, penalty `1`, og `1`. Remplacer le `null`.
- n19 CONFIRME : Piste 22 L117 - Al Khaleej joue en double pivot Crespo-Mascarell (la fiche le dit L166) ; l'age `33` n'est pas dans les oracles. Corriger.
- n20 CONFIRME : L4 L68 - `Al Ahli 1 - 4` -> `4 - 1`. Passe de convention sur la serie.

## 04_al_diriyah_vs_al_fayha.md
- n21 CONFIRME : TL;DR L208 - le mecanisme « sous-conversion des finisseurs » contredit la Ligne 5 de la meme fiche (Jason `+1,4`, Hugo Moura `+1,4`, Sakala `+1,2`) et la Note B (« ne cree presque rien »). Reecrire le mecanisme en coherence avec Ligne 5 et Note B.
- n22 CONFIRME : L4 L63 - le `0 - 3` n'est pas un ecart de 4+ et n'est pas sur le terrain du jour : retirer de la liste des outliers neutralises.
- n23 CONFIRME : Dynamiques L142 - « plus creatif que celles-la » contredit `2,52` attendu de Taawoun contre `1,29` de moyenne d'Al Diriyah. Corriger.
- n24 CONFIRME : Pistes 11/12 L95 - Al Diriyah marque `9` buts sur `12` dans le jeu courant : « plutot sur CPA ou centre » contredit son profil. Corriger.
- n25 CONFIRME : L4 L61 - `Neom 1 - 2` -> `2 - 1`. Passe de convention.

## 05-08 (tour 4)
- 06 n1 CONFIRME : §0 L26, Piste 18 L91, Note B L164, TL;DR L198 - `1,78` grosse occasion concedee par ZED est la moyenne tous terrains ; sur le terrain du jour (dehors) c'est `0,8` par match. Utiliser la valeur qui porte l'affirmation.
- 05 n2 CONFIRME : §0 L33 - « recoit le dernier du classement » est faux : Pyramids est visiteur, Petrojet est `14e` (`9` points). Corriger.
- 05 n3 CONFIRME : Verrou 2 L176 - Pyramids a mene a la pause dans `4` de ses `5` deplacements, mais au score exact `0 - 1` seulement `3` fois (`1 - 2` a Tala'ea). Preciser.
- 07 n4 CONFIRME : L5 L61 - `1 - 0` a Tala'ea et `2 - 0` a El Gouna -> `0 - 1` et `0 - 2` (domicile - extérieur). Passe de convention.
- 08 n5 CONFIRME : L1 L46 - `3` dernieres 1res MT dehors : Mokawloon `1 - 0`, Zamalek `0 - 1`, Modern Sport `0 - 1` (l'ordre domicile - extérieur). Verifier chaque score de la phrase contre facts_08 avant de reecrire.
- 08 n6 CONFIRME : L2 L54-55, L4 L69, L5 L78 - scores en domicile - extérieur : Abo Qir `0 - 1` Ghazl, Modern Sport `0 - 1` Al Ahly, ZED `0 - 2` Al Ahly. Idem partout.
- 08 n7 CONFIRME : Verrou 2 L174 et Synthese L194 - « mene `1 - 0` a la pause » -> au score de pause en domicile - exterieur `0 - 1` (Al Ahly mene `0 - 1` chez l'adversaire). Corriger l'ecriture, le fond (`3` des `4` deplacements menes) est deja bon.
- 08 n8 CONFIRME : Piste 33 L119 contre Note B L184 - la chute annoncee de `7,4` a `6,4` n'est calibree par aucune ligne de la Note B. Aligner : soit retirer le chiffre et dire « nettement moins sure », soit refaire la Note. Ne pas inventer de ponderation.
