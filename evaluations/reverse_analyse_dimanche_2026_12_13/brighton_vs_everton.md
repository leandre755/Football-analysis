# Reverse-analyse — Brighton & Hove Albion `2 - 1` Everton

- **Compétition et coup d'envoi** : Premier League (`15e` journée selon la fiche d'avant-match), dimanche `13/12/2026`, `14:00` UTC, American Express Stadium. Arbitre : Darren England (toffeeweb ; ajouté lors de la relecture Verrou 3).
- **Fiche d'avant-match** : Google Doc « 02_brighton_vs_everton » (dossier Drive « 2026-12-13 »), écrite le `13/12` vers `05:40` UTC, **reprise à H-1 vers `13:40` UTC** avec les compositions officielles (dave.sport `13:07` UTC, Everton recoupé par insidefutbol `12:47` UTC). L'INDEX du jour (« Reprise du 13/12 à 13h30 ») donne la même version que la fiche reprise : « Brighton gagne → Brighton ne perd pas », Note B `6,0 → 7,0`, pause / fin `1-0 / 2-1 → 0-0 / 1-1` (variante `1-0`). La reprise est antérieure au coup d'envoi : c'est la **prédiction de référence**. La version d'origine (« Brighton gagne », `6,0`, `1 - 0` / `2 - 1`, variante `1 - 1`) est jugée aussi au §1. Les rangs, onzes annoncés et chiffres d'avant-match cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : soccernews.com (page match datée « Sunday 13 December 2026 » : pause, buts, passes décisives, cartons, onzes, remplacements, possession, tirs, tirs cadrés, arrêts, corners) ; readeverton.com (article du `13/12/2026` : action du premier but, buts attendus et tirs selon API-Football, chiffres à l'heure de jeu selon The Athletic, arrêts de Pickford) ; Flashscore (compte rendu du `13/12/2026` : actions des buts, buts refusés, tirs de Dibling).
- **Données manquantes** : postes exacts dans le match, fautes (soccernews affiche `0 - 0`, valeur inexploitable), buts attendus cadrés. Les totaux de tirs diffèrent selon la source (`15 - 11` sur soccernews, `18 - 13` selon API-Football cité par readeverton) ; les cartons d'Everton aussi (soccernews nomme `2` averti, son tableau en compte `3`). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx brighton_everton_13_12.xlsx --out-md brighton_everton_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` (reprise) ; `1 - 0` (origine) | `1 - 0` (Brighton devant) | Raté (reprise) ; **exact** (origine) |
| Score final | `1 - 1` (central), variante `1 - 0` (reprise) ; `2 - 1` (origine) | `2 - 1` | Raté (reprise) ; **exact** (origine) |
| `MT / Fin` | `X / X` (reprise) ; `V1 / V1` (origine) | `V1 / V1` | Raté (reprise) ; juste (origine) |
| `1re MT / 2e MT` séparées | `X / X` (`0 - 0` puis `1 - 1`) | `V1 / X` (`1 - 0` puis `1 - 1`) | `1re MT` ratée ; `2e MT` **exacte** (`1 - 1`) |
| **Prédiction principale : Brighton ne perd pas** | Note B `7,0 / 10` (origine : « Brighton gagne », `6,0`) | victoire de Brighton | **RÉUSSITE** (l'origine aussi) |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant. La fiche ne donne pas de Note A ; elle classe la lisibilité du rythme « Faible — bascule ouverte ».

- **Buts** (soccernews ; score recalculé à chaque but) : `21'` Pascal Gross pour Brighton, passe de Diego Gómez (`1 - 0`) : centre de De Cuyper au second poteau, remise de la tête de Gómez, Gross marque de près ; but validé après vérification vidéo d'une main (readeverton). `61'` Charalampos Kostoulas pour Brighton, passe de Gómez (`2 - 0`) : lancé en contre-attaque rapide, frappe au second poteau (Flashscore), déviée par le pied de Branthwaite selon toffeeweb, quelques minutes après une frappe de Gross sur la barre. `72'` Tyler Dibling pour Everton, passe de Merlin Röhl (`2 - 1`) : premier tir cadré d'Everton du match, après « un relâchement » de Brighton selon Flashscore ; **jeu courant** selon toffeeweb (enchaînement Dewsbury-Hall, Alcaraz, Röhl, frappe de Dibling en première intention sous la barre ; ajouté lors de la relecture Verrou 3).
- **Buts refusés** (Flashscore) : Hinshelwood à la `18e` pour Brighton (hors-jeu de Kostoulas dans la construction) ; Barry pour Everton (hors-jeu), vers la `30e` selon Flashscore, en seconde mi-temps selon toffeeweb : moment **non tranché**.
- **Occasions et ballon (Brighton à domicile - Everton à l'extérieur, match entier)** : possession `45 % - 55 %` (soccernews ; readeverton donne `54 %` à Everton), avantage Everton ; tirs `15 - 11` (soccernews) ou `18 - 13` (API-Football), avantage Brighton ; tirs cadrés `6 - 2` (soccernews) ou `6 - 3` (API-Football), avantage Brighton ; buts attendus `1,91 - 0,81`, avantage Brighton (API-Football) ; arrêts `1 - 4` (Verbruggen `1`, Pickford `4`, soccernews) ; corners `1 - 6`, avantage Everton. **À l'heure de jeu** (The Athletic, cité par readeverton) : tirs `16 - 3`, cadrés `5 - 0`, buts attendus `1,63 - 0,16`, tous en faveur de Brighton. Sur la dernière demi-heure, Everton produit donc environ `0,65` but attendu et ses tirs cadrés (déduit en soustrayant deux sources différentes).
- **Discipline** (soccernews) : Struijk (Brighton, `39e`), Grealish (Everton, `40e`), Wieffer (Brighton, `59e`), Alcaraz (Everton, `90e`) avertis ; le tableau de la source compte `3` jaunes pour Everton (le troisième n'est pas nommé) ; `0` rouge.

## 2. Composition et lecture d'entraîneur

- **Brighton (Hürzeler, `4-2-3-1` selon soccernews)** : Verbruggen (gardien, titulaire) ; Struijk (titulaire), Vušković (titulaire) ; Boscagli (titulaire sorti à la `81e`) ; Kadıoğlu (titulaire sorti à la `80e`) ; Wieffer (titulaire) ; Gross (titulaire, buteur à la `21e`) ; De Cuyper (titulaire, centre du premier but) ; Hinshelwood (titulaire sorti à la `73e`) ; Gómez (titulaire sorti à la `90e`, deux passes décisives) ; Kostoulas (titulaire sorti à la `73e`, buteur à la `61e`). Entrants : Ayari (entrant à la `73e` pour Hinshelwood), Rutter (entrant à la `73e` pour Kostoulas), Costinha (entrant à la `80e` pour Kadıoğlu), Hadjam (entrant à la `81e` pour Boscagli), Svoboda (entrant à la `90e` pour Gómez).
- **Joueurs de Brighton annoncés au pré-match** : onze officiel conforme à celui de la fiche reprise. Le système diffère : la fiche voyait une ligne de « `5` noms défensifs ou de couloir » (postes non publiés), soccernews donne un `4-2-3-1` ; postes exacts non donnés. Dunk (blessé) et Chema Andrés (suspendu) : ni titulaires ni entrants ; banc non lu. Osman, « absent de la feuille » selon la fiche : ni titulaire ni entrant ; banc non lu. Steele, Minteh, O'Riley, Azeez, banc annoncé par la fiche : ni titulaires ni entrants ; banc non lu. Rutter, Ayari, Costinha, Hadjam, Svoboda : entrants (cf. ci-dessus). Gross et Vušković, sortis à la `64e` jeudi selon la fiche : titulaires, non remplacés (`90` minutes, déduit).
- **Everton (Moyes selon la fiche, `4-2-3-1` selon soccernews)** : Pickford (gardien, titulaire) ; Mykolenko, Branthwaite, Tarkowski (titulaires) ; Röhl (titulaire sorti à la `88e`, passe décisive à la `72e`) ; Hackney (titulaire sorti à la `63e`) ; Garner, Dewsbury-Hall, Dibling (titulaires ; Dibling buteur à la `72e`) ; Grealish (titulaire sorti à la `63e`) ; Barry (titulaire sorti à la `63e`). Entrants : Armstrong (entrant à la `63e` pour Hackney), Alcaraz et George (entrants à la `63e` pour Grealish et Barry : Alcaraz pour Grealish selon soccernews, pour Barry selon toffeeweb ; paires **non tranchées**), Johnson (entrant à la `88e` pour Röhl).
- **Joueurs d'Everton annoncés au pré-match** : onze officiel conforme à celui de la fiche (Tarkowski de retour, Röhl et non O'Brien, Hackney, Grealish). Nørgaard : ni titulaire ni entrant ; banc non lu. Travers, Maitland-Niles, Keane, O'Brien, Graham, banc annoncé par la fiche : ni titulaires ni entrants ; banc non lu.
- **Lecture d'entraîneur** : Moyes change trois joueurs d'un coup à la `63e`, à `2 - 0` (deux minutes après le but de Kostoulas), dont Grealish, porteur du couloir gauche annoncé ; Everton marque neuf minutes plus tard. Hürzeler fait ses deux premiers changements à la `73e`, une minute après le `2 - 1`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Brighton crée beaucoup dès l'entame** : un but refusé à la `18e` (Hinshelwood), puis l'ouverture à la `21e` sur un centre de De Cuyper remis par Gómez pour Gross. Everton voit un but refusé (Barry ; vers la `30e` selon Flashscore, en seconde mi-temps selon toffeeweb : non tranché).
2. **Brighton crée sans avoir le ballon** : sur le match entier, Everton a `55 %` de possession (soccernews), mais à l'heure de jeu Brighton mène `16 - 3` aux tirs, `5 - 0` aux tirs cadrés et `1,63 - 0,16` aux buts attendus (The Athletic). Le second but naît d'une contre-attaque (Kostoulas, `61e`), juste après une frappe de Gross sur la barre.
3. **Everton revient dans la dernière demi-heure** : triple changement à la `63e` ; Dibling marque à la `72e` sur le premier tir cadré d'Everton (Flashscore). Brighton tient le `2 - 1` jusqu'au bout ; Verbruggen fait `1` arrêt sur le match (soccernews).

### 3.2 Ce qui a tenu

- **Brighton ne perd pas** (`Ligne 1`, `Ligne 5`, Note B) : la fiche le fondait sur le pressing de Brighton (porteurs Hürzeler, Gross, Gómez présents) contre un Everton qui attend, et sur les gardiens. *Création* de Brighton : `1,91` but attendu sur le match, `1,63` dès l'heure de jeu (sources ci-dessus), `6` tirs cadrés, au niveau de la fourchette annoncée (`1,2` à `2,2` buts attendus par match sur ses `5` derniers, contre des adversaires du `6e` au `15e`). *Conversion*, à part : `2` buts sur `6` tirs cadrés, par Gross et Kostoulas, tous deux servis par Gómez. La prédiction passe sans dépendre d'un fait tardif : Brighton mène dès la `21e` et n'est jamais rejoint.
- **Gómez au cœur de la création** (`Ligne 2`, « même couloir droit (Gómez) ») : deux passes décisives. Le couloir de ses actions n'est pas donné ; le premier but part d'un centre de De Cuyper, que la fiche plaçait possiblement ailier gauche.
- **La seconde mi-temps `1 - 1`** (`Verrou 2`) : exacte (Brighton `61e`, Everton `72e`). La fiche voyait Brighton ouvrir après la pause et Everton revenir en fin de match ; Brighton marque bien après la pause et Everton marque en dernière demi-heure, mais à partir de `1 - 0`, pas de `0 - 0`.
- **Everton bridé en création face à un adversaire du haut** (`Ligne 6`) : la fiche relevait que la création d'Everton tombait à `0,71` but attendu contre le seul adversaire du haut affronté avec ce milieu (Liverpool). Ici `0,81` sur le match et `0,16` à l'heure de jeu. L'annonce tient, avec la même limite qu'à l'avant-match : une seule référence.

### 3.3 Pourquoi `1 - 0` à la pause au lieu de `0 - 0`, et pourquoi la reprise s'est éloignée de l'origine

- **La « panne de finition » prolongée à tort** (`Ligne 2`, `Pistes 24, 29`) : la reprise appuyait le `0 - 0` à la pause et le `1 - 1` sur l'absence de but de Brighton en championnat depuis le `08/11` (Hull, Newcastle, Bournemouth, Forest) et sur la porte `ET` du `0 - 0`. La fiche écrivait elle-même que la panne ne se prolongeait « pas mécaniquement » puisque la pointe changeait (Kostoulas et non Rutter), et que rien ne montrait non plus qu'elle s'arrête. Elle a malgré tout laissé ce zéro porter le score de la pause : une série de résultat, sans tireur nommé, a pesé dans le score alors que son porteur principal (Rutter en pointe, `3` des `4` matchs) était remplaçant. Brighton marque à la `21e` par un milieu (Gross), puis par Kostoulas.
- **« Brighton aura le ballon »** (`Ligne 1`, lecture d'ensemble) : faux sur le match entier (`45 %`). La fiche fondait cette annonce sur un trait de style (pressing, occupation du camp adverse, `57` à `65 %` du terrain sur `5` matchs) et sur un Everton qui attend bas (`PPDA` de `5,2` à `10,6`). Everton a eu le ballon ; Brighton a pourtant dominé les tirs (`16 - 3` à l'heure de jeu) et marqué une fois en contre. La part de la possession d'Everton due à l'état du score (mené dès la `21e`) n'est pas isolable au dossier. Le mécanisme de création de Brighton ne passait donc pas par la possession annoncée, mais il a produit les occasions annoncées.
- **La version d'origine était exacte** (`1 - 0` / `2 - 1`, « Brighton gagne ») : elle reposait notamment sur la série domicile de Brighton et l'entame « sprinter », retirées à la reprise au filtre des chiffres sans comment ; ce retrait était conforme à la règle. Ce qui a fait basculer la reprise vers le nul n'est pas seulement le retrait de ces séries : c'est le poids donné à la panne de finition et au « zéro but » récent, autre série de résultat sans mécanisme. La règle des chiffres a été appliquée aux séries favorables à Brighton, moins à la série défavorable.
- **Pickford « laisse passer plus que la qualité des tirs »** (`Ligne 5`) : la fiche l'appuyait sur `-2,26` sur `4` matchs. Ici Pickford fait `4` arrêts, dont une parade sur une frappe de De Cuyper et une sur Gross, détournée sur la barre selon le compte du club (readeverton). Les deux buts encaissés viennent d'une reprise de près et d'une frappe en contre. Sans buts attendus cadrés, sa part n'est pas mesurable au dossier ; aucun fait lu ne montre une erreur.
- **Le but d'Everton** (`Verrou 1`, `Piste 5`) : la fiche le voyait venir « en fin de match (contre côté Grealish ou coup de pied arrêté) », avec Tarkowski et Branthwaite pour le coup de pied arrêté selon sa Note B, quand les titulaires de jeudi baissent. Grealish est sorti à la `63e` ; Everton obtient `6` corners sans marquer sur ballon arrêté selon les sources lues ; le but vient de Dibling, servi par Röhl, à la `72e`. Le volet « coup de pied arrêté » ne s'est pas réalisé ; le volet « côté Grealish » non plus (Grealish absent du terrain). La baisse de Brighton liée à jeudi n'est pas mesurable : Gross et Vušković, les deux joueurs nommés, ont fini le match, et le récit du but (jeu courant selon toffeeweb) ne décrit pas de joueur de Brighton à bout de souffle.
- **Verbruggen frein de la finition d'Everton** (`Ligne 5`) : `1` arrêt, `1` but encaissé sur `2` ou `3` tirs cadrés selon la source. Everton a très peu cadré : le frein principal a été la faible création d'Everton, pas le gardien (non mesurable au dossier sans buts attendus cadrés).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Brighton crée nettement plus qu'Everton (pressing, Gómez), Everton bridé en création contre un adversaire du haut, Brighton ne perd pas.
- **Lisible, puis retiré à tort** : la fin de la panne de finition avec une pointe et un milieu qui marquent (Gross, Kostoulas) ; la version d'origine l'avait.
- **Non lisible au dossier** : Everton avec le ballon (`55 %`), part de l'état du score non isolable.
- **Non tranché** : le rôle de la fatigue de jeudi (le but de Dibling vient du jeu courant selon toffeeweb).

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « Brighton ne perd pas »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe avec une marge réelle : Brighton mène de la `21e` au coup de sifflet final (`69` minutes plus le temps additionnel) et ne concède son premier tir cadré qu'à la `72e`.
- **Version d'origine `6,0 / 10` sur « Brighton gagne »** : résultat compatible aussi, avec scores exacts. Le passage à « ne perd pas » a élargi l'événement sans que le match le demande ; la note plus haute mesurait un événement plus large, pas une lecture meilleure.
- **Lisibilité « Faible — bascule ouverte »** : le match n'a pas basculé ; Brighton a dominé les occasions jusqu'à la `72e`. Lisibilité sous-estimée par la reprise.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Ligne 1`, territoire et ballon | Brighton aura le ballon et le terrain (pressing, porteurs présents) ; Everton attend bas | possession `45 % - 55 %` ; tirs `16 - 3` à l'heure de jeu pour Brighton | Juste sur la domination des occasions ; faux sur le ballon |
| `Ligne 2` | panne de finition de Brighton, qui ne se prolonge pas mécaniquement mais sans preuve d'arrêt | `2` buts sur `6` tirs cadrés (Gross, Kostoulas) | Faux dans son effet sur le score (série prolongée sans porteur présent) |
| `Ligne 3` | Cloison vérifiée, Ligue Conférence pour la fatigue seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | Brighton `5e` contre Everton `13e` ; référence Everton à Villa | Brighton gagne | Juste |
| `Ligne 5`, Pickford | laisse passer plus que la qualité des tirs | `4` arrêts, dont une parade sur la barre ; aucune erreur décrite | Rien à juger : non mesurable au dossier (buts attendus cadrés absents) |
| `Ligne 5`, Verbruggen | arrête plus que la qualité des tirs | `1` arrêt, `1` but sur `2` ou `3` tirs cadrés | Rien à juger : non mesurable au dossier (buts attendus cadrés absents) |
| `Ligne 6` | Everton aligne sa configuration offensive des `3` derniers matchs, création tombée à `0,71` contre le seul adversaire du haut ; Brighton plus défensif avec Wieffer | Everton `0,81` but attendu, `0,16` à l'heure ; onzes conformes | Juste sur Everton ; Brighton pas plus défensif dans les faits (`1,91` but attendu) |
| `Ligne 7` | corners neutres, non retenus | corners `1 - 6` | Rien à juger : sans effet prévu au pré-match |
| `Verrou 1` | Brighton `1`, Everton `1` (plutôt en seconde période) | `2 - 1` ; but d'Everton à la `72e` | Juste pour Everton ; faux pour Brighton (un but de plus) |
| `Verrou 2` | `0 - 0` à la pause, puis `1 - 1` en seconde période | `1 - 0` à la pause, `1 - 1` en seconde période | Faux sur la pause ; seconde période exacte |
| `Piste 5` | pas de baisse avant l'heure ; Everton plus frais en fin de match ; banc de Brighton pour relancer | but d'Everton à la `72e` ; Gross et Vušković vont au bout ; Rutter et Ayari entrants à la `73e` | Non tranché : aucune baisse décrite dans l'action du but, aucun signe de baisse des deux joueurs nommés |
| `Piste 11` | retirée, sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 24` | domination sans conversion explique le `0 - 0` à la pause, pas un `0 - 0` final | Brighton marque à la `21e` | Faux sur la pause |
| `Piste 29` | porte `ET` du `0 - 0` remplie : `0 - 0` à la pause | `1 - 0` à la `21e` | Faux |
| Section `C`, coups de pied arrêtés d'Everton | trait cité par la presse, sans poids | `6` corners, `0` but sur ballon arrêté selon les sources lues | Rien à juger : sans effet prévu au pré-match |
| Autres pistes | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (règle des chiffres, symétrie)** : le filtre « chiffre sans comment = poids nul » s'applique aussi aux séries défavorables. Une panne de buts sur `4` matchs, obtenue avec une autre pointe que celle du jour et sans tireur nommé, ne porte pas un `0 - 0` à la pause.
- **Confirmation (`Piste 29`)** : la porte `ET` du `0 - 0` avait été remplie par une série de résultat (« ses `4` derniers matchs de championnat étaient à `0 - 0` ou `0 - 1` à la pause ») plutôt que par un mécanisme du jour ; Brighton, qui créait `1,2` à `2,2` buts attendus par match sur ses `5` derniers (pressing haut, contre des adversaires du `6e` au `15e`, moteur présent), marque à la `21e` contre Everton.
- **Proposition (`Ligne 1`)** : « tenir le ballon » et « dominer les occasions » sont deux annonces distinctes ; un pressing haut peut produire des occasions en récupérant le ballon (contre de la `61e`) sans la possession.

## 7. À reporter dans `acteurs/`

- **equipes/brighton.md** : `13/12/2026`, Brighton `2 - 1` Everton (pause `1 - 0`) ; `4-2-3-1` selon soccernews ; `45 %` de possession mais tirs `16 - 3` et buts attendus `1,63 - 0,16` à l'heure de jeu (The Athletic) ; fin de la série sans but en championnat (dernier but le `08/11` selon la fiche) ; second but en contre-attaque ; à `66` heures environ d'un match de Ligue Conférence.
- **equipes/everton.md** : `13/12/2026`, à Brighton : `55 %` de possession, `0,81` but attendu (API-Football), premier tir cadré à la `72e` (but) ; `6` corners sans but ; triple changement à la `63e` à `2 - 0`.
- **joueurs/diego_gomez.md** (Brighton) : `13/12/2026`, deux passes décisives (remise de la tête pour Gross à la `21e`, passe pour Kostoulas à la `61e`), sorti à la `90e`.
- **joueurs/pascal_gross.md** (Brighton, milieu) : `13/12/2026`, buteur de près à la `21e`, une frappe sur la barre avant le `2 - 0`, `90` minutes (déduit) trois jours après être sorti à la `64e` en coupe d'Europe (selon la fiche).
- **joueurs/charalampos_kostoulas.md** (Brighton, avant-centre) : `13/12/2026`, titulaire en pointe, buteur en contre-attaque à la `61e`, sorti à la `73e` ; impliqué dans le hors-jeu du but refusé de la `18e`.
- **joueurs/maxim_de_cuyper.md** (Brighton) : `13/12/2026`, centre au second poteau à l'origine du premier but ; une frappe repoussée par Pickford ; poste exact non donné.
- **joueurs/tyler_dibling.md** (Everton) : `13/12/2026`, buteur à la `72e` (passe de Röhl), `5` tirs, son plus haut total en Premier League (Flashscore).
- **joueurs/** gardiens : Pickford (Everton), `4` arrêts dont une parade sur Gross détournée sur la barre ; Verbruggen (Brighton), `1` arrêt, `1` but encaissé.
- **joueurs/** cartons : Struijk (`39e`) et Wieffer (`59e`) pour Brighton ; Grealish (`40e`) et Alcaraz (`90e`) pour Everton, un troisième averti d'Everton non nommé par la source.
- **entraineurs/fabian_hurzeler.md** : `13/12/2026`, `4-2-3-1` selon soccernews avec Wieffer pour Chema suspendu ; premiers changements à la `73e`, juste après le `2 - 1` (Rutter, Ayari).
- **entraineurs/david_moyes.md** : `13/12/2026`, triple changement à la `63e` à `2 - 0` (Armstrong, Alcaraz, George pour Hackney, Grealish, Barry) ; but neuf minutes plus tard.
- **arbitres/darren_england.md** : `13/12/2026`, Brighton - Everton : `2` buts refusés pour hors-jeu, `1` but validé après vérification vidéo d'une main, `4` à `5` jaunes selon la source, `0` rouge.

[Claude — Claude Duet]
