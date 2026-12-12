# Reverse-analyse symétrique — Mardi `01 décembre 2026` (`Campagne 10` : `15` fiches `H-1` + `3` coupons + `9` matchs écartés)

- **Source brute officielle des résultats (`24 / 24` matchs terminés)** : [`final_results_24_mardi_2026_12_01.json`](data/final_results_24_mardi_2026_12_01.json) (relevé post-match du `01/12/2026` à `22:02 UTC`).
- **Références figées avant coup d'envoi** : [`SYNTHESE_H1_MARDI_01_12.md`](../mardi_2026_12_01_h1/SYNTHESE_H1_MARDI_01_12.md) (Branche A pure, `0` cote), [`SYNTHESE_PREMATCH_24_MATCHS_MARDI_01_12_V3.md`](../mardi_2026_12_01_prematch_v3/SYNTHESE_PREMATCH_24_MATCHS_MARDI_01_12_V3.md), et [`COUPONS_MARDI_01_DEC_2026.md`](../mardi_2026_12_01_marche_v3/COUPONS_MARDI_01_DEC_2026.md) (Branche B).

---

## 1. Bilan chiffré global (Analyse pure `Branche A` et Coupons `Branche B`)

### 1.1 Bilan sportif (`Branche A` — `14` matchs retenus `>= 7,0 / 10` + `#11` dégradé à `6,5 / 10`)

- **Prédictions causales principales (`14` matchs `>= 7,0 / 10`)** : **`10 / 14` (`71,4 %`) entièrement validées** (`#02`, `#03`, `#04`, `#05`, `#06`, `#08`, `#13`, `#15`, `#20`, `#24`), **`2` validations partielles** (`#17` victoire Chesterfield validée sur `18` tirs à `0`, mais `5` corners au lieu de `6+` ; `#07` but en `2e` mi-temps validé, mais défaite lourde `3 - 0` de Leicester), et **`2` échecs nets sur le levier corners** (`#12 Plymouth 2 - 2 Bromley` à `4 - 4` corners ; `#09 Mansfield 0 - 2 Stockport` à `4 - 2` corners malgré un scénario `0 - 0` MT → `0 - 2` Fin parfait !).
- **Repères de rythme (`15` fiches `H-1`)** :
  - **`MT / Fin`** : **`3 / 15`** exacts (`#02 V1/V1`, `#09 X/V2`, `#24 V1/V1`), soit **`5 / 15`** variantes incluses (`#06 X/X` et `#11 X/V1`).
  - **`1re MT / 2e MT` séparées** : **`3 / 15`** exacts (`#02 V1/X`, `#09 X/V2`, `#24 V1/V1`).
- **Efficacité du filtre d'exclusion (`9` matchs restés `< 7,0 / 10`)** : **`6 / 6` `PASSE TON TOUR` sauveurs** (`#10`, `#14`, `#16`, `#18`, `#22`, `#23`) + **`#01 Coventry 2 - 0 Ipswich` (`6,5 / 10`) sauveur** (Ipswich n'a pas marqué).

### 1.2 Bilan des `3` coupons (`Branche B`) — Le constat qui saute aux yeux

| Coupon | Résultat brut | Paris gagnés | Paris perdus (cause unique) |
| :--- | :---: | :--- | :--- |
| **Coupon Complet (`12` paris, cote `8.26`)** | **`10 / 12` (`83,3 %`)** | `#04 X2`, `#07 2e MT +0.5`, `#15 Cor Barnet`, `#03 Wycombe +0.5`, `#08 1X`, `#17 1X`, `#20 1X`, `#24 1X`, `#13 2e MT +0.5`, `#05 Cor Bradford +4.5` | **`#12 Cor Plymouth` (`4 - 4`)**, **`#09 Cor Stockport +4.5` (`2`)** |
| **Coupon Sûr (`4` paris, cote `2.11`)** | **`3 / 4` (`75,0 %`)** | `#04 X2`, `#07 2e MT +0.5`, `#15 Cor Barnet` (`8 - 6`) | **`#12 Cor Plymouth` (`4 - 4`)** |
| **Coupon High-Risk (`6` paris, cote `25.15`)** | **`4 / 6` (`66,7 %`)** | `#20 Victoire Grimsby` (`1.73`), `#24 Victoire York` (`2.01`), `#13 2e MT +1.5` (`1.63`), `#05 Cor Bradford +5.5` (`1.65`) | **`#09 Cor Stockport` (`4 - 2`)**, **`#17 Cor Chesterfield +5.5` (`5 - 2`)** |

