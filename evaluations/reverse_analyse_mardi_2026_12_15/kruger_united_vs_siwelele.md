# Reverse-analyse — Kruger United `1 - 1` Siwelele

- **Compétition et coup d'envoi** : Premier Soccer League sud-africaine (`13e` journée), mardi `15/12/2026`, `17:30` UTC. Stade : KaNyamazane Stadium selon statshub, Sofascore, starting11 et le compte rendu SuperSport repris par headtopics ; 365scores écrit Mbombela Stadium (la fiche laissait le stade non tranché). Arbitre : Siyabulela Qunta (statshub, 365scores).
- **Fiche d'avant-match** : Google Doc `06_kruger_united_vs_siwelele` (dossier Drive « 2026-12-15 »), écrite selon son texte le `15/12` vers `00:10` UTC, relue le `14/12` à `23:58` UTC, onzes **probables**. La copie Drive date du `15/12` à `18:09` UTC (après le coup d'envoi), mais son contenu est daté d'avant le match et annonce une reprise `H-1` ; **aucune reprise `H-1` trouvée** dans le dossier. Les rangs, entraîneurs, chiffres antérieurs et noms des joueurs annoncés viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : 365scores (date, pause, score, buteurs, onzes et remplaçants, possession, tirs, tirs cadrés, grosses occasions, corners, arrêts), Sofascore (pause, buteurs, passeurs, deux cartons jaunes et leur motif, minutes des changements), livescore (pause, buteurs, passeurs, cartons), starting11 (systèmes `3-4-3` et `4-2-3-1`, onzes), statshub et Flashscore (date et score), SABC Sport et SB News (`1 - 1`, « Siwelele missed several opportunities to claim victory »), compte rendu SuperSport repris par headtopics (occasions de la première demi-heure, gardien de Kruger). Le titre d'un article de qncnews (« Pule Earns Siwelele A Point After Sibiya Header For Kruger ») a été lu dans les résultats de recherche ; la page elle-même n'a pas pu être ouverte.
- **Données manquantes** : buts attendus ; paires entrant-sortant (Sofascore donne les minutes `46e`, `57e` deux fois, `66e`, `68e`, `80e` deux fois, `88e` deux fois et `90+3e` sans dire qui entre et qui sort ; starting11 met des minutes non libellées à côté de certains noms) ; type d'action des deux buts (hormis la tête de Sibiya, connue par un titre) ; côté des actions ; découpage par mi-temps des statistiques. Le bas du bloc statistique de 365scores est mal aligné (fautes, cartons, changements) : seules les lignes possession, tirs, tirs cadrés, grosses occasions, corners, hors-jeu et arrêts sont retenues ici. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx kruger_siwelele_15_12.xlsx --out-md kruger_siwelele_15_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (Siwelele devant) | `1 - 0` (Kruger devant) | Raté |
| Score final | `1 - 1` (central), variantes `1 - 2` et `1 - 0` | `1 - 1` | **Exact** |
| `MT / Fin` | `V2 / X` | `V1 / X` | Raté |
| `1re MT / 2e MT` séparées | `V2 / V1` (`0 - 1` puis `1 - 0`) | `V1 / V2` (`1 - 0` puis `0 - 1`) | Raté |
| **Prédiction principale : au moins `2` buts dans le match** | Note B `7,4 / 10` | `2` buts | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `27'` Sipho Sibiya pour Kruger, passe décisive d'Asekho Tiwani (Sofascore, livescore ; 365scores nomme Tiwani dans la même ligne), `1 - 0` ; de la tête selon le titre qncnews ; aucune source lue ne dit si l'action vient d'un centre dans le jeu, d'un coup franc ou d'un corner : origine **non tranchée**. `70'` Maliele Vincent Pule pour Siwelele, passe décisive de J. Clifford, entrant (Sofascore, livescore), `1 - 1` ; action non décrite : origine **non tranchée**. Aucun penalty indiqué par les sources lues.
- **Occasions et ballon (Kruger à domicile - Siwelele à l'extérieur, match entier, 365scores)** : possession `47 % - 53 %`, avantage Siwelele ; tirs `14 - 12`, avantage Kruger ; tirs cadrés `4 - 7`, avantage Siwelele ; grosses occasions `0 - 2`, avantage Siwelele (dont `1` manquée par Siwelele) ; un montant touché par Siwelele ; arrêts des gardiens `6 - 3` (le gardien de Kruger en fait `6`, celui de Siwelele `3`, ce qui recoupe `7` tirs cadrés de Siwelele moins `1` but et `4` de Kruger moins `1` but) ; corners `2 - 0`, avantage Kruger ; hors-jeu `1 - 3`. Buts attendus : absents des sources lues. Part de ces totaux avant et après le but de la `27e` : non isolable au dossier.
- **Récit de presse** (SuperSport via headtopics) : coup franc de Tiwani à `35` mètres au-dessus dès la première minute, plusieurs occasions de Kruger jusqu'à la `20e` (Kapinga, Makhubu), puis Pule et Saile obligent le gardien de Kruger, Philasande Manqele, à intervenir « on a couple of occasions » en première mi-temps. SABC Sport et SB News : Siwelele a manqué plusieurs occasions de gagner.
- **Discipline** : `2` cartons jaunes selon Sofascore et livescore : Mokhuoane (Siwelele) à la `35e` pour contestation, Mohamme (Kruger) à la `76e` pour faute ; `0` rouge (365scores). Fautes : non retenues (ligne de 365scores mal alignée).

## 2. Composition et lecture d'entraîneur

- **Kruger United (Abraham Mongoya, `3-4-3` selon starting11)**, titulaires selon 365scores et starting11 : Manqele (gardien), Sibiya, Mukumela, Mohamme (défense à trois selon starting11), Malatjie, Matima, Konqobe, Tiwani, Kapinga, Makhubu, Ngema. Remplaçants listés par 365scores : Makhubela, Mngonyama, Mpothwe, Khetukuthula Ndlovu, Mlungisi Zwane, Dandjinou, Langelihle Ndlovu, Saralina, Thwala. Qui est entré et qui est sorti : **non tranché** (minutes des changements connues, paires non lues ; starting11 place des minutes non libellées à côté de Makhubu `66'`, Malatjie et Konqobe `80'` ; Sofascore cite Mukumela à la `90+3e` dans la liste des changements, sens non donné).
- **Joueurs de Kruger annoncés au pré-match** (onze probable : Dandjinou ; Ndlela, Sibiya, Saralina ; Mukumela, Konqobe, Matima, Tiwani ; Makhubela, Makhubu, Ngema) :
  - Dandjinou, gardien annoncé : sur la liste des remplaçants, entrée non relevée (paires non lues) ; **Manqele**, non cité par la fiche, titulaire. **Écart**.
  - Ndlela, défenseur annoncé : absent des deux listes de 365scores. **Écart**.
  - Saralina, défenseur annoncé : sur la liste des remplaçants, entrée non tranchée. **Écart**.
  - Sibiya : titulaire, buteur à la `27e`, au centre de la défense à trois selon starting11 (poste exact non confirmé par une deuxième source).
  - Mukumela, piston droit annoncé : titulaire, placé dans la défense à trois par starting11 (poste réel non confirmé).
  - Konqobe, Matima, Tiwani, Makhubu, Ngema : titulaires, conformes. Tiwani passeur du premier but.
  - Makhubela, attaquant annoncé : sur la liste des remplaçants, entrée non tranchée. **Écart**.
  - Malatjie, annoncé absent (blessé le `28/11`, absent le `05/12`) : **titulaire**. **Écart**.
  - Seedat, statut inconnu au pré-match : absent des deux listes de 365scores.
  - Mohamme et Kapinga, annoncés sur le banc : **titulaires**. **Écarts**.
  - Kh. Ndlovu et Mlungisi Zwane, entrants productifs annoncés : sur la liste des remplaçants, entrée non tranchée.
- **Siwelele (Godfrey Mosoetsa, `4-2-3-1` selon starting11)**, titulaires selon 365scores et starting11 : February (gardien), Mfolozi, Sesane, Ngcobo, Baliti, Letshedi, Mokhuoane, Potsane, Mazibuko, Saile, Pule. Remplaçants listés par 365scores : Lepasa, Clifford, Jeza, Kobedi, Lekalakala, Mthombeni, Issah, Khonyane, Lupalule. **Clifford** est entrant (passeur à la `70e`), minute d'entrée non tranchée. starting11 place `57'` à côté de Mokhuoane et de Mazibuko (marquage non libellé, non confirmé).
- **Joueurs de Siwelele annoncés au pré-match** : le onze probable est **conforme joueur pour joueur**, y compris **Potsane**, annoncé « incertain, plus probablement absent » : **titulaire**. Jeza, remplaçant naturel annoncé de Potsane : sur la liste des remplaçants, entrée non tranchée. Pule titulaire et buteur, Saile titulaire. Système `4-2-3-1` conforme.
- **Lecture d'entraîneur** (`Piste 35`) : côté Siwelele, lecture juste (onze et système). Côté Kruger, système juste (`3-4-3`), mais quatre écarts dans le onze (gardien, deux défenseurs, un attaquant) et trois joueurs alignés que la fiche ne mettait pas dans le onze. Le premier changement « à la `46e` » de Mongoya ne se juge pas : Sofascore relève un changement à la `46e` sans dire de quel camp.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Kruger commence fort** (récit SuperSport) : coup franc de Tiwani dès la `1re` minute, occasions de Kapinga et Makhubu jusqu'à la `20e`. Kapinga, titulaire non annoncé, fait partie des joueurs nommés.
2. **Sibiya ouvre le score à la `27e`** sur une passe de Tiwani, de la tête selon un titre de presse : le défenseur central que la fiche désignait comme menace sur les centres marque.
3. **Siwelele revient dans le match avant la pause** (récit SuperSport) : Pule et Saile obligent Manqele à intervenir.
4. **Pule égalise à la `70e`**, servi par Clifford, entré en cours de match. Sur le match entier, Siwelele cadre `7` tirs contre `4` à Kruger et se crée les `2` grosses occasions du match ; Manqele fait `6` arrêts. La part de cette domination après le but de la `27e` (Kruger alors devant) est non isolable au dossier.

