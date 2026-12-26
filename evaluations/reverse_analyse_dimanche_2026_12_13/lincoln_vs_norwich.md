# Reverse-analyse — Lincoln City `2 - 2` Norwich City

- **Compétition et coup d'envoi** : Championship (`21e` journée selon la fiche d'avant-match), dimanche `13/12/2026`, `14:00` UTC, Sincil Bank (`10 553` spectateurs selon Sky Sport Allemagne, qui affiche `15:00` heure allemande). Arbitre : Lewis Smith (statz.ai, une seule source ; la fiche ne l'avait pas trouvé).
- **Fiche d'avant-match** : Google Drive, dossier « 2026-12-13 », `06_lincoln_vs_norwich`, écrite le `13/12` vers `06:20` UTC et **reprise vers `13:45` UTC** avec les compositions officielles (WhoScored, une source). La reprise est datée avant le coup d'envoi : c'est la version de référence. L'index du jour (reprise de `13h30`) confirme : « Norwich marque », Note B `7,0` inchangée, pause / fin `0 - 1 / 1 - 2` remplacés par `0 - 0 / 1 - 1` (variante `0 - 1`). Les rangs, entraîneurs, onzes annoncés et chiffres d'avant-match cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : Sky Sport Allemagne (score, pause, buts et minutes, cartons, remplacements), sportytrader (passeurs, systèmes, titulaires de Lincoln, statistiques : possession, tirs, cadrés, corners, fautes, arrêts), statz.ai (score, tirs, cadrés, possession, corners, arbitre), Irish News du `13/12/2026` (récit des quatre buts et des principales occasions). Toutes datées du `13/12/2026`.
- **Données manquantes** : buts attendus (absents des trois pages statistiques lues) ; découpage des statistiques par mi-temps ; postes exacts des joueurs dans le match ; banc complet relu après coup (seuls les entrants sont connus). Les tirs diffèrent selon la source (`8 - 10` chez sportytrader, `11 - 13` chez statz.ai, Lincoln - Norwich) : les deux sont donnés. Le onze de Norwich est **déduit** (liste mal structurée chez sportytrader, recoupée avec la feuille d'avant-match de la fiche et les remplacements). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx lincoln_norwich_13_12.xlsx --out-md lincoln_norwich_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 0` (reprise de `13:45`) ; `0 - 1` dans la version du matin | `2 - 1` (Lincoln devant) | Raté |
| Score final | `1 - 1` (central), variante `0 - 1` ; `1 - 2` dans la version du matin | `2 - 2` | Raté |
| `MT / Fin` | `X / X` | `V1 / X` | Raté |
| `1re MT / 2e MT` séparées | `X / X` (`0 - 0` puis `1 - 1`) | `V1 / V2` (`2 - 1` puis `0 - 1`) | Raté |
| **Prédiction principale : Norwich marque** | Note B `7,0 / 10` | premier but à la `5e` (Kvistgaarden), deuxième à la `64e` (Musaba) | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (Sky Sport Allemagne pour les minutes, sportytrader pour les passeurs, Irish News pour les actions ; score recalculé à chaque but) :
  - `5'` Mathias Kvistgaarden pour Norwich (`0 - 1`), de la tête sur un **corner** de Jacob Wright ; selon Irish News, le ballon rebondit au sol et passe Wickens. Coup de pied arrêté.
  - `10'` Freddie Draper pour Lincoln (`1 - 1`) : long dégagement de Wickens, Adam Reach, resté devant après une attaque précédente, prolonge de la tête, Draper contrôle et frappe du bord de la surface. Jeu direct.
  - `37'` Reeco Hackett (écrit « Hackett-Fairchild » par sportytrader, « Hackett » par la fiche) pour Lincoln (`2 - 1`) : une **touche longue** de Tom Hamer met la panique dans la surface de Norwich, Hackett reprend le ballon qui traîne. Coup de pied arrêté (touche).
  - `64'` Anthony Musaba pour Norwich (`2 - 2`) : Hamer perd le ballon par hésitation au milieu, Kvistgaarden court vers la défense et sert Musaba, qui frappe dans le coin. Récupération au milieu ; côté de l'action non donné par la source.
  - Aucun penalty, aucun but contre son camp signalé (sportytrader).
- **Occasions et ballon (Lincoln à domicile - Norwich à l'extérieur, match entier)** : possession `37 % - 63 %` (sportytrader ; statz.ai donne `38 % - 62 %`), avantage Norwich ; tirs `8 - 10` (sportytrader) ou `11 - 13` (statz.ai), léger avantage Norwich ; tirs cadrés `3 - 5` (les deux sources), avantage Norwich ; arrêts des gardiens : Wickens `3`, Grimshaw `1` (sportytrader, colonne de l'équipe du gardien ; cohérent avec `5` cadrés et `2` buts de Norwich, `3` cadrés et `2` buts de Lincoln) ; corners `3 - 2` ; hors-jeu `6 - 0` ; centres tentés `19 - 12`. Buts attendus : absents des sources lues. Part de ces totaux par mi-temps : non isolable au dossier.
- **Discipline** : fautes `19 - 16` (Lincoln - Norwich) ; cartons jaunes `1 - 1` (Hackett `79e`, Stacey `84e`) ; `0` rouge.
- **Autres faits** : Brooks (Norwich) touche l'extérieur du poteau à la `60e` ; Ben Slimane, entrant à la `85e`, sort blessé à la `90+5e` (sportytrader).

## 2. Composition et lecture d'entraîneur

- **Lincoln (Alan Sheehan, `4-2-3-1` selon sportytrader)** : Wickens (gardien), Coubiș, Hamer, Bradley, Reach, Oyegoke, House (titulaires) ; Draper (titulaire sorti à la `61e`, buteur), Varfolomeev (titulaire sorti à la `68e`), Bayliss (titulaire sorti à la `68e`), Hackett (titulaire sorti à la `80e`, buteur, averti). Entrants : Street (entrant à la `61e` pour Draper), Konak (entrant à la `68e` pour Varfolomeev), Ogbene (entrant à la `68e` pour Bayliss), Ladefoged (entrant à la `80e` pour Hackett). Postes exacts non donnés par les sources lues ; Reach se trouvait à la pointe sur le deuxième but (Irish News).
- **Joueurs de Lincoln annoncés au pré-match** : onze officiel de la fiche **conforme** (mêmes onze noms). Elerewe, absent de la feuille selon la fiche : absent des deux listes (blessé selon Irish News). Jefferies, remplaçant selon la fiche : ni titulaire ni entrant ; banc non relu après coup. Wheatley, McGrandles, Darikwa (absents selon la fiche) : ni titulaires ni entrants ; banc non relu après coup. Varfolomeev, titulaire malgré ses points de suture : titulaire sorti à la `68e`.
- **Norwich (Ryan Garry, intérim, `4-2-3-1` selon sportytrader)**, titulaires **déduits** : Grimshaw (gardien), Chrisene, Córdoba, Darling, Stacey (averti à la `84e`), Field, McLean, Musaba (buteur) ; Brooks (titulaire sorti à la `65e`), Kvistgaarden (titulaire sorti à la `84e`, buteur et passeur), Wright (titulaire sorti à la `85e`, passeur sur corner). Entrants : Maghoma (entrant à la `65e` pour Brooks), Makama (entrant à la `84e` pour Kvistgaarden), Ben Slimane (entrant à la `85e` pour Wright, sorti blessé à la `90+5e`), Crnac (entrant à la `90+5e` pour Ben Slimane).
- **Joueurs de Norwich annoncés au pré-match** : onze officiel de la fiche conforme (Field à la place de Maghoma, confirmé par Irish News ; Córdoba à la place de McConville). McConville : absent des deux listes selon la fiche. Maghoma : entrant à la `65e` pour Brooks. Mattsson, Schwartau, Forsyth, Touré, Diallo, Ali Ahmed (absents selon la fiche) : ni titulaires ni entrants ; banc non relu après coup.
- **Lecture d'entraîneur** (`Piste 7`) : les deux onzes annoncés à `13:45` sont les bons. La lecture qui en était tirée (« deux onzes plus denses que prévu », donc « première période fermée ») ne s'est pas vérifiée : trois buts avant la `38e`, dont aucun ne passe par une construction au milieu (corner, long dégagement prolongé, touche longue). Sheehan sort ses deux milieux défensifs (Varfolomeev et Bayliss) ensemble à la `68e`, alors que Lincoln vient d'être rejoint à `2 - 2`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Norwich marque à la `5e` sur corner** : Wright tire, Kvistgaarden reprend de la tête. La prédiction est réglée dès la `5e`, sans dépendre d'un fait tardif.
2. **Lincoln répond deux fois par le jeu direct et les touches longues** : Draper à la `10e` (dégagement de Wickens prolongé par Reach), Hackett à la `37e` (touche longue de Hamer). Lincoln mène `2 - 1` de la `37e` à la `64e`, soit `27` minutes. Selon Irish News, les dégagements longs de Wickens vers Reach et les touches longues de Hamer étaient des armes voulues.
3. **Norwich a le ballon, Lincoln tient longtemps en seconde période** : Norwich termine avec `63 %` de possession sur le match entier ; selon Irish News, la défense de Lincoln a tenu une grande partie de la seconde période sous la pression. L'égalisation vient d'une perte de balle de Hamer au milieu (`64e`), pas d'une action construite. Part de la possession acquise pendant que Lincoln menait : non isolable au dossier.

### 3.2 Ce qui a tenu

- **Norwich marque** (`Ligne 5`, `Verrou 1`, Note B) : *création*, sur le match entier, Norwich tire `10` fois (sportytrader) ou `13` (statz.ai), dont `5` cadrés, avec `63 %` du ballon ; le premier but vient d'un corner, comme la fiche l'envisageait (« sur corners avec Darling »), mais le tireur est Wright et non Darling. *Conversion*, à part : Kvistgaarden, titulaire désigné comme finisseur au niveau de ses occasions, marque de la tête à la `5e` puis sert Musaba à la `64e` ; `2` buts sur `5` tirs cadrés. Le cœur de la lecture (Kvistgaarden titulaire et décisif) a tenu ; le porteur annoncé du corner (Darling) n'est pas celui du match.
- **Lincoln marque par Hackett ou Draper** (`Verrou 1`, partie Lincoln ; scénario) : les deux buteurs de Lincoln sont exactement les deux joueurs nommés par la fiche. *Création* : `3` tirs cadrés seulement, sur un long dégagement prolongé et une touche longue. *Conversion* : `2` buts sur ces `3` cadrés, Grimshaw ne faisant qu'`1` arrêt.
- **« Norwich concède presque toujours »** (dynamique `B`, porteurs présents) : Norwich encaisse `2` buts. Le comment n'était pas écrit par la fiche (la façon n'était connue que pour Wrexham) : ce qui a tenu, c'est le constat, pas un mécanisme annoncé.
- **Les onzes** (`Ligne 6`, section `0`) : les deux feuilles officielles lues à `13:45` sont conformes au match.

### 3.3 Pourquoi `2 - 1` à la pause au lieu de `0 - 0`, et `2 - 2` au lieu de `1 - 1`

- **La première période fermée reposait sur un milieu plus dense, alors que les buts sont venus d'ailleurs** (`Piste 29`, `Verrou 2`) : la fiche fondait le `0 - 0` à la pause sur un milieu défensif de plus de chaque côté (Field chez Norwich ; Varfolomeev et Bayliss ensemble chez Lincoln). Les trois buts de la première période passent par-dessus ce milieu : un corner (`5e`), un long dégagement du gardien prolongé de la tête (`10e`), une touche longue (`37e`). Un milieu plus dense ferme le jeu construit ; il ne ferme ni les coups de pied arrêtés ni le jeu direct. La fiche ne disait rien des armes arrêtées et directes de Lincoln sous Sheehan (le seul match de Sheehan, contre Stoke, avait une « façon inconnue »). Ce qui aurait permis de le voir avant le match n'était pas dans le dossier de la fiche : le récit de Lincoln - Stoke (`2 - 0`, buts de Hackett et Draper avant la pause) n'avait pas été lu.
- **La création de Lincoln jugée faible** (`Ligne 5`, partie Lincoln) : la fiche la jugeait « faible à domicile sous l'ancien plan, inconnue sous Sheehan », et en tirait la variante `0 - 1`. Lincoln marque deux fois sur `3` tirs cadrés. Le volume reste faible (création conforme), mais la conversion de Lincoln sur ses armes directes dépasse ce que la fiche envisageait. Le constat « Lincoln crée peu » n'était pas faux ; ce qui manquait, c'est le déclencheur hors jeu construit (touche longue de Hamer, dégagement vers Reach), nommé nulle part.
- **Le plafond de Norwich à `1` but** (`Verrou 1`) : la fiche faisait tomber le plafond de `2` parce que Maghoma était remplaçant et que Norwich jouait avec trois milieux axiaux. Norwich marque `2` fois, le second but sans Maghoma (entré à la `65e`, après le but) : une perte de balle de Hamer au milieu, exploitée par Kvistgaarden et Musaba. L'argument « sans meneur, pas de deuxième but » n'a pas tenu, parce que le second but n'est pas venu d'une construction mais d'une récupération haute ou au milieu (lieu exact non donné par la source).
- **Wickens « sous la qualité des tirs »** (`Ligne 5`) : il encaisse `2` buts sur `5` tirs cadrés et fait `3` arrêts. Le premier but est une tête qui rebondit avant de le passer ; buts attendus cadrés absents : la part du gardien est non mesurable au dossier.
- **Le couloir gauche Chrisene–Musaba** (`Ligne 5`, section `C`) : Musaba marque, mais sur une course de Kvistgaarden après une perte de balle au milieu ; côté non décrit. Chrisene a un tir contré par Bradley (Irish News). Le couloir comme source des buts n'est pas établi.
- **La version du matin** (`0 - 1` puis `1 - 2`) aurait également été ratée à la pause et au score final, avec la même issue juste sur « Norwich marque ».

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Norwich marque (Kvistgaarden titulaire et efficace) ; Lincoln marque par Hackett ou Draper.
- **Lisible avec un dossier plus complet** : les armes directes de Lincoln sous Sheehan (dégagements longs vers Reach, touches longues de Hamer), qui ont produit deux buts et que la fiche n'avait pas les moyens de voir (aucun récit du match contre Stoke).
- **Part de hasard** : la perte de balle de Hamer au milieu à la `64e` ; le rebond du premier but devant Wickens (part non tranchée sans buts attendus cadrés).

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « Norwich marque »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement arrive à la `5e`, sur un coup de pied arrêté désigné comme voie par la fiche, avec le finisseur désigné. Le retrait de `0,8` pour irrégularité (bancs récents, compos d'une source) ne s'est pas traduit en difficulté pour cet événement.
- **Note A** : la fiche n'en donnait pas ; elle écrivait « Lisibilité du rythme : Moyenne ». Avec `3` buts en première période contre un `0 - 0` annoncé, la lisibilité du rythme était faible : le déroulé reposait sur un milieu dense, alors que le match s'est joué sur les coups de pied arrêtés et le jeu direct.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Norwich | Norwich `1` (au moins un but, plafond `2` retiré) | `2` buts de Norwich | Juste sur « au moins un », faux sur le plafond |
| `Verrou 1`, Lincoln | Lincoln `1`, par Hackett ou Draper, non garanti (variante `0 - 1`) | `2` buts, par Draper et Hackett | Juste sur les buteurs, faux sur le nombre |
| `Verrou 2` (scénario) | `0 - 0` à la pause, Norwich marque après la pause par sa gauche ou sur corner, Lincoln répond | Norwich ouvre à la `5e` sur corner, Lincoln mène `2 - 1` à la pause, Norwich égalise à la `64e` | Faux |
| `Piste 29` | `0 - 0` à la pause à titre indicatif (onzes denses) | `2 - 1` à la pause, buts sur corner, jeu direct et touche longue | Faux (milieu dense sans effet sur les coups de pied arrêtés et le jeu direct) |
| `Piste 7` | Sheehan aligne un onze dense ; Garry change deux postes (Córdoba, Field) | onzes conformes ; Lincoln marque deux fois en première période par le jeu direct | Partiel (onzes justes ; lecture « dense donc fermé » fausse) |
| `Piste 5` | aucune fatigue nommée, pas de porteur | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 19` | retirée (un seul match de référence) | — | Rien à juger : non activée au pré-match |
| `Ligne 5`, création de Norwich | couloir gauche Chrisene–Musaba, corners avec Darling | but sur corner de Wright ; but de Musaba sur une course de Kvistgaarden, côté non décrit | Partiel (corner juste, tireur faux ; couloir non établi) |
| `Ligne 5`, conversion de Norwich | Kvistgaarden finisseur au niveau de ses occasions | buteur à la `5e`, passeur à la `64e` | Juste |
| `Ligne 5`, Wickens | sous la qualité des tirs cadrés | `2` buts sur `5` cadrés, `3` arrêts | Rien à juger : non mesurable au dossier (buts attendus cadrés absents) |
| `Ligne 5`, Lincoln | création faible, Hackett et Draper titulaires ; Grimshaw au niveau attendu | `3` tirs cadrés, `2` buts ; Grimshaw `1` arrêt | Partiel (volume faible juste ; armes directes non nommées ; part de Grimshaw non mesurable au dossier) |
| `Ligne 6` | onzes officiels (WhoScored, une source) | onzes conformes | Juste |
| `Ligne 2` | série de Norwich sans force ; but sur corner avec Darling passeur contre Wrexham | but sur corner, passeur Wright | Rien à juger : sans effet prévu au pré-match (série à poids nul ; le corner est jugé en `Ligne 5`) |
| `Ligne 1` | bilans domicile et extérieur à poids nul | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | un `14e` en intérim chez un `19e` au banc neuf | sans annonce de résultat | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison vérifiée (championnat seulement) | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 7` | corners non retenus comme prédiction | corners `3 - 2` (Lincoln - Norwich) | Rien à juger : sans effet prévu au pré-match |
| Dynamique « Norwich concède » | continue, porteurs présents, façon inconnue | `2` buts encaissés (dégagement long prolongé, touche longue) | Juste sur le constat ; mécanisme non annoncé |
| Boussole | Norwich attendu à `1,88`–`1,95` but, lue comme plafond haut | `2` buts de Norwich | Juste sur le nombre, écartée par la fiche comme cause |
| Autres pistes | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Piste 29`, affinage)** : un `0 - 0` à la pause appuyé sur des milieux plus denses doit dire aussi ce que chaque équipe fait sans passer par le milieu (coups de pied arrêtés, touches longues, dégagements longs du gardien vers un point d'appui). Si une équipe a une arme de ce type, la porte n'est remplie qu'avec réserve.
- **Proposition (`Piste 7`, nouvel entraîneur)** : quand le seul match d'un nouvel entraîneur a une « façon inconnue », chercher son récit avant de signer (au moins un compte rendu de presse) ; ici, deux buts de Hackett et Draper avant la pause contre Stoke précédaient deux buts des mêmes joueurs avant la pause contre Norwich (mécanisme du match contre Stoke non vérifié).
- **Confirmation (Cause n°3, création contre conversion)** : Lincoln crée peu (`3` tirs cadrés) et marque deux fois par des déclencheurs hors jeu construit ; une faible création n'interdit pas un but quand un déclencheur existe (`Verrou 1`, direction B).

## 7. À reporter dans `acteurs/`

- **equipes/lincoln_city.md** : `13/12/2026`, Lincoln `2 - 2` Norwich (pause `2 - 1`) ; `4-2-3-1` (sportytrader) sous Sheehan ; armes directes : longs dégagements de Wickens vers Reach (but de Draper, `10e`) et touches longues de Hamer (but de Hackett, `37e`), selon Irish News ; `37 %` du ballon, `3` tirs cadrés, `19` centres tentés, `6` hors-jeu sur le match entier.
- **equipes/norwich_city.md** : `13/12/2026`, deuxième match nul de suite après avoir mené (`2 - 2` à Blackburn le `08/12` selon la fiche) ; `63 %` du ballon, `5` tirs cadrés ; but sur corner de Wright (`5e`) ; encaisse sur un long dégagement prolongé et une touche longue.
- **joueurs/mathias_kvistgaarden.md** (Norwich, attaquant) : `13/12/2026`, buteur de la tête sur corner (`5e`), passeur pour Musaba (`64e`), sorti à la `84e`.
- **joueurs/anthony_musaba.md** (Norwich) : `13/12/2026`, buteur à la `64e` (frappe dans le coin) ; poste exact non donné par la source.
- **joueurs/jacob_wright.md** (Norwich, milieu) : `13/12/2026`, tireur du corner du premier but ; sorti à la `85e`.
- **joueurs/tom_hamer.md** (Lincoln) : `13/12/2026`, lanceur de touches longues (but de Hackett, `37e`), perd le ballon au milieu sur l'égalisation (`64e`) ; poste exact non donné.
- **joueurs/adam_reach.md** (Lincoln) : `13/12/2026`, point d'appui des dégagements de Wickens, prolonge de la tête pour Draper (`10e`).
- **joueurs/reeco_hackett.md** (Lincoln) : `13/12/2026`, buteur à la `37e` après une touche longue, averti à la `79e`, sorti à la `80e` ; deuxième match de suite buteur avant la pause sous Sheehan (selon la fiche pour Stoke).
- **joueurs/freddie_draper.md** (Lincoln) : `13/12/2026`, buteur à la `10e` du bord de la surface, sorti à la `61e`.
- **joueurs/** gardiens : Wickens (Lincoln) `3` arrêts, `2` buts encaissés ; Grimshaw (Norwich) `1` arrêt, `2` buts encaissés (sportytrader).
- **entraineurs/alan_sheehan.md** (à créer) : `13/12/2026`, deuxième match ; jeu direct et touches longues ; sort ses deux milieux défensifs (Varfolomeev, Bayliss) ensemble à la `68e`, à `2 - 2`.
- **entraineurs/ryan_garry.md** (à créer, intérim) : `13/12/2026`, Field titulaire à la place de Maghoma (entré à la `65e`) ; troisième match, trois nuls (selon la fiche pour les deux premiers).
- **arbitres/lewis_smith.md** (à créer) : `13/12/2026`, Lincoln - Norwich ; `2` jaunes, `0` rouge, `0` penalty ; `35` fautes au total (statz.ai pour le nom, sportytrader pour le reste).

[Claude — Claude Duet]
