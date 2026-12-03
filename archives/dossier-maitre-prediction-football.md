# Dossier maître : analyse football par causes et conséquences

*Méthodologie, système informatique, retours d'expérience. Version du 17 novembre 2026.*

**Organisation du dossier.**

| Partie | Contenu | Se lit comme |
|---|---|---|
| **Partie I : Méthodologie** | Ce qu'un analyste fait avec un stylo et une feuille : philosophie, entonnoir, fiche manuelle, facteurs, patterns, apprentissage par analyse inversée, garde-fous, cas d'étude | Un manuel d'analyse, indépendant de tout outil |
| **Partie II : Système informatique** | Ce que l'outil exécute pour automatiser la partie I : pipeline, modules, données, prompts, chaîne de raisonnement, feuille de route | Un cahier des charges |
| **Annexes** | Schémas de données, prompts, exemple d'entrée, sources | Références |

Le tableau de correspondance de la section 11 relie chaque élément de la méthodologie au module qui l'exécute.

**Statut.** Document de travail. La méthode est en cours de reconstitution et l'outil en cours de développement. Aucune prédiction n'est garantie.

---

## 0. Conventions

### 0.1 Origine des contenus

| Tag | Origine | Fiabilité |
|---|---|---|
| **[A]** | Décrit par l'auteur de la méthode | Point de départ du projet |
| **[D]** | Document de travail antérieur (« Méthode 4D », échanges de conception avec un assistant IA) | Contient des chiffres et des affirmations sans source, signalés quand ils ont été repérés |
| **[R]** | Recherche de données publiques (presse, sites de statistiques et de cotes), novembre 2026 | Sources tierces, croisées quand c'était possible |
| **[P]** | Proposition de conception | Non validée par des résultats |

### 0.2 Réserves générales

- Les simulations du document [D] (Metz–Lille, Wolves–Chelsea, Fiorentina–Torino, Bournemouth–Aston Villa) donnent des exemples de format. Elles ne prouvent rien sur la qualité de la méthode (voir section 8).
- Les valeurs chiffrées des schémas JSON du document [D] n'ont pas de source établie. Un champ sans source fiable doit rester vide.
- Les cotes citées viennent de bookmakers et de formats différents (ligne US, fractionnaire, décimal), relevées à des moments différents.

---

# PARTIE I : MÉTHODOLOGIE

## 1. Philosophie **[A]**

### 1.1 Le football n'est pas aléatoire

Le football est un système compréhensible, même s'il est fastidieux à décoder. Dire qu'il est « trop imprévisible » traduit surtout une analyse incomplète. L'objectif final est une compréhension globale de chaque équipe (forces, faiblesses, dénouements probables) pour visualiser le scénario du match, en croisant et en faisant interagir toutes les informations.

### 1.2 Ce que « aléatoire » désigne

Un phénomène est aléatoire quand on ne peut pas le calculer avec certitude. L'analogie du dé :

- Une machine permet de lancer un dé sur la face voulue.
- Pour qui n'a pas la machine, le résultat est aléatoire.
- Pour qui la possède, c'est un événement causé, déterminé par plusieurs facteurs.

Le football est abordé de la même façon : le résultat paraît aléatoire tant que ses causes ne sont pas connues.

### 1.3 Précision de cadrage **[P]**

Un système déterministe en principe n'est pas toujours prévisible en pratique, car on ne connaît jamais toutes les causes. L'objectif réaliste est de **réduire l'incertitude** en identifiant les causes qui pèsent le plus. C'est le rôle de la liste de causes et de conséquences (section 7).

### 1.4 Ordre de construction **[A]**

Déterminer directement une méthode d'analyse serait trop complexe et probablement mal structuré. L'ordre retenu : d'abord déterminer les indicateurs importants pour comprendre une équipe (section 5), puis voir comment les utiliser (sections 2 à 4).

---

## 2. L'entonnoir décisionnel

### 2.1 Les quatre étapes **[A]**

