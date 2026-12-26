# Reverse-analyse — Al Hazem `1 - 6` Al Qadsiah

- **Compétition et coup d'envoi** : Saudi Pro League (`16e` journée selon la fiche d'avant-match), mardi `15/12/2026`, `14:50` UTC, Ar-Rass Stadium. Arbitre : Shukri Al Hanfosh (365scores, statshub).
- **Fiche d'avant-match** : chat principal, `analyses_football/2026-12-15/01_al_hazem_vs_al_qadsiah.md` (onzes probables, aucune reprise `H-1` trouvée). Les rangs, entraîneurs et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `15/12` vers `18:15` UTC) : soccerstats.com (séquence des buts, possession, corners), 365scores (buts attendus, tirs, tirs cadrés, possession, passe décisive du premier but), statshub.com (score final, arbitre). FotMob est inaccessible depuis ce poste.
- **Données manquantes** : compositions réelles, remplacements, systèmes, cartons, grosses occasions, buts attendus cadrés, découpage par mi-temps des statistiques et origine de chaque but ne figurent dans aucune source lue. La règle « collecte complète avant rédaction » (`05`, règle bloquante n°1) n'est donc **pas remplie** : cette fiche est provisoire sur tout ce qui touche à la feuille et au déroulé des actions. Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx al_hazem_al_qadsiah_15_12.xlsx --out-md al_hazem_al_qadsiah_15_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (Al Qadsiah devant) | `1 - 3` | Raté (issue juste) |
| Score final | `0 - 2` (central), variantes `0 - 1` et `1 - 2` | `1 - 6` | Raté (issue juste) |
| `MT / Fin` | `V2 / V2` | `V2 / V2` | Juste |
| `1re MT / 2e MT` séparées | `V2 / V2` (`0 - 1` puis `0 - 1`) | `V2 / V2` (`1 - 3` puis `0 - 3`) | Juste |
| **Prédiction principale : Al Qadsiah marque** | Note B `8,0 / 10` | premier but à la `4e` (Quiñones) | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (soccerstats ; score recalculé à chaque but) : `4'` Julián Quiñones (`0 - 1`, passe décisive de Mohammed Al Qahtani selon 365scores), `6'` Mateo Retegui (`0 - 2`), `30'` Aboubacar Diakité pour Al Hazem (`1 - 2`), `38'` Quiñones (`1 - 3`), `64'` Quiñones (`1 - 4`), `73'` Nacho Fernández (`1 - 5`), `76'` Abdullah Al Salem (`1 - 6`). Aucune source lue ne décrit l'action d'un seul de ces buts ; 365scores n'indique pas de penalty, sans que cela suffise à l'exclure. L'origine de chaque but (jeu courant, coup de pied arrêté, penalty) reste **non tranchée**.
- **Occasions et ballon (Al Hazem à domicile - Al Qadsiah à l'extérieur, match entier)** : buts attendus `1,19 - 3,84`, avantage Al Qadsiah ; tirs `5 - 16`, avantage Al Qadsiah ; tirs cadrés `2 - 11`, avantage Al Qadsiah ; possession `36 % - 64 %` (365scores ; soccerstats donne `37 % - 63 %`), avantage Al Qadsiah ; corners `3 - 7` (soccerstats), avantage Al Qadsiah. Découpage par mi-temps : absent des sources lues.
- **Cartons, fautes, grosses occasions, arrêts, gardiens alignés** : non trouvés.

## 2. Composition et lecture d'entraîneur

- **Feuille réelle** : non trouvée. Seuls faits établis par les buts : `Quiñones`, `Retegui`, `Nacho Fernández`, `Al Salem` et `Mohammed Al Qahtani` (Al Qadsiah), et `Diakité` (Al Hazem) étaient sur le terrain au moment de leur but ou de leur passe décisive.
- **Statuts fermés** : `Quiñones`, `Retegui` et `Al Qahtani` sont **titulaires (déduit : sur le terrain à la `4e` ou à la `6e`, feuille non trouvée)**. Pour `Nacho Fernández`, `Al Salem` et `Diakité`, le statut (titulaire ou entrant) est **non mesurable au dossier**. Pour tous les autres joueurs annoncés au pré-match (dont `Staněk`, `Pululu`, `Reijnders`, `Al Juwayr`, `Weigl`, `Al Ammar`, `Sani Suleiman` ; et `Abu Al Shamat`, noté « incertain » par la fiche) : **non mesurable au dossier**.
- **Écarts avec la lecture d'avant-match** :
  - `Retegui` et `Quiñones` titulaires (déduit) : conforme au onze probable.
  - `Mohammed Al Qahtani` titulaire (déduit) : il n'était **pas** dans le onze probable (`3-5-2` avec Al Ammar et Sani Suleiman en pistons, selon la fiche) ; la fiche ne le citait que sur la liste du pack. Son poste réel n'est pas donné par les sources lues.
  - `Diakité` buteur à la `30e` : la fiche le présentait comme un entrant offensif habituel de Kadri (buteur à la `90+4e` à Dammam, entré à la `75e`). Qu'il ait débuté ou soit entré avant la `30e`, il était sur le terrain dès la première demi-heure, ce que la fiche n'annonçait pas.
  - **Systèmes** (`4-2-3-1` ou `5-4-1` pour Kadri, `3-5-2` pour Rodgers) : non mesurables au dossier.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Deux buts d'Al Qadsiah dans les six premières minutes** : Quiñones à la `4e`, servi par Al Qahtani, puis Retegui à la `6e`. L'avance d'Al Qadsiah à la pause était prévue ; c'est l'ampleur qui sort du scénario dès la `6e`.
2. **Al Hazem réduit l'écart puis reprend un but avant la pause** : Diakité à la `30e` (`1 - 2`), Quiñones à la `38e` (`1 - 3`). Al Hazem finit le match avec `1,19` but attendu sur `5` tirs : une moyenne par tir élevée, qui peut venir d'une grosse occasion ou d'un penalty, ce que les sources lues ne disent pas (part non tranchée).
3. **Trois buts d'Al Qadsiah entre la `64e` et la `76e`** : Quiñones, Nacho, Al Salem. Al Salem figurait sur la liste du pack comme entrant possible ; son statut réel est non mesurable au dossier.

### 3.2 Ce qui a tenu

- **Le but d'Al Qadsiah** (`Lignes 1, 2, 4`) : la fiche le fondait, selon son texte, sur l'axe de Rodgers (Reijnders, Al Juwayr, Weigl, Quiñones ; passage de la fiche non vérifiable au dossier) face à un Al Hazem `14e` qui avait encaissé dans ses `6` derniers matchs. *Création*, sur le match entier : `16` tirs, `11` cadrés et `3,84` buts attendus pour Al Qadsiah, au-dessus du haut de la fourchette annoncée (`1,1` à `3,3` buts attendus par déplacement contre des équipes du `6e` au `16e`, deux matchs écartés). *Conversion*, à part : `6` buts sur `11` tirs cadrés, par Quiñones (`3`), Retegui, Nacho et Al Salem ; un penalty parmi ces buts n'étant pas exclu, la conversion de jeu courant n'est pas isolable au dossier. Le premier but à la `4e` règle la prédiction sans dépendre d'un fait tardif. **Le mécanisme annoncé** (création par l'axe Reijnders–Al Juwayr–Weigl) **n'est pas vérifiable au dossier** : la présence de ces trois joueurs et la zone des tirs ne figurent dans aucune source lue.
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : la porte `ET` était déclarée non remplie parce qu'Al Hazem, à domicile, n'avait connu le `0 - 0` à la pause qu'une fois en `7` réceptions et avait encaissé avant la pause dans `4` réceptions sur `7`. Le `1 - 3` à la pause confirme ce côté de la porte.
- **Les issues par période** : Al Qadsiah devant à la pause et gagnant de la seconde période, comme annoncé (`V2 / V2`), avec un écart deux fois plus grand que prévu en première mi-temps (`2` buts contre `1`) et trois fois plus grand en seconde (`3` contre `1`).
- **Des buts encaissés après l'heure** (`Piste 5` : période annoncée, mécanisme non vérifiable) : trois buts encaissés entre la `64e` et la `76e`, comme annoncé (défense d'Al Hazem plus exposée après l'heure, quand Rodgers fait entrer ses remplaçants). Al Hazem en avait aussi encaissé trois avant la pause (de la `4e` à la `38e`) : le rythme de buts encaissés est plus élevé après la `60e` (`3` en une demi-heure contre `3` en une heure), mais Al Hazem est alors mené `1 - 3`, et l'exposition par période (tirs) n'est pas isolable au dossier. Le comment invoqué (entrées de Rodgers) n'est pas vérifiable sans la feuille ; Nacho, buteur à la `73e`, était dans le onze probable.

