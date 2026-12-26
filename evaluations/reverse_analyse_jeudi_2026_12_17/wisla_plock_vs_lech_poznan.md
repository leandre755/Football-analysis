# Reverse-analyse — Wisła Płock `1 - 1` Lech Poznań

- **Compétition et coup d'envoi** : Ekstraklasa polonaise, match en retard (`4e` journée selon flashscore.pl et blog.etoto.pl ; match prévu à l'origine le `16/08` selon blog.etoto.pl), jeudi `17/12/2026`, `19:00` UTC, Orlen Stadion, Płock. Arbitre : Patryk Gryckiewicz (blog.etoto.pl). Classement avant le match selon la fiche d'avant-match : Wisła `15e`, Lech `1er`.
- **Fiche d'avant-match** : `analyses/2026-12-17/championnats/06_wisa_pock_vs_lech_poznan.md` (compositions `null`, aucune reprise `H-1` datée avant le coup d'envoi trouvée, ni dans la fiche ni dans l'index du `17/12`). Les rangs, entraîneurs, chiffres de saison et noms de joueurs annoncés cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : blog.etoto.pl, page « wynik na żywo » (copie enregistrée du `19/12` : pause, buts, penaltys, remplacements, cartons, possession, tirs, cadrés, buts attendus, corners), blog.etoto.pl, page « skrót meczu » (onzes et systèmes, remplacements, cartons, tirs, cadrés, corners, fautes, possession, buts attendus, arbitre), blog.etoto.pl, compte rendu (les deux penaltys sifflés pour main, occasions manquées), eska.pl (score, buteurs, minute du penalty manqué), karlobag.eu (but de Flis de la tête sur corner, propos de Frederiksen rapportés sans citation), flashscore.pl (score final, recoupé). soccerstats.com, BeSoccer et 365scores n'ont pas renvoyé de page pour ce match à la recherche.
- **Données manquantes** : arrêts des gardiens, grosses occasions, découpage par mi-temps des statistiques, bancs (seuls les entrants sont connus), postes exacts dans le match, action qui précède chacune des deux mains sifflées, part des penaltys dans les buts attendus. Deux chiffres divergent selon la page : tirs de Wisła `14` ou `16`, possession `54 %` ou `55 %`, buts attendus de Wisła `2,25` ou `2,3` ; la fiche retient les valeurs de la page « skrót » et signale l'autre. Les paires entrant-sortant de la `64e` côté Wisła viennent de la seule page « wynik na żywo ». La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx wisla_plock_lech_17_12.xlsx --out-md wisla_plock_lech_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (Lech devant) | `0 - 1` | **Exact** |
| Score final | `1 - 2` (central), variante `1 - 1` si Wålemark et Kozubal sont tous deux absents | `1 - 1` | Raté (variante juste sur le score, condition non réalisée : Wålemark titulaire) |
| `MT / Fin` | `V2 / V2` | `V2 / X` | Raté |
| `1re MT / 2e MT` séparées | `V2 / X` (`0 - 1` puis `1 - 1`) | `V2 / V1` (`0 - 1` puis `1 - 0`) | Raté |
| **Prédiction principale : Lech Poznań marque au moins un but** | Note B `7,5 / 10` | but d'Ishak sur penalty à la `29e` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : `29'` Mikael Ishak pour Lech, sur **penalty** (`0 - 1`) ; `89'` Marcin Flis pour Wisła, entrant à la `84e` pour Kun, de la tête sur un corner selon karlobag.eu, passe décisive de Fabian Hiszpański (`1 - 1`). Selon le compte rendu de blog.etoto.pl, l'arbitre a sifflé deux penaltys pour une main, « d'abord après une intervention de Hiszpański, puis après une de Murawski », sans dire quel camp en profitait. Hiszpański joue pour Wisła et Murawski pour Lech : le penalty de la `29e` vient donc d'une main de Hiszpański (déduit de l'ordre). L'action qui précède cette main n'est pas décrite : la part de hasard du penalty reste **non tranchée**.
- **Penalty manqué** : à la `52e`, l'arbitrage vidéo accorde un penalty à Wisła (main de Murawski, déduit comme ci-dessus) ; Deni Jurić le manque à la `53e` (page « wynik na żywo » ; eska.pl le place « au début de la seconde période »). Façon dont il est manqué (arrêt de Lis ou tir à côté) : non décrite.
- **Occasions et ballon (Wisła à domicile - Lech à l'extérieur, match entier)** : tirs `16 - 13` (la page « wynik na żywo » donne aussi `14 - 13`), léger avantage Wisła ; tirs cadrés `7 - 6` ; buts attendus `2,3 - 2,67` (ou `2,25 - 2,67`), avantage Lech ; possession `55 % - 45 %` (ou `54 % - 46 %`), avantage Wisła ; corners `6 - 4`, avantage Wisła ; fautes `11 - 15`, Lech en commet le plus. Part des penaltys (un marqué, un manqué) dans ces buts attendus : non tranchée. Part de ces totaux après le but de la `29e` : non isolable au dossier. Arrêts et grosses occasions : absents des sources lues.
- **Discipline** : cartons jaunes `1 - 2` (Wisła : Jurić `56e` ; Lech : Wålemark `56e`, Skrzypczak `90+4e`) ; `0` carton rouge. Le résumé de la page « wynik na żywo » parle de deux jaunes par équipe, mais sa chronologie n'en montre que trois, comme la page « skrót » : la fiche retient trois.

## 2. Composition et lecture d'entraîneur

- **Wisła Płock (Adam Majewski, `5-4-1` selon la page « skrót »)** : Leszczyński (gardien, titulaire) ; Rogelj, Haglind Sangré, Kamiński, Afonso Silva (titulaires) ; Kun (titulaire sorti à la `84e`) ; Akere (titulaire sorti à la `90+4e` ou après) ; Radwański (titulaire sorti à la `64e`) ; Sidnei Tavares (titulaire) ; Hiszpański (titulaire, passeur décisif à la `89e`, main sifflée à l'origine du penalty de la `29e`, déduit) ; Jurić (titulaire sorti à la `64e`, penalty manqué à la `53e`, averti à la `56e`). Entrants : Hamulić (entrant à la `64e` pour Jurić), Gallapeni (entrant à la `64e` pour Radwański), Flis (entrant à la `84e` pour Kun, buteur à la `89e`), Kobacki (entrant à la `90+4e` ou après pour Akere). Postes exacts dans le match : non donnés par la source.
- **Joueurs de Wisła annoncés au pré-match** : Leszczyński, Haglind Sangré, Kamiński, Afonso Silva (« sûrs » : titulaires, conformes) ; Rogelj et Kun dans les couloirs (titulaires, conformes, couloir exact non donné) ; Akere et Radwański au milieu (titulaires, conformes) ; Pršir (ni titulaire ni entrant ; banc non lu) ; Gallapeni (entrant à la `64e` pour Radwański : **écart de lecture**, il était annoncé titulaire) ; Jurić en pointe (titulaire, conforme) ; Sekulski, percuteur annoncé pour la seconde période (ni titulaire ni entrant ; banc non lu) ; Kobacki (entrant à la `90+4e` ou après, alors que Wisła était déjà revenue à `1 - 1`) ; Hiszpański, cité comme percuteur de la Piste 36 (titulaire, non annoncé dans le onze) ; Jorge Jiménez (blessé, ni titulaire ni entrant). Sidnei Tavares, titulaire, n'était pas cité par la fiche.
- **Lech Poznań (Niels Frederiksen, `4-2-3-1` selon la page « skrót »)** : Lis (gardien, titulaire) ; Joel Pereira, Skrzypczak, Gurgul (titulaires) ; Gumny (titulaire sorti à la `45e`) ; Murawski (titulaire) ; Delikat (titulaire sorti à la `71e`) ; Wålemark (titulaire sorti à la `78e`, averti à la `56e`) ; Pablo Rodríguez (titulaire sorti à la `58e`) ; Palma (titulaire sorti à la `58e`) ; Ishak (titulaire, buteur sur penalty à la `29e`). Entrants : Yegbe (entrant à la `45e` pour Gumny), Berggren (entrant à la `58e` pour Rodríguez), Sayyadmanesh (entrant à la `58e` pour Palma), Jagiełło (entrant à la `71e` pour Delikat), Bengtsson (entrant à la `78e` pour Wålemark). Ligne arrière à quatre (Joel Pereira, Gumny, Skrzypczak, Gurgul) déduite de l'ordre de la page ; postes exacts non donnés. Cause de la sortie de Gumny à la pause : non donnée.
- **Joueurs de Lech annoncés au pré-match** : Lis (« sûr » : titulaire, conforme) ; Joel Pereira, Skrzypczak, Murawski (« probables » : titulaires, conformes) ; Ishak ou Agnero en pointe (Ishak titulaire ; Agnero ni titulaire ni entrant ; banc non lu) ; Wålemark, « incertain » après sa sortie sur blessure du `13/12` (titulaire, sorti à la `78e`) ; Gurgul ou Gumny à gauche (Gurgul titulaire ; Gumny titulaire aussi, poste non donné) ; Yegbe dans l'axe (entrant à la `45e`) ; Kozubal, statut `null` (ni titulaire ni entrant ; banc non lu) ; Berggren, Sayyadmanesh, Bengtsson (entrants, voir ci-dessus) ; Jagiełło, listé **blessé** par la fiche (entrant à la `71e` pour Delikat : **écart avec la liste des indisponibles** de la fiche) ; Mońka, Moutinho, Gholizadeh, Douglas, Pruchniewski (listés blessés : ni titulaires ni entrants ; banc non lu). Delikat et Palma, titulaires, n'étaient pas cités par la fiche.
- **Lecture d'entraîneur** (section `0` de la fiche, `Pistes 25` et `35`) : le `5-4-1` de Majewski reconduit, juste ; le `4-2-3-1` de Frederiksen, juste ; la colonne Lis, Joel Pereira, Skrzypczak, Murawski reconduite pour un troisième match en huit jours, juste (Gumny aussi, sorti à la pause). Majewski fait ses premiers changements à la `64e` (dont Hamulić pour Jurić), plus tard que contre Raków (`46e` et `55e` selon la fiche), et le but vient d'un entrant de la `84e` qui n'était pas cité. Frederiksen sort Palma et Rodríguez à la `58e`, puis Wålemark à la `78e`, alors qu'il mène : sorties d'attaquants en menant, dans le sens de la Piste 25 (la fiche citait des sorties dès la `46e` à Cracovia).

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Lech ouvre le score sur penalty à la `29e`** : main de Hiszpański (déduit), penalty transformé par Ishak. `0 - 1` à la pause.
2. **Wisła obtient un penalty à la `52e` et le manque à la `53e`** : main de Murawski sifflée après arbitrage vidéo (déduit), tir de Jurić manqué. Le score reste `0 - 1`.
3. **Lech mène pendant `60` minutes de jeu réglementaire** (de la `29e` à la `89e`, plus le temps additionnel de la première mi-temps) et manque plusieurs occasions : selon blog.etoto.pl, Jagiełło, entré à la `71e`, manque une bonne occasion et tire à côté d'un but presque vide ; Frederiksen s'est dit mécontent des occasions manquées (propos rapportés, sans citation).
4. **Wisła égalise à la `89e` sur corner** : tête de Flis, entré à la `84e`, sur un ballon de Hiszpański.

### 3.2 Ce qui a tenu

- **Le but de Lech** (`Lignes 1, 2, 4`, Note B) : la fiche le fondait sur une création de `1,53` but attendu par déplacement face à une défense de Wisła qui avait encaissé contre chacun des cinq visiteurs classés de la `3e` à la `13e` place qu'elle avait reçus, et sur des buts venus « de toutes ses lignes (… penalty) ». *Création*, sur le match entier : Lech tire `13` fois, dont `6` cadrés, pour `2,67` buts attendus (penalty compris, part non tranchée), au-dessus de sa moyenne par déplacement citée par la fiche. *Conversion*, à part : `1` but, sur penalty, et `0` but de jeu courant sur les autres tirs ; Jagiełło manque une occasion devant un but presque vide. La prédiction passe à la `29e` sans dépendre d'un fait tardif, mais par un déclencheur (une main adverse) et non par la conversion de la création, qui a échoué.
- **Le score à la pause** (`Verrou 2`, `Piste 29`) : `0 - 1` exact, et le `0 - 0` refusé à juste titre par la porte `ET` (Lech jamais mené à la pause dehors et devant `5` fois sur `8` selon la fiche). Le chemin diffère : la fiche voyait Lech « user le bloc » et marquer plutôt dans le dernier quart d'heure de la première mi-temps ; le but vient à la `29e`, d'un penalty pour main, dont l'action n'est pas décrite. L'issue de la pause est juste ; le mécanisme d'usure n'est pas vérifiable au dossier.
- **Le but de Wisła, sa voie et son moment** (`Verrou 1` côté Wisła, `Pistes 13, 31`) : la fiche plaçait le but de Wisła après le repos, par ses entrants et surtout par les centres et balles arrêtées (« la défense de Lech prend `37 %` de ses buts sur balles arrêtées, Lis capte peu les centres »). Le but vient à la `89e`, d'un corner, de la tête d'un entrant (Flis, `84e`), et karlobag.eu rappelle que Lech a encaissé sept buts sur corner cette saison. Le rôle de Lis sur le corner (sortie, placement) n'est pas décrit : le mécanisme « gardien qui capte peu » n'est pas vérifiable, celui des balles arrêtées l'est.
- **Wisła crée face à une défense de Lech recomposée** (`Pistes 1, 22`) : Wisła tire `16` fois (ou `14`), dont `7` cadrés, pour `2,3` buts attendus (penalty manqué compris, part non tranchée), avec `55 %` du ballon sur le match entier. Kozubal ni titulaire ni entrant (banc non lu), Murawski associé à Delikat : la fiche annonçait que, sans Kozubal, Lech subirait plus qu'il ne dominerait et que Wisła trouverait des situations. La part de cette création due à l'état du score (Lech devant dès la `29e`) n'est pas isolable au dossier.

### 3.3 Pourquoi `1 - 1` au lieu de `1 - 2`

- **Le second but de Lech n'est pas venu** (`Verrou 1` côté Lech, centre `2`) : la fiche fixait le centre à `2` buts parce que Lech avait toujours marqué au moins deux fois contre les cinq clubs de seconde moitié rencontrés dehors, et que Wisła avait cédé deux buts à Raków six jours plus tôt. *Création* : réelle (`2,67` buts attendus, `6` tirs cadrés). *Conversion* : `0` but de jeu courant, avec l'occasion manquée de Jagiełło. La fiche avait elle-même écrit, en Ligne 5, que la conversion de Lech dehors était au-dessus de ses occasions (`19` buts pour `12,3` attendus) et que sa pointe était en déficit : ce match retombe sous ses occasions, et la remarque de la fiche n'avait pas été traduite en plafond à `1`. Le nombre d'arrêts de Leszczyński n'est pas dans les sources lues : la part du gardien est non mesurable au dossier.
- **Le second but de Wisła n'était pas prévu, et le penalty manqué l'a évité** : à la `53e`, un penalty transformé aurait mis `1 - 1`, et le corner de la `89e` aurait alors pu donner un deuxième but à Wisła (déduit). Le plafond de Wisła à `1` tient, mais par un tir manqué, ce qui relève du hasard.
- **La variante `1 - 1` arrive par un autre chemin** : la fiche la réservait au cas où Wålemark et Kozubal manqueraient tous deux, Lech perdant alors sa création droite et sa finition retombant au niveau de ses buts attendus. Wålemark a débuté et joué `78` minutes : la condition n'est pas réalisée. Le `1 - 1` vient d'une conversion de Lech sous ses occasions (et non d'une création coupée) et d'un but de Wisła sur corner. Le score de la variante ne peut pas être crédité sur sa cause.
- **Le volet « Lech menant » de la `Piste 19/36`** : la fiche annonçait que Lech menant à la pause dehors « continue de marquer mais concède » (`6 : 5` en seconde période sur `5` matchs) et qu'il gère en sortant ses ailiers. Lech sort Palma et Rodríguez à la `58e`, Wålemark à la `78e` (partie gestion conforme), ne marque plus et concède à la `89e` (partie « concède » juste, partie « continue de marquer » fausse).
- **La fatigue de la colonne défensive de Lech après l'heure** (`Piste 5`) : le but encaissé tombe à la `89e`, sur corner ; le penalty concédé tombe à la `52e`, avant l'heure. Un lien entre le but et la fatigue n'est pas mesurable au dossier (aucune donnée de course ni de duels par période).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : Lech devant à la pause, le `0 - 0` refusé, une défense de Lech qui concède des situations, un but de Wisła tardif sur balle arrêtée par un entrant.
- **Hasard** : le penalty manqué par Jurić à la `53e`, l'occasion manquée par Jagiełło devant un but presque vide.
- **Non tranché** : l'action qui a amené chacune des deux mains sifflées, la part des penaltys dans les buts attendus, le rôle des gardiens.

## 4. Ce que la note aurait dû dire

- **Note B `7,5 / 10` sur « Lech Poznań marque au moins un but »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement arrive à la `29e`, par un penalty que la fiche comptait parmi les voies de Lech ; la création annoncée a bien eu lieu, mais elle ne s'est pas convertie en jeu courant. Les deux causes négatives de la fiche (conversion dehors au-dessus des occasions, pointe en déficit ; risque de perdre le milieu sans Kozubal) se sont toutes deux manifestées sur le reste du match, sans faire tomber l'événement. L'apport affiché (`-0,1`) face à la mention « cas courant : notre lecture n'ajoute rien » laisse `0,1` non justifié dans la fiche.
- **Note A `5,0 / 10`** : juste. Le score de la pause est tombé exact, le score final non, et le `1 - 1` final tient à un penalty manqué et à un but de la `89e`, ce qui confirme une lisibilité moyenne du score exact.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Lech | plancher `1`, centre `2`, plafond `2` | `1` but, sur penalty | Faux sur le centre (juste sur le plancher) |
| `Verrou 1`, Wisła | plancher `0`, centre `1`, plafond `1`, par balles arrêtées et centres | `1` but à la `89e`, de la tête sur corner ; penalty manqué à la `53e` | Juste |
| `Verrou 2` (scénario) | `0 - 1` à la pause, Wisła égalise après le repos, Lech reprend l'avantage (`1 - 2`) | `0 - 1` à la pause, Wisła égalise à la `89e`, Lech ne reprend pas l'avantage | Partiel (pause et but de Wisła justes ; second but de Lech faux) |
| Variante `1 - 1` | si Wålemark et Kozubal sont tous deux absents | Wålemark titulaire jusqu'à la `78e` ; Kozubal ni titulaire ni entrant (banc non lu) | Rien à juger : condition jamais réalisée (Wålemark présent) |
| `Lignes 1, 2, 4` | avantage de Lech contre ce profil d'adversaire | Lech marque et crée `2,67` buts attendus, mais ne gagne pas | Juste sur le but et la création ; faux sur l'issue |
| `Ligne 5` | alerte : conversion de Lech dehors au-dessus de ses occasions ; Leszczyński neutre | `1` but sur penalty pour `2,67` buts attendus ; arrêts de Leszczyński absents des sources | Juste sur l'alerte de conversion ; gardien non mesurable au dossier |
| `Ligne 6` | Wisła au complet hors Jorge Jiménez ; Lech sans Jagiełło, Mońka et d'autres, Wålemark et Gurgul incertains, Kozubal `null` | Wålemark et Gurgul titulaires ; Jagiełło entrant à la `71e` alors que listé blessé ; Kozubal ni titulaire ni entrant (banc non lu) | Faux sur Jagiełło ; incertitudes levées dans le sens favorable à Lech |
| `Ligne 7` | corners non retenus comme prédiction | corners `6 - 4` (Wisła - Lech) | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | cloison des compétitions | — | Rien à juger : sans effet prévu au pré-match |
| Section `0` (lecture d'entraîneur) | `5-4-1` et `4-2-3-1` ; onzes probables | systèmes conformes ; Gallapeni et Pršir non titulaires, Hiszpański et Sidnei Tavares titulaires ; Delikat et Palma titulaires non cités | Partiel (systèmes et colonnes justes, plusieurs écarts de onze) |
| `Piste 1` | la défense de Lech concède des occasions | `2,3` buts attendus et `7` tirs cadrés pour Wisła, penalty manqué compris | Juste |
| `Piste 5` | la colonne défensive de Lech baisse après l'heure | penalty concédé à la `52e`, but encaissé à la `89e` sur corner ; fatigue non mesurée | Partiel (but après l'heure ; lien avec la fatigue non mesurable au dossier) |
| `Pistes 11 et 12` | le volume de Wisła ne garantit aucun but ; Lech au-dessus de ses occasions | Wisła : `16` tirs, but sur corner seulement ; Lech : `1` but sur penalty pour `2,67` buts attendus | Juste côté Wisła ; faux côté Lech sur ce match |
| `Piste 13`, Wisła | Wisła marque plutôt après la pause, par ses entrants | but de Flis, entrant à la `84e`, à la `89e` | Juste |
| `Piste 13`, Lech | buts de `1re` mi-temps entre la `31e` et la `45e`, indication sans poids | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 19/36` volet « Lech menant » | continue de marquer mais concède ; sorties d'ailiers et gestion | Palma et Rodríguez sortis à la `58e`, Wålemark à la `78e` ; `0` but de Lech après la pause, but concédé à la `89e` | Partiel (gestion et but concédé justes ; « continue de marquer » faux) |
| `Piste 19/36` volet « Wisła menée » | passe ses percuteurs et pousse par les côtés | Hamulić et Gallapeni entrants à la `64e`, Flis à la `84e` ; corners `6 - 4` sur le match entier (part de la seconde période non isolable au dossier) ; égalisation à la `89e` | Juste sur le résultat ; poussée par les côtés non mesurable au dossier |
| `Piste 19/36` volet « `0 - 0` à la pause » | Lech à `0 - 0` dehors gagne ses secondes périodes | condition jamais réalisée (`0 - 1` à la pause) | Rien à juger : condition jamais réalisée (`0 - 0` à la pause) |
| `Piste 21b` | finition de Lech dispersée mais réelle, pointe en déficit ; moteurs de Wisła Akere, Sekulski, Jurić | Lech : seul but sur penalty d'Ishak, occasion manquée de Jagiełło ; Wisła : Jurić manque son penalty, buteur Flis non cité, Akere sans but | Faux côté Lech sur ce match (« réelle ») ; non vérifié côté Wisła |
| `Piste 22` | sans Kozubal, Lech subit plus qu'il ne domine et Wisła trouve des situations | Kozubal ni titulaire ni entrant (banc non lu) ; Wisła `55 %` du ballon et `2,3` buts attendus, Lech `2,67` | Partiel (Wisła trouve des situations ; Lech crée davantage, il ne subit pas plus qu'il ne domine) |
| `Piste 29` | `0 - 0` refusé (Lech refuse) | `0 - 1` à la pause | Juste (issue ; but sur penalty, mécanisme d'usure non vérifiable) |
| `Piste 30` | Joel Pereira titulaire, création droite branchée | Joel Pereira titulaire ; données de passes individuelles absentes | Rien à juger : non mesurable au dossier (passes et zone des actions absentes) |
| `Piste 31` | centres et balles arrêtées de Wisła en seconde période, Lis capte peu | égalisation de la tête sur corner à la `89e` ; rôle de Lis non décrit | Juste sur la voie ; rôle de Lis non mesurable au dossier |
| `Piste 33` | Lech, sans Kozubal ni Mońka, pourrait gérer plus bas | Lech `45 %` du ballon sur le match entier ; hauteur du bloc absente | Rien à juger : non mesurable au dossier (hauteur du bloc absente) |
| `Piste 25` | Frederiksen sort tôt ses ailiers ; Majewski garde ses percuteurs pour la seconde période | sorties de Lech à la `58e` et `78e` ; entrées de Wisła à la `64e`, `84e`, `90+4e` | Juste |
| `Piste 35` | appliquée en section `0` | — | Rien à juger : annonce déjà jugée (section `0`, ligne ci-dessus) |
| `Piste 20` | fragilité de Wålemark signalée, pas de prédiction de blessure | Wålemark joue `78` minutes | Rien à juger : sans effet prévu au pré-match |
| `Piste 21a` | arbitre `null`, sans effet prévu | Gryckiewicz : `2` penaltys pour main, `3` jaunes | Rien à juger : sans effet prévu au pré-match |
| `Piste 8` | froid sec, arbitre `null`, sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 7` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 17` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 18` | non mesurable au pré-match | — | Rien à juger : non mesurable au dossier (dribbles subis et pertes de balle absents) |
| `Pistes 2, 6, 14, 16, 23, 32, 34` | sans effet prévu (ou observation pure) | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 24` | non réunie | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (Cause n°3, création contre conversion)** : Lech crée `2,67` buts attendus et ne marque qu'un penalty. La fiche avait écrit que la conversion de Lech dehors dépassait ses occasions, puis a gardé un centre à `2` buts appuyé sur des résultats (toujours `2` buts contre la seconde moitié) : un surrégime de conversion relevé en Ligne 5 doit se traduire dans le centre du `Verrou 1`, pas seulement dans la note.
- **Proposition (variantes)** : une variante de score s'écrit avec sa cause ; quand le score de la variante tombe sans que sa condition se réalise, elle n'est pas créditée. Ici, le `1 - 1` vient de la conversion et d'un corner, pas des absences annoncées.
- **Confirmation (`Piste 31`, balles arrêtées contre Lech)** : égalisation sur corner, de la tête d'un entrant ; Lech a encaissé sept buts sur corner cette saison selon karlobag.eu. Le porteur du corner (Hiszpański) n'était pas nommé par la fiche.

## 7. À reporter dans `acteurs/`

- **equipes/lech_poznan.md** (à créer) : `17/12/2026`, Wisła `1 - 1` Lech (pause `0 - 1`) ; `4-2-3-1` ; sur le match entier, `13` tirs, `6` cadrés, `2,67` buts attendus (penalty compris), seul but sur penalty ; but encaissé sur corner à la `89e` (septième sur corner de la saison selon karlobag.eu) ; penalty concédé pour une main de Murawski (déduit) ; sans Kozubal (ni titulaire ni entrant ; banc non lu).
- **equipes/wisla_plock.md** (à créer) : `17/12/2026`, quatrième `5-4-1` de suite ; sur le match entier, `55 %` du ballon, `16` tirs (ou `14`), `7` cadrés, `2,3` buts attendus (penalty manqué compris) ; égalisation sur corner à la `89e` par un entrant ; penalty concédé pour une main de Hiszpański (déduit).
- **joueurs/mikael_ishak.md** (Lech, à créer) : `17/12/2026`, titulaire, buteur sur penalty à la `29e` (sixième but de la saison selon eska.pl).
- **joueurs/marcin_flis.md** (Wisła, à créer) : `17/12/2026`, entrant à la `84e` pour Kun, buteur de la tête sur corner à la `89e`.
- **joueurs/fabian_hiszpanski.md** (Wisła, à créer) : `17/12/2026`, titulaire, tireur du corner de l'égalisation (passe décisive) ; main sifflée à l'origine du penalty de la `29e` (déduit).
- **joueurs/deni_juric.md** (Wisła, à créer) : `17/12/2026`, titulaire, penalty manqué à la `53e`, averti à la `56e`, sorti à la `64e`.
- **joueurs/radoslaw_murawski.md** (Lech, à créer) : `17/12/2026`, titulaire, main sifflée après arbitrage vidéo à la `52e` (déduit) ; troisième match en huit jours selon la fiche d'avant-match.
- **joueurs/filip_jagiello.md** (Lech, à créer) : `17/12/2026`, entrant à la `71e` pour Delikat alors que la fiche d'avant-match le listait blessé ; occasion manquée devant un but presque vide (blog.etoto.pl).
- **joueurs/patrik_walemark.md** (Lech, à créer) : `17/12/2026`, titulaire après sa sortie sur blessure du `13/12`, averti à la `56e`, sorti à la `78e`.
- **joueurs/** gardiens : Leszczyński (Wisła) et Lis (Lech) titulaires le `17/12` ; arrêts absents des sources lues.
- **entraineurs/niels_frederiksen.md** (à créer) : `17/12/2026`, menant `0 - 1`, sort Palma et Rodríguez à la `58e`, Wålemark à la `78e` ; Gumny remplacé à la pause par Yegbe (cause non donnée) ; mécontent des occasions manquées (propos rapportés).
- **entraineurs/adam_majewski.md** (à créer) : `17/12/2026`, `5-4-1` reconduit ; premiers changements à la `64e` (Hamulić, Gallapeni), entrant décisif à la `84e` (Flis).
- **arbitres/patryk_gryckiewicz.md** (à créer) : `17/12/2026`, Wisła - Lech ; `2` penaltys sifflés pour main (le second après arbitrage vidéo), `3` jaunes, `0` rouge ; fautes `11 - 15`.

[Claude — Claude Duet]
