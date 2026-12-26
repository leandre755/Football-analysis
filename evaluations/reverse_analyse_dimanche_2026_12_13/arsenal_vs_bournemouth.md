# Reverse-analyse — Arsenal `4 - 1` AFC Bournemouth

- **Compétition et coup d'envoi** : Premier League (`15e` journée selon la fiche d'avant-match), dimanche `13/12/2026`, `14:00` UTC, Emirates Stadium. Arbitre : Andy Madley (VAVEL, Al Jazeera ; ajouté lors de la relecture Verrou 3).
- **Fiche d'avant-match** : Google Doc « 01_arsenal_vs_bournemouth » (dossier Drive « 2026-12-13 »), écrite le `13/12` vers `05:30` UTC sur les compositions probables, **reprise le `13/12` vers `13:45` UTC** avec les compositions officielles (Sports Mole, `12:48` UTC). L'INDEX du jour (« Reprise du 13/12 à 13h30 ») donne la même prédiction et les mêmes chiffres que la fiche reprise : « Arsenal gagne (inchangée) », Note B `6,5 → 6,0`, pause / fin `1-1 / 3-1 → 0-0 / 2-0` (variante `2-1`). La reprise est antérieure au coup d'envoi : c'est la **prédiction de référence**. La version d'origine (`6,5`, `1 - 1` / `3 - 1`) est jugée aussi au §1. Les rangs, onzes annoncés et chiffres d'avant-match cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : soccernews.com (page match datée « Sun 13 Dec 2026 » : buts et minutes, onzes, remplacements, carton, possession, tirs, tirs cadrés, arrêts, corners) ; theanalyst.com (article daté du `13/12/2026` : minutes, action de chaque but, poteau de Scott, frappe de Rayan) ; squawka.com (analyse du `13/12/2026` : buts attendus de Bournemouth, tirs à la pause, occasions créées par Kluivert) ; Al Jazeera et Flashscore (comptes rendus du `13/12/2026` : actions des penaltys et des buts). soccerstats, BeSoccer et 365scores non consultés (résultat et feuille déjà recoupés par les sources ci-dessus).
- **Données manquantes** : buts attendus d'Arsenal, grosses occasions, découpage complet des statistiques par mi-temps (seuls les tirs de la première mi-temps sont donnés par squawka), côté des occasions de Bournemouth, fautes (soccernews affiche `0 - 0`, valeur inexploitable). Joueurs remplacés par Adli et Brooks : Tavernier et Evanilson selon VAVEL (paires non explicites). Les paires entrant-sortant de soccernews sont **déduites par la source** des minutes communes. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx arsenal_bournemouth_13_12.xlsx --out-md arsenal_bournemouth_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` (reprise) ; `1 - 1` (version d'origine) | `1 - 1` | Raté (reprise) ; exact (origine) |
| Score final | `2 - 0` (central), variante `2 - 1` (reprise) ; `3 - 1` (origine) | `4 - 1` | Raté (issue juste) |
| `MT / Fin` | `X / V1` | `X / V1` | Juste |
| `1re MT / 2e MT` séparées | `X / V1` (`0 - 0` puis `2 - 0`) | `X / V1` (`1 - 1` puis `3 - 0`) | Juste |
| **Prédiction principale : Arsenal gagne** | Note B `6,0 / 10` (était `6,5`) | victoire d'Arsenal de `3` buts | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant. La fiche ne donne pas de Note A ; elle classe la lisibilité du rythme « Moyenne ».

