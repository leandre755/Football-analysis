# 10 — Classement vivant des ligues prévisibles et imprévisibles (Issue `1X2`)

> **Point de départ (`01/12/2026`)** : initialisé à partir des deux tableaux de référence fournis (modèle externe sur l'issue `1X2`), **filtrés pour ne conserver que les ligues `100 %` éligibles** de [`09_registre_ligues_eligibles.md`](09_registre_ligues_eligibles.md).
> **Règle d'évolution hebdomadaire** : chaque semaine, ce classement est mis à jour à partir de **nos propres reverse-analyses pré-match** (`evaluations/reverse_analyse_*`) — au fil des campagnes, nos taux réels sur le terrain remplacent progressivement la base externe initiale pour faire remonter les championnats que **notre méthode causale** lit le mieux.

---

## 1. Top 10 — Ligues les plus prévisibles en `1X2` (ligues éligibles uniquement)

*(Base externe initiale : `8` ligues retenues après retrait des `2` ligues non éligibles `Premier League` Ukraine `60 %` et `1. HNL` Croatie `55 %` — les rangs `9` et `10` seront complétés au fil de nos bilans hebdomadaires.)*

| Rang | Ligue | Pays | Base externe `1X2` | Nos matchs analysés | Notre réussite `1X2` | Tendance / Remarque |
|---:|---|---|---:|---:|---:|---|
| 1 | `Eliteserien` | Norvège | `58 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 2 | `LaLiga2` | Espagne | `58 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 3 | `Premiership` | Écosse | `56 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 4 | `Süper Lig` | Turquie | `55 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 5 | `Premier League` | Russie | `55 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 6 | `Serie B` | Italie | `54 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 7 | `Saudi Pro League` | Arabie saoudite | `54 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 8 | `League Two` | Angleterre | `53 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 9 | *(à compléter sur nos résultats)* | — | `null` | `0` | `null` | En attente du `1er` bilan hebdo |
| 10 | *(à compléter sur nos résultats)* | — | `null` | `0` | `null` | En attente du `1er` bilan hebdo |

---

## 2. Top 10 — Ligues les moins prévisibles en `1X2` (ligues éligibles uniquement)

*(Base externe initiale : `7` ligues retenues après retrait des `3` ligues non éligibles `Persian Gulf Pro League` Iran `33 %`, `Chinese Super League` Chine `39 %` et `Botola Pro` Maroc `43 %` — les rangs `8` à `10` seront complétés au fil de nos bilans hebdomadaires.)*

| Rang | Ligue | Pays | Base externe `1X2` | Nos matchs analysés | Notre réussite `1X2` | Tendance / Remarque |
|---:|---|---|---:|---:|---:|---|
| 1 | `A-League` | Australie | `33 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 2 | `K League 1` | Corée du Sud | `39 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 3 | `Ligue 2` | France | `39 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 4 | `Super League` | Grèce | `39 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 5 | `Championship` | Angleterre | `40 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 6 | `Allsvenskan` | Suède | `42 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 7 | `Liga Profesional` | Argentine | `43 %` | `0` | `null` | Base initiale (`01/12/2026`) |
| 8 | *(à compléter sur nos résultats)* | — | `null` | `0` | `null` | En attente du `1er` bilan hebdo |
| 9 | *(à compléter sur nos résultats)* | — | `null` | `0` | `null` | En attente du `1er` bilan hebdo |
| 10 | *(à compléter sur nos résultats)* | — | `null` | `0` | `null` | En attente du `1er` bilan hebdo |

---

## 3. Ligues retirées de la base initiale (non éligibles dans [`09_registre_ligues_eligibles.md`](09_registre_ligues_eligibles.md))

- **Retirées du Top 10 prévisibles** : `Premier League` (Ukraine, `60 %` — données pauvres §2.B), `1. HNL` (Croatie, `55 %` — données partielles §2.A).
- **Retirées du Top 10 imprévisibles** : `Persian Gulf Pro League` (Iran, `33 %` — hors registre), `Chinese Super League` (Chine, `39 %` — données partielles `5/8` §2.A), `Botola Pro` (Maroc, `43 %` — données pauvres `3/8`).

---

## 4. Protocole de mise à jour hebdomadaire

1. Chaque fin de semaine, compiler par ligue éligible le nombre de matchs analysés avant coup d'envoi et notre taux de réussite réel sur l'issue `1X2` (en séparant les matchs jouables des `PASSE TON TOUR`).
2. Dès qu'une ligue atteint un échantillon exploitable (`>= 5` matchs analysés, puis `>= 10` matchs pour stabilisation), ajuster son rang en priorité sur **nos propres résultats** et noter le *pourquoi* terrain de sa lisibilité ou de sa volatilité.
3. Journaliser chaque mise à jour ci-dessous.

### Historique des mises à jour
- **`01/12/2026`** : Création du fichier à partir de la base externe `1X2` filtrée sur [`09_registre_ligues_eligibles.md`](09_registre_ligues_eligibles.md) (`8` ligues prévisibles + `7` ligues imprévisibles).
