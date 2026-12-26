# Reverse-analyse — AS Monaco `6 - 0` Lincoln Red Imps

- **Compétition et coup d'envoi** : Ligue Conférence, phase de ligue (`6e` et dernière journée), jeudi `17/12/2026`, `20:00` UTC, Stade Louis-II (`3 254` spectateurs selon Sky Sport Allemagne et karlobag.eu). Arbitre : Oliver Reitala (Finlande), selon la fiche d'avant-match et la section d'avant-match de spacemoney.com.br.
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/05_monaco_vs_lincoln_red_imps_f.md` (compositions `null`, aucune reprise `H-1` trouvée dans la fiche ni dans l'index du `17/12`). Les rangs, entraîneurs, chiffres de saison et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : FoxSports, page « boxscore » (buts, passeurs, onzes, systèmes, remplacements, cartons, arrêts du gardien de Lincoln) ; Sky Sport Allemagne, onglet « Daten » (statistiques du match entier : possession, tirs, cadrés, grosses occasions manquées, corners, fautes, cartons, arrêts) ; spacemoney.com.br (statistiques arrêtées à la pause, dont buts attendus, et pause `5 - 0`) ; maxifoot.fr (description des actions des buts, entrée de Biereth pour Balogun) ; karlobag.eu (affluence, première titularisation de Belmokhtar, premières minutes de Gomes, retour de Biereth). La page de uefa.com ne rendait aucun contenu lisible.
- **Données manquantes** : buts attendus du match entier (seuls ceux de la pause sont lus) ; hors-jeu du match entier ; postes exacts des joueurs dans le match ; minute du carton de Mandi ; paires entrant-sortant des changements simultanés (`45e` pour Lincoln, `55e`-`56e` pour Monaco) ; côté de chaque action de but. Les minutes varient d'une source à l'autre : Abline `35e` (FoxSports, maxifoot, spacemoney) ou `36e` (karlobag) ; Teze `45+2e` (maxifoot, spacemoney, Sky) ou `45+1e` (FoxSports) ; Idumbo `86e` (FoxSports, Sky, karlobag) ou `87e` (maxifoot) : la minute majoritaire est retenue. Les statistiques de seconde période sont **déduites** par soustraction entre deux fournisseurs différents (Sky pour le match entier, spacemoney pour la pause) : à confirmer. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx monaco_lincoln_17_12.xlsx --out-md monaco_lincoln_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Monaco devant) | `5 - 0` | Raté (issue juste) |
| Score final | `3 - 0` (central), variantes `3 - 1` et `2 - 0` | `6 - 0` | Raté (issue juste) |
| `MT / Fin` | `V1 / V1` | `V1 / V1` | Juste |
| `1re MT / 2e MT` séparées | `V1 / V1` (`1 - 0` puis `2 - 0`) | `V1 / V1` (`5 - 0` puis `1 - 0`) | Juste (répartition inversée) |
| **Prédiction principale : Monaco marque au moins `2` buts** | Note B `7,5 / 10` | `2e` but à la `27e`, `6` buts au total | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (FoxSports pour les passeurs, maxifoot pour les actions ; score recalculé à chaque but) : `10'` Edan Diop (`1 - 0`, passe de Lamine Camara ; frappe croisée légèrement déviée) ; `27'` Folarin Balogun (`2 - 0`, servi en profondeur par Jordan Teze) ; `35'` Matthis Abline (`3 - 0`, passe d'Ilies Belmokhtar ; contrôle de la poitrine puis volée) ; `41'` Mathys Detourbet (`4 - 0`, passe d'Abline ; frappe enroulée du droit) ; `45+2'` Jordan Teze (`5 - 0`, après une combinaison avec Balogun ; tir croisé) ; `86'` Stanis Idumbo-Muzambo (`6 - 0`, passe de Benzahra selon FoxSports ; action individuelle puis frappe enroulée selon maxifoot). Aucun penalty selon maxifoot. Les six buts viennent du jeu courant d'après les descriptions lues ; le côté de chaque action n'est pas donné.
- **Occasions et ballon (Monaco à domicile - Lincoln à l'extérieur)** :
  - *À la pause* (spacemoney) : possession `71 % - 29 %` ; tirs `18 - 3` ; cadrés `9 - 0` ; buts attendus `2,4 - 0,11` ; corners `6 - 2` ; arrêts des gardiens `0 - 4` (Hrádecký `0`, Nauzet García `4`).
  - *Match entier* (Sky) : possession `65 % - 35 %` ; tirs `33 - 5` ; cadrés `15 - 1` ; grosses occasions manquées `6 - 0` ; corners `12 - 2` ; arrêts `1 - 9` (Hrádecký `1`, Nauzet García `9`, chiffre confirmé par FoxSports) ; passes réussies `585 - 267`.
  - *Seconde période, déduite par soustraction* : tirs `15 - 2`, cadrés `6 - 1`, corners `6 - 0`, arrêts de Nauzet García `5`. Buts attendus de seconde période : non mesurables au dossier.
- **Discipline** (FoxSports, Sky) : fautes `5 - 11` (Monaco - Lincoln) ; cartons jaunes `1 - 3` : Detourbet (`61e`) pour Monaco ; Joe (`53e`), Rutjens (`66e`) et Mandi (minute non donnée) pour Lincoln ; `0` carton rouge.

## 2. Composition et lecture d'entraîneur

- **Monaco (Filipe Luís, `4-4-2` selon FoxSports)** : Hrádecký (gardien, titulaire), Mawissa, Dier, Teze, Camara, Detourbet (titulaires, jusqu'au bout) ; Zakaria (titulaire sorti à la `55e`), Diop (titulaire sorti à la `55e`, buteur), Abline (titulaire sorti à la `55e`, buteur et passeur), Balogun (titulaire sorti à la `66e`, buteur et passeur), Belmokhtar (titulaire sorti à la `79e`, passeur ; première titularisation selon karlobag). Entrants : Coulibaly, Gomes (latéral droit de `18` ans, premières minutes professionnelles selon karlobag) et Idumbo-Muzambo (entrants à la `56e` ; paires avec Zakaria, Diop et Abline non tranchées), Biereth (entrant à la `67e` pour Balogun, paire confirmée par maxifoot ; retour après deux mois selon karlobag), Benzahra (entrant à la `80e` pour Belmokhtar, paire déduite des minutes). Postes exacts dans le match : non donnés par les sources.
- **Joueurs de Monaco annoncés au pré-match** (projection en `4-4-2`) : Hrádecký (titulaire, conforme au « sûr ») ; Teze, Dier, Mawissa, Camara, Zakaria, Diop, Balogun, Abline (titulaires, conformes) ; Sadibou Sané (ni titulaire ni entrant ; banc non lu) ; Minamino (ni titulaire ni entrant ; banc non lu) ; Detourbet, projeté sur le banc (titulaire : **écart**) ; Belmokhtar, non cité par la fiche (titulaire) ; Fati, « retour à confirmer » (ni titulaire ni entrant ; banc non lu) ; Biereth (entrant à la `67e`), Coulibaly (entrant à la `56e`), Idumbo (entrant à la `56e`), tous projetés sur le banc ; Vanderson, Brunner, Golovin, déclarés blessés (ni titulaires ni entrants ; banc non lu). Système : `4-4-2`, le schéma projeté par le pack.
- **Lincoln Red Imps (Juanma Pavon, `4-5-1` selon FoxSports)** : Nauzet García (gardien, titulaire ; « N. Garcia » sur la page, identité avec le gardien cité par la fiche déduite), Mula, Joe, T. Garcia, Cardozo, Rutjens (titulaires, jusqu'au bout) ; Gomez (titulaire sorti à la `45e`), Flalhi Idrissi (titulaire sorti à la `45e`), Mandi (titulaire sorti à la `67e`), Nano (titulaire sorti à la `73e`), Lopes (titulaire sorti à la `80e`). Entrants : Jolley et Romero Morillo (entrants à la `45e`, paires avec Gomez et Flalhi Idrissi non tranchées), Toledano (entrant à la `68e` pour Mandi), Britto (entrant à la `74e` pour Nano), Alvarez (entrant à la `81e` pour Lopes) ; ces trois dernières paires sont déduites des minutes.
- **Joueurs de Lincoln annoncés au pré-match** : Nano, Rutjens, Mandi, du noyau fixe (titulaires, conformes) ; Eersteling, du noyau fixe (ni titulaire ni entrant ; banc non lu : **écart**) ; Torrilla, du noyau fixe (ni titulaire ni entrant ; banc non lu : **écart**) ; Hankins, gardien du dernier onze (ni titulaire ni entrant ; banc non lu) ; Nauzet García, l'autre gardien possible (titulaire) ; Flalhi Idrissi, cité comme seul entrant buteur (titulaire sorti à la `45e`) ; Toledano (entrant à la `68e` pour Mandi) ; Mula, Cardozo (titulaires) ; Kike Gómez, buteur à Brann selon la fiche (identité avec « Gomez », titulaire sorti à la `45e`, **non tranchée**). Système : `4-5-1`, l'une des deux options annoncées (« bloc bas à cinq ou `4-5-1` »).
- **Lecture d'entraîneur** (section `0`, `Pistes 25 et 35`) : pour Filipe Luís, le gardien « sûr », un onze mêlant titulaires et rotations avec au moins deux finisseurs parmi Balogun, Abline, Diop et Minamino (trois au départ), et un triple changement vers l'heure (`55e`-`56e`, dans la fourchette moyenne annoncée autour de la `56e`) : conformes ; un entrant (Idumbo) marque, comme annoncé pour son banc. Pour Pavon, système conforme, noyau partiellement conforme (Eersteling et Torrilla hors du onze), gardien tranché en faveur de Nauzet García.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Monaco ouvre à la `10e`**, bien avant la fenêtre annoncée (dernier quart d'heure de la première période) : frappe croisée de Diop, légèrement déviée, sur une action lancée par Camara.
2. **Quatre buts de plus avant la pause** (`27e`, `35e`, `41e`, `45+2e`) : à la pause, Monaco a tiré `18` fois contre `3`, cadré `9` fois contre `0`, pour `2,4` buts attendus contre `0,11`. Lincoln n'a pas tenu la demi-heure : son bloc à cinq milieux (`4-5-1`) a laissé une passe en profondeur (Teze pour Balogun) et des combinaisons dans la surface (Abline, Teze), selon les descriptions de maxifoot.
3. **Seconde période gérée** : Filipe Luís remplace Zakaria, Diop et Abline vers la `55e`, puis Balogun à la `66e` et Belmokhtar à la `79e`. Monaco tire encore `15` fois (`6` cadrés, déduit) et obtient `6` corners (déduit) mais ne marque qu'une fois, par l'entrant Idumbo à la `86e` ; Nauzet García fait `5` arrêts après la pause (déduit). Lincoln, mené `5 - 0`, ne tire que `2` fois (déduit) et n'obtient aucun corner (déduit).

### 3.2 Ce qui a tenu

- **Le plancher de `2` buts de Monaco** (`Note B`, `Verrou 1`, `Lignes 1, 2, 4`) : la fiche le fondait sur une défense de Lincoln qui concédait `3,10` buts attendus et `5,0` grosses occasions par match de phase, contre des équipes du `9e` au `22e` rang, avec le même bloc bas. *Création* : `18` tirs et `2,4` buts attendus dès la pause, `33` tirs et `15` cadrés sur le match entier, `6` grosses occasions manquées en plus des buts ; le moteur annoncé (un adversaire qui laisse tirer) était bien présent. *Conversion*, à part : `5` buts sur `9` tirs cadrés avant la pause, puis `1` sur `6` après (déduit) ; les finisseurs nommés par la fiche (Balogun, Abline, Diop) marquent tous les trois, le deuxième but arrive à la `27e` et règle la prédiction sans dépendre d'un fait tardif.
- **Lincoln à `0`** (`Verrou 1`, partie Lincoln) : `5` tirs, `1` cadré, `0,11` but attendu à la pause, `2` corners ; la seule voie annoncée (balle arrêtée ou entrant de fin de match) ne s'est pas ouverte.
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : la porte `ET` était refusée côté Monaco (`0` pause à `0 - 0` en `7` matchs, but avant la pause dans `6` sur `7`) ; but dès la `10e`.
- **Le refus de prolonger « Lincoln concède après la pause »** (`Piste 13 b`) : la fiche avait écrit que les buts attendus concédés par Lincoln étaient égaux entre les périodes (`7,60` avant la pause, `7,89` après, sur `5` matchs de phase) et que la série tenait à la conversion adverse ; Lincoln encaisse `5` buts avant la pause et `1` après : ce refus était juste.
- **Le banc de Filipe Luís** (`Pistes 25 et 35`) : triple changement vers la `55e`, but d'un entrant (Idumbo) à la `86e`.
- **Les porteurs de finition** (`Piste 21b`) : Diop, annoncé en avance sur ses occasions, marque ; Balogun et Abline, notés neutres ou en retard, marquent aussi. Les buts attendus individuels du match ne sont pas lus : la part de surréussite individuelle est non mesurable au dossier.

### 3.3 Pourquoi `5 - 0` à la pause au lieu de `1 - 0`, et `6 - 0` au lieu de `3 - 0`

- **La première période a été lue à partir de la création de Monaco, pas de ce que Lincoln concède** : le `Verrou 2` écartait le `2 - 0` à la pause parce qu'« à domicile, Monaco ne crée que `0,65` but attendu avant la pause ». Ce chiffre avait été obtenu contre Górnik Zabrze, Freiburg (`4e`) et Nordsjælland (`13e`) : aucun de ces adversaires n'avait le profil de Lincoln (`34e`), qui concédait selon la même fiche `7,60` buts attendus avant la pause en `5` matchs de phase, soit environ `1,5` par première période (calcul : `7,60 ÷ 5`), et `4,94` buts attendus à Twente. Monaco crée `2,4` buts attendus avant la pause, presque quatre fois les `0,65` retenus. La cause qui produisait les `0,65` (des adversaires du `4e` au `13e` rang qui fermaient l'entame) n'était pas présente ; c'est l'adversaire qui fixait le volume de la première période.
- **Le scénario « Lincoln tient une demi-heure »** (`Piste 16`, synthèse) : il s'appuyait sur un bloc bas à cinq et sur le précédent de Hajduk ; Lincoln joue en `4-5-1` et encaisse à la `10e`. Hajduk n'avait cadré qu'`1` tir sur `15` selon la fiche : c'était un précédent de maladresse adverse, pas un mécanisme de fermeture du bloc de Lincoln, et la fiche l'avait elle-même rangé sous l'étiquette « Fausse solidité » (`Ligne 5`).
- **Le plafond à `3`** (`Verrou 1`) : il reposait sur deux raisons. « Monaco gère dès qu'il mène » s'est vérifié, mais seulement après la pause (`1` but en seconde période, triple changement vers la `55e`) : la gestion n'a rien freiné avant la pause, où le score était déjà de `5 - 0`. « Il n'a dépassé `3` buts qu'une fois en `7` matchs » est une série sans mécanisme : elle avait été obtenue contre des adversaires plus forts que Lincoln et ne disait rien de ce match.
- **La conversion de la première période** : `5` buts pour `2,4` buts attendus à la pause, soit `2,6` buts au-dessus de la qualité des tirs (calcul : `5 − 2,4`). La fiche jugeait possible qu'un « surrégime » ouvre `4` buts « sans cause propre au-delà du hasard de la finition » et ne l'écrivait pas en variante. Ici l'écart vient des deux côtés : une création bien au-dessus de l'annonce (cause lisible, l'adversaire) et une finition au-dessus de la création (part de hasard, non lisible). Même avec une finition égale à la création, la création de la seule première période (`2,4`) suffisait à dépasser le `1 - 0` annoncé à la pause.
- **« Monaco qui mène recule et concède des corners »** (`Ligne 7`, `Piste 36`) : faux dans ce match. Après la pause, Monaco obtient `6` corners et Lincoln `0`, Lincoln ne tire que `2` fois (déduit). La fiche tirait ce recul de matchs où l'adversaire pouvait pousser (Freiburg, `9` corners en seconde période ; CSKA Sofia, `12` corners sur le match) ; Lincoln, qui crée `0,36` but attendu par match selon la fiche, n'avait pas les moyens de faire reculer Monaco. Le mécanisme dépendait de l'adversaire, qui n'était pas du même profil.
- **« Lincoln mené concède en rafale après le repos »** (`Piste 19`, volet Lincoln mené) : Lincoln, mené `5 - 0` à la pause, n'encaisse qu'`1` but en seconde période. La rafale avait déjà eu lieu avant la pause ; après, Monaco change ses attaquants et le gardien de Lincoln fait `5` arrêts (déduit). Le volet supposait un Monaco qui continue de pousser avec ses entrants ; l'état du score (`5 - 0`) a coupé ce moteur.
- **Le gardien de Lincoln** (`Ligne 5`, cause `+0,3` de la Note B) : la cause visait Hankins (`-1,04` but évité sur `4` matchs) ; c'est Nauzet García qui joue (`+0,94` à Egnatia selon la fiche). Il encaisse `6` buts et fait `9` arrêts sur `15` tirs cadrés subis. La cause de la note n'avait pas d'objet dans ce match ; sa performance par rapport à la qualité des tirs cadrés est non mesurable au dossier (buts attendus cadrés absents).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le plancher de `2` buts, Lincoln à `0`, le refus du `0 - 0` à la pause, le banc de Filipe Luís, l'issue par période.
- **Lisible mais mal lu** : le volume de la première période, que la fiche avait sous les yeux dans ce que Lincoln concède avant la pause (environ `1,5` but attendu par première période de phase), mais qu'elle a fixé sur la création d'entame de Monaco contre des adversaires plus forts ; le recul de Monaco qui mène, déduit de matchs contre des adversaires capables de pousser.
- **Part de hasard** : la conversion de la première période (`5` buts pour `2,4` buts attendus).
- **Non tranché** : le côté des actions de but (gauche annoncée), les paires de changements simultanés.

## 4. Ce que la note aurait dû dire

- **Note B `7,5 / 10` sur « Monaco marque au moins `2` buts »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement passe à la `27e`, par le mécanisme annoncé (création contre une défense qui laisse tirer, finisseurs présents). Une des quatre causes positives (`+0,3`, gardien Hankins) n'avait pas d'objet, Hankins n'ayant pas joué ; la cause négative du onze (`−0,3`, rotation) s'est réalisée (Belmokhtar et Detourbet titulaires) sans peser sur l'événement.
- **Note A `6,5 / 10` (lisibilité du score et de l'issue)** : juste sur l'issue, trop haute sur le score : `6 - 0` est hors du central et des deux variantes, et l'erreur porte sur la première période (`5 - 0` contre `1 - 0`), dont le volume était lisible du côté de Lincoln.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Monaco | plancher `2`, central `3`, plafond `3` | `6` buts | Juste sur le plancher, faux sur le plafond |
| `Verrou 1`, Lincoln | `0`, plafond `1` par balle arrêtée ou entrant | `0` but, `1` tir cadré | Juste |
| `Verrou 2` (pause) | `1 - 0` ; `2 - 0` écarté (Monaco à `0,65` but attendu avant la pause chez lui) | `5 - 0`, `2,4` buts attendus avant la pause | Faux |
| `Lignes 1, 2, 4` | signal fort pour le receveur, écart écrasant | `6 - 0`, `33` tirs contre `5` | Juste |
| `Ligne 3` | cloison des compétitions, match de Legia retiré | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 5` | surrégime de Monaco adossé à un vrai volume ; Hankins en déficit | volume réel (`33` tirs) ; Nauzet García titulaire, Hankins ni titulaire ni entrant (banc non lu) | Juste sur le volume ; volet gardien : condition jamais réalisée (Hankins n'a pas joué) |
| `Ligne 6` | absences offensives absorbées par la profondeur ; Lincoln au complet | Vanderson, Brunner, Golovin ni titulaires ni entrants ; `6` buts ; Eersteling et Torrilla hors du onze (banc non lu) | Juste côté Monaco ; côté Lincoln non mesurable au dossier (banc non lu) |
| `Ligne 7` | avantage de corners surtout en `1re` période ; Monaco qui mène en obtient peu après la pause | corners `6 - 2` à la pause, `6 - 0` après (déduit) | Faux sur la seconde période |
| `Piste 1` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 2` | aucun historique direct | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 5` | si la défense de Brighton est reconduite, baisse de rigueur possible après l'heure, au plus un but sur balle arrêtée | `0` but encaissé ; défense de Brighton non listée par la fiche | Rien à juger : non mesurable au dossier (onze défensif de Brighton absent de la fiche) |
| `Piste 6` | sans effet prévu tant que le onze n'est pas connu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 7` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 8` | conditions neutres, Reitala sous la moyenne des cartons | `4` jaunes, `0` rouge | Rien à juger : sans effet prévu au pré-match |
| `Pistes 11 et 12` | Monaco n'a pas besoin de surréussite pour marquer deux fois | `2,4` buts attendus à la pause, `5` buts | Juste (la création seule couvrait le plancher) |
| `Piste 13 a` | Monaco marque avant la pause, surtout entre la `31e` et la pause | but à la `10e` ; `3` buts entre la `31e` et la pause (`35e`, `41e`, `45+2e`) | Juste |
| `Piste 13 b` | série « Lincoln concède après la pause » non prolongée | `5` buts avant la pause, `1` après | Juste |
| `Piste 14` | presse sans signe de bascule | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 16` | Lincoln à cinq derrière, lenteur possible avant la `30e` | `4-5-1`, but à la `10e`, `2` buts avant la `30e` | Faux |
| `Pistes 17 et 18` | non activées | — | Rien à juger : non activée au pré-match |
| `Piste 19` volet « Lincoln mené » | Lincoln mené à la pause encaisse plusieurs buts après le repos | mené `5 - 0` à la pause, `1` but encaissé après | Faux (moteur coupé par l'état du score et les changements de Monaco) |
| `Piste 19` volet « Monaco mené » | condition peu probable | — | Rien à juger : condition jamais réalisée (Monaco jamais mené) |
| `Piste 20` | pas de prédiction de blessure | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 21a` | sans effet prévu | `4` jaunes, `0` rouge | Rien à juger : sans effet prévu au pré-match |
| `Piste 21b` | Diop en avance ; un but de Lincoln viendrait d'un entrant ou d'une balle arrêtée | Diop, Balogun, Abline buteurs ; Lincoln `0` | Juste ; buts attendus individuels absents |
| `Piste 22` | sans effet prévu sur le score | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 23` | freins aux corners écrits en `Ligne 7` | — | Rien à juger : annonce déjà jugée (`Ligne 7`) |
| `Piste 24` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 25` | Filipe Luís lance son banc tôt et ce banc marque ; Pavon change de système, pas d'hommes | triple changement vers la `55e`, Idumbo entrant buteur ; Lincoln en `4-5-1`, Eersteling et Torrilla hors du onze | Juste côté Monaco ; partiel côté Lincoln |
| `Piste 29` | `0 - 0` refusé ; régime « pilonnage d'usure » entre la `31e` et la pause | but à la `10e`, `5 - 0` à la pause | Juste sur le refus ; le régime d'usure n'explique pas les buts de la `10e` et de la `27e` |
| `Piste 30` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 31` | seule voie de but de Lincoln : balle arrêtée | `0` but, `2` corners pour Lincoln | Juste (voie non ouverte) |
| `Piste 32` | occasions de Monaco plutôt par sa gauche, contre le couloir d'Eersteling | côté des actions non décrit ; Eersteling hors du onze | Rien à juger : non mesurable au dossier (côté des actions absent) |
| `Piste 33` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 34` (observation) | corners `V1 / V1` en `MT / Fin` | `6 - 2` à la pause, `12 - 2` au final | Juste |
| `Piste 35` | section `0` : Hrádecký sûr, deux finisseurs au moins, changements vers l'heure ; Lincoln bloc bas, gardien inconnu | conformes ; Nauzet García titulaire | Juste |
| `Piste 36` volet « Monaco mène » | continue de marquer après le repos en reculant son bloc | `1` but après le repos, sans recul (corners `6 - 0`, déduit) | Partiel (but après le repos juste, recul faux) |
| `Piste 36` volet « Lincoln mené » | ne change pas de visage | `2` tirs, `0` corner après la pause (déduit) | Juste |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Verrou 2`, volume d'une période)** : le volume attendu d'une mi-temps se fixe sur la confrontation, pas sur la seule création du favori : si la création d'entame du favori a été mesurée contre des adversaires plus forts que celui du jour, et que l'adversaire concède nettement plus en première période (ici environ `1,5` but attendu par première période contre `0,65` créé), c'est le chiffre de l'adversaire qui borne le score à la pause.
- **Proposition (`Piste 36`, recul du favori qui mène)** : un « recul quand il mène » ne se prolonge que si l'adversaire du jour a les moyens de pousser (création, corners) ; contre une équipe qui crée très peu, le favori qui mène garde le ballon et les corners.
- **Confirmation (Cause n°3, création contre conversion)** : la conversion de la première période (`5` buts pour `2,4` buts attendus) dépasse la création ; elle ne change pas la prédiction (le plancher tenait sur la création seule) mais explique l'ampleur.

## 7. À reporter dans `acteurs/`

- **equipes/as_monaco.md** : `17/12/2026`, Monaco `6 - 0` Lincoln (pause `5 - 0`) ; `4-4-2` ; à la pause `18` tirs, `9` cadrés, `2,4` buts attendus ; match entier `33` tirs, `15` cadrés, `65 %` du ballon, `12` corners (Sky) ; après la pause, `1` but, `6` corners, `0` corner concédé (déduit) : face à un adversaire qui ne crée rien, Monaco qui mène n'a pas reculé ; termine `1er` de la phase avec `16` points (karlobag).
- **equipes/lincoln_red_imps.md** (à créer) : `17/12/2026`, `4-5-1` à Monaco, `5` buts encaissés avant la pause, `1` après ; `5` tirs, `1` cadré, `0,11` but attendu à la pause ; `11` fautes, `3` jaunes.
- **joueurs/edan_diop.md** : `17/12/2026`, titulaire (sorti à la `55e`), buteur à la `10e` (frappe croisée déviée, passe de Camara).
- **joueurs/folarin_balogun.md** (à créer) : `17/12/2026`, titulaire (sorti à la `66e`), buteur à la `27e` sur une passe en profondeur de Teze, passeur du `5e` but.
- **joueurs/matthis_abline.md** (à créer) : `17/12/2026`, titulaire (sorti à la `55e`), buteur à la `35e` (volée), passeur du `4e` but.
- **joueurs/jordan_teze.md** (à créer) : `17/12/2026`, titulaire jusqu'au bout, passeur du `2e` but, buteur à la `45+2e` ; poste exact non donné par la source.
- **joueurs/mathys_detourbet.md** (à créer) : `17/12/2026`, titulaire (projeté sur le banc par la fiche), buteur à la `41e`, averti à la `61e`.
- **joueurs/ilies_belmokhtar.md** (à créer) : `17/12/2026`, première titularisation (karlobag), passeur du `3e` but, sorti à la `79e`.
- **joueurs/stanis_idumbo_muzambo.md** (à créer) : `17/12/2026`, entrant à la `56e`, buteur à la `86e` sur action individuelle.
- **joueurs/nauzet_garcia.md** (Lincoln, gardien, à créer) : `17/12/2026`, titulaire à Monaco (Hankins ni titulaire ni entrant ; banc non lu), `9` arrêts, `6` buts encaissés.
- **entraineurs/filipe_luis.md** (à créer) : `17/12/2026`, `4-4-2` contre Lincoln, triple changement vers la `55e`-`56e`, un entrant buteur ; premières minutes de Gomes (`18` ans).
- **entraineurs/juanma_pavon.md** (à créer) : `17/12/2026`, `4-5-1` à Monaco ; double changement à la pause (Jolley, Romero Morillo) ; Eersteling et Torrilla hors du onze.
- **arbitres/oliver_reitala.md** (à créer) : `17/12/2026`, Monaco - Lincoln ; `4` jaunes, `0` rouge, `0` penalty, `16` fautes sifflées au total (Sky : `5 + 11`).

[Claude — Claude Duet]
