# Reverse-analyse — Polokwane City `0 - 1` Golden Arrows

- **Compétition et coup d'envoi** : Betway Premiership (PSL, Afrique du Sud), `13e` journée selon starting11, mercredi `16/12/2026`, `16:00` UTC, Old Peter Mokaba Stadium (Polokwane). Arbitre : Masixole Bambiso (starting11).
- **Fiche d'avant-match** : `/mnt/project-files/analyses/2026-12-16/analyse_mercredi_16_12_2026.md`, section `4` (pré-analyse du `14/12`, J-2, compositions inconnues, `Verrou 3` non fait selon son en-tête). La mise à jour du `15/12` en bas du fichier ne touche que le coupon (branche B) : la prédiction d'analyse reste celle du `14/12`. Les séries et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : EWN (compte rendu publié le `17/12` : score, buteur, exclusion, tirs) ; starting11.com (page mise à jour le `18/12` : score, minute du but, onzes et systèmes, arbitre, minutes des changements) ; sportytrader.com (page datée du `16/12/2026` : score, buteur, cartons par équipe, remplacements). Les pages ESPN trouvées par recherche montrent d'**anciens** matchs entre les mêmes équipes (`17/09/2025`, `09/05/2026`) et ont été écartées.
- **Données manquantes** : tirs cadrés, possession, corners, fautes, buts attendus, statistiques par mi-temps, description de l'action du but et de l'exclusion, minutes des cartons jaunes (sauf une mention de Maphangule à la `18e`, couleur non précisée), entraîneurs. Les remplacements se contredisent entre starting11 et sportytrader (Polokwane : Mnguni à la `45e` ou à la `71e`, Mahlatsi entrant à la `46e` ou titulaire ; Golden Arrows : sens des paires) : les statuts ci-dessous sont **déduits** et marqués non tranchés là où les sources divergent. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx polokwane_golden_arrows_16_12.xlsx --out-md polokwane_golden_arrows_16_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` | `0 - 0` (déduit : seul but à la `93e`) | **Exact** |
| Score final | `1 - 1` (central), variante `1 - 0` « si une balle arrêtée tombe d'un côté » | `0 - 1` | Raté (variante d'un seul but, mais du côté opposé à celui écrit) |
| `MT / Fin` | `X / X` | `X / V2` | Raté |
| `1re MT / 2e MT` séparées | `X / X` (`0 - 0` puis `1 - 1`) | `X / V2` (`0 - 0` puis `0 - 1`) | Raté en seconde |
| **Prédiction principale : moins de `2,5` buts** | Note B `7,0 / 10` | `1` but | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **But** : `93'` (`90+3e`) Eroine Agnikoi pour Golden Arrows (`0 - 1`), entrant à la `60e` selon starting11 (paire déduite, voir §2). Aucune source lue ne décrit l'action ni n'indique un penalty : origine **non tranchée**.
- **Exclusion** : Ndamulelo Maphangule (Polokwane, milieu selon EWN) exclu à la `68e`, premier carton rouge de sa carrière en `90` matchs de championnat (EWN). Sportytrader mentionne aussi Maphangule à la `18e` sans préciser la couleur : rouge direct ou second jaune, **non tranché** ; l'action n'est pas décrite. Polokwane joue donc à dix pendant les `22` dernières minutes du temps réglementaire et le temps additionnel ; il encaisse à la `93e`, `25` minutes après l'exclusion.
- **Occasions (Polokwane à domicile - Golden Arrows à l'extérieur, match entier)** : tirs `17 - 14`, avantage Polokwane (EWN). Tirs cadrés, possession, corners, buts attendus : absents des sources lues. Part de ces tirs après l'exclusion : non isolable au dossier.
- **Discipline** (sportytrader) : jaunes `2 - 2`, rouges `1 - 0` (Polokwane - Golden Arrows) ; joueurs et minutes des jaunes non donnés.

## 2. Composition et lecture d'entraîneur

- **Polokwane City (`4-1-4-1` selon starting11 ; entraîneur non nommé par les sources)**, statuts déduits de starting11 : Makhavhu (gardien, titulaire), Manthosi, Ramaja, Nikani, Nkwe (titulaires), Kambala (titulaire), Philander (titulaire), Maphangule (titulaire, exclu à la `68e`), Malatsi (titulaire selon starting11 ; sportytrader le fait entrer à la `46e` sous le nom « L. Mahlatsi » : non tranché), Dlamini (titulaire), Molokwane (titulaire). Banele Mnguni : changement à la `45e` selon starting11, à la `71e` selon sportytrader, joueur remplacé non donné : **non tranché**.
- **Golden Arrows (`4-3-3` selon starting11 ; entraîneur non nommé)**, statuts déduits de starting11 : Mbanjwa (gardien, titulaire), Msomi, Jiyane, Mabaso (titulaires), Maluleke (titulaire sorti à la `60e`), Maxwele, Zwane (titulaires sortis à la `79e`), Dlamini (titulaire), « Nhlanhla » (titulaire sorti à la `60e` ; sportytrader nomme « N. Gasa » dans la paire de la `60e` : identité probable, non tranchée), Nguse (titulaire), Van Neel (titulaire sorti à la `79e`). Entrants : Agnikoi (entrant à la `60e`, buteur à la `93e`), N. Sibiya (entrant à la `60e`), K. Shezi, S. Sithole et S. Mazibuko (entrants à la `79e`). Sportytrader écrit les paires dans l'ordre inverse (« Gasa pour Agnikoi ») ; starting11 place Agnikoi sur le banc au départ : retenu comme entrant (déduit).
- **Joueurs annoncés au pré-match** : aucun, des deux côtés (« la prédiction ne repose sur aucun joueur unique », fiche) ; « aucune absence connue à J-2 ».
- **Lecture d'entraîneur** : absente de la fiche. Ce que la feuille montre : Golden Arrows fait cinq changements (`60e`, `79e`) et c'est un entrant qui marque ; Polokwane, à dix après la `68e`, ne change qu'une ou deux fois selon les sources.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **`0 - 0` à la pause**, conforme au score annoncé ; aucune statistique de première mi-temps dans les sources lues.
2. **Polokwane réduit à dix à la `68e`** (Maphangule), action non décrite.
3. **Golden Arrows marque à la `93e`** par Agnikoi, entré à la `60e`. Sur le match entier, Polokwane tire plus (`17` contre `14`) ; la répartition avant et après l'exclusion est non isolable au dossier.

### 3.2 Ce qui a tenu

- **Le plafond de buts** (`Lignes 1, 2`, prédiction principale) : la fiche fondait « moins de `2,5` buts » sur deux équipes qui convertissent très peu (`9` buts en `11` matchs pour Polokwane, `6` pour Golden Arrows selon elle), Polokwane avec `1` but sur ses `5` derniers matchs et Golden Arrows avec `1` but en `5` déplacements. *Création*, sur le match entier : `31` tirs au total (`17 - 14`), ce qui n'est pas un match pauvre en tentatives. *Conversion*, à part : `1` but sur `31` tirs, à la `93e`. Le plafond a tenu par la conversion, comme la fiche l'écrivait ; la qualité des tirs (cadrés, buts attendus) n'est pas mesurable au dossier, donc on ne peut pas dire si cette conversion faible vient de tirs de loin, de gardiens en forme ou de finisseurs maladroits.
- **Le `0 - 0` à la pause** : exact. La fiche ne l'appuyait pas sur un mécanisme de première mi-temps écrit (pas de donnée par mi-temps disponible) mais sur la faible conversion générale ; EWN note que les `7` buts de championnat de Golden Arrows cette saison sont **tous** venus en seconde période, un fait que la fiche n'avait pas et qui allait dans le même sens.
- **Un but au plus, d'un seul côté** : la variante `1 - 0` « si une balle arrêtée tombe d'un côté » décrivait un match d'un seul but ; c'est ce qui s'est produit, mais pour l'équipe visiteuse, et l'action du but n'est pas décrite (balle arrêtée ou non : non tranché).

### 3.3 Ce qui a manqué

- **« Peu de situations franches »** (scénario) : `31` tirs au total contredisent l'idée d'un match pauvre en tentatives ; sans tirs cadrés ni buts attendus, on ne sait pas si les situations étaient franches. Le plafond n'a tenu que par la conversion : à `31` tirs, la marge était plus mince que le scénario ne le laissait croire.
- **Le score central `1 - 1`** : faux, mais sans effet sur la prédiction. La fiche n'avait pas de mécanisme écrit pour un but de chaque côté ; le but de Golden Arrows vient d'un entrant dans le temps additionnel, contre un adversaire à dix, ce que rien dans la fiche ne pouvait annoncer.
- **Le risque nommé est arrivé sans ouvrir le match** : la fiche citait comme risque restant « un fait de jeu (penalty, carton rouge) » (section `7`) et « une erreur défensive précoce ». Le carton rouge arrive à la `68e` ; il ne fait passer le total qu'à `1` but, `25` minutes plus tard. Le risque était bien identifié ; il n'a pas suffi à faire sauter le plafond.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le plafond de buts par la conversion faible des deux attaques, le `0 - 0` à la pause.
- **Part de hasard** : l'exclusion de la `68e` et le but de la `93e`.
- **Non mesurable** : la qualité des `31` tirs, l'action du but, la cause de l'exclusion.

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « moins de `2,5` buts »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe avec une marge d'un but et demi, mais sur `31` tirs : la faible conversion annoncée a fait le travail, alors que la création, elle, n'était pas faible. Le frein nommé (carton rouge) s'est réalisé sans conséquence sur le total.
- **Note A `5,5 / 10`** : cohérente. Score à la pause exact, score final à un but près, d'un côté non annoncé.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Ligne 1` (domicile / extérieur) | Polokwane sans victoire à domicile ; Golden Arrows `1` but en `5` déplacements ; `1` seul match à plus de `2` buts sur `10` | `0 - 1`, `1` but | Juste |
| `Ligne 2` (forme) | deux attaques en panne (Polokwane `1` but en `5` matchs ; Golden Arrows `0,55` par match) | `1` but sur `31` tirs | Juste sur la conversion |
| `Ligne 4` (contre qui) | matchs fermés de Polokwane contre des profils variés ; Golden Arrows du même profil | match à `1` but | Juste |
| `Ligne 6` (effectif) | aucune absence connue, prédiction collective | aucun joueur annoncé ; exclusion de Maphangule à la `68e` | Rien à juger : sans effet prévu au pré-match |
| Création et conversion | conversion faible des deux côtés ; buts attendus absents | création réelle (`17 - 14` tirs), conversion `1` sur `31` | Partiel (conversion juste ; la création n'était pas faible) |
| Scénario (`Verrou 2`) | match prudent, peu de situations franches, un but possible sur balle arrêtée | `31` tirs ; un but dans le temps additionnel, action non décrite | Partiel (un but juste ; « peu de situations » faux sur le volume de tirs) |
| Robustesse composition et risque (section `7`) | tient dans les quatre cas ; risque restant : fait de jeu (penalty, carton rouge) | carton rouge à la `68e`, total resté à `1` but | Juste (risque réalisé, plafond tenu) |
| `Lignes 5 et 7`, boussole | `null` (données absentes) | — | Rien à juger : non activée au pré-match |
| `Verrou 1`, `Ligne 3`, pistes numérotées | absents de la fiche | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (plafond de buts appuyé sur la conversion)** : quand un plafond de buts repose sur une conversion faible et non sur une création faible, l'écrire en ces termes et le marquer comme plus fragile : un match à `30` tirs peut passer sous le plafond, mais il dépend alors de la maladresse des finisseurs ou de la forme des gardiens, deux causes à nommer.
- **Confirmation (Cause n°3, côté prudent)** : beaucoup de volume (`31` tirs), peu de buts (`1`) ; la conversion, lue à part, était le bon appui.
- **Proposition (répartition des buts par mi-temps)** : relever, quand une source la donne, la part des buts d'une équipe par mi-temps (ici, les `7` buts de Golden Arrows tous en seconde période selon EWN) avant d'écrire un score à la pause.

## 7. À reporter dans `acteurs/`

- **equipes/polokwane_city.md** (à créer) : `16/12/2026`, Polokwane `0 - 1` Golden Arrows (pause `0 - 0`, déduit) ; `4-1-4-1` (starting11) ; `17` tirs, `0` but ; à dix après la `68e` ; encore sans victoire à domicile.
- **equipes/golden_arrows.md** (à créer) : `16/12/2026`, victoire `0 - 1` à Polokwane, but d'un entrant à la `93e` ; `4-3-3` (starting11) ; `14` tirs ; selon EWN, tous ses buts de championnat de la saison sont venus en seconde période.
- **joueurs/eroine_agnikoi.md** (Golden Arrows, à créer) : `16/12/2026`, entrant à la `60e` (déduit), buteur à la `93e`.
- **joueurs/ndamulelo_maphangule.md** (Polokwane, milieu, à créer) : `16/12/2026`, exclu à la `68e`, premier carton rouge de sa carrière en `90` matchs de championnat (EWN) ; mention à la `18e` sans couleur (sportytrader) ; action non décrite.
- **joueurs/** gardiens : Makhavhu (Polokwane) et Mbanjwa (Golden Arrows) titulaires (starting11) ; arrêts non connus.
- **entraineurs/** : entraîneurs non nommés par les sources lues ; Golden Arrows change à la `60e` (deux joueurs) et à la `79e` (trois joueurs), l'entrant Agnikoi marque.
- **arbitres/masixole_bambiso.md** (à créer) : `16/12/2026`, Polokwane - Golden Arrows ; `4` jaunes (`2 - 2`), `1` rouge pour Polokwane à la `68e` (Maphangule).

[Claude — Claude Duet]
