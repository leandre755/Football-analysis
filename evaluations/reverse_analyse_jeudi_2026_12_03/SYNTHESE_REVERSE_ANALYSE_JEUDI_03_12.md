# Synthèse Reverse-Analyse — Jeudi 03/12/2026 (`4` matchs)

- **Campagne** : les `4` fiches pré-match du jeudi `03/12/2026` (`evaluations/jeudi_2026_12_03_prematch_v3/`, `1` Premier League et `3` Saudi Pro League) confrontées aux résultats réels des pages publiques FotMob relues le `12/12/2026` (Branche A pure, `0` cote).
- **Fiches reverse** : une fiche par match dans ce dossier (`NN_reverse_<slug>.md`), lot unique (`_resume_batch1.json`).
- **Dossiers de travail** : `dossiers/<slug>_dossier_reverse.md` (prédit contre réel ligne à ligne), `data_previsions/predictions.json`, `data_resultats/`, et l'agrégat automatique [`agregat_campagne.md`](data_previsions/agregat_campagne.md).
- **Double-Aveugle** : `0` cote lue ou citée dans cette campagne.
- **Limite honnête à garder en tête** : les fiches pré-match ont été écrites avant `H-1`, sur compositions attendues et listes d'indisponibilités collectées à `05 h 00` UTC. Plusieurs écarts viennent d'une feuille réelle différente de l'attendue (`Cause n°2`), non d'un raisonnement faux sur le onze attendu. Aucun compte rendu de presse n'est cité dans les dossiers : les récits reposent sur les statistiques et le déroulé de la page du match.
- **Relecture indépendante (Verrou 3)** : boucle de relecteurs neufs jusqu'à zéro défaut — tour 1 : `18` défauts (`11` bloquants), tour 2 : `11`, tour 3 : `3`, tour 4 : `5`, tour 5 : `3`, tour 6 : **`AUCUN DÉFAUT`** (rapports dans `.GCC/branches/verrou3_reverse110/jeudi03_tour*.md`). Les corrections intermédiaires ont porté surtout sur des lectures de compteurs inversées (grosses occasions créées/concédées, touches dans la surface), des attributions par joueur absentes du dossier, et la cohérence fiches ↔ résumé JSON.
- **Purge** : cache des pages SSR supprimé le `12/12/2026` après le tour sans défaut (`4,13` Mo) ; les données brutes du pack pré-match avaient déjà été purgées antérieurement (il ne reste que les fiches `.md`). Les oracles compacts (`data_resultats/`, `dossiers/`, résumés JSON) sont conservés.

---

## 1. Les chiffres de la campagne

| Mesure | Résultat | Base de comparaison |
|---|---:|---|
| Événement principal réussi | **`2 / 3` prédictions engagées (`66,7 %`)** | Note B moyenne des réussites : `7,5 / 10` |
| Sans prédiction (refus justifié) | **`1 / 4`** | — |
| Score final exact | **`0 / 4`** | — |
| Score à la pause exact | **`1 / 4` (`25 %`)** | — |
| Issue finale (`1 / N / 2`) juste | **`2 / 4` (`50 %`)** | Fréquence habituelle : domicile `44 %`, extérieur `31 %` |
| Issue à la pause juste | **`1 / 4` (`25 %`)** | — |
| `MT / Fin` juste | **`1 / 4` (`25 %`)** | — |
| `1re MT / 2e MT` juste | **`1 / 4` (`25 %`)** | — |
| Buts annoncés au total | **`8` contre `9` réels** | Écart final d'un seul but : `3 / 4` matchs |
| Erreur moyenne sur le score final | **`1,25` buts** | — |

**Ce que ça dit.** Sur `4` matchs, la lecture des totaux de buts tient (`8` annoncés pour `9` réels, les deux événements de total réussis), mais aucun score final n'est exact et le découpage par mi-temps ne tient qu'une fois sur quatre. L'échantillon est trop petit pour toute conclusion de calibration : les deux événements notés `7,5 / 10` passent, celui noté `6,5 / 10` échoue — cohérent avec les paliers, sans rien prouver à cette taille.

## 2. Match par match

