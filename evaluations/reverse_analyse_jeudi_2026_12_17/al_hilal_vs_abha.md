# Reverse-analyse — Al Hilal `1 - 0` Abha

- **Compétition et coup d'envoi** : Saudi Pro League (`16e` journée), jeudi `17/12/2026`, `17:30` UTC selon la fiche d'avant-match, Kingdom Arena (Riyad). Arbitre : non nommé par les sources lues.
- **Fiche d'avant-match** : `analyses/2026-12-17/championnats/03_al_hilal_vs_abha.md` (derniers onzes connus, aucune reprise `H-1` datée avant le coup d'envoi). Les rangs, entraîneurs, chiffres de saison et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : statz.ai (score, buteur et minute, systèmes, possession, tirs, cadrés, corners, fautes, cartons), houseofsaud (score à la pause, action du but, entrée de Mandash, entraîneur d'Abha, homme du match, poteau de Martinelli), Arab News (édition du `18/12` : pause, tirs de la première mi-temps, penalty manqué, occasions nommées, entrée de Summerville), livescore (cause du penalty, tireur, action du but). FotMob est inaccessible depuis ce poste ; aucune page 365scores ni BeSoccer de ce match n'a été trouvée.
- **Données manquantes** : compositions réelles des deux équipes, bancs, la plupart des remplacements, buts attendus, grosses occasions, découpage par mi-temps des statistiques (sauf les tirs de première mi-temps donnés par Arab News), arrêts des gardiens au total, porteurs des cartons, arbitre. Écarts entre sources : minute du but `88e` (statz.ai, houseofsaud, livescore) ou `89e` (Arab News), retenue `88e` ; tirs d'Al Hilal `22` (statz.ai) ou `21` (houseofsaud) ; entrée de Mandash à la `69e` (houseofsaud), celle de Summerville « à l'heure de jeu » (Arab News). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx al_hilal_abha_17_12.xlsx --out-md al_hilal_abha_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Al Hilal devant) | `0 - 0` | Raté |
| Score final | `3 - 0` (central), variantes `2 - 0` et `3 - 1` | `1 - 0` | Raté (issue juste) |
| `MT / Fin` | `V1 / V1` | `X / V1` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V1` (`1 - 0` puis `2 - 0`) | `X / V1` (`0 - 0` puis `1 - 0`) | Raté |
| **Prédiction principale : Abha ne marque pas en 1re mi-temps** | Note B `7,5 / 10` | `0` but et `0` tir d'Abha avant la pause (Arab News) | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **But** : `88'` Sergej Milinković-Savić, de la tête au second poteau (`1 - 0`). Selon Arab News, Léon repousse d'abord une reprise à bout portant de Watkins, le ballon revient à Sultan Mandash, entrant, dont le centre est repris de la tête par Milinković-Savić ; houseofsaud et livescore créditent Mandash de la passe décisive.
- **Penalty manqué** : vers la `14e` (livescore ; « vers la `15e` » selon Arab News), sur une main de Mateo Borrell dans la surface, après une frappe de Martinelli. Watkins, préféré à Salem Al Dawsari, tire à côté du poteau droit (livescore). Score `0 - 0` au moment du penalty.
- **Occasions et ballon (Al Hilal à domicile - Abha à l'extérieur, match entier sauf mention)** : possession `66 % - 34 %` (statz.ai ; « environ `70 %` » en première mi-temps selon Arab News), avantage Al Hilal ; tirs `22 - 1`, cadrés `5 - 0` (statz.ai), avantage Al Hilal ; en première mi-temps, `11` tirs pour Al Hilal et `0` pour Abha (Arab News) ; corners `4 - 1`, avantage Al Hilal ; fautes `3 - 10`, Abha en commet le plus ; passes `613 - 321`. Buts attendus et grosses occasions : absents des sources lues. Occasions nommées : trois têtes de Watkins arrêtées ou à côté, une frappe haute de N'Koudou pour Abha au début de la seconde période, une frappe à côté de Théo Hernández à environ `9` minutes de la fin, un poteau de Martinelli dans le temps additionnel (Arab News, houseofsaud).
- **Discipline** : cartons jaunes `0 - 2` (statz.ai), porteurs non nommés ; `0` carton rouge mentionné.

## 2. Composition et lecture d'entraîneur

- **Feuille réelle** : non trouvée. Systèmes selon statz.ai : Al Hilal `4-4-2`, Abha `4-5-1`.
- **Al Hilal (Simone Inzaghi)**, statuts établis par les faits de jeu : Watkins et Salem Al Dawsari sont **titulaires (déduit : sur le terrain au penalty de la `14e`)** ; Martinelli **titulaire (déduit : auteur de la frappe qui amène le penalty à la `14e`)** ; Salem Al Dawsari sorti « à l'heure de jeu » pour Summerville (Arab News) ; Summerville **entrant vers la `60e` pour Salem Al Dawsari** ; Mandash **entrant à la `69e`** (houseofsaud), joueur remplacé non donné ; Milinković-Savić (buteur à la `88e`) et Théo Hernández (frappe vers la `81e`) étaient sur le terrain, statut titulaire ou entrant **non mesurable au dossier**.
- **Joueurs d'Al Hilal annoncés au pré-match** : Bounou, Koulibaly, Mahzari, Neves (« sûrs ») : statut **non mesurable au dossier** ; Théo Hernández, Milinković-Savić (« sûrs ») : sur le terrain, statut non mesurable ; Watkins (« sûr ») : titulaire (déduit), toujours sur le terrain à la `88e` ; Martinelli (« probable ») : titulaire (déduit), sur le terrain dans le temps additionnel ; Kanno ou Nasser Al Dawsari, Al Tambakti ou Akçiçek : non mesurable au dossier ; Summerville (« incertain, retour possible sur le banc ») : entrant vers la `60e`. Système `4-4-2`, l'une des deux options annoncées.
- **Abha (Noureddine Ben Zekri)** : premier match de Ben Zekri, nommé le `14/12` jusqu'à la fin de saison (houseofsaud). Statuts établis par les faits de jeu : Léon (gardien) et Borrell **titulaires (déduit : présents au penalty de la `14e`)** ; N'Koudou sur le terrain au début de la seconde période, statut non mesurable.
- **Joueurs d'Abha annoncés au pré-match** : Borrell, « douteux » (titulaire, déduit : il concède la main de la `14e`) ; Léon (« sûr » : titulaire, déduit) ; N'Koudou (« sûr ») : sur le terrain, statut non mesurable ; Al Fahad, Diallo, Rosier (« sûrs »), Al Dossary, Al Johani, Batshuayi, Fekir, Al Ghamdi (« probables » ou options) : **non mesurable au dossier**. Système `4-5-1`, conforme au plan défensif annoncé (« `4-1-4-1` ou `5-4-1` ; les deux mènent au même plan défensif »).
- **Lecture d'entraîneur** (`Piste 35`) : l'inconnue principale (qui dirige Abha) s'est résolue en faveur de Ben Zekri, et le plan annoncé (bloc bas à un seul attaquant, ne pas exploser avant la pause) s'est produit. Côté Al Hilal, le premier changement vers la `60e` est un peu plus tôt que le repère de la fiche (« vers la `65e` à domicile ») ; Watkins est resté sur le terrain au moins jusqu'à la `88e`, la gestion en vue du `21/12` n'ayant pas pu jouer faute d'écart au score.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Siège d'Al Hilal devant un `4-5-1` d'Abha** : `11` tirs pour Al Hilal et `0` pour Abha en première mi-temps (Arab News), environ `70 %` du ballon.
2. **Penalty manqué à la `14e`** : main de Borrell sur une frappe de Martinelli, Watkins tire à côté. Le scénario « un but tôt » de la fiche passe par là et ne se produit pas.
3. **`0 - 0` à la pause**, puis une seule occasion d'Abha (frappe haute de N'Koudou au début de la seconde période), et une série d'occasions d'Al Hilal (têtes de Watkins, frappe de Théo Hernández) que Léon, élu homme du match, et la maladresse tiennent en échec.
4. **But à la `88e`** sur la deuxième action d'une même attaque : arrêt de Léon devant Watkins, centre de Mandash entré à la `69e`, tête de Milinković-Savić au second poteau. Poteau de Martinelli dans le temps additionnel.