### 3.2 Ce qui a tenu

- **« Au moins `2` buts »** (`Note B`) : la fiche voulait un événement qui « passe par deux chemins » et ne dépend pas d'une seule conversion. Le chemin réalisé est le premier : un but de chaque équipe. *Création*, sur le match entier : `14` tirs dont `4` cadrés pour Kruger, `12` tirs dont `7` cadrés et `2` grosses occasions pour Siwelele. *Conversion*, à part : Kruger marque `1` fois sur `4` tirs cadrés, par son défenseur central ; Siwelele `1` fois sur `7` tirs cadrés, par Pule. La prédiction passe à la limite (`2` buts), et le second but n'arrive qu'à la `70e`.
- **La valeur centrale de chaque équipe** (`Verrou 1`, Kruger `1`, Siwelele `1`, plancher `0` et plafond `2` chacune selon la fiche) : exacte. Le pourquoi écrit pour Siwelele (« Kruger n'a gardé sa cage inviolée dans aucune réception ») se prolonge : septième réception sur sept où Kruger encaisse. Le moteur précis écrit (encaisse avant la pause à domicile) ne s'est pas produit : le but arrive à la `70e` (voir 3.3).
- **Les porteurs de la conversion** (`Pistes 12 et 21b`) : la fiche écrivait que la finition de Kruger reposait « sur des entrants et un défenseur » (Sibiya `+0,3`) et celle de Siwelele sur Pule. Les deux buts viennent de Sibiya et de Pule ; Ngema (`-0,9` selon la fiche) titulaire, ne marque pas.
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : la porte `ET` était déclarée non remplie parce que Kruger n'avait jamais été à `0 - 0` à la pause à domicile. Il y a bien un but avant la pause, mais pour Kruger et pas contre lui.

### 3.3 Pourquoi `1 - 0` à la pause au lieu de `0 - 1`, et pourquoi le chemin est inversé

- **Un score final exact par un chemin opposé** (Cas A de `05`) : le `1 - 1` est obtenu par le déroulé inverse de celui écrit (Kruger ouvre, Siwelele égalise). Ce n'est pas une maîtrise du scénario.
- **Le but encaissé avant la pause par Kruger n'est pas venu** (`Ligne 1`, `Verrou 2`) : la fiche plaçait le but de Siwelele avant la pause parce que Kruger avait encaissé avant la pause dans ses `6` réceptions, « à quatre comme à trois derrière ». Le moteur écrit était une défense de promu qui change de système et de gardien. Or, dans le match, ce n'était ni la défense ni le gardien annoncés : Manqele au lieu de Dandjinou, et une défense à trois où Mukumela et Mohamme remplacent Ndlela et Saralina (selon starting11). La fiche avait elle-même noté la limite (« Siwelele crée peu avant la pause à l'extérieur ») ; ce match ne permet pas de dire laquelle des deux causes a joué, faute de statistiques de première mi-temps (non isolable au dossier).
- **La création de Siwelele a été sous-estimée, et sa condition était fausse** (`Ligne 6`, cause à `-0,5` de la Note B) : la fiche écrivait la note avec « Potsane probablement absent », ce qui « affaiblit une attaque extérieure déjà peu créatrice ». Potsane a débuté, comme tout le onze probable de Siwelele. La fiche avait prévu ce cas dans ses conditions `H-1` (« si Potsane débute, la création de Siwelele remonte : la prédiction reste, la note peut monter un peu ») ; aucune reprise `H-1` n'a été faite. Sur le match entier, Siwelele cadre plus que Kruger (`7` contre `4`) et se crée seul les grosses occasions (`2` contre `0`). Le rôle propre de Potsane n'est pas mesurable au dossier (aucune action ne le nomme).
- **« Kruger aura le ballon »** (section `C`) : faux sur le match entier (`47 %`). Kruger a mené de la `27e` à la `70e` ; la part de la possession de Siwelele due à l'état du score est non isolable au dossier.
- **Le volet « Kruger mène » n'était pas écrit** (`Pistes 19 et 36`) : la fiche n'annonçait que « Kruger mené » et « Siwelele mène ». C'est le seul état du score qui s'est réalisé, pendant `43` minutes, et Kruger y a concédé l'égalisation. L'omission vient du scénario central (Siwelele ouvre), qui a fait écrire les volets d'un seul côté.
- **Les corners** (`Ligne 7`, observation) : la fiche donnait à Kruger `6,2` corners par réception ; il en obtient `2` (contre `0` à Siwelele). Sans prédiction, sans effet sur la note.
- **La lecture du onze de Kruger** (`Piste 35`) : gardien, deux défenseurs et un attaquant différents, trois titulaires non annoncés. Le onze probable venait du match du `05/12` ; chez un promu qui « a changé souvent de système », selon la fiche, ce report était fragile.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : un match à au moins deux buts entre deux défenses faibles, un but de chaque côté, les buteurs (Sibiya, Pule) parmi les porteurs nommés.
- **Lisible à `H-1`** : la titularisation de Potsane, prévue comme condition de reprise par la fiche elle-même.
- **Non tranché** : l'origine des deux buts (coup de pied arrêté ou jeu courant), la part de l'état du score dans la domination de Siwelele, l'effet du changement de gardien chez Kruger.

## 4. Ce que la note aurait dû dire

- **Note B `7,4 / 10` sur « au moins `2` buts »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe sans marge (`2` buts) et le second but tombe à la `70e`. La plus grosse cause négative (`-0,5`, attaque de Siwelele faible et sans Potsane) reposait sur une condition qui ne s'est pas réalisée ; à `H-1`, avec Potsane titulaire, la fiche aurait dû la réduire comme elle l'avait écrit, ce qui aurait remonté la note, sans changer la prédiction.
- **Note A `3,5 / 10`** : juste. Le score exact est tombé par un chemin opposé, ce qui confirme une faible lisibilité du déroulé.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` (valeur centrale) | Kruger `1` (plancher `0`, plafond `2`), Siwelele `1` (plancher `0`, plafond `2`) | `1 - 1` | Juste |
| `Verrou 2` (scénario) | Siwelele marque avant la pause, Kruger égalise après | Kruger ouvre à la `27e`, Siwelele égalise à la `70e` | Faux |
| `Ligne 1` | Kruger encaisse à domicile, et avant la pause dans ses `6` réceptions ; vainqueur neutre | Kruger encaisse `1` but, à la `70e` ; nul | Partiel (encaisse : juste ; avant la pause : faux, avec un gardien et une défense non annoncés) |
| `Ligne 2` | neutre | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloisonnement des coupes | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | Kruger crée contre ce profil ; Siwelele concède dehors | tirs `14 - 12`, mais cadrés `4 - 7` et grosses occasions `0 - 2` (Kruger - Siwelele) | Faux (Siwelele crée plus dangereusement ; part de l'état du score non isolable) |
| `Ligne 5`, gardiens | Dandjinou neutre, February irrégulier | Dandjinou sur le banc, Manqele titulaire (`6` arrêts) ; February titulaire (`3` arrêts) | Rien à juger : condition jamais réalisée (Dandjinou non titulaire) |
| `Ligne 5`, finition de Pule | surrégime sans moteur, sans poids | Pule marque à la `70e` | Rien à juger : sans effet prévu au pré-match (aucun poids donné ; but jugé à la `Piste 21b`) |
| `Ligne 6` | Potsane probablement absent, attaque de Siwelele affaiblie | Potsane titulaire ; Siwelele cadre `7` tirs | Faux (condition contraire réalisée) |
| `Ligne 7` | corners non retenus comme prédiction | corners `2 - 0` (Kruger - Siwelele) | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | défense à trois neuve de Kruger, peut encaisser surtout après l'heure | encaisse à la `70e`, mais avec un autre trio (Mukumela, Mohamme au lieu de Ndlela, Saralina) | Partiel (fait réalisé, défense annoncée non alignée) |
| `Piste 5` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 12 et 21b` | finition de Kruger par un défenseur ou des entrants, de Siwelele par Pule ; pas de finisseur fiable | buts de Sibiya (défenseur) et de Pule ; Ngema muet | Juste |
| `Piste 13` | Kruger encaisse après la pause s'il est mené | Kruger jamais mené | Rien à juger : condition jamais réalisée (Kruger mené à la pause) |
| `Piste 19/36` volet « Kruger mené » | ne revient pas et encaisse encore | Kruger jamais mené | Rien à juger : condition jamais réalisée (Kruger mené) |
| `Piste 19/36` volet « Siwelele mène » | second but de Siwelele plutôt qu'un retour, bloc bas | Siwelele jamais devant | Rien à juger : condition jamais réalisée (Siwelele devant) |
| `Piste 29` | `0 - 0` à la pause refusé, pause avec un but | `1 - 0` à la pause | Juste (but de Kruger, pas de Siwelele : sens jugé au `Verrou 2`) |
| `Piste 31` | voie de but de Kruger par centre ou coup de pied arrêté vers February ; poids modéré | but de la tête du défenseur Sibiya (titre qncnews), passe de Tiwani ; type d'action non décrit | Rien à juger : non mesurable au dossier (origine de l'action absente des sources lues) |
| `Piste 32` | sans effet prévu au-delà de la `Ligne 7` | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 35`, onzes | onzes probables des deux équipes | Siwelele conforme ; Kruger : Manqele, Malatjie, Mohamme, Kapinga titulaires, Dandjinou, Ndlela, Saralina, Makhubela non titulaires | Faux (côté Kruger) ; juste (côté Siwelele) |
| `Piste 35`, premier changement de Mongoya | souvent à la `46e`, avec Kh. Ndlovu et Zwane | changement à la `46e` sans camp ; paires non lues | Rien à juger : non mesurable au dossier (paires entrant-sortant absentes) |
| Section `C` (ballon) | Kruger aura le ballon | `47 %` pour Kruger sur le match entier | Faux |
| `Piste 7` | éteinte (Mosoetsa en place depuis plus de `3` matchs) | — | Rien à juger : non activée au pré-match |
| `Pistes 2, 6, 8, 11, 14, 16, 17, 18, 20, 21a, 22 à 28, 30, 33, 34` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (reprise `H-1`)** : la fiche avait écrit la bonne condition de reprise (titularisation de Potsane) et la reprise n'a pas eu lieu. Quand une cause de la Note B repose sur un joueur « incertain », la reprise `H-1` doit être faite ou, à défaut, la cause doit être écrite à poids réduit dès l'avant-match.
- **Proposition (onze probable d'un promu)** : chez une équipe qui change souvent de système et de gardien, reporter le dernier onze comme onze probable est fragile ; ici quatre écarts côté Kruger, dont le gardien. Une cause qui porte sur « le même gardien, la même défense » ne garde son poids que si la feuille officielle le confirme.
- **Proposition (`Piste 19/36`, volets des deux côtés)** : écrire aussi le volet de l'équipe qui n'ouvre pas le score dans le scénario central (« si Kruger mène »), car c'est souvent celui qui se réalise quand le scénario s'inverse.
- **Confirmation (Cause n°3, création contre conversion)** : Kruger tire `14` fois pour `4` tirs cadrés et `0` grosse occasion ; son but vient d'un défenseur central sur une passe de Tiwani, pas d'un attaquant.

## 7. À reporter dans `acteurs/`

- **equipes/kruger_united.md** (à créer) : `15/12/2026`, Kruger `1 - 1` Siwelele (pause `1 - 0`), KaNyamazane ; première réception où Kruger n'encaisse pas avant la pause (but encaissé à la `70e`), septième réception de suite où il encaisse ; `3-4-3` (starting11) avec Sibiya, Mukumela, Mohamme derrière et Manqele au but ; sur le match entier, `47 %` du ballon, tirs `14 - 12`, cadrés `4 - 7`, grosses occasions `0 - 2`, corners `2 - 0` (Kruger - Siwelele, 365scores).
- **equipes/siwelele.md** : `15/12/2026`, deuxième point pris à l'extérieur cette saison, après le `0 - 0` de Sekhukhune selon la fiche ; onze identique au `08/12` (Potsane revenu) ; `7` tirs cadrés et `2` grosses occasions à l'extérieur contre un adversaire du bas de tableau (365scores).
- **joueurs/sipho_sibiya.md** (Kruger, défenseur central, à créer) : `15/12/2026`, titulaire, buteur à la `27e` sur une passe de Tiwani, de la tête selon un titre de presse ; deuxième but de défenseur après celui de Chippa cité par la fiche.
- **joueurs/asekho_tiwani.md** (Kruger, à créer) : `15/12/2026`, titulaire, passeur à la `27e`, tireur des coups francs (coup franc à `35` mètres à la `1re` minute, SuperSport).
- **joueurs/vincent_pule.md** (Siwelele, attaquant, à créer) : `15/12/2026`, titulaire, buteur à la `70e` sur une passe de Clifford.
- **joueurs/tebogo_potsane.md** : `15/12/2026`, titulaire contre Kruger, six jours après la blessure signalée le `09/12` ; minute de sortie non tranchée.
- **joueurs/philasande_manqele.md** (Kruger, gardien, à créer) : `15/12/2026`, titulaire à la place de Dandjinou (sur le banc), `6` arrêts (365scores).
- **joueurs/boitumelo_malatjie.md** (Kruger, à créer) : `15/12/2026`, titulaire après son absence du `05/12`.
- **joueurs/relebogile_mokhuoane.md** (Siwelele) : `15/12/2026`, averti à la `35e` pour contestation (Sofascore).
- **joueurs/katlego_mohamme.md** (Kruger) : `15/12/2026`, titulaire, averti à la `76e` pour faute (Sofascore).
- **joueurs/j_clifford.md** (Siwelele) : `15/12/2026`, entrant, passeur à la `70e` ; minute d'entrée non tranchée.
- **entraineurs/abraham_mongoya.md** (à créer) : `15/12/2026`, `3-4-3` maintenu, mais gardien changé (Manqele pour Dandjinou) et défense recomposée ; Kapinga, Malatjie, Mohamme titulaires.
- **entraineurs/godfrey_mosoetsa.md** : `15/12/2026`, même onze et même `4-2-3-1` que le `08/12` ; un entrant (Clifford) donne l'égalisation.
- **arbitres/siyabulela_qunta.md** (à créer) : `15/12/2026`, Kruger - Siwelele ; `2` jaunes (contestation `35e`, faute `76e`), `0` rouge, aucun penalty indiqué.

[Claude — Claude Duet]
