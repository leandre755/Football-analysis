# Reverse-analyse — Inter Club d'Escaldes `0 - 0` AGF

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` journée, jeudi `17/12/2026`, `20:00` UTC, Estadi de la FAF d'Encamp (Andorre). Arbitre : Dominik Starý (t-online). Spectateurs : `1 387` (t-online).
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/02_inter_club_d_escal_vs_agf.md` (compositions officielles inconnues, aucune reprise `H-1` trouvée dans la fiche ni dans `INDEX.md`). Les rangs, séries et chiffres d'avant-match cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : t-online (téléscripteur : occasions minute par minute, but refusé, cartons, remplacements, systèmes, statistiques), Sky Sport Allemagne (page match, onglets « Daten » et « Aufstellung » : statistiques détaillées, titulaires, bancs, remplacements). Aucun compte rendu de presse lu.
- **Données manquantes** : buts attendus, découpage par mi-temps des statistiques, postes exacts des titulaires (systèmes donnés par t-online, répartition des joueurs **déduite**), motif de l'annulation du but de Rafinha (`34e`), côté des occasions. Écart entre sources sur un titulaire d'Escaldes : t-online cite un « Modric » au milieu, Sky cite Pablo Molina à sa place ; la liste Sky est retenue, l'écart est **non tranché**. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx inter_escaldes_agf_17_12.xlsx --out-md inter_escaldes_agf_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (AGF devant) | `0 - 0` | Raté |
| Score final | `1 - 2` (central), variantes `0 - 2` et `1 - 1` | `0 - 0` | Raté |
| `MT / Fin` | `V2 / V2` | `X / X` | Raté |
| `1re MT / 2e MT` séparées | `V2 / X` (`0 - 1` puis `1 - 1`) | `X / X` (`0 - 0` puis `0 - 0`) | Raté |
| **Prédiction principale : AGF marque au moins un but** | Note B `6,8 / 10` (piégeux) | `0` but d'AGF | **ÉCHEC** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : aucun. Rafinha (Escaldes) marque à la `34e`, but annulé après vidéo (t-online), motif non donné : non tranché.
- **Occasions et ballon (Escaldes à domicile - AGF à l'extérieur, match entier, Sky « Daten » ; t-online concordant)** : tirs `10 - 17`, avantage AGF ; cadrés `5 - 5` ; non cadrés `2 - 7` ; contrés `3 - 5` ; arrêts des gardiens `5 - 5` (Javi Díaz `5`, Hedenstad Christiansen `5`) ; grosses occasions manquées `1 - 4`, désavantage AGF ; occasions créées `8 - 16` ; ballons touchés dans la surface adverse `13 - 57` ; centres `7 - 22` (`1` et `5` réussis) ; possession `43,5 % - 56,5 %`, avantage AGF ; corners `1 - 6`, avantage AGF ; hors-jeu `0 - 0`. Part de ces totaux par mi-temps : non isolable au dossier. Buts attendus : absents des sources lues.
- **Occasions nommées par t-online** : AGF — Bech (`2e`, à côté ; `60e`, arrêté), Emmery (`14e`, à côté ; `25e`, au-dessus ; `69e`–`70e`, deux tirs non cadrés), Bogere (`41e`, tête à côté ; `46e` et `54e`, arrêtés), Tchamche (`64e`–`66e`, tir et tête arrêtés), Andersen (`73e`, tête au-dessus). Escaldes — Berlanga (`9e`, de loin au-dessus ; `59e`, arrêté), Rafinha (`17e` et `53e`, arrêtés ; `34e`, but annulé), Chouaib (`44e` et `89e`, arrêtés).
- **Discipline** : fautes `8 - 11`, AGF en commet le plus ; jaunes `0 - 2` (Knudsen `74e`, Arnstad `80e`, tous deux d'AGF) ; `0` rouge ; aucun penalty mentionné par les sources.

## 2. Composition et lecture d'entraîneur

- **Inter Club d'Escaldes (Joel Martínez selon la fiche, `4-2-3-1` selon t-online)**, titulaires lus sur Sky « Aufstellung », postes **déduits** : Javi Díaz (gardien) ; Álex Sánchez, Pochettino, Torres, Hernández ; López, Molina (t-online : « Modric », écart non tranché) ; Diaby (sorti à la `85e`), Chouaib, Berlanga ; Rafinha (sorti à la `66e`). Entrants : Borja Arellano (entrant à la `66e` pour Rafinha), Víctor Alonso (entrant à la `85e` pour Diaby). Banc sans entrer : Freixanet, Lafarge, M. Rodríguez, Rosária, Prelado.
- **Joueurs d'Escaldes annoncés au pré-match** (dernier onze connu, `5-3-1-1`) : Javi Díaz, Álex Sánchez, Hernández, Pochettino, Torres, López, Chouaib (titulaires, conformes) ; Pablo Molina (titulaire selon Sky ; non cité par t-online) ; Víctor Alonso (entrant à la `85e` pour Diaby) ; Lafarge (banc sans entrer) ; Lamine Diaby (identité avec « M. Diaby », titulaire sorti à la `85e`, **non tranchée** : Sky écrit « M Diaby », t-online « Mamadou Diaby ») ; Borja Arellano, « gardé pour l'entrée de l'heure de jeu » (entrant à la `66e`) ; Domi Berlanga, présence à revérifier (titulaire) ; Soule Sidibe (absent des deux listes). Rafinha, titulaire en pointe, n'était pas cité par la fiche. Système : `4-2-3-1`, défense à quatre comme la fiche le jugeait probable à domicile (`4-3-3` ou `4-1-4-1`), pas le `5-3-1-1` de Getafe.
- **AGF (Jakob Poulsen selon la fiche, `3-4-3` selon t-online)**, titulaires lus sur Sky « Aufstellung », postes **déduits** : Hedenstad Christiansen (gardien) ; Knudsen, Arnstad, Mølgaard (alignés en défense par t-online) ; McCowatt (sorti à la pause : `45+4e` selon t-online, `46e` selon Sky), Kahl, Rösler, Andersen (sorti à la `81e`) ; Bogere (sorti à la `62e`), Bech (sorti à la `62e`), Emmery (sorti à la `72e`). Entrants : Solbakken (entrant à la pause pour McCowatt), Tchamche (entrant à la `62e` pour Bogere), Sebastian Jørgensen (entrant à la `62e` pour Bech), Gift Links (entrant à la `72e` pour Emmery), Carstensen (entrant à la `81e` pour Andersen). Banc sans entrer : Jønsson, Kristjánsson, M. Anderson, Callø, Lyhne, van der Raad, M. Camara.
- **Joueurs d'AGF annoncés au pré-match** (dernier onze connu, `3-4-2-1`) : Jesper Hansen, gardien du dernier onze (absent des deux listes) ; Hedenstad Christiansen, gardien probable (titulaire) ; Mølgaard, Rösler, Arnstad, Knudsen, Bech, McCowatt, Emmery (titulaires ; Emmery titulaire alors que la fiche le voyait plutôt en arme de banc, ou titulaire si le onze de coupe était reconduit) ; Grétarsson (absent des deux listes) ; Gift Links, piston gauche « probable » (entrant à la `72e` : **écart**) ; Tchamche (entrant à la `62e`) ; Jacob Andersen (titulaire) ; Bogere, arme de banc annoncée (titulaire) ; Carstensen (entrant à la `81e`) ; Kahl, Callø (Kahl titulaire, Callø banc sans entrer) ; Nicolai Poulsen, Tingager, Serra, Yakob, blessés selon la fiche (absents des deux listes).
- **Lecture d'entraîneur** (`Piste 35`, section `0`) : la fiche avait bien lu le gardien probable d'AGF (Hedenstad Christiansen), la défense à trois danoise, la défense à quatre d'Escaldes à domicile et l'entrée d'Arellano autour de l'heure (`66e`). Elle s'est trompée sur le statut de Links (entrant) et de Bogere et Emmery (titulaires). Poulsen a fait son double changement offensif à la `62e`, dans la fourchette annoncée (`60e`–`65e`), précédé d'un changement à la pause non annoncé (McCowatt, motif non donné).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **AGF tient le ballon et entre dans la surface, Escaldes a la seule « réussite » de la mi-temps** : sur le match entier, `56,5 %` du ballon, `57` ballons touchés dans la surface andorrane contre `13`, `22` centres contre `7` pour AGF. En première mi-temps, t-online note `5` tentatives danoises (Bech, Arnstad contré, Emmery deux fois, Bogere de la tête) sans tir cadré nommé, et le but annulé de Rafinha (`34e`) pour Escaldes.
2. **Après la pause, les tirs cadrés danois se succèdent sans but** : Bogere (`46e`, `54e`), Bech (`60e`), Tchamche (`64e`–`66e`) sont arrêtés ; Emmery (`69e`–`70e`) et Andersen (`73e`) ne cadrent pas. Javi Díaz finit avec `5` arrêts.
3. **Escaldes garde une menace rare** : `5` tirs cadrés sur `10`, dont Chouaib à la `89e`, tous arrêtés par Hedenstad Christiansen (`5` arrêts).

### 3.2 Ce qui a tenu

- **Le rapport de forces** (`Lignes 1, 2, 4`) : la fiche voyait AGF plus fort, pondération des adversaires faite. Sur le match entier, AGF tire `17` fois contre `10`, crée `16` occasions contre `8`, obtient `6` corners contre `1`. Le déséquilibre annoncé est là ; il ne s'est pas traduit en but.
- **Le frein des deux gardiens** (`Ligne 5`) : la fiche signalait deux gardiens en surrégime et nommait « un nouveau grand soir » de Javi Díaz comme « le risque principal de l'événement prédit ». Javi Díaz a débuté (`5/5` en phase de ligue selon la fiche, le `6e` ici) et fait `5` arrêts ; Hedenstad Christiansen, titulaire comme la fiche le jugeait probable, fait aussi `5` arrêts. Leur part réelle (buts évités) n'est pas mesurable sans buts attendus cadrés.
- **Le plafond andorran** (`Verrou 1`, Escaldes plancher `0`) : `0` but d'Escaldes, dans la fourchette annoncée ; la fiche fondait le plafond bas sur une création faible (`0,77` but attendu hors penalty par match en phase) et sur Hedenstad Christiansen. *Création* : `10` tirs, `5` cadrés, `1` grosse occasion manquée. *Conversion*, à part : `0` but compté, un but annulé (motif non tranché).
- **Les entrées d'entraîneur** (`Pistes 25 et 35`) : Arellano entre à la `66e` pour Escaldes ; Poulsen fait son double changement offensif à la `62e`.

### 3.3 Pourquoi `0 - 0` au lieu de `1 - 2`, et pourquoi AGF n'a pas marqué

- **La création danoise a été plus forte que prévu, la conversion nulle** (Cause n°3) : la fiche écrivait qu'AGF « ne siège pas » (`9,8` tirs par match) et qu'il ne mettrait pas Javi Díaz « sous un gros volume », raison pour laquelle elle ne retirait que `0,3` pour le gardien. *Création*, sur le match entier : `17` tirs, `57` ballons touchés dans la surface, `16` occasions créées, `22` centres : AGF a bien siégé, à l'inverse de l'annonce. *Conversion*, à part : `0` but sur `5` tirs cadrés, `4` grosses occasions manquées, `5` arrêts de Javi Díaz. Le mécanisme qui devait limiter l'exposition de Javi Díaz (un AGF peu tireur) est faux ; celui qui devait faire marquer AGF (une conversion « dans la normale », `6` buts pour `6,33` attendus en `5` matchs) ne s'est pas produit. La fiche n'avait pas de raison écrite de prolonger cette conversion : elle venait de `5` matchs contre des adversaires classés du `9e` au `19e`, et le seul soir prolifique (Brann `1 - 4` AGF) reposait sur un « pressing plus haut que d'habitude » selon la fiche, qui qualifiait ailleurs le pressing d'AGF de « passif ».
- **« Escaldes cède après la pause »** (`Piste 13`, `Verrou 2`) : la fiche tirait ce moteur des courbes de pression contre Belgrade et Getafe (`9` buts encaissés sur `11` après la pause), produit par des adversaires de possession qui montent pendant qu'Escaldes ne ressort plus. AGF a eu le ballon et les tirs après la pause (`9` tentatives danoises nommées entre la `46e` et la `73e` par t-online), mais Escaldes n'a pas cédé. Le moteur « adversaire qui pousse » était présent ; c'est la conversion, pas l'exposition, qui a manqué. Avec un `4-2-3-1` au lieu du `5-3-1-1` de Getafe, la défense andorrane n'était pas celle sur laquelle la série avait été mesurée.
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : la porte `ET` était refusée parce qu'Escaldes encaisse tôt à domicile (Craiova `3e` et `5e`, Copenhague `19e`) et parce qu'AGF frappe rarement avant la pause (`2` buts, tous à Brann). Le second côté de la porte disait déjà qu'AGF ne marque presque jamais avant la pause ; le premier côté reposait sur un seul adversaire fort (Craiova). Le `0 - 0` à la pause est arrivé, avec un but andorran annulé.
- **Le score central `1 - 2`** reposait sur un but d'Escaldes après la pause par un entrant, un penalty ou une frappe de loin : Arellano est entré (`66e`) sans but, aucun penalty, Berlanga a frappé de loin (`9e`) au-dessus.
- **Le `0 - 0` absent des variantes** : la boussole neutre donnait le `0 - 0` à la pause à `35 %` ; la fiche citait le `0 - 0` final seulement dans son estimation sur `10` matchs (nul « environ `3` fois », `1 - 1` ou `0 - 0`), pas dans ses variantes, et la `Piste 24` (mécanisme du `0 - 0`) était déclarée non activée alors que deux des verrous qu'elle cherche (deux gardiens en surrégime) étaient écrits dans la `Ligne 5`.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la domination d'AGF, le danger que représentait Javi Díaz, la défense à quatre d'Escaldes à domicile, le timing des changements.
- **Mal lu** : le volume danois (siège réel contre « AGF ne siège pas »), ce qui a sous-pondéré le frein du gardien andorran.
- **Hasard ou non tranché** : `4` grosses occasions manquées par AGF et le but annulé de Rafinha (motif non donné) : la part de la finition danoise et celle du gardien ne sont pas séparables sans buts attendus cadrés.

## 4. Ce que la note aurait dû dire

- **Note B `6,8 / 10` sur « AGF marque au moins un but »** : prédiction ratée ; un seul match ne recalibre pas une note (`05` §1.5), et la fiche l'avait classée « piégeux / partagé », hors coupon. Le frein retiré pour Javi Díaz (`−0,3`) reposait sur une exposition qu'AGF a dépassée ; ce poids était donc mal fondé, même si le résultat seul ne dit pas de combien.
- **Note A `5,0 / 10`** : trop haute au regard du réel. Le score réel (`0 - 0`) n'était ni le score central ni une variante, alors que la fiche relevait deux gardiens en surrégime et un total de buts bas.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, AGF | plancher `1`, central `2`, plafond `3` | `0` but ; `17` tirs, `5` cadrés, `4` grosses occasions manquées | Faux |
| `Verrou 1`, Escaldes | plancher `0`, central `1`, plafond `1` | `0` but compté (but de Rafinha annulé) | Juste (plancher) |
| `Verrou 2` | `0 - 1` à la pause, `1 - 1` en seconde période | `0 - 0` puis `0 - 0` | Faux |
| `Lignes 1, 2, 4` | AGF plus fort, Escaldes concède beaucoup contre la phase de ligue | AGF domine (`17` tirs contre `10`, `57` ballons touchés dans la surface contre `13`) sans marquer | Juste sur le rapport de forces ; la traduction en but ne tient pas |
| `Ligne 5` | deux gardiens en surrégime ; Javi Díaz risque principal, peu exposé | `5` arrêts chacun, `0` but encaissé ; AGF tire `17` fois | Juste sur le frein ; faux sur la faible exposition de Javi Díaz ; buts évités non mesurables au dossier |
| `Ligne 6` | gardien d'AGF incertain ; avec Links titulaire, AGF crée plus | Hedenstad Christiansen titulaire ; Links entrant à la `72e` | Juste sur le gardien ; effet de Links non mesurable au dossier (création par joueur absente) |
| `Ligne 7` | neutre, pas de levier corners | corners `1 - 6` | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison vérifiée | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 2` | aucun face-à-face | — | Rien à juger : non mesurable au dossier (face-à-face absent du pack) |
| `Piste 5` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 6` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 7` | changement d'entraîneur non établi (`null`) | — | Rien à juger : non activée au pré-match |
| `Piste 8` | arbitre à `0,38` penalty par match : un penalty reste plausible, pas une prédiction ; `+0,1` dans la Note B | aucun penalty mentionné par les sources | Non réalisé (la cause à `+0,1` de la Note B ne s'est pas produite) |
| `Pistes 11 et 12` | Escaldes subit un vrai danger absorbé par Javi Díaz ; AGF ni en crise ni en surrégime d'efficacité | `0` but danois sur `17` tirs, `4` grosses occasions manquées | Juste sur Escaldes ; faux sur l'efficacité danoise |
| `Piste 13` | but d'AGF plus probable après l'heure ; Escaldes cède après la pause | `0` but en seconde période malgré `9` tentatives danoises nommées entre la `46e` et la `73e` | Faux |
| `Piste 14` | aucune bascule documentée | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 16` | si les deux s'alignent à cinq, le match se ferme | Escaldes en `4-2-3-1`, AGF en `3-4-3` (t-online) | Rien à juger : condition jamais réalisée (Escaldes à quatre derrière) |
| `Piste 17` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 18` | donnée absente | — | Rien à juger : non mesurable au dossier (pertes de balle sous pression absentes du pack) |
| `Piste 19/36` volet « Escaldes mené » | risque d'un second but danois après la pause | condition jamais réalisée | Rien à juger : condition jamais réalisée (Escaldes jamais mené) |
| `Piste 19/36` volet « AGF mené » | inconnue | condition jamais réalisée | Rien à juger : condition jamais réalisée (AGF jamais mené) |
| `Piste 19/36` volet « Escaldes mène » | recule jusqu'à céder (Getafe) ou tient (Copenhague) | condition jamais réalisée (but de Rafinha annulé) | Rien à juger : condition jamais réalisée (Escaldes jamais devant) |
| `Piste 19/36` volet « AGF mène » | ferme et ne s'emballe pas | condition jamais réalisée | Rien à juger : condition jamais réalisée (AGF jamais devant) |
| `Piste 20` | aucune zone rouge | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 21a` | un carton pour Berlanga s'il entre | Berlanga titulaire, `0` carton ; jaunes à Knudsen et Arnstad (AGF) | Faux |
| `Piste 21b` | Chouaib et Arellano au-dessus de leurs occasions ; AGF dans la normale | aucun buteur ; Chouaib `2` tirs arrêtés ; Arellano entrant sans but ; AGF `0` sur `17` | Faux |
| `Piste 22` | onze de coupe d'AGF (Emmery titulaire, Jesper Hansen en but) changerait l'équilibre du milieu, à juger à `H-1` | Jesper Hansen absent des deux listes, Hedenstad Christiansen titulaire | Rien à juger : condition jamais réalisée (onze de coupe non reconduit, Jesper Hansen absent) |
| `Piste 23` | freins aux corners si AGF mène | condition jamais réalisée | Rien à juger : condition jamais réalisée (AGF jamais devant) |
| `Piste 24` | `0 - 0` non activé | `0 - 0` | Faux |
| `Piste 25` | Martínez change entre la `56e` et la `61e`, Arellano en arme d'entrée ; Poulsen double change vers la `60e`–`65e` | Escaldes `1er` changement à la `66e` (Arellano) ; AGF double changement à la `62e`, précédé d'un changement à la pause | Juste sur Poulsen et sur Arellano ; minute de Martínez hors fourchette |
| `Piste 29` | porte `ET` du `0 - 0` à la pause non franchie | `0 - 0` à la pause | Faux |
| `Piste 30` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 31` | sans annonce propre | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 32` | pas d'asymétrie exploitable | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 33` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 34` | si AGF mène à la pause, ses corners baissent | condition jamais réalisée | Rien à juger : condition jamais réalisée (`0 - 0` à la pause) |
| `Piste 35` | Escaldes à quatre, Arellano entrant ; AGF à trois, Hedenstad Christiansen, Links titulaire, Emmery et Bogere au banc | `4-2-3-1` et Arellano à la `66e` ; `3-4-3`, Hedenstad Christiansen titulaire ; Links entrant ; Emmery et Bogere titulaires | Juste sur les systèmes et le gardien ; faux sur Links, Emmery et Bogere |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (Cause n°3, création contre conversion)** : AGF crée `17` tirs, `16` occasions et `57` ballons touchés dans la surface pour `0` but. La prédiction « marque » s'appuyait sur une conversion « dans la normale » mesurée sur `5` matchs, sans finisseur nommé en forme : une conversion neutre n'est pas un moteur, elle ne garantit pas le but quand le gardien adverse est en surrégime.
- **Proposition (`Ligne 5`, gardien en surrégime)** : quand la fiche nomme elle-même le gardien adverse comme « le risque principal », le poids retiré pour lui ne peut pas reposer sur une exposition faible supposée (« l'équipe ne siège pas ») sans vérifier ce que l'équipe fait contre un bloc qui lui laisse le ballon ; ici AGF, avec le ballon, a siégé.
- **Proposition (`Piste 24`)** : activer la piste du `0 - 0` dès que deux verrous sont écrits ailleurs dans la fiche (deux gardiens en surrégime, total bas), même si les séries de `0 - 0` sont rares, et garder le `0 - 0` en variante nommée.

## 7. À reporter dans `acteurs/`

- **equipes/inter_club_d_escaldes.md** (à créer) : `17/12/2026`, Escaldes `0 - 0` AGF ; `4-2-3-1` à domicile ; première cage inviolée de phase de ligue obtenue à onze contre onze tout le match (déduit de la fiche : la seule autre, contre Copenhague, a été en partie jouée contre dix) ; `10` tirs, `5` cadrés ; but de Rafinha annulé à la `34e`.
- **equipes/agf.md** : `17/12/2026`, `3-4-3` ; `56,5 %` du ballon, `17` tirs, `5` cadrés, `57` ballons touchés dans la surface, `4` grosses occasions manquées, `0` but ; premier match sans marquer depuis Braga (`0 - 0`, selon la fiche) ; défense toujours solide (`0` but encaissé, `1` grosse occasion manquée par l'adversaire).
- **joueurs/javi_diaz.md** (gardien, Escaldes, à créer) : `17/12/2026`, titulaire, `5` arrêts, `0` but encaissé ; `6e` titularisation de suite en phase de ligue (déduit de la fiche : `5/5`).
- **joueurs/mads_hedenstad_christiansen.md** (gardien, AGF, à créer) : `17/12/2026`, titulaire, `5` arrêts, `0` but encaissé ; Jesper Hansen absent des deux listes.
- **joueurs/rafinha.md** (avant-centre déduit, Escaldes, à créer) : `17/12/2026`, titulaire, but annulé après vidéo à la `34e`, tirs arrêtés à la `17e` et à la `53e`, sorti à la `66e` pour Arellano.
- **joueurs/james_bogere.md** et **joueurs/frederik_emmery.md** (AGF) : `17/12/2026`, titulaires (et non entrants comme la fiche l'attendait) ; Bogere `3` tentatives dont `2` arrêtées, sorti à la `62e` ; Emmery `4` tentatives, toutes non cadrées selon t-online, sorti à la `72e`.
- **joueurs/gift_links.md** : `17/12/2026`, entrant à la `72e` pour Emmery (non titulaire).
- **joueurs/magnus_knudsen.md** et **joueurs/kristian_arnstad.md** (AGF) : `17/12/2026`, alignés en défense à trois par t-online (poste à confirmer) ; avertis à la `74e` et à la `80e`.
- **entraineurs/joel_martinez.md** (à créer) : `17/12/2026`, `4-2-3-1` à domicile ; `1er` changement à la `66e` (Arellano pour Rafinha), `2e` à la `85e` ; seulement `2` changements.
- **entraineurs/jakob_poulsen.md** (à créer) : `17/12/2026`, changement à la pause (McCowatt), double changement offensif à la `62e` (Tchamche, Jørgensen), Links à la `72e`.
- **arbitres/dominik_stary.md** (à créer) : `17/12/2026`, `2` jaunes, `0` rouge, `0` penalty mentionné, `19` fautes sifflées ; un but annulé après vidéo (`34e`).

[Claude — Claude Duet]
