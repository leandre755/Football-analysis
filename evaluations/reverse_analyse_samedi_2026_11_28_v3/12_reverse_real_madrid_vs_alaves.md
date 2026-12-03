# Reverse-analyse symétrique (`12`) — Real Madrid `1 - 2` Deportivo Alavés (`0 - 1` MT)

- **Compétition** : La Liga (`14e` journée) — Samedi `28 novembre 2026` (`20 h 00` UTC)
- **Fiches comparées** : [`12_real_madrid_vs_deportivo_alaves.md`](../samedi_2026_11_28_prematch_v3/12_real_madrid_vs_deportivo_alaves.md) et [`12_real_madrid_vs_deportivo_alaves_h1.md`](../samedi_2026_11_28_prematch_h1/12_real_madrid_vs_deportivo_alaves_h1.md) (`Note H-1 : 9.0 / 10`)
- **Verdict global** :
  - **Prédiction causale (`TL;DR`)** : `Victoire du Real Madrid par au moins 2 buts d'écart` (`H-1`) → **`ÉCHEC`** *(note : la branche **`>= 6` corners Real Madrid** de la `v3` est en revanche massivement validée avec **`13` corners à `1`** !)*
  - **Mi-temps** : Prédit `1 - 0` / Réel **`0 - 1`**
  - **Score final** : Prédit `3 - 0` / Réel **`1 - 2`**

---

## 1. Déroulé réel et chiffres décisifs

- **Buts & faits clés** : `22e` `Toni Martínez` (`0 - 1`, contre-attaque), `61e` `Ángel Pérez` (`0 - 2`, passe `Mariano Díaz` sur **erreur directe de `Dean Huijsen`**), `69e` `Kylian Mbappé` (`1 - 2`, sur corner, passe `Bellingham`), `88e` **carton rouge de `Jude Bellingham`**.
- **Physionomie par mi-temps** :
  - *`1re` mi-temps (`0 - 1`)* : `75 %` de possession, `11` tirs à `5`, `5` corners à `0`, mais le Real gâche ses `2` grosses occasions (`Vinícius` `9e` stoppé par `Sivera`, `Bellingham` `34e` hors cadre) et prend un contre clinique de `Toni Martínez` (`0.125` → `0.545` cadré, `Courtois` `0` arrêt).
  - *`2e` mi-temps (`1 - 1`)* : `José Mourinho` sort son unique récupérateur **`Aurélien Tchouaméni` à la `46e`** pour `Bernardo Silva` (laissant le Real **sans aucun `n°6`** !), `Huijsen` commet une erreur directe (`0 - 2`, `61e`), puis malgré l'entrée tranchante de `Yan Diomande` (`6 / 7` duels gagnés) et **`8` corners en `2e` MT (`13 - 1` au total !)**, `Antonio Sivera` (`8.1`, `6` arrêts) verrouille la victoire basque.
- **Total match** : `2.01` contre `1.41` attendu (`1.61` contre `1.54` cadrés attendus), `24` tirs à `8`, **`13` corners à `1`**, `Thibaut Courtois` **`5.5` (`0` arrêt)** vs `Antonio Sivera` **`8.1` (`6` arrêts)**.

---

## 2. Diagnostic symétrique (`Cas B` : pourquoi notre match noté `9.0 / 10` a échoué — `3` découvertes majeures)

1. **`Piste 22` — Piège de l'équipe instable à cause de sa composition (`erreur n°1 à H-1`)** : nous avons sur-noté le onze du Real « au prestige des noms » (`Vinícius + Mbappé + Bellingham + Brahim + Güler`), sans voir que **les `6` victoires consécutives en Liga avaient toutes été obtenues avec `Yan Diomande` titulaire et `0` titularisation de `Vinícius`**, tandis que l'unique défaite précédente (`Atlético 2 - 1 Real`, `0.30` attendu) correspondait exactement au même empilement sans `Diomande` ! Ajouté au décalage de **`Federico Valverde` latéral droit (`0` tacle, `1 / 3` duel)** qui a forcé à reculer `Arda Güler` au milieu, le Real a perdu son contre-pressing dès la `1re` minute.
2. **`Piste 21` — Forme de finition (« Occasions ≠ Buts »)** : les `2` grosses occasions manquées avant la pause (`Vinícius`, `Bellingham`) face à `Sivera` (`8.1`) ont fait basculer le match dans le scénario rêvé du `5-3-2` de `Quique Sánchez Flores` (`Piste 16`).
3. **`Cause n°4` + `Piste 19` — Sacrifice du récupérateur en cours de match** : en sortant `Tchouaméni` dès la `46e` pour `Bernardo Silva`, `Mourinho` a laissé sa défense sans numéro `6`, débouchant directement sur l'erreur de `Huijsen` (`0 - 2`, `61e`) devant un `Courtois` à `0` arrêt (`5.5`).

---

## 3. Enseignements majeurs pour la méthode

- **Création directe des `Pistes 21` et `22`** et des fiches [`acteurs/equipes/real_madrid.md`](../../acteurs/equipes/real_madrid.md), [`acteurs/entraineurs/jose_mourinho.md`](../../acteurs/entraineurs/jose_mourinho.md) et [`acteurs/joueurs/{yan_diomande,federico_valverde,vinicius_junior}.md`](../../acteurs/joueurs/yan_diomande.md).
- **Validation magistrale de la `Piste 15` (Corners)** : même quand le résultat du favori s'effondre, un favori mené face à un `5-3-2` bas produit **`13` corners à `1` (`5` en `1re` MT → `8` en `2e` MT)** — preuve ultime pour sa promotion autonome en **`Ligne 7` de la Check-list Active** !
