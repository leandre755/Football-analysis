# Reverse-analyse — Ajax `1 - 2` Getafe

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` et dernière journée, jeudi `17/12/2026`, `20:00` UTC, Johan Cruijff ArenA, Amsterdam. Arbitre : Antoni Bandić (t-online ; celui qu'annonçait la fiche d'avant-match), `51 477` spectateurs (t-online, Sky Sport Allemagne). Entraîneurs : Míchel (Ajax), José Bordalás (Getafe), selon t-online ; Bordalás était donc sur le banc.
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/01_ajax_vs_getafe.md` (composition officielle `null`, aucune reprise `H-1` datée trouvée dans le dossier). Les rangs (`10e` contre `25e`), chiffres de la compétition et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026` vers `10:35` UTC) : t-online (téléscripteur : pause, buts, passeurs et actions, carton rouge, cartons jaunes, onzes et gardiens remplaçants, remplacements, statistiques), Sky Sport Allemagne onglet « Daten » et page match (pause, buts, cartons avec minutes, possession, tirs, tirs cadrés, grosses occasions manquées, corners, fautes, hors-jeu, arrêts, passes), karlobag.eu (récit : action du but de Bouwman, incident du rouge, occasions, déclaration de Bordalás), NH Nieuws (minutes des buts de Getafe, gardien d'Ajax).
- **Données manquantes** : buts attendus ; découpage par mi-temps des tirs et des corners ; bancs de joueurs de champ (t-online ne donne que les gardiens remplaçants) ; postes exacts dans le match (les lignes ci-dessous sont **déduites** de l'ordre de t-online et des systèmes qu'il affiche, `4-3-3` pour Ajax, `5-3-2` pour Getafe) ; nature exacte de la faute d'Arokodare (t-online : « Tätlichkeit », puis « décision VAR : carton modifié » sans dire en quoi ; Sky donne bien un rouge à la `5e`) ; motif de la sortie d'Abqar à la `35e`. Petites divergences : carton de Lucas Rosa à la `90+1e` (t-online) ou `90+2e` (Sky) ; quelques minutes de remplacement décalées d'une minute dans le texte de t-online (son tableau fait foi ici). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx ajax_getafe_17_12.xlsx --out-md ajax_getafe_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Ajax devant) | `1 - 0` | **Exact** |
| Score final | `2 - 0` (central), variantes `2 - 1` et `1 - 0` | `1 - 2` | Raté |
| `MT / Fin` | `V1 / V1` | `V1 / V2` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V1` (`1 - 0` puis `1 - 0`) | `V1 / V2` (`1 - 0` puis `0 - 2`) | Raté |
| **Prédiction principale : Getafe marque au plus `1` but** | Note B `7,0 / 10` | `2` buts de Getafe | **ÉCHEC** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Le fait du match** : Tolu Arokodare (Ajax) est exclu à la `5e` (Sky ; t-online note le carton à la `5e` pour un geste violent, puis une décision de l'assistance vidéo). Selon karlobag, l'incident l'oppose à Abdel Abqar et suit une faute de Sebastián Boselli sur Rayane Bounida (Boselli averti à la `4e`). Ajax joue donc environ `85` minutes à dix.
- **Buts** (score recalculé à chaque but) : `21'` Aaron Bouwman (`1 - 0`), frappe du pied droit de loin, passe de Sofyan Amrabat (t-online ; karlobag : après une longue course balle au pied) ; `83'` Alberto Risco (`1 - 1`), du gauche depuis le centre de la surface après un geste individuel, passe d'Andrés García (t-online, karlobag, NH Nieuws) ; `87'` Zaid Romero (`1 - 2`), de la tête à bout portant **sur corner**, passe de Borja Mayoral (t-online ; NH Nieuws confirme la tête). Aucun penalty.
- **Occasions et ballon (Ajax à domicile - Getafe à l'extérieur, match entier)** : tirs `13 - 30`, avantage Getafe ; tirs cadrés `6 - 9` ; arrêts `7` pour le gardien d'Ajax, `5` pour celui de Getafe (Sky, cohérent avec les tirs cadrés et les buts) ; grosses occasions manquées `0 - 1` ; possession `49,9 % - 50,1 %` ; corners `2 - 6`, avantage Getafe ; passes `443 - 408`, réussite `83,7 % - 87,7 %` ; hors-jeu `0 - 3` (Sky, t-online). Occasions décrites par karlobag : tête d'Iván Azón sur la barre, Brandt et Tsigankov stoppés par Soria (minutes non données). Buts attendus : absents. Part de ces totaux à dix contre onze : la quasi-totalité du match (dès la `5e`) ; part par mi-temps non isolable au dossier.
- **Discipline** : fautes `9 - 13` (Ajax - Getafe) ; rouge : Arokodare (Ajax, `5e`) ; jaunes `1 - 5` : Boselli (`4e`), Mario Martín (`25e`), Abqar (`28e`), Zaid Romero (`88e`, célébration), Ünal (`90+2e`) pour Getafe, Lucas Rosa (`90+1e` ou `90+2e`) pour Ajax.

## 2. Composition et lecture d'entraîneur

- **Ajax (Míchel, `4-3-3` selon t-online)** : ter Stegen (gardien, titulaire) ; Lucas Rosa, Kehrer (titulaire sorti à la `88e`), Baas, Bouwman (titulaires, défense déduite ; Bouwman buteur) ; Amrabat (titulaire, passeur), Brandt (titulaire sorti à la `71e`), Gloukh (titulaire sorti à la `62e`) ; Tsigankov (titulaire sorti à la `62e`), Bounida (titulaire sorti à la `72e`), Arokodare (titulaire exclu à la `5e`). Entrants : Gaaei (entrant à la `62e` pour Tsigankov), Ouazane (entrant à la `62e` pour Gloukh), Klaassen (entrant à la `71e` pour Brandt), Abdalla (entrant à la `72e` pour Bounida), Marcos Leonardo (entrant à la `88e` pour Kehrer). Banc sans entrer : Paes et Heerkens (gardiens).
- **Joueurs d'Ajax annoncés au pré-match** : ter Stegen, « blessé » (titulaire : **écart**) ; Paes, gardien attendu (banc sans entrer : **écart**) ; Marcos Leonardo, « blessé » (entrant à la `88e` : **écart**) ; Arokodare, finisseur principal (titulaire exclu à la `5e`) ; Klaassen, relayeur du onze probable (entrant à la `71e`) ; Gaaei, latéral droit du dernier onze connu (entrant à la `62e`) ; Gloukh, Bounida, Brandt, Amrabat, Baas, Bouwman, Lucas Rosa (titulaires, conformes) ; Kehrer et Tsigankov, sur le banc du dernier onze connu (titulaires) ; Wijndal, Dolberg, Mokio, blessés annoncés (ni titulaires ni entrants ; banc non lu) ; Torrents, Edvardsen, Adingra, Bissouma (ni titulaires ni entrants ; banc non lu). Système : `4-3-3`, conforme.
- **Getafe (José Bordalás, `5-3-2` selon t-online)** : Soria (gardien, titulaire) ; Davinchi (titulaire sorti à la `45e`), Abqar (titulaire sorti à la `35e`), Mario Martín, Gudelj, Boselli (titulaires) ; Francho Serrano (titulaire sorti à la `69e`), Andrés García (titulaire, passeur du `1 - 1`), Zaid Romero (titulaire, buteur du `1 - 2`) ; Ünal, Azón (titulaire sorti à la `81e`). La répartition entre défense et milieu est déduite. Entrants : Mojica (entrant à la `35e` pour Abqar), Satriano (entrant à la `45e` pour Davinchi), Risco (entrant à la `69e` pour Francho Serrano, buteur à la `83e`), Mayoral (entrant à la `81e` pour Azón, passeur du `1 - 2`). Banc sans entrer : Letáček et Diego Ferrer (gardiens).
- **Joueurs de Getafe annoncés au pré-match** : Terrats, titulaire ou blessé selon le pack (ni titulaire ni entrant ; banc non lu) ; Djené, Kiko, Mangala, blessés annoncés (ni titulaires ni entrants ; banc non lu) ; Boselli, statut `null` (titulaire) ; Abqar, option de charnière (titulaire sorti à la `35e`) ; Davinchi, cité pour la relance (titulaire sorti à la `45e`) ; Gudelj, charnière annoncée (titulaire, poste exact non donné) ; « Abner Romero », charnière du dernier onze connu (les sources lues nomment le titulaire et buteur « Zaid Romero » ; identité avec le joueur de la fiche **non tranchée**) ; Mojica, latéral gauche du dernier onze (entrant à la `35e`) ; Satriano, attaquant du dernier onze (entrant à la `45e`) ; Andrés García, ailier au poste de latéral droit annoncé (titulaire, poste exact non donné) ; Mayoral, Risco (entrants) ; Soria, Francho Serrano, Mario Martín, Azón, Ünal (titulaires). Système : `5-3-2` selon t-online, pas le bloc à quatre (`4-1-4-1` ou `4-4-2`) attendu.
- **Lecture d'entraîneur** (`Pistes 25, 35`) : Míchel fait son premier changement à la `62e` (double), dans la fenêtre annoncée (`56e`-`69e`). Bordalás, mené `0 - 1` à la pause, fait entrer Satriano à la `45e` après un changement déjà fait à la `35e` (Abqar, motif non donné), puis Risco à la `69e` et Mayoral à la `81e` : ses deux derniers entrants font les deux buts (Risco buteur, Mayoral passeur).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Ajax à dix dès la `5e`** : Arokodare est exclu ; le match analysé, onze contre onze, dure cinq minutes. La lecture de la fiche (Ajax avec le ballon contre un bloc d'attente) ne s'applique plus.
2. **Ajax mène quand même `1 - 0` de la `21e` à la `83e`** : frappe de loin de Bouwman, défenseur central. Selon karlobag, Bordalás a jugé son équipe « trop pressée » en première mi-temps, ce qui expliquerait peu d'occasions nettes malgré la supériorité numérique (part des tirs par mi-temps non isolable au dossier).
3. **Getafe tire `30` fois et renverse tard** : sur le match entier, `30` tirs contre `13`, `9` cadrés contre `6`, `6` corners contre `2`, avec un ballon partagé (`50 %`). Ter Stegen fait `7` arrêts. Les deux buts viennent entre la `83e` et la `87e` : un geste individuel de Risco (entré à la `69e`), puis une tête de Zaid Romero sur un corner frappé ou remis par Mayoral (entré à la `81e`).

### 3.2 Ce qui a tenu

- **Le score de la pause** (`Verrou 2`, `Piste 29`) : `1 - 0`, exact. La fiche le retenait « avec une lisibilité faible » sur un pilonnage d'usure d'Ajax à onze ; il est obtenu à dix, sur une frappe de loin d'un défenseur central. Le score est juste, le chemin est différent : le mécanisme écrit (l'usure du bloc) n'est pas celui du but.
- **Getafe muet avant la pause** (`Piste 13`) : la fiche écrivait que Getafe n'avait jamais marqué avant la pause dehors, parce qu'à `0 - 0` Bordalás garde son bloc et ne sort pas. `0` but de Getafe avant la pause, alors qu'il jouait à onze contre dix depuis la `5e`. Le moteur écrit (bloc bas à `0 - 0`) n'est pas vérifiable ici : Getafe a été mené dès la `21e`, et la déclaration de Bordalás (« trop pressée ») décrit une équipe qui cherchait à marquer, pas qui attendait.
- **Getafe encaisse** (`Piste 1`) : `1` but, comme annoncé (« Getafe encaisse au moins `1` but »). Il vient d'une frappe de loin d'un défenseur, pas d'une faille de la charnière recomposée : le mécanisme (axe sans Djené) n'est pas confirmé par l'action.
- **Les entrants de Míchel dans la fenêtre annoncée** (`Piste 25`) : double changement à la `62e`.

### 3.3 Pourquoi `1 - 2` au lieu de `2 - 0`

- **L'expulsion de la `5e` a changé le match** : la prédiction reposait, selon la fiche, sur une création extérieure faible de Getafe « produite par le bloc d'attente de Bordalás », face à un Ajax qui concède `1,4` grosse occasion par réception. À onze contre dix pendant `85` minutes, Getafe n'a plus besoin d'attendre : `30` tirs, plus du double de ses `13,3` par déplacement selon la fiche. *Création* : `30` tirs, `9` cadrés, `6` corners. *Conversion*, à part : `2` buts sur `9` tirs cadrés, tous deux dans les sept dernières minutes, par un entrant (Risco) et sur corner (Zaid Romero, servi par l'entrant Mayoral). La condition qui portait la prédiction (onze contre onze, Getafe en attente) a disparu à la `5e` ; ce n'était pas lisible avant le match. La fiche ne nommait aucun risque d'exclusion côté Ajax (sa `Piste 21a` ne regardait que Getafe).
- **Le but sur corner, que la fiche excluait comme levier** (`Verrou 1`, sens B ; section `3.C`) : la fiche écrivait que Getafe n'avait « pas de levier de balles arrêtées démontré » (`2` buts sur `11` en `7` matchs). Le but décisif vient d'un corner. Un seul corner décisif ne prouve pas un levier ; mais Getafe a obtenu `6` corners, et le corner devient plus probable quand une équipe pousse à onze contre dix pendant tout le match. La fiche avait donné à la balle arrêtée le rôle de « seule porte » vers un but de Getafe ; à onze contre dix, il y en avait deux de plus : le volume et le temps.
- **La finition getafienne en déficit** (`Piste 21b`, `Ligne 5`) : la fiche plaçait Satriano, Mayoral, Risco et Azón « vers le bas ». Risco marque (entrant), Mayoral donne le but décisif (entrant), Azón touche la barre, Satriano (entrant à la `45e`) ne marque pas. Le déficit de Risco (`-0,5` selon la fiche) était faible ; un seul but ne dit rien d'une tendance, mais la fiche avait compté ce déficit comme une cause de la note (`+0,3` en conversion) sans distinguer les petits écarts des gros.
- **Le volet « Getafe mené » de la `Piste 19/36`** : la fiche annonçait « si Ajax mène à la pause, Getafe marque au plus `1` but en seconde période », sur l'exemple d'Iberia où Getafe mené n'avait pas réagi (à dix dès la `60e`). Ici, Getafe mené à la pause marque `2` fois après la pause, à onze contre dix. Le volet était posé à effectifs égaux ; la référence d'Iberia était elle-même un match où Getafe était en infériorité numérique : la configuration s'est inversée.
- **Le volet « Ajax mène »** : la fiche écrivait qu'Ajax, menant chez lui, ne recule pas et gagne la seconde période (`5 : 2` sur `3` matchs). Ajax perd la seconde période `0 - 2` ; à dix, ce volet n'était plus applicable tel quel.
- **Les gardiens et les absents** (`Lignes 5, 6`) : ter Stegen, annoncé blessé, débute et fait `7` arrêts ; Paes reste sur le banc. Marcos Leonardo, annoncé blessé, entre à la `88e`. Getafe aligne une défense à cinq. Ces écarts de feuille viennent d'un pack qui n'était qu'un dernier onze connu ; aucun n'a décidé du résultat autant que l'expulsion.

### 3.4 Hasard ou lisible avant le match ?

- **Hasard** : l'exclusion d'Arokodare à la `5e`, qui a mis Ajax à dix pour `85` minutes.
- **Lisible** : Getafe muet avant la pause, Ajax devant à la pause, les entrants de Míchel après la `60e`, Getafe qui encaisse au moins `1` but.
- **Mal lu** : le refus de la balle arrêtée comme voie de but getafienne ; les statuts de ter Stegen et Marcos Leonardo ; le schéma de Getafe (cinq derrière).
- **Non tranché** : la nature exacte du rouge après l'assistance vidéo, la répartition des tirs de Getafe par mi-temps.

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « Getafe marque au plus `1` but »** : un échec ne contredit pas à lui seul une note de `7,0` (un seul match ne calibre pas une note, `05` §1.5). Le frein nommé (`-0,3`, scénario de poursuite : Getafe doit gagner et Ajax concède en seconde période quand il mène) s'est réalisé, mais par une cause que la fiche n'avait pas écrite : une expulsion d'Ajax à la `5e`. Avant ce fait, rien dans la fiche ne contredisait la note ; après lui, la prédiction n'avait plus de support. L'apport affiché (`+0,1`, « notre lecture n'ajoute rien ») reste cohérent : la lecture n'avait pas trouvé d'avantage sur la fréquence habituelle.
- **Note A `5,5 / 10`** : compatible. La pause est exacte, la fin est fausse dans l'issue ; la fiche écrivait elle-même une lisibilité du rythme « faible, bascule ouverte ».

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Getafe | plancher `0`, central `0`, plafond `1` (seule porte : balle arrêtée, gardien d'Ajax peu documenté, couloir gauche d'Ajax) | `2` buts, dont `1` sur corner, à onze contre dix | Faux |
| `Verrou 1`, Ajax | plancher `1`, central `2`, plafond `3` | `1` but, à dix dès la `5e` | Dans la fourchette (plancher) ; centre faux |
| `Verrou 2` | `1 - 0` à la pause, puis `1 - 0` en `2e` MT | `1 - 0` à la pause, `0 - 2` en `2e` MT | Juste à la pause ; faux en `2e` MT |
| `Piste 29` | pilonnage d'usure d'Ajax avant la pause, `0 - 0` non retenu | `1 - 0` à la pause, but de loin d'un défenseur, Ajax à dix | Juste sur le score ; mécanisme non confirmé |
| `Piste 13` | Getafe ne marque pas avant la pause dehors | `0` but de Getafe avant la pause, à onze contre dix | Juste sur l'événement ; moteur (bloc bas à `0 - 0`) non vérifiable |
| `Piste 1` | Getafe encaisse au moins `1` but (charnière recomposée) | `1` but, frappe de loin de Bouwman | Juste sur l'événement ; mécanisme non confirmé |
| `Piste 19/36` volet « Getafe mené » | si Ajax mène à la pause, Getafe marque au plus `1` but en `2e` MT | Getafe mené à la pause marque `2` fois en `2e` MT | Faux (volet posé à onze contre onze, joué à onze contre dix) |
| `Piste 19/36` volet « Ajax mène » | ne recule pas, gagne la `2e` MT, but de consolation possible | perd la `2e` MT `0 - 2` à dix | Faux |
| `Piste 36`, à `0 - 0` | Getafe reste bas | `0 - 0` de la `5e` à la `21e` seulement, à onze contre dix ; tirs par période absents | Rien à juger : non mesurable au dossier (tirs et positions par période absents) |
| `Piste 25` | Míchel lance ses entrants entre la `56e` et la `68e` ; Bordalás change à la `46e` mené | double changement d'Ajax à la `62e` ; Satriano entrant à la `45e` | Juste |
| `Piste 35`, onzes annoncés | Paes, Klaassen, Gaaei titulaires ; ter Stegen et Marcos Leonardo blessés ; Getafe à quatre derrière | ter Stegen titulaire, Paes banc sans entrer, Marcos Leonardo entrant à la `88e`, Klaassen et Gaaei entrants ; Getafe à cinq | Faux |
| `Piste 6` | onze getafien remanié (`5` titulaires changés ou plus) renforcerait le plafond | `3` ou `4` changements par rapport au dernier onze connu (déduit ; identité de Romero non tranchée) | Rien à juger : condition jamais réalisée (moins de `5` titulaires changés, compte déduit) |
| `Piste 7` | à réactiver si Bordalás n'est plus sur le banc | Bordalás sur le banc | Rien à juger : non activée au pré-match |
| `Piste 21b`, Getafe | Satriano, Mayoral, Risco, Azón vers le bas | Risco buteur, Mayoral passeur, Azón sur la barre, Satriano `0` but | Faux sur Risco et Mayoral |
| `Piste 21b`, Ajax | Arokodare, Bounida, Klaassen, Gloukh vers le haut | Arokodare exclu à la `5e` ; seul but d'Ajax par Bouwman | Rien à juger : condition jamais réalisée (finisseur principal exclu à la `5e`) |
| `Piste 21a` | match haché côté getafien (annonce faible, sans prédiction) | `13` fautes et `5` jaunes pour Getafe ; rouge pour Ajax, non prévu | Juste sur Getafe ; le rouge d'Ajax n'était pas envisagé |
| `Piste 32` | si Getafe marque dans le jeu, l'action vient plutôt de sa droite | Risco servi par Andrés García ; côté de l'action non décrit | Rien à juger : non mesurable au dossier (côté de l'action absent) |
| `Piste 22` | couloir droit getafien (ailier au poste de latéral) exposé à la gauche d'Ajax | but d'Ajax de loin par Bouwman ; couloirs absents | Rien à juger : non mesurable au dossier (côté des attaques absent) |
| `Piste 30` | sans Djené, plus de jeu long vers Ünal | longueur des passes absente | Rien à juger : non mesurable au dossier (types de passes absents) |
| `Pistes 11 et 12` | petits tirs de Getafe ; rebond d'Ajax lié à ses finisseurs | `30` tirs de Getafe ; Arokodare exclu | Rien à juger : annonce déjà jugée (Piste 21b et `Verrou 1`) |
| `Ligne 5` | Paes peu documenté ; Soria en déficit | ter Stegen titulaire (`7` arrêts) ; Soria `5` arrêts sur `6` tirs cadrés | Rien à juger : condition jamais réalisée (Paes n'a pas joué ; Soria non jugeable sans buts attendus cadrés) |
| `Ligne 6` | Getafe amputé en défense et en création ; Ajax garde Arokodare | Getafe à cinq derrière ; Arokodare exclu à la `5e` | Rien à juger : condition jamais réalisée (Ajax à dix dès la `5e`) |
| `Lignes 1, 2, 4` | Ajax supérieur à domicile, Getafe faible dehors | Ajax perd `1 - 2` à dix ; Getafe `30` tirs | Faux sur le résultat ; condition (onze contre onze) rompue à la `5e` |
| `Pistes 23, 34` et `Ligne 7` | avantage Ajax aux corners en `1re` MT, hausse getafienne après la pause (observation) | corners `2 - 6` (Ajax - Getafe) sur le match ; découpage absent | Rien à juger : non mesurable au dossier (corners par mi-temps absents) |
| `Piste 8` | profil arbitral de jeunes, poids nul | `1` rouge, `6` jaunes | Rien à juger : sans effet prévu au pré-match |
| `Piste 14` | crise de Getafe, bascule de sens inconnu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 16, 31` | sans effet prévu (Getafe à cinq non prouvé ; centres) | Getafe aligné à cinq selon t-online | Rien à juger : sans effet prévu au pré-match |
| `Piste 33` | repli getafien bas sans Djené ni Kiko possible : prolongerait le `0 - 0` d'entame et retarderait le but ajacide, sans changer le plafond de Getafe | Getafe à cinq selon t-online ; Ajax à dix dès la `5e`, but d'Ajax à la `21e` | Rien à juger : non mesurable au dossier (hauteur du bloc getafien et tirs par période absents ; Ajax à dix dès la `5e`) |
| `Ligne 3` | cloison des compétitions | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 2, 5` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 17, 18, 20, 24` | non activées | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Constat (hasard, sans règle nouvelle)** : la cause principale est une exclusion à la `5e`. Elle ne se lisait pas avant le match ; aucune règle ne doit être tirée de ce seul fait.
- **Proposition (`Piste 19/36`)** : chaque volet « mené » s'écrit avec l'effectif sous lequel il a été observé ; la référence d'Iberia (Getafe à dix) ne valait pas pour un Getafe à onze, et encore moins à onze contre dix.
- **Proposition (`Verrou 1`, sens B)** : quand une équipe va poursuivre le score (« doit gagner », selon la fiche), la balle arrêtée ne s'écarte pas sur sa fréquence passée (`2` buts sur `11`) : le nombre de corners monte avec la poussée (ici `6`), et la balle arrêtée reste une porte au même titre que le jeu.
- **Point de collecte** : le pack donnait ter Stegen et Marcos Leonardo blessés ; tous deux ont joué. Un dernier onze connu et une liste de blessés recopiés sans date ne fixent pas un statut.

## 7. À reporter dans `acteurs/`

- **equipes/ajax.md** (à créer) : `17/12/2026`, Ajax `1 - 2` Getafe (pause `1 - 0`) ; à dix dès la `5e` (Arokodare) ; mène de la `21e` à la `83e` ; encaisse `2` buts entre la `83e` et la `87e`, dont un sur corner ; sur le match entier, `13` tirs contre `30`, `50 %` du ballon ; `4-3-3`.
- **equipes/getafe.md** (à créer) : `17/12/2026`, gagne à Amsterdam à onze contre dix ; `5-3-2` selon t-online ; `0` but avant la pause, `2` après la `83e` ; `30` tirs dont `9` cadrés, `6` corners ; `13` fautes, `5` jaunes.
- **joueurs/tolu_arokodare.md** (à créer) : `17/12/2026`, exclu à la `5e` (geste violent selon t-online, revu par l'assistance vidéo ; incident avec Abqar selon karlobag).
- **joueurs/aaron_bouwman.md** (à créer) : `17/12/2026`, défenseur central titulaire, buteur à la `21e` d'une frappe de loin du pied droit, passe d'Amrabat.
- **joueurs/** gardiens : Ajax, Marc ter Stegen titulaire malgré une blessure annoncée par le pack, `7` arrêts (Sky) ; Paes banc sans entrer ; Getafe, Soria titulaire, `5` arrêts.
- **joueurs/alberto_risco.md** (à créer) : `17/12/2026`, entrant à la `69e` pour Francho Serrano, buteur à la `83e` du gauche depuis le centre de la surface (passe d'Andrés García).
- **joueurs/zaid_romero.md** (à créer) : `17/12/2026`, titulaire, buteur de la tête sur corner à la `87e` (passe de Mayoral), averti à la `88e`.
- **joueurs/borja_mayoral.md** (à créer) : `17/12/2026`, entrant à la `81e` pour Azón, passeur du `1 - 2` sur corner.
- **joueurs/marcos_leonardo.md** (à créer) : `17/12/2026`, entrant à la `88e` pour Kehrer, alors que le pack le donnait blessé.
- **entraineurs/jose_bordalas.md** (à créer) : `17/12/2026`, sur le banc malgré l'altercation du `13/12` ; `5-3-2` ; Satriano à la `45e` mené `0 - 1` ; ses entrants de la `69e` (Risco) et de la `81e` (Mayoral) font les deux buts.
- **entraineurs/michel.md** (à créer) : `17/12/2026`, à dix dès la `5e`, double changement à la `62e` (Gaaei, Ouazane), Klaassen à la `71e`, Abdalla à la `72e`, Marcos Leonardo à la `88e`.
- **arbitres/antoni_bandic.md** (à créer) : `17/12/2026`, Ajax - Getafe ; `1` rouge à la `5e` après assistance vidéo, `6` jaunes, `22` fautes au total, `0` penalty (Sky, t-online).

[Claude — Claude Duet]
