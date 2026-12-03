# Test Backlog

## Pending Test Scenarios

### Méthode Check-list Active & Reverse-Analyse (`Football-analysis`)
- [ ] Scenario: Campagne Double Preuve sur la piste `Défense recomposée` (tous championnats, sélection `< coup d'envoi`)
  - Verification: Expliquer mécanisme terrain + contre-exemples, puis tester avant match sur `5` à `10` matchs variés de n'importe quel championnat (isolant charnière réellement inédite, perte du milieu récupérateur ou changement de système vs duo rodé type `Araujo`–`Jacquet`) pour promotion autonome si la double preuve est complète.
- [ ] Scenario: Campagne Double Preuve sur les pistes `Contrôle de la liste des convoqués & absences du noyau` et `Court repos en 2 branches` (`Pistes 3, 5, 6`, tous championnats, sélection `< coup d'envoi`)
  - Verification: Tester avant match sur `5` à `10` matchs variés en séparant strictement joueurs hors de la liste des convoqués / blessés et cadres sur le banc entrants, ainsi que rotation vers seconde équipe vs reconduction des mêmes titulaires après court repos.
- [x] Scenario: Campagne Double Preuve sur le `Retour à la moyenne d'un gardien en surperformance extrême` et le `Surrégime offensif` (`Piste 4`, tous championnats, sélection `< coup d'envoi`)
  - Verification: Campagne multi-championnats sur `8` matchs achevée et auditée le `2026-11-26` (`evaluations/campagne_piste_4_scores_trompeurs/SYNTHESE_CAMPAGNE_PISTE_4.md`, Run 14 dans `test.md`) ; **promue en `Ligne 5` de `methode/02_checklist_active.md` le `2026-11-26`**.
- [ ] Scenario: Campagnes Double Preuve sur les pistes terrain (`Piste 11` Volume de petits tirs vs grosses occasions, `Piste 12` Déficit de finition / rebond, `Piste 13` Tendances par mi-temps adossées à une cause terrain)
  - Verification: Sélectionner `5` à `10` matchs variés avant coup d'envoi pour chaque piste (`match_date < coup d'envoi`) afin de promouvoir celles qui réunissent la double preuve ou soumettre au mainteneur le retrait de toute lecture purement comptable nuisible.
- [ ] Scenario: Découpage empirique du `Face-à-face (F-à-F)` en lignes distinctes
  - Verification: Tester sur `5` à `10` matchs avec mêmes entraîneurs et noyaux comparables si l'historique F-à-F se scinde en opposition de styles vs dynamique mentale bornée dans le temps (données brutes `< coup d'envoi`).
- [ ] Scenario: Suivi inter-championnats des `Pistes 9` et `10` appliquées à l'essai
  - Verification: Chercher sur d'autres compétitions européennes (`LDC`/`UEL`/`UECL`, `J2`–`J5`) ou coupes nationales multi-divisions des matchs sélectionnés avant coup d'envoi sur les conditions exactes des `Pistes 9` et `10` afin de vérifier si le schéma atteint `5` à `10` preuves pour promotion autonome ou s'infirme.

### Cloisonnement & Contrats futurs pour `/NERURAL-BET` (verrouillés jusqu'à validation méthode)
- [ ] Scenario: Acquisition pré-match obligatoire des `2` nouveaux capteurs terrain (`Météo horaire exacte au stade` & `Partage exact des buts/occasions Jeu courant vs Coups de pied arrêtés vs Penaltys`, décision du `28/11/2026`)
  - Verification: Vérifier que le collecteur sportif pré-match extrait (a) `precipitation_mm`, `wind_speed_kmh`, `wind_gusts_kmh`, `temperature_c` à l'heure `UTC` exacte du coup d'envoi aux coordonnées GPS du stade (`null` si hors horizon/indisponible), et (b) pour chaque équipe dans la même compétition (`match_date < coup d'envoi`), les totaux marqués/encaissés et attendus séparant `RegularPlay`/`FastBreak`, `FromCorner`/`SetPiece`/`FreeKick`/`ThrowInSetPiece`, `Penalty` et contre-son-camp.
- [ ] Scenario: Respect de bout en bout de la `Note de lisibilité (/ 10)` et du verdict `PASSE TON TOUR` entre Analyse Pure (`Branche A`) et Couche Marché (`Branche B`)
  - Verification: Vérifier que chaque fiche calcule explicitement sa `Note de lisibilité (/ 10)` sur les `5` critères objectifs (`2` pts chacun), qu'une note `< 6.0 / 10` émet `PASSE TON TOUR`, et que le sélecteur de coupons rejette à `100 %` tout match `< 7.0 / 10` en priorisant les matchs `>= 8.0 / 10`.
- [ ] Scenario: Symétrie stricte domicile / extérieur et préservation des `null` sur données manquantes
  - Verification: Vérifier qu'une donnée non collectée reste `null` (`None`) sans substitution par défaut (`0`, `false`, `""`, `[]`, `{}`).
- [ ] Scenario: Étanchéité Double-Aveugle (`collectors/sport/` vs `collectors/market/` et future couche pronostics)
  - Verification: Vérifier qu'aucune cote courante ou conseil de pari ne pénètre les données sportives ou les fiches d'analyse pure.
- [ ] Scenario: Gouvernance Git et hooks locaux dans `/NERURAL-BET` lors de la phase logicielle
  - Verification: Activer `.githooks/` (`pre-commit`, `commit-msg`, `pre-push`) et exécuter `ruff` + `pytest` sur PR dédiée.
