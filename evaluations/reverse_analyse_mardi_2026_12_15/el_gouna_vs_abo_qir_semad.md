# Reverse-analyse — El Gouna FC `1 - 1` Abo Qir Semad

- **Compétition et coup d'envoi** : Premier League égyptienne (`11e` journée selon la fiche d'avant-match), mardi `15/12/2026`, `15:00` UTC.
- **Fiche d'avant-match** : chat principal, `analyses_football/2026-12-15/02_el_gouna_vs_abo_qir_semad.md` (onzes probables, aucune reprise `H-1` trouvée). Les rangs, entraîneurs et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `15/12` vers `18:15` UTC) : BeSoccer (pause, buts, penalty, cartons, remplacements, tirs, arrêts, possession, corners, fautes, systèmes), soccerstats.com (buts et minutes, recoupés), statshub.com (score final, recoupé). Aucun compte rendu de presse trouvé.
- **Données manquantes** : buts attendus, grosses occasions et découpage par mi-temps des statistiques absents des sources lues. La feuille n'est pas marquée explicitement : les titulaires ci-dessous sont **déduits** de la page BeSoccer (joueurs sans mention de remplacement) et les paires entrant-sortant de l'ordre des événements ; les deux sont à confirmer. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx el_gouna_abo_qir_15_12.xlsx --out-md el_gouna_abo_qir_15_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `1 - 0` (El Gouna devant) | Raté |
| Score final | `1 - 1` (central), variante `0 - 1` | `1 - 1` | **Exact** |
| `MT / Fin` | `X / X` | `V1 / X` | Raté |
| `1re MT / 2e MT` séparées | `X / X` (`0 - 0` puis `1 - 1`) | `V1 / V2` (`1 - 0` puis `0 - 1`) | Raté |
| **Prédiction principale : au plus `3` buts dans le match** | Note B `7,5 / 10` | `2` buts | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `14'` Nour El Sayed pour El Gouna, sur **penalty** (`1 - 0`) ; `90+8'` Ziad Farag pour Abo Qir Semad, entrant à la `46e` pour Milad (`1 - 1`). Selon BeSoccer, la faute est commise par Mohamed Alaa sur Ahmed Belia à la `11e`, le penalty accordé à la `12e` ; Mohamed Alaa est averti à la `13e`. Ce qui précède la faute (côté, type d'action) n'est pas décrit dans les sources lues : la part de hasard du penalty reste **non tranchée**. L'action du but de Farag n'est pas décrite : origine non tranchée.
- **Occasions et ballon (El Gouna à domicile - Abo Qir à l'extérieur, match entier)** : possession `30 % - 70 %`, avantage Abo Qir ; tirs `9 - 22`, avantage Abo Qir (dont `3` cadrés, `12` non cadrés et `7` contrés pour Abo Qir) ; arrêts des gardiens `2 - 4` (le gardien d'El Gouna `2`, celui d'Abo Qir `4`) ; corners `2 - 4`, avantage Abo Qir ; hors-jeu `0 - 1`. Part de ces totaux après le penalty de la `14e` : non isolable au dossier. Buts attendus et grosses occasions : absents des sources lues.
- **Discipline** : fautes `20 - 10` (El Gouna - Abo Qir), El Gouna en commet le plus ; cartons jaunes `2 - 4` (El Gouna : Egbemba `23e`, Turay `65e` ; Abo Qir : Mohamed Alaa `13e`, Dahesh `45+2e`, Awad `69e`, Farag `90+9e`) ; `0` carton rouge. Les camps d'Egbemba, Turay, Mohamed Alaa et Awad sont déduits des effectifs de la fiche d'avant-match et du total par équipe de BeSoccer.

## 2. Composition et lecture d'entraîneur

- **El Gouna (Alaa Abdelaal, `4-2-3-1` selon BeSoccer)**, statuts déduits de BeSoccer : A. Massoud (gardien, titulaire), Turay, El Shimi, Belia, El Zahdi, Egbemba (titulaires) ; Belal El Sayed (titulaire sorti à la `46e`), Islam Hesham (titulaire sorti à la `55e`), Mohamed Reda (titulaire sorti à la `56e`), Nour El Sayed (titulaire sorti à la `74e`, buteur sur penalty), Gamal (titulaire sorti à la `88e`). Entrants : M. Hassouna (entrant à la `46e` pour Belal El Sayed), Taalab (entrant à la `55e` pour Islam Hesham), T. Samuel (entrant à la `56e` pour Mohamed Reda), Islam Slemma (entrant à la `74e` pour Nour El Sayed), S. Zayed (entrant à la `88e` pour Gamal).
- **Joueurs d'El Gouna annoncés au pré-match** : Reisha, gardien annoncé (ni titulaire ni entrant ; banc non lu) ; Metawea, « suspendu probable » (ni titulaire ni entrant ; banc non lu, donc banc sans entrer ou absent des deux listes : non tranché) ; El Gazar, « incertain » (ni titulaire ni entrant ; banc non lu) ; Ojo, « incertain » (identité avec « T. Samuel », entrant à la `56e`, **non tranchée** : la source ne donne que « T. Samuel ») ; Taalab, latéral droit du onze probable (entrant à la `55e` pour Islam Hesham : **écart de lecture**, il était annoncé titulaire) ; Abou Salima, annoncé « ou Turay » (ni titulaire ni entrant ; banc non lu ; Turay titulaire) ; Belia, latéral gauche probable (titulaire, poste exact non donné par la source) ; Zaki, absent ancien (ni titulaire ni entrant ; banc non lu, donc banc sans entrer ou absent des deux listes : non tranché) ; Mohsen, option d'attaque du onze probable (« Gamal, Ojo ou Marwan Mohsen ») (ni titulaire ni entrant ; banc non lu). Système : `4-2-3-1`, l'une des deux options annoncées.
- **Abo Qir Semad (Haitham Shaaban, `4-5-1` selon BeSoccer)**, statuts déduits de BeSoccer : Mohamed Saeed (gardien, titulaire), Fayez, Awad, Mohamed Alaa, Ocha, Shehata, Ali Hussein (titulaires) ; Milad (titulaire sorti à la `46e`), Dahesh (titulaire sorti à la `74e`), A. Khaled (titulaire sorti à la `84e`), Tweneboah (titulaire sorti à la `88e`). Entrants : Ziad Farag (entrant à la `46e` pour Milad, buteur à la `90+8e`), Dabash (entrant à la `74e` pour Dahesh), Seif Shika (entrant à la `84e` pour A. Khaled), Mohamed Magdy (entrant à la `88e` pour Tweneboah).
- **Joueurs d'Abo Qir annoncés au pré-match** (« même onze aux deux derniers matchs ») : Shika, gardien annoncé (non titulaire ; entrant à la `84e` pour A. Khaled si l'identité avec « Seif Shika » est confirmée, sinon statut **non tranché**) ; Omar Ibrahim (ni titulaire ni entrant ; banc non lu) ; Mohamed Alaa, Awad, Fayez, Dahesh, Shehata, Ocha, Milad, Tweneboah, Ali Hussein (titulaires, conformes). A. Khaled, non annoncé dans le onze, titulaire. `4-5-1` selon BeSoccer, conforme au système annoncé ; poste réel d'Ali Hussein non donné par la source.
- **Lecture d'entraîneur** (`Piste 35`) : le premier changement d'Abo Qir tombe à la `46e` (Farag pour Milad, paire déduite de l'ordre BeSoccer), dans la fourchette annoncée pour le « premier changement offensif » (`46e`–`64e`), et c'est cet entrant qui égalise ; son poste n'est pas donné par la source, donc le caractère offensif du changement n'est pas mesurable au dossier. Les onzes annoncés comportent en revanche plusieurs écarts : les deux gardiens, Taalab, Omar Ibrahim et Khaled.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Un penalty à la `14e` change l'état du score** : faute de Mohamed Alaa sur Belia à la `11e`, penalty transformé par Nour El Sayed. La fiche relevait `0` but d'El Gouna avant la pause sur ses `5` réceptions ; celui-ci est le premier (déduit).
2. **El Gouna devant pendant plus de `84` minutes** (de la `14e` à la `90+8e`, plus le temps additionnel de la première mi-temps) : sur le match entier, possession `30 % - 70 %` (El Gouna - Abo Qir) et `9` tirs pour El Gouna contre `22` pour Abo Qir. La part de cette domination postérieure au penalty est non isolable au dossier ; un lien avec l'état du score est possible, non établi.
3. **Abo Qir tire beaucoup, convertit une fois, très tard** : `22` tirs, dont `3` cadrés, `7` contrés et `12` non cadrés ; le gardien d'El Gouna fait `2` arrêts. Le but vient de Farag, entrant à la `46e`, à la `90+8e`.

### 3.2 Ce qui a tenu

- **Le plafond de buts** (`Note B`, `Verrou 1`) : la fiche fondait « au plus `3` buts » sur deux attaques qui, selon elle, n'avaient jamais marqué deux fois dans un même match cette saison, faute de finisseur en réussite. *Création*, sur le match entier : Abo Qir tire `22` fois, El Gouna `9`. *Conversion*, à part : El Gouna ne marque que sur penalty, `0` but de jeu courant sur ses `9` tirs (penalty inclus ou non dans ce total : non tranché) ; Abo Qir convertit `1` tir sur `22`, avec seulement `3` tirs cadrés. Sur la conversion, le match est conforme à ce que la fiche avait écrit.
- **Abo Qir muet avant la pause** (`Pistes 13, 29`, partie Abo Qir) : `0` but d'Abo Qir avant la pause, après `0` en première mi-temps dans ses `10` matchs précédents selon la fiche. Le moteur que la fiche écrivait (« `4-5-1` qui attend avec une seule pointe, premiers changements offensifs entre la `46e` et la `64e` ») n'est pas vérifiable ici : les tirs de première mi-temps ne sont pas isolables au dossier, et le pourquoi reste non tranché.
- **Le premier changement d'Abo Qir** (`Piste 35`) : à la `46e`, dans la fourchette annoncée ; l'entrant égalise ; caractère offensif non mesurable au dossier.

### 3.3 Pourquoi `1 - 0` à la pause au lieu de `0 - 0`, et pourquoi le chemin est inversé

- **Un score final exact par un chemin opposé** (Cas A de `05`) : le `1 - 1` final est exact, mais il est obtenu par un déroulé inverse de celui écrit (El Gouna ouvre tôt, Abo Qir égalise tard). Ce n'est pas une maîtrise du scénario : le total de buts tient parce que les deux attaques ont gardé une faible conversion, pas parce que le déroulé était lu.

- **Le `0 - 0` à la pause tombe sur un penalty** : la porte `ET` de la `Piste 29` reposait sur Abo Qir sans but avant la pause et sur El Gouna sans but avant la pause à domicile (`0` sur `5` réceptions). Le premier côté a tenu. Pour le second, la fiche écrivait : El Gouna « n'a jamais marqué avant la pause à domicile (`5` matchs), parce que sa création d'entame est faible (de `0,14` à `0,52` but attendu en première période à domicile) et que ses buts viennent quand il pousse mené ». Ce mécanisme décrit la création en jeu courant ; il ne couvrait pas un penalty. Ce qui aurait permis de le voir : sur les penaltys, la fiche ne notait que ceux d'El Gouna (« El Gouna a marqué `1` penalty (Asyut) et concédé au moins `1` penalty ») et rien sur Abo Qir ni sur le profil défensif de Mohamed Alaa ; elle désignait seulement le duel Belia - Mohamed Alaa (et Shehata) comme le plus exposé du match. Une porte `ET` sur le `0 - 0` appuyée sur une création d'entame faible doit nommer aussi les déclencheurs hors jeu courant (penalty, coup de pied arrêté), en commençant par le duel déjà désigné comme le plus exposé.
- **Le duel Belia - Mohamed Alaa** (`Pistes 1, 32`, section `C`) : la fiche l'annonçait comme le plus exposé du match, avec Abo Qir dangereux par sa droite face à la gauche recomposée d'El Gouna. Le premier but naît d'une faute de Mohamed Alaa sur Belia ; les postes de ces deux joueurs dans le match et le côté de l'action ne sont pas donnés par la source. Une faute entre ces deux joueurs est constatée, côté inconnu ; le sens annoncé (danger d'Abo Qir sur ce côté) n'est pas mesurable au dossier.
- **Le scénario d'Abo Qir ne s'est pas produit** : la fiche le voyait ouvrir le score après la pause par sa droite, entre la `50e` et la `75e`. Abo Qir égalise à la `90+8e`, hors de cette fenêtre, d'un côté non décrit.
- **« El Gouna aura le ballon »** (section `C`) : faux sur le match entier (`30 %`). La fiche appuyait cette annonce sur le fait qu'Abo Qir laisse le ballon (`41 %` de domination territoriale contre Smouha). Le volet « El Gouna mène » de la `Piste 19/36` était noté « condition jamais réalisée, sans donnée » : il s'est réalisé dès la `14e`, sans annonce pour le guider. La part de la possession d'Abo Qir due à l'état du score n'étant pas isolable, l'erreur ne peut être imputée avec certitude ni au score ni à une lecture fausse du plan d'Abo Qir.
- **Le risque d'exclusion d'El Gouna** (`Piste 21a`, principal frein au plafond selon la fiche) ne s'est pas réalisé : `0` rouge, `2` jaunes, `20` fautes. L'arbitre n'est pas nommé par les sources lues.
- **Les gardiens** (`Ligne 5`) : aucun des deux gardiens annoncés n'a débuté (Reisha ni titulaire ni entrant, banc non lu ; Shika non titulaire, identité de l'entrant « Seif Shika » non tranchée). La fiche avait donné un poids nul au déficit de Reisha : ce choix n'a rien coûté.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le plafond de buts (deux attaques à faible conversion), Abo Qir muet avant la pause, le premier changement d'Abo Qir à la `46e`.
- **Non mesurable** : le rôle du duel Belia - Mohamed Alaa, désigné comme le plus exposé ; une faute entre eux est constatée, côté inconnu.
- **Non tranché** : l'action qui a amené le penalty, celle du but de Farag, et le moment où Abo Qir a pris le ballon.

## 4. Ce que la note aurait dû dire

- **Note B `7,5 / 10` sur « au plus `3` buts »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement est passé avec une marge d'un but sans dépendre d'un fait tardif, par la faible conversion annoncée. Le seul frein nommé (exclusion d'El Gouna) ne s'est pas produit. L'apport affiché (`-0,1`) face à la mention « cas courant : notre lecture n'ajoute rien » laisse `0,1` non justifié dans la fiche.
- **Note A `4,0 / 10`** : juste. Le score exact final est tombé par un chemin opposé, ce qui confirme une lisibilité faible du déroulé.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` (plafond) | « El Gouna `1`, Abo Qir `1` » | `1 - 1` | Juste |
| `Verrou 2` (scénario) | Abo Qir ouvre entre la `50e` et la `75e`, El Gouna égalise tard | El Gouna ouvre à la `14e`, Abo Qir égalise à la `90+8e` | Faux |
| `Pistes 13 et 29`, partie Abo Qir | aucun but d'Abo Qir avant la pause | `0` but d'Abo Qir avant la pause | Juste |
| `Pistes 13 et 29`, partie El Gouna | El Gouna sans but avant la pause à domicile | penalty marqué à la `14e` | Trompeur (mécanisme de création en jeu courant, déclencheur penalty non couvert) |
| `Piste 19/36` volet « El Gouna mené » | pousse et marque tard | condition jamais réalisée (El Gouna jamais mené) | Rien à juger |
| `Piste 19/36` volet « Abo Qir mène » | a tenu `2` de ses `3` avances | condition jamais réalisée (Abo Qir jamais devant) | Rien à juger |
| `Piste 19/36` volet « El Gouna mène » | condition jamais réalisée, sans donnée | réalisée dès la `14e` ; El Gouna concède l'égalisation à la `90+8e` | Faux par omission (condition réalisée sans annonce) |
| `Piste 21a` | risque réel d'exclusion d'El Gouna | `0` rouge, `20` fautes, `2` jaunes | Risque non réalisé ; sans effet sur la prédiction |
| `Piste 21b` | aucun finisseur en réussite des deux côtés | `0` but de jeu courant pour El Gouna, `1` but sur `22` tirs pour Abo Qir | Juste |
| `Pistes 1 et 32` | Abo Qir dangereux par sa droite face à la gauche recomposée d'El Gouna | faute de Mohamed Alaa sur Belia, penalty ; postes et côté non donnés par la source | Rien à juger : non mesurable au dossier (côté de l'action et postes absents) |
| Section `C` (ballon) | El Gouna aura le ballon | `30 %` pour El Gouna sur le match entier | Faux |
| `Ligne 6` | attaque d'El Gouna affaiblie ; Abo Qir au complet | El Gazar et Mohsen ni titulaires ni entrants (banc non lu, donc banc sans entrer ou absent des deux listes : non tranché) ; Taalab entrant à la `55e` ; Abo Qir sans Omar Ibrahim (ni titulaire ni entrant ; banc non lu) et sans le gardien annoncé | Rien à juger : non mesurable au dossier (banc non lu ; Omar Ibrahim et le gardien annoncé non titulaires, ce qui n'établit pas une absence) |
| `Ligne 5` | déficit de Reisha à poids nul ; Shika neutre | Reisha ni titulaire ni entrant (banc non lu) ; Shika non titulaire | Rien à juger : condition jamais réalisée (aucun des deux gardiens n'a débuté) |
| `Piste 35`, premier changement offensif d'Abo Qir | entre la `46e` et la `64e` | Farag à la `46e`, buteur ; poste non donné | Juste sur la minute ; caractère offensif non mesurable au dossier |
| `Piste 35`, onzes annoncés | onzes probables d'El Gouna et d'Abo Qir | deux gardiens différents, Taalab entrant, Omar Ibrahim ni titulaire ni entrant ; banc non lu, Khaled titulaire | Faux |
| `Lignes 1, 2, 4` | match pauvre en buts ; Abo Qir solide hors des trois premiers | `2` buts ; Abo Qir ne perd pas | Juste |
| `Piste 7` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 8` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 7` | corners non retenus comme prédiction (fiche, Ligne 7 « Neutre, non retenue ») | corners `2 - 4` (El Gouna - Abo Qir) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | coupe d'Égypte comptée pour le calendrier seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 5, 11, 12, 14, 16, 17, 18, 20, 22, 23, 24, 25, 30, 31, 33, 34` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Piste 29`, affinage)** : quand la porte `ET` du `0 - 0` à la pause s'appuie sur une création d'entame faible en jeu courant, elle doit aussi nommer les déclencheurs hors jeu courant (penalty, coup de pied arrêté), en commençant par le duel déjà désigné comme le plus exposé du match ; à défaut, la porte n'est remplie qu'avec réserve.
- **Proposition (`Piste 19/36`, volet manquant)** : une annonce de possession (« telle équipe aura le ballon ») s'écrit avec l'état du score sous lequel elle a été observée ; un volet « jamais réalisé » doit annoncer ce qui se passerait s'il se réalisait, au lieu de rester sans annonce.
- **Confirmation (Cause n°3, création contre conversion)** : `22` tirs pour `1` but chez Abo Qir, après deux matchs où, selon la fiche, il avait créé sans marquer (ZED et Ghazl El Mahalla) ; plan et finisseurs du match analysé non vérifiés au-delà de la feuille déduite.

## 7. À reporter dans `acteurs/`

- **equipes/el_gouna_fc.md** (à créer) : `15/12/2026`, El Gouna `1 - 1` Abo Qir (pause `1 - 0`) ; premier but avant la pause à domicile sur les réceptions relevées par la fiche, sur penalty (Nour El Sayed, `14e`) ; sur le match entier, `30 %` du ballon, `9` tirs pour El Gouna contre `22` pour Abo Qir, `20` fautes ; égalisation concédée à la `90+8e` ; `4-2-3-1` ; fini à onze (`0` rouge).
- **equipes/abo_qir_semad.md** (à créer) : `15/12/2026`, `70 %` du ballon et `22` tirs pour `1` but (`3` cadrés) sur le match entier ; `4-5-1` (BeSoccer) ; `0` but en première mi-temps, comme dans ses `10` matchs précédents selon la fiche d'avant-match.
- **joueurs/ahmed_belia.md** (El Gouna, à créer) : `15/12/2026`, obtient le penalty de la `12e` (faute à la `11e`) ; poste exact dans le match non donné par la source.
- **joueurs/mohamed_alaa.md** (Abo Qir, latéral droit annoncé au pré-match, à créer) : `15/12/2026`, concède un penalty sur Belia (faute à la `11e`), averti à la `13e`.
- **joueurs/ziad_farag.md** (Abo Qir, à créer) : `15/12/2026`, entrant à la `46e` pour Milad (paire déduite de l'ordre BeSoccer), buteur à la `90+8e`, averti à la `90+9e`.
- **joueurs/nour_el_sayed.md** (El Gouna, à créer) : `15/12/2026`, tireur du penalty de la `14e` (marqué), sorti à la `74e`.
- **joueurs/** gardiens : El Gouna, A. Massoud titulaire le `15/12` (Reisha ni titulaire ni entrant ; banc non lu) ; Abo Qir, Mohamed Saeed titulaire le `15/12` (Shika non titulaire).
- **entraineurs/haitham_shaaban.md** (à créer) : `15/12/2026`, premier changement à la `46e` (Farag), qui égalise ; dernier changement à la `88e`.
- **entraineurs/alaa_abdelaal.md** (à créer) : `15/12/2026`, `4-2-3-1` contre Abo Qir ; Taalab entrant à la `55e`, T. Samuel entrant à la `56e` (paires déduites de l'ordre BeSoccer).
- **arbitres/** : arbitre non nommé par les sources lues ; `6` jaunes, `0` rouge, `1` penalty sifflé.

[Claude — Claude Duet]
