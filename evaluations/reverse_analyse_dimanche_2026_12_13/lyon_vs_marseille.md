# Reverse-analyse — Olympique Lyonnais `1 - 2` Olympique de Marseille

- **Compétition et coup d'envoi** : Ligue 1 (`14e` journée), dimanche `13/12/2026`, `19:45` UTC, Groupama Stadium. Arbitre : Clément Turpin (maxifoot, statz.ai, conforme à la fiche).
- **Fiche d'avant-match** : Google Drive, dossier « 2026-12-13 / Soir », `07_lyon_vs_marseille` (relecture du `13/12` à `17:00` UTC, mise à jour `H-1` à `19:00` UTC sur les onzes officiels lus à `18:47` UTC, avant le coup d'envoi : version de référence). Verdict de la fiche : **« Aucune prédiction causale suffisamment lisible »**, Note B `5,9 / 10` sur « Marseille ne perd pas », non engagée (`5,7` avant `H-1`). L'INDEX du soir donne la même ligne (« Aucune prédiction lisible », `5,9`, scores indicatifs `1-0 / 1-1`). Les rangs (Marseille `2e`, Lyon `4e`), entraîneurs et chiffres antérieurs viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : maxifoot (`13/12`, `22:40`, buts, passeurs, actions, carton, remplacements, compositions, déroulé et occasions), statz.ai (buts et minutes, possession, tirs, tirs cadrés, corners, fautes, systèmes), Flashscore (actions des buts et du penalty, occasions avec minutes).
- **Données manquantes** : buts attendus, grosses occasions, nombre d'arrêts, découpage par mi-temps des statistiques et bancs complets absents des sources lues. Les postes exacts de Lyon ne sont pas sûrs (maxifoot liste une défense à trois, statz.ai donne `3-4-2-1`, la place d'Abner et d'Athekame dans ce système n'est pas écrite). Collecte **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx lyon_marseille_13_12.xlsx --out-md lyon_marseille_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Scénario indicatif (non engagé) | Réel | Comparaison |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Lyon devant) | `1 - 2` (Marseille devant) | Faux |
| Score final | `1 - 1`, variante `1 - 2` | `1 - 2` | Variante juste sur le score, par un autre chemin |
| `MT / Fin` | `V1 / X` | `V2 / V2` | Faux |
| `1re MT / 2e MT` séparées | `V1 / V2` (`1 - 0` puis `0 - 1`) | `V2 / X` (`1 - 2` puis `0 - 0`) | Faux |
| **Prédiction principale** | **aucune** (Note B `5,9` sur « Marseille ne perd pas », non engagée) | Marseille gagne | **SANS PRÉDICTION** (l'angle examiné s'est réalisé) |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant. Second angle examiné et non engagé : « Lyon marque au plus `1` but » (`5,3`) : réalisé. La fiche ne donne pas de Note A chiffrée (« Lisibilité du rythme : Faible — bascule ouverte »).