### 3.3 Pourquoi `1 - 3` et `1 - 6` au lieu de `0 - 1` et `0 - 2`

- **Les gros écarts d'Al Qadsiah ont été retirés de la lecture sans examen de leur cause** : la fiche a neutralisé, au titre de l'écart de `4` buts ou plus (`07`, Cause n°10), le `0 - 5` à Al Kholood (`9e`) et le `0 - 6` à Al Riyadh (`15e`). Avec ce match contre Al Hazem (`14e`), Al Qadsiah compte trois victoires à l'extérieur par `5` buts d'écart ou plus, toutes contre des équipes classées de la `9e` à la `15e` place. La fiche ne donne pour cause de la neutralisation que l'écart lui-même (« neutralisé, `5` buts d'écart ») et n'écrit pas, pour chacun de ces écarts, qui l'avait produit et contre quel bloc ; elle a gardé comme références les déplacements restants (Al Shabab `1 - 3`, Neom `0 - 2`, Al Diriyah `0 - 2`, Al-Taawoun `0 - 1`, et la défaite à Al Nassr `1 - 0`), tous à `2` buts d'écart ou moins, et placé le plafond à `2` buts. Ce match ne prouve pas que ces trois écarts ont la même cause : la configuration du match analysé (systèmes, onzes) est non mesurable au dossier. Il montre en revanche que la neutralisation a été appliquée sans la question qui la justifie (accident ou mécanisme ?).
- **La finition de Quiñones** (`Piste 21b`) : la fiche le notait en dessous de ses occasions (`2` buts pour `2,74` buts attendus sur `5` matchs), écrivait qu'« aucun finisseur d'Al Qadsiah n'est en surrégime réel » et son `Verrou 1` écrivait, dans la partie conversion : « Reijnders neutre une fois le `0 - 6` à Al Riyadh écarté, Quiñones en dessous » puis « `2` buts, pas `3`, parce que la largeur est réduite sans les pistons habituels et que Kadri peut fermer ». Le déficit de Quiñones figure donc dans la conversion, mais les deux raisons données au plafond sont autres. Il marque trois fois (penalty non exclu). Un déficit sur `5` matchs, sans cause nommée (blessure, poste, gardiens adverses), n'avait de poids à donner ni dans un sens ni dans l'autre.
- **Le volet « Al Hazem mené » de la `Piste 19/36`** : la fiche annonçait que, mené à la pause à domicile, Al Hazem n'avait ni égalisé ni concédé davantage après la pause (`0 - 0` en seconde période contre Al Diriyah et Al Nassr), en restant bas. Mené `1 - 3` à la pause, Al Hazem n'égalise pas (partie juste) mais encaisse `0 - 3` en seconde période (partie fausse). Les deux références étaient des matchs où Al Hazem était resté bas, dont le `5-4-1` contre Al Nassr ; la configuration d'Al Hazem dans le match analysé est non mesurable au dossier, si bien que le volet a été prolongé sans que sa condition (bloc bas) soit vérifiable.
- **« Al Hazem `0` »** (`Verrou 1`) : Al Hazem marque une fois. La fiche gardait la variante `1 - 2` par son couloir droit ; le but de Diakité n'est pas décrit (couloir, ballon arrêté ou penalty : non tranché), et la variante ne peut pas être créditée sur son mécanisme.
- **Le gardien d'Al Hazem** (`Ligne 5`, poids nul au pré-match) : le gardien aligné n'est pas connu. Al Hazem encaisse `6` buts sur `11` tirs cadrés subis pour `3,84` buts attendus au total : la finition d'Al Qadsiah a dépassé la qualité moyenne de ses tirs (`+2,16`), la part du gardien ne se juge pas sans les buts attendus cadrés.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le but et la victoire d'Al Qadsiah, une défense d'Al Hazem qui encaisse avant la pause à domicile.
- **Écarté par la méthode, sans examen** : l'ampleur, à cause de la neutralisation des deux écarts larges contre des équipes classées `9e` et `15e`.
- **Non tranché** : l'origine des sept buts, les onzes, les systèmes, le statut de Diakité et d'Al Salem.

