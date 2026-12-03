# Parcours complet et Reverse-analyse des `17` matchs — Le sacre paradoxal du Paris Saint-Germain en Ligue des Champions `2024/2025`

- **Question de départ du mainteneur** : *Comment une équipe dotée d'un tel talent individuel et d'une telle puissance offensive a-t-elle pu trébucher six fois en chemin avant de remporter la Ligue des Champions `5 - 0` contre l'Inter ?*
- **Périmètre vérifié sur données primaires** : les **`17` rencontres officielles** du PSG en Ligue des Champions `2024/2025` (du `18 septembre 2024` contre Gérone au `31 mai 2025` contre l'Inter à Munich), croisées avec notre [étude dédiée au huitième de finale contre Liverpool](REVERSE_ANALYSE_LIVERPOOL_PSG_MARS_2025.md).

---

## Vue d'ensemble : une saison coupée en `3` actes et `4` causes de trébuchement bien distinctes

Le parcours parisien (`11` victoires, `1` nul, `5` défaites, `38` buts marqués contre `15` encaissés) démontre pourquoi il ne faut **jamais résumer une équipe à une étiquette unique** (« machine offensive » ou « équipe fragile »). En réalité, le PSG de septembre `2024` et celui de février–mai `2025` ne jouaient ni avec les mêmes finisseurs, ni avec la même organisation axiale, ni avec le même rendement de gardien — et **chacun de ses six accrocs s'explique par une cause mécanique différente**.

| # | Date | Phase | Affiche | Score | Tirs (Cadrés) | Buts attendus | Grosses occ. (ratées) | Bilan gardien PSG | Bilan gardien adverse |
|---|---|---|---|---|---|---|---|---|---|
| `01` | `18/09/2024` | Ligue `J1` | **PSG** – Gérone | **`1 - 0`** | `26 - 3` (`5 - 1`) | `2.10 - 0.25` | `3 - 1` (`3 - 1`) | Safonov `+0.09` | Gazzaniga **`+2.10`** (`5` arr., c.s.c. `90e`) |
| `02` | `01/10/2024` | Ligue `J2` | Arsenal – **PSG** | **`2 - 0`** | `6 - 10` (`5 - 2`) | `0.71 - 0.40` | `1 - 0` (`0 - 0`) | Donnarumma **`-0.39`** | Raya `+0.11` |
| `03` | `22/10/2024` | Ligue `J3` | **PSG** – PSV Eindhoven | **`1 - 1`** | `26 - 8` (`8 - 3`) | `2.57 - 0.25` | `5 - 1` (`5 - 1`) | Donnarumma **`-0.47`** | Benítez `+0.25` (`7` arr.) |
| `04` | `06/11/2024` | Ligue `J4` | **PSG** – Atlético Madrid | **`1 - 2`** | `22 - 4` (`9 - 3`) | `2.12 - 0.67` | `3 - 2` (`2 - 0`) | Donnarumma **`-0.79`** | Oblak **`+0.51`** (`8` arr.) |
| `05` | `26/11/2024` | Ligue `J5` | Bayern Munich – **PSG** | **`1 - 0`** | `18 - 11` (`7 - 3`) | `2.41 - 0.77` | `5 - 2` (`4 - 2`) | Safonov `+0.86` (`6` arr.) | Neuer `+0.23` *(rouge Dembélé `57e`)* |
| `06` | `10/12/2024` | Ligue `J6` | Salzbourg – **PSG** | **`0 - 3`** | `3 - 15` (`1 - 8`) | `0.15 - 3.18` | `1 - 8` (`1 - 5`) | Donnarumma `+0.10` | Schlager `+0.18` |
| `07` | `22/01/2025` | Ligue `J7` | **PSG** – Manchester City | **`4 - 2`** | `26 - 9` (`9 - 6`) | `2.81 - 1.76` | `8 - 4` (`4 - 2`) | Donnarumma `+0.44` (`5` arr.) | Ederson `-0.26` |
| `08` | `29/01/2025` | Ligue `J8` | VfB Stuttgart – **PSG** | **`1 - 4`** | `10 - 13` (`2 - 6`) | `0.77 - 2.41` | `0 - 4` (`0 - 2`) | Donnarumma **`+1.09`** | Bredlow `-0.72` |
| `09` | `11/02/2025` | Barrage aller | Brest – **PSG** | **`0 - 3`** | `16 - 16` (`2 - 7`) | `0.96 - 2.72` | `0 - 7` (`0 - 5`) | Donnarumma `+0.10` | Bizot `-0.61` |
| `10` | `19/02/2025` | Barrage retour | **PSG** – Brest | **`7 - 0`** | `20 - 13` (`9 - 3`) | `3.24 - 0.97` | `8 - 2` (`2 - 2`) | Donnarumma `+0.63` | Coudert `-1.16` |
| `11` | `05/03/2025` | `1/8e` aller | **PSG** – Liverpool | **`0 - 1`** | `27 - 2` (`10 - 1`) | `1.78 - 0.27` | `3 - 1` (`3 - 0`) | Donnarumma **`-0.79`** | Alisson **`+2.26`** (`9` arr.) |
| `12` | `11/03/2025` | `1/8e` retour | Liverpool – **PSG** *(1-4 tab)* | **`0 - 1`** | `19 - 21` (`3 - 8`) | `1.51 - 2.63` | `3 - 4` (`3 - 3`) | Donnarumma `+0.40` | Alisson **`+1.15`** (`7` arr.) |
| `13` | `09/04/2025` | `1/4` aller | **PSG** – Aston Villa | **`3 - 1`** | `29 - 7` (`10 - 2`) | `1.95 - 0.74` | `1 - 2` (`0 - 1`) | Donnarumma `-0.17` | E. Martínez `-0.80` (`8` arr.) |
| `14` | `15/04/2025` | `1/4` retour | Aston Villa – **PSG** | **`3 - 2`** | `17 - 14` (`9 - 7`) | `2.05 - 1.69` | `6 - 3` (`5 - 2`) | Donnarumma `+0.40` (`5` arr.) | E. Martínez `-0.13` |
| `15` | `29/04/2025` | `1/2` aller | Arsenal – **PSG** | **`0 - 1`** | `10 - 11` (`5 - 4`) | `1.63 - 1.16` | `3 - 2` (`3 - 2`) | Donnarumma **`+1.23`** (`5` arr.) | Raya `+0.04` |
| `16` | `07/05/2025` | `1/2` retour | **PSG** – Arsenal | **`2 - 1`** | `11 - 19` (`6 - 4`) | `1.74 - 2.91` | `2 - 4` (`2 - 3`) | Donnarumma **`+0.86`** (`3` arr.) | Raya `+1.56` *(pen. arrêté `69e`)* |
| `17` | `31/05/2025` | **Finale** | **PSG** – Inter | **`5 - 0`** | `23 - 8` (`8 - 2`) | `3.12 - 0.49` | `8 - 1` (`4 - 1`) | Donnarumma `+0.24` | Sommer **`-2.11`** |

---

## Acte I (`Matchs 1 à 5`, sept.–nov. `2024`) — Pourquoi tant de puissance accouchait de souris (`1V - 1N - 3D`, `3` buts en `5` matchs)

À l'automne `2024`, Paris possédait déjà la maîtrise collective du ballon (`64 %` à `71 %` de possession au Parc), mais **trois verrous simultanés** faisaient dérailler ses résultats :

1. **Cause n°1 — Une création énorme sans finisseur axial (`Piste 12` & `Ligne 6`)** :
   - Avec `Gonçalo Ramos` blessé dès août, `Khvicha Kvaratskhelia` pas encore recruté et `Ousmane Dembélé` cantonné à son aile droite, Luis Enrique bricolait `Marco Asensio` ou `Kang-In Lee` en faux numéro neuf.
   - Le résultat dans la surface est criant sur les trois réceptions au Parc (**Gérone `1 - 0`, PSV `1 - 1`, Atlético `1 - 2`**) : Paris cumule **`74` tirs contre `15` (`6.79` buts attendus contre `1.17`, `11` grosses occasions franches contre `4`)**, mais **rate `10` grosses occasions sur `11`** ! Sans la faute de main de `Paulo Gazzaniga` à la `90e` minute contre Gérone, Paris n'aurait même gagné aucun de ces trois matchs malgré un siège permanent, butant ensuite sur `Walter Benítez` (`7` arrêts) et `Jan Oblak` (`8` arrêts).
2. **Cause n°2 — Un gardien en plein trou d'air sur les rares contres subis (`Ligne 5`)** :
   - Pendant que ses attaquants vendangeaient devant, **`Gianluigi Donnarumma` affichait `-1.65` but évité cumulé sur les journées `2` à `4`** : fautif dans les airs et sur coup franc à **Arsenal (`2 - 0`, `-0.39` sur `0.71` but attendu adverse)**, battu au premier poteau par `Noa Lang` contre le **PSV (`1 - 1`, `-0.47` sur `0.25` attendu)**, puis transpercé deux fois sur les `3` seuls tirs cadrés de l'**Atlético (`1 - 2`, `-0.79` sur `0.67` attendu, crucifié par `Ángel Correa` à la `90e+3`)** !
3. **Cause n°3 — Sanctions disciplinaires et tâtonnement tactique dans les chocs à l'extérieur** :
   - À **Arsenal (`[02]`, `2 - 0`)**, Luis Enrique écarte volontairement `Ousmane Dembélé` du groupe par sanction disciplinaire : privé de son seul perforateur, Paris stérilise sa possession (`65 %`) avec **`0` grosse occasion et `0.40` but attendu**.
   - Au **Bayern Munich (`[05]`, `1 - 0`)**, seul match de la phase de ligue où Paris perd la bataille du jeu (`0.77` contre `2.41` attendu, `2` grosses occasions à `5`), Luis Enrique tente un `4-1-2-1-2` sans avant-centre, `Matvey Safonov` (`6` arrêts mais fautif sur le corner de `Kim Min-jae` à la `38e`) remplace Donnarumma, et **`Ousmane Dembélé` se fait expulser à la `57e` minute**, tuant tout espoir de retour.

---

## Acte II (`Matchs 6 à 10`, déc. `2024` – fév. `2025`) — Le triple déclic qui transforme la domination stérile en avalanche (`21` buts en `5` matchs)

Au bord de l'élimination (`25e` après Munich), le PSG ne change pas sa philosophie de passe : il **fait sauter un par un les trois verrous de l'automne (`Piste 14`)** :

1. **Le retour d'une présence dans les six mètres puis le repositionnement axial d'`Ousmane Dembélé`** : à **Salzbourg (`[06]`, `0 - 3`)**, le retour de `Gonçalo Ramos` fixe enfin la charnière (`8` grosses occasions, `3.18` buts attendus). Contre **Manchester City (`[07]`, `4 - 2`)**, mené `0 - 2` à la `53e` contre le cours du jeu, Paris voit l'entrée de `Dembélé` tout dynamiter (`4` buts en `37` minutes, `8` grosses occasions, `3.74` buts cadrés attendus !). Sept jours plus tard à **Stuttgart (`[08]`, `1 - 4`)**, Luis Enrique installe **définitivement `Dembélé` en numéro `9` mobile** : triplé immédiat (`17e`, `35e`, `54e`), suivi d'un doublé à **Brest (`[09]`, `0 - 3`)**.
2. **Le recrutement hivernal de `Khvicha Kvaratskhelia` et la montée en puissance de `Désiré Doué`** : qualifié à partir des barrages (`[10]`, **`7 - 0` contre Brest**, `5.84` buts cadrés attendus !), `Kvaratskhelia` apporte un deuxième dribbleur imprévisible et un travailleur défensif acharné, pendant que le trio **`Vitinha` – `João Neves` – `Fabián Ruiz`** devient inamovible.
3. **L'inversion de la qualité de frappe** : alors qu'en automne les tirs parisiens perdaient de la valeur au moment de la frappe (`1.25` cadré attendu sur `2.57` avant frappe contre le PSV, `1.51` sur `2.12` contre l'Atlético), **à partir de janvier la qualité des frappes parisiennes dépasse systématiquement la difficulté des situations** (`3.74` cadrés attendus sur `2.81` contre City, `3.28` sur `2.41` à Stuttgart, `5.84` sur `3.24` contre Brest) !

---

## Acte III (`Matchs 11 à 17`, mars – mai `2025`) — Pourquoi ce PSG transformé a ENCORE trébuché deux fois avant le `5 - 0` final

Même devenu la meilleure machine collective d'Europe, Paris a connu **deux défaites supplémentaires** et une demi-finale sous haute tension. Leur analyse montre toute la richesse du football réel :

1. **Le trébuchement contre Liverpool à l'aller (`[11]`, `0 - 1`) — La variance pure d'un gardien en état de grâce (`Ligne 5`)** :
   - Contrairement à l'automne, Paris livre un match parfait (`27` tirs à `2`, `10` cadrés à `1`, `2.26` buts cadrés attendus à `0.21`), mais tombe sur le soir miraculeux d'**`Alisson Becker` (`9` arrêts, `+2.26` buts évités)** combiné à une rechute isolée de `Donnarumma` (`-0.79` sur l'unique frappe cadrée d'`Harvey Elliott` à la `87e`). Dès le retour à **Anfield (`[12]`, `0 - 1`, `1 - 4` t.a.b.)**, la supériorité tactique (`Piste 18`) et la fraîcheur du week-end géré par Luis Enrique (`Piste 5`) rétablissent la logique.
2. **Le trébuchement à Aston Villa (`[14]`, défaite `3 - 2`) — Le piège humain de la déconcentration quand la qualification semble pliée (`Piste 6`)** :
   - Après avoir surclassé Aston Villa `3 - 1` au Parc (`[13]`, `29` tirs à `7`), Paris marque deux contres éclairs par ses latéraux `Hakimi` (`11e`) et `Nuno Mendes` (`27e`) à Villa Park : **`5 - 1` au score cumulé après `27` minutes !**
   - Et là, le piège mental classique se referme : **les joueurs parisiens croient le quart de finale terminé, arrêtent de presser ensemble et relâchent leurs marquages**. Poussé par son stade, Aston Villa renverse complètement la partie (`34e` Tielemans, `55e` McGinn, `57e` Konsa), se procure **`6` grosses occasions franches (`2.05` buts attendus avant frappe, `3.40` buts cadrés attendus !)**, et sans **cinq parades décisives de `Donnarumma` (`+0.40`)** dans la dernière demi-heure, Paris partait en prolongation après avoir mené de quatre buts !
3. **Le secret des demi-finales contre Arsenal (`[15]` `0 - 1` et `[16]` `2 - 1`) — Quand `Donnarumma` rend au PSG ce qu'il lui avait coûté en automne** :
   - Face au bloc physique et aux coups de pied arrêtés d'Arsenal, Paris **ne domine plus le volume d'occasions** : les Gunners génèrent `1.63` but attendu contre `1.16` à Londres (`3` grosses occasions à `2`), puis **`2.91` buts attendus et `4` grosses occasions contre `0.95` hors penalty raté par `Vitinha` (`69e`) au Parc des Princes** !
   - Pourquoi Paris gagne-t-il pourtant les deux manches ? Parce que **`Donnarumma` réalise l'exact miroir d'Alisson en sortant `+2.09` buts évités sur la double confrontation** (`5` parades géantes et `+1.23` à l'Emirates, puis `3` arrêts miracles dès le premier quart d'heure et `+0.86` au retour), pendant que Paris tue la qualification sur des frappes d'une pureté chirurgicale (`Dembélé` `4e` à l'aller, `Fabián Ruiz` `27e` et `Hakimi` `72e` au retour) !
4. **Le chef-d'œuvre final contre l'Inter (`[17]`, `5 - 0` à Munich)** :
   - Guéri de son relâchement de Villa Park, au complet (`Dembélé` axial entouré de `Doué` et `Kvaratskhelia`, milieu `Vitinha – Neves – Ruiz` intact), Paris étouffe d'entrée une Inter vieillissante sortie rincée de sa demi-finale contre Barcelone : `2 - 0` dès la `20e` minute (`Hakimi`, `Doué`), aucun relâchement après la pause (`63e` `Doué`, `73e` `Kvaratskhelia`, `86e` `Mayulu`), **`23` tirs à `8`, `8` grosses occasions à `1` (`3.12` contre `0.49` attendu)** et le plus large écart de l'histoire des finales de Ligue des Champions.

---

## Synthèse méthodologique : les `4` leçons durables pour nos analyses

1. **La domination territoriale sans numéro `9` ni finisseur axial est un piège à nuls et à hold-up (`Acte I` → `Pistes 11 & 12`)** : `70 %` de possession et `25` tirs ne garantissent rien tant que personne n'attaque le point de penalty et que le gardien traverse une passe négative (`Ligne 5`).
2. **Un changement de poste clé + un renfort ciblé pèsent plus lourd que quatre mois d'anciennes moyennes (`Acte II` → `Piste 14`)** : juger le PSG de mars sur son classement d'automne (`15e`) revenait à analyser une équipe qui n'existait plus depuis le passage de `Dembélé` dans l'axe et l'arrivée de `Kvaratskhelia`.
3. **Même au sommet, une grande équipe qui mène de `3` ou `4` buts au cumulé s'expose à un trou d'air de déconcentration en cours de match (`Aston Villa 3 - 2` → enrichissement `Piste 6`)**.
4. **Sur un sommet serré contre un bloc qui casse votre circuit (`Arsenal`), le basculement tient à la forme réelle du gardien et au réalisme de frappe (`Ligne 5`)**.