> **Constat central de la soirée** : **`100 %` des échecs de nos `3` coupons (`#12`, `#09`, `#17`) viennent de paris sur les corners.** En dehors de ces `3` matchs mal filtrés sur les corners (`4` lignes distinctes perdues : `#12` vainqueur, `#09` `+4.5` et vainqueur, `#17` `+5.5`), **tous nos autres choix de coupons (`issues`, `doubles chances`, `buts par mi-temps` et `2` bons paris corners `#15` et `#05`) ont fait `10 / 10` (`100 %`) sur le Coupon Complet et `14 / 14` lignes distinctes sur l'ensemble des `3` coupons !**

---

## 2. Diagnostic chirurgical : pourquoi le piège des corners a encore frappé (`Cause n°11`)

La frontière « chute des corners en avance précoce de `+2` buts » **existait déjà** dans la [`Ligne 7`](../../methode/02_checklist_active.md#ligne-7--production-de-corners-jeu-dailes-dominant-contre-bloc-bas-ou-favori-mené--et-chute-en-avance-large). Alors **pourquoi n'a-t-elle pas empêché `#12 Plymouth`, `#17 Chesterfield` et `#09 Stockport` de passer dans nos prédictions principales et nos coupons ?**

1. **Parce que c'était un simple conseil sans verrou bloquant** : sur **`#12 Plymouth – Bromley`**, l'analyste a littéralement écrit dans la case *Risque principal* : *« Avance rapide de deux buts poussant Plymouth à gérer sans attaquer les couloirs »* — tout en validant quand même **`Corners Plymouth` à `8,0 / 10` dans le Coupon Sûr**, alors que la même fiche prédisait `V1 / V1` et `2+` buts locaux face à un Bromley tombé à `4/11` ! Plymouth a marqué à la `2e` et à la `24e` (`2 - 0`), a reculé (`47,7 %` de ballon) et fini à **`4 - 4`** aux corners.
2. **Parce qu'on a aussi oublié deux autres freins sur les corners** :
   - **Domination sans urgence après le `1 - 0` (`#17 Chesterfield 1 - 0 Exeter`)** : face à un Exeter qui finit à **`0` tir en `90` minutes**, Chesterfield a contrôlé le ballon (`71,4 %`, `18` tirs) mais sans jamais être menacé après son ouverture du score (`57e`), restant bloqué à **`5` corners** (`5 - 2`, à `1` corner du `5,5+`).
   - **Rafales de vent fortes (`>= 50` km/h) + ouverture du score visiteuse (`#09 Mansfield 0 - 2 Stockport`)** : sous rafales à **`58,7`–`61,6` km/h**, les centres aériens et renversements sur les ailes perdent leur précision ; Stockport a attendu son heure, ouvert le score à la `65e` puis doublé à la `85e` avec seulement **`2` corners** (`4 - 2` Mansfield) — alors que le scénario de score (`0 - 0` MT → `0 - 2` Fin) était parfait !
3. **Preuve par contraste avec les `2` paris corners qui ONT GAGNÉ (`#15 Barnet` et `#05 Bradford`)** :
   - **`#15 Barnet 3 - 0 Rotherham` (`8 - 6` corners)** : le meilleur buteur `Tshimanga` (`10` buts) était **hors feuille** → Barnet n'a pas plié le match tôt (`0 - 0` jusqu'à la `42e`) et a dû pilonner le couloir droit sans `Denzel Hall` pour obtenir `8` corners.
   - **`#05 Bradford 1 - 1 MK Dons` (`8 - 7` corners)** : privé de `Sarcevic`, Bradford est resté accroché à **`1 - 1`** toute la seconde mi-temps → poussée continue jusqu'à `8` corners.