| Étape | Nom | Action | Objectif |
|---|---|---|---|
| 1 | Le socle mathématique (l'ancre) | Noter la « puissance » brute des deux équipes sur les 6 derniers matchs (victoires, volume de tirs, buts attendus) | Définir le favori théorique de façon objective (ex. « A est 1,5 fois plus forte que B ») |
| 2 | Le filtre historique (le face-à-face) | Lister les scores et la physionomie des 5 dernières confrontations directes | Détecter un clash des styles : B est-elle la bête noire de A ? Sa défense annule-t-elle l'attaque de A malgré la forme ? |
| 3 | L'érosion contextuelle (le terrain) | Ajuster la puissance de l'étape 1 selon les conditions du jour | Retirer de la force (fatigue, écart de repos de 72 h, absence d'un joueur clé du milieu) ou en ajouter (météo, arbitre favorisant un jeu agressif) |
| 4 | L'indice psychologique | Qualifier motivation et pression (maintien, derby, crise interne) | Savoir si l'équipe compense par l'engagement ou risque de s'effondrer au premier but encaissé |

L'entonnoir est la version simplifiée et verbalisable d'une pratique plus large : les méthodes d'origine étaient plus longues et gardées en tête (voir 4.3).

### 2.2 Étape 5 : la confrontation au marché **[D]**

| Étape | Nom | Action | Objectif |
|---|---|---|---|
| 5 | La valeur | Comparer la conclusion de l'analyse avec les cotes | Trouver une erreur de prix. Si l'analyse prévoit un match fermé et stérile et que le marché anticipe une victoire facile et prolifique du favori, l'écart est un angle d'attaque |

**Règle du double aveugle.** L'analyse conclut avant de regarder les cotes. Un analyste qui voit « favori à 1,40 » risque d'ajuster son raisonnement au marché (biais d'ancrage). Les cotes n'entrent qu'à l'étape 5.

### 2.3 Calcul de la valeur **[D]**

| Notion | Formule | Exemple |
|---|---|---|
| Probabilité implicite d'une cote | 1 / cote | Cote 1,80 → 55,6 % |
| Cote juste de l'analyse | 1 / probabilité estimée | 40 % → 2,50 |
| Valeur espérée | probabilité × cote − 1 | 60 % × 2,14 − 1 = +28,4 % |

Deux réserves **[P]** : la probabilité de l'analyse doit être calibrée, sinon la « valeur » est une illusion. Les probabilités implicites brutes incluent la marge du bookmaker, qu'il faut retirer pour une comparaison juste.

---

## 3. La fiche d'analyse manuelle en quatre zones **[D]**

Méthode « papier » : une feuille blanche divisée en quatre zones, qui reprend l'entonnoir sous forme de tâches concrètes.

### 3.1 Zone 1 : data et variance (« le détecteur de mensonge »)

| Élément | Contenu |
|---|---|
| Matchs étudiés | 5 derniers matchs de l'équipe à domicile et 5 derniers de l'équipe à l'extérieur |
| Colonnes | Match, score réel, xG (occasions créées), xGA (occasions concédées) |
| Calcul du delta | Buts marqués moins xG. Exemple : 10 buts marqués pour 6,0 xG = delta de +4, sur-réussite massive, non durable |
| Intensité (PPDA) | « Pressing haut » (PPDA < 10) ou « attentiste » (PPDA > 15). Seuils cités par le document, sans source |
| Verdict de zone | Une équipe peut paraître forte par ses scores alors que les chiffres montrent beaucoup de réussite ; l'autre peut être solide mais malchanceuse |

### 3.2 Zone 2 : tactique et match-up (« le tableau noir »)

- Noter les formations (ex. 4-2-3-1 contre 4-4-2 ou 3-4-3).
- Se demander : **où est l'espace ?** Si une équipe joue une possession haute avec une ligne défensive à 40 m, l'espace est dans son dos. Qui est l'attaquant adverse : rapide ou lent ?
- Règle citée : attaquant rapide + ligne haute adverse = danger majeur.
- Identifier le **duel clé** (le maillon faible, par exemple un latéral lent face à un ailier très rapide) et l'entourer.
- Verdict de zone : quelle équipe aura le ballon, laquelle sera exposée aux contres, que se passe-t-il si l'outsider marque en premier.

### 3.3 Zone 3 : l'avocat du diable (psychologie et contexte)

Checklist des éléments qui **invalident** l'analyse logique :

| Case à cocher | Question | Effet cité |
|---|---|---|
| L'infirmerie | Le meilleur buteur ou le gardien titulaire est-il absent ? | « −20 % de confiance » (chiffre non sourcé) |
| Le calendrier | Match épuisant il y a 3 jours ? Finale dans 3 jours ? | Risque de rotation ou de fatigue |
| La bête noire | L'historique H2H montre-t-il un blocage ? | Blocage mental possible |
| L'urgence | Qui a besoin des points ? | Une équipe en mode survie est plus dangereuse qu'une équipe de milieu de tableau |

### 3.4 Zone 4 : synthèse et prix

L'analyste ferme les yeux sur les cotes et se pose une question :

1. **Le scénario.** « Si on joue ce match 10 fois aujourd'hui… » Exemple : l'équipe A gagne 4 fois, nul 3 fois, l'équipe B gagne 3 fois.
2. **Sa cote personnelle.** 4 victoires sur 10 = 40 % → cote juste = 100 / 40 = 2,50.
3. **Le value check.** Ouvrir ensuite les cotes réelles. Cote A à 1,80 contre 2,50 estimée : pas de pari. Nul estimé à 30 % (cote 3,33) mais payé 4,00 : c'est là qu'est la valeur.

### 3.5 Gabarit récapitulatif

| 1. DATA (froid) | 2. TACTIQUE (chaud) |
|---|---|
| Delta buts – xG des deux équipes, intensité du pressing. **Tendance :** | Formations, espace, duel clé. **Clé :** |
| **3. CONTEXTE (humain)** | **4. DÉCISION** |
| Motivation, fatigue, risques (arbitre, absences). | Mon % de victoire, ma cote juste, la cote du bookmaker. **Action :** |

---

## 4. Patterns issus de l'expérience

### 4.1 Principe : la persévérance **[A]**

La méthode s'est construite par itération : chaque défaite était analysée pour comprendre ce qui avait échappé à l'analyse. Avec la répétition, des patterns récurrents sont apparus. Chaque erreur joue le rôle d'une donnée d'entraînement.

### 4.2 Patterns identifiés **[A]**

| Pattern | Description | Exemple |
|---|---|---|
| Dynamique H2H mentale | Une équipe supposée perdante sur le papier et sur la forme l'emporte à cause de l'historique entre les deux clubs. Très marqué pour certaines équipes, absent pour d'autres | Inter contre Sassuolo (étude de cas en section 9.3) |
| Effet de match-up tactique | Les systèmes de jeu en présence produisent un résultat que les statistiques ne prévoient pas | Une équipe à 0,2 but de moyenne en marque 4 : match-up tactique, effet mental et derby combinés |
| Signal caché dans un score serré | Un 1-0 au milieu de larges victoires (3-0, 6-0, 4-0) signale un problème qu'il faut comprendre en analysant le match | Une équipe en forme qui reperd 3-0 au match suivant |
| Dégradation défensive annoncée | Un score fleuve peut masquer une défense qui craque | Un 5-2 avec deux buts encaissés par le onze de départ en première mi-temps |
| Défense recomposée face à une équipe en forme | Les statistiques globales ignorent la recomposition de la ligne défensive | Match contre le 2e du championnat : 3 buts encaissés en première mi-temps, score final 2-4 alors que les statistiques annonçaient 1-0 |
| Effet de calendrier | Une confrontation tombe pendant une rotation d'effectif liée à la participation à deux grandes compétitions | (non documenté) |
| Régularités propres à un championnat ou une équipe | Certains schémas ne valent que dans un contexte précis | (à documenter) |

### 4.3 Chantiers de modélisation **[A]**

Méthodes d'origine, aujourd'hui à reconstituer et à formaliser :

- pondérer les victoires entre équipes de championnats différents pour déterminer leur niveau réel ;
- modéliser une équipe dans son ensemble ;
- mesurer l'impact du changement d'un joueur sur la puissance globale de l'équipe, ou sur la faiblesse qu'il crée.

### 4.4 Place des cotes **[A]**

La cote du marché n'est pas un verdict. Une équipe peut être jugée probable même si la cote est défavorable : l'analyse porte sur les causes du résultat, pas sur le consensus du marché. En contrepartie (étape 5), la cote sert à la fin à repérer les écarts entre l'analyse et le prix.

### 4.5 Durée de vie des patterns **[A]** (question) **[P]** (pistes)

Un pattern est lié à un contexte : un entraîneur, un noyau de joueurs, une saison. Exemple : une équipe de Fulham jouant trop défensivement face à un type d'adversaire sous un entraîneur précis, avec son attaque titulaire absente, avant de changer de jeu après le départ de l'entraîneur.

Piste : chaque pattern porte une date de création, des conditions de validité (entraîneur, joueurs clés), des conditions d'invalidation (changement d'entraîneur, mercato important) et une fiabilité qui décroît avec le temps.

---

## 5. Indicateurs et facteurs

### 5.1 Indicateurs de base **[D]** (brouillon de réflexion)

- **xG (buts attendus)** : mesure la qualité des occasions créées en attribuant une probabilité de but à chaque tir selon sa distance, son angle et le contexte. Un score peut être biaisé par la chance : une équipe peut perdre 1-0 avec 2,5 xG contre 0,5, signe d'une sous-performance ponctuelle qui ne reflète pas sa domination.
- **Tir sur contre-attaque** : le brouillon le présente comme l'un des facteurs qui distinguent le plus les vainqueurs des perdants dans des modèles de régression. Aucune source n'est donnée : à vérifier avant tout usage.
- **Delta buts – xG** : l'écart entre buts marqués et xG sur 5 matchs indique une sur-réussite ou une sous-réussite, rarement durable.

### 5.2 Indicateurs domicile / extérieur **[D]**

| Axe | Indicateurs | Lecture |
|---|---|---|
| Avantage du terrain | Taux de victoire à domicile et à l'extérieur, différence de buts moyenne | Un écart important signale un vrai avantage du terrain |
| Style de jeu | Buts marqués, tirs cadrés, passes décisives, possession selon le lieu | Révèle un jeu plus offensif ou plus prudent selon l'environnement |
| Performance défensive | Buts encaissés, tacles, interceptions, clean sheets selon le lieu | Indique une défense plus solide chez soi ou à l'extérieur |
| Adversaires | Résultats contre équipes du haut, du bas, en difficulté | Mesure la capacité d'adaptation |
| Contexte | Météo, blessures, changements de règles | Explique les écarts de performance |

Précaution : ces statistiques s'interprètent avec la forme actuelle, les styles de jeu et les confrontations directes. Une tendance (ex. 70 % de victoires à domicile contre 30 % à l'extérieur) doit être vérifiée contre tous les types d'adversaires avant d'être retenue.

### 5.3 Matrice des 21 facteurs **[D]**

Cinq couches pour passer de 4 zones à une analyse granulaire. La colonne « Remarque » signale les chiffres sans source.

| # | Couche | Facteur | Ce qu'il mesure | Remarque |
|---|---|---|---|---|
| 1 | Métriques | Field tilt | Possession dans le dernier tiers adverse (qui domine le territoire) | |
| 2 | Métriques | PPDA | Intensité du pressing (passes adverses par action défensive) | Seuils non sourcés |
| 3 | Métriques | PSxG +/− | Performance du gardien (xG après tir contre buts encaissés) | Explique certaines anomalies de score |
| 4 | Métriques | Zone 14 / deep completions | Créativité réelle (passes réussies devant la surface) | Disponibilité des données à vérifier |
| 5 | Métriques | npxG (par tir) | Qualité des occasions hors penalty | « xG par tir < 0,10 = stérilité » : règle tirée d'un seul match |
| 6 | Tactique | Largeur du bloc | Espaces laissés sur les côtés | |
| 7 | Tactique | Hauteur de la ligne défensive | Vulnérabilité en profondeur face à des attaquants rapides | |
| 8 | Tactique | Coups de pied arrêtés | % de buts marqués et concédés sur CPA, taille moyenne contre qualité des tireurs | « 30 % des buts » cité, non sourcé |
| 9 | Tactique | Dépendance aux joueurs clés | Chute du xG si un joueur est absent ou muselé | Indice d'impact à définir |
| 10 | Tactique | Timing des remplacements | Minute moyenne des changements | Utile pour les buts en fin de match |
| 11 | Environnement | Arbitre | Cartons par match, tolérance aux contacts | Un 22e facteur est proposé : la corrélation entre l'arbitre et le style de jeu |
| 12 | Environnement | Météo « active » | Vent fort (> 30 km/h cité), pluie | |
| 13 | Environnement | Voyage et récupération | Kilomètres, heures de repos depuis le dernier match | Seuil de 120 h cité, non sourcé |
| 14 | Environnement | État de la pelouse | Hybride rapide ou naturelle dégradée | |
| 15 | Psychologie | Nouvel entraîneur | Effet d'un changement de coach | « +15 % sur 3 matchs » cité, non vérifié |
| 16 | Psychologie | Situation contractuelle | Rumeurs de départ de joueurs clés | |
| 17 | Psychologie | Rivalité historique | Derby : annule souvent les écarts techniques, hausse des cartons | |
| 18 | Psychologie | Look-ahead spot | Match mineur juste avant un match majeur | |
| 19 | Marché | Mouvements de ligne | Cote d'ouverture contre cote actuelle | |
| 20 | Marché | Public contre sharp | Répartition des mises par issue | Données rarement publiques : à confirmer |
| 21 | Marché | Limites de mises | Confiance du bookmaker | Idem |

Les facteurs 15 à 18 sont reformulés dans les schémas de données : série de méforme (jours depuis la dernière victoire), stabilité de l'entraîneur, type de motivation, look-ahead spot.

### 5.4 Force brute et contexte **[D]**

- La force statistique de base (xG, field tilt, qualité des joueurs) se mesure assez bien. Le document affirme « une précision de 95 % » : chiffre sans source.
- Cet écart de force n'est pas figé : il s'érode ou s'amplifie selon les facteurs (usure, style de blocage de l'outsider). Il devient une **variable ajustable**.
- Question à poser pour chaque match : « la force de l'un peut-elle s'exprimer contre l'autre aujourd'hui ? »
- Exemple du document, illustratif et non sourcé : un écart de 1,5 ramené à 1,05 après correction du lieu et du repos.
- Règle tirée du cas Wolves–Chelsea : **le contexte affine le score, il ne remplace pas la force brute.** Un modèle statistique pur peut servir d'ancre (voir 10.4).

