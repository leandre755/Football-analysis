# Analyse pré-match (13) — Casa Pia AC vs Braga

> [!WARNING]
> **Erratum post-revue (`30/11/2026`, `21 h 30` UTC, après le coup d'envoi — contenu ci-dessous conservé tel qu'il a été scellé)** : la `Ligne 4` est fausse sur deux points. Santa Clara est `4e` (pas « milieu de tableau ») et la fiche omet le `0 - 7` contre Benfica et le `0 - 1` contre Moreirense (`10e`), match que Casa Pia a dominé (`63 %`, `14` tirs à `6`, `0.82` attendu contre `0.42`). `14` des `15` buts encaissés à domicile viennent du top `4`, et `8` des `10` buts de `2e` mi-temps de Benfica et Porto. Le scénario « effondrement après la pause, `0 - 2` » et la note `7,5 / 10` sont donc surévalués ; lecture corrigée : `0 - 1` (variante `0 - 0`), note voisine de `6,0 / 10`. Voir [`Cause n°10`](../../methode/07_index_erreurs_predictions.md#cause-n10--série-brute-domicileextérieur-lue-sans-pondérer-la-force-des-adversaires-30112026) et [`casa_pia.md`](../../acteurs/equipes/casa_pia.md).

- **Compétition** : Liga Portugal (`12e` journée) — contrôle d'éligibilité validé (`11` matchs joués par Casa Pia AC dont `5` à domicile, `11` matchs joués par Braga dont `6` à l'extérieur, largement au-dessus du minimum de `6` rencontres au total et `3` sur le terrain du jour ; ligue validée dans [`09_registre_ligues_eligibles.md`](../../methode/09_registre_ligues_eligibles.md)).
- **Date et coup d'envoi** : Lundi `30 novembre 2026` à `20 h 15` UTC (`20 h 15` heure locale).
- **Stade, météo et arbitre** :
  - *Enceinte et trajet* : Estádio Municipal de Rio Maior, Rio Maior (`8 500` places, pelouse naturelle, inauguré en `2003`) — déplacement de Braga mesuré à `250.3` kilomètres à vol d'oiseau (`trajet routier non renseigné : null`).
  - *Météo horaire au coup d'envoi (`20 h 00` UTC)* : temps doux, calme et humide sans pluie (`10.7 °C`, `0.0` millimètre de pluie, humidité `95 %`), vent très faible (`3.9` kilomètres par heure, rafales à `7.6` kilomètres par heure). Conditions neutres.
  - *Arbitre* : `António Nobre` (`32` matchs suivis) — moyenne de `4.22` cartons jaunes par match (sensiblement sous la norme portugaise `4.96`), `27.43` fautes sifflées par match (dans la moyenne `27.52`), `5` cartons rouges et `9` penaltys (`0.28` par match). Arbitrage plutôt souple sur les cartons.