### 3.2 Ce qui a tenu

- **Abha muette avant la pause** (`Note B`, `Verrou 1` d'Abha, `Pistes 7 et 16`) : la fiche fondait l'événement sur un bloc bas à un seul attaquant qui ne tire presque pas avant la pause (`0,31` but attendu et `0,9` tir cadré par première période en `7` déplacements), plan reconduit quel que soit l'entraîneur. *Création* d'Abha en première mi-temps : `0` tir (Arab News) ; sur le match entier, `1` tir, `0` cadré. *Conversion* : sans objet, aucun tir à convertir avant la pause. Le mécanisme écrit (plan défensif d'un `18e` chez le leader, premier match d'un entraîneur de maintien) est celui qui s'est produit : `4-5-1`, Ben Zekri sur le banc, crédité de l'organisation défensive par Arab News.
- **Le levier coups de pied arrêtés d'Abha éteint** (cause (c) de la Note B) : `1` corner pour Abha sur le match entier.
- **La victoire d'Al Hilal et des buts retardés plutôt qu'empêchés** (`Lignes 1, 2, 4`, `Piste 16`) : la fiche citait comme références les deux `5-4-1` reçus par Al Hilal, Al Hazem (`1 - 0` marqué dans le dernier quart d'heure) et Al Fateh (`2 - 0`). Le match reproduit presque exactement le premier : `22` tirs, but à la `88e`.
- **Le but sur centre de la tête** (`Piste 31`) : la fiche annonçait un avantage aérien d'Al Hilal sur les centres face à Léon, qui en capte peu. Le but vient d'un centre repris de la tête ; trois têtes de Watkins avaient précédé.
- **Le plafond d'Abha** (`Verrou 1`, `0` ou `1`) : `0` but, `0` tir cadré.

### 3.3 Pourquoi `0 - 0` à la pause et `1 - 0` au lieu de `1 - 0` et `3 - 0`

- **Le penalty manqué de la `14e`** : le `1 - 0` à la pause de la fiche reposait sur un but tôt, « le plus probablement avant la `30e` ». L'occasion de ce but a existé (penalty à `0 - 0`), Watkins l'a manquée. La fiche avait relevé le penalty manqué de Neves à Al Kholood et un penalty réussi de Watkins ; le raté d'un tireur qui n'avait jamais manqué depuis son arrivée (livescore) est une part de hasard réelle. L'action qui a produit le penalty, en revanche, est décrite (frappe de Martinelli, main de Borrell, milieu signalé par la fiche comme le plus fautif d'Abha) : elle est lisible, sa transformation ne l'était pas.
- **La porte `ET` du `0 - 0` à la pause refusée à tort** (`Piste 29`) : la fiche s'appuyait sur la fréquence de saison (`1` pause vierge sur `7` pour chacun sur son terrain). Or ses propres matchs de référence du même profil disaient autre chose : contre les blocs bas d'Al Hazem, d'Al Fateh et d'Al Diriyah, Al Hilal n'avait marqué que `0` ou `1` but avant la pause chez lui (fiche, `Verrou 2`), et Al Hazem en `5-4-1` avait tenu jusqu'au dernier quart d'heure. Une porte refusée sur la fréquence de toutes les réceptions, alors que les réceptions contre un bloc à cinq donnaient un but au plus avant la pause, ne pouvait pas être refusée nettement.
- **Le deuxième et le troisième but reposaient sur Abha menée à la pause** (`Verrou 2`, `Pistes 13, 19/36`) : la fiche les plaçait entre la `46e` et la `60e`, quand Abha, menée, « change et s'ouvre ». La condition (Abha menée à la pause) ne s'est pas réalisée ; Abha est restée en bloc bas jusqu'à la `88e`, et le mécanisme des buts de seconde période n'a jamais été branché. Le score central `3 - 0` dépendait entièrement du but tôt.
- **La conversion d'Al Hilal** (`Pistes 12, 21b`, `Ligne 5`) : *création*, sur le match entier : `22` tirs, `5` cadrés, `66 %` du ballon ; buts attendus absents, ce qui empêche de juger la qualité des tirs. *Conversion*, à part : `1` but, un penalty manqué, trois têtes de Watkins sans but, un poteau. La fiche écrivait que Léon (`+1,65` sur `5` matchs) pouvait « freiner Al Hilal d'un but, pas le rendre muet » ; il l'a tenu muet `87` minutes et a été élu homme du match. C'est le deuxième match de suite où Al Hilal domine sans convertir (la fiche lisait déjà le `2 - 2` d'Al Kholood comme un penalty manqué plus un gardien inspiré) ; deux cas ne font pas une crise, mais le classement du `2 - 2` comme « nul trompeur » sans suite est à revoir si un troisième arrive.
- **Le volume de corners** (`Ligne 7`, `Piste 23`, observation) : la fiche attendait `5,95 - 2,59` et un siège par les deux couloirs ; il y a eu `4 - 1`. Avec `22` tirs, le siège a eu lieu, mais par une autre voie que les corners ; laquelle, les sources ne le disent pas (non tranché).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Abha sans tir avant la pause, le plan de Ben Zekri, la victoire d'Al Hilal, le profil « Al Hazem » (bloc à cinq, but tardif), le but sur centre de la tête.
- **Lisible mais mal pesé** : le `0 - 0` à la pause, que les références de même profil rendaient plausible.
- **Hasard** : le penalty manqué de la `14e`, la soirée de Léon.
- **Non tranché** : les onzes, le volume de buts attendus, la voie du siège (centres, axe) en l'absence de corners.

## 4. Ce que la note aurait dû dire

- **Note B `7,5 / 10` sur « Abha ne marque pas en 1re mi-temps »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe avec la plus grande marge possible (`0` tir d'Abha avant la pause), par le mécanisme écrit. Le seul frein retenu (`-0,2`, transition de N'Koudou dans le dos des latéraux) ne s'est produit qu'au début de la seconde période. L'apport affiché (`+0,9`) n'est pas contredit.
- **Note A `6,5 / 10`** : le score réel (`1 - 0`) sort des trois scores annoncés (`3 - 0`, `2 - 0`, `3 - 1`) et la pause vierge avait été refusée ; sans recalibrer sur un match, la lisibilité du score était surestimée faute d'avoir pesé les références contre un bloc à cinq.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Abha | plancher `0`, plafond `1` | `0` but, `0` tir cadré | Juste |
| `Verrou 1`, Al Hilal | plancher `2`, centre et plafond `3` | `1` but (`88e`), penalty manqué | Faux |
| `Verrou 2` (rythme) | `1 - 0` à la pause, `2 - 0` en seconde période | `0 - 0` puis `1 - 0` | Faux |
| `Lignes 1, 2, 4` | Al Hilal vainqueur ; les `5-4-1` freinent le nombre de buts, pas le résultat | victoire `1 - 0`, but à la `88e` | Juste sur l'issue ; ampleur fausse |
| `Ligne 5` | Léon peut freiner d'un but, pas rendre Al Hilal muet | Léon homme du match, Al Hilal muet `87` minutes | Partiel (pas muet ; frein sous-estimé) |
| `Ligne 6` | producteurs d'Al Hilal présents ; Borrell douteux ; Summerville incertain | Watkins, Martinelli, Milinković-Savić, Théo Hernández sur le terrain ; Neves, Mahzari non mesurables ; Borrell titulaire (déduit) ; Summerville entrant vers la `60e` | Juste sur les présences mesurables |
| `Ligne 7` | corners : observation, pas prédiction (`5,95 - 2,59` attendus) | `4 - 1` | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison vérifiée | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | défense recomposée d'Abha : but encaissé tôt, avant la `30e` | penalty concédé à la `14e` et manqué ; aucun but avant la `88e` | Trompeur (la défense a cédé un penalty, pas un but) |
| `Piste 5` | match du `21/12` pèse sur la gestion des `25` dernières minutes | aucun écart au score avant la `88e` ; Watkins sur le terrain à la `88e` | Rien à juger : condition jamais réalisée (aucun écart fait) |
| `Piste 7` | premier match de Ben Zekri : première mi-temps fermée côté Abha | Ben Zekri sur le banc ; `0` tir d'Abha avant la pause | Juste |
| `Pistes 11 et 12`, Al Hilal | volume non stérile ; le `2 - 2` relève du gardien et d'un penalty | `22` tirs, `1` but ; penalty manqué et gardien homme du match, deuxième fois de suite | Partiel (création juste ; conversion faible deux matchs de suite) |
| `Pistes 11 et 12`, Abha | volume sans conversion (à onze contre dix contre Al Riyadh) | `1` tir, `0` cadré | Rien à juger : sans effet prévu au pré-match |
| `Piste 13` | Abha ne marque qu'après la `61e` et encaisse entre la `46e` et la `60e`, si menée à la pause | `0 - 0` à la pause | Rien à juger : condition jamais réalisée (Abha non menée à la pause) |
| `Piste 16` | bloc bas à cinq, siège, buts retardés plutôt qu'empêchés | `4-5-1`, `22` tirs, but à la `88e` | Juste |
| `Piste 18` | Abha ne presse pas haut ; duels non mesurés | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 19/36` volet « Abha à `0 - 0` » | défend bas | `4-5-1`, `1` tir sur le match | Juste |
| `Pistes 19/36` volet « Abha menée » | `Piste 19` : menée à la pause, réagit tard sans renverser ; `Piste 36` : menée, change et se découvre | `0 - 0` à la pause ; menée à partir de la `88e` : aucun but, aucune ouverture décrite | `Piste 19` : Rien à juger : condition jamais réalisée (Abha non menée à la pause) ; `Piste 36` : Rien à juger : non mesurable au dossier (changements et placement d'Abha après la `88e` absents) |
| `Pistes 19/36` volet « Al Hilal mène » | `Piste 19` : menant à la pause, garde son pressing, ne relâche qu'à `3 - 0` ; `Piste 36` : menant chez lui, garde son pressing | `0 - 0` à la pause ; mène à partir de la `88e`, ne concède rien, poteau de Martinelli | `Piste 19` : Rien à juger : condition jamais réalisée (Al Hilal non devant à la pause) ; `Piste 36` : Juste (fenêtre de quelques minutes) |
| `Piste 20` | Summerville en zone rouge s'il entre ; Borrell idem | Summerville entrant vers la `60e`, Borrell titulaire (déduit) ; aucune blessure mentionnée | Rien à juger : sans effet prévu au pré-match |
| `Piste 21a` | arbitre inconnu, sans effet ; Borrell le milieu le plus fautif | main de Borrell, penalty à la `14e` | Rien à juger : sans effet prévu au pré-match |
| `Piste 21b`, Al Hilal | Watkins au niveau de ses occasions, Martinelli en surperformance | Watkins : penalty manqué, trois têtes sans but ; Martinelli : poteau ; but de Milinković-Savić | Faux pour ce match (buts attendus individuels absents) |
| `Piste 21b`, Abha | personne ne transforme des demi-occasions | `1` tir, `0` cadré | Juste |
| `Piste 22` | déséquilibre d'Al Hilal ouvre la seule transition d'Abha | occasion de N'Koudou au début de la seconde période, origine non décrite | Rien à juger : non mesurable au dossier (origine de l'occasion absente) |
| `Piste 23` | sans avance précoce, le volume de corners tient | pas d'avance précoce ; `4` corners pour Al Hilal | Faux (sur les corners ; `22` tirs) |
| `Piste 24` | `0 - 0` final écarté | `1 - 0` à la `88e` | Juste (de justesse) |
| `Piste 25` | Inzaghi sort ses buteurs tard ; Ben Zekri sans fait daté | Watkins sur le terrain à la `88e` ; premier changement vers la `60e` | Juste pour Inzaghi ; rien à dater pour Ben Zekri |
| `Piste 29` | porte `ET` du `0 - 0` à la pause refusée | `0 - 0` à la pause | Faux |
| `Piste 30` | Rosier isolé si Borrell manque | Borrell titulaire (déduit) | Rien à juger : condition jamais réalisée (Borrell présent) |
| `Piste 31` | avantage aérien d'Al Hilal sur centres face à Léon | but de la tête sur centre ; trois têtes de Watkins avant | Juste |
| `Piste 32` | gauche d'Al Hilal contre droite d'Abha | but sur centre de Mandash, ailier droit selon livescore ; côté du centre non décrit | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 33` | moins de buts d'Al Hilal avant la pause, plus de corners, encore moins de tirs d'Abha | `0` but avant la pause, `0` tir d'Abha ; `4` corners | Partiel (juste sur buts et tirs ; faux sur les corners) |
| `Piste 34` | corners `V1 / V1` par période | corners par mi-temps absents ; `4 - 1` au total | Rien à juger : non mesurable au dossier (corners par mi-temps absents) |
| `Piste 35`, onzes et entraîneurs | onzes probables ; Ben Zekri ou Pirija, plan défensif dans les deux cas | Ben Zekri, `4-5-1` ; onzes non trouvés sauf statuts déduits (§2) | Juste sur le plan d'Abha ; onzes non mesurables au dossier |
| Section `C`, transition dans le dos des latéraux | seule voie d'Abha, cassante pour la prédiction | une occasion de N'Koudou après la pause, aucune avant | Juste sur la première mi-temps ; origine non mesurable |
| Section `C`, coups de pied arrêtés d'Abha | levier éteint avant la pause | `1` corner pour Abha sur le match | Juste |
| `Pistes 2, 6, 8, 14` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 17, 26, 27, 28` | non activée ou non applicable | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Piste 29`, affinage)** : la porte `ET` du `0 - 0` à la pause se juge d'abord sur les réceptions contre le même profil d'adversaire (ici les blocs à cinq), pas seulement sur la fréquence de toutes les réceptions ; quand ces références donnent `0` ou `1` but avant la pause, la porte ne peut pas être refusée nettement.
- **Proposition (`Verrou 2`)** : quand les buts de seconde période d'un score central reposent sur l'adversaire mené qui s'ouvre, le score central doit être écrit avec sa condition (« si mené à la pause ») et une variante pour le cas `0 - 0` à la pause ; ici, la variante `1 - 0` (cas Al Hazem) manquait.
- **Confirmation (Cause n°3, création contre conversion)** : `22` tirs pour `1` but, deux matchs de suite ; la création ne prédit pas le nombre de buts face à un gardien en forme régulière.

## 7. À reporter dans `acteurs/`

- **equipes/al_hilal.md** : `17/12/2026`, Al Hilal `1 - 0` Abha (pause `0 - 0`) ; `4-4-2` ; `22` tirs, `5` cadrés, `66 %` du ballon, `4` corners ; penalty manqué à la `14e` (Watkins) ; but à la `88e` ; deuxième match de suite à forte domination et faible conversion (après le `2 - 2` d'Al Kholood selon la fiche d'avant-match) ; même schéma qu'Al Hazem (`5-4-1`, `1 - 0` tardif).
- **equipes/abha.md** : `17/12/2026`, premier match de Ben Zekri, `4-5-1`, `0` tir avant la pause, `1` tir sur le match, `0` cadré, `1` corner, `10` fautes ; but encaissé à la `88e` ; toujours aucun but en première mi-temps à l'extérieur cette saison (`0` en `7` déplacements selon la fiche d'avant-match, puis `0` ici).
- **joueurs/donovan_leon.md** : `17/12/2026`, homme du match ; arrêt à bout portant devant Watkins avant le but de la `88e`, au moins une tête de Watkins arrêtée ; penalty de la `14e` manqué par le tireur (Léon parti du mauvais côté).
- **joueurs/ollie_watkins.md** (à créer) : `17/12/2026`, titulaire (déduit), penalty manqué à la `14e` (premier raté depuis son arrivée selon livescore), trois têtes sans but, sur le terrain jusqu'à la `88e` au moins.
- **joueurs/sergej_milinkovic_savic.md** (à créer ; la fiche `vanja_milinkovic_savic.md` concerne un autre joueur) : `17/12/2026`, but de la tête au second poteau à la `88e` ; statut titulaire ou entrant non trouvé.
- **joueurs/sultan_mandash.md** (à créer) : `17/12/2026`, entrant à la `69e` (houseofsaud), ailier droit selon livescore, passe décisive à la `88e`.
- **joueurs/crysencio_summerville.md** (à créer) : `17/12/2026`, retour de blessure, entrant vers la `60e` pour Salem Al Dawsari (Arab News) ; aucune rechute mentionnée.
- **joueurs/mateo_borrell.md** (à créer) : `17/12/2026`, titulaire (déduit) malgré sa sortie sur blessure du `10/12` ; main dans la surface à la `14e`, penalty.
- **joueurs/georges_kevin_nkoudou.md** (à créer) : `17/12/2026`, seule occasion d'Abha, frappe au-dessus au début de la seconde période.
- **entraineurs/noureddine_ben_zekri.md** (à créer) : nommé le `14/12/2026` ; premier match le `17/12` (houseofsaud), `4-5-1` bas ; Abha concède `22` tirs mais ne prend qu'un but, à la `88e`, et ne tire qu'une fois.
- **entraineurs/simone_inzaghi.md** (à créer) : `17/12/2026`, `4-4-2`, premier changement vers la `60e` (Summerville), Mandash à la `69e`, buteurs laissés sur le terrain sans écart au score.
- **arbitres/** : arbitre non nommé par les sources lues ; `1` penalty sifflé (main), `2` jaunes pour Abha, `0` pour Al Hilal.

[Claude — Claude Duet]
