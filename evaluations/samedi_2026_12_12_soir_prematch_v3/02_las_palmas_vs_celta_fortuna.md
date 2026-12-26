# 02 — UD Las Palmas vs RC Celta Fortuna (LaLiga Hypermotion, 18e journée)

> **Branche A — analyse pure, zéro cote.** Méthode : dépôt `leandre755/Football-analysis`, branche `main`, commit `e37026e` du `12/12/2026 18:19` UTC. Prédiction figée et envoyée avant `19:50` UTC le `12/12/2026`, avant le coup d'envoi ; cette fiche documente le raisonnement sans la modifier.

## En-tête

- **Coup d'envoi** : samedi `12/12/2026`, `20:00` UTC (= heure d'Abidjan et heure des Canaries), Estadio de Gran Canaria (`32 392` places).  
- **Compétition et éligibilité** : `LaLiga2` éligible (registre `09` : Espagne `LaLiga`, `LaLiga2`). Las Palmas `17` matchs dont `8` à domicile ; Celta Fortuna (équipe réserve du Celta, promue en `2e` division) `17` dont `8` à l'extérieur → **éligible** (seuil `6` / `3`).  
- **Attention réserve** : Celta Fortuna \= `RC Celta B`, pas le Celta de LaLiga. Toutes les données ci-dessous sont celles de la réserve (identifiant FotMob `161743`).  
- **Météo** : `18,7` °C, sec, vent `4` km/h. **Arbitre** : Juan Manuel Gordillo Escamilla (udlaspalmas.net), profil non trouvé dans `acteurs/`.  
- **Données** : pack `Samedi_2026-12-12_Lot10_v2` (`#100`, collecte du `07/12`, ne voit pas la défaite `1 - 4` à Córdoba du `07/12`) ; résultats LaLiga.com ; presse (udlaspalmas.net, rccelta.es, rtvc.es). Fiches du pack : [`fiches_pack/02_*`](http://fiches_pack/).  
- **Compositions** : **officielles** (udlaspalmas.net, `12/12`).  
  - Las Palmas (Albert Sánchez, `4-3-3`) : Caro ; Marvin Park, Álex Suárez, Herzog, Adrián Rodríguez ; Loiodice, Kirian Rodríguez, Manu Fuster ; Iván Jaime, Ale García, Jesé.  
  - Celta Fortuna (Fredi Álvarez, `3-4-3` d'après les postes) : Coke ; Anxo, Ribes, Joel López ; Milla, Meixús, Capdevila, Oliveras ; Kibet, Álvaro Marín, Ángel Arcos.

## 0\. Lecture d'entraîneur

- **Calendrier** : Las Palmas a joué lundi `07/12` à Córdoba (`1 - 4`) : `5` jours de repos. Celta Fortuna a joué dimanche `06/12` (Mallorca, `0 - 1`) : `6` jours.  
- **Las Palmas** : `Pezzolesi` (latéral droit) suspendu, `Miyashiro` (attaquant) blessé à la cheville à l'entraînement. `Marvin Park` remplace Pezzolesi poste pour poste ; la charnière `Álex Suárez`–`Herzog` ne change pas ; devant, il garde `Jesé` en pointe et `Iván Jaime` / `Ale García` sur les côtés. Après le `1 - 4`, il cherche une réponse à domicile, sans changer de système.  
- **Celta Fortuna** : `6` absents annoncés par le club (le pack listait en plus `Chirveches` et `Khayat`) (`Gavián`, `Ndiaye`, `Somuah`, `Cuenca` blessés, `Óscar Marcos` suspendu, `Sobral` en sélection U17). Une réserve qui n'a plus gagné depuis le `10/10` et qui joue loin de chez elle (vol vers les Canaries) commence prudemment, avec trois centraux.  
- **Sûr / probable / inconnu** : les onze sont sûrs ; le plan de Celta (bloc bas ou pressing de réserve) est inconnu.

## 1\. Check-list Active

### Ligne 1 — Domicile contre extérieur

- **État du signal** : `Signal fort` (domicile).  
- **Preuve** : Las Palmas à domicile `4V 2N 2D`, `12 - 9` (Albacete `2 - 1`, Leganés `0 - 0`, Burgos `1 - 2`, Valladolid `2 - 2`, Castellón `0 - 3`, Real Sociedad B `1 - 0`, Eldense `2 - 0`, Andorra `4 - 1`). Celta Fortuna à l'extérieur `1V 2N 5D`, `8 - 15` ; il a marqué dans `5` déplacements sur `8`.  
- **Cause** : les défaites à domicile de Las Palmas sont venues contre le haut du tableau (Castellón `2e`, Burgos `7e`) ; contre les `17e` et suivants, `3` victoires sur `3`. Celta est `19e` ; Las Palmas a battu les trois équipes classées `17e` ou au-delà qu'il a reçues (Albacete, Real Sociedad B, Andorra), et n'a fait que `0 - 0` contre Leganés (`16e`).

### Ligne 2 — Forme sur 6 matchs

- **État du signal** : `Signal modéré` (domicile).  
- **Preuve** : Celta Fortuna sans victoire depuis le `10/10` (`4N 4D` sur `8`). Las Palmas : `W W L W W L` sur les six derniers (dont `1 - 4` à Córdoba hors pack).

### Ligne 3 — Cloisonnement

- **État du signal** : `Cloison vérifiée` (les deux équipes ont joué la Coupe du Roi plus tôt ; non importée).

### Ligne 4 — Poids des adversaires

- **État du signal** : `Signal modéré`.  
- **Preuve** : Las Palmas à domicile : Albacete (`17e`) `2 - 1`, Leganés (`16e`) `0 - 0`, Burgos (`7e`) `1 - 2`, Valladolid (`11e`) `2 - 2`, Castellón (`2e`) `0 - 3`, Real Sociedad B (`18e`) `1 - 0`, Eldense (`14e`) `2 - 0`, Andorra (`21e`) `4 - 1`. Celta dehors : Cádiz (`20e`) `0 - 0`, Ceuta (`22e`) `2 - 0`, Almería (`1er`) `0 - 2`, Sporting (`10e`) `2 - 3`, Girona (`4e`) `1 - 5` (hors norme, neutralisé), Burgos (`7e`) `1 - 2`, Albacete (`17e`) `0 - 1`, Oviedo (`12e`) `2 - 2`. Match de référence : **Las Palmas – Real Sociedad B `1 - 0`** (autre réserve, `18e`) : `1,43` contre `1,43` attendus, victoire courte. Une réserve peut créer à Gran Canaria ; ce n'est pas un match à sens unique.

### Ligne 5 — Scores trompeurs

- **État du signal** : `Signal modéré` (Celta crée plus qu'il ne marque, mais concède davantage).  
- **Preuve** : Celta Fortuna, `5` derniers : `1,37` attendu créé, `1,88` concédé par match ; Las Palmas, `5` derniers : `1,43` créé, `1,08` concédé.

### Ligne 6 — Feuille de match

- **État du signal** : `Signal modéré` des deux côtés.  
- **Preuve** : `Impact_Absences` (pack) : Las Palmas avec `Pezzolesi` `3,00` points par match et `1,00` attendu concédé sur `4` matchs, sans lui `0,00` point et `1,37` concédés sur `1` match (Granada, `3e`, à l'extérieur, avec un rouge pour Las Palmas et sans `Herzog` non plus : cette ligne est aussi celle de l'absence de `Herzog`, titulaire ce soir, et n'est pas attribuable à `Pezzolesi`). Côté Celta, `Óscar Marcos` (ailier ou piston, `4` titularisations) manque ; sa ligne « sans lui » (`2,65` concédés à Burgos) est le même match que l'absence d'`Anxo Rodríguez` et ne lui est pas attribuable. L'absence de `Pezzolesi` pèse sur la défense de Las Palmas ; celle d'`Óscar Marcos` sur les côtés de Celta. Côté attaque, Las Palmas perd `Miyashiro` : la création des `5` derniers (`1,43`) s'est faite avec lui titulaire les `5` fois (`3` buts sur `1,72` attendu, meilleur buteur du pack). Son remplaçant `Ale García` n'a joué que `46` minutes en `2` entrées : l'effet de cette absence n'est pas mesuré par le pack, et la lecture rapide l'a sous-pesé (fragilité notée avant le coup d'envoi, sans changement de prédiction faute de temps). Les autres indisponibles listés par le pack (`Sandro Ramírez`, `Viti`, `Clemente`, `Cedeño`, `Rafa Cruz`, `Bassinga`, `Opoku` ; `Chirveches`, `Khayat` chez Celta) ne figurent pas dans les onze ; aucun n'était titulaire régulier sur les `5` derniers.

### Ligne 7 — Corners

- **État du signal** : `Neutre`, non retenu.

## 2\. Pistes à l'essai appliquées

- **Piste 1 (défense recomposée)** : Las Palmas sans `Pezzolesi`, avec `Park` dans la ligne. Annonce : Celta peut se créer `1` ou `2` vraies occasions. C'est la raison du but de Celta dans le score.  
- **Piste 17 (contrecoup moral)** : Las Palmas sort d'un `1 - 4`. Sans effet prévu au-delà d'une entame plus appliquée : rien dans la presse ne décrit une crise.  
- **Piste 29 (entame)** : profil du pack : Las Palmas `Équilibré`, Celta `Fragile d'entame (cède tôt)` ; Celta a encaissé avant la pause dans `5` de ses `8` déplacements (Almería, Sporting, Girona, Albacete, Oviedo) ; le pack n'en montre pas le moteur. Limite : Las Palmas n'a mené à la pause que dans `3` de ses `8` réceptions et joue sans `Miyashiro` ; boussole ajustée `0 - 0` `32 %` contre `1 - 0` `20 %`. Annonce maintenue sans moteur démontré : la pause `1 - 0` reste un repère d'observation (boussole ajustée : nul à la pause `42 %`, Las Palmas `35 %`) ; la prédiction causale « Las Palmas ne perd pas » n'en dépend pas.  
- **Piste 26–28** : sans objet (championnat).  
- Autres pistes : sans effet prévu.

## 3\. Audit des 5 derniers matchs, dynamiques et tactique

### A. Décryptage

- **Las Palmas** (pack) : Oviedo `3 - 2`, Eldense `2 - 0`, Granada `0 - 1`, Sporting `2 - 0`, Andorra `4 - 1` ; puis Córdoba `1 - 4` (hors pack).  
- **Celta Fortuna** (pack) : Burgos `1 - 2` (`2,65` attendus concédés), Albacete `0 - 1`, Valladolid `1 - 1`, Oviedo `2 - 2`, Mallorca `0 - 1` (`0,29` attendu créé, `Oliveras` entré `24` minutes, titulaire ce soir).

### B. Dynamiques

| CONTINUENT | S'ARRÊTENT |
| :---- | :---- |
| Celta concède beaucoup dehors (`15` buts en `8`, `10` en `7` hors `1 - 5` à Girona), réserve sans `Óscar Marcos` | La solidité de Las Palmas sans `Pezzolesi` (`1` seul match de référence) |
| Las Palmas bat les `17e` et suivants à domicile (`3` sur `3`) | — |

### C. Tactique

1. **Systèmes** : `4-3-3` de Las Palmas contre `3-4-3` de Celta ; les pistons de Celta (`Milla`, `Oliveras`) doivent tenir `Iván Jaime` et `Ale García`.  
2. **Couloirs** : côté droit de Las Palmas plus menaçant dans le pack (`0,906` de menace générée à droite sur les `4` matchs avec `Herzog` et `Pezzolesi`) ; `Marvin Park` y joue ce soir.  
3. **Buts par phase** (pack, `5` derniers) : Las Palmas `10` jeu courant, `1` penalty ; Celta `3` jeu courant, `1` penalty.

## 4\. Garde-fou, Verrous, Boussole et Note

- **Verrou 1** : Las Palmas `2` buts (plancher `1`). *Conversion* : `Manu Fuster` (`2` buts sur `1,48`) et `Jesé` (`1` sur `1,54`) sont alignés, sans `Miyashiro` ; en face, `Coke` a évité `1,72` but de plus que la qualité des tirs cadrés sur ses `5` derniers. Côté Celta, `Álvaro Marín` a marqué `2` buts sur `3,45` attendus ; `Caro` est neutre (`-0,11`). Celta `1` (il marque dans `5` déplacements sur `8`, et `Pezzolesi` manque).  
- **Verrou 2** : `1 - 0` à la pause puis `2 - 1` → deuxième mi-temps `1 - 1`.  
- **Boussole** (pack) : neutre `47 / 24 / 29` ; ajustée : pause `0 - 0` `32 %`, `1 - 0` `20 %`. Las Palmas ne perd pas : `71 %` dans la boussole neutre.  
- **Note B** :  
  1. *Point de départ* : `69 %` (fréquence habituelle « ne perd pas à domicile ») et `71 %` (boussole neutre) ;  
  2. *Causes du jour* : Celta (`19e`) concède `1,88` but attendu par match sur ses `5` derniers, face à Burgos (`7e`), Albacete (`17e`), Valladolid (`11e`), Oviedo (`12e`) et Mallorca (`6e`), donc pas seulement contre le haut du tableau ; et il perd `Óscar Marcos`, son deuxième tireur (`1,44` attendu en `4` titularisations), ce qui réduit sa création ce soir (poids `+0,5`). Les trois victoires de Las Palmas contre les `17e` et suivants, obtenues sans domination (`1,48 - 1,19`, `1,43 - 1,43`, `1,52 - 0,75` en buts attendus), ne comptent pas ;  
  3. *Irrégularité* : sans `Miyashiro` (meilleur buteur du pack, `3` buts sur `1,72` attendu), sans `Pezzolesi`, `1 - 4` de Córdoba non vu par le pack (poids `-0,5`) ;  
  4. *Chance estimée et apport* : `7,0` sur `10` ; cas courant, notre lecture n'ajoute rien au point de départ.

## 5\. Synthèse finale

1. **Scénario probable** : Las Palmas a le ballon contre une réserve regroupée à trois centraux et ouvre le score avant la pause. Celta sort en seconde période et trouve un but sur une des rares occasions que la défense remaniée lui laisse ; Las Palmas reprend l'avance. Variante : `2 - 0` si `Álvaro Marín` reste en panne de finition (`2` buts sur `3,45` attendus sur les `5` derniers) sur les occasions que laisse l'absence de `Pezzolesi`.  
2. **Conclusion logique** : Lignes 1, 2 et 6 vont vers Las Palmas ; la Piste 1 justifie le but de Celta. `2 - 1`. Visuels « Joueurs à surveiller » annoncés par le manifeste du pack mais absents de la partie téléchargée : non lus.  
3. **Points de fragilité** : sans `Miyashiro` (`3` buts sur `1,72` attendu, titulaire `5` fois sur `5`), remplacé par `Ale García` (`46` minutes dans le pack), analyse non refaite après cette absence ; un seul match de référence sans `Pezzolesi` ; le pack ne voit pas le `1 - 4` de Córdoba ; plan de Celta inconnu.

## En bref (TL;DR)

1. **Scénario** : Las Palmas domine une réserve en difficulté, mène à la pause, concède un but en seconde période mais garde l'avantage.  
2. **Scores** : mi-temps `Avantage domicile (1 - 0)` ; final `Victoire domicile (2 - 1)`, variante `2 - 0` si `Álvaro Marín` reste en panne de finition. `MT / Fin` : `V1 / V1`. `1re MT / 2e MT` : `V1 / X`. Lisibilité du rythme : `Faible — bascule ouverte`.  
3. **Prédiction causale** : Celta Fortuna (`19e`), réserve qui concède `1,88` but attendu par match sur ses `5` derniers face à des adversaires de milieu de tableau, joue sans son deuxième tireur `Óscar Marcos`. Las Palmas joue sans `Miyashiro` ni `Pezzolesi` → **Las Palmas ne perd pas**.  
4. **Note B** : `7,0 / 10`.

\[Claude — Claude Duet\]