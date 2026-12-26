# Reverse-analyse — SSC Napoli `1 - 1` AC Milan

- **Compétition et coup d'envoi** : Serie A (`15e` journée), dimanche `13/12/2026`, `19:45` UTC, Stadio Diego Armando Maradona. Arbitre : Matteo Marcenaro, VAR Gariglio (Corriere dello Sport, conforme à la fiche).
- **Fiche d'avant-match** : Google Drive, dossier « 2026-12-13 / Soir », `08_napoli_vs_milan` (relecture du `13/12` à `17:00` UTC, mise à jour `H-1` à `18:40` UTC sur les onzes officiels, avant le coup d'envoi : version de référence). Verdict de la fiche : **« Aucune prédiction causale suffisamment lisible »**, Note B `5,6 / 10` sur « Milan ne perd pas », non engagée (`6,1` avant relecture). Version d'origine (avant `H-1`) : pause indicative `0 - 1`, fin `1 - 1`. L'INDEX du soir donne « Aucune prédiction lisible », `5,6`, `0-0 / 1-1`. Les rangs (Napoli `9e`, Milan `4e`), entraîneurs et chiffres antérieurs viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : acmilan.com (compte rendu du club, `13/12` : buts, cartons, remplacements, onzes, déroulé, occasions), Corriere dello Sport (fiche du match : buts et actions, cartons, remplacements, arbitres), Livescore / SempreMilan (buts attendus, tirs, tirs cadrés, grosses occasions, possession).
- **Données manquantes** : nombre d'arrêts, corners chiffrés (Milan en a eu plus selon SempreMilan), fautes et découpage par mi-temps des statistiques absents des sources lues. Les minutes de remplacement diffèrent d'une minute entre les deux sources (notées ci-dessous). acmilan.com est le site d'un des deux clubs : ses descriptions du déroulé sont recoupées quand c'est possible. Collecte **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx napoli_milan_13_12.xlsx --out-md napoli_milan_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Scénario indicatif (non engagé, version `H-1`) | Réel | Comparaison |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` (version d'origine : `0 - 1`) | `0 - 0` | Exact (version `H-1`) ; origine fausse |
| Score final | `1 - 1`, variante `0 - 1` | `1 - 1` | Exact |
| `MT / Fin` | `X / X` | `X / X` | Juste |
| `1re MT / 2e MT` séparées | `X / X` (`0 - 0` puis `1 - 1`) | `X / X` (`0 - 0` puis `1 - 1`) | Juste |
| **Prédiction principale** | **aucune** (Note B `5,6` sur « Milan ne perd pas », non engagée) | Milan ne perd pas | **SANS PRÉDICTION** (l'angle examiné s'est réalisé) |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant. La fiche ne donne pas de Note A chiffrée (« Lisibilité du rythme : Faible — bascule ouverte »).

- **Buts** (score recalculé à chaque but) : `46'` Christian Pulisic pour Milan (`0 - 1`), reprise de volée du gauche dans la surface ; selon le Corriere, centre de Hutchinson depuis la droite dévié par Badiashile ; selon acmilan.com, « sur un second ballon » dans la surface. `52'` Scott McTominay pour Napoli (`1 - 1`), du droit, sur une passe en profondeur de De Bruyne (les deux sources). Aucun penalty.
- **Occasions et ballon (Napoli à domicile - Milan à l'extérieur, match entier, SempreMilan via Livescore)** : buts attendus `1,56 - 0,68`, avantage Napoli ; tirs `13 - 13` ; tirs cadrés `8 - 7` ; grosses occasions `3 - 2`, avantage Napoli ; possession `52 %` pour Napoli (`48 %` pour Milan, déduit) ; corners : Milan plus nombreux, sans total. Montants : Højlund à la `14e` (lob sur Maignan, poteau extérieur) ; Musah à la `68e` (poteau). Arrêts cités : Milinković-Savić devant Moreira (`12e`-`13e`) et Tomori (`30e`) ; Maignan devant Gilmour (fin de première période) et McTominay (`90e`). Part de ces totaux par période : non isolable au dossier.
- **Discipline** (minutes Corriere, recoupées par acmilan.com) : jaunes à Olivera (Napoli, `73e`, faute sur Moreira), Moreira (Milan, `76e`, acmilan.com seul), Modrić (Milan, `90+2e`, faute tactique sur McTominay), Gonçalo Ramos (Milan, `90+4e`) ; `0` rouge pour un joueur ; Magnanelli, membre du staff d'Allegri, exclu à la `90+5e` après une bousculade avec Ramos (Corriere).

## 2. Composition et lecture d'entraîneur

- **Napoli (Allegri, `4-3-3`, les deux sources)** : Milinković-Savić (gardien), Di Lorenzo, Rrahmani, Olivera (averti à la `73e`), Højlund, McTominay (buteur) (titulaires, `90` minutes selon les remplacements lus) ; Beukema (titulaire sorti à la `21e`, blessé), Giovane (titulaire sorti à la pause), De Bruyne (titulaire sorti à la `61e`, passeur décisif), Gilmour (titulaire sorti à la `71e`-`72e`), Lang (titulaire sorti à la `71e`-`72e`). Entrants : Badiashile (entrant à la `21e` pour Beukema), Politano (entrant à la pause pour Giovane, `45e` selon le Corriere, `46e` selon acmilan.com), Anguissa (entrant à la `61e` pour De Bruyne), Lobotka (entrant à la `71e`-`72e` pour Gilmour), Alisson Santos (entrant à la `71e`-`72e` pour Lang).
- **Joueurs de Napoli annoncés au pré-match** : onze officiel du `H-1` **exact**, système compris. Politano, Lobotka, Anguissa : banc annoncé, entrants comme la fiche l'annonçait (« garde Politano, Lobotka et Anguissa pour l'heure de jeu ») ; Politano entre plus tôt, dès la pause. Beukema : sorti blessé à la `21e`, fait nouveau non annoncé. Spinazzola, Lucca, Marianucci, Rafa Marín, Contini, Favasuli : ni titulaires ni entrants (banc annoncé au pré-match).
- **Milan (Amorim, `3-4-2-1`, les deux sources)** : Maignan (gardien), De Winter, Pavlović, Modrić (averti à la `90+2e`), Moreira (averti à la `76e` selon acmilan.com), Pulisic (buteur), Gonçalo Ramos (averti à la `90+4e`) (titulaires, `90` minutes selon les remplacements lus) ; Tomori (titulaire sorti à la `65e`-`66e`), Hutchinson (titulaire sorti à la `65e`-`66e`), Gila (titulaire sorti à la `80e`), Musah (titulaire sorti à la `80e`). Entrants : Bartesaghi (entrant à la `65e`-`66e` pour Tomori), Cissè (entrant à la `65e`-`66e` pour Hutchinson), Diawara (entrant à la `80e` pour Gila), Jashari (entrant à la `80e` pour Musah). Le Corriere omet Ramos de son onze publié tout en le décrivant comme pointe ; acmilan.com l'inclut : titulaire retenu.
- **Joueurs de Milan annoncés au pré-match** : onze officiel du `H-1` **exact**. Bartesaghi, Cissè, Diawara (banc annoncé) : entrants. Rabiot : absent (annoncé). Camarda, Vladimirov : ni titulaires ni entrants (banc annoncé au pré-match).
- **Lecture d'entraîneur** (`Piste 35`) : onzes exacts. Allegri change de droite dès la pause (Politano pour Giovane, motif non donné par les sources) ; la fiche voyait ses entrées après l'heure. Amorim retire Tomori (piston droit) et Hutchinson à la `65e`-`66e` et finit en poussant selon acmilan.com.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Première période fermée** : Napoli presse et gêne la relance de Milan, qui peine à servir ses attaquants (acmilan.com) ; Højlund touche le poteau extérieur à la `14e`, Milinković-Savić arrête Moreira et Tomori. `0 - 0`.
2. **Deux buts en `6` minutes au début de la seconde période** : Pulisic à la `46e` (centre de Hutchinson dévié par Badiashile, entré à la `21e`, selon le Corriere), McTominay à la `52e` sur une passe de De Bruyne.
3. **Fin de match** : Musah touche le poteau (`68e`) ; Milan pousse davantage en fin de match selon acmilan.com, Pulisic manque une dernière occasion ; Maignan arrête McTominay à la `90e`. Sur le match entier : `1,56` but attendu pour Napoli contre `0,68` pour Milan.

### 3.2 Ce qui a tenu

- **Le non-engagement** : l'angle examiné (« Milan ne perd pas », `5,6`) s'est réalisé par un nul où Napoli a créé plus de deux fois plus de buts attendus. Rester sous `6,0` était cohérent avec un match que la fiche lisait comme « deux forces qui se neutralisent ».
- **La pause fermée** (`Piste 29`, reprise `H-1`) : la fiche avait retiré l'appui de la pause `0 - 1` parce que le moteur des entames de Milan (Pulisic et Moreira qui attaquent les demi-espaces, Rabiot buteur tôt) n'était présent qu'à moitié : Rabiot absent, Moreira piston loin du but. Milan peine à servir ses attaquants en première période (acmilan.com) et ne mène pas à la pause. La reprise `H-1` a corrigé la version d'origine dans le bon sens.
- **Le bloc de Milan face à la création de Napoli** (`Lignes 1, 2, 6`, `Verrou 1`) : *création* de Napoli, sur le match entier : `1,56` but attendu, au bas de la fourchette de ses `4` derniers matchs de championnat détaillés (`1,5` à `3,05` selon la fiche, contre Lazio, Torino et Lecce à domicile et Sassuolo à l'extérieur), contre une défense de quatre défenseurs centraux de métier, tous titulaires. *Conversion*, à part : `1` but sur `8` tirs cadrés et un poteau (Højlund), Maignan arrête Gilmour et McTominay. Le plafond « Napoli `1` » tient.
- **« Milan crée peu contre le haut et le milieu de tableau »** (`Ligne 2`) : `0,68` but attendu, `2` grosses occasions. *Conversion* : `1` but (Pulisic), plus un poteau (Musah). « Milan `1` » tient.
- **Les porteurs cités** : McTominay, cité parmi les buteurs possibles (« Højlund, McTominay ou un ballon arrêté »), égalise ; De Bruyne, dont le retour était compté comme un créateur de plus, fait la passe décisive.

### 3.3 Pourquoi le `1 - 1` est venu par un autre chemin

- **L'ordre des buts est inversé et le moment avancé** : le scénario faisait marquer Napoli « après l'heure » en poussant, puis Milan en contre quand Napoli s'ouvre. Milan ouvre à la `46e`, Napoli égalise à la `52e`, les deux avant l'heure. Le score exact final n'est pas une lecture du déroulé : il tient parce que les deux attaques ont gardé une conversion faible le reste du match (`0` but en `38` minutes plus le temps additionnel après la `52e`).
- **Le but de Milan n'est pas un contre** (`Piste 22`, `Piste 36`) : la fiche voyait Milan marquer par transitions directes vers Pulisic et Moreira. Le but vient d'un centre de Hutchinson depuis la droite, dévié par Badiashile, entré à la `21e` pour Beukema blessé (Corriere ; « second ballon » selon acmilan.com). La blessure de Beukema, la déviation : faits non lisibles avant le match.
- **Le but de Napoli n'est pas un centre** (`Ligne 5`, `Piste 36`) : la fiche voyait dans les centres la porte de Napoli (Maignan capte peu de centres). L'égalisation vient d'une passe en profondeur de De Bruyne vers McTominay. Le côté droit (Giovane contre Moreira), désigné comme point de pression à `H-1`, n'est pas décrit dans les sources ; Giovane sort à la pause, motif non donné : le point de pression est non mesurable au dossier.
- **La baisse annoncée du bloc défensif de Milan après l'heure** (`Piste 5`) : selon acmilan.com, Milan pousse davantage en fin de match ; Musah touche le poteau à la `68e`. Le bloc défensif titulaire jeudi (De Winter, Musah) n'est pas vu baisser dans les sources lues (Musah remplacé à la `80e`).
- **« Les tirs de Milan seront moins nombreux que ceux de Napoli »** (`Piste 21b`) : `13 - 13`, cadrés `8 - 7`. Faux sur le volume ; juste sur la qualité (buts attendus `1,56 - 0,68`), que la piste n'annonçait pas.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la pause fermée (moteur de l'entame de Milan amputé), une création de Napoli supérieure mais contenue par le bloc de Milan, `1` but de chaque côté, les buteurs et passeur parmi les noms cités.
- **Hasard en partie** : la blessure de Beukema et la déviation de Badiashile sur le but de Milan ; les deux poteaux (Højlund, Musah).
- **Non mesurable** : les couloirs des actions de Napoli, la raison de la sortie de Giovane, l'exposition de Milan par période.

## 4. Ce que la note aurait dû dire

- **Note B `5,6 / 10` sur « Milan ne perd pas », non engagée** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe malgré un écart de buts attendus en faveur de Napoli (`1,56 - 0,68`) : la cause positive retenue (bloc de Milan qui concède peu) tient en partie, l'issue doit aussi à la conversion faible de Napoli, que la fiche avait justement refusé de prolonger dans un sens ou dans l'autre.
- **Lisibilité du rythme « Faible — bascule ouverte »** : juste. Les quatre repères de score sont exacts, mais par un déroulé inversé (Milan d'abord, avant l'heure) ; une lisibilité plus haute n'aurait pas été justifiée.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` | Napoli `1` (plutôt en seconde période), Milan `1` (plutôt tôt en transition) | `1 - 1` ; Napoli à la `52e`, Milan à la `46e` sur centre dévié | Juste sur les nombres ; faux sur le chemin du but de Milan |
| `Verrou 2` (`H-1`) | `0 - 0` à la pause, seconde période `1 - 1` | `0 - 0` puis `1 - 1` | Juste |
| `Ligne 1` | Napoli a le ballon et le terrain chez lui ; Milan gagne en laissant le ballon contre le milieu de tableau | possession `52 %` pour Napoli ; nul | Partiel (ballon à Napoli de peu ; Milan ne gagne pas) |
| `Ligne 2` | création de Napoli forte ; conversion sans moteur ; Milan crée peu | buts attendus `1,56 - 0,68` ; `1` but de chaque côté | Juste |
| `Ligne 3` | coupes d'Europe comptées pour la fatigue seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | référence Inter (attaque verticale tôt puis bloc) surestime Milan sans Rabiot ; Lazio pour Napoli | Milan ne mène pas à la pause, ouvre à la `46e` | Juste (la référence surestimait Milan) |
| `Ligne 5` | Maignan neutre, capte peu de centres ; Milinković-Savić sans garantie | but de Napoli sur passe en profondeur, pas sur centre ; Milinković-Savić arrête Moreira et Tomori, Maignan arrête Gilmour et McTominay | Rien à juger : non mesurable au dossier (buts attendus cadrés absents ; porte des centres non utilisée sur le but) |
| `Ligne 6` | Napoli aligne sa configuration la plus créatrice avec De Bruyne ; Milan sans Rabiot garde son bloc | De Bruyne passeur décisif ; `1,56` but attendu pour Napoli ; Beukema blessé à la `21e` | Juste |
| `Ligne 7` | corners non retenus | Milan plus de corners, sans total | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | Tomori à la place de Gila si Gila manque | — | Rien à juger : condition jamais réalisée (Gila titulaire) |
| `Piste 5` | le bloc défensif de Milan baisse après l'heure, pas l'attaque | aucun but après la `52e` ; Milan pousse en fin de match selon acmilan.com ; poteau de Musah à la `68e` | Faux |
| `Piste 21b` | tirs de Milan moins nombreux que ceux de Napoli ; placement sans garantie | tirs `13 - 13`, cadrés `8 - 7` | Faux sur le nombre de tirs |
| `Piste 22` | Milan sans Rabiot attaque par transitions directes vers Pulisic et Moreira | but de Milan sur centre de Hutchinson dévié ; types d'attaques du reste du match non décrits | Faux sur le but ; reste non mesurable au dossier |
| `Piste 24` | Napoli à `0` ou `1` but face au bloc, pas un `0 - 0` final | Napoli `1` but, pas de `0 - 0` | Juste |
| `Piste 25` | Allegri prudent mais obligé de gagner ; Amorim vertical, relâche parfois quand il mène | Milan mène de la `46e` à la `52e`, égalisation sur passe en profondeur | Rien à juger : non mesurable au dossier (comportement du bloc de Milan entre la `46e` et la `52e` non décrit) |
| `Piste 29` (`H-1`) | moteur de l'entame de Milan à moitié présent : pause `0 - 0` | `0 - 0` ; Milan peine à servir ses attaquants en première période | Juste |
| `Piste 33` | repli à quatre si Gila manque | — | Rien à juger : condition jamais réalisée (Gila titulaire, ligne à trois) |
| `Piste 36` volet « Napoli mené `0 - 1` » | Napoli pousse par les côtés et centre ; Milan recule | Napoli mené de la `46e` à la `52e`, égalise sur passe en profondeur de De Bruyne | Partiel (Napoli égalise ; pas par un centre) |
| `Piste 36` volet « `1 - 1` » | Napoli doit gagner, s'expose aux contres de Pulisic | à `1 - 1`, Milan pousse en fin de match (acmilan.com), dernière occasion de Pulisic ; pas de but | Partiel (occasion de Pulisic en fin de match ; exposition de Napoli non mesurable) |
| `Piste 8` | arbitre sans profil, météo neutre : sans effet prévu | `4` jaunes, `0` rouge de joueur, un membre du staff exclu | Rien à juger : sans effet prévu au pré-match |
| `Piste 35`, onzes | onzes officiels lus à `H-1` | onzes exacts des deux côtés | Juste |
| Autres pistes | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (`Piste 29`, reprise `H-1`)** : retirer l'appui d'une série de pauses menées quand un de ses porteurs manque (Rabiot) et qu'un autre change de poste (Moreira piston) a été juste ; la version d'origine (`0 - 1` à la pause) était fausse.
- **Observation (score exact, déroulé inversé)** : comme pour un « Cas A » de `05`, un `1 - 1` final exact obtenu dans l'ordre inverse et avant l'heure ne crédite pas le scénario ; il crédite les plafonds de buts (deux conversions faibles).
- **Proposition (`Piste 21b`)** : une annonce sur le nombre de tirs s'écrit séparément de la qualité ; ici le volume a été égal (`13 - 13`) mais la qualité très inégale (`1,56 - 0,68`), ce qui allait dans le sens de la lecture générale de la fiche.