### 5.5 Le 22e facteur proposé **[D]**

Corrélation entre le style de l'arbitre et le style de jeu des équipes : un arbitre qui siffle beaucoup pénalise une équipe basée sur l'impact physique ; un arbitre qui laisse jouer expose une équipe fatiguée à des fautes non sifflées.

---

## 6. Analyse du match en confrontations directes **[D]**

### 6.1 Pourquoi un bloc dédié

Un historique de scores ne suffit pas : il faut savoir **pourquoi** chaque score s'est produit et si les conditions sont réunies aujourd'hui. Pour chacune des 5 dernières confrontations, noter : le score, le lieu, ce qui était attendu, ce qui est arrivé, la condition clé (absence, repos, météo).

### 6.2 Test de reproductibilité (méthode de l'historien)

| Étape | Question |
|---|---|
| A | Quel est l'écart de force statistique actuel ? |
| B | L'écart a-t-il déjà « menti » par le passé dans ce duel ? |
| C | Les conditions de ces matchs sont-elles réunies aujourd'hui (blessures, repos, météo, système tactique) ? |

Exemple du document : un 2-6 passé ne vaut pas règle si la défense a resserré son dispositif depuis. Autre usage : une équipe qui gagne les 3 derniers duels grâce aux coups de pied arrêtés doit être revérifiée sur ce point.

### 6.3 Biais à éviter **[D]**

Le **biais de récence** (regarder seulement les derniers matchs de chaque équipe séparément) est corrigé par la mémoire du match-up : une équipe en forme peut buter sur son adversaire historique si celui-ci a un système qui la bloque.

---

## 7. Analyse inversée et liste cause-conséquence

### 7.1 Principe **[A]**

Au lieu d'appliquer une méthode d'analyse figée, une **liste de causes et de conséquences** est appliquée à chaque analyse de déduction. À chaque match, la liste grandit et s'affine, par itérations. Pour la construire, on procède par **analyse inversée** :

1. Analyser un match.
2. Comparer avec le résultat réel.
3. Chercher pourquoi ce résultat s'est produit et ce qui a été manqué.
4. En tirer les enseignements significatifs.
5. Les ajouter à la liste, qui sert à l'analyse suivante.

### 7.2 Boucle d'itération **[A]**

| Phase | Contenu |
|---|---|
| Avant le match | Analyse avec la liste en vigueur, puis prédiction (score exact, mi-temps / fin) |
| Après le match | Comparaison avec le résultat réel |
| Post-mortem | Pourquoi ce résultat ? Qu'est-ce qui a été manqué ? |
| Extraction | Les enseignements significatifs deviennent des entrées cause-conséquence |
| Mise à jour | La liste s'enrichit et s'affine, puis resservira |

### 7.3 Structure d'une entrée **[P]**

| Champ | Rôle |
|---|---|
| Cause | Condition observée |
| Conséquence | Effet attendu |
| Périmètre | Championnat, équipe ou entraîneur concernés |
| Date de création | Gestion de l'ancienneté |
| Observations / confirmations | Nombre de vérifications et de contradictions |
| Conditions d'invalidation | Ce qui rend l'entrée obsolète |
| Statut | Hypothèse, validée ou expirée |

Un exemple figure en annexe B.

---

## 8. Garde-fous méthodologiques

### 8.1 Risques et parades **[P]**

| Risque | Pourquoi c'est un problème | Parade |
|---|---|---|
| Biais rétrospectif | Après coup, on trouve presque toujours une explication plausible | Figer et horodater chaque prédiction avant le match |
| Simulation « à l'aveugle » contaminée | Une analyse « avant match » rédigée après le résultat peut utiliser des données d'après match (cas Metz–Lille, 9.1) | N'accepter comme test que des prédictions réellement antérieures au match |
| Règle tirée d'un seul cas | Une règle née d'un match unique peut être du bruit | Statut « hypothèse » jusqu'à un nombre minimal de confirmations |
| Explications sur mesure | Chaque match peut recevoir sa théorie | Entrée validée seulement après confirmation sur de nouveaux matchs |
| Surajustement | La liste épouse l'échantillon passé | Séparer les matchs qui construisent la liste de ceux qui la testent |
| Récit contre données | Un récit séduisant (« bête noire », « fatigue ») peut contredire les données fournies (cas Wolves–Chelsea, 9.2) | Toute affirmation historique est vérifiée dans les données des confrontations avant usage |
| Chiffres non sourcés | Des pourcentages cités sans source sont codés comme des lois | Chaque paramètre numérique porte une source ou le statut « hypothèse » |
| Réussite due au hasard | Sur peu de pronostics, quelques gains à cote élevée ne prouvent rien | Mesure sur plusieurs centaines de matchs, comparée au hasard et aux cotes de clôture |
| Ancrage sur le marché | Les cotes influencent l'analyse | Double aveugle (étape 2.2) |
| Entrées obsolètes | Un pattern survit au départ d'un entraîneur ou à la refonte d'un effectif | Conditions d'invalidation et décroissance de la fiabilité |

