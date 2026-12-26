# Reverse-analyse (`#01`) — Wolverhampton Wanderers `2 - 2` Swansea City

- **Compétition et coup d'envoi** : Championship anglaise 2026/2027, `23e` journée, samedi `26/12/2026`, `15 h 00` UTC, Molineux. Arbitre annoncé par le pack du `25/12` : Lewis Smith (non confirmé par les sources lues après match).
- **Fiche d'avant-match** : [`01_wolves_vs_swansea.md`](../samedi_2026_12_26_prematch_v3/01_wolves_vs_swansea.md), écrite le `25/12` sur onzes probables, avec la mise à jour du pack Gemini du `25/12` à `13 h 45` UTC (section 7). Aucune reprise `H-1` datée : la section `## 6` (conditions) est restée à « inconnu ».
- **Sources du match** (lues le `26/12/2026` entre `17 h 30` et `18 h 00` UTC, date du `26/12/2026` vérifiée sur chaque page) : soccerstats.com, page « latest » de la Championship (score, buteurs et minutes) ; VAVEL (compositions, systèmes, buteurs, passeurs, cartons, remplacements, statistiques de fin de match) ; compte rendu officiel de Swansea City (déroulé de chaque but, occasions, onze de Swansea, banc).
- **Données manquantes** : buts attendus, découpage des statistiques par mi-temps, carte des tirs minutée, arbitre confirmé. Conflits entre sources : minutes de remplacement (VAVEL donne deux versions, celle du texte en direct est retenue) ; Swansea présenté en `4-2-3-1` par le tableau de VAVEL et avec un milieu à trois (`Eustáquio`, `Widell`, `Just`) par le site du club. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Pour compléter en local : `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx wolves_swansea_26_12.xlsx --out-md wolves_swansea_26_12.md`.
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` | `1 - 0` | **Exact** |
| Score final | `2 - 1` (central), variante `1 - 1` | `2 - 2` | Raté (un but de Swansea en trop) |
| Fourchettes | Wolves `1` à `4`, Swansea `0` à `2`, total `1` à `5` | Wolves `2`, Swansea `2`, total `4` | Dans la fourchette |
| Trois scores probables | `2 - 1`, `1 - 0`, `1 - 1` | `2 - 2` | Hors des trois |
| `MT / Fin` | `V1 / V1` | `V1 / X` | Raté |
| `1re MT / 2e MT` séparées | `V1 / X` (`1 - 0` puis `1 - 1`) | `V1 / V2` (`1 - 0` puis `1 - 2`) | Raté |
| **Prédiction principale : Wolves gagne le match** | Note B `6,3 / 10`, Note A `6,0 / 10` | nul `2 - 2` | **ÉCHEC** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (soccerstats.com, minutes ; déroulé du site de Swansea) :
  - `23'` Adam Armstrong pour Wolves (`1 - 0`) : perte de balle de Swansea au milieu, `Rodrigo Gomes` part dans le dos de la défense, sa frappe basse touche le poteau, `Armstrong` suit et pousse le ballon au fond. Jeu courant, en transition après une récupération.
  - `72'` Ross Stewart pour Swansea (`1 - 1`) : corner de `Ji-sung Eom`, déviation de la tête de `Stewart` au second poteau. Coup de pied arrêté (corner).
  - `78'` Mateus Mané pour Wolves (`2 - 1`) : `Mané` récupère le ballon juste devant sa surface, élimine deux joueurs, repique et frappe dans le petit filet opposé. Jeu courant, action individuelle partie de son camp. VAVEL crédite `Tommy Doyle` d'une passe ; le site de Swansea ne la décrit pas.
  - `90+1'` Joseph Opoku pour Swansea (`2 - 2`) : `Zan Vipotnik`, entré à la `80e`, lance `Opoku` seul face au but, qui conclut. Jeu courant, passe en profondeur.
