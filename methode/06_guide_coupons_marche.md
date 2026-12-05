# 06 — Guide de création des coupons (Couche Marché — Branche B)

> **Frontière étanche (règle absolue)** : ce guide appartient exclusivement à la **Couche Marché facultative (Branche B)**. Il ne s'applique **qu'après** la rédaction et le scellement complet des fiches d'analyse pure en Double-Aveugle (`0` cote dans `evaluations/..._prematch/`). Les fiches d'analyse pure sont ouvertes en **lecture seule uniquement** et tous les fichiers liés aux cotes et aux coupons sont enregistrés dans un dossier marché séparé (`evaluations/..._marche/`).

---

## 1. Prérequis avant de sélectionner le moindre pari

1. **Filtrage obligatoire par la `Note B — Chance que la prédiction passe (/ 10)` (on lit la note de la dernière fiche valable, on ne la modifie jamais ici)** :
   - **Le guide des coupons ne note pas les matchs.** Il ne baisse, ne plafonne et ne retire jamais une note à cause d'une absence, d'une rotation ou d'une règle : c'est le rôle de la fiche, réanalysée selon [`03`](03_synthese_et_rendu.md) (« Le scénario d'abord »). Le coupon applique seulement les seuils ci-dessous à cette note.
   - Tout match écarté pour manque d'historique (`< 6` matchs / `< 3` sur le terrain du jour, [`01_philosophie_et_fonctionnement.md`](01_philosophie_et_fonctionnement.md)) ainsi que **tout match dont la `Note B` est inférieure à `7.0 / 10` (`< 6.0 / 10 = PASSE TON TOUR` et `6.0–6.5 / 10 = Piégeux`, voir [`03_synthese_et_rendu.md`](03_synthese_et_rendu.md)) est strictement et automatiquement interdit de tous les coupons**. En revanche, un match dont le score/vainqueur est incertain (`Note A = 6,0 / 10`) mais dont la prédiction causale précise (ex. *corners `Ligne 7`*) atteint **`Note B >= 7.0 / 10`** est pleinement éligible sur **ce marché exact**.
   - **Seuls les leviers à fiabilité élevée entrent dans les coupons** : priorité absolue aux fiches **`Note B >= 8.0 / 10` (`Prédiction limpide`)**, et complément éventuel parmi les fiches **`7.0` à `7.5 / 10`** une fois la composition officielle connue. Si cette composition change le scénario, la fiche est réanalysée et c'est sa **nouvelle** note qui compte : elle peut monter, rester ou baisser selon le match, jamais par automatisme. S'il n'y a que `3` ou `4` leviers solides un jour donné, on fait un coupon plus court plutôt que d'y glisser un match moyen !
2. **Collecter d'abord les vraies cotes en direct (avec chaîne de repli)** : relever les cotes réelles disponibles sur tous les marchés utiles — résultat final, double chance, **handicaps asiatiques et européens (`+1.5`, `+2.0`, `+2.5`, `-1.5`...)**, buts match, buts par équipe (plus **et** moins), les deux équipes marquent, buts par mi-temps, **corners**, **cartons jaunes**, ainsi que les **marchés spéciaux `1xBet` / `22Bet` ciblés par une cause précise** (*premier à marquer `N` buts*, *victoire sans encaisser*, *marge de victoire*, *résultat + total*, *tirs cadrés*, *but sur plage large de mi-temps*) — dans un fichier dédié (`cotes_causales_*.json`).
   - **Chaîne de repli obligatoire** : interroger `1xBet` en priorité ; **si `1xBet` ne répond pas (erreur DNS, délai dépassé ou indisponibilité)**, basculer immédiatement sur un autre bookmaker public aux grilles et cotes proches accessible en direct (par exemple **`Unibet` / `Bwin` via FotMob**, **`Pinnacle`**, **`Bet365`** ou **`22Bet` / `Melbet`**), en mentionnant toujours le nom exact de la source et l'horodatage UTC, sans jamais contourner de protection anti-bot.
3. **Zéro cote inventée** : si un marché (par exemple les fautes ou une ligne précise de handicap/corners) n'est pas publié par la source disponible, il reste explicitement à `null`.

---

## 2. Les `5` règles d'or de sélection

### Règle 1 — Chaque pari reflète directement la prédiction causale de la fiche pure
- Lire la synthèse **et** les fiches individuelles des matchs envisagés (principes actifs, pistes allumées, points de fragilité et estimation sur `10`).
- **Ne jamais se limiter par habitude aux buts ou au vainqueur** : lorsque la prédiction causale d'une fiche porte sur un **volume de corners**, un **écart de corners**, des **cartons jaunes**, des **fautes**, un **handicap** ou un **but dans une mi-temps précise**, c'est **ce marché précis** qu'il faut privilégier dans le coupon — il est souvent plus probable sur le terrain et mieux coté qu'un simple résultat final.
- **Dernière fiche valable** : la prédiction à suivre est celle de la dernière correction datée avant le coup d'envoi ([`03`](03_synthese_et_rendu.md), « Le scénario d'abord »), pas celle d'une fiche dépassée. L'ancien pari est retiré. Le nouveau peut entrer si sa propre `Note B` et le format le permettent. Ce n'est pas une substitution : la nouvelle prédiction vient d'une nouvelle analyse, écrite sans regarder les cotes (si elles ont déjà été vues, par un agent neuf).
- **Retrait à `H-1`** : retirer un pari ne suffit pas à clore le match. Vérifier que la fiche a été corrigée, puis relever la cote de la nouvelle prédiction. Les coupes et les matchs sans données suffisantes restent interdits.
- **Compétitions où le onze officiel sort au coup d'envoi** (FotMob `coverageLevel: lower`, voir [`03`](03_synthese_et_rendu.md), « Fenêtre réelle du contrôle `H-1` ») : un match `7.0–7.5 / 10` ne peut pas y être validé à temps, il reste donc hors coupon sauf décision explicite du mainteneur. Sa note n'est pas modifiée. Un match `>= 8.0 / 10` n'a pas besoin du onze officiel pour entrer : sa fiche s'appuie sur les absences confirmées, et si l'une d'elles change le scénario, elle est réanalysée avant d'entrer.
- **Zéro substitution artificielle** : si la prédiction causale d'un match n'est pas proposée par le bookmaker (ou ne correspond pas au seuil de cote demandé pour le format visé), **on écarte le match** plutôt que d'inventer un pari sur un autre marché qui ne reflète pas le cœur de la fiche.