### 8.2 Tension entre force brute et contexte **[D]** **[P]**

Le document de travail tire de Wolves–Chelsea la règle « le contexte affine, il n'inverse pas la force brute », avec une alerte si l'analyse contextuelle s'écarte de plus de 20 % de l'index de base. Ce seuil vient d'un seul match. L'étude de cas Inter–Sassuolo (9.3) montre les deux faces : le favori de la force brute n'a pas perdu dans 10 matchs sur 15, mais les 5 défaites sont précisément les cas où le contexte aurait dû parler. Le rôle du système est de repérer lesquels, ce que seul un backtest peut valider.

---

## 9. Cas d'étude et retours d'expérience

### 9.1 Metz 0-0 Lille (6 février 2026) **[D]**

| Élément | Contenu rapporté par le document |
|---|---|
| Cotes | Metz 6,40, nul 4,45, Lille 1,49 |
| Résultat | 0-0 |
| Statistiques du match | Lille : 16 tirs, 2 cadrés, 1,65 xG contre 0,63 pour Metz ; Metz : 2 grosses occasions contre 1 |
| Contexte | Lille sans victoire en 2026 ; Metz en lutte pour le maintien |
| Thèse produite | Cote de Lille « empoisonnée » ; valeur sur Metz ou nul |
| Règles proposées | Veto sur la victoire sèche d'un favori à cote inférieure à 1,50 après 3 matchs sans victoire ; méfiance quand le xG par tir est inférieur à 0,10 |

**Limite importante.** Cette analyse « avant match » a été demandée après le résultat. Elle utilise des données d'après match (16 tirs pour 2 cadrés, but refusé). Elle ne peut pas servir de preuve, et les deux règles qui en découlent sont des hypothèses issues d'un seul cas.

### 9.2 Wolves 0-1 Chelsea (7 février 2026) **[D]**

| Élément | Contenu rapporté par le document |
|---|---|
| Prédiction du système | « Match sec » : 0-0, 1-0 ou 1-1 ; value sur le nul à 3,60 ; score 0-1 ou 1-1 |
| Résultat | Chelsea 1-0 (0-1), d'après le document |
| Modèle statistique (ancre) | Victoire de Chelsea 1-3 prévue |
| Arguments du système | Repos de 96 h contre 168 h, bloc bas compact, Wolves sans but sur 3 matchs, hausse de la cote de Chelsea de 1,70 à 1,85 |
| Point faible | Le système a affirmé des rencontres « historiquement fermées » au Molineux, alors que l'historique fourni donnait 29 buts en 6 confrontations (moyenne de 4,8 par match) et que le JSON indiquait 4 victoires de Chelsea en 4 contre Wolves |

Enseignements retenus par le document : l'historique doit être vérifié dans les données, pas rappelé de mémoire ; le contexte ne doit pas faire oublier l'écart de force ; une ancre statistique doit figurer en tête de l'analyse. Le seul pari « Under 3,0 » correspondait au résultat, mais un cas ne suffit pas à valider ou à invalider la méthode.

### 9.3 Bournemouth – Aston Villa et Fiorentina – Torino (simulations) **[D]**

Deux simulations du système sur des matchs du 7 février 2026. Les résultats réels ne figurent pas dans le document : elles servent d'exemples de format, pas de test.

| Match | Éléments marquants du rapport | Conclusion produite |
|---|---|---|
| Fiorentina – Torino | Écart de repos de 168 h contre 72 h pour Torino ; vestiaire de la Fiorentina jugé « toxique », Torino soudé malgré plus de 12 absents ; cote de la Fiorentina à 1,95 | Fiorentina ou nul et moins de 2,5 buts ; score 1-0 ou 0-0 ; confiance 6,5 sur 10 |
| Bournemouth – Aston Villa | Gardien de Villa en forte sur-performance (PSxG +7,9) ; milieu de Villa décimé ; cote de Bournemouth passée de 2,80 à 2,25 | Probabilités 48 % / 27 % / 25 % ; Bournemouth (remboursé si nul) à 1,65 ; score 2-1 ou 2-0 ; Villa vu comme un piège malgré sa 3e place |

### 9.4 Inter – Sassuolo : 15 dernières confrontations de Serie A **[R]**

Étude des 15 derniers matchs de championnat (du 12 mai 2018 au 8 février 2026). Un match amical de décembre 2022 (Sassuolo 0-1 Inter) est exclu.

#### 9.4.1 Les matchs, le favori et ses raisons

| # | Date | Match (domicile en premier) | Score | Favori | Cotes (Inter / nul / Sassuolo) ou lignes | Contexte |
|---|---|---|---|---|---|---|
| 1 | 08/02/2026 | Sassuolo – Inter | 0-5 | Inter | Inter −215, Sassuolo +625 (ligne US) | Inter leader, invaincu en 11 matchs et 7 victoires de suite à l'extérieur ; Sassuolo 9e (38 pts) |
| 2 | 21/09/2025 | Inter – Sassuolo | 2-1 | Inter | 1,30 / 5,80 / 10,5 | Inter devait réagir après un faux pas ; Sassuolo 14e |
| 3 | 04/05/2024 | Sassuolo – Inter | 1-0 | Inter | 1,50 / 4,40 / 6,00 | Inter déjà champion ; Sassuolo 19e, 1 victoire sur 15 |
| 4 | 27/09/2023 | Inter – Sassuolo | 1-2 | Inter | −294 / – / +680 (ligne US) | Inter 5 victoires en 5, en tête ; Sassuolo irrégulier mais vainqueur de la Juventus la fois d'avant |
| 5 | 13/05/2023 | Inter – Sassuolo | 4-2 | Inter | Inter −254 (cote Sassuolo non trouvée) | Inter 5 victoires de suite ; Sassuolo 14e |
| 6 | 08/10/2022 | Sassuolo – Inter | 1-2 | Inter (bookmakers) | 1,73 / 4,15 / 4,30 | Les deux équipes à 12 pts ; Inter sortait d'une victoire contre le Barça après 2 défaites en championnat |
| 7 | 20/02/2022 | Inter – Sassuolo | 0-2 | Inter | −350 / – / +950 (ligne US) | Inter 2e, Sassuolo 11e ; Inter sans Brozovic et Bastoni (suspendus), Vecino, Gosens et Correa (blessés) |
| 8 | 02/10/2021 | Sassuolo – Inter | 1-2 | Inter | 1,65 / 4,40 / 4,75 | Inter champion en titre, invaincu, meilleure attaque ; Sassuolo 12e |
| 9 | 07/04/2021 | Inter – Sassuolo | 2-1 | Inter (déduit) | non trouvées | Inter leader, jusqu'à 11 pts d'avance possibles ; Sassuolo touché par blessures et Covid |
| 10 | 28/11/2020 | Sassuolo – Inter | 0-3 | Inter (bookmakers) | chiffres non trouvés | Sassuolo 2e, 5 victoires et 3 nuls ; Inter sortait d'une défaite 0-2 contre le Real Madrid |
| 11 | 24/06/2020 | Inter – Sassuolo | 3-3 | Inter (déduit) | non trouvées | Inter invaincu en 9 matchs à domicile ; Sassuolo sans point depuis la reprise, après un 4-1 contre l'Atalanta |
| 12 | 20/10/2019 | Sassuolo – Inter | 3-4 | Inter (déduit) | non trouvées | Inter sur 3 victoires à l'extérieur, mais après 2 défaites (Barça, Juventus) ; sans victoire contre Sassuolo depuis décembre 2016 |
| 13 | 19/01/2019 | Inter – Sassuolo | 0-0 | Inter (déduit) | non trouvées | Inter 3e face à un Sassuolo affaibli, 11e |
| 14 | 19/08/2018 | Sassuolo – Inter | 1-0 | Inter | 1,75 / – / 5,75 | Première journée ; Inter 4e la saison précédente, Sassuolo 11e |
| 15 | 12/05/2018 | Inter – Sassuolo | 1-2 | Inter (déduit) | non trouvées | Inter 5e, à 2 pts du 4e, en course pour la Ligue des champions |

