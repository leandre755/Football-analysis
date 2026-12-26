# 12 — KV Mechelen vs Union Saint-Gilloise (Pro League belge, 14e journée)

> **Branche A — analyse pure, zéro cote.** Méthode : dépôt local `Football-analysis`, commit `1e46271` du `13/12/2026 16:37` UTC. Leçons des reverses du `12/12` appliquées (lecture d'ensemble d'abord, absences datées, création et conversion séparées, séries sans moteur sans poids, pas de « les joueurs qui ont gagné sont là, donc on gagne »). **Fiche écrite après coup, sans regarder le score ni le déroulé du match.** La prédiction a été **figée et envoyée avant le coup d'envoi** : **Union gagne**, note `6,0`, mi-temps `0 - 1`, fin `1 - 2`, variante `0 - 1` si Union fait tourner après Lyon. Cette fiche documente le raisonnement selon la méthode sans changer cette prédiction ; ce que la lecture rigoureuse aurait changé est écrit dans la section « Écart avec la lecture rapide ». **Statut des compositions** : **non officielles**. Onzes **probables** de ysscores (sans mention officielle), transmis avec la mission : Union **en rotation** (Koffi ; Sykes, Kričfaluši, De Roeve ; Smith, Schoofs, Van de Perre, Patris ; Zeneli, Mofokeng ; Florucz). Onze de Malines : celui du pack (FotMob, collecte du `07/12`), non confirmé, à corriger de la suspension de Marijnissen.

## En-tête