- **Buts** (soccernews, theanalyst ; score recalculé à chaque but) : `9'` Kai Havertz pour Arsenal, sur **penalty** (`1 - 0`) ; `32'` James Hill pour Bournemouth, de la tête sur coup franc de Justin Kluivert (`1 - 1`) ; `52'` Martin Ødegaard pour Arsenal, sur **penalty** (`2 - 1`) ; `56'` Bruno Guimarães pour Arsenal (`3 - 1` ; squawka écrit « trois minutes plus tard », soit la `55e`) ; `75'` Ødegaard, servi en retrait par Christos Tzolis depuis la gauche (`4 - 1`).
  - *Penalty de la `9e`* : faute de Tyler Adams sur Tzolis ; theanalyst juge le contact « minimal », Havertz marque en touchant le poteau (Al Jazeera, Flashscore). Ce qui précède la faute (type d'action, côté) n'est pas décrit : part de hasard **non tranchée**, au-delà d'un contact jugé léger par une source.
  - *But de Hill* : coup franc de Kluivert, tête plongeante de Hill, seul, qui échappe à Saliba (Al Jazeera, theanalyst). Origine : **coup de pied arrêté**.
  - *Penalty de la `52e`* : Adams marche sur le pied de Riccardo Calafiori, penalty accordé après vidéo (theanalyst, Al Jazeera ; VAVEL attribue la faute à Adam Smith, version minoritaire non retenue). Action qui précède : non décrite.
  - *But de Guimarães* : centre bas de Ben White repoussé par Petrović droit sur Guimarães, qui marque dans le but vide (theanalyst, Flashscore). Origine : **erreur du gardien** sur un centre.
  - *Second but d'Ødegaard* : jeu courant, retrait de Tzolis depuis la gauche (Al Jazeera, Flashscore).
- **Occasions et ballon (Arsenal à domicile - Bournemouth à l'extérieur, match entier, soccernews)** : possession `53 % - 47 %`, léger avantage Arsenal ; tirs `13 - 16`, avantage Bournemouth ; tirs cadrés `8 - 4`, avantage Arsenal ; tirs non cadrés `2 - 9` ; arrêts `3 - 4` (Raya `3`, Petrović `4`) ; corners `5 - 6` ; hors-jeu `2 - 0`. **À la pause** (squawka) : tirs `4 - 11`, avantage Bournemouth, plus un poteau de Scott (theanalyst) ; d'où, en seconde période, environ `9 - 5` tirs pour Arsenal (déduit en croisant deux sources aux totaux non garantis identiques). **Buts attendus** : Bournemouth `1,70`, dont `0,99` sur coups de pied arrêtés (squawka) ; Arsenal : absent des sources lues. Kluivert a créé `7` occasions avant sa sortie à la `64e` (squawka).
- **Discipline** : `1` carton jaune, Ryan Christie (Bournemouth, `90e` selon soccernews, `90+3e` selon VAVEL) ; `0` rouge (soccernews). Adams concède les deux penaltys.

## 2. Composition et lecture d'entraîneur

- **Arsenal (Arteta, `4-2-3-1` selon soccernews)** : Raya (gardien, titulaire) ; White, Saliba, Gabriel (titulaires) ; Calafiori (titulaire sorti à la `71e`) ; Rice (titulaire) ; Guimarães (titulaire sorti à la `90e`, buteur à la `56e`) ; Madueke (titulaire sorti à la `72e`) ; Ødegaard (titulaire, buteur à la `52e` sur penalty et à la `75e`) ; Tzolis (titulaire sorti à la `82e`, penalty obtenu à la `9e`, passe décisive à la `75e`) ; Havertz (titulaire sorti à la `82e`, buteur sur penalty à la `9e`). Entrants : Hincapié (entrant à la `71e` pour Calafiori), Dowman (entrant à la `72e` pour Madueke), Gyökeres (entrant à la `82e` pour Havertz), Eze (entrant à la `82e` pour Tzolis), Lewis-Skelly (entrant à la `90e` pour Guimarães).
- **Joueurs d'Arsenal annoncés au pré-match** : onze officiel conforme en tout à celui de la fiche reprise. Saka, absent annoncé (ni titulaire ni entrant ; banc non lu) ; Zubimendi, « absent de la feuille » selon la fiche (ni titulaire ni entrant ; banc non lu) ; Kepa, Timber, Konsa, Merino, banc annoncé par la fiche (ni titulaires ni entrants ; banc non lu) ; Eze et Gyökeres, la « seconde vague » annoncée (entrants à la `82e`, à `4 - 1`) ; Hincapié, Dowman, Lewis-Skelly (entrants, cf. ci-dessus).
- **Bournemouth (Marco Rose, `4-2-3-1` selon soccernews)** : Petrović (gardien, titulaire) ; Truffert, António Silva, Hill (titulaires ; Hill buteur à la `32e`) ; Adam Smith (titulaire sorti à la `64e`, paire déduite par la source) ; Scott, Adams (titulaires) ; Tavernier (titulaire) ; Kluivert (titulaire sorti à la `64e`, passe décisive à la `32e`) ; Rayan (titulaire sorti à la `82e`) ; Evanilson (titulaire). Entrants : Kroupi (entrant à la `64e` pour Kluivert), Christie (entrant à la `64e` pour Adam Smith, averti à la `90e`), Adli et Brooks (entrants à la `72e` ; soccernews ne donne pas les joueurs remplacés, VAVEL nomme Tavernier et Evanilson, paires exactes non explicites), Ben Gannon-Doak (entrant à la `82e` pour Rayan). Tavernier et Evanilson : titulaires sortis vers la `72e` (VAVEL) ; Scott et Adams : titulaires non remplacés (déduit).
- **Joueurs de Bournemouth annoncés au pré-match** : onze officiel conforme à celui de la fiche (duo Scott–Adams, Evanilson en pointe). Juanlu Sánchez, Alex Tóth, Julián Araujo, absents annoncés (ni titulaires ni entrants ; banc non lu) ; Di Gregorio, Cook, Soler, Diakité, banc annoncé par la fiche (ni titulaires ni entrants ; banc non lu) ; Christie, Kroupi, Adli, Brooks, Gannon-Doak (entrants, cf. ci-dessus).
- **Lecture d'entraîneur** : les deux onzes et les deux systèmes étaient exacts (compositions officielles lues à `12:48`). Les changements de Rose à la `64e` (Kroupi, Christie) arrivent à `3 - 1` ; ceux d'Arteta (Eze, Gyökeres) à la `82e`, à `4 - 1` : la « seconde vague » annoncée n'a joué aucun rôle dans le résultat.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Un penalty à la `9e`** (Adams sur Tzolis, contact jugé minimal par theanalyst) donne l'avance à Arsenal avant que le match ait pris une forme.
2. **Bournemouth domine la fin de la première mi-temps** : `11` tirs contre `4` à la pause (squawka), un poteau de Scott, une frappe de Rayan au-dessus, et l'égalisation de Hill à la `32e` sur coup franc de Kluivert. Arsenal mène `23` minutes (`9e`–`32e`), puis le score est nul pendant `20` minutes de jeu (`32e`–`52e`).
3. **Arsenal fait la différence en quatre minutes après la pause** : penalty à la `52e` (Adams sur Calafiori, après vidéo), puis but de Guimarães à la `56e` sur un centre de White repoussé par Petrović. Ødegaard clôt à la `75e` en jeu courant. Sur la seconde période, environ `9` tirs pour Arsenal contre `5` (déduit, cf. §1).

### 3.2 Ce qui a tenu

- **La victoire d'Arsenal** (`Lignes 1, 4`, Note B) : la fiche la fondait sur l'écart de niveau (`1er` contre `8e`) porté par le milieu Rice–Guimarães et l'attaque Madueke–Ødegaard–Tzolis–Havertz, alignés au complet. *Création*, sur le match entier : `13` tirs dont `8` cadrés pour Arsenal ; ses buts attendus manquent au dossier. *Conversion*, à part : `4` buts sur `8` tirs cadrés, dont `2` penaltys et `1` erreur de Petrović ; `1` seul but en jeu courant construit (Ødegaard, `75e`). La victoire est nette, mais elle passe par deux penaltys concédés par le même joueur et une erreur de gardien, pas par le contrôle annoncé.
- **Ødegaard parmi les buteurs** (`Ligne 5`, conversion) : la fiche désignait Ødegaard et Madueke comme les deux finisseurs en forme. Ødegaard marque deux fois (un penalty, un but en jeu courant) ; Madueke ne marque pas (sorti à la `72e`). Que Ødegaard soit le tireur du second penalty ne relève pas de sa forme de finition : seul le but de la `75e` confirme cette partie.
- **Les issues par période** : nul à la pause puis Arsenal gagnant de la seconde période, comme annoncé (`X / V1`). Le comment est différent : la fiche voyait une première mi-temps fermée et Arsenal maître du ballon ; elle a été ouverte (`2` buts) et dominée par Bournemouth aux tirs.

### 3.3 Pourquoi `1 - 1` et `4 - 1` au lieu de `0 - 0` et `2 - 0`

- **Le `0 - 0` à la pause** (`Piste 29`) : la porte `ET` s'appuyait sur Arsenal–Hull (`0 - 0` à la pause avec ce milieu), sur Petrović en forme et sur Bournemouth sans but avec Scott–Adams ; la fiche la retenait « avec prudence », sur une seule référence par équipe. Deux déclencheurs hors jeu courant la font tomber : un penalty à la `9e` et un but sur coup franc à la `32e`. La fiche écrivait (section `C`) qu'aucun but des deux équipes n'était venu d'un coup de pied arrêté dans le pack et classait la force d'Arsenal sur ballons arrêtés « constat sans poids » ; elle ne disait rien de Bournemouth sur ballons arrêtés. Or Bournemouth produit `0,99` but attendu sur coups de pied arrêtés dans ce match (squawka), avec un tireur, Kluivert, auteur de `7` occasions. Le mécanisme (« Bournemouth crée peu chez une équipe qui tient le ballon ») était écrit pour le jeu courant ; il ne couvrait ni les ballons arrêtés ni les penaltys.
- **« Bournemouth `0` »** (`Verrou 1`, `Lignes 2, 6`) : la fiche fondait ce zéro sur le duo Scott–Adams, sans but en deux matchs (contre le `4e` et le `9e`, à domicile), et sur Arsenal qui, avec ce milieu, avait limité Hull à `0,36` but attendu. *Création* de Bournemouth dans ce match : `16` tirs, `1,70` but attendu, `11` tirs avant la pause. *Conversion* : `1` but, sur coup franc. L'indice « Hull à `0,36` » reposait sur une seule référence, avec une défense différente (Timber et Konsa, pas White et Saliba) : la condition qui le portait (même défense) n'était pas présente, ce que la fiche avait elle-même noté. Le « zéro but avec Scott–Adams » était une série de résultat sans mécanisme (la fiche écrivait que le pack ne disait pas qui avait tiré) : il n'avait pas de force propre.
- **La droite neuve White–Saliba** (`Piste 1`) : la fiche annonçait que Bournemouth se créerait au moins une vraie occasion de ce côté, face à Tavernier et Truffert. Hill échappe à Saliba sur le coup franc de l'égalisation (Al Jazeera) : Saliba est battu, mais sur ballon arrêté, pas dans le couloir annoncé. Le côté des `11` tirs de la première mi-temps n'est pas donné par les sources : le volet « occasion du côté de Tavernier » est non mesurable au dossier.
- **Petrović « en forme », frein principal** (`Ligne 5`, `Verrou 1`) : la fiche appuyait ce frein sur `+1,93` but évité sur `5` matchs (Ipswich `17e`, Forest `15e`, Fulham `16e`, Brighton `4e`, Hull `9e`). Il fait `4` arrêts, mais repousse le centre de White dans les pieds de Guimarães (`3 - 1`, `56e`). Un écart de buts évités sur cinq matchs ne disait rien de sa prise de balle sur les centres ; son poids comme frein a été trop fort dans la note et dans le plafond à `2` buts.
- **Havertz « finit peu »** (`Ligne 5`) : il marque, mais sur penalty ; le constat sur sa finition en jeu courant n'est ni confirmé ni contredit par ce match.
- **Le plafond de `2` buts pour Arsenal** (`Verrou 1`) : « `2` et pas `3` (le troisième but reposait sur la fatigue de Bournemouth, non vérifiée) ». Arsenal en marque `4`, dont `2` penaltys. Les deux penaltys sont concédés par Adams, qui gagne `1` duel au sol sur `6` (squawka) : un fait individuel que la fiche ne pouvait pas lire dans le pack (aucune donnée de duels par joueur citée).
- **La boussole** donnait `55` à `58 %` pour `3` buts ou plus ; la fiche s'en est écartée vers un score à `2` buts au nom des finisseurs faibles et du duo sans but. Le match en compte `5`. La raison de l'écart (finition faible) n'a pas porté : `3` des `5` buts viennent de penaltys ou d'une erreur de gardien, `1` d'un coup franc.
- **La version d'origine** (`1 - 1` / `3 - 1`, Note B `6,5`) avait la pause exacte et un écart final plus proche. La reprise a retiré les séries sans onze lu (règle des chiffres) ; ce retrait était conforme à la méthode, et la pause d'origine reposait sur ces mêmes séries retirées (« `7` buts sur `12` après la pause », « buteur dans ses `6` déplacements ») : son exactitude ne prouve pas que ces séries portaient un mécanisme.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la victoire d'Arsenal (écart de niveau, onze complet), Ødegaard buteur en jeu courant, le nul à la pause puis la seconde période d'Arsenal.
- **Lisible en partie** : la menace de Bournemouth sur ballons arrêtés (Kluivert tireur, `0,99` but attendu sur coups de pied arrêtés) ; la fiche n'avait pas regardé ce volet chez Bournemouth.
- **Hasard (ou non lisible au dossier)** : deux penaltys concédés par Adams (le premier sur un contact jugé minimal) et la relâche de Petrović sur le centre de White.
- **Non tranché** : l'action qui précède chaque penalty, le côté des occasions de Bournemouth, la fatigue de Bournemouth (onze de jeudi inconnu).

## 4. Ce que la note aurait dû dire

- **Note B `6,0 / 10` sur « Arsenal gagne »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe avec `3` buts d'écart, mais par un chemin plus heurté que le scénario écrit : Bournemouth est à égalité pendant `20` minutes et domine la première mi-temps aux tirs (`11 - 4`). Le frein principal nommé (Petrović) a cédé sur une erreur ; le frein non nommé (Bournemouth sur ballons arrêtés) a produit le seul but visiteur.
- **Lisibilité du rythme « Moyenne »** : trop haute pour le déroulé (première mi-temps ouverte annoncée fermée, scores exacts ratés). La reprise, plus prudente sur les buts que la version d'origine, s'est éloignée du réel sur la pause et l'écart.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Lignes 1 et 4` | Arsenal (`1er`) plus fort que Bournemouth (`8e`) avec son milieu et son attaque du match contre Hull | victoire `4 - 1`, onze annoncé aligné | Juste sur l'issue ; contrôle annoncé démenti en première mi-temps |
| `Ligne 2` | Bournemouth sans but avec Scott–Adams (deux matchs) | `1` but (coup franc), `16` tirs, `1,70` but attendu | Faux (série de résultat sans mécanisme) |
| `Ligne 3` | Cloison vérifiée, coupes d'Europe pour la fatigue seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 5`, Petrović | en forme, peut garder le score serré | `4` arrêts, mais relâche le centre du `3 - 1` | Faux comme frein |
| `Ligne 5`, Raya | en déficit, un tir cadré adverse a plus de chances de passer | `1` but sur `4` tirs cadrés subis, `3` arrêts | Rien à juger : non mesurable au dossier (buts attendus cadrés absents) |
| `Ligne 5`, finisseurs | Ødegaard et Madueke en forme, Havertz et Tzolis finissent peu | Ødegaard `2` buts (`1` penalty), Madueke `0`, Havertz but sur penalty, Tzolis passe décisive | Juste pour Ødegaard ; reste non mesurable (penaltys) |
| `Ligne 6` | duo Scott–Adams choisi par Rose ; Zubimendi absent, Eze, Timber, Konsa remplaçants | conforme ; Adams concède les deux penaltys | Juste sur la feuille ; effet du duo opposé à l'annonce |
| `Ligne 7` | corners neutres, non retenus | corners `5 - 6` | Rien à juger : sans effet prévu au pré-match |
| `Verrou 1` | Arsenal `2`, Bournemouth `0` ; sens B : droite White–Saliba (variante `2 - 1`) | `4 - 1` ; but visiteur sur coup franc | Faux |
| `Verrou 2` | `0 - 0` à la pause, puis `2 - 0` en seconde période | `1 - 1` à la pause, `3 - 0` en seconde période | Faux sur les scores, juste sur le sens de la seconde période |
| `Piste 1` | Bournemouth se crée au moins une vraie occasion côté White–Saliba | Hill échappe à Saliba sur coup franc ; côté des occasions en jeu courant non donné | Rien à juger : non mesurable au dossier (côté des tirs absent) |
| `Piste 5` | Bournemouth baisse après l'heure (observation, sans but dans le score) | buts encaissés à la `52e`, `56e` et `75e` ; environ `5` tirs de Bournemouth en seconde période | Non tranché : baisse dès la `52e`, avant l'heure, et onze de jeudi inconnu |
| `Piste 19` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 29` | `0 - 0` à la pause retenu avec prudence | penalty à la `9e`, coup franc à la `32e` | Faux (déclencheurs hors jeu courant non couverts) |
| Section `C`, buts par phase | aucun but sur coup de pied arrêté ni penalty dans le pack ; force d'Arsenal sur ballons arrêtés sans poids | `2` penaltys pour Arsenal, `1` but sur coup franc pour Bournemouth (`0,99` but attendu sur ballons arrêtés) | Faux par omission |
| Seconde vague (Eze, Gyökeres) | donne le second but à Arsenal | entrants à la `82e`, à `4 - 1` | Faux (rôle nul) |
| Autres pistes | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Piste 29`, affinage, deuxième cas après El Gouna – Abo Qir du `15/12`)** : la porte `ET` du `0 - 0` à la pause doit nommer les déclencheurs hors jeu courant des deux camps (tireur de coups de pied arrêtés, joueurs de surface, milieu exposé aux fautes dans sa zone) avant d'être remplie ; un « aucun but sur coup de pied arrêté dans le pack » ne suffit pas quand l'adversaire aligne un tireur qui crée beaucoup.
- **Confirmation (règle des chiffres)** : un zéro but obtenu par une configuration (« sans but avec Scott–Adams ») est une série de résultat ; sans qui tire et d'où, il n'a pas de force. Ici Bournemouth crée `1,70` but attendu avec ce duo.
- **Proposition (`Ligne 5`, gardiens)** : un écart de buts évités sur cinq matchs mesure les arrêts sur tirs cadrés, pas la prise de balle sur centres ; à écrire avant d'en faire le frein principal d'une note.

## 7. À reporter dans `acteurs/`

- **equipes/arsenal.md** : `13/12/2026`, Arsenal `4 - 1` Bournemouth (pause `1 - 1`) ; `4-2-3-1` (Raya ; White, Saliba, Gabriel, Calafiori ; Rice, Guimarães ; Madueke, Ødegaard, Tzolis ; Havertz) ; `11` tirs subis contre `4` tentés avant la pause, puis domination après (environ `9 - 5`, déduit) ; `2` penaltys obtenus ; `1` but encaissé sur coup franc.
- **equipes/afc_bournemouth.md** : `13/12/2026`, à l'Emirates : `16` tirs, `4` cadrés, `1,70` but attendu dont `0,99` sur coups de pied arrêtés (squawka) ; `4-2-3-1` avec Scott–Adams ; égalise à la `32e` sur coup franc ; encaisse `3` buts entre la `52e` et la `75e`, à `66` heures environ d'un match de Ligue Europa (selon la fiche).
- **joueurs/tyler_adams.md** (Bournemouth, milieu) : `13/12/2026`, concède deux penaltys (faute sur Tzolis à la `9e`, contact jugé minimal par theanalyst ; pied de Calafiori à la `52e`, après vidéo) ; `1` duel au sol gagné sur `6` (squawka).
- **joueurs/justin_kluivert.md** (Bournemouth) : `13/12/2026`, `7` occasions créées avant sa sortie à la `64e`, tireur du coup franc du but de Hill (squawka, theanalyst).
- **joueurs/james_hill.md** (Bournemouth, défenseur central) : `13/12/2026`, but de la tête sur coup franc à la `32e`, en échappant à Saliba.
- **joueurs/martin_odegaard.md** (Arsenal) : `13/12/2026`, tireur du penalty de la `52e` (marqué), but en jeu courant à la `75e` sur retrait de Tzolis ; `50e` but pour Arsenal.
- **joueurs/kai_havertz.md** (Arsenal) : `13/12/2026`, tireur du penalty de la `9e` (marqué, poteau rentrant), sorti à la `82e`.
- **joueurs/christos_tzolis.md** (Arsenal, ailier gauche) : `13/12/2026`, obtient le penalty de la `9e`, passe décisive à la `75e`, rate un face-à-face (theanalyst), sorti à la `82e`.
- **joueurs/** gardiens : Petrović (Bournemouth), `4` arrêts mais relâche d'un centre bas de White qui donne le `3 - 1` (`56e`) ; Raya (Arsenal), `3` arrêts, `1` but encaissé sur tête après coup franc.
- **joueurs/william_saliba.md** (Arsenal, défenseur central) : `13/12/2026`, titulaire à côté de White, non remplacé (`90` minutes, déduit) ; battu par Hill sur le coup franc de la `32e`.
- **entraineurs/marco_rose.md** : `13/12/2026`, duo Scott–Adams ; premiers changements à la `64e` (Kroupi, Christie), à `3 - 1`.
- **entraineurs/mikel_arteta.md** : `13/12/2026`, onze inchangé par rapport aux compositions officielles annoncées ; Eze et Gyökeres entrés à la `82e` seulement, à `4 - 1`.
- **arbitres/andy_madley.md** : `13/12/2026`, Arsenal - Bournemouth : `2` penaltys sifflés (le second après vidéo), `1` jaune, `0` rouge.

[Claude — Claude Duet]