« Déduit » : aucune cote chiffrée retrouvée, le favori est déduit du classement et de l'enjeu. « Bookmakers » : les comparateurs de cotes donnaient l'avantage à Inter, sans chiffres retrouvés.

#### 9.4.2 Bilan

| Mesure | Valeur |
|---|---|
| Résultats sur 15 matchs | Inter 8 victoires, Sassuolo 5, nuls 2 |
| Buts | Inter 29, Sassuolo 20 |
| Au stade de Sassuolo (7 matchs) | Inter 5 victoires, Sassuolo 2 |
| À San Siro (8 matchs) | Inter 3, Sassuolo 3, nuls 2 |
| Favori (Inter) | 8 victoires, 2 nuls, 5 défaites |
| Cotes de Sassuolo pour ses 4 victoires chiffrées | de 5,75 à 10,5 |
| Écart au marché | Sur les 8 matchs où la cote de Sassuolo est connue, la somme de ses probabilités implicites (10 % à 23 % selon les matchs) donne environ 1,2 victoire attendue. Sassuolo en a gagné 4 |
| Probabilité de faire aussi bien par hasard | Environ 2 % (calcul approximatif, cotes brutes sans retrait de marge) |

Réserve : ce groupe de matchs a été examiné après coup, et les cotes viennent de sources différentes. L'écart est un indice, pas une preuve.

#### 9.4.3 L'histoire en cinq phases

| Période | Bilan | Ce que montrent les résultats |
|---|---|---|
| 2013–2015 | Inter largement devant | Inter a gagné 7-0 en septembre 2013 et en septembre 2014, deux des trois pires défaites de Sassuolo en Serie A. Sassuolo a quand même gagné 3-1 chez lui en février 2015 |
| Janv. 2016 – janv. 2019 | Sassuolo 6 V, Inter 1 V, 1 nul (8 matchs) | La série commence par une victoire à San Siro sur penalty à la 96e minute. Trois victoires à San Siro (janv. 2016, mai 2017, mai 2018) et trois à domicile. Inter est resté sans victoire contre Sassuolo de décembre 2016 à octobre 2019 |
| Oct. 2019 – oct. 2021 | Inter 4 V, 1 nul (5 matchs) | Inter reprend le dessus (4-3, 3-3, 3-0, 2-1, 2-1) |
| Fév. 2022 – mai 2024 | Sassuolo 3 V, Inter 2 V (5 matchs) | Sassuolo gagne deux fois à San Siro (0-2, 1-2) et 1-0 chez lui |
| 2025/26 | Inter 2 V | Aucun match en 2024/25 (Sassuolo jouait en Serie B, à ma connaissance). Au retour : 2-1, puis 0-5 (xG 2,57 contre 0,78, tirs 23 contre 7) |

Avant juin 2020, un aperçu de presse relevait que Sassuolo avait gagné 7 de ses 13 matchs de championnat contre Inter depuis 2013 (54 %), un taux que seule la Juventus faisait pire à Inter.

#### 9.4.4 Contexte des cinq surprises (hypothèses à tester)

| Match | Contexte côté Inter | Contexte côté Sassuolo |
|---|---|---|
| 12/05/2018 | Enjeu maximal : course à la Ligue des champions | Mi-tableau |
| 19/08/2018 | Première journée de la saison | Penalty décisif |
| 20/02/2022 | Cinq absents dont deux suspendus | 11e |
| 27/09/2023 | Cinq victoires de suite | Venait de battre la Juventus |
| 04/05/2024 | Déjà champion | 19e, menacé de relégation |

Plusieurs cas montrent un écart d'enjeu ou de disponibilité (étapes 3 et 4 de l'entonnoir). Le match 10 (28/11/2020) montre l'inverse : la forme (étape 1) favorisait Sassuolo, 2e et invaincu, alors que le marché et le résultat ont donné raison à Inter.

#### 9.4.5 Lecture pour la méthode

- La « bête noire » Sassuolo est visible sur deux fenêtres (2016–2019 et 2022–2024), pas sur l'ensemble de la période ni sur les deux derniers matchs.
- Un historique agrégé mélangerait des périodes très différentes : le pattern a une durée de vie (voir 4.5).
- Les résultats ne disent pas pourquoi. L'explication (mentale, tactique, liée aux effectifs) reste une hypothèse. Exemple de rotation d'effectif : un attaquant de Sassuolo, 96 matchs entre 2015 et 2018, est ensuite passé à Inter.

### 9.5 Entrées candidates (non validées) **[P]**

| Id | Cause | Conséquence attendue | Origine | Observations | Statut |
|---|---|---|---|---|---|
| CC-001 | Favori à cote inférieure à 1,50, sur 3 matchs sans victoire ou plus | Victoire sèche moins probable | Metz–Lille | 1 | Hypothèse |
| CC-002 | Grand écart de force statistique entre les deux équipes | Le contexte ralentit le favori sans inverser le résultat | Wolves–Chelsea | 1 | Hypothèse |
| CC-003 | Sassuolo reçoit ou rend visite à Inter | Surperformance de Sassuolo par rapport aux cotes sur 2016–2019 et 2022–2024 | Inter–Sassuolo | 15 | Observation datée, validité liée aux effectifs et entraîneurs |
| CC-004 | Enjeu asymétrique (favori sans enjeu, outsider menacé) ou favori diminué par les absences | Risque de surprise accru | Inter–Sassuolo (3 des 5 surprises) | 5 | Hypothèse |

---

# PARTIE II : SYSTÈME INFORMATIQUE

## 10. Principes du système

### 10.1 Objectif et livrable **[A]** **[D]**

L'outil automatise la partie I. Il vise un **score exact** et un résultat **mi-temps / fin de match**, avec une explication.

