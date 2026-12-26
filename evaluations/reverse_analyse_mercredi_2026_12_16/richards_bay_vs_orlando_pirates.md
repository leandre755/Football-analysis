# Reverse-analyse — Richards Bay `0 - 0` Orlando Pirates

- **Compétition et coup d'envoi** : Betway Premiership (PSL, Afrique du Sud), `13e` journée selon l'en-tête de vavel (une mise à jour du même direct parle de `14e` : non tranché), mercredi `16/12/2026`, `13:30` UTC, King Zwelithini Stadium (Umlazi, Durban). Arbitre : Jelly Chavani (TimesLIVE).
- **Fiche d'avant-match** : `/mnt/project-files/analyses/2026-12-16/analyse_mercredi_16_12_2026.md`, section `3` (pré-analyse du `14/12`, J-2, compositions inconnues, `Verrou 3` non fait selon son en-tête). La mise à jour du `15/12` en bas du fichier ne touche que le coupon (branche B) : la prédiction d'analyse reste celle du `14/12`. Rangs, séries et absences cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : vavel.com (direct daté du `16/12/2026` : onzes et systèmes, remplacements par minutes jouées, cartons sans minute, tirs, tirs cadrés, grosses occasions, arrêts) ; TimesLIVE (`16/12` : compte rendu, penalty annulé, entraîneurs, arbitre ; `17/12` : déclarations d'Ouaddou) ; foot-africa.com (compte rendu : changements de Pirates par rapport à la finale, occasions) ; EWN (`17/12` : déclarations de l'entraîneur de Richards Bay). La page ESPN trouvée par recherche montre un **ancien** match (`10/04/2026`, `2 - 2`) et a été écartée.
- **Données manquantes** : possession chiffrée, corners, fautes, buts attendus, minutes des cartons, statistiques par mi-temps (sauf `2` arrêts de Ngcobo en première mi-temps selon vavel), bancs complets. Les paires entrant-sortant de vavel sont **déduites** des minutes jouées, et son texte en direct contredit son tableau sur au moins un changement (Mthiyane pour Mbatha ou pour Makhaula : voir §2). Le prénom de l'entraîneur de Richards Bay diffère selon les sources (« Simo » pour TimesLIVE, « Pitso » pour EWN) : non tranché. La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx richards_bay_orlando_pirates_16_12.xlsx --out-md richards_bay_orlando_pirates_16_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (Pirates devant) | `0 - 0` | Raté |
| Score final | `1 - 2` | `0 - 0` | Raté |
| `MT / Fin` | `V2 / V2` | `X / X` | Raté |
| `1re MT / 2e MT` séparées | `V2 / X` (déduit des scores annoncés : `0 - 1` puis `1 - 1`) | `X / X` (`0 - 0` puis `0 - 0`) | Raté en première, juste en seconde (déduit) |
| **Prédiction principale : victoire d'Orlando Pirates** | Note B `7,0 / 10` | `0 - 0` | **ÉCHEC** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : aucun. Dans le temps additionnel de la seconde mi-temps, l'arbitre accorde un penalty à Pirates pour une faute de Sbani Mntungwa (Richards Bay) sur Mohau Nkota, puis revient sur sa décision après avoir consulté un assistant (TimesLIVE ; foot-africa écrit « Mntungwana »). Ce que les sources ne disent pas : la nature exacte du contact. La décision finale reste celle de l'arbitre ; le bien-fondé est **non tranché**. Le nom de Mntungwa ne figure pas dans le onze du tableau vavel (qui donne Sbani Khumalo en défense) : identité ou statut non tranchés.
- **Occasions (Richards Bay à domicile - Pirates à l'extérieur, match entier, vavel)** : tirs `1 - 16`, avantage Pirates ; tirs cadrés `0 - 5`, avantage Pirates ; grosses occasions `0 - 1` ; arrêts des gardiens `5 - 0` (Ngcobo `5`, dont `2` en première mi-temps ; Chaine `0`). Possession : seulement « Pirates a eu davantage le ballon en début de match » (foot-africa), sans chiffre. Corners, fautes et buts attendus : absents des sources lues.
- **Occasions nommées** : vers l'heure de jeu, Sebelebele, servi par Moremi, voit sa reprise de près arrêtée par Ngcobo (foot-africa ; TimesLIVE dit que Sebelebele et Moremi ont « gâché de bonnes occasions » en début de seconde mi-temps) ; à la `73e` selon TimesLIVE (environ `15` minutes avant la fin selon foot-africa), une frappe lointaine d'Appollis est déviée par Ngcobo sur la barre. Côté Richards Bay, une occasion signalée hors-jeu vers la `35e` et une action non conclue entre la `80e` et la `85e` (vavel), sans tir cadré.
- **Discipline** (vavel, minutes non données) : jaunes `1 - 3` (Richards Bay : Mthembu ; Pirates : Chabatsane, Mbatha, Makhaula) ; `0` rouge.

## 2. Composition et lecture d'entraîneur

- **Richards Bay (`4-4-2` selon vavel ; entraîneur Dladla, troisième match depuis sa nomination selon TimesLIVE)**, statuts selon le tableau vavel : Ngcobo (gardien, titulaire), Mabuya, Sikhakhane, Mcineka, Sbani Khumalo (titulaires), Barns (titulaire sorti à la `56e`), Mthembu (titulaire), Nashixwa (titulaire), Zikhali (titulaire sorti à la `71e`), Xulu (titulaire sorti à la `81e`), Gumede (titulaire sorti à la `71e`). Entrants (paires déduites des minutes) : Nzama (entrant à la `56e` pour Barns), W. Ngema et Luyanda Khumalo (entrants à la `71e` pour Zikhali et Gumede), Mahala (entrant à la `81e` pour Xulu). TimesLIVE précise que c'est le même onze que lors des deux déplacements précédents (Marumo Gallants et TS Galaxy).
- **Joueurs de Richards Bay annoncés au pré-match** : aucun nommé.
- **Orlando Pirates (`4-2-3-1` selon vavel ; entraîneur Abdeslam Ouaddou)**, statuts selon le tableau vavel : Chaine (gardien, titulaire), Sebelebele (titulaire sorti à la `84e`), Seema, Chabatsane, Ndaba (titulaires), Mbatha (titulaire sorti à la `84e`), Makhaula (titulaire sorti à la `66e`), Appollis, Moremi (titulaires), Padime (titulaire sorti à la `66e`), Mbuthuma (titulaire sorti à la `30e`, blessé après un tacle de Nashixwa selon TimesLIVE ; `29e` selon foot-africa). Entrants : Makgopa (entrant à la `30e` pour Mbuthuma), Mthiyane et Mabuza (entrants à la `66e` pour Makhaula et Padime ; le direct de vavel place l'entrée de Mthiyane pour Mbatha, son tableau pour Makhaula : TimesLIVE confirme Makhaula), Selepe et Nkota (entrants à la `84e` pour Sebelebele et Mbatha).
- **Rotation de Pirates après la finale** : trois changements par rapport à la victoire en finale de la Carling Knockout contre les Kaizer Chiefs le `12/12` (`3 - 1` selon TimesLIVE) : Padime, Ndaba et Chabatsane à la place de Masilela, Hotto et Sbangani Zulu, ce dernier suspendu (foot-africa). Chabatsane, titulaire rare selon TimesLIVE, associé à Seema en défense centrale.
- **Joueurs de Pirates annoncés au pré-match** : Sibisi, capitaine et défenseur central, « absent `3` à `4` mois » (ni titulaire ni entrant ; banc non lu) ; Mokobodi et De Jong, absents selon la fiche (ni titulaires ni entrants ; banc non lu). La défense annoncée « sans Sibisi » a joué sans lui : conforme.
- **Lecture d'entraîneur** : absente de la fiche pour Richards Bay ; la fiche ne mentionnait pas le changement d'entraîneur de Richards Bay (Dladla à son troisième match selon TimesLIVE). Pour Pirates, la fiche annonçait une « rotation possible » : trois changements, aucun en attaque, plus la sortie sur blessure de l'avant-centre à la `30e`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Une première mi-temps hachée** : beaucoup de fautes dès les premières minutes, Richards Bay bien entré (« quelques occasions » vers la `10e` selon vavel, aucune cadrée sur le match), Pirates plus présent vers la `25e`. Mbuthuma, l'avant-centre de Pirates, sort blessé à la `30e`. `0 - 0` à la pause ; Ngcobo a déjà fait `2` arrêts.
2. **Pirates pousse en seconde mi-temps sans marquer** : Sebelebele arrêté de près vers l'heure, Appollis sur la barre après déviation de Ngcobo à la `73e`. TimesLIVE juge Pirates « meilleur grâce à sa domination au milieu ».
3. **Richards Bay ne tire qu'une fois** sur le match, jamais cadré. Son entraîneur dit son équipe « disciplinée sans le ballon » et regrette « le manque de confiance et les mauvais choix dans le dernier tiers » (EWN).
4. **Le penalty accordé puis retiré** dans le temps additionnel ferme la dernière porte de Pirates.

### 3.2 Ce qui a tenu

- **L'écart de niveau dans la création** (`Lignes 1, 4`) : la fiche voyait le `2e` contre le dernier. *Création* : Pirates tire `16` fois contre `1`, cadre `5` fois contre `0`, a la seule grosse occasion du match. *Conversion*, à part : `0` but sur `5` tirs cadrés, face à un gardien qui fait `5` arrêts et une barre. La supériorité annoncée a existé sur le terrain ; c'est la conversion qui a manqué (voir 3.3).
- **Une défense de Pirates qui tient sans Sibisi** (`Ligne 6`) : la fiche refusait de prolonger les `2` buts encaissés en `10` matchs, construits avec Sibisi. Richards Bay ne cadre aucun tir : le risque d'une défense fragilisée ne s'est pas matérialisé, sans que l'on puisse dire si c'est la défense de Pirates ou l'attaque de Richards Bay qui l'explique (non tranché).

### 3.3 Pourquoi `0 - 0` au lieu de `1 - 2`

- **Une conversion qui ne vient pas, après une finale** : la fiche citait la fatigue « quatre jours après une finale » comme irrégularité (`−0,5`) et écrivait que le risque « augmente nettement » en cas de « grosse rotation offensive ». La rotation n'a pas touché l'attaque (Appollis, Moremi titulaires, Padime à la place de Hotto), mais l'avant-centre sort blessé à la `30e` et Ouaddou parle ensuite de joueurs fatigués (« plus de `27` matchs depuis fin juin », TimesLIVE du `17/12`). Ce que le match montre : Pirates crée assez (`16` tirs) ; il ne convertit pas. La fiche avait écrit « Pirates marque `2,3` buts par match avec plusieurs buteurs ; je n'ai pas la qualité des occasions » : la prédiction reposait donc sur une moyenne de buts, pas sur une conversion lue (finisseurs en forme, qualité des tirs). C'est exactement le saut création → conversion que la méthode interdit (Cause n°3).
- **Un gardien en grande soirée** : `5` arrêts pour Ngcobo, dont une déviation sur la barre ; il n'était pas nommé par la fiche. Sa forme avant le match n'est pas mesurable au dossier.
- **Un changement d'entraîneur non vu** : la série de Richards Bay (aucune victoire en `5` réceptions, `13` buts encaissés, selon la fiche) a été produite au moins en partie avant l'arrivée de Dladla, à son troisième match selon TimesLIVE. La fiche a prolongé cette série sans vérifier que sa cause (qui entraînait, quel bloc) était encore là ; le jour du match, Richards Bay a défendu avec un bloc décrit comme discipliné par son entraîneur et salué par Ouaddou (« Bay a fait un très bon match »). Le chiffre de `13` buts encaissés à domicile n'avait pas de mécanisme écrit (« la défense cède même face à moins fort que Pirates ») ; il est tombé.
- **« Richards Bay marque presque à chaque match »** (fiche, `1,2` par match) : `1` tir, `0` cadré. La moyenne n'avait pas de mécanisme (qui marque, comment) ; elle ne s'est pas prolongée.
- **Le penalty annulé** : un fait de fin de match, dans le temps additionnel ; s'il avait été maintenu et marqué, la prédiction passait. Le bien-fondé de l'annulation est non tranché (contact non décrit).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la domination de Pirates dans la création ; le changement d'entraîneur de Richards Bay (déduit : Dladla en était à son troisième match, donc nommé avant ce match ; non relevé par la fiche).
- **Part de hasard** : le penalty accordé puis retiré dans le temps additionnel, la barre d'Appollis, la sortie sur blessure de Mbuthuma à la `30e`.
- **Non mesurable** : la forme de Ngcobo avant le match, la fatigue réelle de Pirates (au-delà des propos de son entraîneur).

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « victoire de Pirates »** : résultat non compatible avec la prédiction, mais un seul match ne calibre pas une note (`05` §1.5). Deux causes du jour ont été mal pesées : la conversion de Pirates n'était pas lue (la fiche l'écrivait elle-même), et la série de Richards Bay à domicile a été prolongée sans vérifier qu'elle avait été produite par le même entraîneur. L'apport affiché (`+3,9`) reposait surtout sur l'écart au classement (`+4,5`), sans mécanisme de conversion écrit.
- **Note A `6,0 / 10`** : trop haute. Aucun des scores annoncés (`0 - 1`, `1 - 2`) n'approche le `0 - 0`, et la fiche disait n'avoir ni la qualité des occasions ni les compositions.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Ligne 1` (force domicile / extérieur) | Richards Bay sans victoire à domicile, Pirates `2e` et invaincu | `0 - 0` ; Pirates `16` tirs contre `1` | Juste sur le rapport de forces, faux sur le résultat (série domicile prolongée sans vérifier le changement d'entraîneur) |
| `Ligne 2` (forme) | Pirates `6` victoires de suite ; Richards Bay `4` points sur `6` matchs | Pirates domine sans gagner ; Richards Bay ne perd pas | Trompeur (série de Pirates prolongée sans lecture de la conversion) |
| `Ligne 4` (contre qui) | la défense de Richards Bay cède même face à moins fort | `0` but encaissé, `5` arrêts de Ngcobo | Faux |
| `Ligne 6`, absence de Sibisi | défense de Pirates à ne pas prolonger telle quelle | Sibisi ni titulaire ni entrant (banc non lu) ; Richards Bay `0` tir cadré | Prudence sans effet (Pirates n'encaisse pas ; test faible, Richards Bay n'a cadré aucun tir) |
| `Ligne 6`, fatigue et rotation après la finale | `−0,5` ; rotation possible | trois changements hors attaque ; avant-centre sorti blessé à la `30e` ; Ouaddou évoque la fatigue | Juste comme risque, sous-pesé |
| `Ligne 6`, Mokobodi et De Jong | absents | ni titulaires ni entrants (banc non lu) | Rien à juger : sans effet prévu au pré-match |
| Création et conversion, Pirates | `2,3` buts par match, plusieurs buteurs ; qualité des occasions inconnue | `16` tirs, `5` cadrés, `0` but | Faux (moyenne de buts prolongée sans conversion lue) |
| Création et conversion, Richards Bay | marque presque à chaque match ; pas de cage inviolée pour Pirates | `1` tir, `0` cadré | Faux |
| Scénario (`Verrou 2`) | Pirates contrôle, marque une ou deux fois ; Richards Bay réduit sur phase arrêtée ou erreur | Pirates contrôle sans marquer ; Richards Bay ne cadre rien | Partiel (contrôle juste ; buts faux) |
| Robustesse composition (section `7`) | tient avec une défense remaniée ; risque nettement accru si grosse rotation offensive | défense remaniée, pas de rotation offensive ; avant-centre blessé à la `30e` | Faux (la condition « défense remaniée seule » s'est réalisée et la victoire n'est pas venue) |
| `Lignes 5 et 7`, boussole, `Verrou 1`, `Ligne 3`, pistes numérotées | absents de la fiche | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (Cause n°3, création contre conversion)** : une victoire prédite sur une moyenne de buts marqués (`2,3` par match) sans conversion lue ; Pirates crée (`16` tirs, `5` cadrés) et ne marque pas. Quand la fiche écrit elle-même « je n'ai pas la qualité des occasions », la prédiction de victoire de l'extérieur doit le payer dans la note.
- **Proposition (`Ligne 1`, série d'une équipe qui vient de changer d'entraîneur)** : avant de prolonger une série à domicile, vérifier qui l'a produite. Si l'entraîneur a changé dans les trois derniers matchs, la série antérieure n'a plus de poids tant que le nouveau bloc n'est pas lu (rejoint la `Piste 7`, verrou des trois premiers matchs).
- **Proposition (match quatre jours après une finale gagnée)** : la fatigue ne se lit pas seulement dans le nombre de changements ; noter aussi le calendrier cumulé et la fraîcheur des finisseurs alignés, et le traiter comme un frein à la conversion, pas seulement à la composition.

## 7. À reporter dans `acteurs/`

- **equipes/richards_bay.md** (à créer) : `16/12/2026`, `0 - 0` contre Pirates à domicile ; `4-4-2` (vavel) ; `1` tir, `0` cadré ; bloc discipliné sans ballon selon son entraîneur ; troisième match de Dladla ; même onze que lors des deux déplacements précédents (TimesLIVE).
- **equipes/orlando_pirates.md** (à créer) : `16/12/2026`, `0 - 0` à Richards Bay, quatre jours après la finale de la Carling Knockout gagnée `3 - 1` contre les Kaizer Chiefs ; `4-2-3-1` ; `16` tirs, `5` cadrés, `0` but ; Chabatsane et Seema en défense centrale (Sibisi absent, Zulu suspendu).
- **joueurs/nhlakanipho_ngcobo.md** (Richards Bay, gardien, à créer) : `16/12/2026`, titulaire, `5` arrêts dont `2` en première mi-temps, déviation d'une frappe d'Appollis sur la barre à la `73e`.
- **joueurs/yanela_mbuthuma.md** (Pirates, avant-centre, à créer) : `16/12/2026`, titulaire sorti blessé à la `30e` (`29e` selon foot-africa) après un tacle de Nashixwa ; zone rouge blessure (`Piste 20`) à suivre.
- **joueurs/oswin_appollis.md** (Pirates, à créer) : `16/12/2026`, titulaire, frappe sur la barre après déviation à la `73e`.
- **joueurs/mpho_chabatsane.md** (Pirates, défenseur central, à créer) : `16/12/2026`, titulaire rare, averti (minute non donnée).
- **joueurs/sbani_mntungwa.md** (Richards Bay, à créer) : `16/12/2026`, penalty sifflé contre lui sur Nkota dans le temps additionnel, puis annulé ; statut sur la feuille non tranché.
- **entraineurs/abdeslam_ouaddou.md** (à créer) : `16/12/2026`, trois changements après la finale (Padime, Ndaba, Chabatsane), aucun en attaque ; changements à la `30e` (blessure), `66e` et `84e` ; invoque la fatigue après le match.
- **entraineurs/dladla_richards_bay.md** (à créer ; prénom « Simo » selon TimesLIVE, « Pitso » selon EWN, non tranché) : `16/12/2026`, troisième match ; garde le même onze ; changements à la `56e`, `71e` et `81e`.
- **arbitres/jelly_chavani.md** (à créer) : `16/12/2026`, penalty accordé puis annulé après consultation d'un assistant dans le temps additionnel ; `4` jaunes (`1` pour Richards Bay, `3` pour Pirates), `0` rouge.

[Claude — Claude Duet]
