# Reverse-analyse (`#02`) — Leyton Orient `2 - 1` Peterborough United

- **Compétition & Date** : `League One` (`16e` journée) — Mardi `01 décembre 2026`, coup d'envoi `19 h 00` UTC (`BetWright Stadium`, Londres).
- **Fiche figée avant coup d'envoi** : [`02_leyton_orient_vs_peterborough_united_h1.md`](../mardi_2026_12_01_h1/02_leyton_orient_vs_peterborough_united_h1.md) (vérifiée à `18 h 19` UTC, `41` minutes avant le coup d'envoi, `0` cote).
- **Source brute post-match** : [`final_results_24_mardi_2026_12_01.json`](data/final_results_24_mardi_2026_12_01.json) + chronologie complète des événements officiels.

---

## 1. Confrontation directe : Prédit (`H-1`) vs Réel (`FT`)

| Repère | Prédit (`H-1`, `18 h 19` UTC) | Réel (`FT`) | Verdict |
| :--- | :--- | :--- | :---: |
| **Mi-temps (`1re` MT)** | `Avantage Leyton Orient (1 - 0)` | **`1 - 0`** (`Dane Scarlett 36e`) | **SCORE EXACT** |
| **Score final (`90'`)** | `Victoire Leyton Orient (2 - 1)` | **`2 - 1`** (`Harry Leonard 79e` pen., `Fin Stevens 90+2e`) | **SCORE EXACT** |
| **`MT / Fin`** | `V1 / V1` | **`V1 / V1`** | **EXACT** |
| **`1re MT / 2e MT` séparées** | `V1 / X` (`1 - 0` puis `1 - 1`) | **`V1 / X`** (`1 - 0` puis `1 - 1`) | **EXACT** |
| **Prédiction causale principale (`7,5 / 10`)** | **Leyton Orient ne perd pas** | Victoire `2 - 1` d'Orient | **VALIDÉE** |
| **Levier secondaire** | Fort volume de corners pour Peterborough (`6+`) | **`2` corners seulement** (`3 - 2` Orient) | **ÉCHOUÉ** |

- **Faits de match clés** : Possession `57,2 %` – `42,8 %` · Tirs `13` (`4` cadrés) – `12` (`3` cadrés) · Corners **`3 - 2`** · Fautes **`11 - 16` (`27` au total)** · Cartons jaunes **`4 - 3` (`7` au total)** · Cartons rouges `0 - 0`.

---

## 2. Dissection symétrique (`Cas A` sur le double score exact + `Cas B` sur l'échec corners)

### A. Pourquoi le double score exact (`1 - 0` MT / `2 - 1` Fin) a tenu — et quelle part revient à la maîtrise vs l'exécution
1. **La `1re` mi-temps (`1 - 0` exact)** : tout ce qui était lu à `H-1` s'est déroulé comme annoncé. Orient a aligné le onze exact du `4 - 1` contre Wimbledon (`Baxter`, `Gilchrist – Edmonds-Green`, `Gilbert`, `Connolly`, `Scarlett`), confisqué le ballon (`57,2 %`), gardé sa cage inviolée avant la pause pour le `6e` match de suite, et ouvert le score par `Dane Scarlett` (`36e`) face à une charnière visiteuse privée de `Sam Hughes`.
2. **La `2e` mi-temps (`1 - 1` exact, soit `2 - 1` final)** :
   - *Ce qui relève de la maîtrise causale* : `Richie Wellens` a lancé son joker `Jaze Kabia` dès la `54e` minute (`Ligne 6` : banc d'impact) ; Orient n'a **rien concédé dans le jeu ouvert** face à un Peterborough amputé d'`Owura Edwards` (`3` tirs cadrés visiteurs sur `90` min).
   - *Ce qui relève du fait de jeu / exécution* : l'égalisation visiteuse tombe uniquement sur **penalty (`Harry Leonard 79e`)**, et le but vainqueur d'Orient arrive très tard dans le temps additionnel (`Fin Stevens 90+2e`). La victoire d'Orient (`1 - 0` ou `2 - 1`) et sa non-défaite étaient pleinement causées, mais le `2 - 1` exact comporte une vraie part d'exécution tardive (`79e` + `90+2e`).

### B. Pourquoi le levier secondaire « corners Peterborough » a totalement échoué (`2` corners contre `6+` attendus)
- **Mécanisme manqué (`Piste 23` confirmée)** : avant le match, on s'est appuyé sur les moyennes (`7,8` corners concédés chez soi par Orient vs `6,2` obtenus dehors par Peterborough) en pensant que le maintien de `Mills`, `Johnston`, `Shofowoke` et `Williams` suffirait malgré le forfait hors feuille d'`Owura Edwards`.
- **Ce qui s'est passé sur le terrain** :
  1. **Perte du vrai percuteur d'aile (`Owura Edwards`) remplacé par un milieu axial (`Ben Woods`)** : Peterborough a recentré son jeu dans l'axe et perdu son principal provocateur de débordements sur le couloir gauche.
  2. **Orient n'a pas subi en bloc ultra-bas comme à Stockport** : contrairement au déplacement chez le leader (`15,4` de pression en `2e` MT, `12` corners subis), à domicile Orient a gardé **`57,2 %` de possession** et obligé les deux latéraux de Peterborough (`Harley Mills` averti dès la `40e`, `Carl Johnston` averti à la `57e`) à défendre plutôt qu'à centrer.

---

## 3. Bilan des lignes, pistes et duels individuels

- **`Ligne 1`, `Ligne 2`, `Ligne 5` (`Nathan Baxter`) et `Ligne 6` (`H-1` officiel)** : **pleinement confirmées**. Le contrôle `H-1` à `18 h 19` UTC (repérant à la fois le onze exact du `4 - 1` local et la sortie hors feuille d'`Owura Edwards`) a sécurisé la lecture.
- **`Piste 21a` (Duels disciplinaires × arbitre `Stephen Parkinson`)** : **validation chirurgicale**. Nous avions ciblé nommément **`Josh Feeney`** et **`Harley Mills`** face à **`Aaron Connolly`** sous un arbitre à `25,47` fautes/match : résultat = **`27` fautes sifflées (`11 - 16`)**, **`7` cartons jaunes (`4 - 3`)**, avec carton jaune pour **`Harley Mills` (`40e`)**, **`Aaron Connolly` (`56e`)**, **`Josh Feeney` (`56e`)** et **`Carl Johnston` (`57e`)** !
- **`Piste 23` (Chute de corners)** : **nouvelle preuve concrète** — quand une équipe perd son ailier percuteur titulaire (`Owura Edwards`) au profit d'un milieu axial (`Ben Woods`) et que ses latéraux prennent vite un carton jaune (`40e`, `57e`), ses moyennes passées de corners (`6,2`) ne s'appliquent plus (`2` corners seulement).

---

## 4. Enseignement concret à retenir

- **Ne jamais prolonger un levier corners (`Ligne 7`) quand l'ailier percuteur principal disparaît à `H-1` au profit d'un milieu axial (`Piste 23`)** : même si l'adversaire concède habituellement `7,8` corners chez lui, sans le joueur qui force les débordements (et face à un adversaire qui garde le ballon à domicile), le volume s'effondre (`2` corners).
- **Double score exact (`1 - 0` MT / `2 - 1` Fin) à ne pas sur-célébrer** : la solidité réelle était sur *Orient ne perd pas* et sur la nervosité du duel *Connolly vs Mills/Feeney* (`7` jaunes, `27` fautes), tandis que le basculement `1 - 1` (`79e` pen.) → `2 - 1` (`90+2e`) relève de la variance de fin de match.