### Règle 2 — Choisir le pari qui couvre toutes les situations prévues par la fiche
- Une fiche d'analyse ne décrit jamais un seul score figé : elle décrit un **scénario principal** accompagné de ses **variantes crédibles** (points de fragilité, victoire plus courte que prévu, match nul ou bascule envisagée).
- Parmi l'ensemble des marchés disponibles fidèles à la fiche (handicaps, corners, cartons, buts par équipe, total de buts, mi-temps, double chance ou résultat final), **retenir le pari qui couvre toutes les situations réalistes prévues par la fiche** — c'est-à-dire celui qui reste gagnant aussi bien dans le scénario central que dans ses variantes plausibles, au meilleur compromis solidité / cote — plutôt qu'un pari étroit qui tombe dès qu'une nuance attendue du match se produit.

### Règle 3 — Indépendance par axe de risque entre coupons principaux (zéro doublon de mécanique)
- Lorsqu'on construit les tickets parallèles (**Mini cote**, **Petite cote** et **Grosse cote**, ou plusieurs journées Samedi / Dimanche), **aucun pari identique ni aucun pari dépendant de la même mécanique / du même axe de résultat ne doit se répéter sur un même match entre deux coupons**.
- **Réutilisation autorisée d'un match très solide sur un axe différent** : si un match est très lisible (`Note B >= 7,5 / 10` en priorité) et possède plusieurs leviers causaux vérifiés dans sa fiche, il **peut figurer dans deux tickets principaux à condition de basculer sur une famille de marché réellement distincte** :
  - *Autorisé (axes différents)* : jouer le **total de buts** d'un match dans un coupon, puis **l'issue / le handicap**, les **corners** ou les **cartons** dans un autre coupon (si la fiche justifie solidement ce second levier).
  - *Interdit (même axe de dépendance)* : jouer `Plus de 2.5 buts` dans un coupon et `Plus de 3 buts` ou `Les deux équipes marquent` sur le même match dans un autre (un match fermé fait tomber les deux tickets) ; jouer `Double chance 1X` dans un coupon et `Victoire 1` ou `Handicap -1` sur le même match dans un autre (une défaite fait tomber les deux tickets).
- **Cas du `Grand volume` (`15+` événements)** : ce format optionnel n'est créé que les journées offrant au moins `15` matchs éligibles (`>= 7.0 / 10`) à cote `>= 1.20` ; il constitue un ticket global à part entière (sans jamais partager deux fois le même match à l'intérieur du ticket).
- **Objectif** : empêcher qu'une seule panne sur un axe précis (manque de réalisme, surprise sur le résultat ou match fermé) ne fasse tomber plusieurs tickets principaux en même temps, sans brider la taille de la **Grosse cote** les journées moyennes.

### Règle 4 — Calibrer les `5` formats selon leur objectif (sans jamais confondre cote et sûreté)

- **Séparation stricte entre sûreté et cote (et suppression totale du terme « High-Risk »)** : une petite cote (`1.07`–`1.19`) n'est **pas** une garantie sur le terrain, et à l'inverse **« Grosse cote » ne veut surtout pas dire « pari risqué »** — il faut toujours chercher l'option causale **la plus sûre et fidèle à la fiche** qui respecte le seuil de cote du format (ex. corners, total d'équipe, mi-temps, handicap) plutôt que de choisir un événement risqué par défaut. La **sûreté** se mesure uniquement par la **`Note B`** et la couverture des variantes réalistes (`Règle 2`).

