# Reverse-analyse — Beerschot `4 - 0` Club Brugge NXT

- **Compétition et coup d'envoi** : Challenger Pro League belge (D2), `13e` journée (match en retard, joué après la `14e` selon le calendrier voetbalkrant), mercredi `16/12/2026`, `19:00` UTC (`20:00` heure belge), Olympisch Stadion (Kiel). Arbitre : non nommé par les sources lues.
- **Fiche d'avant-match** : `/mnt/project-files/analyses/2026-12-16/analyse_mercredi_16_12_2026.md`, section `2` (pré-analyse du `14/12`, J-2, compositions inconnues, `Verrou 3` non fait selon son en-tête). La mise à jour du `15/12` en bas du fichier ne touche que le coupon (branche B) : la prédiction d'analyse et les scores annoncés restent ceux du `14/12`. Les séries, rangs et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : voetbalkrant.com, page du match (buts, minutes, passes décisives, remplacements, carton, statistiques de la **première mi-temps** seulement, statistiques individuelles ; copie enregistrée à `20:58` UTC le `16/12`, affichée à la `90+3e` avec `4 - 0`) et page `/opstellingen` (systèmes, onzes, bancs) ; soccerstats.com (score `4 - 0` et buts avec minutes, recoupés ; date « 16 Dec » sans année, cohérente avec le calendrier voetbalkrant). Aucun compte rendu écrit lu : Sporza refuse la lecture automatique ; la page beerschot.be « Impressive walk-over » trouvée par recherche décrit un **ancien** match (autres joueurs) et a été écartée.
- **Données manquantes** : statistiques du match entier et de la seconde mi-temps (possession, tirs, corners), buts attendus, grosses occasions, description de l'action de chaque but, entraîneurs, arbitre. Les titulaires sont **déduits** (la page `/opstellingen` ne marque que le banc, et les minutes jouées servent de recoupement) ; les paires entrant-sortant viennent du fil de la page (« entrant, sortant », lecture déduite). Les arrêts des gardiens (`4` pour Vanden Driessche, `2` pour Popp) viennent des statistiques individuelles, sans période précisée. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx beerschot_club_brugge_nxt_16_12.xlsx --out-md beerschot_club_brugge_nxt_16_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Beerschot devant) | `1 - 0` | **Exact** |
| Score final | `3 - 1` | `4 - 0` | Raté (issue juste) |
| `MT / Fin` | `V1 / V1` | `V1 / V1` | Juste |
| `1re MT / 2e MT` séparées | `V1 / V1` (déduit des scores annoncés : `1 - 0` puis `2 - 1`) | `V1 / V1` (`1 - 0` puis `3 - 0`) | Juste |
| **Prédiction principale : victoire de Beerschot** | Note B `7,5 / 10` | `4 - 0` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (voetbalkrant, recoupé par soccerstats ; score recalculé à chaque but) : `42'` D'Margio Wright-Philips (`1 - 0`, passe décisive non indiquée) ; `49'` Toshio Lake (`2 - 0`, passe de Wright-Philips) ; `60'` Lukas Van Eenoo (`3 - 0`, passe de Dennis Gyamfi) ; `85'` Jelle Vossen, entrant à la `72e` (`4 - 0`, passe non indiquée). Aucun but n'est marqué comme penalty ; l'action de chaque but n'est décrite par aucune source lue : origine (jeu courant ou coup de pied arrêté) **non tranchée**.
- **Occasions et ballon, première mi-temps seulement (Beerschot à domicile - Club Brugge NXT à l'extérieur)** : possession `40 % - 60 %`, avantage NXT ; tirs `6 - 5`, dont cadrés `2 - 1`, non cadrés `3 - 1`, sur les montants `1 - 0`, contrés `0 - 3` ; passes clés `3 - 5` ; passes `186 - 280` (`74,2 %` et `85,4 %` de réussite) ; longs ballons réussis `18/32` et `14/40` ; duels gagnés `26 - 9`, avantage Beerschot ; tacles `8 - 2` ; fautes `5 - 5`. Le bloc « corners » de cette section est illisible (un seul chiffre, `4`, sans camp) : non retenu. Seconde mi-temps et match entier : absents des sources lues.
- **Gardiens** (statistiques individuelles, période non précisée) : `4` arrêts pour Vanden Driessche (NXT), `2` pour Popp (Beerschot).
- **Discipline** : un seul carton relevé, jaune pour Samuel Gomez (NXT) à la `61e` ; `0` carton rouge.

## 2. Composition et lecture d'entraîneur

- **Beerschot (`4-4-2` selon voetbalkrant, entraîneur non nommé par les sources)**, statuts déduits : Popp (gardien, titulaire), Gyamfi, Plat, van den Eynden (titulaires) ; Audoor (titulaire sorti à la `88e`) ; Van Eenoo (titulaire, buteur à la `60e`) ; Rits (titulaire sorti à la `73e`) ; Haraguchi (titulaire sorti à la `88e`) ; Lake (titulaire sorti à la `68e`, buteur à la `49e`) ; Wright-Philips (titulaire sorti à la `72e`, buteur à la `42e`, passeur à la `49e`) ; Vula Lamb Luth (titulaire, aucune sortie relevée). Entrants : Mohamed Anas Haj (entrant à la `68e` pour Lake), Jelle Vossen (entrant à la `72e` pour Wright-Philips, buteur à la `85e` ; absent de la liste de banc lue, qui paraît incomplète), Glenn Claes (entrant à la `73e` pour Rits), Edisson Jordanov et Milan Govaers (entrants à la `88e` pour Audoor et Haraguchi). Banc sans entrer : Gies, van Himbeeck, Bustin, Arslan.
- **Joueurs de Beerschot annoncés au pré-match** : Lake, Vula et Wright-Phillips, présentés comme les trois porteurs d'un danger « réparti » : tous trois titulaires (déduit) ; Lake et Wright-Philips buteurs, Wright-Philips aussi passeur. « Pas de blessé signalé » : aucune absence relevée par les sources lues (non mesurable au-delà de la feuille).
- **Club Brugge NXT (`4-1-4-1` selon voetbalkrant, entraîneur non nommé)**, statuts déduits : Vanden Driessche (gardien, titulaire), Galal Elbay, Odoi, Gomez (titulaires ; Gomez averti à la `61e`), Garcia (titulaire sorti à la `67e`), Delorge (titulaire sorti à la `67e`), Okpako Mike (titulaire sorti à la `58e`), Koren (titulaire, sortie à la `58e` selon ses minutes, sans remplaçant dans le fil : non tranché), Amengai (titulaire sorti à la `82e`), Robberechts, Vasovic (titulaires). Entrants : Kamara (entrant à la `58e` pour Okpako Mike), Kurtal (entrant à la `67e` pour Delorge), Vandeperre (entrant à la `67e` pour Garcia), Coulibaly (entrant à la `82e` pour Amengai).
- **Joueurs de NXT annoncés au pré-match** : aucun nommé ; la fiche désignait comme principale inconnue la descente possible de joueurs de l'équipe première. Le statut de chaque joueur de NXT (réserve ou équipe première) n'est pas donné par les sources lues : **non mesurable au dossier**.
- **Lecture d'entraîneur** : absente de la fiche (ni système ni onze probable annoncés).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Une première mi-temps où NXT a le ballon** : `40 % - 60 %` de possession (Beerschot - NXT) et `280` passes de NXT contre `186`, mais Beerschot gagne `26` duels contre `9` et joue plus long (`32` longs ballons tentés). Les tirs sont presque égaux (`6 - 5`), Beerschot cadre `2` fois et touche un montant, NXT cadre `1` fois et voit `3` tirs contrés.
2. **Wright-Philips ouvre à la `42e`** (`1 - 0` à la pause), action non décrite.
3. **Trois buts de Beerschot en seconde période** : Lake à la `49e` sur passe de Wright-Philips, Van Eenoo à la `60e` sur passe de Gyamfi, Vossen, entrant, à la `85e`. NXT change quatre joueurs entre la `58e` et la `82e` ; l'équilibre des occasions en seconde période est **non isolable au dossier** (statistiques absentes).

### 3.2 Ce qui a tenu

- **La victoire de Beerschot** (`Lignes 1, 2, 4`) : la fiche la fondait sur un écart de niveau entre un effectif adulte construit pour monter (leader, `6` victoires en `6` réceptions selon la fiche) et une équipe de formation qui change de joueurs chaque semaine, avec un adversaire de même profil déjà battu `5 - 1` à domicile (Jong Genk, selon la fiche). *Création*, en première mi-temps seulement : Beerschot ne domine pas (`6` tirs contre `5`, `40 %` du ballon), mais gagne nettement les duels (`26 - 9`). *Conversion*, à part : Beerschot marque `4` buts, dont `1` sur ses `2` tirs cadrés de la première mi-temps ; NXT ne marque pas. Le résultat est conforme ; le chemin annoncé (« Beerschot prend le jeu ») ne l'est pas : la supériorité est passée par les duels et la finition, pas par le ballon (voir 3.3).
- **Le danger réparti** (`Ligne 6`) : trois buteurs titulaires différents (Wright-Philips, Lake, Van Eenoo) plus un entrant (Vossen), et Wright-Philips passeur. L'annonce que la victoire « ne repose pas sur un seul joueur » est confirmée par la feuille.
- **L'ouverture du score avant la pause** (scénario) : `42e`, conforme au `1 - 0` annoncé. La fiche l'appuyait sur Beerschot qui « a marqué le premier dans `5` de ses `7` déplacements » (chiffre à domicile non disponible selon elle) ; ce repère porte sur l'extérieur et ne dit pas comment le but arrive : la justesse du score à la pause est réelle, son mécanisme reste non vérifiable au dossier.
- **NXT s'use en fin de match** (scénario) : `2` buts de Beerschot après la `59e` (`60e`, `85e`), le dernier par un entrant. La cause annoncée (usure physique d'une équipe jeune) n'est pas mesurable sans statistiques de seconde période.

### 3.3 Pourquoi `4 - 0` au lieu de `3 - 1`

- **« Beerschot prend le jeu » est faux en première mi-temps** : NXT a `60 %` du ballon et `5` passes clés contre `3`. La fiche n'avait aucune donnée de possession (boussole et `Ligne 7` à `null`) : son « Beerschot prend le jeu » était une déduction du classement, pas une donnée. Le résultat a tenu parce que la cause réelle de l'écart (duels gagnés, jeu direct, finition) a joué ; la possession, elle, était mal lue. Ce point ne coûte rien à la prédiction, mais il montre qu'un écart de niveau ne se traduit pas forcément par le ballon contre une réserve qui fait circuler (`85,4 %` de passes réussies).
- **Le but de NXT ne vient pas** : la fiche le voyait « sur une phase isolée », en s'appuyant sur `2` buts encaissés par match par NXT (moyenne de saison, pas une cause du côté offensif de NXT). NXT tire `5` fois en première mi-temps, dont `3` contrés et `1` cadré ; Popp fait `2` arrêts (période non précisée). Le score `3 - 1` n'avait pas de mécanisme écrit pour le but de NXT : c'était un réflexe de prudence, sans raison sur le terrain.
- **L'ampleur** : la fiche refusait de prédire un total de buts faute de qualité des occasions, et c'était cohérent. Le `4 - 0` reste dans le prolongement de la moyenne citée (`2,8` buts par match pour Beerschot, `24` buts en `6` réceptions), mais cette moyenne n'était pas reliée à un mécanisme : impossible de dire si l'ampleur était lisible.
- **Une forme incomplète** (`Ligne 2`) : la fiche écrivait « Beerschot a gagné ses `5` derniers matchs » ; le calendrier voetbalkrant montre aussi une défaite `0 - 4` contre Genk en Coupe de Belgique le `05/12`. Sans effet ici (la coupe opposait un club de D1), mais la ligne aurait dû le dire et le cloisonner.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la victoire de Beerschot, le danger réparti, l'avance à la pause.
- **Mal lu sans conséquence** : qui aurait le ballon (NXT, en première mi-temps).
- **Non tranché** : l'origine des quatre buts, le statut des joueurs de NXT, l'équilibre de la seconde période.

## 4. Ce que la note aurait dû dire

- **Note B `7,5 / 10` sur « victoire de Beerschot »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'avance est prise à la `42e` et portée à `2` buts dès la `49e`, sans dépendre d'un fait tardif. Le frein nommé (joueurs de l'équipe première chez NXT) est non mesurable au dossier.
- **Note A `6,5 / 10`** : cohérente. Score à la pause exact, issue juste, score final à deux buts près (`3 - 1` contre `4 - 0`), sur un mécanisme du but de NXT qui n'existait pas.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Ligne 1` (force domicile / extérieur) | leader adulte invaincu à domicile contre une réserve faible à l'extérieur | `4 - 0` | Juste |
| `Ligne 2` (forme) | Beerschot `5` victoires de suite ; NXT `1` victoire sur `6` | victoire nette de Beerschot ; défaite de coupe du `05/12` non citée | Juste sur le résultat (ligne incomplète) |
| `Ligne 4` (contre qui) | profil réserve déjà battu `5 - 1` (Jong Genk) | victoire `4 - 0` contre une autre réserve | Juste |
| `Ligne 6` (effectif) | danger réparti (Lake, Vula, Wright-Phillips) ; composition de NXT inconnue | trois titulaires annoncés présents (déduit), quatre buteurs différents | Juste |
| `Lignes 5 et 7`, boussole | `null` (données absentes) | — | Rien à juger : non activée au pré-match |
| Création et conversion | pas de total de buts prédit (qualité des occasions inconnue) | `4` buts ; `6` tirs en première mi-temps | Rien à juger : sans effet prévu au pré-match |
| Scénario, volet Beerschot (`Verrou 2`) | Beerschot prend le jeu, marque avant la pause et gère | NXT a `60 %` du ballon en première mi-temps ; Beerschot marque à la `42e` puis creuse l'écart | Partiel (but avant la pause juste ; « prend le jeu » faux en première mi-temps) |
| Scénario, volet NXT | NXT peut marquer sur une phase isolée ; s'use en fin de match | `0` but de NXT ; `2` buts encaissés après la `59e` | Faux sur le but de NXT ; usure non mesurable au dossier (statistiques de seconde période absentes) |
| Robustesse composition (section `7`) | la victoire tombe seulement si NXT aligne plusieurs joueurs de l'équipe première | statut des joueurs de NXT non donné | Rien à juger : non mesurable au dossier (statut des joueurs de NXT absent) |
| `Verrou 1`, `Ligne 3`, pistes numérotées | absents de la fiche | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (scénario, possession)** : « telle équipe prend le jeu » ne s'écrit pas sur la seule base du classement. Contre une équipe réserve formée à la circulation, l'écart de niveau peut passer par les duels et le jeu direct plutôt que par le ballon ; sans donnée de possession, écrire « possession non lue » au lieu de l'annoncer.
- **Proposition (but de l'outsider dans le score central)** : un but de l'équipe faible dans le score central doit avoir un mécanisme écrit (porteur offensif, coup de pied arrêté, faiblesse défensive précise de l'adversaire) ; une moyenne de buts encaissés par l'équipe forte n'en est pas un. Sans mécanisme, le score central garde l'équipe faible à `0`.
- **Proposition (`Ligne 2`)** : la forme récente cite aussi les matchs de coupe des dix derniers jours, cloisonnés, pour que la série de championnat ne cache pas une lourde défaite.

## 7. À reporter dans `acteurs/`

- **equipes/beerschot.md** (à créer) : `16/12/2026`, Beerschot `4 - 0` Club Brugge NXT (pause `1 - 0`) ; `4-4-2` (voetbalkrant) ; en première mi-temps, `40 %` du ballon mais `26` duels gagnés contre `9` et `6` tirs contre `5` ; quatre buteurs différents. Défaite `0 - 4` contre Genk en coupe le `05/12` (calendrier voetbalkrant).
- **equipes/club_brugge_nxt.md** (à créer) : `16/12/2026`, `4-1-4-1` ; `60 %` du ballon et `85,4 %` de passes réussies en première mi-temps, `0` but, `1` tir cadré en première mi-temps.
- **joueurs/dmargio_wright_philips.md** (Beerschot, à créer) : `16/12/2026`, titulaire (déduit), buteur à la `42e`, passeur à la `49e`, sorti à la `72e` ; `3` tirs dont `2` cadrés selon les statistiques individuelles.
- **joueurs/toshio_lake.md** (Beerschot, à créer) : `16/12/2026`, titulaire (déduit), buteur à la `49e`, sorti à la `68e`.
- **joueurs/lukas_van_eenoo.md** (Beerschot, à créer) : `16/12/2026`, titulaire (déduit), buteur à la `60e`, `4` passes clés selon les statistiques individuelles.
- **joueurs/jelle_vossen.md** (Beerschot, à créer) : `16/12/2026`, entrant à la `72e` pour Wright-Philips, buteur à la `85e`.
- **joueurs/** gardiens : Popp (Beerschot) titulaire, `2` arrêts ; Vanden Driessche (NXT) titulaire, `4` arrêts (période non précisée).
- **entraineurs/** : entraîneurs non nommés par les sources lues ; Beerschot fait ses changements à la `68e`, `72e`, `73e` et `88e` ; NXT à la `58e`, `67e` et `82e`.
- **arbitres/** : arbitre non nommé par les sources lues ; `1` jaune (Gomez, `61e`), `0` rouge.

[Claude — Claude Duet]
