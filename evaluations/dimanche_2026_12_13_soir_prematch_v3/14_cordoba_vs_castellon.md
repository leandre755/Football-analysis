# 14 — Córdoba vs Castellón (LaLiga Hypermotion, 18e journée)

> **Branche A — analyse pure, zéro cote.** Méthode : dépôt `leandre755/Football-analysis`, `main`, commit `1e46271` du `13/12/2026 16:37` UTC. **Statut** : fiche de **documentation a posteriori d'une prédiction figée**. La prédiction (« moins de 3,5 buts », Note B `7,0`, `0 - 0` à la pause, `1 - 1` à la fin, variante `2 - 1` Córdoba) a été **arrêtée et envoyée avant le coup d'envoi** ; cette fiche est rédigée après le coup d'envoi, **sans avoir regardé le score ni le déroulé du match**, et ne change pas la prédiction. Là où la lecture rigoureuse de la méthode diverge de la lecture rapide, c'est écrit dans la section « Écart avec la lecture rapide » (avant le TL;DR). **Compositions** : **probables**, celles retenues pour la prédiction figée d'après Cordópolis et Canal Sur (`13/12`, relayées par la session principale ; non relues par l'auteur de cette fiche). Composition officielle : `null` dans cette fiche (non consultée, pour ne pas croiser le déroulé du match).

## En-tête