- **Occasions (Wolves à domicile - Swansea à l'extérieur, match entier, VAVEL)** : possession `45 % - 55 %`, avantage Swansea ; tirs `13 - 12`, avantage Wolves ; tirs cadrés `4 - 4`, égalité ; grosses occasions `3 - 2`, avantage Wolves ; passes `376 - 477` (`77 %` contre `80 %` de réussite), avantage Swansea ; tacles `15 - 25`, avantage Swansea ; arrêts `2 - 2`, égalité (José Sá `2`, Vigouroux `2`). Buts attendus : absents des sources lues. Découpage par mi-temps : absent.
- **Corners et discipline (Wolves - Swansea)** : corners `4 - 4`, égalité ; fautes `14 - 15`, Swansea en commet une de plus ; hors-jeu `5 - 2`, Wolves plus souvent signalé ; cartons jaunes `2 - 3` (Wolves : Bueno `50e`, Armstrong `54e` ; Swansea : Eom `20e`, Stewart `35e`, Widell `51e`) ; `0` rouge.

## 2. Composition et lecture d'entraîneur

- **Wolves (`4-2-3-1`, VAVEL)** : José Sá (gardien, titulaire, tout le match) ; Trippier, Mosquera, Toti, Bueno (titulaires, tout le match ; Bueno averti) ; André (titulaire, tout le match) ; Doyle (titulaire sorti à la `85e`) ; Mané (titulaire, tout le match, buteur) ; Rodrigo Gomes (titulaire sorti à la `80e`, poteau sur le premier but) ; Fer López (titulaire sorti à la `71e`) ; Armstrong (titulaire sorti à la `85e`, buteur, averti). Entrants : Munetsi (entrant à la `71e` pour Fer López), Rafiki Saïd (entrant à la `80e` pour Rodrigo Gomes), Chirewa (entrant à la `85e` pour Armstrong), Boubacar Traoré (entrant à la `85e` pour Doyle, selon VAVEL ; le site de Swansea le range parmi les remplaçants restés sur le banc : statut **non tranché**).
- **Joueurs de Wolves annoncés au pré-match** (onze : Sá ; Trippier, Mosquera, Krejčí, Bueno ; Doyle, André ; Mané, Fer López, Rodrigo Gomes ; Armstrong) : `Fer López` et `Armstrong`, finisseurs dont la présence était la première condition de la section `## 6` : **titulaires tous les deux** ; `Krejčí`, annoncé en charnière : **absent des deux listes** des sources lues, remplacé par `Toti` (titulaire) ; double pivot `André` + `Doyle`, deuxième condition de la section `## 6` : **titulaires tous les deux** ; `Munetsi`, cité comme possible titulaire : **entrant à la `71e`** ; `Djiga`, `Jiménez`, `Konan`, `James` (absents annoncés) : absents des deux listes sauf `Konan`, que le site de Swansea range parmi les remplaçants de Wolves restés sur le banc (statut **non tranché**).
- **Swansea (Freyr Alexandersson)** : Vigouroux (gardien, titulaire, tout le match) ; Lissah, Cabango (capitaine), Welsh, Tymon (titulaires ; Tymon sorti à la `80e`) ; Eustáquio (titulaire sorti à la `67e`) ; Just (titulaire sorti à la `80e`) ; Widell (titulaire, tout le match, averti) ; Eom (titulaire, tout le match, averti, passeur sur le corner) ; Stewart (titulaire, tout le match, buteur, averti) ; Opoku (titulaire sorti à la `90e`, buteur). Entrants : Iorpenda (entrant à la `67e` pour Eustáquio), Key (entrant à la `80e` pour Just), Vipotnik (entrant à la `80e` pour Tymon, passeur décisif), Woodward (entrant à la `90e` pour Opoku). Banc sans entrer (site du club) : Fisher, Seelt, Monga, Griffith, Heywood.
- **Joueurs de Swansea annoncés au pré-match** (absents annoncés aussi : `Yeo`, `Parente` : absents des deux listes) (onze : Vigouroux ; Key, Cabango, Welsh, Tymon ; Eustáquio, Iorpenda ; Just, Widell, Eom ; Vipotnik) : `Key`, latéral droit annoncé : **entrant à la `80e`** pour Just ; `Iorpenda`, moitié du pivot de remplacement annoncé : **entrant à la `67e`** pour Eustáquio ; `Vipotnik`, pointe annoncée : **entrant à la `80e`** pour Tymon ; `Lissah`, `Opoku` et `Stewart`, absents du onze annoncé : **titulaires** (le site du club note qu'ils remplacent Key, Stamenic et Vipotnik par rapport au match contre Preston) ; `Franco`, `Stamenic`, `Fulton`, `Burgess`, `Idah` (absents annoncés, troisième condition de la section `## 6`) : absents des deux listes.
- **Lecture d'entraîneur (`Piste 35`)** : la fiche annonçait qu'Alexandersson « ne va pas se replier » et voudrait presser et garder le ballon : c'est ce qui s'est passé (possession `55 %`, `477` passes, `25` tacles, Swansea « a mieux commencé » selon son club). La quatrième condition de la section `## 6` (« Swansea en `4-2-3-1` de possession, pas en bloc bas ») est réalisée. Peixoto aligne le plan annoncé ; son premier changement tombe à la `71e` (Munetsi pour Fer López, un milieu pour un attaquant, à `1 - 0`), puis des changements poste pour poste après le `2 - 1` : Saïd pour Rodrigo Gomes à la `80e`, Chirewa pour Armstrong et Boubacar Traoré pour Doyle à la `85e` (entrée de Traoré non tranchée). Alexandersson change à la `67e` (Iorpenda), puis fait entrer Vipotnik à la `80e` en étant mené : c'est ce changement qui produit l'égalisation finale.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Swansea commence mieux** (site du club) ; il finit le match avec `55 %` de possession (match entier ; part de chaque période non isolable).
2. **Wolves ouvre le score en transition à la `23e`** : récupération au milieu, course de `Rodrigo Gomes` dans le dos de la défense, poteau, `Armstrong` au rebond. C'est l'action écrite par la fiche (« pertes de balle au centre », « ailiers dans le dos des latéraux »).
3. **`1 - 0` à la pause**, Vigouroux arrête un tir avant la mi-temps et Wolves touche aussi la barre dans le match (minute non donnée).
4. **Swansea égalise sur corner à la `72e`** (`Eom` - `Stewart`), une minute après la sortie de `Fer López` pour `Munetsi`.
5. **Wolves reprend l'avantage à la `78e`** par un exploit individuel de `Mané`.
6. **Swansea égalise à la `90+1e`** sur une passe en profondeur de `Vipotnik`, entré à la `80e`, pour `Opoku`.

### 3.2 Ce qui a tenu

- **La pause `1 - 0`** (Verrou 2, `Piste 1`, `Piste 22`, `Ligne 6`) : le mécanisme écrit pour l'ouverture du score s'est produit tel quel. *Création* : la fiche annonçait que le pivot de remplacement de Swansea perdrait des ballons au centre et que Wolves frapperait en transition ; le premier but naît exactement d'une perte de balle de Swansea au milieu, suivie d'une course de l'ailier dans le dos. *Conversion* : `Armstrong`, présent comme annoncé, convertit au rebond d'un poteau ; sans ce rebond, la même action restait sans but, la conversion tient donc en partie au hasard d'un rebond.
- **Wolves marque, dans la fourchette** (Verrou 1, conversion : « plancher `1`, `3` dans le scénario courant ») : `2` buts, par `Armstrong` et `Mané`, deux joueurs annoncés.
- **Swansea marque dehors** (`Ligne 1`, fourchette `0` à `2`) : la fiche écrivait que son attaque « trouve le chemin du but même dehors » ; elle marque deux fois, au plafond de la fourchette.
- **La lecture d'entraîneur de Swansea** (`Piste 35`) : pas de repli, possession et pressing, comme annoncé.

### 3.3 Pourquoi `2 - 2` au lieu de `2 - 1`

- **Le but sur corner à la `72e`** : la fiche citait elle-même cette voie, mais dans l'autre sens (Wolves a gagné à QPR sur corner) et notait que la mémoire `acteurs` comptait `5` buts encaissés sur `21` sur coups de pied arrêtés côté Wolves. Elle n'en a pas fait une voie de but pour Swansea, alors que Swansea avait un tireur (`Eom`) et un attaquant de surface titulaire (`Stewart`, absent du onze annoncé). Le double pivot qui « coupe les sorties de balle » ne protège pas des corners : la cause écrite pour la solidité de Wolves (son milieu) ne couvrait pas cette voie.
- **Le changement de la `71e`** : Wolves remplace `Fer López` par `Munetsi` à `1 - 0` ; Swansea égalise une minute plus tard. La fiche annonçait (`Piste 19`) que Wolves, quand il mène, « garde le ballon et laisse rarement le match s'ouvrir ». Sur le match entier, il a eu moins le ballon que Swansea (`45 %` ; part pendant qu'il menait non isolable aux sources lues), ce chiffre du match entier ne dit pas s'il a gardé le ballon pendant son avance ; ce qui est contredit, c'est « laisse rarement le match s'ouvrir » (deux égalisations). La série de victoires `1 - 0` citée pour appuyer ce volet (West Brom, Watford, Middlesbrough, QPR) supposait que Wolves garde le ballon, ce qu'il fait d'habitude chez lui (`55,5 %` de possession sur la saison selon la fiche) ; la possession dans chacune de ces victoires n'est pas vérifiée match par match. Ce soir l'adversaire lui prenait le ballon. C'est une habitude prolongée sans vérifier que sa condition (Wolves a le ballon) serait là (Cause n°19 de l'index : une habitude prise pour un mécanisme).
- **Le but de la `90+1e`** : `Vipotnik`, annoncé titulaire, entre à la `80e` et donne la passe décisive ; `Opoku`, absent du onze annoncé, débute et marque. Les trois finisseurs que la fiche nommait pour Swansea (`Eom`, `Vipotnik`, `Opoku`) ont tous pesé sur un but, comme elle l'écrivait. Le but vient après la sortie de `Doyle` (`85e`), l'un des deux milieux du double pivot ; l'entrée de son remplaçant (`Boubacar Traoré` selon VAVEL) n'est pas tranchée, et ce que ce changement a fait sur l'action n'est pas décrit : **non tranché**.
- **Ce que la Note B ne disait pas** : la fiche écrivait à l'irrégularité « Swansea marque presque toujours dehors, donc Wolves devra en marquer au moins deux dans une partie des scénarios ». Wolves en a marqué deux, mais Swansea aussi. L'issue s'est jouée sur la deuxième réalisation de Swansea, que la fiche plaçait au plafond de sa fourchette ; ce risque était écrit dans ses points de fragilité (Cause n°21, voir 3.4).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Swansea qui garde le ballon et presse (la fiche le disait) ; Swansea qui marque dehors ; le but de Wolves en transition.
- **Lisible mais non relié dans la fiche** (Cause n°21, « la fiche savait ») : la fiche écrivait dans ses points de fragilité « Swansea marque presque toujours dehors : une victoire courte de Wolves ne tient qu'à un but », et connaissait les `5` buts encaissés par Wolves sur coups de pied arrêtés ; ni l'un ni l'autre n'a changé la prédiction. La voie du corner pour Swansea (tireur `Eom`, cible `Stewart`) n'était pas écrite.
- **Lisible à l'`H-1`, non vérifié** : `Stewart`, `Opoku` et `Lissah` titulaires, `Vipotnik` et `Key` remplaçants, `Krejčí` absent. La section `## 6` n'a pas été remplie : la feuille réelle n'a pas été lue avant le coup d'envoi.
- **Part de hasard** : le rebond du poteau sur le premier but, l'exploit individuel de `Mané`, le moment du dernier but (`90+1e`).

## 4. Ce que la note aurait dû dire

- **Note B `6,3 / 10` sur « Wolves gagne »** : l'échec reste dans la part d'échec qu'admet une note de `6,3` (un seul match ne calibre pas une note, `05` §1.5). L'apport écrit (`−0,1`, « notre lecture n'ajoute rien ») était honnête : les causes se compensaient. La note aurait dû retirer un peu plus pour la voie des coups de pied arrêtés de Swansea, qui ne dépend pas du milieu absent.
- **Note A `6,0 / 10`** : en partie juste. La pause exacte et le vainqueur de la première période étaient lisibles ; le nombre de buts de Swansea, que la fiche disait moins lisible, a décidé du match.

## 5. Leçon

Quand la cause d'une victoire attendue est un milieu adverse affaibli, elle ne couvre que les buts qui passent par le milieu ; un corner ou une passe en profondeur après l'entrée d'un attaquant frais la contournent. Avant de signer, il faut écrire séparément les voies de but de l'adversaire qui ne dépendent pas de la cause choisie (coups de pied arrêtés, remplaçants), puis vérifier à l'`H-1` qui les porte (ici `Eom` au corner, `Stewart` titulaire, `Vipotnik` sur le banc).

## 6. Critères et pistes, un par un

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |
| Ligne 1 (domicile contre extérieur) | Juste | Wolves marque chez lui (`2`), Swansea marque dehors (`2`), les deux volets écrits se produisent. |
| Ligne 2 (forme récente) | Rien à juger | Sans effet prévu : constat de forme sans annonce sur le match. |
| Ligne 3 (cloisonnement) | Rien à juger | Uniquement des matchs de championnat, sans effet prévu. |
| Ligne 4 (pondération selon l'adversaire) | À affiner | La fiche avait raison de dire que Swansea ne serait pas un bloc compact ; mais la série de Wolves contre le haut de tableau ne disait rien de ce qu'il fait contre une équipe qui lui prend le ballon (`45 %`). |
| Ligne 5 (scores trompeurs) | Rien à juger | Non mesurable : buts attendus du match absents des sources lues. |
| Ligne 6 (feuille de match) | À affiner | Le milieu de Swansea sans ses trois titulaires a bien perdu le ballon du premier but ; mais le onze réel de Swansea (`Stewart`, `Opoku`, `Lissah` titulaires) n'était pas celui annoncé et n'a pas été relu à l'`H-1`. |
| Ligne 7 (corners) | Rien à juger | Pas de prédiction corners ; `4 - 4`. |
| Piste 1 (défense recomposée) | Juste | Annonce « Wolves récupère des ballons au centre et produit ses meilleures occasions en transition » : premier but exactement ainsi. |
| Piste 22 (onze déséquilibré) | Juste | Les relances de Swansea dans l'axe sont perdues sur le premier but. |
| Piste 19 (mentalité selon le score) | Trompeur | Volet « si Wolves mène, il garde le ballon » : Wolves mène à la `23e` et à la `78e`, mais Swansea a `55 %` du ballon sur le match entier (part pendant que Wolves menait non isolable) et égalise deux fois. Le volet « si Swansea mène » ne s'est pas réalisé : Rien à juger. |
| Piste 35 (lecture d'entraîneur) | Juste | Volet Swansea, le seul qui portait une annonce vérifiable : pas de repli, possession et pressing, comme annoncé ; le changement de la `80e` (Vipotnik) produit l'égalisation. Volet Wolves : plan annoncé aligné, sans annonce de minute de changement. |

- **Rien à juger** : `Piste 7` (sans effet prévu au pré-match) ; `Piste 5` (sans effet prévu au pré-match) ; `Piste 21b` (`null` tir par tir avant comme après le match).

[modèle non exposé — Claude Code (Claude Duet)]
