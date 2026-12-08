# Coupons marché — Mardi 08/12/2026 (Branche B)

- **Source des cotes** : relevé `1xBet` du `06/12/2026` à `13 h 00` UTC, conservé dans les fichiers `cotes_causales_*.json` de ce dossier (aucune cote inventée ; les marchés absents restent à `null`). Ces cotes datent de deux jours : le coupon ci-dessous est une **version de préparation** (`16 h 30` UTC), à **affiner à `H-1`** sur les compositions officielles et une relève fraîche des cotes.
- **Cadre de décision** : seules les fiches pures scellées de `evaluations/mardi_2026_12_08_prematch_v3/` sont lues, en lecture seule. Aucune `Note B` n'est modifiée ici.
- **Pas de Ligue des Champions ce mardi dans le pack** : les matchs analysés sont du Championship, de Serie B, d'Égypte et d'Afrique du Sud. Ce coupon porte donc sur les matchs du soir du pack, pas sur une affiche de LDC.

---

## Mini cote du soir — `Combiné` (`5` sélections · Cote totale `2.616`)

- **Type de pari `1xBet` retenu** : **`Combiné`** (`5` sélections, cote combinée **`2.616`**).
- **Justification (`Règle 7`)** : cotes moyennes à `1.21`, donc très en dessous du `1.50` exigé pour qu'un `Système 4/5` rembourse la mise à une faute ; un `Système` afficherait « Gagné » en rendant moins que la mise. Le `Combiné` est la formule cohérente dans la fourchette du format **Mini cote** (combiné `2.00`–`4.00`).
- **Visuel mobile `1xBet` complet (avec vrais blasons)** : [`coupon_mini_mardi_08_12.png`](coupon_mini_mardi_08_12.png)

| # | Horaire (`UTC`) | Compétition | Match | Pari exact issu de la fiche | Cote réelle (`1xBet`, `06/12` `13 h 00`) | Justification terrain tirée de la fiche pure | Risque principal (faits de jeu et compo) |
|---|---|---|---|---:|---|---|
| `1` | `19 h 45` | Angleterre · Championship | **Wrexham – Charlton Athletic** | **Total équipe 1 : plus de 0.5 but** *(Wrexham marque)* | `1.111` | Charlton défend bas sans presser dans son `4-1-4-1`, perd vite le ballon et concède près de vingt tirs par déplacement, sans aucune cage inviolée en `9` matchs dehors ; même entraîneur et même système ce soir. Wrexham convertit au-dessus de ses occasions chez lui (remises de `Moore`, défenseurs sur ballons arrêtés). | Si `Moore` ne débute pas, la seule voie de création s'affaiblit ; un Charlton à cinq derrière ferme le jeu. |
| `2` | `19 h 45` | Angleterre · Championship | **Blackburn Rovers – Norwich City** | **Total équipe 2 : plus de 0.5 but** *(Norwich City marque)* | `1.124` | Norwich presse haut en `4-2-3-1` et attaque à gauche (`Musaba`, `Chrisene`), avec plus de trois grosses occasions créées par déplacement, contre le haut comme le bas ; en face, Blackburn est privé de son gardien titulaire et d'un ou deux centraux, et son staff change tard. | Retour de `Carter` avec un central habituel (`-0,3`) ; `Kvistgaarden`, `Musaba` et `Maghoma` tous remplaçants. |
| `3` | `19 h 45` | Angleterre · Championship | **Queens Park Rangers – Wolverhampton** | **Total équipe 1 : plus de 0.5 but** *(Queens Park Rangers marque)* | `1.33` | QPR tient le ballon en `4-4-2` de possession, attaque d'entrée et crée plus de trois grosses occasions par réception chez lui, surtout par une droite qui attaque le côté le plus ouvert de Wolves, privé de `Djiga` ; la série de dix matchs de Wolves sans encaisser plus d'un but a été bâtie contre le bas du tableau. Sa voie la plus sûre reste la balle arrêtée, où Wolves a encaissé près d'un quart de ses buts. | `Bueno` latéral gauche et `Mosquera` dans l'axe reconstituent une défense complète (`-0,1`) ; `Kone` et `Chair` tous deux absents. |
| `4` | `19 h 45` | Angleterre · Championship | **Millwall – Sheffield United** | **Total équipe 2 : plus de 0.5 but** *(Sheffield United marque)* | `1.26` | Sheffield démarre fort dehors en `4-4-2` direct vers `Bamford` et `Ayew`, avec les centres de `Burrows` à gauche : il a marqué dans `8` de ses `9` déplacements, contre le bas comme le milieu ; Millwall n'a gardé aucune cage inviolée en `6` matchs. | Sheffield à cinq derrière ferme le couloir (`-0,2`) ; `Bamford` et `Ayew` absents ensemble font tomber la cause de création. |
| `5` | `18 h 30` | Italie · Serie B | **Sampdoria – Modena** | **Total équipe 2 : plus de 0.5 but** *(Modena marque au moins un but)* | `1.25` | Modena a marqué dans ses `7` déplacements, du haut au bas du tableau, et finit ses matchs en force (banc vers la `55e`) avec sa droite face au couloir le plus poreux de la Sampdoria ; celle-ci recule après la pause (`2` buts marqués pour `6` encaissés en secondes périodes sous `D'Angelo`) et n'a gardé sa cage inviolée qu'une fois en `6` réceptions. | Si `Montevago` **et** `Ambrosino` manquent, la prédiction doit être réécrite ; `Montevago` marque au-dessus de ses occasions, un rendement qui peut retomber. |