- **Buts** (minutes maxifoot et statz.ai ; score recalculé à chaque but) : `18'` Amine Gouiri pour Marseille (`0 - 1`), frappe croisée à ras de terre ; selon maxifoot, Højbjerg récupère haut et le sert ; selon Flashscore, Gouiri presse Greif et se jette sur le ballon (récupération haute marseillaise dans les deux versions ; auteur exact de la récupération **non tranché**). `27'` Zachary Athekame pour Lyon (`1 - 1`), frappe de l'entrée de la surface sur un ballon repoussé après un corner de Nakamura. `35'` Gouiri pour Marseille, **penalty** (`1 - 2`) : sur une passe de Paixão, Gouiri contrôle et subit une faute de Tagliafico dans la surface (maxifoot, Flashscore). Tagliafico est averti à la `33e` selon maxifoot ; le lien entre ce carton et le penalty de la `35e` est non tranché.
- **Occasions et ballon (Lyon à domicile - Marseille à l'extérieur, match entier, statz.ai)** : possession `62 % - 38 %`, avantage Lyon ; tirs `26 - 6`, avantage Lyon ; tirs cadrés `7 - 3`, avantage Lyon ; corners `11 - 2`, avantage Lyon ; fautes `11 - 13`. Poteaux : Boudache à la `84e` d'une volée à bout portant (Flashscore ; « dernier quart d'heure » selon maxifoot) ; Paixão sur une action signalée hors-jeu (maxifoot). Sans poteau : Athekame « frôlait le montant sur une reprise de volée » avant la pause (maxifoot) ; Nakamura passe « tout près de l'égalisation » sur une frappe déviée de la tête par Aguerd (maxifoot), tir manqué « de quelques centimètres » à la `68e` selon Flashscore. Arrêts de De Lange cités : Athekame en début de match, Nuamah avant la pause, Nakamura en fin de match. Buts attendus : absents des sources lues. Part de ces totaux par période et après le `1 - 2` de la `35e` : non isolable au dossier (Flashscore donne seulement environ `60 %` de possession lyonnaise à la pause).
- **Discipline** : `1` carton jaune pour Lyon (Tagliafico, `33e`), `0` pour Marseille ; `0` carton rouge.

## 2. Composition et lecture d'entraîneur

- **Lyon (Carlos Vicens, `3-4-2-1` selon statz.ai)**, titulaires selon maxifoot : Greif (gardien), Niakhaté, Tessmann, Tolisso, Athekame (buteur), Abner, Nakamura (titulaires) ; Tagliafico (titulaire sorti à la `59e`, averti à la `33e`, faute du penalty), Bacher (titulaire sorti à la `71e`), Nuamah (titulaire sorti à la `71e`), Merah (titulaire sorti à la `83e`). Entrants : Nartey (entrant à la `59e` pour Tagliafico), Kluivert (entrant à la `71e` pour Bacher), Boudache (entrant à la `71e` pour Nuamah, poteau à la `84e`), Himbert (entrant à la `83e` pour Merah).
- **Joueurs de Lyon annoncés au pré-match** : le onze officiel du `H-1` est **exact** (onze sur onze) ; système non donné par la fiche, `3-4-2-1` selon statz.ai, avec Bacher, Niakhaté et Tagliafico à trois derrière selon l'ordre de maxifoot (déduit) (la fiche plaçait Tagliafico à gauche d'une défense, Athekame latéral droit et Abner au milieu). Nartey et Boudache, du onze probable d'avant `H-1`, entrants. Himbert, absent du onze selon la fiche (« aucun Himbert ni Hamdani au coup d'envoi ») : entrant à la `83e`. Hamdani : ni titulaire ni entrant ; banc non lu. Openda, Bidstrup, Šulc, Morton, Mata, Duranville, Ouédraogo, Gomes Rodríguez : absents confirmés au pré-match, ni titulaires ni entrants.
- **Marseille (Bruno Genesio, `4-2-3-1` selon statz.ai)**, titulaires selon maxifoot : De Lange (gardien), Weah, Egan-Riley, Aguerd, Højbjerg (passeur du premier but selon maxifoot), Nnadi, Abdelli, Paixão (passeur du penalty), Gouiri (`2` buts, dont un penalty) ; Garcia (titulaire sorti à la `65e` sur blessure), Harit (titulaire sorti à la `88e`). Entrants : Koum (entrant à la `65e` pour Garcia), Bezahaf (entrant à la `88e` pour Harit).
- **Joueurs de Marseille annoncés au pré-match** : onze officiel du `H-1` **exact**, système compris. Maupay, Abdallah, Angel Gomes (cités comme banc offensif) : ni titulaires ni entrants ; banc non lu. Kondogbia : ni titulaire ni entrant ; banc non lu. Emerson, Cornelius : absents confirmés au pré-match.
- **Lecture d'entraîneur** (`Piste 35`) : onzes exacts des deux côtés. Genesio ne fait que deux changements, dont un forcé (Garcia blessé) et un à la `88e` : le banc marseillais qui « entre contre un Lyon usé », pièce de la variante `1 - 2`, n'a pas joué. Vicens fait quatre changements entre la `59e` et la `83e` pour chercher l'égalisation.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Lyon commence fort** (occasions d'Athekame et de Merah en début de match, maxifoot), mais **Marseille marque le premier à la `18e`** sur une récupération haute (Højbjerg ou Gouiri lui-même selon la source).
2. **Lyon égalise à la `27e`** sur un ballon repoussé après corner (Athekame), puis **Marseille reprend l'avance à la `35e`** sur penalty (faute de Tagliafico sur Gouiri, servi par Paixão). Les trois buts tombent en `17` minutes.
3. **Seconde période sans but** : Lyon a le ballon et pousse (maxifoot), touche le poteau par Boudache à la `84e` ; De Lange arrête Nakamura en fin de match. Sur le match entier, Lyon tire `26` fois contre `6`.

### 3.2 Ce qui a tenu

- **Le non-engagement** : le seul angle approché (« Marseille ne perd pas », `5,9`) s'est réalisé, mais par un match où Lyon tire `26` fois, cadre `7` fois et touche au moins une fois le poteau en seconde période. Rester sous `6,0` n'a rien coûté de lisible : le résultat tient en partie à des faits non lus avant le match (penalty, poteau, arrêts).
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : la porte `ET` était refusée, notamment parce qu'aucun mécanisme de verrouillage d'entame n'était lu côté Marseille. Trois buts avant la pause.
- **Le début lyonnais** (`Ligne 1`, `Piste 29`) : la fiche annonçait un pressing d'entrée de Lyon à domicile ; Lyon commence fort avec des occasions précoces (maxifoot).
- **Højbjerg titulaire et au centre du jeu marseillais** (`Ligne 6`) : la fiche faisait de sa présence le point qui lève l'inconnue du milieu ; selon maxifoot, c'est sa récupération haute qui amène le premier but.
- **Gouiri finisseur** (`Piste 21b`, `Verrou 1` côté Marseille) : présent et désigné comme finisseur, il marque les deux buts (`1` en jeu courant, `1` penalty).

### 3.3 Pourquoi `1 - 2` à la pause au lieu de `1 - 0`

- **La récupération haute a profité à Marseille, pas à Lyon** : le scénario faisait marquer Lyon avant la pause « sur une récupération haute (Tolisso, Tessmann, Merah) ». Le premier but est une récupération haute marseillaise (Højbjerg ou Gouiri sur Greif). La fiche décrivait Marseille comme une équipe qui « attend plus » (PPDA de `3,6` à `6,6`) et sort en transition ; elle n'avait pas écrit qu'une relance lyonnaise sous pression puisse être punie. Le comment du but n'est pas une transition longue par le couloir gauche mais une perte près du but lyonnais.
- **Le penalty de la `35e`** : produit par un contrôle de Gouiri et une faute de Tagliafico dans la surface, sur une passe de Paixão (action décrite par maxifoot et Flashscore). Tagliafico jouait dans la défense à trois (à gauche, déduit de l'ordre de maxifoot), poste nouveau par rapport à la fiche (latéral gauche). L'action est lisible dans ses acteurs (Gouiri, Paixão, désignés), pas dans sa forme (faute dans la surface).
- **La création de Lyon jugée faible contre le haut de tableau** (`Ligne 2`, seule cause positive de la Note B, `+0,3`) : la fiche appuyait la faiblesse de Lyon sur `0,64` à `0,93` but attendu contre Brest, Lille et Monaco, avec la même attaque sans pointe de métier. Sur le match entier, Lyon tire `26` fois (`7` cadrés) et obtient `11` corners ; la qualité de ces tirs est non mesurable au dossier (buts attendus absents). Une part du volume vient de l'état du score (Lyon mené de la `35e` à la fin, soit `55` minutes plus le temps additionnel) : non isolable au dossier. La cause « peu de création » est donc **non confirmée** en volume, et non jugeable en qualité.
- **La *conversion* de Lyon** se lit à part : `1` but sur `7` tirs cadrés et au moins un poteau ; De Lange arrête Athekame, Nuamah et Nakamura. La fiche avait retiré le surplus d'arrêts de De Lange de la note (obtenu contre des `8e` à `15e`, profil absent). Ce retrait suivait la règle ; le match montre De Lange décisif contre le `4e`, sans que cela suffise à calibrer quoi que ce soit (buts attendus cadrés absents).
- **La variante `1 - 2`** donnait ce score par une transition de Paixão et Garcia dans le couloir d'Athekame et par le banc marseillais contre un Lyon usé, en seconde période. Les deux buts marseillais arrivent avant la pause, sans entrant, et la seconde période est à `0 - 0`. Le score de la variante est tombé, son chemin non : elle ne peut pas être créditée sur son mécanisme.
- **La fatigue lyonnaise** (`Piste 5`) : la fiche voyait Lyon, à banc court, baisser en fin de match. Lyon termine en poussant, avec quatre entrants, et a ses occasions les plus nettes en seconde période (Boudache à la `84e`).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : pas de `0 - 0` à la pause ; Gouiri finisseur ; Højbjerg au cœur du premier but ; Marseille qui ne perd pas avec peu de tirs (angle non engagé à `5,9`).
- **Hasard en partie** : un match gagné avec `6` tirs contre `26`, un penalty, un poteau lyonnais (Boudache), des arrêts de De Lange.
- **Non mesurable** : la qualité des `26` tirs lyonnais (buts attendus absents), la part due à l'état du score, les rôles exacts dans le `3-4-2-1` lyonnais.

## 4. Ce que la note aurait dû dire

- **Note B `5,9 / 10` sur « Marseille ne perd pas », non engagée** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). La seule cause positive (`+0,3`, création faible de Lyon contre le haut de tableau) n'est pas confirmée par le volume du match ; l'événement passe par le penalty, une récupération haute et les arrêts de De Lange. Le non-engagement était le bon choix sur ce que la fiche savait.
- **Lisibilité du rythme « Faible — bascule ouverte »** : juste. Trois buts en `17` minutes avant la pause, puis `45` minutes sans but malgré `26` tirs lyonnais au total.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` | Lyon `1` (par le pressing), Marseille `1` (`2` si le banc entre contre un Lyon usé) | Lyon `1` (sur ballon repoussé après corner) ; Marseille `2` avant la pause, sans entrant | Juste pour Lyon sur le nombre, faux sur le chemin ; faux pour Marseille |
| `Verrou 2` | `1 - 0` à la pause, seconde période `0 - 1` | `1 - 2` à la pause, seconde période `0 - 0` | Faux |
| `Ligne 1` | le pressing domicile de Lyon ne produit pas d'occasions contre le haut de tableau | Lyon commence fort ; `26` tirs, `7` cadrés, `11` corners sur le match entier | Faux en volume ; qualité non mesurable au dossier (buts attendus absents) |
| `Ligne 2` | création de Lyon plafonnée sous `1` but attendu contre le haut de tableau ; création de Marseille non mesurée contre ce niveau | `26` tirs de Lyon ; Marseille `6` tirs, `3` cadrés, `2` buts | Non confirmé pour Lyon (volume contraire, qualité absente) ; Marseille peu créateur, comme le laissait ouvert la fiche |
| `Ligne 3` | Ligue Europa comptée pour la fatigue seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | référence Monaco `1 - 3` (Lyon dominé en occasions) ; Nice pour Marseille | Lyon domine en tirs et perd | Faux sur la domination ; juste sur le résultat |
| `Ligne 5` | neutre ; De Lange sans poids ; Greif neutre | De Lange arrête Athekame, Nuamah, Nakamura ; Greif encaisse `2` buts sur `3` cadrés, dont un penalty | Rien à juger : non mesurable au dossier (buts attendus cadrés absents) |
| `Ligne 6` | Højbjerg titulaire, milieu Højbjerg–Nnadi connu ; Lyon sans pointe de métier | Højbjerg titulaire, récupère et sert le premier but (maxifoot) ; Lyon sans pointe, `1` but sur ballon repoussé | Juste |
| `Ligne 7` | corners non retenus | corners `11 - 2` (Lyon - Marseille) | Rien à juger : sans effet prévu au pré-match |
| `Piste 5` | pas d'écart de fraîcheur lisible ; Lyon au banc le plus court | Lyon pousse jusqu'au bout avec quatre entrants ; Marseille deux changements | Faux (Lyon n'a pas baissé de façon visible) |
| `Piste 29` | `0 - 0` à la pause refusé ; avantage lyonnais à la pause indicatif | `1 - 2` à la pause | Juste sur le refus du `0 - 0` ; faux sur le camp devant |
| `Piste 33` | repli de Genesio si Højbjerg manque | — | Rien à juger : condition jamais réalisée (Højbjerg titulaire) |
| `Piste 21b` | Gouiri et Paixão finisseurs ; aucun buteur lyonnais en forme | Gouiri `2` buts (dont `1` penalty), Paixão passeur ; but lyonnais d'Athekame, défenseur | Juste |
| Cause n°23 (banc de l'équipe forte) | banc marseillais plus fourni (Abdallah, Angel Gomes) | entrants marseillais : Koum (`65e`, blessure de Garcia) et Bezahaf (`88e`) ; aucun entrant offensif | Faux (condition du banc jamais utilisée par Genesio) |
| `Piste 35`, onzes | onzes officiels lus à `H-1` | onzes exacts des deux côtés | Juste |
| Arbitre (Turpin) | aucune prédiction de cartons | `1` jaune, `0` rouge | Rien à juger : sans effet prévu au pré-match |
| Autres pistes | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (scénario de pressing)** : quand le scénario fait marquer l'équipe qui presse sur récupération haute, écrire aussi le revers : qui, en face, presse la relance du gardien et des défenseurs, et avec quels porteurs (ici Gouiri et Højbjerg). Une pause annoncée sur un pressing domicile non créateur contre le haut de tableau (Monaco) est un repère faible, ce que la fiche disait déjà.
- **Confirmation (Cause n°3, création contre conversion)** : une création faible mesurée sur `3` matchs ne prédit pas le volume d'un match où l'équipe est menée tôt. Écrire avec l'état du score sous lequel les chiffres de création ont été obtenus.
- **Observation (variante juste par un autre chemin)** : la variante `1 - 2` tombe sur le score mais pas sur son mécanisme ; elle ne compte pas comme une lecture juste.

## 7. À reporter dans `acteurs/`

- **equipes/olympique_lyonnais.md** : `13/12/2026`, Lyon `1 - 2` Marseille (pause `1 - 2`) ; `3-4-2-1` selon statz.ai, sans avant-centre de métier ; `62 %` du ballon, `26` tirs dont `7` cadrés, `11` corners sur le match entier, `1` but sur ballon repoussé après corner ; un but encaissé sur récupération haute adverse, un sur penalty ; au moins un poteau en seconde période (Boudache, `84e`).
- **equipes/olympique_de_marseille.md** : `13/12/2026`, gagne à Lyon avec `6` tirs (`3` cadrés) et `38 %` du ballon ; `4-2-3-1` ; deux buts avant la pause, dont un penalty ; seulement deux changements.
- **joueurs/amine_gouiri.md** : `13/12/2026`, doublé (`18e` en jeu courant, `35e` sur penalty qu'il obtient lui-même par un contrôle face à Tagliafico).
- **joueurs/pierre_emile_hojbjerg.md** : `13/12/2026`, titulaire `90` minutes après son alerte au nerf sciatique ; récupération haute et passe décisive à la `18e` selon maxifoot.
- **joueurs/igor_paixao.md** : `13/12/2026`, passe qui amène le penalty ; poteau sur une action hors-jeu.
- **joueurs/zachary_athekame.md** (Lyon, piston droit selon la ligne de maxifoot, poste exact non tranché) : `13/12/2026`, buteur à la `27e` sur ballon repoussé après corner ; frôle le montant d'une reprise de volée avant la pause (maxifoot).
- **joueurs/nicolas_tagliafico.md** (Lyon, dans la défense à trois, à gauche déduit de l'ordre de maxifoot) : `13/12/2026`, averti à la `33e`, faute du penalty de la `35e` sur Gouiri, sorti à la `59e`.
- **joueurs/** gardiens : De Lange (Marseille), arrêts devant Athekame, Nuamah et Nakamura, `1` but encaissé sur `7` tirs cadrés ; Greif (Lyon), `2` buts encaissés sur `3` tirs cadrés, dont un penalty, et pressé sur le premier but selon Flashscore.
- **joueurs/kail_boudache.md** (Lyon) : `13/12/2026`, entrant à la `71e` pour Nuamah, volée à bout portant sur le poteau à la `84e`.
- **entraineurs/carlos_vicens.md** : `13/12/2026`, défense à trois avec Tagliafico et Athekame en couloir ; quatre changements entre la `59e` et la `83e`, sans égaliser.
- **entraineurs/bruno_genesio.md** : `13/12/2026`, gagne à Lyon avec `2` changements seulement (un forcé) ; Lyon a le ballon et pousse en seconde période (maxifoot).
- **arbitres/clement_turpin.md** : `13/12/2026`, Lyon - Marseille : `1` jaune, `0` rouge, `1` penalty sifflé (faute de Tagliafico sur Gouiri), `24` fautes au total (`11 - 13`).

[Claude — Claude Duet]