| # | Match | Prédiction (Note B) | Réel | Verdict | Lecture courte |
|---|---|---|---|---|---|
| `01` | Tottenham–Fulham | Moins de `2,5` buts (`7,5`) | `1 - 1` (MT `0 - 1`) | **Réussite** | Le plafond de buts tient par la double amputation offensive ; le score central (`1 - 0` après `0 - 0`) tombe sur le but visiteur de la `21e` puis l'égalisation de `Bergvall` à la `60e`. |
| `02` | Al Shabab–Al-Ettifaq | Les deux équipes marquent (`6,5`) | `1 - 0` (MT `0 - 0`) | **Échec** | La série visiteuse de secondes mi-temps marquées était un surrégime de conversion contre le bas de tableau (avec l'exception `3 - 3` à Al Qadsiah) : `0` tir cadré visiteur après la pause, but local à la `90e`. |
| `03` | Al-Taawoun–Abha | Aucune prédiction causale (`5,0`) | `2 - 1` (MT `1 - 0`) | **Sans prédiction**, refus justifié | Les absents annoncés d'Abha (`Diallo`, `Shamrani` titulaires, `Fekir` entrant) se retrouvent sur la feuille ; le scénario indicatif (`1 - 0`) ne survit pas au match ouvert réel, sans qu'aucun lien causal individuel soit établissable au dossier. |
| `04` | Al Hilal–Al Diriyah | Au moins `3` buts (`7,5`) | `3 - 0` (MT `1 - 0`) | **Réussite** | La création d'Al Hilal porte l'événement seule (`3,33` attendus, `2` grosses occasions converties sur `5` plus le but hors compteur de `Martinelli`) ; la variante `3 - 0` était le scénario juste, le pilier « gardien absent » était faux (`Bounou` titulaire). |

## 3. Les causes, croisées avec les chiffres

| Cause | Matchs | Événements `R / E` | Lecture |
|---|---:|---:|---|
| `n°19` habitude prise pour un mécanisme | **`4`** | `2 / 1` | Présente partout : verrou frais de Fulham prolongé sans son moteur écrit, série visiteuse d'Al-Ettifaq payée sur son taux plutôt que sur sa création, régime muet d'Al-Taawoun, habitude « marque toujours dehors » d'Al Diriyah étendue hors de son profil d'adversaire. |
| `n°3` siège sans finition | `1` | `1 / 0` | Tottenham : `1` tir cadré sur `12`, `0` grosse occasion — le volume local ne valait pas le `1 - 0` annoncé. |
| `n°12` mi-temps additionnées sans rétroaction | `1` | `1 / 0` | Tottenham–Fulham : le retour local après la pause tient au score créé à la pause, pas à une seconde période indépendante. |
| `n°1` lecture incomplète des distributions | `1` | `1 / 0` | Le `4/6` de `0 - 0` à la pause de Fulham (`67 %`, issue majoritaire de sa distribution dehors en `1re` MT) coexiste avec un bilan `1 : 1` aux buts : la fiche a retenu le score isolé `0 - 0` sans peser que, sur les deux autres déplacements, un but était marqué ou encaissé avant la pause. |
| `n°10` série brute sans pondération | `1` | `0 / 1` | Al-Ettifaq dehors : `5` adversaires de `6e` à `18e` sur `6` voyages. |
| `n°2` feuille officielle / listes figées | `1` | `0 / 0` | Al-Taawoun–Abha : trois absents annoncés retrouvés sur la feuille ; le refus de prédire protège l'événement, pas le scénario indicatif. |

**Pistes jugées trompeuses** sur cette campagne (décomptées depuis les tableaux de section 6 des fiches) : Piste `29` (`2` matchs : verrou frais de Fulham tombé à la `21e`, sprint d'entame d'Al Shabab muet avant la pause), Piste `19` (`1` match) et Piste `14` (`1` match, l'annonce de presse du gardien d'Al Hilal démentie par la feuille). La Piste `29` reste à affiner : son étiquette de régime ne vaut que si le moteur du verrou est écrit et vérifié sur le onze du soir.

## 4. Ce que cette campagne change

- **Le plafond de buts protège un total, pas un score** (fiche `01`) : une double amputation offensive justifie « moins de `2,5` buts » ; elle ne justifie pas le `1 - 0` du receveur sans finition, quand le but visiteur de la `21e` tombe contre un Tottenham qui ne crée aucune grosse occasion de la soirée (le dossier ne classe ni ce but ni l'égalisation de la `60e` en jeu ouvert ou arrêté).
- **Une série de conversion sans création ne porte pas un « les deux marquent »** (fiche `02`) : écrire le taux de conversion et la pondération des adversaires avant de payer la série au prix fort — la fiche les contenait déjà et a prédit l'inverse.
- **Un refus de prédire doit écrire ses deux branches `H-1`** (fiche `03`) : absence confirmée → scénario fermé ; absents retrouvés sur la feuille → match ouvert. La branche réalisée ne se raconte qu'en corrélation, jamais en attribution causale individuelle sans action décrite au dossier.
- **Le score central suit le profil de l'adversaire comparable** (fiche `04`) : « muet contre le top `5` » pesait plus lourd que « n'a jamais fait `0 - 0` dehors » ; la variante `3 - 0` était le scénario juste, relégué derrière le scénario faux.

Aucune piste n'est promue ni retirée sur cette campagne de `4` matchs : les observations sont consignées pour la capitalisation centrale après les `110` matchs.

[Muse Ember 1.1 Free — OpenCode]
