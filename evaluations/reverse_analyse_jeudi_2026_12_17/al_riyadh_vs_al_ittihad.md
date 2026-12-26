# Reverse-analyse — Al Riyadh `0 - 2` Al Ittihad

- **Compétition et coup d'envoi** : Saudi Pro League (`16e` journée selon la fiche d'avant-match), jeudi `17/12/2026`, `14:45` UTC (sportsmole, conforme à la fiche). Stade : Prince Faisal bin Fahd selon 365scores et la presse (houseofsaud), Prince Turki bin Abdul Aziz selon statz.ai et sportsmole ; écart de nom sans effet sur l'analyse. Arbitre : non nommé par les sources lues.
- **Fiche d'avant-match** : `analyses/2026-12-17/championnats/02_al_riyadh_vs_al_ittihad.md` (derniers onzes connus, aucune reprise `H-1` datée avant le coup d'envoi). Les rangs, entraîneurs, chiffres de saison et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : 365scores (score à la pause, buts attendus, tirs, tirs cadrés, possession, corners, compositions et bancs), statz.ai (score, buteur et minutes, carton rouge, tirs, cadrés, possession, corners, fautes, cartons par équipe), sportsmole (score à la pause, minutes des buts, cartons nommés), ysscores et houseofsaud (presse : action des deux buts, motif du carton rouge, arrêts de la `56e` et de la `66e`).
- **Données manquantes** : minutes et paires des remplacements (`2` changements par équipe selon 365scores, joueurs et minutes non donnés), systèmes réels confirmés (statz.ai donne `4-2-3-1` pour les deux ; 365scores range Al Riyadh en `4-3-3`), grosses occasions, découpage par mi-temps des statistiques, arrêts des gardiens au total, buts attendus cadrés, arbitre. Les cartons jaunes divergent entre sources (statz.ai `2 - 2` ; sportsmole nomme `3` joueurs d'Al Riyadh plus son entraîneur, et `2` joueurs d'Al Ittihad) : décompte **non tranché**. Corners `1 - 5` (statz.ai) ou `2 - 5` (365scores) : non tranché. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx al_riyadh_al_ittihad_17_12.xlsx --out-md al_riyadh_al_ittihad_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (Al Ittihad devant), variante `0 - 0` | `0 - 2` | Raté (issue juste) |
| Score final | `0 - 2` (central), variantes `1 - 2` et `0 - 3` | `0 - 2` | **Exact** |
| `MT / Fin` | `V2 / V2` | `V2 / V2` | Juste |
| `1re MT / 2e MT` séparées | `V2 / V2` (`0 - 1` puis `0 - 1`) | `V2 / X` (`0 - 2` puis `0 - 0`) | Raté |
| **Prédiction principale : Al Ittihad marque au moins un but** | Note B `7,5 / 10` | premier but à la `11e` (En-Nesyri) | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (statz.ai, sportsmole, ysscores ; score recalculé à chaque but) : `11'` Youssef En-Nesyri (`0 - 1`), à onze contre onze ; `23'` En-Nesyri (`0 - 2`), Al Riyadh à dix depuis la `15e`. Selon houseofsaud, le premier but naît d'une longue passe de Bergwijn dans le dos de la défense « sur un contre », En-Nesyri file seul et lobe Borjan ; le second d'un centre à ras de terre de Bergwijn repris au centre de la surface, validé après un contrôle vidéo pour hors-jeu. Aucune source lue ne mentionne de penalty.
- **Exclusion** : `15'` Mahmoud Trezeguet (Al Riyadh), carton rouge direct après vidéo (jaune d'abord), pour une intervention sur Houssem Aouar (houseofsaud ; minute recoupée par statz.ai et sportsmole). Le détail de l'intervention n'est pas décrit. Al Riyadh joue donc à dix pendant environ `75` minutes plus le temps additionnel, et était mené `0 - 1` au moment de l'exclusion.
- **Occasions et ballon (Al Riyadh à domicile - Al Ittihad à l'extérieur, match entier)** : buts attendus `0,54 - 1,57` (365scores), avantage Al Ittihad ; tirs `6 - 14`, tirs cadrés `2 - 5` (365scores et statz.ai concordants), avantage Al Ittihad ; possession `28 % - 72 %`, avantage Al Ittihad ; corners `1 - 5` ou `2 - 5` selon la source, avantage Al Ittihad ; fautes `14 - 15` (statz.ai). Part de ces totaux jouée à onze contre onze (les `15` premières minutes) : non isolable au dossier. Arrêts nommés : Rajković devant Mensah à la `56e`, Borjan devant En-Nesyri sur coup franc à la `66e` (houseofsaud).
- **Discipline** : `1` rouge (Trezeguet, `15e`). Jaunes nommés par sportsmole : Qassem `83e`, Mensah `89e`, un joueur non nommé `89e` et l'entraîneur Dulac `32e` (bloc attribué à Al Riyadh, attribution déduite de la mise en page) ; Lopy `74e` et Ilenikhena `79e` (Al Ittihad). Statz.ai donne `2` jaunes de chaque côté : total non tranché.

## 2. Composition et lecture d'entraîneur

- **Al Riyadh (Maurício Dulac)**, titulaires selon 365scores : Borjan (gardien) ; Qassem, Abascal, Al Khaibari, Dahal ; Al Shurafaa, Keïta, Mensah ; Trezeguet (titulaire, exclu à la `15e`), Okou, Antunes. Banc lu : Hazazi, Al Jayzani, Al Essa, Al Harthi, Al Feda, Bahri, Al Talea, Al Raqwani, Hassan Al Ali. Les `2` entrants et leurs minutes ne sont pas donnés : pour chaque joueur du banc, entrant ou banc sans entrer **non tranché**.
- **Joueurs d'Al Riyadh annoncés au pré-match** : Lekhal, « suspension probable » (absent des deux listes : conforme, motif non confirmé par la source) ; Mensah, « inconnu » (titulaire, rangé au milieu par 365scores : il a pris la place laissée par Lekhal, poste exact déduit) ; Al Jayzani, remplaçant possible de Lekhal (banc ; entré ou non : non tranché) ; Okou, « sûr », possible milieu reculé (titulaire, rangé en attaque par 365scores : recul au milieu **non constaté**, déduit) ; Borjan, Abascal, Keïta, Trezeguet (« sûrs » : titulaires, conformes) ; Qassem, Dahal, Al Khaibari, Antunes (« probables » : titulaires, conformes) ; Al Shurafaa (titulaire, conforme au dernier onze connu). Système : `4-2-3-1` selon statz.ai, conforme à l'annonce ; `4-3-3` dans la mise en page de 365scores : non tranché.
- **Al Ittihad (Jens Wissing)**, titulaires selon 365scores : Rajković (gardien) ; Faris Abdi, Sharahili, Danilo Pereira, Al Shanqiti ; Mukhtar Ali, Lopy, Aouar ; Bergwijn, Al Sahafi, En-Nesyri (titulaire, auteur des deux buts). Banc lu : Al Julaydan, Al Hawsawi, Ahmed Al Ghamdi, Al Shehri, Ilenikhena, Alabsi, Šimić, Faqihi, Kaabi. Ilenikhena, averti à la `79e`, est donc **entrant** (déduit du carton ; minute d'entrée et joueur remplacé non donnés) ; le second entrant n'est pas identifié.
- **Joueurs d'Al Ittihad annoncés au pré-match** : Rajković, Faris Abdi, Danilo Pereira, Aouar, Bergwijn (« sûrs » : titulaires, conformes) ; Al Shanqiti, Mukhtar Ali, Al Sahafi, Lopy (« probables », Lopy « sous réserve de carton » : titulaires, conformes) ; avant-centre « Ilenikhena ou En-Nesyri » (En-Nesyri titulaire, Ilenikhena entrant) ; partenaire de Danilo « Sharahili, Šimić ou Al Mosa » (Sharahili titulaire, Šimić banc, entré ou non non tranché, Al Mosa absent des deux listes) ; Wijnaldum et Ríos, sans statut (absents des deux listes) ; Kadish et Hamed Al Ghamdi, blessés (absents des deux listes, conforme). Système : `4-2-3-1` selon statz.ai, conforme.
- **Lecture d'entraîneur** (`Piste 35`) : les deux onzes sont conformes à la fiche, poste par poste, sur tous les « sûrs » et « probables » ; les deux inconnues se sont résolues ainsi : Mensah a remplacé Lekhal côté Al Riyadh, En-Nesyri a débuté côté Al Ittihad. La fiche écrivait qu'un retour de Mensah « rend un but local plus plausible » : Al Riyadh n'a pas marqué, mais ce retour a été joué à dix pendant les trois quarts du match, ce qui empêche de juger son effet à onze.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **But à onze contre onze à la `11e`, en contre** : Bergwijn lance En-Nesyri dans le dos de la défense, qui lobe Borjan (houseofsaud). Le but ne vient ni d'un siège devant un bloc bas ni d'un centre, mais d'une balle en profondeur sur une transition ; ce qui précède la perte de balle d'Al Riyadh n'est pas décrit.
2. **Exclusion de Trezeguet à la `15e`** (rouge direct après vidéo, intervention sur Aouar) : Al Riyadh, déjà mené, finit à dix.
3. **Deuxième but à la `23e`**, sur un centre à ras de terre de Bergwijn repris par En-Nesyri au centre de la surface. Le match est joué à la pause (`0 - 2`).
4. **Seconde période sans but** : sur le match entier, `72 %` du ballon et `14` tirs pour Al Ittihad contre `6` pour Al Riyadh, `1,57` but attendu contre `0,54`. La répartition de ces chiffres entre les deux mi-temps est non isolable au dossier. Les deux faits nommés de la seconde période sont un arrêt de Rajković devant Mensah (`56e`) et un arrêt de Borjan sur coup franc d'En-Nesyri (`66e`).

### 3.2 Ce qui a tenu

- **Le but d'Al Ittihad** (`Lignes 1, 2, 4`, `Verrou 1`) : la fiche le fondait sur un noyau titulaire complet (Aouar, Bergwijn, Faris Abdi, avant-centre en alternance) face à un bloc local qui concède beaucoup chez lui, privé de Lekhal. *Création*, sur le match entier : `14` tirs, `5` cadrés, `1,57` but attendu pour Al Ittihad, dont une large part à onze contre dix (non isolable). *Conversion*, à part : `2` buts pour `1,57` attendus, tous deux d'En-Nesyri, avant-centre titulaire dont la fiche relevait `3` buts sur ses `3` derniers matchs ; tous deux préparés par Bergwijn, présent dans le noyau annoncé. Le premier but tombe à onze contre onze, **avant** l'exclusion : la prédiction ne dépend pas du rouge.
- **Le danger visiteur avant la `30e`** (`Piste 13`) et **le refus du `0 - 0` à la pause** (`Piste 29`) : deux buts à la `11e` et à la `23e`. La fiche n'avait pas mesuré le moteur de la fragilité d'entame locale (pressing adverse ou pertes de balle) ; le premier but, en contre sur une balle en profondeur, montre une perte de balle ou une ligne haute d'Al Riyadh plutôt qu'un bloc bas qui cède sous la pression, ce qui reste à confirmer (action précédente non décrite).
- **Le but sur centre** (`Piste 31`) : la fiche annonçait « un but visiteur sur centre est un chemin réel ». Le second but vient d'un centre, mais à ras de terre, pas aérien : la faiblesse de Borjan sur les centres hauts (`3,1 %` à `18,2 %` captés selon la fiche) n'est pas ce qui a joué.
- **Le plafond local** (`Verrou 1`, Al Riyadh `0` ou `1`) : `0` but, `2` tirs cadrés, `0,54` but attendu sur le match entier, dont l'essentiel à dix.
- **Les onzes** (`Piste 35`) : conformes sur tous les postes annoncés « sûrs » et « probables » (voir §2).

### 3.3 Pourquoi `0 - 2` à la pause et `0 - 0` après la pause, au lieu de `0 - 1` et `0 - 1`

- **Un score final exact par un chemin différent** : le `0 - 2` est exact, mais la fiche plaçait un but avant la pause et un après ; les deux sont tombés avant la `25e`. Ce n'est pas une maîtrise du rythme : l'exclusion de la `15e`, non envisagée, a changé le match entre les deux buts.
- **Le carton rouge** (`Piste 21a`, « sans effet prévu ») : la fiche relevait que les `3` rouges d'Al Riyadh de la saison avaient tous été pris à l'extérieur, `0` chez lui, et qu'un arbitre inconnu empêchait tout croisement. C'est le fait majeur du match ; il tombe à `0 - 1`, après la prédiction. Ce qui aurait permis de le voir : rien au dossier ne désignait Trezeguet comme profil à risque disciplinaire (la fiche le citait pour ses blessures, `Piste 20`), et l'arbitre n'est toujours pas nommé. Part de hasard : forte, intervention non décrite.
- **Le volet « Al Riyadh mené à la pause chez lui » de la `Piste 19/36`** : la fiche annonçait un effondrement en seconde période (`0 : 9` sur ses `3` cas), parce que le bloc « s'ouvre en courant après le score ». Mené `0 - 2` à la pause, Al Riyadh n'encaisse plus. Les trois références étaient à onze ; à dix, la course après le score n'a pas eu lieu (déduit : `28 %` du ballon sur le match entier, `6` tirs), et Borjan arrête un coup franc d'En-Nesyri à la `66e`. Le mécanisme écrit (ouverture du bloc) n'était pas présent ; le volet a été démenti parce que sa condition implicite (onze contre onze, local qui pousse) n'existait plus.
- **Le volet « Al Ittihad menant à la pause dehors »** : annoncé « recule, gère » (`2e` MT `1 : 1` sur ses `2` cas). Seconde période `0 - 0` : aucun but encaissé, aucun marqué. Le recul lui-même n'est pas mesurable sans statistiques par mi-temps ; à onze contre dix et `0 - 2`, gérer ne coûtait rien.
- **Le bloc bas à `0 - 0`** (`Piste 16`) : la fiche voyait Al Ittihad tirer de loin ou centrer devant un bloc à cinq milieux. Le seul but marqué à `0 - 0` vient d'une balle en profondeur en contre, ce qui suppose un bloc local avancé ou une perte de balle à ce moment-là ; la phase à `0 - 0` n'a duré que `11` minutes et le système réel d'Al Riyadh est non tranché (`4-2-3-1` ou `4-3-3` selon la source).
- **« Conversion visiteuse en retrait »** (`Piste 21b`, frein de `-0,2` à la Note B) : `2` buts pour `1,57` but attendu, deux tirs convertis par le même finisseur. La fiche avait elle-même relevé qu'En-Nesyri marquait (`3` buts sur ses `3` derniers matchs, en entrant) ; le frein portait sur l'équipe (`7` buts pour `11,34` attendus sur `5` matchs) sans distinguer le finisseur titulaire du jour.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le but d'Al Ittihad, un but avant la `30e`, le refus du `0 - 0` à la pause, Al Riyadh muet, les deux onzes.
- **Hasard non couvert** : le rouge de Trezeguet à la `15e`, qui explique le chemin (`0 - 2` dès la `23e`, seconde période fermée).
- **Non tranché** : l'action qui a précédé le premier but, l'intervention exclue, les remplacements, l'arbitre.

## 4. Ce que la note aurait dû dire

- **Note B `7,5 / 10` sur « Al Ittihad marque au moins un but »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement arrive à la `11e`, à onze contre onze, sans dépendre ni de l'exclusion ni d'un fait tardif. Le frein « conversion en retrait » (`-0,2`) n'a pas joué, sans que ce match suffise à le déclarer faux en général. L'apport affiché (`-0,5`, « cas courant : notre lecture n'ajoute rien ») n'est pas contredit.
- **Note A `5,0 / 10`** : résultat compatible. Le score final exact et le `V2 / V2` sont tombés, mais par un chemin que l'exclusion a fixé (deux buts avant la pause, rien après) : le rythme annoncé (`0 - 1` puis `0 - 1`) était faux.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Al Riyadh | plancher `0`, plafond `1` | `0` but | Juste |
| `Verrou 1`, Al Ittihad | plancher `1`, plafond `2` | `2` buts | Juste |
| `Verrou 2` (rythme) | `0 - 1` à la pause, `0 - 1` en seconde période | `0 - 2` à la pause, `0 - 0` en seconde période | Faux (rythme ; score final exact) |
| `Lignes 1, 2, 4` | ascendant visiteur, sans écrasement | victoire `0 - 2` d'Al Ittihad, `72 %` du ballon, `14` tirs contre `6` | Juste (ampleur des chiffres non isolable de l'exclusion) |
| `Ligne 5` | Borjan irrégulier ; un grand match de sa part peut garder Al Ittihad muet | `2` buts encaissés à la `11e` et à la `23e` ; arrêt sur coup franc à la `66e` ; buts attendus cadrés absents | Risque non réalisé ; part du gardien non mesurable au dossier |
| `Ligne 6` | Lekhal suspendu probable, Mensah inconnu ; noyau visiteur complet | Lekhal absent des deux listes ; Mensah titulaire ; noyau visiteur titulaire | Juste sur les présences ; effet du retour de Mensah non mesurable (à dix dès la `15e`) |
| `Ligne 7` | corners : levier d'observation, pas prédiction | corners `1 - 5` ou `2 - 5` selon la source | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison des matchs d'Asie | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | la charnière locale concède une grosse occasion avant la pause si Al Jayzani ou Okou reculé remplace Lekhal | Mensah au milieu, Al Jayzani au banc, Okou rangé en attaque (déduit de 365scores) | Rien à juger : condition jamais réalisée (ni Al Jayzani ni Okou au poste de Lekhal) |
| `Piste 22` | si Okou recule au milieu, l'axe est exposé avant la pause | Okou rangé en attaque (déduit) | Rien à juger : condition jamais réalisée (Okou non reculé, déduit) |
| `Pistes 11 et 12`, Al Ittihad | crise de conversion, pas une stérilité | `2` buts pour `1,57` but attendu | Juste |
| `Pistes 11 et 12`, Al Riyadh | volume local sous `1` but attendu tant que le score est vierge | `0,54` sur le match entier ; les `11` minutes à `0 - 0` non isolables | Rien à juger : non mesurable au dossier (buts attendus par période absents) |
| `Piste 13` | danger visiteur réel avant la `30e` | buts à la `11e` et à la `23e` ; moteur (pressing, pertes) non mesuré | Juste sur le moment ; moteur non mesurable au dossier |
| `Piste 29` | porte `ET` du `0 - 0` à la pause non franchie (Al Riyadh « fragile d'entame », Al Ittihad « sprinter d'entame ») | `0 - 2` à la pause, buts à la `11e` et à la `23e` | Juste |
| `Piste 16` | à `0 - 0`, bloc local à cinq milieux, Al Ittihad tire de loin ou centre | le seul but à `0 - 0` vient d'une balle en profondeur en contre ; système non tranché | Trompeur (sur le seul but marqué à `0 - 0`) |
| `Pistes 19/36` volet « Al Riyadh mené à la pause chez lui » | s'effondre en seconde période en s'ouvrant (`0 : 9`) | mené `0 - 2` à la pause, à dix : `0 - 0` en seconde période | Faux (condition réalisée, mécanisme absent à dix) |
| `Pistes 19/36` volet « Al Ittihad mène à la pause dehors » | recule et gère (`2e` MT `1 : 1`) | `0 - 0` en seconde période ; recul non mesurable | Partiel (gestion sans but encaissé ; recul non mesurable au dossier) |
| `Pistes 19/36` volet « `0 - 0` à la pause » | aucun profil allumé | — | Rien à juger : condition jamais réalisée (`0 - 2` à la pause) |
| `Pistes 19/36` volet « Al Riyadh menant » | passe en gestion (`2 - 1` contre Al-Taawoun) | — | Rien à juger : condition jamais réalisée (Al Riyadh jamais devant) |
| `Piste 21a` | Lekhal suspendu probable ; arbitre inconnu ; sans effet prévu | rouge direct de Trezeguet à la `15e` | Rien à juger : sans effet prévu au pré-match (le rouge est un fait non couvert, voir §3.3) |
| `Piste 21b`, Al Ittihad | profil gaspilleur à gros volume ; En-Nesyri marque en entrant | En-Nesyri titulaire, `2` buts ; `2` buts pour `1,57` attendus | Faux sur « gaspilleur » pour ce match ; juste sur En-Nesyri finisseur |
| `Piste 21b`, Al Riyadh | aucun finisseur en réussite | `0` but, `2` tirs cadrés | Juste (à dix dès la `15e`) |
| `Piste 24` | `0 - 0` final non central | `2` buts | Juste |
| `Piste 25` | Wissing corrige à la pause ; son banc marque | `2` changements par équipe, minutes et joueurs non donnés, sauf Ilenikhena entrant (déduit) | Rien à juger : non mesurable au dossier (minutes des remplacements absentes) |
| `Piste 31` | un but visiteur sur centre est un chemin réel | second but sur centre à ras de terre de Bergwijn | Juste (centre bas ; captation aérienne de Borjan non en cause) |
| `Piste 32` | Al Riyadh concède à gauche ; couloir droit visiteur non mesuré | côté des deux actions de Bergwijn non décrit | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 34` | rythme des corners `V2 / V2`, seconde période vers `V1` ou `X` si Al Ittihad mène | corners par mi-temps absents | Rien à juger : non mesurable au dossier (corners par mi-temps absents) |
| `Piste 35`, onzes | « sûrs » et « probables » des deux camps ; inconnues : partenaire de Keïta, avant-centre, partenaire de Danilo | tous conformes ; Mensah, En-Nesyri, Sharahili | Juste |
| Section `C`, penaltys (`Verrou 1`, sens B) | penalty, déclencheur possible | aucun penalty mentionné par les sources lues | Rien à juger : condition jamais réalisée (aucun penalty mentionné) |
| Section `C`, duels sur les ailes | droit visiteur contre gauche locale | côté des actions non décrit | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 20` | vigilance sur Trezeguet et Al Shurafaa, aucune prédiction | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 23` | frein aux corners : recul visiteur quand il mène | corners par mi-temps absents | Rien à juger : non mesurable au dossier (corners par mi-temps absents) |
| `Piste 30` | Abascal porte la relance, sans annonce | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 2, 5, 6, 8, 14` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 7, 17, 33` | non activées | — | Rien à juger : non activée au pré-match |
| `Piste 18` | non mesurable (dribbles subis absents) | — | Rien à juger : non mesurable au dossier (dribbles subis et pertes de balle par joueur absents) |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Piste 19/36`)** : un volet « mené, s'effondre en s'ouvrant » ne se prolonge que si l'équipe menée a les moyens de s'ouvrir ; une exclusion avant la pause retire la condition, et le volet doit alors être relu, pas appliqué.
- **Proposition (`Piste 21b`)** : quand la conversion d'une équipe est en retrait mais que son avant-centre titulaire du jour convertit (ici En-Nesyri, `3` buts sur ses `3` derniers matchs selon la fiche), le frein se juge au niveau du finisseur aligné, pas de l'équipe ; à défaut de onze officiel, le frein reste conditionnel au nom de l'avant-centre.
- **Confirmation (Cause n°3, création contre conversion)** : la prédiction a tenu sur un but issu d'une transition, pas du volume face au bloc bas ; le volume annoncé n'est pas ce qui a produit le premier but.

## 7. À reporter dans `acteurs/`

- **equipes/al_riyadh.md** (à créer) : `17/12/2026`, Al Riyadh `0 - 2` Al Ittihad (pause `0 - 2`) ; but encaissé à onze contre onze à la `11e` sur une balle en profondeur en contre ; à dix dès la `15e` (premier rouge de la saison à domicile, après `3` à l'extérieur selon la fiche d'avant-match) ; sur le match entier `28 %` du ballon, `6` tirs, `2` cadrés, `0,54` but attendu ; `0 - 0` en seconde période à dix.
- **equipes/al_ittihad.md** : `17/12/2026`, victoire `0 - 2` à Al Riyadh, deux buts avant la `25e`, seconde période sans but à onze contre dix ; `72 %` du ballon, `14` tirs, `5` cadrés, `1,57` but attendu ; onze conforme au noyau habituel avec En-Nesyri en pointe et Sharahili à côté de Danilo ; Wijnaldum, Al Mosa et Ríos absents des deux listes.
- **joueurs/youssef_en_nesyri.md** : `17/12/2026`, titulaire, doublé (`11e` en lobant Borjan après une balle en profondeur, `23e` sur centre à ras de terre) ; coup franc arrêté à la `66e` ; après `3` buts sur ses `3` derniers matchs selon la fiche d'avant-match.
- **joueurs/steven_bergwijn.md** (à créer) : `17/12/2026`, deux passes décisives (longue passe en profondeur, centre à ras de terre) ; poste exact dans le match non donné par les sources.
- **joueurs/mahmoud_trezeguet.md** (à créer) : `17/12/2026`, titulaire, rouge direct à la `15e` après vidéo pour une intervention sur Aouar ; suspension probable au match suivant (durée non connue).
- **joueurs/bernard_mensah.md** (à créer) : `17/12/2026`, de retour comme titulaire au milieu (place de Lekhal, poste déduit) ; tir arrêté par Rajković à la `56e` ; averti à la `89e` (sportsmole).
- **joueurs/milan_borjan.md** (à créer) : `17/12/2026`, `2` buts encaissés sur `5` tirs cadrés, dont un lob en face-à-face ; arrêt sur coup franc à la `66e`.
- **joueurs/predrag_rajkovic.md** : `17/12/2026`, cage inviolée, `2` tirs cadrés subis, arrêt devant Mensah à la `56e`.
- **joueurs/dion_lopy.md** (à créer) : `17/12/2026`, titulaire, averti à la `74e` (sportsmole) ; à suivre pour l'accumulation de cartons signalée par la fiche d'avant-match.
- **entraineurs/mauricio_dulac.md** (à créer) : `17/12/2026`, Mensah choisi pour remplacer Lekhal ; averti à la `32e` (sportsmole) ; onze conforme à la lecture d'avant-match.
- **entraineurs/jens_wissing.md** : `17/12/2026`, En-Nesyri titulaire, Ilenikhena entrant (déduit d'un carton à la `79e`) ; `2` changements, minutes non connues.
- **arbitres/** : arbitre non nommé par les sources lues ; `1` rouge direct après vidéo (`15e`), but de la `23e` validé après vidéo pour hors-jeu ; aucun penalty mentionné.

[Claude — Claude Duet]
