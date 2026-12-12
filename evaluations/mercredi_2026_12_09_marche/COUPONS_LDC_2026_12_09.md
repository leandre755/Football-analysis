# COUPONS LDC — Mercredi 09/12/2026 (Branche B, couche marché)

> **Frontière étanche** : ce livrable est le seul dossier marché. Les fiches pures de `evaluations/mercredi_2026_12_09_prematch_v3/` ont été ouvertes en lecture seule et n'ont pas été modifiées.
> **Collecte des cotes** : `09/12/2026`, entre `19:33` et `19:58 UTC`. Matchs déjà commencés donc hors coupon : `01` Betis–Como et `02` Slovan–Shakhtar (`17:45 UTC`).

## 1. Du marché strict aux marchés alternatifs fidèles

Pour chaque fiche, je pars du marché qui exprime exactement sa prédiction causale. La `Règle 0` interdit toute cote `< 1.40` : quand le marché strict est trop court, je cherche l'**alternative qui suit la prédiction** (scénario écrit dans la fiche), jamais un pari d'un autre axe.

| Match | Prédiction causale (Note B) | Marché strict | Cote stricte | Alternative fidèle retenue | Cote alternative |
|---|---|---|---|---|---|
| `03` Arsenal – Real | Real marque (`7,4`) | Real to score | `1.28` ✗ | Les 2 équipes marquent (XI Real déséquilibré + 6/6 buts récents des 2 côtés) | **`1.56`** 1xBet |
| `04` Dortmund – Inter | Inter marque (`7,5`) | Inter +0,5 but | `1.17` ✗ | Plus de 2,5 buts (écrit dans le TL;DR : « dépasse plus probablement 2,5 ») | **`1.48`** 1xBet |
| `05` LASK – Fener | Plus de 2,5 buts (`7,0`) | Over 2.5 | `1.46` ✓ | — | — |
| `06` Lens – Bodø | Bodø marque (`8,0`) | Bodø to score | `1.11` ✗ | Aucune fidèle `>= 1.40` (BTTS `1.36`) | ✗ |
| `07` Liverpool – Porto | Plus de 2,5 buts (`7,0`) | Over 2.5 | `1.52` ✓ | — | — |
| `08` PSV – Atlético | Atlético marque (`7,0`) | Atlético to score | `1.06` ✗ | Aucune fidèle `>= 1.40` (BTTS 1xBet `1.35`) | ✗ |
| `09` Stuttgart – Lille | Stuttgart ne perd pas (`7,5`) | Double chance 1X | `1.35` ✗ | Aucune (handicap 0 au même prix) | ✗ |

## 2. Coupon principal : `1` Combiné `4` jambes

**Type de pari `1xBet` : `Combiné`.** Justification : `4` sélections à cotes moyennes (`1.46`–`1.56`) où chaque événement est un total de buts ou un BTTS adossé à un mécanisme des deux camps ; aucun système `k/N` n'est plus protecteur à ce niveau de cote tant que le `4/4` reste le seul cas pleinement gagnant du format visé ici.

| # | Horaire (UTC) | Compétition | Match | Pari exact (alternatif fidèle ou strict) | Cote réelle + source | Justification terrain (fiche pure) | Risque principal |
|---|---|---|---|---|---|---|---|
| 1 | `20:00` | LDC | Liverpool – FC Porto | Plus de 2,5 buts | **`1.52`** 1xBet (pitchmargin) | Liverpool : 3+ buts dans ses 5 matchs européens sur 5 (17 marqués, 10 encaissés), Alisson `-1,10`, Gravenberch absent ; Porto concède 4/5 et se retire bas | Diogo Costa en surrégime (`+2,08`) peut tenir un petit score |
| 2 | `20:00` | LDC | LASK – Fenerbahçe | Plus de 2,5 buts | **`1.46`** 1xBet (verdict.football) | Les 2 équipes concèdent massivement (10 et 11 buts pris en 5), Ederson `-2,72`, gardien laskois sans référence, 2 attaques qui créent sans convertir | Match qui se referme si le gardien laskois surperforme |
| 3 | `20:00` | LDC | Borussia Dortmund – Inter | Plus de 2,5 buts | **`1.48`** 1xBet (verdict.football) | Dortmund a encaissé dans ses 5 matchs, Inter a marqué dans ses 5, charnière dortmundaise inédite (3 défenseurs absents) ; écrit comme plus probable dans le TL;DR | Rotation offensive de l'Inter, match à 2 buts |
| 4 | `20:00` | LDC | Arsenal – Real Madrid | Les deux équipes marquent | **`1.56`** 1xBet (OddStorm GG/NG) | XI madrilène empilé sans équilibreur qui ouvre les 2 cages ; Arsenal a marqué dans ses 6 derniers matchs à domicile, Real dans ses 6 derniers déplacements ; Raya moyen sur les centres | Arsenal qui garde sa cage inviolée à l'Emirates |