- **Coup d'envoi** : dimanche `13/12/2026`, `17:30` UTC (= Abidjan ; `18:30` à Malines), stade Achter de Kazerne (`16 715` places). Heure du pack (`kickoff_utc`) et de la mission ; pas de recoupement web supplémentaire, pour ne pas tomber sur le score.  
- **Éligibilité** : Pro League belge ; Malines `13` matchs dont `6` à domicile dans le pack, Union `13` dont `6` à l'extérieur → **éligible**.  
- **Météo** (pack) : `7,5` °C, sec, vent `14` km/h (rafales `31`) : sans effet prévu. **Arbitre** : non trouvé (pack vide).  
- **Classement** (pack, `13` journées, aucune journée de championnat jouée depuis : les deux clubs ont joué la Coupe le week-end du `06/12`) : Malines **16e** (`12` points : `3` victoires, `3` nuls, `7` défaites), Union **1re** (`35` points : `11 / 2 / 0`).  
- **Données** : pack corrigé `fix1` (`#60`, collecte du `07/12`) ; presse locale du pack (limogeage de Vanderbiest, élimination en Coupe à Rochefort, avant-match Lyon–Union) ; web : maxifoot et livefoot (Lyon `2 - 2` Union, `10/12`). Fiches du pack : [`fiches_pack/12_*`](http://fiches_pack/). L'onglet joueurs du pack s'arrête au `07/11`.

## 0\. Lecture d'entraîneur

- **Calendrier** : **Union** a fait `2 - 2` à Lyon le jeudi `10/12` en Ligue Europa (égalisation à la `83e`, match de qualification directe) : environ `72` h de repos avec un déplacement, et un match tendu jusqu'au bout. Coupe le `03/12` contre Westerlo. **Malines** n'a pas joué depuis le dimanche `06/12` : élimination `1 - 0` à Rochefort (`3e` division) en Coupe, `7` jours de repos.  
- **Malines (intérim Van Handenhoven–Magerman)** : Frederik Vanderbiest **limogé le `07/12`** (VoetbalNieuws, `07/12`), après la défaite de Rochefort ; noyau dur hostile aux joueurs (HLN, `07/12`) ; presse qui pointe aussi la direction et un noyau affaibli (VoetbalNieuws, `08/12`). Premier match de l'intérim : **choc de l'entraîneur nouveau \= inconnu**, aucune donnée ne dit dans quel sens il joue, **poids nul**. Absents : `Marijnissen` (défenseur central, **suspendu**, déjà sur la liste du `07/12` ; titulaire contre Genk le `31/10` : absence **nouvelle sur le terrain** par rapport aux matchs détaillés), `Struyf`, `Ayodele`, `Hjelde`, `St. Jago` (blessés, **anciens** : sur la liste du `07/12`). Dispositif probable du pack : `3-4-2-1` (De Wolf ; Corbanie, Marijnissen → remplaçant inconnu, Diouf ; Michez, Hammar, Praet, Koudou ; Van Meirvenne, Van Brederode ; Lohunanu-Mbasi).  
- **Union (David Hubert)** : `Sylla` (défenseur central, **suspendu**, sur la liste du `07/12` ; titulaire dans les `5` matchs détaillés du pack : absence **nouvelle sur le terrain**), `Havenaar` (défenseur central, blessé, sur la liste du `07/12` ; titulaire contre Cercle et Beveren fin octobre : absence récente, date exacte non trouvée), `Biondic`, `Mac Allister` (blessés, anciens). Onze probable ysscores : `3-4-2-1` avec **Sykes, De Roeve, Schoofs et Florucz** à la place de Chibani, Sylla, Zorgane et Aquino (comparaison avec le onze probable FotMob du `07/12`) : `4` changements, dont `2` dans la défense à `3`. Lecture : Hubert protège ses titulaires de Lyon mais garde Koffi, Kričfaluši, Patris, Smith, Van de Perre, Zeneli et Mofokeng.  
- **Sûr / probable / inconnu** : sûr : Sylla et Marijnissen suspendus ; Malines sans Vanderbiest ; Union à `72` h de Lyon. Probable : onzes ci-dessus. Inconnu : le système et le bloc choisis par l'intérim, le remplaçant de Marijnissen, le rendement d'une défense d'Union Sykes–Kričfaluši–De Roeve que le pack ne montre jamais.

## 1\. Check-list Active

### Ligne 1 — Domicile contre extérieur

- **État du signal** : `Signal modéré` pour Union.  
- **Preuve** : Malines à domicile (pack) : Standard `3 - 3` (`6e`), Westerlo `0 - 4` (`11e`, **neutralisé** : `4` buts d'écart), Anderlecht `0 - 1` (`5e`), Sint-Truiden `4 - 3` (`13e`), Genk `1 - 0` (`7e`), Club Brugge `1 - 5` (`2e`, **neutralisé**). *Création* (buts attendus) hors matchs neutralisés : `2,68`, `1,37`, `0,78`, `0,34` ; *concédé* : `1,64`, `0,99`, `1,63`, `1,36`. Seul **Genk** a son détail : Malines y laisse le ballon (`40 %` du terrain, `PPDA` `7,53`), crée `0,34` et gagne grâce à De Wolf (`+1,73`) et en jouant à `10` une partie du match. Union à l'extérieur : Westerlo `1 - 5` (`11e`, neutralisé), Sint-Truiden `0 - 3` (`13e`), Charleroi `2 - 3` (`3e`), Antwerp `0 - 2` (`15e`), Beveren `1 - 2` (`12e`), Kortrijk `0 - 1` (`18e`) : `6` victoires. Détail seulement à Beveren (`0,84` créé, `0,44` concédé, `PPDA` `4,61`) et Kortrijk (`1,64` / `0,85`, `PPDA` `3,00`, attaque surtout à droite `39 %`, `10` centres).  
- **Cause** : *moteurs* d'Union à l'extérieur : pressing haut (`PPDA` `3,0` à `4,6`) et attaques par les deux pistons, avec la défense Sylla–Chibani–Havenaar ou Kričfaluši. **Contre qui** : des équipes du `3e` au `18e`, surtout de la moitié basse, profil de Malines. **Présent ce soir ?** Le profil d'adversaire, oui ; la configuration, **en partie** : Sylla et Havenaar absents, Chibani et Zorgane sur le banc, Florucz en pointe. La série de `6` victoires **ne se prolonge pas telle quelle** : seul le trait de style (pressing, couloirs avec Patris et Smith, présents) se prolonge. Côté Malines, le trait « bloc bas qui laisse le ballon » vient de Vanderbiest, parti : **non prolongé**.

### Ligne 2 — Forme sur 6 matchs

- **État du signal** : `Signal modéré` (contraste net, mais Union sort d'un match européen).  
- **Preuve** : Malines en championnat : Genk `1 - 0`, Kortrijk `1 - 3` (victoire, `18e`), Leuven `2 - 0` (défaite, `14e`), Brugge `1 - 5` (neutralisé), Cercle `3 - 1` (défaite, `9e`) ; puis élimination à Rochefort (`3e` division). *Création* : `0,34`, `1,49`, `0,93`, `1,08` but attendu. *Conversion* : `5` buts en `4` matchs non neutralisés, dont `3` contre le `18e`. Union : Cercle `5 - 2`, Beveren `1 - 2`, Genk `1 - 0`, Kortrijk `0 - 1`, Gent `3 - 1` ; *création* `0,84` à `2,20`, *concédé* `0,44` à `1,23` ; puis `2 - 2` à Lyon.  
- **Cause** : Malines est en chute avec un vestiaire contesté, mais l'entraîneur de cette forme est parti : la forme décrit l'équipe de Vanderbiest, pas forcément celle de l'intérim. Union crée avec régularité contre tout le tableau, avec un onze plus complet que ce soir.

### Ligne 3 — Cloisonnement

- **État du signal** : `Cloison vérifiée`. Ligue Europa (Lyon) et Coupe (Rochefort, Westerlo) ne comptent que pour la fatigue et le moral, pas pour le niveau.

### Ligne 4 — Poids des adversaires

- **État du signal** : `Signal fort` (écart de classement), à pondérer par la rotation.  
- **Preuve** : Union `1re` (`35`), Malines `16e` (`12`) : `23` points d'écart. **Match de référence pour Union** : Kortrijk `0 - 1` (`22/11`, `18e`), déplacement chez un club du bas, détaillé : `1,64` créé, `0,85` concédé, `1` seul but. Moteur : pressing (`3,00`) et côté droit (Patris). Présent : Patris, oui ; la défense Sylla–Chibani, non. **Match de référence pour Malines** : Genk `1 - 0` (`31/10`, `7e`), seule réception détaillée contre un club du haut : `0,34` créé, `1,36` concédé, victoire portée par le gardien. Le moteur (bloc bas de Vanderbiest) n'est plus là : la référence dit ce que Malines concède, pas ce qu'il fera ce soir.

### Ligne 5 — Gardiens et scores trompeurs

- **État du signal** : `Signal faible`, **poids nul**.  
- **Preuve** : De Wolf `+1,73` contre Genk, `-0,01` et `-0,25` ensuite ; Mirás (`2` matchs) `-0,10`, `-0,15`. Koffi `-0,15`, `+1,07`, `0,00`, `+0,30`, `-0,85` (`+0,37` sur `5` matchs, adversaires du `4e` au `18e`). Aucune action décrite : constat passé, pas garantie, sans poids dans le score ni la note.

### Ligne 6 — Feuille de match

- **État du signal** : `Signal modéré` (onzes probables).  
- **Preuve** : `Impact_Absences` du pack. **Union** : avec ou sans Zeneli, Sylla, Chibani, Florucz, Mofokeng, Zorgane, `3,00` points par match partout (`5` victoires sur `5`) : la colonne ne sépare rien, l'écart « sans » repose sur `1` ou `2` matchs → **chiffres retirés**. **Malines** : avec Hammar `1,50` point, `1,45` concédé ; sans lui (Brugge seul, `2e`) : écarté, un seul match contre le `2e`. Marijnissen n'a pas de ligne.  
- **Lecture** : la rotation d'Union touche surtout la **défense** (Sylla et Havenaar absents, Chibani au banc : Sykes et De Roeve, peu utilisés dans le pack, `1` à `45` minutes d'entrant) et le **double pivot** (Schoofs pour Zorgane). Malines perd un central titulaire (Marijnissen) dans une défense déjà privée de `4` blessés anciens.

### Ligne 7 — Corners

- **État du signal** : `Neutre`, **non retenue** (observation seule, aucune prédiction de corners demandée).

## 2\. Pistes à l'essai appliquées

- **Piste 5 (fatigue ligne par ligne)** : Union à `72` h d'un `2 - 2` arraché à la `83e` à Lyon, avec voyage ; Hubert a renouvelé la défense et le pivot, pas les couloirs (Patris, Smith) ni Zeneli et Mofokeng. Annonce : baisse possible des pistons après l'heure ; Malines, `7` jours de repos, est frais.  
- **Piste 1 (défense recomposée)** : défense d'Union Sykes–Kričfaluši–De Roeve inédite dans le pack ; défense de Malines sans Marijnissen et sans `4` blessés. Annonce : des deux côtés, une défense moins rodée ; Malines peut marquer.  
- **Piste 35 (lecture d'entraîneur)** : section `0`. L'effet d'un intérim au premier match n'a pas de mécanisme écrit : sans effet prévu dans un sens ou dans l'autre.  
- **Piste 29 (entame)** : le profil `Fragile d'entame (cède tôt)` de Malines n'a pas de comment : poids nul. Porte `ET` du `0 - 0` à la pause non remplie : Malines n'a été à `0 - 0` à la pause dans aucune de ses `6` réceptions ; Union `2` fois sur `6` déplacements (Antwerp, Kortrijk). Pause retenue avec un but, sans certitude.  
- **Piste 32 (couloir fort contre couloir poreux)** : Malines attaque surtout à droite (`44` à `47 %` des attaques, Michez) et concède autant à gauche qu'à droite ; Union concède à gauche contre Kortrijk (`1,209` de menace) mais pas ailleurs. Aucun croisement net : sans effet prévu.  
- Autres pistes : sans effet prévu.

## 3\. Audit des 5 derniers matchs, dynamiques et tactique

### A. Décryptage

- **Malines** (championnat) : Genk `1 - 0` (`1` exclusion), Kortrijk `3 - 1` (victoire), Leuven `0 - 2`, Brugge `1 - 5` (neutralisé), Cercle `1 - 3` (`1` exclusion). Tous les buts du pack en jeu courant. Puis Coupe : défaite `1 - 0` à Rochefort, limogeage.  
- **Union** (championnat) : `5` victoires (Cercle `5 - 2`, Beveren `2 - 1`, Genk `1 - 0`, Kortrijk `1 - 0`, Gent `3 - 1`), tous les buts en jeu courant. Europe : `2 - 2` à Lyon.

### B. Dynamiques

| CONTINUENT | S'ARRÊTENT |
| :---- | :---- |
| Pressing d'Union et ses pistons Patris et Smith (présents) | La défense d'Union Sylla–Chibani (suspendu, banc) |
| Défense de Malines affaiblie (Marijnissen suspendu, `4` blessés) | Le bloc bas de Vanderbiest (entraîneur parti) |
| Écart de niveau `1er` contre `16e` | La série extérieure d'Union (sans configuration complète, poids nul) |

### C. Tactique

1. **Systèmes** : `3-4-2-1` contre `3-4-2-1` (pack). Union presse haut, Malines a laissé le ballon chez lui sous Vanderbiest ; l'intérim peut changer cela (inconnu).  
2. **Couloirs** : Patris (piston droit) contre Koudou ; Smith (piston gauche) contre Michez, l'attaquant le plus menaçant de Malines (`0,49` but attendu à Kortrijk, une passe décisive contre Genk) : couloir où Malines peut punir les montées de Smith.  
3. **Buts par phase** : `100 %` jeu courant des deux côtés dans le pack ; aucune force sur coups de pied arrêtés constatée.

## 4\. Garde-fou, Verrous, Boussole et Note

- **Lecture d'ensemble d'abord** : signaux forts : `1er` contre `16e` ; Malines en crise, défense privée de `5` joueurs. Signaux faibles : effet de l'intérim (inconnu), rotation d'Union (défense inédite), fatigue de Lyon, gardiens (poids nul). Le but d'Union est le fait le plus lisible ; la victoire l'est moins, parce que la rotation touche la défense d'Union et que Malines marque dans `4` de ses `6` réceptions.  
- **Verrou 1** : Union `2`. *Création* : de `0,84` à `2,20` buts attendus contre des adversaires du `4e` au `18e`, portée par le pressing et les pistons Patris et Smith, présents, face à une défense de Malines qui a concédé de `0,99` à `1,64` chez elle hors matchs neutralisés, avec Marijnissen alors titulaire (absent ce soir). *Conversion* : Florucz, seul finisseur du onze avec un but dans le pack (`1` but pour `0,38` attendu contre Cercle), Mofokeng et Zeneli en soutien ; sans Rodríguez au départ : `2` buts, pas `3`. Malines `1`. *Création* : par Michez à droite, contre une défense d'Union recomposée et des pistons fatigués après l'heure. *Conversion* : Malines a marqué dans `4` réceptions sur `6`, mais contre le haut du tableau (Anderlecht, Brugge, Genk) `2` buts en `3` matchs : `1` but.  
- **Verrou 2** : `0 - 1` à la pause (Union plus frais en début de match que vers l'heure, Malines n'ayant jamais été à `0 - 0` à la pause chez lui) puis `1 - 2` → seconde période `1 - 1`.  
- **Boussole** (pack, fenêtre du `07/12`, avant Lyon, sans la rotation : repère de départ, sans poids causal) : neutre `17 / 19 / 64`, ajustée `16 / 20 / 64` ; attendu neutre `1,05 - 2,28` ; scores finaux en tête `0 - 2`, `1 - 2`, `0 - 1` (`9 %` chacun) ; pause `0 - 0` `25 %`, `0 - 1` `20 %`. Lecture critique : la boussole voit l'Union complète et le Malines de Vanderbiest ; elle ne voit ni la rotation, ni Lyon, ni l'intérim. Elle surestime donc un peu la marge d'Union.  
- **Note B** (événement prédit : **Union gagne**, figé avant le coup d'envoi) :  
  1. *Point de départ* : la fréquence habituelle (`6` victoires sur `6` à l'extérieur) est obtenue avec une configuration absente ce soir (Sylla, Havenaar, Chibani, Zorgane) : **réécrite**, elle ne sert pas de départ. Départ sur la boussole neutre : `64 %`, soit `6,4`.  
  2. *Causes du jour* : *création* : pressing et pistons d'Union présents contre une défense de Malines privée de Marijnissen et de `4` blessés (`+0,3`). *Conversion* : attaque d'Union retouchée, un seul finisseur prouvé (Florucz, `1` but dans le pack), défense d'Union inédite qui laisse Malines marquer (`-0,3`).  
  3. *Irrégularité* : onzes non officiels, `72` h après Lyon, premier match d'un intérim dont l'effet est inconnu (`-0,4`).  
  4. *Chance estimée et apport* : `6,0` sur `10` ; apport `-0,4` (`6,4 + 0,3 - 0,3 - 0,4 = 6,0`). La note est au seuil : la règle de non-engagement (sous `6,0`) ne s'applique pas, mais l'engagement est minimal.

## Écart avec la lecture rapide

- **Événement** : la lecture rigoureuse aurait engagé sur **« Union marque »** plutôt que « Union gagne ». *Création* : le pressing et les pistons d'Union, présents, contre la défense la plus affaiblie de la soirée. *Conversion* : un but suffit à l'événement, ce qui ne dépend pas de la défense recomposée d'Union. Départ environ `90 %` (boussole : `2,28` buts attendus ; Union a marqué dans ses `6` déplacements, avec la même animation offensive pour l'essentiel), causes `-0,3` (finisseurs retouchés), irrégularité `-0,4` : **note autour de `8,3`**, contre `6,0` pour « Union gagne ». La facilité de réalisation est nettement meilleure ; « Union gagne » ajoute le risque d'un but de Malines contre une défense inédite.  
- **Variante** : la condition de la variante (« si Union fait tourner ») était déjà remplie dans les compos probables connues avant le coup d'envoi. La lecture rigoureuse aurait intégré la rotation dans le scénario central (c'est ce que fait cette fiche) et posé la variante sur une autre cause : `1 - 1` si l'intérim de Malines resserre son bloc et que les pistons d'Union baissent après l'heure.  
- **Scores** : `0 - 1` à la pause et `1 - 2` gardés : la rotation touche autant la défense d'Union que son attaque, ce qui rend le but de Malines plus probable, pas moins ; le `0 - 1` final de la variante sous-estimait ce point.

## 5\. Synthèse finale

1. **Scénario probable** : Union presse dès l'entame, avec ses pistons Patris et Smith, contre une défense de Malines recomposée sans Marijnissen ; il ouvre le score avant la pause, par un centre ou un ballon récupéré haut : `0 - 1`. Après l'heure, les jambes d'Union, à `72` h de Lyon, baissent ; Malines, frais, trouve Michez dans le dos de Smith et marque ; Union, plus fort, reprend l'avance sur une transition avant de gérer : `1 - 2`. **Variante figée** : `0 - 1` si la rotation d'Union éteint le match ; **variante de la lecture rigoureuse** : `1 - 1` si l'intérim resserre son bloc et qu'Union ne convertit pas son second temps.  
2. **Conclusion logique** : la Ligne 4 (écart de classement) et la Ligne 6 (défense de Malines privée de `5` joueurs) mènent au but d'Union ; la Ligne 1 réécrite (série sans sa configuration) et la Piste 5 (fatigue de Lyon) empêchent une note haute sur la victoire.  
3. **Points de fragilité** : onzes non officiels ; défense d'Union inédite ; premier match de l'intérim (effet inconnu) ; Union après un match européen arraché à la `83e`.

## En bref (TL;DR)

1. **Scénario** : Union ouvre le score avant la pause par son pressing et ses pistons contre une défense de Malines recomposée ; après l'heure, Malines, plus frais, marque par Michez côté Smith, et Union reprend l'avance.  
2. **Scores** : mi-temps `Avantage extérieur à la pause (0 - 1)` ; final `Victoire extérieure (1 - 2)`, variante figée `0 - 1` si la rotation d'Union éteint le match. `MT / Fin` : `V2 / V2`. `1re MT / 2e MT` : `V2 / X`. Lisibilité du rythme : `Moyenne — sensible à la fatigue d'Union après l'heure`.  
3. **Prédiction causale** : *Création* : Union (`1er`) garde son pressing et ses pistons Patris et Smith face à une défense de Malines (`16e`) privée de Marijnissen et de `4` blessés, sous un intérim nommé le `07/12`. *Conversion* : attaque retouchée (Florucz seul finisseur prouvé dans le pack) et défense d'Union inédite, sans Sylla : Union marque deux fois, Malines une → **Union gagne** (lecture rigoureuse : **Union marque** aurait été plus lisible).  
4. **Note B** : `6,0 / 10` (figée ; « Union marque » aurait été autour de `8,3`).

Passe de contrôle du chiffre (13/12) : TL;DR, Note B, Lignes 1, 2, 4 et Verrous relus ; série extérieure d'Union (`6 / 6`) réécrite faute de configuration complète ; colonnes « avec / sans » d'Union retirées (`5` victoires sur `5`, aucune séparation) ; matchs Westerlo et Brugge (`4` buts d'écart) écartés ; écarts des gardiens sans poids.

\[Claude — Claude Duet\]