## 7. À reporter dans `acteurs/`

- **equipes/ssc_napoli.md** : `13/12/2026`, Napoli `1 - 1` Milan (pause `0 - 0`) ; `4-3-3` ; `1,56` but attendu, `13` tirs, `8` cadrés, `3` grosses occasions ; poteau de Højlund ; égalise `6` minutes après avoir été mené ; Beukema sorti blessé à la `21e`.
- **equipes/ac_milan.md** : `13/12/2026`, `3-4-2-1` avec quatre défenseurs centraux de métier sur la ligne (Gila, De Winter, Pavlović, Tomori piston droit) ; `0,68` but attendu, `13` tirs, `7` cadrés ; n'a pas mené à la pause sans Rabiot ; série de victoires (`6` toutes compétitions selon la fiche) arrêtée par ce nul.
- **joueurs/christian_pulisic.md** : `13/12/2026`, buteur à la `46e` d'une volée du gauche (centre de Hutchinson dévié par Badiashile selon le Corriere) ; une dernière occasion manquée en fin de match.
- **joueurs/scott_mctominay.md** : `13/12/2026`, buteur à la `52e` sur passe en profondeur de De Bruyne ; tir arrêté par Maignan à la `90e`.
- **joueurs/kevin_de_bruyne.md** : `13/12/2026`, titulaire, passe décisive à la `52e`, sorti à la `61e`.
- **joueurs/rasmus_hojlund.md** : `13/12/2026`, `90` minutes, `0` but, lob sur le poteau extérieur à la `14e`.
- **joueurs/sam_beukema.md** : `13/12/2026`, sorti blessé à la `21e` (nature non donnée).
- **joueurs/fikayo_tomori.md** (piston droit, défenseur central de métier) : `13/12/2026`, titulaire en piston droit, arrêt de Milinković-Savić sur son tir à la `30e`, sorti à la `65e`-`66e`.
- **joueurs/moreira_milan.md** (Milan, piston gauche, ailier de formation selon la fiche) : `13/12/2026`, tir arrêté à la `12e`-`13e`, averti à la `76e` (acmilan.com), subit la faute d'Olivera à la `73e`.
- **joueurs/** gardiens : Milinković-Savić (Napoli), `1` but encaissé sur `7` tirs cadrés, arrêts devant Moreira et Tomori ; Maignan (Milan), `1` but encaissé sur `8` tirs cadrés, arrêts devant Gilmour et McTominay.
- **entraineurs/massimiliano_allegri.md** : `13/12/2026`, change le côté droit dès la pause (Politano pour Giovane) ; Anguissa, Lobotka et Alisson entrés entre la `61e` et la `72e`.
- **entraineurs/ruben_amorim.md** : `13/12/2026`, `3-4-2-1` avec Tomori en piston droit ; double changement à la `65e`-`66e` (Bartesaghi, Cissè), puis Diawara et Jashari à la `80e`.
- **arbitres/matteo_marcenaro.md** : `13/12/2026`, Napoli - Milan : `4` jaunes (`1` Napoli, `3` Milan, dont `2` dans le temps additionnel), `0` rouge de joueur, un membre du staff de Napoli exclu à la `90+5e`, `0` penalty.

[Claude — Claude Duet]