- **Nombre de paris** : `4` · **Type** : `Combiné` (variantes : `1`) · **Cote combinée exacte** : `1.52 × 1.46 × 1.48 × 1.56 = 5.124` · retour `5,12x` si les `4` passent, `0x` dès `1` échec.
- **Visuel PNG complet** : [`coupon_combine_ldc.png`](coupon_combine_ldc.png) (`1080×2445`, écussons réels des 8 clubs, statut `Accepté`).
- **Verdict de format** : c'est un ticket long assumé. `4` événements estimés autour de `70–75 %` chacun ne passent ensemble qu'environ `25–30 %` du temps. Il est livré parce que le mainteneur l'a demandé explicitement ; ce n'est pas ma recommandation par défaut.

## 3. Variantes unitaires (à ne pas cumuler avec le combiné)

Les `2` Solo préparés d'abord restent disponibles séparément : [`Solo LASK–Fenerbahçe`](coupon_solo_lask_fenerbahce.png) (`Over 2.5` @ `1.46`) et [`Solo Liverpool–Porto`](coupon_solo_liverpool_porto.png) (`Over 2.5` @ `1.52`). Ils portent sur les mêmes matchs que le combiné : jouer les deux ensemble doublerait l'exposition sur les mêmes événements.

## 4. Contrôle d'indépendance par axe (coupon principal)

| Axe | Jambes concernées | Verdict |
|---|---|---|
| Match | `4` matchs distincts (`03`, `04`, `05`, `07`) | Aucun doublon de match |
| Famille de marché | `3` jambes « total de buts » + `1` BTTS | Familles voisines sur matchs différents : une panne météo ou un arbitre ne touche qu'une jambe ; le risque commun reste « journée sans buts », assumé et écrit |

## 5. Matchs volontairement écartés

- `01` Betis–Como, `02` Slovan–Shakhtar : coups d'envoi `17:45 UTC` passés.
- `06` Lens–Bodø (meilleure Note B du jour, `8,0`) : la prédiction stricte « Bodø marque » cote `1.11`, très en dessous du seuil `1.40` ; le marché juge déjà l'événement plus probable que nous.
- `08` PSV–Atlético : « Atlético marque » à `1.06`.
- `09` Stuttgart–Lille : `1X` à `1.35`–`1.37`.

## 6. Points de contrôle dès la sortie des compositions

- `03` Arsenal–Real : présence de Mbappé, Güler, Bellingham côté Real ; défense d'Arsenal sans Saka/Zubimendi.
- `04` Dortmund–Inter : charnière dortmundaise effective, attaquants de l'Inter alignés (Lautaro, Esposito).
- `05` LASK–Fener : gardien laskois aligné, Muriqi et Greenwood côté Fener.
- `07` Liverpool–Porto : Barcola (absent du XI attendu), alignement offensif de Porto.
- Si une composition change le scénario, la fiche est réanalysée (jamais l'inverse) et sa Note B recomposée ; le coupon se retire ou survit selon la nouvelle fiche.

## 7. Vérifications exécutées

- `coupon_renderer.py` → `render_coupon_from_json` : `4` événements, cote combinée `5.124`, statut `Accepté`, dimensions `1080×2445` px, visuel ouvert (aucun texte tronqué ou superposé, écussons présents).
- `100 %` des cotes du tableau proviennent de [`cotes_causales_ldc_2026_12_09.json`](cotes_causales_ldc_2026_12_09.json) ; aucune cote inventée.
- Fiches scellées de la Branche A : aucune modification (lecture seule).

[SubQ Savant 1.4 Free — OpenCode]