- **Récapitulatif chiffré** : `5` paris · **`0` variante** (`Combiné`) · **Cote combinée exacte : `2.616`** (`1.111 × 1.124 × 1.33 × 1.26 × 1.25 = 2.615848…`, vérifiée par `evaluate_coupon_math` sur [`coupon_mini_mardi_08_12.json`](coupon_mini_mardi_08_12.json)).
- **Retour** : `2.616` fois la mise si les `5` passent ; `0` dès qu'un seul pari tombe (`Combiné`).

---

## Contrôle d'indépendance par axe

| Match | Ticket | Axe engagé | Doublon inter-tickets ? |
|---|---|---|---|
| Wrexham – Charlton | Mini cote | Total équipe (Wrexham) | Non (`1` seul ticket) |
| Blackburn – Norwich | Mini cote | Total équipe (Norwich) | Non (`1` seul ticket) |
| QPR – Wolves | Mini cote | Total équipe (QPR) | Non (`1` seul ticket) |
| Millwall – Sheffield United | Mini cote | Total équipe (Sheffield United) | Non (`1` seul ticket) |
| Sampdoria – Modena | Mini cote | Total équipe (Modena) | Non (`1` seul ticket) |

Aucun match n'apparaît deux fois, donc aucun axe de dépendance n'est répété entre tickets.

---

## Matchs volontairement écartés

- **`#04 Swansea – Bolton` (`8,1`), `#05 West Bromwich – Cardiff` (`8,3`), `#07 Birmingham – Watford` (`8,2`)** : les meilleures notes du soir, mais leurs paris exacts (`Swansea marque` `1.079`, `West Bromwich marque` `1.041`, `Birmingham marque` `1.045`) ne donnent qu'un combiné de `1.174` à eux trois ; même avec les deux meilleures autres lignes (`1.33` et `1.26`), le plafond de `5` paris de la Mini cote s'arrête à `1.968`, sous le plancher `2.00`. Ils restent les premières réserves à `H-1` si le format évolue.
- **`#08 West Ham – Middlesbrough`** (`7,5`) : `West Ham marque` `1.123`, plus basse que les lignes retenues, pour une note égale ; aucune raison de la préférer.
- **`#16 Ceramica – Al Mokawloon`** (`7,5`) : aucun marché nommé dans son fichier de cotes (seul le classeur `.xlsx` du relevé `19 h 48` en contient), donc cote non citable sans retraitement.
- **`#18 Orlando Pirates – Stellenbosch`** (`7,7`) : aucune ligne ouverte sur `1xBet` au relevé, aucune cote à jouer.
- **`#19 Siwelele – Durban City`** (`6,8`) et **`#14 Tala'ea El Gaish – Wadi Degla`** (`6,0`) : sous le seuil `7.0 / 10`, interdits de coupon.
- **`#09` à `#12`** : coups d'envoi déjà passés (`11 h 30` à `16 h 15` UTC).
- **`#15 National Bank – El Gouna` et `#17 Al Ittihad Alexandria – ENPPI`** : sans fiche pure (collecte échouée), donc interdits par la séparation Double-Aveugle.

---

## Points de contrôle dès la sortie des compositions (`H-1`)

Pour chaque match retenu, reprendre la condition écrite dans sa fiche ; si elle change, réanalyser selon [`methode/03`](../../methode/03_synthese_et_rendu.md) avant de valider.

- **Sampdoria – Modena (`18 h 30` UTC, `H-1` à `17 h 30`)** : vérifier que `Montevago` **ou** `Ambrosino` débute, et que `Folino` joue bien à droite. Si les deux attaquants manquent, la prédiction doit être réécrite.
- **Wrexham – Charlton (`19 h 45` UTC, `H-1` à `18 h 45`)** : vérifier que `Moore` débute, et que Charlton n'aligne pas cinq défenseurs.
- **Blackburn – Norwich (`19 h 45` UTC, `H-1` à `18 h 45`)** : vérifier si `Carter` est titulaire avec un central habituel, et si `Kvistgaarden`, `Musaba` et `Maghoma` sont tous remplaçants.
- **QPR – Wolves (`19 h 45` UTC, `H-1` à `18 h 45`)** : vérifier si `Bueno` joue latéral gauche et `Mosquera` dans l'axe, et si `Kone` et `Chair` sont absents ensemble.
- **Millwall – Sheffield United (`19 h 45` UTC, `H-1` à `18 h 45`)** : vérifier si Sheffield aligne cinq défenseurs, si `Peck` est titulaire, et si `Bamford` et `Ayew` sont absents ensemble.
- **Réserves à réévaluer à `H-1`** : `Swansea marque` (`1.079`), `West Bromwich marque` (`1.041`), `Birmingham marque` (`1.045`), `West Ham marque` (`1.123`) — notes `7,5` à `8,3`, à réintégrer seulement si le format le permet avec les cotes relevées à ce moment.

[SubQ Savant 1.4 Free — OpenCode]
