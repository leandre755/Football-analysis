# Reverse-analyse — Borac Banja Luka `0 - 6` Riga FC

- **Compétition et coup d'envoi** : Ligue Conférence, phase de ligue (`6e` et dernière journée), jeudi `17/12/2026`, `20:00` UTC, Gradski Stadion de Banja Luka (`7 238` spectateurs selon Sky Sport Allemagne et t-online). Arbitre : Willy Delajod (t-online, conforme à la fiche d'avant-match).
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/03_borac_banja_luka_vs_riga_fc.md` (compositions `null`, aucune reprise `H-1` trouvée dans la fiche ni dans l'index du `17/12`, alors que la note était explicitement « conditionnée à la feuille H-1 »). Les rangs, entraîneurs, chiffres de saison et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : t-online, téléscripteur (onzes, systèmes, buts, passeurs, penalty, remplacements, cartons, arbitre) ; Sky Sport Allemagne, onglets match et « Daten » (buts et minutes, cartons, statistiques du match entier : possession, tirs, cadrés, grosses occasions manquées, corners, fautes, hors-jeu, arrêts) ; karlobag.eu (actions des buts, penalty, occasions de la première période, pause `0 - 1`) ; tips.gg (tirs individuels, gardien de Riga) ; fr12.nl (statistiques recoupées). Les pages uefa.com ne rendaient aucun contenu lisible.
- **Données manquantes** : buts attendus ; découpage par mi-temps des statistiques (tirs, corners) ; postes exacts dans le match ; côté des actions de but ; banc non lu. Écarts entre sources : but de Diop à la `71e` (t-online, fr12) ou `72e` (Sky) ; entrée de Jurkovskis à la `74e` ou à la `77e` (t-online signale lui-même les deux) ; fr12 attribue les cartons autrement que t-online et Sky (retenus : t-online et Sky, qui concordent) ; Riga cadre `9` tirs et le gardien de Borac fait `3` arrêts pour `6` buts (cohérent), mais Borac cadre `5` tirs pour `4` arrêts du gardien de Riga (écart d'un tir non tranché). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx borac_riga_17_12.xlsx --out-md borac_riga_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Borac devant) | `0 - 1` (Riga devant) | Raté |
| Score final | `2 - 1` (central), variantes `1 - 1` et `1 - 0` | `0 - 6` | Raté |
| `MT / Fin` | `V1 / V1` | `V2 / V2` | Raté |
| `1re MT / 2e MT` séparées | `V1 / X` (`1 - 0` puis `1 - 1`) | `V2 / V2` (`0 - 1` puis `0 - 5`) | Raté |
| **Prédiction principale : Borac marque au moins un but** | Note B `7,5 / 10` | `0` but | **ÉCHEC** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (tous pour Riga ; t-online pour les passeurs, karlobag pour les actions ; score recalculé à chaque but) : `5'` Orlando Galo (`0 - 1`, passe de Meïssa Diop ; Borac réclamait une faute sur David Vuković, but validé après vidéo) ; `49'` Mohamed Badamosi sur **penalty** (`0 - 2` ; penalty accordé après une chute d'Iago Siqueira dans un duel avec Amer Hiroš, confirmé par la vidéo selon karlobag ; le détail du contact n'est pas décrit : part de hasard non tranchée) ; `53'` Caio Ferreira (`0 - 3`, passe de Siqueira ; frappe de loin qui rebondit devant Mladen Jurkas) ; `60'` Samuel Pedro (`0 - 4`, passe de Badamosi ; frappe de l'entrée de la surface) ; `71'` Meïssa Diop (`0 - 5`, passe d'Ahmed Ankrah ; conclusion d'un contre) ; `81'` Ahmed Ankrah (`0 - 6`, après un dégagement imprécis de Jurkas).
- **Occasions de la première période** (karlobag) : tête de Badamosi sur la barre à la `13e`, arrêt de Jurkas sur Badamosi à la `37e` ; premier tir cadré de Borac à la `43e` (Hiroš, arrêté).
- **Occasions et ballon (Borac à domicile - Riga à l'extérieur, match entier, Sky)** : possession `43,8 % - 56,2 %`, avantage Riga ; tirs `9 - 19`, avantage Riga ; cadrés `5 - 9` ; grosses occasions manquées `0 - 5` ; corners `3 - 8` ; arrêts des gardiens `3 - 4` (Jurkas `3`, Pirić `4`) ; hors-jeu `2 - 2` ; passes réussies `229 - 320`. Tirs individuels (tips.gg) : Hiroš `4` dont `3` cadrés, seul tireur régulier de Borac ; Badamosi `5` dont `3` cadrés. Part de ces totaux par mi-temps : non isolable au dossier. Buts attendus : absents des sources lues.
- **Discipline** (t-online, Sky) : fautes `18 - 24` (Borac - Riga) ; cartons jaunes `2 - 2` : Cipetić (`10e`) et Riđan (`16e`) pour Borac ; Salazar (`4e`) et Samuel Pedro (`38e`) pour Riga ; `0` carton rouge ; `1` penalty, pour Riga.

## 2. Composition et lecture d'entraîneur

- **Borac (Vinko Marinović, `4-3-3` selon t-online)** : Jurkas (gardien, titulaire ; gardien déduit de t-online et confirmé par karlobag), Pascual, Cipetić, Saničanin, Jojić, Riđan, Hiroš (titulaires, jusqu'au bout) ; Vuković (titulaire sorti à la `57e`), Sijarić (titulaire sorti à la `67e`), Deket (titulaire sorti à la `72e`), Roguljić (titulaire sorti à la `72e`). Entrants : Grahovac (entrant à la `57e` pour Vuković), Milak (entrant à la `67e` pour Sijarić), Ogrinec (entrant à la `72e` pour Deket), Dani Romera (entrant à la `72e` pour Roguljić). Postes exacts : non donnés par la source.
- **Joueurs de Borac annoncés au pré-match** : Juričić, avant-centre au statut « à trancher à H-1 » (ni titulaire ni entrant ; banc non lu ; un titre de karlobag du `16/12`, article non lu, annonce une fin de saison probable) ; Herrera, latéral gauche (ni titulaire ni entrant ; banc non lu) ; Meijers, suspension possible (ni titulaire ni entrant ; banc non lu) ; Savić, ailier gauche (ni titulaire ni entrant ; banc non lu) ; Jurkas, Cipetić, Saničanin, Riđan, Jojić, Deket, Hiroš, Roguljić, Vuković (titulaires, conformes au dernier onze) ; Pascual, exclu le `26/11` et absent à Hearts (titulaire) ; Ogrinec, remplaçant possible de Juričić (entrant à la `72e` pour Deket) ; Jurich Carolina (ni titulaire ni entrant ; banc non lu). Sijarić, non cité par la fiche, titulaire. Système : `4-3-3`, conforme.
- **Riga (Didier Zanetti, `4-1-4-1` selon t-online)** : Pirić (gardien, titulaire, jusqu'au bout), Wassom, Toņiševs, Samuel Pedro, Diop, Ankrah (titulaires, jusqu'au bout) ; Paulo (titulaire sorti à la `45e`), Galo (titulaire sorti à la `45+2e`, buteur), Badamosi (titulaire sorti à la `72e`, buteur sur penalty), Salazar (titulaire sorti à la `74e` ou à la `77e`), Siqueira (titulaire sorti à la `77e`). Entrants : Musah (entrant à la `45e` pour Paulo), Caio Ferreira (entrant à la `45+2e` pour Galo, buteur à la `53e`), Ramires (entrant à la `72e` pour Badamosi), Jurkovskis (entrant à la `74e` ou à la `77e` pour Salazar), Saco (entrant à la `77e` pour Siqueira).
- **Joueurs de Riga annoncés au pré-match** : Pirić, retour probable (titulaire, **conforme**) ; Siqueira, retour probable (titulaire sorti à la `77e`, **conforme**) ; Orols, gardien du dernier onze (ni titulaire ni entrant ; banc non lu) ; Toņiševs, Gameni Wassom, Paulo, Salazar, Ankrah, Galo, Diop, Samuel Pedro, Badamosi (titulaires, conformes au dernier onze) ; Oulad M'Hand, meneur annoncé du dernier onze (ni titulaire ni entrant ; banc non lu : **écart**) ; Aouani (ni titulaire ni entrant ; banc non lu) ; Varslavāns, blessé (ni titulaire ni entrant ; banc non lu) ; Ramires (entrant à la `72e`), Caio Ferreira (entrant à la `45+2e`), Jurkovskis (entrant à la `74e` ou `77e`), cités parmi les finisseurs. Système : `4-1-4-1`, différent du `4-2-3-1` du dernier match.
- **Lecture d'entraîneur** (section `0`, `Pistes 25 et 35`) : les trois inconnues annoncées se sont toutes tranchées en défaveur de Borac : Juričić, Herrera et Meijers hors du onze et non entrés, Pirić de retour dans les buts lettons. La fiche nommait elle-même cette « autre composition possible qui change le scénario » (Borac sans Juričić). Marinović change pour la première fois à la `57e` (score `0 - 3`), plus tôt que la `70e` annoncée, en étant mené ; Zanetti fait un double changement à la pause, dont l'entrant Caio Ferreira marque huit minutes plus tard.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Riga ouvre à la `5e`** (Galo, passe de Diop), but contesté par Borac pour une faute sur Vuković et validé par la vidéo. Borac est mené dès l'entame qui devait être son point fort.
2. **Première période à Riga** : barre de Badamosi à la `13e`, arrêt de Jurkas à la `37e` ; Borac ne cadre son premier tir qu'à la `43e` (Hiroš). Pause `0 - 1`.
3. **Quatre buts entre la `49e` et la `71e`** : penalty de Badamosi (`49e`), frappe lointaine de l'entrant Caio Ferreira qui rebondit devant Jurkas (`53e`), frappe de Samuel Pedro (`60e`), contre conclu par Diop (`71e`) ; puis Ankrah profite d'un dégagement manqué de Jurkas (`81e`). Sur le match, Riga tire `19` fois (`9` cadrés), Borac `9` fois (`5` cadrés) ; Pirić fait `4` arrêts.

### 3.2 Ce qui a tenu

- **La lecture des conditions de feuille** (`Ligne 6`, `Ligne 5`, `Piste 22`) : la fiche avait désigné les trois absences qui couperaient l'attaque de Borac (Juričić, plus d'un tiers de ses buts attendus de phase ; Herrera, son créateur du couloir gauche ; Meijers) et le gardien qui changerait le plafond (Pirić, `+1,26` but évité sur `4` matchs, contre Orols en déficit). Elle écrivait (`Piste 22`) que si deux des quatre joueurs de la combinaison du `2 - 0` contre KuPS (Herrera, Savić, Juričić, Deket) manquaient, la première période ressemblerait à Hearts (`0,20` but attendu avant la pause) plutôt qu'à KuPS. Trois manquent (Herrera, Savić, Juričić, ni titulaires ni entrants, banc non lu) et Borac ne cadre qu'à la `43e`. *Création*, sur le match : `9` tirs, `5` cadrés, `0` grosse occasion manquée, dont `4` tirs pour le seul Hiroš. *Conversion*, à part : `0` but sur `5` tirs cadrés face à Pirić. Le diagnostic conditionnel était juste ; c'est la prédiction qui n'a pas été reprise.
- **Riga tient le ballon** (`Piste 7`) : annoncé « plus de `50 %` » sous Zanetti ; `56,2 %`.
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : la porte `ET` était fermée ; il y a bien un but avant la pause, mais pour Riga (voir 3.3).
- **Pirić réduit l'attaque de Borac** (`Piste 31`) : la fiche annonçait des transitions boraciennes moins dangereuses avec Pirić qu'avec Orols ; `0` but, `0` grosse occasion manquée pour Borac. Les sorties de Pirić dans le match ne sont pas décrites : mécanisme non vérifiable au dossier.

### 3.3 Pourquoi `0 - 6` au lieu de `2 - 1`

- **La prédiction n'a pas été reprise alors que ses deux réserves se sont réalisées** : la Note B était « conditionnée à la feuille H-1 (Juričić titulaire, gardien letton) » et la synthèse donnait la variante `1 - 1` « si Juričić manque et que Pirić revient ». Les deux conditions se sont réalisées, aucune reprise `H-1` n'a été écrite, et la prédiction « Borac marque » est restée à `7,5`. Même la variante prévue pour ce cas (`1 - 1`) gardait un but de Borac, alors que la seule référence sans Juričić citée par la fiche était Hearts : `0,91` but attendu créé sur `84` minutes, à l'extérieur, et `0` but. La fiche avait la référence ; elle ne l'a pas appliquée à la prédiction principale.
- **L'entame forte de Borac n'a pas existé** (`Ligne 1`, `Piste 13`, `Piste 29` « sprinter d'entame ») : le moteur écrit était « pressing d'entrée et couloir gauche », avec la précision qu'il « tient si Juričić et Herrera jouent, il s'affaiblit sinon ». Ni l'un ni l'autre ne joue. Le chiffre de `5 : 1` en début de match à domicile avait en outre été obtenu en partie contre des clubs de tours préliminaires (Petrocub, ML Vitebsk, Víkingur, `7` des `11` buts à domicile selon la fiche) : la cause et le profil d'adversaire n'étaient présents ni l'un ni l'autre.
- **« un Riga qui encaisse `1` but par match contre les équipes de son rang à onze contre onze »** (`Ligne 4`, cause `+0,2` de la Note B) : la série portait sur Kairat, Pafos et Jablonec ; l'origine de ces trois buts n'était pas décrite (la fiche le disait et limitait le poids). Dans le match, Riga ne concède rien avec Pirić dans les buts. Une série sans mécanisme n'avait rien à prolonger.
- **La « panne de conversion » de Riga** (`Ligne 2`, `Pistes 11, 12, 21b`) : la fiche la faisait porter par Badamosi (`0` but sur `2,57` buts attendus) et Samuel Pedro (`0` sur `1,12`), titulaires sous Zanetti. Les deux marquent (Badamosi sur penalty, Pedro de l'entrée de la surface), comme Diop (noté en retard) et Caio Ferreira. Un déficit de finition sur `5` matchs, sans cause nommée (blessure, poste, gardiens adverses), ne garantissait pas qu'il dure ; ici, Riga tire aussi beaucoup plus que Borac (`19` contre `9`), et la défense de Borac, privée de Meijers (ni titulaire ni entrant, banc non lu) et de Herrera, laisse des frappes de loin et de l'entrée de la surface.
- **Le levier du penalty** (`Piste 8`, `Verrou 1` sens B) : la fiche voyait un penalty concédé par Riga sous un arbitre qui en siffle ; Delajod en siffle un, pour Riga, sur un duel Hiroš - Siqueira dont le contact n'est pas décrit.
- **Jurkas** (`Ligne 5`, « en surplus mais en baisse ») : `3` arrêts sur `9` tirs cadrés subis, `6` buts ; karlobag décrit son dégagement imprécis sur le but de la `81e` et une frappe lointaine qui rebondit devant lui sur celui de la `53e` (part du gardien sur ce second but non tranchée). La baisse annoncée s'est prolongée ; sa part exacte face à la qualité des tirs est non mesurable au dossier (buts attendus cadrés absents).
- **Le volet « Borac mené »** (`Pistes 19 et 36`) : la fiche n'annonçait rien pour Borac mené ; la condition se réalise dès la `5e`. Borac change à la `57e` en étant mené `0 - 3`, et Riga marque encore sur un contre (`71e`) quand Borac doit s'ouvrir.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** (et lu par la fiche, sous condition) : l'affaiblissement de l'attaque de Borac sans Juričić, Herrera et Savić ; le gardien letton qui ferme. La lecture était écrite ; elle n'a pas été appliquée faute de reprise `H-1`.
- **Non lisible au dossier** : l'ampleur (`6` buts), qui vient d'une conversion lettone soudaine (`6` buts sur `9` tirs cadrés) et d'un but sur un dégagement imprécis de Jurkas (`81e`), plus une frappe qui rebondit devant lui (`53e`, part du gardien non tranchée).
- **Non tranché** : le contact du penalty, la faute réclamée sur Vuković avant le premier but, le côté des actions.

## 4. Ce que la note aurait dû dire

- **Note B `7,5 / 10` sur « Borac marque au moins un but »** : résultat non compatible avec la note **telle qu'elle a été laissée**. Un échec isolé ne calibre pas une note (`05` §1.5), mais ici les deux réserves écrites dans la note (Juričić titulaire, gardien letton) se sont réalisées contre Borac, et Herrera, Savić et Meijers manquaient aussi. Les poids donnés à ces réserves (`−0,3` pour Juričić, `−0,2` pour Pirić) traitaient comme une incertitude ce qui, une fois tranché, retirait le moteur de l'événement : sans Juričić ni Herrera, la fiche n'avait qu'une référence (Hearts, `0` but, `0,91` but attendu sur `84` minutes à l'extérieur). Avec la feuille, la note aurait dû être reprise sous le seuil de prédiction ou la prédiction retirée.
- **Note A `5,0 / 10`** : trop haute. L'issue et le score étaient suspendus à trois inconnues de feuille que la fiche nommait ; elles sont tombées dans le sens qui renversait l'issue.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Borac | plancher `1`, central `2`, plafond `2` | `0` but | Faux |
| `Verrou 1`, Riga | plancher `0`, central `1`, plafond `1` | `6` buts | Faux |
| `Verrou 2` | `1 - 0` à la pause, `1 - 1` en seconde période | `0 - 1` puis `0 - 5` | Faux |
| `Ligne 1` | signal modéré domicile, entame forte de Borac | Riga ouvre à la `5e`, gagne `0 - 6` | Faux |
| `Ligne 2` | Borac battu par plus forts ; Riga en panne de conversion | Riga marque `6` buts sur `9` tirs cadrés | Faux sur Riga |
| `Ligne 3` | cloison des compétitions | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | bilan domicile de Borac gonflé ; Riga encaisse `1` but par match contre son rang | Borac `0` but, Riga `0` encaissé | Juste sur le bilan gonflé ; faux sur « Riga encaisse » |
| `Ligne 5` | gardien letton décisif selon qui joue ; Jurkas en baisse | Pirić titulaire, `0` encaissé ; Jurkas `3` arrêts, `6` buts, dont un sur son dégagement imprécis (`81e`) | Juste |
| `Ligne 6` | trois cadres de Borac incertains ; Pirić et Siqueira de retour probable | Juričić, Herrera, Meijers ni titulaires ni entrants (banc non lu) ; Pirić et Siqueira titulaires | Juste (c'est la cause de l'échec) |
| `Ligne 7` | corners sans levier de prédiction | corners `3 - 8` | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | si Meijers et Herrera manquent ensemble, but letton plus probable sur la gauche de Borac | les deux ni titulaires ni entrants (banc non lu) ; côté des buts non décrit | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 2` | un amical de `2025`, sans effet | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 5` | aucune chute de seconde période annoncée | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 6` | enjeu à observer, sans poids | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 7` | Riga de Zanetti tient le ballon (plus de `50 %`) | `56,2 %` | Juste |
| `Piste 8` | penalty possible contre Riga sous Delajod, peu de cartons | penalty pour Riga ; `4` jaunes | Faux sur le sens du penalty ; juste sur les cartons |
| `Pistes 11 et 12` | Riga marque moins que son volume | `6` buts sur `19` tirs et `9` cadrés ; buts attendus absents | Faux (déduit des tirs cadrés) |
| `Piste 13` | entame forte de Borac ; Borac concède après la pause | `0 - 1` à la pause ; `0 - 5` après la pause, Borac mené | Faux sur l'entame ; juste sur la seconde période, par un autre mécanisme (Borac mené qui s'ouvre, pas meneur qui recule) |
| `Piste 14` | presse sans signe de bascule | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 16` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 17` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 18` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 19 et 36` volet « Riga mené » | Riga pousse et garde son bloc haut | — | Rien à juger : condition jamais réalisée (Riga jamais mené) |
| `Pistes 19 et 36` volet « Borac mené » | aucune annonce | réalisée dès la `5e` ; Borac change à la `57e` et concède encore en contre | Faux par omission (condition réalisée sans annonce) |
| `Piste 20` | Juričić en zone rouge possible, non tranché | ni titulaire ni entrant (banc non lu) ; cause non lue | Juste en direction ; cause non mesurable au dossier |
| `Piste 21a` | sans effet prévu | `4` jaunes, `0` rouge | Rien à juger : sans effet prévu au pré-match |
| `Piste 21b` | Badamosi, Samuel Pedro, Diop en retard ; Caio Ferreira et Ramires vers le haut | Badamosi (penalty), Pedro, Diop, Caio Ferreira buteurs | Faux sur la durée du retard |
| `Piste 22` | si deux des quatre (Herrera, Savić, Juričić, Deket) manquent, première période type Hearts | trois manquent ; premier tir cadré de Borac à la `43e` | Juste |
| `Piste 23` | sans effet (Ligne 7) | — | Rien à juger : annonce déjà jugée (`Ligne 7`) |
| `Piste 24` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 25` | Marinović change tard (`~70e`) et peu | premier changement à la `57e`, `4` changements | Faux (changé plus tôt, mené `0 - 3`) |
| `Piste 29` | `0 - 0` refusé ; Borac sprinter d'entame | but avant la pause, pour Riga à la `5e` | Juste sur le refus du `0 - 0` ; faux sur le sprinter d'entame |
| `Piste 30` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 31` | avec Pirić, transitions de Borac moins dangereuses | Pirić titulaire, `0` but et `0` grosse occasion manquée pour Borac | Juste sur le résultat ; mécanisme non vérifiable au dossier |
| `Piste 32` | Borac attaque à gauche ; couloir poreux de Riga variable | côté des actions non décrit | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 33` | sans Juričić ni Meijers, repli possible de Borac et but repoussé après la pause | condition réalisée (banc non lu) ; possession `43,8 %` ; aucun but de Borac | Rien à juger : non mesurable au dossier (hauteur du bloc absente) |
| `Piste 34` (observation) | corners `V1` en `1re` MT puis `V2` | corners `3 - 8` sur le match | Rien à juger : non mesurable au dossier (corners par mi-temps absents) |
| `Piste 35` | section `0` : inconnues de feuille nommées | toutes tranchées contre Borac | Juste sur les inconnues ; prédiction non reprise |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (processus `H-1`, bloquant)** : quand une Note B est écrite « conditionnée à la feuille H-1 » sur des joueurs qui portent le moteur de l'événement, la prédiction n'est pas livrée comme valable sans reprise datée avant le coup d'envoi ; si les conditions tombent contre elle, la prédiction est retirée ou réécrite. Ici, une variante prévue pour ce cas existait déjà dans la fiche et n'a pas été basculée.
- **Proposition (`Note B`, poids d'une réserve)** : une incertitude sur un joueur qui porte plus d'un tiers de la création ne se pèse pas à `−0,3` comme une réserve ordinaire : elle se traite comme une condition (la note vaut si le joueur joue), avec la note de remplacement écrite pour le cas contraire, appuyée sur le match de référence sans lui.
- **Confirmation (Cause n°3, création contre conversion)** : la « panne de conversion » de Riga était un déficit sur `5` matchs sans cause nommée ; il s'est inversé d'un coup (`6` buts sur `9` tirs cadrés). Un tel déficit ne sert ni à monter ni à baisser un plafond.

## 7. À reporter dans `acteurs/`

- **equipes/fk_borac_banja_luka.md** (à créer) : `17/12/2026`, Borac `0 - 6` Riga (pause `0 - 1`) ; `4-3-3` sans Juričić, Herrera, Meijers ni Savić (ni titulaires ni entrants ; banc non lu) ; `9` tirs, `5` cadrés, `43,8 %` du ballon ; premier tir cadré à la `43e` ; plus lourde défaite du club selon le titre, tronqué, de karlobag ; un titre de karlobag du `19/12` (article non lu) annonce le départ de Marinović.
- **equipes/riga_fc.md** (à créer) : `17/12/2026`, `4-1-4-1` sous Zanetti, `56,2 %` du ballon, `19` tirs, `9` cadrés, `6` buts de six buteurs différents ; avec Pirić et Siqueira de retour.
- **joueurs/mladen_jurkas.md** : `17/12/2026`, `6` buts encaissés, `3` arrêts ; but de la `53e` sur un rebond devant lui, but de la `81e` après son dégagement imprécis (karlobag) ; arrêt sur Badamosi à la `37e`.
- **joueurs/kenan_piric.md** (Riga, gardien, à créer) : `17/12/2026`, titulaire après sa suspension, `4` arrêts, `0` but encaissé.
- **joueurs/mohamed_badamosi.md** (à créer) : `17/12/2026`, titulaire (sorti à la `72e`), buteur sur penalty à la `49e`, passeur du `4e` but, barre à la `13e` ; fin de sa série sans but relevée par la fiche.
- **joueurs/samuel_pedro.md** (à créer) : `17/12/2026`, titulaire, buteur à la `60e`, averti à la `38e`.
- **joueurs/caio_ferreira.md** (à créer) : `17/12/2026`, entrant à la `45+2e` pour Galo, buteur à la `53e` d'une frappe de loin ; deuxième but d'entrant en phase de ligue selon la fiche (après Pafos).
- **joueurs/meissa_diop.md** (Riga, à créer) : `17/12/2026`, passeur à la `5e`, buteur à la `71e` sur contre.
- **joueurs/amer_hiros.md** (à créer) : `17/12/2026`, `4` tirs dont `3` cadrés (tips.gg), seul tireur régulier de Borac ; duel avec Siqueira à l'origine du penalty.
- **joueurs/luka_juricic.md** (à créer) : `17/12/2026`, ni titulaire ni entrant (banc non lu) après sa sortie à la `6e` à Hearts ; fin de saison probable selon un titre de karlobag (article non lu).
- **entraineurs/vinko_marinovic.md** (à créer) : `17/12/2026`, premier changement à la `57e` (mené `0 - 3`), `4` changements.
- **entraineurs/didier_zanetti.md** (à créer) : `17/12/2026`, `4-1-4-1`, double changement à la pause, l'entrant Caio Ferreira marque à la `53e`.
- **arbitres/willy_delajod.md** (à créer) : `17/12/2026`, Borac - Riga ; `4` jaunes, `0` rouge, `1` penalty (pour Riga, confirmé par la vidéo) ; premier but validé par la vidéo malgré une faute réclamée ; `42` fautes sifflées au total (`18 + 24`).

[Claude — Claude Duet]