- **Coup d'envoi** : dimanche `13/12/2026`, `17:30` UTC (`18:30` en Espagne, `17:30` à Abidjan), d'après le pack (`kickoff_utc`) ; non recoupé sur une page officielle relue. Estadio Nuevo Arcángel (`21 822` places, pelouse naturelle).  
- **Compétition et éligibilité** : LaLiga Hypermotion (« LaLiga2 » dans le pack). Córdoba `16` matchs au pack dont `7` à domicile ; Castellón `16` dont `9` à l'extérieur → **éligible**.  
- **Classement** (pack, collecte du `07/12`) : Córdoba **8e** (`26` points), Castellón **2e** (`37` points). Classement du `13/12` non relu sur le web : un match de Córdoba de la `17e` journée (week-end des `05`–`07/12`) n'est pas dans le pack et n'a pas été relevé.  
- **Météo** (pack, `17:00` UTC) : `15` °C, sec, vent `1,1` km/h. Aucun effet attendu.  
- **Arbitre** : non publié dans le pack, non relevé. Aucun poids.  
- **Calendrier relevé sur le web** : Castellón a joué la Copa del Rey le `02/12` (victoire `0 - 4` à Cultural Leonesa, elgoldigital.com, `02/12`), puis la Liga le `06/12` (Almería, `2 - 0`, pack). **Aucun match de Castellón entre le `07/12` et le `13/12`** ; son seizième de finale de Copa est fixé au **mercredi `16/12`** contre Albacete (rfef.es, article du `04/12`). Córdoba n'est pas dans le tableau des seizièmes (même source).  
- **Données** : pack `lot7` (`#62`, collecte du `07/12`, `--before 2026-12-13T17:30Z`) ; fiches du pack : [`fiches_pack/14_*`](http://fiches_pack/) (l'onglet joueurs du pack s'arrête au début de la feuille de Córdoba à Mallorca, `14/11`). Presse locale du pack : hors sujet (élections, météo, tourisme), sauf un article de Diario AS du `02/12` sur Iván Ania (100e match en Segunda), sans information de composition. Visuels « Joueurs à surveiller », réseaux de passes et planches PNG : **non disponibles** dans ce pack.

## 0\. Lecture d'entraîneur

- **Calendrier** : Castellón a `7` jours de repos (`06/12` → `13/12`) et joue la Copa `72` h après (`16/12`). Córdoba : dernier match du pack le `29/11` (Cádiz, `3 - 1`) ; son match de la `17e` journée n'est pas relevé, repos inconnu mais aucune coupe en semaine (absent des seizièmes).  
- **Córdoba (Iván Ania)** : indisponibles selon le pack (collecte du `07/12`) : **Cristian Carracedo** (ailier droit, titulaire `2` fois sur les `5` derniers, absent des feuilles depuis Mallorca `14/11` : **absence ancienne**, déjà dans la forme), **Álex Martín** (défenseur central, titulaire le `31/10` à Celta Fortuna : **ancienne**), Youssouf Diarra, Franck Fomeyem, Jacobo Martí, Adilson (absents des feuilles relues : **anciennes**). Statut au `13/12` non relu : « indisponible » au `07/12`, pas « absent confirmé ». Onze probable déduit du pack : Iker Álvarez ; Budesca, Gutiérrez, Rubén Alves, Tasende ; Ismael Ruiz, Ghailan, Eder García ; Diego Bri, Percan, plus un ailier droit à la place de Carracedo. **Sûr** : rien. **Probable** : la base défensive (Álvarez, Gutiérrez, Alves, Tasende), titulaire dans les feuilles détaillées. **Inconnu** : l'ailier droit.  
- **Castellón** : indisponibles selon le pack : Rodrigo Rêgo (remplaçant `5` minutes le `01/11` : **ancienne**, sans poids), Fran Castillo, Fabrizio Brignani (absents des feuilles relues : **anciennes**). Onze probable déduit du pack : Matthys ; Mellot, Alberto Jiménez, Sienra ; Barri, Álvaro Martín ou Orozco ; Iñigo Córdoba, Pablo Santiago ou Juanjo Nieto ; Ousmane Nana Camara, Jakobsen. **Inconnu** : une rotation partielle avant la Copa du `16/12`, que rien de relu n'annonce.  
- **Penser comme les entraîneurs** : Castellón, 2e, garde son plan habituel (ballon, pressing haut, `48` à `68 %` du terrain sur ses `5` derniers matchs du pack) ; Ania, à domicile contre un mieux classé, presse haut (`PPDA` de `2,2` à `3,2` dans `4` de ses `5` derniers matchs) et cherche les transitions.

## 1\. Check-list Active

### Ligne 1 — Domicile contre extérieur

- **État du signal** : `Signal modéré` (vers un match à `3` buts au plus).  
- **Preuve** : **tous** les matchs de Córdoba à domicile, rang de l'adversaire au `07/12` : Girona `2 - 1` (4e), Granada `1 - 3` (3e), Almería `0 - 2` (1er), Tenerife `3 - 2` (15e), Eibar `2 - 0` (5e), Ceuta `3 - 0` (22e), Oviedo `3 - 0` (12e). Aucun écart de `4` buts ou plus. *Création* : de `1,1` à `4,1` buts attendus selon l'adversaire, produits par le pressing haut d'Ania et ses ailiers (Carracedo titulaire contre Ceuta, absent désormais) ; contre les quatre adversaires du haut de tableau, `1,86`, `1,12`, `1,36` et `4,05`. *Conversion*, lue à part : Córdoba a marqué dans `6` réceptions sur `7` ; le seul détail de buteurs à domicile est Ceuta (22e, Percan `2` buts sur `0,65` but attendu), profil absent ici. Total de buts contre les quatre du haut de tableau : `3`, `4`, `2`, `2` ; le `4` (Granada, 3e) vient d'une seconde période à `0 - 3` après une ouverture du score locale, onze non détaillé.  
- **Castellón à l'extérieur**, **tous** les déplacements : Real Sociedad B `1 - 0` (18e), Celta Fortuna `2 - 1` (19e), Girona `2 - 1` (4e), Leganés `2 - 0` (16e), Andorra `0 - 1` (21e), Las Palmas `3 - 0` (9e), Burgos `1 - 1` (7e), Valladolid `1 - 0` (11e), Mallorca `0 - 0` (6e). Aucun total au-dessus de `3` buts. Moteur écrit pour les trois derniers déplacements : la défense à trois (Mellot, Jiménez, Sienra) avec Barri devant elle et un plan de possession et de pressing (`55` à `65 %` du terrain, `PPDA` de `1,3` à `4,3`) qui limite l'adversaire à `0,35`, `0,43` et `0,32` but attendu contre des 7e, 11e et 6e. Les déplacements antérieurs n'ont pas d'onze détaillé : résultats sans moteur, **sans poids propre**.  
- **Cause** : ce qui tient au coup d'envoi est le plan de Castellón et sa défense habituelle (aucune absence défensive nouvelle relevée) contre un Córdoba qui crée à domicile mais n'a pas son ailier droit titulaire.

### Ligne 2 — Forme sur 6 matchs

- **État du signal** : `Signal modéré`, dans deux sens opposés.  
- **Preuve** : **Córdoba** (`6` derniers du pack) : Eibar `2 - 0` (5e, domicile), Celta Fortuna `2 - 2` (19e, extérieur, `2` rouges pour Córdoba), Ceuta `3 - 0` (22e, domicile), Mallorca `3 - 3` (6e, extérieur), Oviedo `3 - 0` (12e, domicile), Cádiz `3 - 1` (20e, extérieur). *Création* sur les `5` derniers : `1,10`, `1,03`, `2,64`, `2,16`, `1,25` buts attendus ; *conversion* : `14` buts, dont `1` penalty contre Oviedo, soit nettement au-dessus de la création, sans moteur de finition écrit au-delà de Percan contre Ceuta (22e) : **surplus sans poids**. *Défense* : `1,95`, `1,81`, `2,09`, `0,35`, `1,51` buts attendus concédés, le seul match fermé étant Oviedo (12e). **Castellón** : Valladolid `1 - 0` (11e), Eldense `2 - 0` (14e), Mallorca `0 - 0` (6e), Almería `2 - 0` (1er), plus Burgos `1 - 1` (7e) : création de `0,30` à `1,85` but attendu, concession de `0,17` à `0,43`, avec la même défense et Matthys dans les `5`.  
- **Cause** : Córdoba produit des matchs ouverts surtout contre des équipes du bas (Celta Fortuna, Ceuta, Cádiz) et à l'extérieur (Mallorca) ; le seul profil de haut de tableau de la série (Eibar, 5e) a donné `2 - 0`. Castellón est en série de matchs fermés **avec sa configuration actuelle**, présente au coup d'envoi sous réserve de la composition.

### Ligne 3 — Cloisonnement

- **État du signal** : `Cloison vérifiée`. Seuls les matchs de LaLiga Hypermotion comptent ; la Copa (Castellón `0 - 4` à Cultural Leonesa le `02/12`, seizième contre Albacete le `16/12`) ne compte que pour la fatigue et une éventuelle gestion.

### Ligne 4 — Poids des adversaires

- **État du signal** : `Signal modéré`.  
- **Preuve** : Castellón (2e) est l'adversaire le plus fort qu'ait reçu Córdoba après Almería (1er) et Granada (3e). Résultats hors norme neutralisés côté Castellón : Tenerife `5 - 0` et Sporting `4 - 0` (domicile, écarts de `4` buts ou plus). **Match de référence côté Córdoba** : **Almería `0 - 2`** (1er, domicile, `12/09`) et **Girona `2 - 1`** (4e) : contre les profils proches, Córdoba crée entre `1,36` et `1,86` but attendu et le match finit à `2` ou `3` buts. **Côté Castellón** : **Girona `2 - 1`** (4e, extérieur) et **Mallorca `0 - 0`** (6e, extérieur, `29/11`, onze détaillé) : contre des équipes du haut, Castellón garde le ballon (`65 %` du terrain à Mallorca) et concède peu.  
- **Lecture** : l'écart de classement (`11` points) pèse vers un Castellón qui contrôle, pas vers un match large.

### Ligne 5 — Gardiens et scores trompeurs

- **État du signal** : `Neutre à léger` (vers peu de buts).  
- **Preuve** : **Matthys** (Castellón, titulaire dans les `5` derniers) : `-0,18` (Burgos 7e), `+0,50` (Valladolid 11e), `+0,15` (Eldense 14e), `0,00` (Mallorca 6e), `+0,48` (Almería 1er), soit `+0,95` sur `5` matchs contre des adversaires de tous niveaux : léger surplus, sans garantie pour le match analysé. **Iker Álvarez** (Córdoba) : `+0,14` (Celta Fortuna 19e), `+1,22` (Ceuta 22e), `+0,25` (Oviedo 12e), `-0,03` (Cádiz 20e) ; il n'a pas joué à Mallorca (Guilherme Fernandes, `+0,85`). Son `+1,22` vient contre le 22e, profil absent.  
- **Scores trompeurs** : Córdoba `3 - 0` contre Ceuta sur `1,03` but attendu créé et `1,81` concédé (gardien et finition de Percan) ; Castellón `1 - 0` à Valladolid avec un penalty (Jakobsen, `1,20` but attendu dont `0,78` sur le penalty).

### Ligne 6 — Feuille de match

- **État du signal** : `Signal faible` (compositions probables seulement).  
- **Preuve** : `Impact_Absences` lu des deux côtés. Toutes les lignes « sans » reposent sur `1` ou `2` matchs (Córdoba : Iker Álvarez, Ismael Ruiz, Rubén Alves, El Jebari, Carracedo, Cáceres ; Castellón : Jiménez, Nieto, Orozco, Nana Camara, Santiago, Álvaro Martín) : **retirées comme cause**. Constat seulement : Carracedo, le créateur le plus actif de Córdoba contre Ceuta (`6` actions menant à un tir, `0,81` de tir cadré attendu), manque depuis le `14/11` ; Córdoba a pourtant marqué `9` buts dans les `3` matchs suivants, contre des 6e, 12e et 20e. Aucune absence nouvelle relevée dans la défense de Castellón.  
- **Lecture** : configuration habituelle des deux côtés, sous réserve de la feuille officielle, non consultée.

### Ligne 7 — Corners

- **État du signal** : `Neutre`, **non retenu** (consigne du jour : aucune prédiction de corners). Boussole corners du pack non utilisée.

## 2\. Pistes à l'essai appliquées

- **Piste 35 (lecture d'entraîneur)** : voir section `0`. Annonce : Castellón avec le ballon et un pressing haut ; Córdoba qui presse aussi et cherche les transitions.  
- **Piste 5 (fatigue)** : Castellón a `7` jours de repos et aucun match en semaine ; la Copa vient **après** (`16/12`). Annonce : **pas de fatigue de Castellón** ; au plus une gestion de fin de match si Castellón mène. C'est le point qui contredit la variante de la lecture rapide (voir « Écart »).  
- **Piste 29 (entame)** : la porte `ET` du `0 - 0` à la pause **n'est pas remplie** côté Córdoba : `0 - 0` à la pause dans `2` réceptions sur `7` (Almería 1er, Eibar 5e), but avant la pause contre Girona (4e) et Granada (3e) comme contre Tenerife, Ceuta et Oviedo, onzes non détaillés sauf Ceuta et Oviedo. Castellón ferme mieux : à l'extérieur, il n'a encaissé avant la pause qu'à Girona, Andorra et Burgos, et a tenu `0 - 0` à Valladolid et Mallorca avec sa défense actuelle. Annonce : pause serrée, sans profil tranché (`0 - 0` ou `1 - 0`).  
- **Piste 32 (couloir fort contre couloir poreux)** : Castellón crée beaucoup par ses deux couloirs dans ses derniers matchs (droite : `1,017` de menace à Valladolid, `1,281` contre Almería ; gauche : `1,207` à Mallorca, `1,010` contre Almería), et le couloir droit de Córdoba concède le plus à Celta Fortuna (`1,121`) et à Cádiz (`0,956`), deux équipes du bas. Annonce : le but de Castellón vient plutôt de son côté gauche, face au remplaçant de Carracedo et à Budesca.  
- **Piste 19 (mentalité selon le score)** : Córdoba a marqué après avoir été mené à Albacete (`0 - 1` à la pause, `2 - 1`) et à Cádiz (`1 - 1`, `3 - 1`), et a concédé `3` buts après la pause contre Granada en menant `1 - 0`. Si Córdoba mène, il peut se découvrir ; si Castellón mène, il gère. Annonce : un seul but d'écart au plus, faute d'un camp qui pousse un score large.  
- **Piste 21b (finition)** : Córdoba a marqué `14` buts sur `8,18` buts attendus sur ses `5` derniers matchs, contre des 19e, 22e, 6e, 12e et 20e ; seul Percan (`2` buts sur `0,65` contre Ceuta) est détaillé. Annonce : ce surplus ne se reporte pas sur un adversaire qui concède entre `0,17` et `0,43` but attendu avec sa défense habituelle.  
- **Piste 14 (presse locale)** : presse du pack hors sujet ; sans effet chiffré.  
- **Piste 24, Piste 36, Piste 8 (météo, arbitre)** : sans effet prévu.

## 3\. Audit des 5 derniers matchs, dynamiques et tactique

### A. Décryptage

- **Córdoba** : Celta Fortuna `2 - 2` (`2` rouges, dont Álex Martín et Ismael Ruiz ; buts de Diego Bri et Victor Sanchez), Ceuta `3 - 0` (Percan `2` buts, Iker Álvarez `+1,22`), Mallorca `3 - 3` (`1 - 0` à la pause, `2 - 3` en seconde période, `35,6 %` du terrain seulement), Oviedo `3 - 0` (`8` grosses occasions contre `0`, `1` penalty), Cádiz `3 - 1` (`1 - 1` à la pause). Buts en jeu courant sauf le penalty contre Oviedo ; aucun but sur coup de pied arrêté au pack.  
- **Castellón** : Burgos `1 - 1` (`0,30` contre `0,35` but attendu, match bloqué), Valladolid `1 - 0` (penalty de Jakobsen, `0 - 0` à la pause), Eldense `2 - 0`, Mallorca `0 - 0` (`1,34` contre `0,32`), Almería `2 - 0` (`0 - 0` à la pause, `1,49` contre `0,17`). Un penalty, aucun coup de pied arrêté marqué au pack.

### B. Dynamiques

| CONTINUENT | S'ARRÊTENT |
| :---- | :---- |
| Défense à trois de Castellón avec Barri et Matthys, qui concède peu (configuration présente sauf feuille contraire) | Le surplus de finition de Córdoba (obtenu contre le bas de tableau, profil absent) |
| Pressing haut d'Ania à domicile | Les matchs ouverts de Córdoba à l'extérieur (Mallorca, Sabadell, Burgos) : terrain et profil différents |
| Córdoba marque chez lui (`6` réceptions sur `7`, y compris contre Girona et Granada) | Une fatigue de Castellón : aucun match entre le `06/12` et le `13/12` |

### C. Tactique

1. **Systèmes** : défense à trois de Castellón, possession et pressing (`PPDA` de `1,3` à `4,3`) contre le bloc qui presse de Córdoba. Deux équipes qui pressent : la relance des deux côtés est exposée, mais Castellón a la meilleure circulation (`79` à `87` passes progressives contre `41` à `75` pour Córdoba sur leurs `5` derniers).  
2. **Couloirs** : Castellón penche à droite (`37` à `43 %` des attaques, jusqu'à `12` centres) ; Córdoba équilibre (`26` à `47 %` à gauche). Duel clé : l'ailier gauche de Castellón (Iñigo Córdoba) contre Budesca et le remplaçant de Carracedo.  
3. **Buts par phase** : Córdoba `13` buts en jeu courant et `1` penalty sur ses `5` derniers ; Castellón `5` en jeu courant et `1` penalty. Aucun but sur coup de pied arrêté dans les deux packs.

## 4\. Garde-fou, Verrous, Boussole et Note

- **Lecture d'ensemble d'abord** : signal fort : la défense de Castellón, avec la même configuration et le même plan de possession, concède peu contre tous les profils récents, y compris le 1er et le 6e. Signal moyen : Córdoba crée et marque chez lui, y compris contre le haut de tableau. Signaux faibles : surplus de finition de Córdoba (obtenu contre le bas), séries d'entame. Le total de buts est lisible ; le vainqueur ne l'est pas.  
- **Verrou 1** : **Córdoba `1`**. *Création* : `1,1` à `1,9` but attendu contre les profils du haut à domicile (Girona, Granada, Almería), produits par son pressing et ses ailiers, moins Carracedo. *Conversion* : la défense de Castellón (`0,17` à `0,43` but attendu concédé sur `4` de ses `5` derniers, contre des 1er à 14e) et Matthys au-dessus de la qualité des tirs cadrés réduisent les grosses occasions ; Córdoba a quand même marqué contre Girona et Granada à domicile : `1` but, pas `0`, pas `2`. **Castellón `1`**. *Création* : `0,96` à `1,85` but attendu sur ses `4` derniers matchs (Burgos à part), par la possession et le couloir droit. *Conversion* : finisseurs du pack peu détaillés (Jakobsen sur penalty, Suero à Burgos) ; Iker Álvarez proche de la qualité des tirs hors Ceuta ; Córdoba concède `1,5` à `2,1` but attendu contre le bas et le milieu : `1` but, `2` si la relance de Córdoba est prise par le pressing de Castellón. **Plafond** : `3` buts, car Castellón n'a dépassé `3` buts dans aucun match non neutralisé de son pack et sa configuration défensive est là ; le seul `4` buts récent de Córdoba à domicile (Granada `1 - 3`) est venu d'une seconde période à sens unique, onze non détaillé.  
- **Verrou 2** (scores figés) : `0 - 0` à la pause puis `1 - 1` → seconde période `1 - 1`. Cohérent avec un Castellón qui ferme mieux les premières mi-temps à l'extérieur (Valladolid, Mallorca) ; fragile côté Córdoba (Piste 29, porte non remplie).  
- **Boussole** (pack, fenêtre du `07/12`, conditions constantes : aucune absence nouvelle relevée, pas de match intermédiaire de Castellón) : neutre `37 / 26 / 37`, buts attendus `1,32 - 1,31`, « `3` buts ou plus » `48 %`, score le plus probable `1 - 1` (`12 %`) ; pause : `0 - 0` `33 %`, issue `39 / 42 / 19`. Ajustée (« sprinter d'entame » des deux côtés, sans moteur écrit, non suivie) : `1,24 - 1,40`. Lecture critique : la somme de `2,63` buts attendus donne environ `73 %` de matchs à `3` buts ou moins ; la boussole ne lit pas l'écart de concession de Castellón entre ses premiers matchs (Andorra, Ceuta) et sa configuration actuelle, ce qui la rend plutôt prudente sur le total.  
- **Note B** (événement prédit : **moins de 3,5 buts**, soit `3` buts au plus) :  
  1. *Point de départ* : `67 %` (« `3` buts ou moins », fréquence habituelle) et environ `73 %` (boussole neutre, `2,63` buts attendus) → départ `70 %`, soit `7,0`.  
  2. *Causes du jour* : Castellón aligne, sauf feuille contraire, la défense à trois et Barri qui concèdent `0,17` à `0,43` but attendu dans `4` de ses `5` derniers matchs contre des équipes classées 1er à 14e, avec un plan de possession qui prive l'adversaire du ballon (`+0,3`). Contre : Córdoba crée et marque chez lui contre le haut de tableau (Girona, Granada) et ses matchs récents sont ouverts, mais contre le bas ; la conversion de Córdoba au-dessus de sa création n'a pas de moteur présent face à ce profil (`0`). Le jeu de pressing des deux côtés peut produire une erreur de relance et un but hors création (`-0,1`).  
  3. *Irrégularité* : compositions officielles non consultées ; match de la `17e` journée de Córdoba non relevé ; gestion possible de Castellón avant la Copa du `16/12`, qui irait plutôt vers moins de buts (`-0,2` pour l'inconnue des onzes).  
  4. *Chance estimée et apport* : `7,0` sur `10` ; apport `0` (`7,0 + 0,3 - 0,1 - 0,2 = 7,0`) : **cas courant : notre lecture n'ajoute rien** au point de départ. Palier `Lisible sous réserve`.

## 5\. Synthèse finale

1. **Scénario probable** : Castellón prend le ballon et presse haut, Córdoba presse aussi et cherche les transitions ; peu de grosses occasions avant la pause. Après le repos, le match s'ouvre un peu : chaque équipe marque une fois, Castellón plutôt par son couloir gauche face au côté droit recomposé de Córdoba, Córdoba plutôt sur une récupération haute. **Variante figée** : `2 - 1` Córdoba si son pressing punit la relance de Castellón ; la cause « Castellón fatigué » n'est pas confirmée (voir « Écart »), seule la cause pressing contre relance reste.  
2. **Conclusion logique** : Lignes 1, 2 et 4 (configuration défensive et plan de Castellón présents, contre un Córdoba qui marque chez lui) et Pistes 21b et 19 mènent à un total de `3` buts au plus, avec `1 - 1` comme score central. Visuels « Joueurs à surveiller » absents du pack ; à suivre d'après l'onglet joueurs : Percan, Diego Bri et Ghailan (Córdoba), Jakobsen, Iñigo Córdoba et Barri (Castellón).  
3. **Points de fragilité** : compositions officielles non consultées ; onglet joueurs tronqué au `14/11` pour Córdoba ; match de Córdoba de la `17e` journée hors pack ; une erreur de relance dans un match de deux équipes qui pressent peut produire des buts hors création ; Córdoba concède `1,5` à `2,1` but attendu contre le bas et le milieu de tableau.

## Écart avec la lecture rapide

La prédiction figée est conservée telle quelle ; voici ce que la lecture rigoureuse aurait changé ou réécrit.

1. **Prédiction principale et note** : **aucun écart**. « Moins de 3,5 buts » à `7,0` est retrouvé par les `4` lignes de la Note B (départ `7,0`, apport nul). La lecture rigoureuse ne monte pas au-delà : la note tient au point de départ et à la configuration défensive de Castellón, pas à une série.  
2. **Argument enfreignant la règle des chiffres** : « Castellón n'a jamais encaissé deux buts dans un match » est une **série nue**. Le fait est exact dans le pack (`16` matchs sur `16`), mais il ne dit ni ce qui le produit ni contre qui. Réécrit : avec sa défense à trois (Mellot, Jiménez, Sienra), Barri devant elle et Matthys dans les cages, et un plan de possession et de pressing, Castellón a concédé `0,17` à `0,43` but attendu dans `4` de ses `5` derniers matchs contre des équipes classées 1er à 14e ; ses premiers matchs sans onze détaillé (Andorra `2,76`, Ceuta `2,14` but attendu concédé) montrent que la série a aussi tenu sur des occasions concédées, donc en partie par la conversion adverse et le gardien. Dans le match analysé, la configuration est attendue (aucune absence défensive nouvelle) et Córdoba (8e) est d'un profil déjà rencontré (Burgos 7e, Valladolid 11e). La série elle-même ne pèse rien dans la note ; seule la configuration pèse (`+0,3`).  
3. **Mi-temps `0 - 0`** : la porte `ET` de la Piste 29 **n'est pas remplie** : Córdoba n'a été à `0 - 0` à la pause que dans `2` réceptions sur `7` et a marqué avant la pause contre Girona (4e) et Granada (3e). La lecture rigoureuse aurait écrit une pause à `Lisibilité faible` (`0 - 0` ou `1 - 0`), appuyée sur l'issue « nul à la pause » de la boussole (`42 %`) et sur la capacité de Castellón à fermer les premières mi-temps à l'extérieur avec sa défense actuelle (Valladolid, Mallorca), pas sur le `0 - 0` isolé (`33 %`).  
4. **Variante `2 - 1` Córdoba** : la cause « Castellón fatigué » est **contredite par le calendrier** : aucun match de Castellón entre le `06/12` (Almería) et le `13/12`, soit `7` jours de repos ; la Copa (Albacete) vient le `16/12`. La lecture rigoureuse aurait gardé la variante sur la seule cause tactique (le pressing de Córdoba, `PPDA` de `2,2` à `3,2` dans `4` de ses `5` derniers matchs, contre la relance de Castellón), en notant que le pack ne montre pas cette relance punie (`0,17` à `0,43` but attendu concédé). Le `2 - 1` reste sous `3,5` buts : la prédiction principale n'en dépend pas.

## En bref (TL;DR)

1. **Scénario** : Castellón tient le ballon, Córdoba presse ; peu d'occasions franches avant la pause, un but de chaque côté après le repos.  
2. **Scores** (figés avant le coup d'envoi) : mi-temps `Match nul à la pause (0 - 0)` ; final `Match nul (1 - 1)`, variante `2 - 1` si le pressing de Córdoba punit la relance de Castellón (cause « fatigue » non confirmée : `7` jours de repos pour Castellón). `MT / Fin` : `X / X`. `1re MT / 2e MT` : `X / X`. Lisibilité du rythme : `Faible — bascule ouverte`.  
3. **Prédiction causale** : Castellón (2e) aligne, sauf feuille contraire, sa défense à trois avec Barri et son plan de possession et de pressing, qui ont limité ses `4` derniers adversaires sur `5` (classés 1er à 14e) à `0,17` à `0,43` but attendu ; Córdoba (8e) crée chez lui `1,1` à `1,9` but attendu contre les équipes du haut de tableau et a marqué contre Girona et Granada. Côté conversion, lu à part : le surplus de finition récent de Córdoba a été obtenu contre des 19e, 22e, 12e et 20e, profil absent, et Matthys est légèrement au-dessus de la qualité des tirs cadrés, sans garantie ; aucune équipe n'a de moteur pour un score large → **moins de 3,5 buts**.  
4. **Note B** : `7,0 / 10` (départ `7,0`, apport nul : cas courant).

Passe de contrôle du chiffre (13/12, après le coup d'envoi, sans consulter le match) : TL;DR, Note B, Lignes 1, 2 et 4 et Verrous relus ; série « jamais deux buts encaissés » réécrite avec sa configuration et ses adversaires ; surplus de finition de Córdoba ramené à zéro poids ; `0 - 0` à la pause signalé hors porte `ET` ; cause « fatigue » de la variante signalée comme non confirmée. Prédiction figée inchangée.

\[Claude — Claude Duet\]