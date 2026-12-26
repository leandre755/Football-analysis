# Reverse-analyse — Werder Brême `0 - 3` Bayer Leverkusen

- **Compétition et coup d'envoi** : Bundesliga (`13e` journée), dimanche `13/12/2026`, `18:30` UTC (`19:30` à Brême), Weserstadion, `40 157` spectateurs. Arbitre : Sören Storks (t-online ; c'était l'arbitre annoncé par la fiche sur une seule source).
- **Fiche d'avant-match** : Google Drive, dossier « 2026-12-13 / Soir », `03_werder_vs_leverkusen` (reprise `H-1` faite sur les onzes officiels relevés à `17:31` UTC, avant le coup d'envoi). La prédiction de référence est celle de la reprise `H-1` : « Leverkusen marque au moins un but », Note B `7,0 / 10`, pause `0 - 1`, final `1 - 1`, variante `1 - 2`. La version d'origine (même prédiction, Note B `7,1`, final `1 - 2`, variante `2 - 2`) est jugée à part au §1. L'index du soir donne la même ligne (« Leverkusen marque », `7,0`, `0-1 / 1-1`). Les rangs, entraîneurs et résultats antérieurs cités ci-dessous viennent de la fiche.
- **Sources du match** (lues le `20/12`) : t-online (téléscripteur et onglet données : date, pause, buts, passeurs, cartons, remplacements, onzes, systèmes, tirs, possession, corners, fautes, buts attendus à la pause, arrêts), bundesliga.com (compte rendu du `13/12` : action des trois buts, buts attendus du match entier, exclusion de Friedl). Les deux sources donnent la même date, le même score et les mêmes buteurs.
- **Données manquantes** : buts attendus de seconde période non publiés (seule une soustraction entre deux sources est possible, signalée « déduit ») ; tirs et possession par mi-temps ; grosses occasions ; t-online se contredit sur un titulaire de Werder (Chuki ou San José Cantalejo, voir §2) ; tirs cadrés de t-online (`3 - 3`) difficiles à concilier avec `3` buts de Leverkusen et `1` arrêt de Hein (cadrés non tranchés). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx werder_leverkusen_13_12.xlsx --out-md werder_leverkusen_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (Leverkusen devant) | `0 - 1` | **Exact** |
| Score final | `1 - 1` (central, `H-1`), variante `1 - 2` ; version d'origine `1 - 2` | `0 - 3` | Raté (issue fausse à `H-1` ; issue juste dans la version d'origine) |
| `MT / Fin` | `V2 / X` | `V2 / V2` | Raté |
| `1re MT / 2e MT` séparées | `V2 / V1` (`0 - 1` puis `1 - 0`) | `V2 / V2` (`0 - 1` puis `0 - 2`) | Raté sur la seconde période |
| **Prédiction principale : Leverkusen marque au moins un but** | Note B `7,0 / 10` (`7,1` avant `H-1`) | premier but à la `26e` (Kofane) | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (t-online, bundesliga.com ; score recalculé à chaque but) : `26'` Christian Kofane pour Leverkusen, en contre : Diaby part seul après un corner de Werder et centre en retrait, Kofane conclut à cinq mètres (`0 - 1`) ; `51'` Afonso Moreira, à bout portant sur une passe en profondeur d'Ibrahim Maza (`0 - 2`) ; `88'` Malik Tillman, entré à la `84e`, sur un corner joué à deux et remis par Aleix García, frappe déviée du bord de la surface (`0 - 3`), but auquel bundesliga.com donne `10 %` de probabilité. Aucun penalty.
- **Occasions et ballon (Werder à domicile - Leverkusen à l'extérieur)** : buts attendus du match entier `1,03 - 2,98` (bundesliga.com), avantage Leverkusen ; à la pause, `0,28 - 1,50` (t-online) ; seconde période environ `0,75 - 1,48` (déduit par soustraction de deux sources, à confirmer). Tirs `5 - 10` et possession `39,5 % - 60,5 %` (t-online), avantage Leverkusen ; passes `413 - 632` ; corners `3 - 6` ; fautes `9 - 8` ; hors-jeu `0 - 1`. Arrêts relevés dans le téléscripteur : Hein `1` (Maza, `28e`), Flekken `2` (Füllkrug, `25e` et `45+1e`). Maza est le joueur qui tire le plus (`5` tirs, bundesliga.com).
- **Discipline** (t-online) : jaunes à García (Leverkusen, `24e`), Friedl (Werder, `44e`), Lynen (Werder, `78e`), Quansah (Leverkusen, `78e`) ; **Friedl exclu à la `74e`** sur un second jaune, pour une charge sans ballon sur Moreira (bundesliga.com). Werder joue à dix de la `74e` à la fin, à `0 - 2`.

## 2. Composition et lecture d'entraîneur

- **Werder (Thioune selon la fiche ; `4-2-3-1` selon t-online)** : Hein (gardien), Arthur (titulaire sorti à la `60e`), Pieper, Friedl (titulaire, exclu à la `74e`), Schmetgens, Reis (titulaires), Regeer (titulaire sorti à la `31e`, blessé), Dinkçi (titulaire), Grüll (titulaire sorti à la `82e`), Füllkrug (titulaire), et en `10` Chuki ou San José Cantalejo : t-online liste San José Cantalejo dans le onze et dans le bloc des changements, mais son téléscripteur fait sortir Chuki à la `82e` ; le relevé `H-1` de la fiche (Flashscore) donnait Chuki : **non tranché**. Entrants : Lynen (entrant à la `31e` pour Regeer), Itten (entrant à la `60e` pour Arthur), Njinmah (entrant à la `82e` pour Grüll), Wójcik (entrant à la `82e` pour Chuki ou San José Cantalejo, non tranché).
- **Joueurs de Werder annoncés au pré-match** : onze officiel de la fiche conforme à t-online, à l'exception du `10` non tranché ci-dessus. Arthur, « incertain » puis titulaire à `H-1` : titulaire sorti à la `60e`. Stark (incertain, non titulaire à `H-1`), Deman, Weiser, Alvero (absents non datés), Stage, N'Diaye, Agu, Musah, Topp (absents anciens) : ni titulaires ni entrants ; banc non lu. Njinmah, noté sur la liste d'absents du pack au `07/12` : entrant à la `82e`, donc disponible. Côtés d'Arthur et de Schmetgens : t-online liste Arthur en premier, côté non donné.
- **Leverkusen (Carles Martínez, `4-2-3-1` selon t-online)** : Flekken (gardien), Gutiérrez, Badé, Tapsoba (titulaires), Quansah (titulaire sorti à la `84e`), Fernández, García (titulaires), Diaby (titulaire sorti à la `66e`), Maza (titulaire sorti à la `84e`), Moreira (titulaire sorti à la `89e`), Kofane (titulaire). Entrants : Tella (entrant à la `66e` pour Diaby), Doué (entrant à la `84e` pour Quansah), Tillman (entrant à la `84e` pour Maza, buteur à la `88e`), Culbreath (entrant à la `89e` pour Moreira).
- **Joueurs de Leverkusen annoncés au pré-match** : onze officiel de la fiche conforme. Kofane titulaire, buteur ; Diaby, « incertain » puis titulaire, passeur du premier but. Schick, « sur le banc » au relevé `H-1` : ni titulaire ni entrant (banc non relu dans les sources du match). Medina (suspendu), Andrich, Terrier, Eichhorn : ni titulaires ni entrants ; banc non lu. Hofmann, cité comme remplaçant possible : ni titulaire ni entrant ; banc non lu.
- **Lecture d'entraîneur** (`Piste 35`) : Martínez a gardé Schick hors du terrain tout le match, et c'est un autre entrant, Tillman, qui marque. Thioune perd Regeer sur blessure à la `31e`, puis fait entrer Itten pour Arthur à la `60e`, à `0 - 2` ; poste d'Itten non donné par les sources lues, donc le caractère offensif du changement est non mesurable au dossier.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Leverkusen prend le ballon et la première mi-temps** : `1,50` but attendu contre `0,28` à la pause (t-online). Werder a pourtant les deux premières occasions cadrées relevées : Flekken arrête Füllkrug à la `25e` (et encore à la `45+1e`).
2. **Le premier but vient d'un corner de Werder** : à la `26e`, Diaby part en contre et sert Kofane à cinq mètres (`0 - 1`). Werder perd Regeer, blessé, à la `31e`.
3. **Leverkusen double tôt après la pause** : à la `51e`, Maza trouve Moreira dans le dos de la défense (`0 - 2`). Werder ne revient jamais ; Friedl est exclu à la `74e` sur un second jaune, et Tillman, entré à la `84e`, marque sur corner joué court à la `88e` (`0 - 3`).

### 3.2 Ce qui a tenu

- **Le but de Leverkusen** (`Lignes 1, 2, 4`, `Verrou 1`) : la fiche fondait « Leverkusen marque » sur sa création à l'extérieur contre le haut du classement (Dortmund `1er`, `2,89` buts attendus) par le milieu García–Fernández et les joueurs offensifs Maza, Moreira, Diaby, tous titulaires, face à un Werder qui recule sous le pressing (Francfort `7e`). *Création* : `2,98` buts attendus pour Leverkusen sur le match entier, `60,5 %` du ballon, `10` tirs contre `5`, `632` passes contre `413` ; Maza tire `5` fois. *Conversion*, à part : `3` buts, au niveau des buts attendus ; les deux premiers sont des finitions à bout portant (Kofane à cinq mètres, Moreira de près), qui demandent peu de finition. Le premier but règle la prédiction à la `26e`, sans dépendre d'un fait tardif.
- **La pause à `0 - 1` et le refus du `0 - 0`** (`Piste 29`) : la porte `ET` était déclarée non remplie (Leverkusen à `0 - 0` à la pause dans `1` de ses `6` déplacements, Werder qui ne ferme pas ses entames à domicile selon la fiche), et la fiche écrivait que Leverkusen prendrait le ballon d'entrée avec un milieu encore frais. `1,50` but attendu contre `0,28` à la pause : conforme.
- **Le but venu du banc** (Cause n°23 proposée) : la fiche annonçait qu'« un deuxième but de Leverkusen peut venir du banc après l'heure ». Tillman, qu'elle nommait (« Tillman (entré jeudi à la `74e`) »), entre à la `84e` et marque à la `88e`. C'est le troisième but, pas le deuxième, et il arrive à `0 - 2` contre dix.
- **Les gardiens neutres** (`Ligne 5`) : Hein encaisse `3` buts pour `2,98` buts attendus, Flekken `0` pour `1,03` ; sans buts attendus cadrés, l'écart de Flekken (deux arrêts sur Füllkrug) n'est pas mesurable plus finement. La fiche n'avait pas fait reposer le score sur un gardien.

### 3.3 Pourquoi `0 - 3` au lieu de `1 - 1`

- **La finition sans Schick a été sous-estimée** (`Piste 21b`, `Verrou 1`) : la reprise `H-1` a retiré le deuxième but de Leverkusen parce que Kofane « n'a aucun repère en Bundesliga » et qu'on ne lui prêtait pas la finition de Schick. Kofane marque à la `26e`, et Leverkusen convertit au niveau de sa création (`3` buts pour `2,98` attendus). Ce qui a manqué : la fiche raisonnait sur le **finisseur** alors que les buts de Leverkusen sont venus d'occasions très nettes (un contre à cinq mètres, une passe en profondeur conclue à bout portant) qui demandent peu de finition. Quand la création produit ce genre d'occasions, l'absence du meilleur finisseur pèse moins que ne le disait la fiche. L'ancienne version (`1 - 2`, deuxième but par le banc) restait plus proche du réel.
- **L'égalisation de Werder par Füllkrug après l'heure ne s'est pas produite** (`Verrou 2`, `Piste 5`) : la fiche voyait le pressing de Leverkusen baisser après la `60e` (`70` heures après Beşiktaş) et un Werder reposé égaliser par Füllkrug. Werder crée environ `0,75` but attendu en seconde période (déduit) et ne marque pas ; Leverkusen marque à la `51e`, avant la fenêtre où la fatigue devait jouer. Le moteur annoncé (fatigue de García, Fernández, Tapsoba, Badé) n'est pas mesurable au dossier : ces quatre joueurs ont joué tout le match (t-online), sans statistique par période. Après la `74e`, l'exclusion de Friedl retire à Werder le moyen de pousser.
- **Le premier but sort d'un corner de Werder** : la fiche écrivait qu'il n'y avait « aucun levier coup de pied arrêté écrit » pour ce match. Deux buts sur trois touchent un corner : le contre de la `26e` part d'un corner de Werder, et le but de la `88e` d'un corner joué court par Leverkusen. Le danger en contre après un coup de pied arrêté de Werder (joueurs de Werder montés, Diaby lancé) n'était pas envisagé.
- **Le côté de l'action** (`Piste 1`) : la fiche annonçait que les occasions de Leverkusen viendraient d'abord de sa droite (Moreira, Quansah) contre le latéral recomposé de Werder. Côté des passes de Diaby et de Maza non donné par les sources lues : non mesurable au dossier.
- **L'exclusion de Friedl** : à la `74e`, à `0 - 2`, sur une charge sans ballon contre Moreira. Elle n'a pas changé le vainqueur ; elle a pu peser sur le troisième but (Werder à dix). La fiche n'avait aucune annonce disciplinaire (arbitre « profil non relu : null »).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la domination de Leverkusen avec le ballon et en occasions, la pause `0 - 1`, un but venu du banc.
- **Lisible en partie** : un deuxième but de Leverkusen ; la version d'origine l'écrivait, la reprise `H-1` l'a retiré en lisant la conversion par le seul finisseur.
- **Hasard en partie** : le troisième but (frappe déviée, `10 %` de probabilité selon bundesliga.com) contre dix, et la blessure de Regeer.

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « Leverkusen marque »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe à la `26e`, porté par la création annoncée. Le retrait pour « finition de Kofane non documentée » n'a pas joué : Kofane marque, et la conversion est au niveau de la création. La fiche écrivait « apport `-0,7` (`7,7 - 0,1 - 0,6 = 7,0`) : cas courant, notre lecture n'ajoute rien », ce que le résultat ne contredit pas.
- **Note A** : pas de chiffre dans la fiche ; elle écrit « Lisibilité du rythme : Faible — bascule ouverte ». La pause exacte et l'issue fausse vont dans ce sens.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` (`H-1`) | Leverkusen `1`, Werder `1` | Leverkusen `3`, Werder `0` | Faux |
| `Verrou 2` (`H-1`) | `0 - 1` à la pause, puis `1 - 0` en seconde période | `0 - 1` à la pause, puis `0 - 2` | Juste sur la pause, faux sur la seconde période |
| `Lignes 1, 2, 4` | Leverkusen crée à l'extérieur avec son milieu ; Werder recule sous le pressing | `2,98 - 1,03` buts attendus et `60,5 %` du ballon pour Leverkusen | Juste |
| `Piste 29` | `0 - 0` à la pause refusé ; Leverkusen prend le ballon d'entrée | `0 - 1`, `1,50 - 0,28` buts attendus à la pause | Juste |
| `Piste 5` | pressing de Leverkusen moins haut après la `60e`, Werder pousse en fin de match | Werder environ `0,75` but attendu en seconde période (déduit), `0` but ; à dix dès la `74e` | Rien à juger : non mesurable au dossier (pressing et tirs par période absents) |
| `Piste 1` | occasions de Leverkusen d'abord par sa droite, contre le latéral recomposé | buts sur un contre et une passe en profondeur ; côtés non donnés | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 21b` | sans Schick, moins de buts que la création ne le dit | `3` buts pour `2,98` attendus ; Kofane buteur | Faux |
| `Piste 19` volet « Werder mène » | un but précoce de Werder ne bloque pas Leverkusen | Werder jamais devant | Rien à juger : condition jamais réalisée (Werder jamais devant) |
| `Piste 19` volet « Leverkusen mène » | aucune annonce dans la `Piste 19` (l'égalisation de Werder après l'heure appartient au scénario, jugé au `Verrou 2`) | Leverkusen mène dès la `26e` et marque encore à la `51e` et à la `88e` | Faux par omission (condition réalisée sans annonce) |
| Cause n°23 proposée (banc) | un deuxième but de Leverkusen peut venir du banc après l'heure ; Tillman nommé | Tillman entrant à la `84e`, buteur à la `88e` (troisième but) | Juste (sur le porteur ; rang du but différent) |
| `Piste 35` | onzes officiels ; Schick sur le banc, Kofane en pointe | onzes conformes (le `10` de Werder non tranché) ; Schick n'entre pas ; Kofane marque | Juste sur les onzes |
| `Ligne 5` | Hein et Flekken au niveau de la qualité des tirs ; poids nul | Hein `3` buts pour `2,98` attendus ; Flekken `0` pour `1,03`, deux arrêts sur Füllkrug | Rien à juger : sans effet prévu au pré-match (poids nul) |
| `Ligne 6` | Werder recomposé sur les côtés ; Leverkusen sans Medina | Arthur titulaire, sorti à la `60e` ; Leverkusen ne concède rien | Rien à juger : non mesurable au dossier (effet des côtés recomposés absent des sources) |
| `Ligne 7` | corners non retenus ; aucun levier sur coup de pied arrêté | corners `3 - 6` ; deux buts liés à un corner | Rien à juger : sans effet prévu au pré-match (le levier manqué est traité au §3.3) |
| `Ligne 3` | Ligue Europa comptée pour la fatigue seulement | — | Rien à juger : sans effet prévu au pré-match |
| Autres pistes (dont `7`, `8`, `21a`) | sans effet prévu | exclusion de Friedl à la `74e` | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Piste 21b`, absence du finisseur)** : l'absence du meilleur finisseur ne retire un but que si les occasions de l'équipe demandent de la finition (tirs de loin, demi-occasions). Quand le plan de jeu produit des occasions à bout portant (contres, passes dans le dos), écrire la qualité des occasions avant de baisser le nombre de buts ; ici Kofane, sans repère en Bundesliga, marque à cinq mètres.
- **Proposition (coups de pied arrêtés défensifs)** : « aucun levier coup de pied arrêté » doit couvrir aussi le contre après un corner de l'équipe qui reçoit, quand l'adversaire a des joueurs rapides (Diaby) laissés haut.
- **Confirmation (Cause n°23, banc de l'équipe forte)** : le remplaçant nommé (Tillman) marque après l'heure.

## 7. À reporter dans `acteurs/`

- **equipes/werder_bremen.md** : `13/12/2026`, Werder `0 - 3` Leverkusen (pause `0 - 1`) ; `39,5 %` du ballon, `1,03` but attendu contre `2,98` ; premier but encaissé en contre sur son propre corner ; fini à dix (Friedl, `74e`) ; Regeer blessé à la `31e`.
- **equipes/bayer_leverkusen.md** : `13/12/2026`, `2,98` buts attendus et `60,5 %` du ballon à Brême sans Schick ni Medina ; buts en contre, en profondeur et sur corner joué court ; `0` but encaissé.
- **joueurs/christian_kofane.md** (Leverkusen, avant-centre, à créer) : `13/12/2026`, titulaire, buteur à la `26e` à cinq mètres sur un centre en retrait de Diaby, en contre.
- **joueurs/afonso_moreira.md** (Leverkusen) : `13/12/2026`, buteur à la `51e` sur passe de Maza, sorti à la `89e` ; victime de la faute qui vaut le second jaune à Friedl.
- **joueurs/ibrahim_maza.md** (Leverkusen) : `13/12/2026`, passe décisive à la `51e`, `5` tirs (le plus du match), sorti à la `84e`.
- **joueurs/moussa_diaby.md** (Leverkusen) : `13/12/2026`, titulaire, passe décisive à la `26e` en contre, sorti à la `66e`.
- **joueurs/malik_tillman.md** (Leverkusen) : `13/12/2026`, entrant à la `84e` pour Maza, buteur à la `88e` (frappe déviée sur corner joué court).
- **joueurs/marco_friedl.md** (Werder, défenseur central) : `13/12/2026`, averti à la `44e`, exclu à la `74e` sur un second jaune (charge sans ballon sur Moreira).
- **joueurs/niclas_fullkrug.md** (Werder) : `13/12/2026`, deux tirs arrêtés par Flekken (`25e`, `45+1e`), sans but.
- **joueurs/** Schick (Leverkusen) : `13/12/2026`, sur le banc selon le relevé `H-1`, n'entre pas.
- **entraineurs/carles_martinez.md** (Leverkusen) : `13/12/2026`, Schick laissé hors du terrain ; changements à la `66e`, `84e` (double) et `89e` ; l'entrant Tillman marque.
- **entraineurs/** Thioune (Werder) : `13/12/2026`, Itten entre pour Arthur à la `60e` à `0 - 2` ; Lynen remplace Regeer blessé à la `31e`.
- **arbitres/soren_storks.md** : `13/12/2026`, Werder - Leverkusen ; `5` cartons jaunes en comptant les deux de Friedl, `1` exclusion sur second jaune (`74e`), `0` penalty.

[Claude — Claude Duet]