- **État des groupes et compositions (`statut avant H-1`)** : les compositions officielles d'une heure avant coup d'envoi (`19 h 15` UTC) ne sont pas encore publiées ; l'état repose sur les derniers onzes connus et la presse (*Telecom Asia Sport* `30/10`, *Yahoo Actualités* `09/11`) :
  - **Casa Pia AC (`Filipe Coelho`, dispositif attendu `4-2-3-1`)** : battu en Coupe du Portugal (`0 - 1` contre l'Atlético) après le `1 - 1` d'Alverca (`Patrick Sequeira ; André Geraldes, Khaly, David Sousa, Pedro Silva Rosas ; Selvi Clua, Seba Pérez ; Jérémy Livolant, João Rego, Benjamin Pauwels ; Henrique Araújo`). Seul **`André Gomes` est annoncé indisponible**.
  - **Braga (`Franclim Carvalho`, dispositif attendu `3-4-3`)** : quatre jours après son large succès européen à domicile contre KuPS (`4 - 0`, jeudi `26/11`), Braga retrouve la Liga Portugal avec son ossature de championnat (`Bernardo Fontes ; Adrian Barišić, Gustaf Lagerbielke, Bright Arrey-Mbi ; Diogo Travassos, João Moutinho, Jean-Baptiste Gorby, Gabri Martínez ; Pau Víctor, Fran Navarro, Ricardo Horta`). **`Carvalho` (`8` titularisations) et `Sikou Niakaté` sont annoncés indisponibles**.
- **Planches visuelles obligatoires inspectées avant rédaction** :
  - Statistiques et faits : [`Faits et tendances`](planches/13_casa_pia_vs_braga_01_faits_et_tendances.png) · [`Statistiques Casa Pia (domicile)`](planches/13_casa_pia_vs_braga_02_stats_domicile.png) · [`Statistiques Braga (extérieur)`](planches/13_casa_pia_vs_braga_03_stats_exterieur.png)
  - Courbes de pression : [`Pression Casa Pia`](planches/13_casa_pia_vs_braga_04_pression_domicile.png) · [`Pression Braga`](planches/13_casa_pia_vs_braga_05_pression_exterieur.png)
- **Mémoire des acteurs consultée** : fiches consultées dans [`casa_pia.md`](../../acteurs/equipes/casa_pia.md) (naufrage chronique à Rio Maior et dépendance à `Patrick Sequeira`), [`braga.md`](../../acteurs/equipes/braga.md) (redressement défensif depuis la prise en main de `Franclim Carvalho`) et [`patrick_sequeira.md`](../../acteurs/joueurs/patrick_sequeira.md) (`9` arrêts vs Sporting, `6` arrêts à Estrela).
- **Garantie Double-Aveugle** : analyse sportive pure (`0` cote, `0` référence au marché, `0` conseil de pari).

---

## 1. Check-list Active (`7` Principes causaux prouvés)

### Ligne 1 — Force propre à Domicile vs Force propre à l'Extérieur (stabilisée par la saison globale)
- **État du signal** : `Effondrement complet de Casa Pia chez lui (0 - 0 - 5, 1 : 15, 80 % sans marquer et 0 : 10 en 2e période) contre un Braga très solide loin de ses bases depuis un mois`
- **Preuve factuelle** :
  - **Casa Pia AC à domicile (`5` matchs à Rio Maior)** : **`0` victoire, `0` nul, `5` défaites (`0.00` point par match !)**, **`1` but marqué pour `15` encaissés (`0.20` marqué contre `3.00` encaissés !)**, `20 %` avec buts des deux côtés, **`0 %` de cages inviolées** et **`80 %` sans marquer (`4` réceptions muettes sur `5`)**. Découpage par mi-temps à Rio Maior : **`1 : 5` en `1re` période (`80 %` avec but, `20 %` marquées / `80 %` encaissées)** puis effondrement total après la pause : **`0 : 10` en `2e` période (`0 %` marquée / `80 %` encaissées !)**. Distribution des buts marqués chez lui : `0` (`80 %`), `1` (`20 %`) ; encaissés : `0` (`0 %`), `1` (`40 %`), `2` (`20 %`), `3+` (`40 %`). `1.0` grosse occasion créée contre `3.6` subies, `3.4` corners obtenus contre `5.0` concédés. Sur la saison (`11` journées) : `2 - 2 - 7`, `6 : 20`, `64 %` sans marquer.
  - **Braga à l'extérieur (`6` matchs)** : `2` victoires, `2` nuls, `2` défaites (`1.33` point par match), `6` buts marqués pour `6` encaissés (`1.00` marqué contre `1.00` encaissé), `50 %` avec buts des deux côtés, `33 %` de cages inviolées, `33 %` sans marquer, mais un vrai contrôle des occasions : **`2.5` grosses occasions créées contre seulement `0.8` subie par déplacement (`5.3` corners obtenus contre `3.3` concédés)**. Répartition par période dehors : `2 : 4` en `1re` période (`67 %` avec but) puis **`4 : 2` en `2e` période (`67 %` avec but)**. Sur la saison (`11` journées) : `5 - 2 - 4`, `13 : 11`, **`45 %` de cages inviolées**, `4.9` corners pour `2.5` concédés.

### Ligne 2 — Forme récente (`6` derniers matchs de Liga Portugal)
- **État du signal** : `Braga en plein redressement défensif sous Franclim Carvalho (0 grosse occasion concédée sur les 3 derniers matchs de Liga Portugal !) ; Casa Pia reste bloqué à 0 point à Rio Maior`
- **Preuve factuelle** : Casa Pia a grappillé des points à l'extérieur (`2 - 0` à Estrela, `1 - 1` à Alverca), mais a encore perdu à Rio Maior contre Santa Clara (`0 - 1`) et Sporting (`0 - 2`) puis vient d'être éliminé en Coupe par l'Atlético (`0 - 1`, `21/11`). Braga aligne `2` victoires sans encaisser en championnat (`3 - 0` Famalicão, `1 - 0` à Rio Ave, **`0` grosse occasion concédée sur les `3` dernières journées** avec le `0 - 1` de Nacional) et a confirmé jeudi par un `4 - 0` contre KuPS.

### Ligne 3 — Distinction selon la compétition disputée
- **État du signal** : `Cloison vérifiée et rééquilibrée`
- **Preuve factuelle** : Toutes les données chiffrées portent sur les `11` journées de Liga Portugal. La défaite de Casa Pia en Coupe (`0 - 1` Atlético) confirme son manque d'allant offensif, et le `4 - 0` de Braga contre KuPS jeudi prouve la fraîcheur mentale d'un effectif qui récupère `96.2` heures de repos.

### Ligne 4 — Pondération des buts marqués et encaissés selon l'adversaire
- **État du signal** : `Casa Pia a cédé à domicile contre le top 9 et même face au milieu de tableau (Santa Clara 0 - 1, Sporting 0 - 2, Porto 1 - 4)`
- **Preuve factuelle** : Toutes les réceptions de Casa Pia se sont soldées par une défaite, quelle que soit la stature de l'adversaire (`0 - 1` Santa Clara, `0 - 2` Sporting, `1 - 4` Porto). De son côté, Braga a dominé Famalicão (`11e`, `3 - 0`) et Rio Ave (`17e`, `1 - 0`) tout en tenant Porto/Sporting sur la pression de `2e` période (`1 - 3` contre Sporting après avoir mené `1 - 0` à la pause).

### Ligne 5 — Détection des scores récents trompeurs (gardiens et surrégime offensif)
- **État du signal** : **`Patrick Sequeira limite la casse par des exploits (8.99 à Estrela, 8.09 vs Sporting) malgré 3.6 grosses occasions subies chez lui ; Bernardo Fontes tranquille`**
- **Preuve factuelle** :
  - **Casa Pia AC** : Le score de `0 - 2` contre le Sporting aurait dû être plus lourd sans **`Patrick Sequeira` (`8.09`, `9` arrêts sur `3.31` cadrés attendus, `+1.31` !)**, déjà exceptionnel à Estrela (`8.99`, `6` arrêts, `+1.62`) et correct à Alverca (`7.11`, `4` arrêts, `-0.09`). Le mur est individuel, pas collectif.
  - **Braga** : **`Bernardo Fontes`** a passé deux soirées très calmes sous `Carvalho` (`7.75`, `3` arrêts, `+0.23` à Rio Ave ; `7.08`, `1` arrêt, `+0.04` vs Famalicão), reflet direct d'une défense qui verrouille sa surface (`0.04` et `0.23` cadré attendu subis !).

### Ligne 6 — Lecture réelle de la feuille de match (`avant H-1`)
- **État du signal** : `Casa Pia presque au complet mais sans buteur fiable (Araújo 0 but/9 tirs) ; Braga perd Carvalho au milieu mais garde Horta, Pau Víctor et Moutinho`
- **Preuve factuelle** : Casa Pia ne perd qu'`André Gomes` mais reste stérile devant. Braga doit compenser l'absence de `Carvalho` (`8` titularisations) et `Sikou Niakaté` par `Moutinho – Gorby` et le trio `Barišić – Lagerbielke – Arrey-Mbi`, déjà solide en `3-4-3`.

### Ligne 7 — Production de corners
- **État du signal** : `Contraste marqué : Braga concède très peu (2.5 corners/match) tandis que Casa Pia subit 5.0 corners chez lui (7.3 sur les 6 derniers matchs)`
- **Preuve factuelle** : Casa Pia n'obtient que `3.4` corners chez lui et en concède `7.3` en moyenne sur ses `6` dernières journées (`9 - 2` subis à Alverca, `7 - 3` contre Santa Clara). Braga contrôle territorialement (`4.9` contre `2.5` concédés sur la saison ; `8 - 0` à Rio Ave).

---

## 2. Pistes à l'essai appliquées

- **Piste 1 — Défense recomposée** : Sans `Sikou Niakaté`, Braga aligne `Barišić – Lagerbielke – Arrey-Mbi`, charnière qui vient d'enchaîner trois matchs de Liga Portugal sans concéder la moindre grosse occasion ; Casa Pia garde `Geraldes – Khaly – Sousa – Rosas`.
- **Piste 2 — Historique direct** : Non renseigné (`null`).
- **Piste 5 — Fatigue et rotation européenne (`225.2` h vs `96.2` h)** : Casa Pia est à `225.2` heures depuis son élimination en Coupe (`21/11`) ; Braga revient d'un `4 - 0` maison facile contre KuPS (`96.2` heures, sans long déplacement ni prolongation). Vérifier les titulaires à `19 h 15` UTC reste nécessaire pour confirmer l'absence de fatigue résiduelle au milieu (`Carvalho` absent).
- **Piste 6 — Enjeu réel** : Casa Pia (`16e`, `8` points, barragiste) joue sous pression devant son public de Rio Maior ; Braga (`8e`, `17` points) doit recoller au top `5` pour effacer son mauvais mois d'octobre.
- **Piste 7 — Changement d'entraîneur** : `Franclim Carvalho` dirige son **`4e` match de championnat** après le licenciement de `Carlos Vicens` (parti depuis à Lyon selon *Yahoo Actualités* `09/11`) — les `3` premiers matchs (`0 - 1` Nacional, `3 - 0` Famalicão, `1 - 0` Rio Ave) plus le `4 - 0` contre KuPS montrent une nette stabilisation défensive (`0` but encaissé sur ses `3` derniers matchs toutes compétitions confondues).
- **Piste 8 — Conditions extérieures (`10.7 °C`, humide `95 %` et `António Nobre`)** : Pelouse souple sans pluie ; `António Nobre` (`4.22` jaunes, `9` penaltys en `32` matchs) laisse le jeu se dérouler.
- **Pistes 11, 12, 16, 17 et 18** : Opposition `4-2-3-1` contre `3-4-3`. Sur `Piste 17`, Casa Pia sort d'une défaite humiliante en Coupe contre l'Atlético (`0 - 1`) pendant que Braga enchaîne `3` victoires sans encaisser (`3 - 0` Famalicão, `1 - 0` Rio Ave, `4 - 0` KuPS).
- **Piste 13 — Tendances par mi-temps avec mécanisme (`SIGNAL FORT`)** : **Braga mène rarement à la pause sous `Carvalho` (`0 - 0` MT à Rio Ave, `0 - 0` MT vs Famalicão ; `55 %` seulement de `1res` MT avec but sur la saison)** mais accélère nettement après le repos (`9 : 7` en `2e` MT sur la saison, buts à la `53e`, `67e`, `88e` vs Famalicão et `67e` à Rio Ave). Exactement à l'inverse, **Casa Pia est à `0 : 10` (`0 %` marquée / `80 %` encaissées) en `2e` mi-temps à Rio Maior !** Mécanisme : `Patrick Sequeira` tient l'équipe `45` minutes, puis la fatigue et la pauvreté offensive locale font céder le bloc après la pause (`66e`, `90+4e`, `90+2e`).
- **Piste 14 — Facteur de changement (presse locale datée)** : *Yahoo Actualités* (`09/11`) confirme le contexte de la rupture nette entre la période `Vicens` et la prise en main pragmatique de `Carvalho`.
- **Piste 19 — Mentalité selon l'état du score** : Dès qu'il est mené à domicile, Casa Pia s'effondre mentalement sans réaction (`0 - 2` Sporting, `0 - 1` Santa Clara, `1 - 4` Porto). Braga contrôle sereinement ses fins de match dès qu'il ouvre le score (`1 - 0` Rio Ave, `3 - 0` Famalicão).
- **Piste 20 — Charge physique** : `André Geraldes` (`990` min) et `David Sousa` (`947` min) côté Casa Pia ; `Bernardo Fontes` (`990` min) et `Víctor Gómez` (`840` min) côté Braga.
- **Piste 21a — Discipline × Arbitre (`António Nobre`, `4.22` jaunes)** : Risque ciblé sur `Pedro Silva Rosas` (`7` fautes, `2` jaunes en `3` matchs) côté local et `Fran Navarro` (`8` fautes, `2` jaunes) + `Sergio Barcia` (`6` fautes, `2` jaunes) côté Braga.
- **Piste 21b — Finition tir par tir (`5` derniers matchs)** :
  - *Casa Pia AC* : **Panne totale du buteur principal** — **`Henrique Araújo` (`0` but sur `9` tirs et `1.75 → 0.00` cadré attendu !)** et `Abdu Dafe` (`0` but sur `0.96 → 0.00`) sont inoffensifs ; seuls `Selvi Clua` (`2` buts sur `0.97 → 1.12`) et `João Rego` (`1` but sur `0.67 → 0.50`) cadrent proprement.
  - *Braga* : **`Pau Víctor` (`2` buts sur `2.02 → 2.43` cadrés attendus)** et **`Ricardo Horta` (`2` buts sur `1.77 → 1.52`)** portent l'attaque, tandis que `Fran Navarro` (`0` but sur `8` tirs, `0.96 → 0.08`) et `Mario Dorgeles` (`0` but sur `0.87 → 0.41`) gâchent encore des ballons.
- **Piste 22, 24 et 25 — Stabilité, scénario `0 - 0` et profil des entraîneurs** :
  - *Stabilité (`Piste 22`)* : Casa Pia englué dans un schéma stérile chez lui (`0 - 0 - 5`, `1 : 15`) face à un Braga stabilisé en `3-4-3` par `Franclim Carvalho`.
  - *Mécanisme `0 - 0` (`Piste 24`)* : **`0 - 0` à la mi-temps crédible** (`39 %` en Passe `2` : `0 - 0` MT sur les `2` derniers matchs de Braga et face à Santa Clara côté Casa Pia) si `Sequeira` s'interpose `45` minutes, mais le **`0 - 0` final est très improbable** (`0 %` de cages inviolées à domicile pour Casa Pia qui encaisse `3.00` buts par match chez lui !).
  - *Profil des entraîneurs (`Piste 25`)* : `Franclim Carvalho` a d'abord verrouillé la base défensive (`0` grosse occasion concédée en `3` matchs de Liga Portugal) avec une première période patiente puis une montée en pression progressive après la pause (`50.6` à Nacional, `44.5` vs Famalicão). `Filipe Coelho` subit systématiquement chez lui dès la perte de balle.

---

## 3. Audit des `5` derniers matchs, tri des dynamiques et Analyse Tactique

### A. Décryptage concret des `5` derniers matchs (`M-1` et `M-2` en exergue)

#### Casa Pia AC (`1` victoire, `1` nul, `3` défaites en championnat — sauvée ponctuellement par `Sequeira` à l'extérieur, naufrage à Rio Maior)
1. **`M-1` (`07/11`, Ext. à Alverca `1 - 1`, mi-temps `1 - 0`, `4-2-3-1` vs `3-4-3`)** : Ouvre par `Selvi Clua` (`36e`) puis recule tout le match (`2` corners à `9`, `20.5` contre `37.6` en `2e` MT, `Sequeira` `7.11`, `-0.09`).
2. **`M-2` (`30/10`, Dom. vs Sporting CP `0 - 2`, mi-temps `0 - 1`, `4-2-3-1` vs `4-2-3-1`) — *Enquête*** : Balayé en qualité d'occasions (`0` grosse occasion contre `3`, `0.05` cadré attendu contre `3.31` !), ne doit de ne perdre que `0 - 2` qu'aux **`9` arrêts de `Patrick Sequeira` (`8.09`, `+1.31`)**.
3. **`M-3` (`24/10`, Ext. à Estrela `2 - 0`, mi-temps `1 - 0`)** : Victoire à contre-courant sur transitions (`Rego` `31e`, `Ofori` `90+2e`) portée par un autre miracle de **`Sequeira` (`8.99`, `6` arrêts, `+1.62`)**.
4. **`M-4` (`10/10`, Dom. vs Santa Clara `0 - 1`, mi-temps `0 - 0`)** : `5` tirs seulement en `90` minutes (`0.21` cadré attendu) et défaite à la `90+2e` (`2.2` contre `66.6` entre `76–90+'`, `Mandić` `-0.90`).
5. **`M-5` (`20/09`, Ext. à Estoril `2 - 1`, mi-temps `0 - 0`)** : Renverse tardivement (`72e` `Clua`, `89e` `Pauwels`) avec `Mandić` (`8.11`, `+0.91`).

#### Braga (`2` victoires, `1` nul, `2` défaites — invaincu et imperméable depuis le virage `Carvalho` en championnat)
1. **`M-1` (`08/11`, Ext. à Rio Ave `1 - 0`, mi-temps `0 - 0`, `3-4-3` vs `4-2-3-1`) — *Enquête*** : Maîtrise totale sans rien concéder (**`0` grosse occasion subie, `0` corner concédé contre `8`, `0.20` attendu subi**, `36.2/7.4` en `1re` MT puis `38.3/4.6` en fin de match), but logique de `Ricardo Horta` (`67e`), `Bernardo Fontes` `7.75` (`+0.23`).
2. **`M-2` (`01/11`, Dom. vs Famalicão `3 - 0`, mi-temps `0 - 0`, `4-2-3-1` vs `4-2-3-1`) — *Enquête*** : Confisque le jeu de bout en bout (**`48.6/3.8` en `1re` MT, `44.5/15.3` en `2e` MT, `3` grosses occasions à `0`, `0.04` cadré attendu subi !**), déblocage patient après la pause (`Horta` `53e`, contre son camp `67e`, `Pau Víctor` `88e`).
3. **`M-3` (`25/10`, Ext. à Nacional `0 - 1`, mi-temps `0 - 1`)** : Début de `Carvalho` : pilonne (`20` tirs à `8`, `50.6` contre `21.6` en `2e` MT, `0` grosse occasion concédée !) mais tombe sur un but isolé à la `19e` (`Fontes` `-0.59`).
4. **`M-4` (`19/10`, Dom. vs Gil Vicente `1 - 2`, mi-temps `1 - 0`)** : Dernier match de `Vicens`, menait `1 - 0` (`Pau Víctor` `33e`) avant de se faire renverser en `2e` MT.
5. **`M-5` (`09/10`, Dom. vs Sporting CP `1 - 3`, mi-temps `1 - 0`)** : Même scénario sous `Vicens` : mène `1 - 0` à la pause puis s'effondre en `2e` période (`66e`, `71e`, `82e`).

### B. Tri explicite des dynamiques (`Continuent` vs `S'arrêtent`)

| Dynamiques qui CONTINUENT aujourd'hui | Dynamiques qui S'ARRÊTENT / À SURVEILLER |
|---|---|
| **La faillite à domicile de Casa Pia (`0 - 0 - 5`, `1 : 15`, `80 %` sans marquer et `0 : 10` en `2e` MT)** et la stérilité d'`Araújo` (`0.00` cadré attendu). | **Le `0` but sur coups de pied arrêtés de Braga cette saison (`0` but pour `4.67` attendus !)** pourrait enfin se débloquer face à une défense qui concède `7.3` corners/match récemment (`4` buts pris sur balles arrêtées). |
| **Le verrouillage défensif de Braga sous `Franclim Carvalho` (`0` grosse occasion concédée sur `3` journées + `4 - 0` KuPS)** et son accélération après la pause. | **Les points ramenés hors de ses bases par Casa Pia (`1 - 1` Alverca, `2 - 0` Estrela)** ne tiennent qu'aux miracles individuels de `Sequeira` et ne se reproduisent pas à Rio Maior. |

### C. Analyse Tactique (`Systèmes, duels 1-contre-1 et partage des buts par phase de jeu`)
1. **Confrontation des structures (`4-2-3-1` contre `3-4-3`)** : Braga étire le bloc de Casa Pia avec `Travassos` et `Gabri Martínez` en pistons et fixe `Geraldes / Rosas` avec `Horta` et `Pau Víctor`, pendant que `Moutinho` dicte le tempo. Casa Pia recule vite devant sa surface et dépend des relances longues vers `Araújo` et `Livolant`.
2. **Duels `1`-contre-`1` décisifs (`3` derniers matchs)** : Côté Braga, **`Pau Víctor` (`3` dribbles réussis, `3` occasions créées, `3` centres)**, **`Ricardo Horta` (`5` occasions créées, `5` centres)** et **`Gabri Martínez` (`3` dribbles réussis, `3` subis)** attaquent des défenseurs souvent éliminés à Casa Pia (**`Pedro Silva Rosas` `7` fautes, `2` jaunes ; `Seba Pérez` `4` dribbles subis ; `Benjamin Pauwels` `4` dribbles subis ; `Mohamed El Boukammiri` `4` dribbles subis**). En face, `João Rego` (`4` dribbles réussis) et `Jérémy Livolant` (`5` occasions créées, `4` centres) tenteront de passer devant `Barišić`, `Lagerbielke` (`5` fautes) et `Arrey-Mbi` (`5` fautes).
3. **Partage exact des buts par phase de jeu (`11` matchs)** :
   - *Casa Pia AC* : en attaque (`6` buts seulement), `4` dans le jeu courant (`66.7 %`, `6.35` attendus), `1` sur coup de pied arrêté (`16.7 %`, `2.17` attendus) et `1` penalty ; en défense (`20` buts), `13` dans le jeu courant (`65.0 %`, `12.42` attendus), `4` sur coups de pied arrêtés (`20.0 %`, `4.78` attendus), `2` penaltys et `1` contre son camp.
   - *Braga* : en attaque (`13` buts), `10` dans le jeu courant (`76.9 %`, `11.78` attendus), **`0` sur coup de pied arrêté (`0.0 %` pour `4.67` attendus !)**, `1` penalty et `2` contre son camp ; en défense (`11` buts), `7` dans le jeu courant (`63.6 %`, `5.73` attendus), `1` seul sur coup de pied arrêté (`9.1 %`), `1` penalty et `2` contre son camp.

---

## 4. Garde-fou contre le lissage, Verrous `1` et `2`, Boussole statistique et Note de lisibilité (`/ 10`)

1. **Verrou `1` — Plancher et plafond de buts (`Test symétrique Occasions ≠ Buts`)** :
   - **Casa Pia AC (`0` but, pourquoi pas `1` ?)** : Casa Pia est muet dans `80 %` de ses réceptions (`1` seul but en `5` matchs à Rio Maior !), a `0` but en `2e` période chez lui (`0 : 10`), vient d'être muet contre l'Atlético en Coupe et affronte un Braga à **`0` grosse occasion concédée en `3` journées**. Le scénario `0` but local est largement prioritaire.
   - **Braga (`2` buts, plancher `1`, ouverture vers `3`)** : Casa Pia prend `3.00` buts par match chez lui (`0 %` de cages inviolées à Rio Maior) et encaisse `10` buts en `5` secondes mi-temps. Sans les arrêts de **`Patrick Sequeira` (`8.09`, `8.99`)**, le plancher monterait encore plus haut ; avec lui, Braga vise logiquement `2` buts (variante `1` si `Sequeira` sort encore `7–9` arrêts, `3` si Braga marque enfin sur phase arrêtée).
2. **Verrou `2` — Cohérence Mi-temps ↔ Fin (`Score 2e mi-temps implicite = Score final − Score 1re mi-temps`)** :
   - Couple retenu : **`(0 - 2) − (0 - 0) = 0 - 2` en `2e` mi-temps** *(variante naturelle `(0 - 2) − (0 - 1) = 0 - 1` ou `0 - 1` final)*. Le `0 - 0` à la pause colle aux deux dernières entames de Braga (`0 - 0` MT à Rio Ave et vs Famalicão) et à la résistance initiale de `Sequeira` (comme `0 - 0` MT vs Santa Clara), avant le décrochage chronique de Casa Pia en seconde période (`0 : 10`).
3. **Confrontation avec la boussole statistique des scores (`2` passes)** :
   - *Passe `1` (neutre)* : `0.43 - 0.67` en `1re` période (`0 - 0` `35 %`) et `0.61 - 2.00` au final (`0 - 1` `15 %`, `0 - 2` `14 %`, `0 - 3` `9 %`, `Braga ne perd pas` `89 %`).
   - *Passe `2` (Casa Pia `0 - 0 - 5` & `0 : 10` `2e` MT vs Braga `0` grosse occ. subie/`3`m)* : `0.33 - 0.63` en `1re` MT (**`0 - 0` monte à `39 %`**) et **`0.44 - 2.23` au final (`0 - 2` passe n°1 à `16 %`, `0 - 1` `16 %`, `0 - 3` `12 %` — `Braga ne perd pas` monte à `93 %`, `Casa Pia muet` à `65 %` !)**. Convergence absolue entre l'analyse causale et la boussole.
4. **Évaluation sévère de la `Note de lisibilité du match` : `7.5 / 10` (`Match lisible sous réserve H-1`)** :
   - `1.` *Cohérence Terrain du jour + `5` derniers matchs* : **`2.0 / 2`** — `0 - 0 - 5` (`1 : 15`) à Rio Maior contre `0` grosse occasion concédée en `3` journées par Braga + `4 - 0` KuPS.
   - `2.` *Effectifs et fraîcheur ligne par ligne* : **`1.5 / 2`** — Confirmation attendue à `19 h 15` UTC que Braga aligne son onze type malgré les `96.2` heures depuis KuPS et l'absence de `Carvalho`.
   - `3.` *Alignement Tactique, Coups de pied arrêtés & Conditions* : **`1.5 / 2`** — Contrôle territorial net de Braga (`8 - 0` aux corners à Rio Ave) et duel favorable sur les couloirs (`Rosas`, `Pauwels`, `Pérez`).
   - `4.` *Sécurité Gardiens & Finition* : **`1.0 / 2`** — **`Patrick Sequeira` (`+1.62`, `+1.31`)** peut retarder l'échéance et limiter l'addition à `0 - 1` (justifiant `7.5` plutôt que `8.5`).
   - `5.` *Couverture des variantes de score* : **`1.5 / 2`** — *Braga ne perd pas et Casa Pia ne marque pas* gagne sur `0 - 1`, `0 - 2`, `0 - 3`, `0 - 4` et même `0 - 0`.
   - **Total : `7.5 / 10` (`Match lisible sous réserve H-1`).**

---

## 5. Synthèse finale

### 1. Scénario probable du match (première et deuxième mi-temps)
`Patrick Sequeira` et la prudence de `Franclim Carvalho` en début de rencontre gardent la partie fermée jusqu'à la pause (`0 - 0` à la mi-temps, variante `0 - 1`). Au retour des vestiaires, Casa Pia s'effondre comme à son habitude (`0 : 10` en `2e` MT à Rio Maior) sous les vagues de `Horta` et `Pau Víctor`, offrant un succès net aux visiteurs (`0 - 2`, variante `0 - 1` ou `0 - 3`).

### 2. Conclusion logique
Le gouffre entre un Casa Pia battu `5` fois sur `5` chez lui (`1 : 15`, `80 %` sans marquer, `0 : 10` après la pause, attaquant `Araújo` à sec) et un Braga devenu hermétique sous `Franclim Carvalho` (`0` grosse occasion concédée sur ses `3` derniers matchs de championnat) pointe directement vers **`Braga ne perd pas et Casa Pia ne marque pas`**, sous réserve de confirmer le onze de Braga à `19 h 15` UTC.

### 3. Points de fragilité et angles morts
- **Onze de Braga à `19 h 15` UTC (`96.2` h post-KuPS)** : confirmer l'alignement de `Pau Víctor`, `Ricardo Horta` et `João Moutinho` sans `Carvalho`.
- **Exploits possibles de `Patrick Sequeira`** : s'il reproduit ses `9` arrêts contre le Sporting, le score peut rester bas (`0 - 1` voire `0 - 0`), sans toutefois menacer l'axe défensif visiteur.

### 4. Estimation de bon sens sur `10` matchs
Sur `10` matchs joués dans ces conditions exactes, **Braga évite la défaite environ `9` fois (`7` à `8` victoires et `1` à `2` nuls)** et **Casa Pia reste muet environ `6` à `7` fois**.

---

## En bref (`TL;DR`)

1. **Scénario le plus probable** : Casa Pia résiste en première période grâce à `Patrick Sequeira` (`0 - 0` à la pause) puis craque après la mi-temps face à la maîtrise de Braga (`0 - 2` au final, variante `0 - 1`).
2. **Scores et issues probables par mi-temps** :
   - **À la mi-temps** : **`Score nul et vierge (0 - 0)`**
   - **Score et issue finale** : **`Victoire de Braga (0 - 2)`** *(variante `0 - 1` ; `0 - 2` en `2e` mi-temps)*
   - **`MT / Fin`** : **`X / V2`** · **`1re MT / 2e MT (séparées)`** : **`X / V2`**
3. **Prédiction causale la plus probable** : **Condition et cause :** Casa Pia à `0 - 0 - 5` chez lui (`1 : 15`, `80 %` sans marquer, `0 : 10` en `2e` MT) contre un Braga qui n'a concédé aucune grosse occasion lors de ses `3` derniers matchs de championnat (`4 - 0` KuPS jeudi) **→ Conséquence :** **Braga ne perd pas et Casa Pia ne marque pas** *(sous réserve de confirmer le onze de Braga à `19 h 15` UTC)*.
4. **Note de lisibilité du match** : **`7.5 / 10` — `Match lisible sous réserve H-1` (`2.0 + 1.5 + 1.5 + 1.0 + 1.5`) — confirmer le onze de Braga à `19 h 15` UTC**.