**Conclusion directe** : la méthode ajoute dès ce soir un **Verrou bloquant sur les corners (`Cause n°11`)** dans `02_checklist_active.md` (`Ligne 7`), `03_synthese_et_rendu.md` (`§1 Ligne 7` & `Verrou 3`) et `07_index_erreurs_predictions.md`.

---

## 3. Reverse-analyse symétrique des `15` matchs `H-1` (réussites exactes ET échecs)

### `#02` Leyton Orient `2 - 1` Peterborough United (`MT 1-0 | 2e 1-1` · Cor `3-2` · Tirs `13(4)-12(3)`)
- **Prédit (`7,5 / 10`)** : `V1 / V1`, `1re/2e V1 / X`, *Leyton Orient ne perd pas* (hors coupons car coup d'envoi `19:00 UTC`).
- **Verdict** : **VALIDÉ + `MT/Fin` et `1re/2e` EXACTS (`V1/V1` et `V1/X`)**.
- **Pourquoi ça a tenu** : Orient alignait le onze intact du `4 - 1` (`57,2 %` de ballon) contre un Peterborough privé d'`Owura Edwards` et `Sam Hughes`. Ouverture logique de `Dane Scarlett` (`36'`), égalisation visiteuse uniquement sur penalty (`Harry Leonard 79'`), puis but vainqueur dans le temps additionnel (`Fin Stevens 90'+2'`). *Nuance* : le levier secondaire « corners Peterborough » a échoué (`2` corners seulement) car sans `Owura Edwards`, Peterborough n'avait plus de percussion sur son aile.

### `#03` Barnsley `2 - 2` Wycombe Wanderers (`MT 1-0 | 2e 1-2` · Cor `7-4` · Tirs `18(5)-11(4)`)
- **Prédit (`7,5 / 10`)** : `V2 / V2`, *Wycombe marque au moins `1` but* (Coupon Complet : `Wycombe +0.5` **GAGNÉ**).
- **Verdict** : **Prédiction causale VALIDÉE** (Wycombe marque `2` buts et ne perd pas) ; écart sur la `1re` MT (`1 - 0` Barnsley au lieu de `V2`).
- **Pourquoi l'écart en `1re` MT** : Wycombe a subi la fatigue de son enchaînement avant la pause (`Luke Alker 36'`), mais a confirmé sa régularité offensive (`17e` match consécutif avec but) dès la reprise (`Onyedinma 49'`, `Mothersille 65'`) face à un Barnsley privé d'`Arley Kay` et `Patrick Kelly`, avant que Barnsley ne pousse (`18` tirs, `7` corners) pour égaliser à la `85e` (`Ben Touré`).

### `#04` Blackpool `0 - 2` Luton Town (`MT 0-2 | 2e 0-0` · Cor `3-3` · Tirs `7(2)-16(5)`)
- **Prédit (`8,0 / 10`)** : `X / V2`, *Luton ne perd pas et `2+` buts* (Coupon Sûr & Complet : `X2` **GAGNÉ**).
- **Verdict** : **Prédiction causale VALIDÉE** (`0 - 2` net) ; écart sur la mi-temps (`0 - 2` réel au lieu de `X`).
- **Pourquoi le `0 - 2` dès la pause (`Cause n°9`)** : exactement le scénario redouté en `Cause n°9` ! Le `11/11` intact de Luton (`63,6 %` de ballon, `16` tirs à `7` sous `1,4` mm de pluie) n'a pas attendu la `2e` mi-temps pour punir la charnière locale privée d'`Oliver Casey` (`Nahki Wells 16'`, `Isaiah Jones 29'`), puis a verrouillé en `2e` mi-temps (`0 - 0`). À `H-1`, la perte d'un central `16/16` face à une attaque intacte devait déplacer les buts dès la `1re` MT.

### `#05` Bradford City `1 - 1` Milton Keynes Dons (`MT 1-1 | 2e 0-0` · Cor `8-7` · Tirs `8(3)-14(4)`)
- **Prédit (`7,0 / 10`)** : `X / V1`, *Bradford obtient au moins `6` corners* (Complet `+4.5` **GAGNÉ**, High-Risk `+5.5` `1.65` **GAGNÉ**).
- **Verdict** : **Prédiction causale VALIDÉE (`8` corners)** ; écart sur la victoire finale (`1 - 1` au lieu de `V1`).
- **Pourquoi les corners ont marché et pourquoi `1 - 1`** : le gardien remplaçant de MK Dons (`Craig MacGillivray`, pointé à `H-1` après le forfait de `Will Dennis`) a marqué contre son camp (`20'`), puis `Aaron Collins` a égalisé dans le temps additionnel (`45'+6'`). Privé d'`Antoni Sarcevic`, Bradford a manqué de tranchant axial pour marquer en `2e` MT (`8` tirs seulement), ce qui a maintenu le `1 - 1` et alimenté **`8` corners** locaux (`8 - 7` au total).

### `#06` Burton Albion `1 - 1` Wigan Athletic (`MT 0-0 | 2e 1-1` · Cor `3-0` · Tirs `10(4)-4(2)`)
- **Prédit (`7,0 / 10` promu `H-1`, hors coupons)** : `X / V2` (var. `X / X`), *Wigan marque au moins `1` but* (avantage `2e` MT).
- **Verdict** : **Prédiction causale VALIDÉE + variante `X / X` (`0 - 0` MT → `1 - 1`) EXACTE**.
- **Pourquoi** : entame fermée (`0 - 0` MT), puis Wigan profite de ses retours (`Power`, `Burns`, `Saydee`) et du banc court de Burton pour ouvrir le score à la `71e` (`Jon Mellish`), avant que Burton (poussant chez lui, `10` tirs) n'arrache l'égalisation à la `88e` (`Mark O'Mahony`).

### `#07` Cambridge United `3 - 0` Leicester City (`MT 2-0 | 2e 1-0` · Cor `5-3` · Tirs `14(5)-18(3)`)
- **Prédit (`8,0 / 10`)** : `X / V2`, *Au moins `1` but en `2e` MT et Leicester ne perd pas* (Coupon Sûr & Complet : `2e MT +0.5` **GAGNÉ**).
- **Verdict** : **Pari `2e MT +0.5` VALIDÉ (`Zak Bradshaw 79'`)**, mais **ÉCHEC SPORTIF SÉVÈRE sur l'issue (`3 - 0` Cambridge !)**.
- **Pourquoi cet énorme écart (`3 - 0` avec `23,8 %` de possession !)** :
  1. **Double coup précoce (`13'` `Ball`, `17'` `Ahadme`)** : Cambridge a frappé deux fois en `4` minutes dès le premier quart d'heure, renversant tout le plan de match.
  2. **Piège `Piste 16` + `Cause n°3` (possession stérile)** : une fois devant `2 - 0`, Cambridge a fermé l'axe avec **`23,8 %` de ballon** et laissé Leicester tourner autour (`76,2 %` de possession, **`18` tirs mais seulement `3` cadrés** !), avant de planter le `3 - 0` en contre (`79'`).
  3. **Leçon `H-1`** : le passage de Cambridge en `4-2-3-1` avec `Knight` et `Lavery` sur le banc ne l'a pas rendu inoffensif en transition ; sur-confiance sur le statut de Leicester à l'extérieur (`Note B` montée à `8,0` malgré une `Note A` à `6,5`).

### `#08` Huddersfield Town `1 - 0` Stevenage (`MT 1-0 | 2e 0-0` · Cor `5-1` · Tirs `21(7)-7(1)`)
- **Prédit (`7,5 / 10`)** : `X / V1`, *Huddersfield ne perd pas et marque `1+` but* (`5+` corners locaux) (Complet `1X` **GAGNÉ**).
- **Verdict** : **Prédiction causale + corners (`5 - 1`) 100 % VALIDÉS** (`1 - 0`, `21` tirs dont `7` cadrés contre `1` seul tir cadré de Stevenage).
- **Pourquoi le but est tombé dès la `40e` (`MT 1 - 0`)** : le forfait surprise du capitaine défensif `Carl Piergianni` (remplacé par le milieu `Daniel Phillips`) a fissuré le bloc visiteur avant la pause (`Sean Roughan 40'`), pendant que les `+43` heures de repos d'Huddersfield ont étouffé Stevenage jusqu'à la fin.

### `#09` Mansfield Town `0 - 2` Stockport County (`MT 0-0 | 2e 0-2` · Cor `4-2` · Tirs `8(3)-7(3)`)
- **Prédit (`7,5 / 10`)** : **`X / V2` (`0 - 0` MT → `0 - 2` Fin)**, *Fort volume de corners Stockport (`5`–`6+` et avantage)* (Complet `+4.5` **PERDU**, High-Risk `Vainqueur Stockport` **PERDU**).
- **Verdict** : **Scénario de score et mi-temps (`X / V2`, `0 - 0` → `0 - 2`) PARFAITS**, mais **ÉCHEC TOTAL sur les corners (`2` seulement, `4 - 2` Mansfield)**.
- **Pourquoi l'échec corners (`Cause n°11`)** : (1) rafales à `58,7`–`61,6` km/h déréglant le jeu de centres aériens (`Piste 8` / `Piste 23`), et (2) Stockport a marqué cliniquement en `2e` MT (`Kyle Wootton 65'`, `Lewis Fiorini 85'`) sur seulement `7` tirs sans jamais avoir à assiéger la surface. L'erreur est d'avoir misé sur les corners au lieu du scénario `2e MT / X2` qui était le vrai moteur lu dans la fiche.

### `#11` Oxford United `2 - 1` Sheffield Wednesday (`MT 1-1 | 2e 1-0` · Cor `3-7` · Tirs `15(3)-13(3)`)
- **Prédit (`6,5 / 10` dégradé `H-1`, hors coupons)** : `X / X` (ou `X / V1`), *Oxford ne perd pas*.
- **Verdict** : **Observation validée (`2 - 1`, variante `X / V1` exacte)** ; le déclassement sous `7,0` était prudent vu l'absence de `Brannagan` (`Sheffield Wed.` a ouvert à la `19e`, puis `Sibley 43'` et `O'Donkor 59'` ont retourné le match).

### `#12` Plymouth Argyle `2 - 2` Bromley (`MT 2-0 | 2e 0-2` · Cor `4-4` · Tirs `12(4)-11(4)`)
- **Prédit (`8,0 / 10`)** : `V1 / V1`, *Domination nette de Plymouth aux corners* (Coupon Sûr & Complet : `Corners Plymouth` **PERDU**, `4 - 4`).
- **Verdict** : **ÉCHEC MAJEUR (`Cause n°11` + `Piste 19` Profil 3)** — casse le Coupon Sûr (`3/4`) et le Coupon Complet (`10/12`).
- **Pourquoi** : (1) nos `4` retours titulaires ont frappé trop tôt (`Mathias Ross 2'`, `Aribim Pepple 24'`), éteignant immédiatement la production de corners (`4 - 4` final aux corners) ; (2) en relâchant à `2 - 0` (`47,7 %` de ballon), Plymouth a laissé un Bromley remanié revenir deux fois sur la puissance aérienne de son défenseur central `Omar Sowunmi` (`64'`, `86'`). **Preuve absolue qu'un favori annoncé `V1/V1` contre un onze diminué ne doit JAMAIS porter une prédiction corners principale.**

### `#13` Reading `1 - 2` Doncaster Rovers (`MT 0-0 | 2e 1-2` · Cor `8-5` · Tirs `14(4)-9(4)`)
- **Prédit (`7,5 / 10`)** : `V1 / V1`, *But en `2e` MT dans un match ouvert (`+2,5` et les deux marquent)* (Complet `2e MT +0.5` **GAGNÉ**, High-Risk `2e MT +1.5` `1.63` **GAGNÉ**).
- **Verdict** : **Prédiction causale 100 % VALIDÉE** (`0 - 0` MT puis **`3` buts en `13` minutes** : `Hanlan 81'`, `Knight 86'`, csc `Jamie Reid 90'+4'`) ; écart sur le vainqueur (`1 - 2` au lieu de `V1`).
- **Pourquoi la bascule pour Doncaster** : Reading a monopolisé le ballon (`69,4 %`, `8` corners) sans concrétiser avant la `86e`, pendant que Doncaster (`+43` h de repos, `Piste 5`) a gardé la lucidité en fin de match pour punir à la `81e` puis bénéficier du contre-son-camp de la `94e` (`Cause n°7`).

### `#15` Barnet `3 - 0` Rotherham United (`MT 1-0 | 2e 2-0` · Cor `8-6` · Tirs `17(6)-13(6)`)
- **Prédit (`8,0 / 10`)** : `X / V1`, *Fort volume de corners Barnet (`6+` et vainqueur)* (Coupon Sûr & Complet : `Corners Barnet` **GAGNÉ**).
- **Verdict** : **Prédiction causale 100 % VALIDÉE (`8 - 6` corners, `3 - 0` final)**.
- **Pourquoi ce pari corners a tenu (contrairement à `#12`)** : privé de `Tshimanga` (`10` buts), Barnet a mis `42` minutes à ouvrir le score (`Charlie Lakin 42'`), ce qui l'a obligé à attaquer sans cesse le couloir droit visiteur privé de `Denzel Hall` (`Brandon Williams`) et à cumuler `8` corners avant de dérouler (`Maskell 56'`, `Williams 90'+2'`).

### `#17` Chesterfield `1 - 0` Exeter City (`MT 0-0 | 2e 1-0` · Cor `5-2` · Tirs `18(3)-0(0)`)
- **Prédit (`7,5 / 10`)** : `V1 / V1`, *Victoire de Chesterfield* (`+6` corners locaux) (Complet `1X` **GAGNÉ**, High-Risk `Chesterfield +5.5 corners` **PERDU** à `1` corner près : `5 - 2`).
- **Verdict** : **Victoire Chesterfield 100 % VALIDÉE (`18` tirs à `0` !)**, mais **`5,5+` corners raté à `1` corner (`5`)**.
- **Pourquoi** : Exeter (`377` km, `3` forfaits) n'a pas tenté **un seul tir** (`28,6 %` de ballon), défendant dans l'axe ; une fois devant à la `57e` (`Mandeville`), Chesterfield n'avait plus aucune pression adverse pour forcer des débordements en fin de match. Le levier pur était **Victoire Chesterfield**, pas le seuil haut `5,5+` corners.

### `#20` Grimsby Town `2 - 1` Colchester United (`MT 0-1 | 2e 2-0` · Cor `8-4` · Tirs `17(4)-6(3)` · `1` RC visiteur)
- **Prédit (`7,5 / 10`)** : `V1 / V1`, *Victoire de Grimsby* (`2+` buts et `6+` corners) (Complet `1X` **GAGNÉ**, High-Risk `Victoire Grimsby` `1.73` **GAGNÉ**).
- **Verdict** : **Prédiction causale 100 % VALIDÉE (`2 - 1`, `8` corners)** ; écart `1re` MT (`0 - 1` dès la `12e`).
- **Pourquoi la remontada parfaite (`Ligne 6` en action !)** : mené tôt (`Iandolo 12'`) face au jeu haché de Colchester (`4` jaunes + carton rouge de `Ben Perry` à la `74e`), Grimsby a renversé la fin de match grâce aux **deux finisseurs frais laissés sur le banc à `H-1` que nous avions nommés (`Josh Andrews 82'`, `Charles Vernam 90'`)** !

### `#24` York City `4 - 1` Shrewsbury Town (`MT 2-0 | 2e 2-1` · Cor `8-4` · Tirs `11(4)-11(4)`)
- **Prédit (`7,5 / 10`)** : `V1 / V1` et `1re/2e V1 / V1`, *Victoire de York City (`2+` buts devant `Will Brook`)* (Complet `1X` **GAGNÉ**, High-Risk `Victoire York` `2.01` **GAGNÉ**).
- **Verdict** : **Prédiction causale + `MT/Fin` + `1re/2e` 100 % VALIDÉS (`4 - 1`, `MT 2-0`, `2e 2-1`)**.
- **Pourquoi** : confirmation d'école de la `Ligne 5` (`Will Brook -6,94`) × `Piste 5` (onze visiteur figé `3` matchs en `7` jours) : York marque dès la `9e` (penalty `Ollie Pearce`), double à la `43e` (`Josh Stones`), provoque un csc (`67e`) et conclut à la `89e` (`Fallowfield`).

---

## 4. Contrôle des `9` matchs écartés (`Note B < 7,0 / 10`)

| `#` | Match | Note pré-match | Résultat réel (`MT / 2e`) | Verdict du filtre d'exclusion |
| :---: | :--- | :---: | :---: | :--- |
| `01` | Coventry – Ipswich | `6,5` *(Ipswich marque)* | `2 - 0` (`1-0 / 1-0`) | **SAUVEUR** : Ipswich muet (`2` tirs cadrés). |
| `19` | Gillingham – Swindon | `6,5` *(`X / V1`)* | `1 - 0` (`0-0 / 1-0`, but `87e`) | Observation juste (but très tardif face à `Ripley`). |
| `21` | Newport – Walsall | `6,5` *(`V1 / X`, `1re/2e V1/V2`)* | `2 - 2` (`2-0 / 0-2`) | Observation **parfaite** sur l'asymétrie des mi-temps ! |
| `14` | Accrington – Crewe | `5,5 PASSE TON TOUR` | `0 - 2` (`0-1 / 0-1`) | **SAUVEUR** (inverse du `V1/X` indicatif). |
| `16` | Cheltenham – Rochdale | `5,0 PASSE TON TOUR` | `1 - 2` (`0-2 / 1-0`) | **SAUVEUR** (inverse du `V1/X` indicatif). |
| `18` | Crawley – Port Vale | `5,0 PASSE TON TOUR` | `0 - 3` (`0-1 / 0-2`) | **SAUVEUR** (la pire attaque dehors gagne `0 - 3`). |
| `22` | Northampton – Fleetwood | `5,0 PASSE TON TOUR` | `0 - 1` (`0-0 / 0-1`, `0-11` cor.) | **SAUVEUR** (`0 - 11` aux corners). |
| `10` | Notts County – Wimbledon | `4,5 PASSE TON TOUR` | `1 - 1` (`1-0 / 0-1`) | **SAUVEUR** (match indécis confirmé). |
| `23` | Oldham – Bristol Rovers | `4,5 PASSE TON TOUR` | `0 - 0` (`0-0 / 0-0`, `0` tir cadré local) | **SAUVEUR** (choc de crise fermé). |

---

## 5. Correctifs méthodologiques verrouillés suite à cette soirée

1. **Nouveau Verrou bloquant sur les corners (`Cause n°11` dans `07_index_erreurs_predictions.md`, `Ligne 7` dans `02_checklist_active.md` et `§1 Ligne 7 / Verrou 3` dans `03_synthese_et_rendu.md`)** :
   - **Interdiction n°1** : ne jamais choisir les corners d'un favori comme prédiction principale (`>= 7,5 / 10` ou coupon) si la fiche prédit déjà une avance dès la `1re` mi-temps (`V1/V1` ou `V2/V2`) avec ses finisseurs présents face à une défense affaiblie (`#12 Plymouth`, `#17 Chesterfield`).
   - **Interdiction n°2** : sous rafales de vent `>= 50` km/h (`#09 Mansfield – Stockport` `58,7`–`61,6` km/h), interdiction de faire des corners d'une équipe à l'extérieur la prédiction principale (`Piste 23` enrichie).
   - **Condition positive** : un levier corners `>= 7,5 / 10` exige un frein identifié devant le but (buteur absent comme `Tshimanga` sur `#15 Barnet`, créateur absent / score accroché comme `#05 Bradford`, gardien chaud ou bloc bas solide).
2. **Rappel strict `Cause n°9` (`#04 Blackpool 0 - 2 Luton`)** : quand un `11/11` intact attaque une défense privée de son central `16/16` (`Oliver Casey`), ne pas lisser la `1re` MT à `X`.
3. **Prudence sur la `Note B` (`#07 Cambridge 3 - 0 Leicester`)** : ne pas monter une `Note B` à `8,0 / 10` sur une double jambe contenant « favori extérieur ne perd pas » quand la `Note A` reste à `6,5`.

[Gemini 4 Neon (Medium) — Antigravity]

---

## 6. Complément du `12/12/2026` — les `9` matchs écartés enfin reverse-analysés individuellement

- **Périmètre** : les `9` matchs restés `< 7,0 / 10` de cette campagne (`#01`, `#10`, `#14`, `#16`, `#18`, `#19`, `#21`, `#22`, `#23`), reverse-analysés en fiches dédiées le `12/12/2026` (`NN_reverse_<slug>.md` dans ce dossier, dossiers oracles dans `dossiers/`, résumé `_resume_batch_complement.json`). Référence figée : la fiche pré-match `v3` — ces matchs n'ont pas de fiche `H-1`. Les sections `1` à `5` ci-dessus restent inchangées.
- **Bilan du complément** : `0` réussite pleine, `2` partiels (`#19` Gillingham : victoire et score exact, mais `5` corners au lieu de `6+` ; `#21` Newport : asymétrie temporelle exacte, mais scores doublés par mi-temps et `5` corners au lieu de `11+` annoncés), `1` échec (`#01` Coventry : Ipswich ne marque pas), `6` refus de prédire (`#10`, `#14`, `#16`, `#18`, `#22`, `#23`) jugés contre leur scénario indicatif — refus défendables sur les informations de la veille dans les `6` cas, les compositions officielles non relues à `H-1` étant ce qui aurait pu rouvrir l'analyse (retour de `Roberts` buteur à `Notts County`, bloc neuf de Rochdale à Cheltenham).
- **Exactitudes automatiques du complément** (scénarios indicatifs inclus, à ne pas lire comme des prédictions engagées) : score final exact `1/9`, score à la pause exact `3/9`, `MT / Fin` juste `3/9`, `1re MT / 2e MT` juste `3/9`, buts annoncés `16` contre `18` réels, écart final d'un seul but sur `4/9` matchs (détail dans [`agregat_campagne.md`](data_previsions/agregat_campagne.md), régénéré après corrections).
- **Relecture indépendante (Verrou 3)** : boucle de relecteurs neufs sur les `9` fiches — tour 1 : `16` défauts, tour 2 : `6`, tour 3 : `4`, tour 4 : `11`, tour 5 : `3`, tour 6 : `3`, tour 7 : `2` non bloquants, tour 8 : **`AUCUN DÉFAUT`** (rapports dans `.GCC/branches/verrou3_reverse110/mardi01complement_tour*.md`). Les corrections ont porté surtout sur la complétude des verdicts de pistes en section 6, des minutes de remplacements mal reliées aux buts, et des attributions par joueur absentes des dossiers.
- **Purge** : le cache des pages du complément (`cache_ssr/`, créé pour cette reverse) a été supprimé après le tour sans défaut ; les oracles compacts (`data_resultats/`, `dossiers/`, résumé JSON) sont conservés. Le pack pré-match de la campagne avait déjà été purgé antérieurement (seules les fiches `.md` subsistent).

[Muse Ember 1.1 Free — OpenCode]