## 4. Ce que la note aurait dû dire

- **Note B `8,0 / 10` sur « Al Qadsiah marque »** : l'événement arrive à la `4e`, sans dépendre d'un fait tardif ; le mécanisme annoncé n'est pas vérifiable au dossier. L'apport annoncé était `0` (la fiche écrivait « apport 0 : cas courant, notre lecture n'ajoute rien ») : le résultat ne contredit pas ce calibrage.
- **Note A `5,5 / 10` (lisibilité du score)** : trop haute au regard du réel. Elle semblait ne mesurer (déduit) que la dispersion entre `0 - 1`, `0 - 2` et `1 - 2`, parce que l'ampleur possible avait été retirée par la neutralisation.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Lignes 1, 2, 4` | Al Qadsiah crée et marque contre ce profil d'adversaire | `16` tirs, `3,84` buts attendus, `6` buts ; porteurs de la création non vérifiables | Juste sur le résultat, mécanisme non vérifiable |
| `Piste 29` | `0 - 0` à la pause refusé (Al Hazem ne ferme pas à domicile) ; avance d'Al Qadsiah à la pause, repère faible | `1 - 3` à la pause | Juste |
| `Piste 5` | défense d'Al Hazem plus exposée après l'heure | `0 - 3` entre la `64e` et la `76e`, alors qu'Al Hazem est mené `1 - 3` | Partiel (buts après l'heure comme annoncé ; mécanisme, les entrées de Rodgers, non mesurable au dossier) |
| `Piste 19/36` volet « Al Hazem mené » | n'égalise pas et ne concède pas davantage après la pause | n'égalise pas ; concède `0 - 3` en seconde période | Trompeur (sur « ne concède pas davantage ») |
| `Piste 19/36` volet « Al Qadsiah mène » | continue de marquer après la pause | `3` buts après la `64e` | Juste |
| `Piste 19/36` volet « Al Hazem mène » | condition peu probable | — | Rien à juger : condition jamais réalisée (Al Hazem jamais devant) |
| `Piste 21b`, Al Qadsiah | aucun finisseur en surrégime, Quiñones en dessous | triplé de Quiñones (penalty non exclu) ; Retegui, Nacho et Al Salem buteurs ; buts attendus individuels absents | Faux sur Quiñones « en dessous » ; cette annonce n'était pas une raison écrite du plafond |
| `Piste 21b`, Al Hazem | Pululu en surrégime sans moteur | Pululu : statut non mesurable au dossier ; le seul but d'Al Hazem est de Diakité | Rien à juger : non mesurable au dossier (feuille absente) |
| `Pistes 16 et 33` | si `5-4-1`, l'écart se réduit à un but | système de Kadri absent des sources lues | Rien à juger : non mesurable au dossier |
| `Piste 22` | Al Qadsiah sans ses deux pistons habituels | feuille absente ; Al Qahtani titulaire (déduit), poste non donné | Rien à juger : non mesurable au dossier |
| `Piste 32` | seule voie de création d'Al Hazem : couloir droit | action du but de Diakité non décrite | Rien à juger : non mesurable au dossier |
| `Piste 20` | Retegui de retour récent | buteur à la `6e` ; minutes jouées absentes | Rien à juger : non mesurable au dossier |
| Lecture d'entraîneur (`05` §1, section `0` de la fiche) | onzes probables | feuille absente, sauf Al Qahtani titulaire (déduit) non annoncé ; système jugé aux Pistes 16 et 33 | Rien à juger : non mesurable au dossier |
| `Ligne 5` | Staněk neutre, poids nul | gardiens alignés non connus ; buts attendus cadrés absents | Rien à juger : non mesurable au dossier |
| `Ligne 6` | aucune absence nouvelle qui coupe la création d'Al Qadsiah | feuille absente | Rien à juger : non mesurable au dossier |
| `Ligne 7` | corners non retenus comme prédiction | corners `3 - 7` (Al Hazem - Al Qadsiah), sans annonce à juger | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloisonnement des matchs d'Asie | sans annonce sur le match | Rien à juger : sans effet prévu au pré-match |
| `Pistes 7, 8, 21a` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 1, 11, 12, 13, 14, 17, 18, 23, 24, 25, 30, 31, 34` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (Cause n°10, affinage)** : un écart de `4` buts ou plus se neutralise quand sa cause est un accident (exclusion précoce, gardien remplaçant, réussite contre le cours du jeu). Avant de neutraliser, écrire pour chaque écart large qui l'a produit et contre quel bloc ; si plusieurs écarts larges d'une même équipe partagent porteurs et profil d'adversaire, ils servent à fixer le plafond de buts au lieu d'être retirés. À confirmer quand la feuille de ce match sera disponible.
- **Proposition (`Piste 21b`)** : un déficit de finition sur `5` matchs, sans cause nommée, a un poids nul dans les deux sens ; il ne sert ni à monter ni à baisser un plafond de buts.
- **Proposition (`Piste 19/36`)** : un volet « mené, reste bas » ne se prolonge que si la configuration des matchs de référence (bloc bas, `5-4-1`) est confirmée par la feuille du match analysé ; à défaut, il reste une hypothèse sans poids sur le score.

## 7. À reporter dans `acteurs/`

- **equipes/al_qadsiah.md** : `15/12/2026`, Al Hazem `1 - 6` Al Qadsiah (pause `1 - 3`) ; tirs `5 - 16`, cadrés `2 - 11`, buts attendus `1,19 - 3,84`, possession `36 % - 64 %` (Al Hazem - Al Qadsiah) ; troisième victoire à l'extérieur par `5` buts d'écart ou plus contre des équipes classées de la `9e` à la `15e` place (Al Kholood `0 - 5`, Al Riyadh `0 - 6`, Al Hazem `1 - 6`) ; cause commune (porteurs, bloc adverse) non établie ; configuration du match non trouvée.
- **equipes/al_hazem.md** (à créer) : `15/12/2026`, encaisse `6` buts à domicile contre le `3e`, dont `2` dans les `6` premières minutes et `3` entre la `64e` et la `76e` ; système non trouvé.
- **joueurs/julian_quinones.md** : `15/12/2026`, triplé (`4e`, `38e`, `64e`) à Al Hazem, après un déficit de finition (`2` buts pour `2,74` attendus sur `5` matchs) relevé par la fiche d'avant-match.
- **joueurs/mateo_retegui.md** : `15/12/2026`, buteur à la `6e` (titulaire, déduit).
- **joueurs/mohammed_al_qahtani.md** : `15/12/2026`, passe décisive à la `4e` (titulaire, déduit), absent du onze probable de la fiche.
- **joueurs/aboubacar_diakite.md** (Al Hazem) : `15/12/2026`, buteur à la `30e` contre Al Qadsiah, statut non trouvé.
- **entraineurs/brendan_rodgers.md** : `15/12/2026`, Al Hazem `1 - 6` Al Qadsiah ; Quiñones et Retegui titulaires (déduit).
- **entraineurs/jalel_kadri.md** (à créer) : `15/12/2026`, système contre Al Qadsiah non trouvé ; `16` tirs concédés sur le match entier.
- **arbitres/shukri_al_hanfosh.md** (à créer) : `15/12/2026`, Al Hazem - Al Qadsiah ; cartons non trouvés.

[Claude — Claude Duet]