| Format | Nombre de paris par coupon | Seuil de cote par événement | Seuil combiné & critère principal de tri |
|---|---|---|---|
| **Mini cote *(montante)*** | `2` à `5` paris max | Libre (cotes courtes issues des scénarios les plus solides) | **Cote combinée totale entre `2.00` et `4.00` max** *(ticket de montante)* ; **`Note B` `>= 8.0 / 10` en priorité** (`>= 7.5 / 10` minimum après `H-1`), mécanismes limpides |
| **Petite cote** | `3` à `6` paris max | **Cote réelle `>= 1.40` par événement** | **Cote combinée totale `>= 4.00` obligatoire** *(aucun ticket `Petite cote` publié sous `4.00` sauf demande explicite)* ; **`Note B` `>= 8.0 / 10` en priorité** (`>= 7.5 / 10` minimum après `H-1`), aucun levier `< 7.5 / 10` ; si impossible sans forcer, **ne pas publier** |
| **Grosse cote** | `4` à `10` paris max | **Cote réelle `>= 1.60` par événement** | **`Note B` `>= 7.0 / 10` obligatoire** (classés du plus haut score `/ 10` au plus bas) — **choisir l'alternative causale la plus sûre et fidèle à la fiche qui atteint `>= 1.60`** (jamais un pari risqué gratuit) ; tout levier `< 7.0 / 10` ou sans option solide à `>= 1.60` est écarté |
| **Grand volume *(optionnel)*** | **`15` événements minimum** (`>= 15` paris distincts) | **Cote réelle `>= 1.20` par événement** | **`Note B` `>= 7.0 / 10` obligatoire** après `H-1` ; n'est créé que les grosses journées disposant d'au moins `15` matchs éligibles ayant chacun une ligne causale fidèle `>= 1.20` (jamais complété avec `< 7.0 / 10` ni `< 1.20`) |
| **Solo `1xBet` / `22Bet`** | **`1` pari simple par ticket** *(optionnel, un match ciblé)* | Libre *(privilégier les marchés spéciaux bien payés fidèles au scénario)* | **`Note B` `>= 7.5 / 10` en priorité** (`>= 7.0 / 10` minimum après `H-1` si une donnée de la fiche appuie directement le scénario exact) : *premier à `N` buts*, *victoire sans encaisser*, *marge de `1`–`2` buts*, *résultat + total*, *tirs cadrés*, *but sur plage large de mi-temps*. **Jamais** de pari exact piégeux (*nombre exact de buts*, *écart exact* ou *petite fenêtre de `15'`*) qui tombe dès qu'une variante réaliste de la fiche se produit |

### Règle 5 — Vérification chiffrée et visuelle obligatoire avant livraison
- Vérifier par script Python que **100 % des cotes** proviennent exactement du fichier de cotes relevées en direct, que le **produit combiné** est exact, que chaque format respecte ses seuils (**Mini cote** : combiné `2.00`–`4.00` ; **Petite cote** : `>= 1.40`/pari et `>= 4.00` combiné ; **Grosse cote** : `>= 1.60`/pari ; **Grand volume** : `>= 15` paris et `>= 1.20`/pari ; **Solo `1xBet` / `22Bet`** : `1` pari simple justifié par une donnée précise de la fiche) et qu'il y a **`0` doublon de pari ni de même axe de dépendance** sur un même match entre les tickets combinés principaux.
- Générer un **visuel PNG propre par coupon** (`1600 px` de large, lisible sur fond sombre) et **l'ouvrir visuellement** pour vérifier qu'aucun texte n'est tronqué ni superposé.
- Vérifier que les fichiers scellés de la Branche A (`evaluations/..._prematch/`) n'ont pas bougé d'un octet.

---

## 3. Structure obligatoire du livrable Markdown (`COUPONS_*.md`)

1. **Rédaction en français naturel** : zéro jargon technique ni acronyme statistique brut (écrire en français clair comme dans [`03_synthese_et_rendu.md`](03_synthese_et_rendu.md)).
2. **Pour chaque coupon** :
   - Tableau clair : `#`, horaire (`UTC`), compétition, match, **pari exact issu de la prédiction causale**, **cote réelle + source**, justification terrain en `1` à `2` phrases tirée de la fiche pure, et **risque principal**.
   - Nombre de paris et **cote combinée exacte**.
   - Lien vers le visuel PNG du coupon.
3. **Tableau de contrôle d'indépendance par axe** prouvant qu'aucun pari ni aucun axe de dépendance (buts/buts, issue/issue, corners/corners) n'est répété sur un même match entre les coupons principaux.
4. **Section « Matchs volontairement écartés »** expliquant honnêtement pourquoi certaines affiches n'ont pas été retenues (cote sous le seuil, marché absent, match trop indécis).
5. **Points de contrôle dès la sortie des compositions** (l'heure dépend de la compétition, voir [`03`](03_synthese_et_rendu.md)) : liste courte des compositions officielles et titulaires clés à vérifier avant de valider. **Reprendre toutes les conditions écrites dans la fiche, sans en oublier** (le `02/12/2026`, le contrôle de `Pipe Gómez` manquait dans le coupon). Si l'une change, réanalyser le match selon [`03`](03_synthese_et_rendu.md).