| Élément du livrable | Contenu |
|---|---|
| Prédiction | Score exact, résultat mi-temps / fin de match |
| Explication | Scénario du match et raisons (facteurs actifs, signaux d'alerte) |
| Pièges identifiés | Risques de variance, anomalies, favori fragile |
| Confiance | Indice de confiance et probabilités 1 / N / 2 |
| Paris (optionnel, après fusion avec le marché) | Pari sûr, pari de valeur, pari à risque |

Exemple de format de rapport du document : **thèse** (ce que le marché surestime ou sous-estime), **piège** (le pari du public), **value** (le pari recommandé), **scénario probable**, **score prédit**.

### 10.2 Principe de séparation **[D]**

L'outil est un **double aveugle** : deux branches qui tournent en parallèle sans communiquer et ne se rejoignent qu'à la fin (section 12).

### 10.3 Règles de conception des données **[D]**

- **Symétrie totale :** chaque facteur est documenté pour les deux équipes.
- **Champ vide obligatoire :** une valeur `null` oblige l'agent de collecte à trouver l'information ou à signaler son absence, au lieu de l'inventer.
- **Faits, pas conclusions :** les données collectées contiennent des observations (ex. « 3 défaites de suite »), pas des alertes ou des opinions. L'interprétation est le travail des agents.
- **Ordre chronologique :** pour les 5 derniers matchs, la séquence 1 est le plus récent, la séquence 5 le plus ancien. L'ordre permet de voir la dégradation ou l'amélioration (3 clean sheets puis 1 but encaissé puis 3 buts n'est pas la même dynamique que l'inverse, à moyenne égale).
- **Une source par champ** **[P]** : chaque champ garde sa source. Sans source fiable, il reste vide.

### 10.4 Ancre statistique externe **[D]**

Un modèle statistique pur sert d'ancre pour l'étape 1. La description ci-dessous vient du document et n'a pas été vérifiée auprès du site concerné.

| Élément | Contenu |
|---|---|
| Forme actuelle | Calculée sur les 6 derniers matchs |
| Puissance (power) | Calculée séparément à domicile et à l'extérieur |
| Index | Environ 2 × la différence de buts prédite (+3,0 = victoire à domicile de 1,5 but d'écart) |
| Sorties | Probabilités 1 / N / 2, score le plus probable, conseil de pari |
| Limites déclarées | Ignore blessures, suspensions, météo, motivation, changement d'entraîneur, fatigue et déplacements |
| Prérequis | Au moins 6 matchs joués dans la saison, dont 3 à domicile et 3 à l'extérieur |

---

## 11. Correspondance méthodologie → système

| Élément de la méthodologie | Module du système | Données utilisées | Sortie |
|---|---|---|---|
| Étape 1 : ancre / zone 1 | Ancre statistique et unité métriques | D0, D4 | Force de base, delta buts – xG |
| Étape 2 : H2H / section 6 | Historien dynamique | D5, D1, D2 | Test de reproductibilité, clash des styles |
| Étape 3 : érosion contextuelle / zone 2 | Unités tactique et environnement | D1, D4 | Ajustements de force |
| Étape 4 : indice psychologique / zone 3 | Unité psychologie | D2, D3 | Indice psychologique, série de méforme |
| Zone 3 : avocat du diable | Avocat du diable et expert variance | Sorties des unités | Alertes, vetos, risque de variance |
| Zone 4 : synthèse | Orchestrateur | Tout, hors cotes | Probabilités, scénario, score |
| Étape 5 : marché | Branche marché et value hunter | Cotes | Écart analyse / prix, paris |
| Analyse inversée (section 7) | Post-mortem, extracteur, critique | Prédiction figée + résultat | Liste cause-conséquence |

---

## 12. Pipeline en double aveugle **[D]**

### 12.1 Les deux branches

| Branche | Contenu | Connaît les cotes ? |
|---|---|---|
| A : analyse pure | Collecte → analyse par couches de facteurs → critiques → orchestrateur → verdict (probabilités, scénario, score) | Non |
| B : marché | Collecte des cotes (1X2, double chance, buts) | — |
| Fusion | Value hunter : compare la probabilité de la branche A aux cotes de la branche B | Oui, à la fin seulement |

### 12.2 Déroulement complet

| Étape | Action |
|---|---|
| 1. Commande | Un match est demandé (ex. « Stuttgart – Fribourg ») ; un dispatcher crée deux dossiers vides (sportif et financier) |
| 2. Travail en parallèle | Branche A : collecte → unités d'analyse. Branche B : collecte des cotes. Les deux ne communiquent pas |
| 3. Critique | L'avocat du diable attaque le scénario du favori ; l'expert variance vérifie la finition et le gardien |
| 4. Synthèse | L'orchestrateur ramasse les avis contradictoires et sort une probabilité (ex. 45 % de victoire) |
| 5. Fusion | Le value hunter compare la probabilité calculée et la cote (cote 1,80 = 55 % implicites ; probabilité calculée 45 % = mauvaise affaire ; la valeur est sur le nul ou l'outsider) |
| 6. Livrable | Rapport final : thèse, piège, value, scénario, score |

### 12.3 Exécution parallèle **[D]**

Deux fils lancés en même temps (analyse et cotes), un point de synchronisation (attendre que les deux aient fini), puis l'agent final. La collecte de cotes ne doit pas ralentir le flux d'analyse.

---

## 13. Modules et agents

Les agents sont définis par **couches de facteurs**, pas par type de fichier **[D]**.

| Module | Mission | Données | Noms dans le document |
|---|---|---|---|
| Ancre statistique | Fournit la force de base (index, puissance, forme) | D0 | Statistical Anchor |
| Unité métriques (F1-F5) | Qualité réelle du jeu : domination territoriale ou possession stérile ; npxG par tir en progrès ou en déclin | D1, D4 | Metrician |
| Unité tactique (F6-F10) | Clash des systèmes ; minutes où une défense craque ; impact historique des remplacements | D1, D4 | Tactician, Set-Piece Specialist |
| Unité environnement (F11-F14) | Usure biologique : un arbitre sévère contre une équipe épuisée par 3 matchs en 7 jours | D1, D4 | Physiologist |
| Unité psychologie (F15-F18) | Série de méforme : technique ou crise de confiance profonde ? | D2, D3 | Psych, Contextualist |
| Unité marché (F19-F21) | Distinguer un piège (argent du public) d'une information d'initié (sharp money) | D1 (partie marché) | Market Signal Analyst |
| Historien dynamique | Compare les conditions des 5 derniers duels à celles du jour (section 6) | D5, D1, D2 | Dynamic Historian |
| Avocat du diable | Cherche la faille structurelle du scénario du favori | Sorties des unités | Devil's Advocate |
| Expert variance | Alerte si la finition ou le gardien s'écarte de la norme (xG, PSxG) | D1, D4 | X-Factor |
| Orchestrateur | Synthétise, rédige le scénario, donne probabilités et score | Tout, hors cotes | Orchestrator |
| Value hunter | Compare probabilité calculée et cotes, propose les paris | Verdict + branche B | Value Hunter |
| Post-mortem **[P]** | Compare prédiction et résultat, cherche ce qui a été manqué | Prédiction figée + résultat | |
| Extracteur **[P]** | Transforme le post-mortem en entrées cause-conséquence candidates | Post-mortem | |
| Critique **[P]** | Remet en cause chaque entrée candidate avant intégration | Liste cause-conséquence | |

### 13.1 Règles propres à certains agents

| Agent | Règle | Statut |
|---|---|---|
| Avocat du diable | Veto sur la victoire sèche d'un favori à cote inférieure à 1,50 sur 3 matchs sans victoire ou plus ; proposer double chance outsider ou moins de 2,5 buts | Hypothèse issue d'un seul match (9.1) |
| Métriques | Si une équipe de possession a moins de 0,10 xG par tir sur ses derniers matchs, elle est jugée stérile et le pari « moins de buts » est favorisé | Hypothèse issue d'un seul match (9.1) |
| Orchestrateur | Alerte « risque de variance » si l'analyse contextuelle s'écarte de plus de 20 % de l'index de base | Seuil issu d'un seul match (8.2) |

### 13.2 Prompt de l'ancre statistique **[D]**

> « Tu es un expert en extraction de données statistiques pures. Ta mission est de fournir la base mathématique brute sans aucune interprétation humaine. Tu dois extraire : 1. L'INDEX : valeur numérique. 2. Le Power Split : Home Power contre Away Power. 3. Le Score Prédit : la sortie brute de l'algorithme. 4. Les Probabilités : %1 / %0 / %2. Règle d'or : tu ignores tout facteur subjectif. Tu es l'ancre qui rappelle à l'orchestrateur que, statistiquement, une équipe est X fois plus forte qu'une autre sur les 6 derniers matchs. »

### 13.3 Logique du value hunter **[D]**

1. Récupérer le verdict de l'orchestrateur (ex. « Stuttgart gagne dans 60 % des cas »).
2. Récupérer les cotes de la branche marché (ex. 2,14).
3. Calculer la valeur : probabilité × cote − 1 (section 2.3).
4. Générer la liste de paris : sécurisé, modéré, risqué.

---

## 14. Chaîne de raisonnement de l'orchestrateur

### 14.1 Version avec ancre statistique **[D]**

| Phase | Action | Exemple du document |
|---|---|---|
| 1. Ancre | Extraire l'index de l'ancre | Index −2,55 (Aston Villa favori à l'extérieur) |
| 2. Contrôle de validité | Vérifier si les « limites déclarées » de l'ancre sont actives | Absences majeures non vues ? Fatigue de déplacement ? |
| 3. Ajustement dynamique | Appliquer un coefficient de réduction selon les failles détectées | L'index passe de −2,55 à −0,50 si fatigue et blessures pèsent lourd |

L'orchestrateur raisonne par **différentiel** : « l'ancre prévoit X, la fatigue retire Y, l'avantage reste au favori mais la marge est trop faible pour parier sur un score large. » Exemple de tableau de fusion (illustratif) :

| Source | Métrique | Valeur | Interprétation |
|---|---|---|---|
| Ancre | Index | −2,55 | Villa doit gagner d'environ 1,2 but d'écart |
| Agent tactique | Absences | Critique | 3 titulaires du milieu absents (l'ancre ne le sait pas) |
| Agent historique | H2H | Traquenard | Villa ne gagne que 30 % de ses duels à Molineux |
| Orchestrateur | Verdict | Match sec / X2 | La victoire de Villa n'est pas contredite, le score 1-3 est invalidé |

### 14.2 Phases de croisement des données **[D]**

| Phase | Action |
|---|---|
| Corrélation | « Le facteur 15 (méforme) est actif ; le marché l'avait-il déjà intégré lors des deux matchs précédents (D3) ? » |
| Contradiction | « Le D4 montre 60 % de possession, mais le D3 indique que l'équipe a perdu à chaque fois contre des blocs bas : la possession n'est pas un avantage ici. » |
| Synthèse du déroulement | « Remplacements tardifs (F10) + faible repos (F13) : effondrement physique probable entre la 70e et la 90e minute. » |

### 14.3 Simulation du déroulement du match **[D]** **[P]**

Découper le match en 6 segments de 15 minutes pour estimer **quand** un événement est probable (ex. une équipe aux jambes lourdes qui baisse d'intensité entre la 60e et la 75e). Les pourcentages donnés en exemple dans le document (+18 % de probabilité de but, −25 % de pressing) sont illustratifs et sans source. Le même cadre sert à repérer une fenêtre d'entrée pour un pari en direct.

---

## 15. Contrats de données

### 15.1 Les six blocs **[D]**

La numérotation est normalisée ici : elle varie selon les passages du document de travail. Les schémas vides sont en annexe A.

| Bloc | Contenu | Nature | Destinataires |
|---|---|---|---|
| D0 | Ancre statistique : index, puissance domicile / extérieur, score prédit, probabilités | État | Ancre, orchestrateur |
| D1 | Instantané des 21 facteurs, symétrique, + observables bruts par équipe | État | Toutes les unités (sauf la partie marché) |
| D2 | Intelligence sémantique : atmosphère du vestiaire, presse, narratifs tactiques, mercato, public | État (texte) | Unité psychologie, historien |
| D3 | Narration des 5 derniers matchs de chaque équipe : attentes du marché, réalité, angle mort | Flux | Unité psychologie |
| D4 | Statistiques détaillées des 5 derniers matchs (buts, cartons, remplacements, xG mi-temps / fin) + moyennes sur 10 matchs et selon le lieu | Flux | Unités métriques, tactique, environnement |
| D5 | Les 5 dernières confrontations directes, avec conditions, attentes et réalité | Flux | Historien |

### 15.2 Pourquoi séparer état et flux **[D]**

D1 et D2 décrivent le match à venir (état). D3, D4 et D5 décrivent des séries (flux). Les séparer évite de surcharger l'orchestrateur et permet de ne charger l'historique que si le match présente un risque élevé. D3 compare, pour chaque match passé, ce que le marché attendait et ce qui s'est passé, pour détecter une surévaluation ou une sous-évaluation chroniques.

### 15.3 Cloisonnement du marché **[D]** **[P]**

Le bloc marché de D1 (facteurs 19 à 21) alimente la seule branche B. Il n'est pas transmis aux unités d'analyse (double aveugle). Les cotes passées contenues dans D3 décrivent l'histoire du marché, pas le match du jour.

---

## 16. Pistes techniques **[D]**

| Sujet | Piste évoquée | Statut |
|---|---|---|
| Langage et exécution | Python, exécution asynchrone pour les deux branches en parallèle | Retenu pour l'outil (Python) |
| Collecte de cotes | API ou navigateur automatisé (Selenium), page de bookmaker ou image | Évoqué |
| Sources de données évoquées | FBref, SofaScore / WhoScored, Transfermarkt, API météo, bases d'arbitres | Évoqué, disponibilité à vérifier |
| Orchestration | Modèle de langage orchestrateur ; cadres d'agents (LangChain, CrewAI, n8n) | Évoqué |
| Environnement de développement | IDE à agents (Google Antigravity), prompt maître en annexe C | Évoqué |
| Diffusion | Envoi des analyses sur une messagerie | Évoqué |
| Codes coupon | Génération de codes de pari par panier automatisé : complexe, propre à chaque bookmaker, jugé confort ultérieur | Hors cœur du système |

---

## 17. État d'avancement et feuille de route

### 17.1 État actuel **[A]**

- Outil développé en Python.
- Interface en terminal (TUI) réalisée.
- Logique métier partiellement implémentée.
- Reprise du travail d'analyse après la période d'examens.

### 17.2 Feuille de route **[P]**

| Ordre | Étape | Livrable |
|---|---|---|
| 1 | Réactiver la pratique d'analyse (fiche manuelle, section 3) et rédiger les patterns en langage naturel, un par un | Liste de patterns (section 4.2 complétée) |
| 2 | Fixer les contrats de données (D0 à D5), avec une source et une règle de champ vide pour chaque champ | Schémas validés (annexe A) |
| 3 | Mener quelques boucles d'analyse inversée à la main, prédictions figées avant le match | Premières entrées cause-conséquence |
| 4 | Implémenter la collecte, en commençant par les facteurs aux données accessibles | Données D1 à D5 pour un match |
| 5 | Implémenter l'ancre et l'entonnoir | Score exact et mi-temps / fin avec explication |
| 6 | Évaluer par un backtest sur plusieurs centaines de matchs, contre le hasard et les cotes de clôture | Mesure de la valeur réelle du système |
| 7 | Ajouter la branche marché et le value hunter | Comparaison analyse / cotes |

---

## Annexe A. Schémas de données (vides) **[D]**

### A.1 D0 : ancre statistique

```json
{
  "ancre_statistique": {
    "index": null,
    "power": {"home": null, "away": null},
    "recent_form": {"home": null, "away": null},
    "score_predit": "",
    "probabilites_pct": {"1": null, "N": null, "2": null}
  }
}
```

### A.2 D1 : instantané des 21 facteurs

```json
{
  "match_info": {"id": "", "home_team": "", "away_team": "", "date": "", "league": "", "venue_impact": ""},
  "f1_to_f5_metrics_avancees_miroir": {
    "field_tilt_last_5": {"home": null, "away": null},
    "ppda_avg": {"home": null, "away": null},
    "psxg_delta_gk": {"home": null, "away": null},
    "zone_14_touches": {"home": null, "away": null},
    "npxg_per_shot_quality": {"home": null, "away": null},
    "expected_threat_xt": {"home": null, "away": null}
  },
  "f6_to_f10_atomisation_tactique_miroir": {
    "formation_base": {"home": "", "away": ""},
    "defensive_line_height_m": {"home": null, "away": null},
    "bloc_compactness_vertical": {"home": "", "away": ""},
    "set_piece_efficiency": {
      "scored_pct": {"home": null, "away": null},
      "conceded_pct": {"home": null, "away": null}
    },
    "key_player_availability": {
      "missing_impact_score": {"home": null, "away": null},
      "doubtful_players": {"home": [], "away": []}
    },
    "average_sub_minute": {"home": null, "away": null}
  },
  "f11_to_f14_environnement_physique": {
    "referee": {"name": "", "foul_threshold": "", "card_tendency_home_vs_away": {"h": null, "a": null}},
    "pitch_and_weather": {"wind_impact": null, "moisture_level": "", "stadium_pressure_index": null},
    "travel_fatigue": {
      "km_traveled": {"home": 0, "away": null},
      "rest_hours_since_last_match": {"home": null, "away": null}
    }
  },
  "f15_to_f18_psychologie_comparative": {
    "slump_metrics": {
      "days_since_last_win": {"home": null, "away": null},
      "consecutive_clean_sheets": {"home": null, "away": null}
    },
    "motivation_type": {"home": "", "away": ""},
    "manager_stability_score": {"home": null, "away": null},
    "look_ahead_spot": {"home": false, "away": false}
  },
  "f19_to_f21_marche_financier": {
    "odds_evolution": {
      "opening": {"h": null, "d": null, "a": null},
      "current": {"h": null, "d": null, "a": null}
    },
    "money_flow": {
      "volume_distribution_pct": {"h": null, "d": null, "a": null},
      "sharp_vs_public_divergence": ""
    }
  },
  "observables_bruts_a_remarquer": {
    "home_side": {"anomalies_detected": [], "press_quotes_significant": [], "tactical_tweaks_last_match": []},
    "away_side": {"anomalies_detected": [], "press_quotes_significant": [], "tactical_tweaks_last_match": []}
  }
}
```

Le bloc `f19_to_f21_marche_financier` appartient à la branche marché (section 15.3).

### A.3 D2 : intelligence sémantique

```json
{
  "semantic_intelligence": {
    "locker_room_atmosphere": {
      "home": {"status": "toxic/stable/euphoric", "key_conflict": "", "leadership_score": 0.0},
      "away": {"status": "", "key_conflict": "", "leadership_score": 0.0}
    },
    "press_and_media_sentiment": {
      "home_headline_trend": "", "away_headline_trend": "",
      "pressure_index_1_10": {"home": null, "away": null}
    },
    "tactical_narratives": {"expected_game_flow": "", "historical_grudge": "", "referee_narrative": ""},
    "transfer_window_impact": {"recent_departures_void": "", "new_signing_integration": ""},
    "fan_factor": {"stadium_atmosphere": "hostile/supportive/apathetic", "protest_risks": "none/potential/active"}
  }
}
```

### A.4 D3 : narration des 5 derniers matchs (séquence 1 = le plus récent)

```json
{
  "historical_narrative_sequence": {
    "home_team_history": [
      {"sequence": 1, "match_id": "", "context_pre_match": "", "reality_event": "", "market_blind_spot": "", "market_verdict": "Overestimated/Underestimated/Accurate"},
      {"sequence": 2}, {"sequence": 3}, {"sequence": 4}, {"sequence": 5}
    ],
    "away_team_history": [
      {"sequence": 1}, {"sequence": 2}, {"sequence": 3}, {"sequence": 4}, {"sequence": 5}
    ]
  }
}
```

Chaque séquence reprend les mêmes champs que la séquence 1.

### A.5 D4 : statistiques détaillées (séquence 1 = le plus récent)

```json
{
  "deep_stat_sequence": {
    "home_performance": [
      {
        "sequence": 1,
        "match_details": {"opponent": "", "score_ft": "", "possession": null},
        "timeline": {
          "goals": [{"min": null, "player": "", "type": ""}],
          "cards": [{"min": null, "player": "", "color": ""}],
          "subs": [{"min": null, "in": "", "out": ""}]
        },
        "stats_split": {
          "ht": {"xg": null, "shots": null, "fouls": null},
          "ft": {"xg": null, "shots": null, "fouls": null}
        }
      }
    ],
    "away_performance": [],
    "aggregated_benchmarks": {
      "home_last_5_avg": {"xg_for": null, "xg_against": null, "possession": null, "shots": null, "goals": null},
      "away_last_5_avg": {"xg_for": null, "xg_against": null, "possession": null, "shots": null, "goals": null},
      "global_last_10": {"home": {}, "away": {}}
    }
  }
}
```

Les moyennes situationnelles (équipe à domicile seulement, équipe à l'extérieur seulement) complètent `aggregated_benchmarks`.

### A.6 D5 : les 5 dernières confrontations directes

```json
{
  "h2h_historical_analysis": {
    "teams": {"home": "", "away": ""},
    "confrontations": [
      {
        "sequence": 1, "date": "", "score_ft": "", "venue": "",
        "pre_match_expectation": "", "reality_event": "",
        "key_condition": "", "market_verdict": ""
      }
    ],
    "h2h_synthesis": {"dominant_style": "", "psychological_edge": "", "recurring_anomaly": ""}
  }
}
```

---

## Annexe B. Exemple d'entrée de la liste cause-conséquence **[P]**

Exemple purement illustratif, avec des valeurs fictives.

```yaml
id: CC-0000
cause: "Équipe A gagne 1-0 après une série de larges victoires, avec peu d'occasions créées"
consequence: "Risque accru de contre-performance au match suivant"
perimetre: "Championnat X, équipe A"
cree_le: 2026-11-17
observations: 0
confirmations: 0
invalide_si: "Changement d'entraîneur ou départ d'un joueur clé"
statut: hypothese
```

---

## Annexe C. Prompt maître du document de travail **[D]**

Prompt destiné à un IDE à agents pour lancer le projet, tel que rédigé dans le document (projet « NEURAL BET »). Son architecture est antérieure aux choix décrits ci-dessus (agents par couches de facteurs).

```text
# RÔLE : Lead AI Architect & Football Data Strategist
# PROJET : "NEURAL BET - The Double-Blind Oracle"

## CONTEXTE
Système multi-agents de prédiction footballistique haute précision. Il rejette l'approche statistique linéaire classique (moyennes, classement) au profit d'une approche "Reverse Engineering" basée sur le contexte, la tactique et la variance.

## L'ARCHITECTURE CIBLE (LE PIPELINE)
Architecture en "Double Aveugle" pour éviter le biais d'ancrage.

### BRANCHE A : Le Labo (Analyse Pure) - ne doit JAMAIS connaître les cotes avant la fin
1. Agent Data Miner : scrape xG, xGA, PPDA, news, compos probables.
2. Agent Metrician : analyse la "qualité de la chance" (xG vs xGOT) ; détecte qui sur-performe ou sous-performe.
3. Agent Tactician : analyse les matchups de styles (ex. bloc bas vs possession stérile) ; cherche la "bête noire".
4. Agent Psych : analyse la motivation, le calendrier, la pression.

### BRANCHE B : Le Marché
1. Agent Market : scrape les cotes (1X2, BTTS, Over/Under) en parallèle.

### LES SUPER-AGENTS (CRITIQUES)
1. Agent "Devil's Advocate" : tente de détruire le scénario du favori ; cherche la faille structurelle.
2. Agent "X-Factor" : calcule la variance de finition ; si xGOT >> xG, alerte sur une efficacité anormale.

### LE FINAL
1. Agent Orchestrator : synthétise la branche A ; rédige le scénario du match (timeline).
2. Agent Value Hunter : croise le verdict de l'orchestrateur avec les cotes de la branche B ; identifie la value mathématique.

## MISSION IMMÉDIATE
1. Analyser cette architecture et la critiquer (gestion d'erreurs, proxy).
2. Créer le plan d'implémentation pas à pas pour un MVP en 4 semaines.
3. Proposer la structure des dossiers du projet (Python).
4. Rédiger le prompt système détaillé de l'agent le plus complexe : le "Devil's Advocate".
```

---

## Annexe D. Sources de l'étude de cas (section 9.4) **[R]**

| Type | Utilisation |
|---|---|
| Listes de résultats (Planet Sport, football-lineups.com, Analitica Fantasy) | Scores et dates des matchs, recoupés entre au moins deux listes |
| Site officiel d'Inter | Confirmation de matchs (janvier 2016, les 7-0), faits de match |
| Aperçus de presse et sites de pronostics (Sports Mole, CBS, SI, Wettbasis, BetFlag et autres) | Cotes, classements, absences, forme |
| FotMob | xG et tirs des matchs de septembre 2025 et février 2026 ; bilan global (12 victoires à Inter, 11 à Sassuolo, 2 nuls) |

Le bilan global diffère selon la source : Analitica Fantasy compte 13 victoires à Inter, 10 à Sassuolo et 2 nuls sur 25 matchs, une liste qui inclut un match amical. L'écart exact entre les deux n'a pas été expliqué.
