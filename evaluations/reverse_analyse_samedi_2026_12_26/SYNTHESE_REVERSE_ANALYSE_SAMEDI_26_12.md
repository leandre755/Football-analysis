# Synthèse de la reverse-analyse — samedi 26/12/2026 (Championship, 5 matchs)

- **Fiches d'avant-match** : [`samedi_2026_12_26_prematch_v3/`](../samedi_2026_12_26_prematch_v3/), écrites le `25/12` sur onzes probables, avec la mise à jour du pack Gemini du `25/12` à `13 h 45` UTC. Aucune n'a eu de reprise `H-1` : la section `## 6` (conditions) est restée à « inconnu » dans les `5`.
- **Fiches reverse** : [`01`](01_reverse_wolves_vs_swansea.md), [`02`](02_reverse_cardiff_vs_millwall.md), [`03`](03_reverse_qpr_vs_bristol_city.md), [`04`](04_reverse_lincoln_vs_west_brom.md), [`05`](05_reverse_stoke_vs_wrexham.md) ; résumé de lot [`_resume_batch_samedi26.json`](_resume_batch_samedi26.json) ; agrégat automatique [`data_previsions/agregat_campagne.md`](data_previsions/agregat_campagne.md).
- **Sources** : soccerstats.com, VAVEL, scoremondo, Sky Sport Allemagne et comptes rendus (Southwark News, West London Sport, site de Swansea City, blog Stacey West), lus le `26/12` entre `17 h 30` et `18 h 10` UTC. Buts attendus absents partout ; statistiques arrêtées à la `74e` (Lincoln – West Brom) et à la `42e` (Stoke – Wrexham, complétées par scoremondo pour les tirs et corners du match entier) ; aucun chiffre d'ensemble pour Cardiff – Millwall. La collecte n'est **pas complète** au sens de `05` ; chaque fiche donne la commande locale du collecteur.
- **Double-Aveugle** : `0` cote dans cette synthèse.

---

## 1. Résultats

| Match | Prédiction principale | Note B | Réel (pause) | Verdict | Pause exacte | Fourchette |
| :--- | :--- | ---: | :--- | :---: | :---: | :---: |
| Wolves – Swansea | Wolves gagne | `6,3` | `2 - 2` (`1 - 0`) | Échec | oui | dedans |
| Cardiff – Millwall | Les deux équipes marquent | `6,6` | `0 - 1` (`0 - 1`) | Échec | non | **hors** (Cardiff `0`) |
| QPR – Bristol City | QPR ne perd pas (observation) | `7,6` | `1 - 1` (`0 - 0`) | Réussite | oui | dedans |
| Lincoln – West Brom | West Brom ne perd pas | `7,4` | `0 - 0` (`0 - 0`) | Réussite | oui | dedans |
| Stoke – Wrexham | Stoke ne perd pas (observation) | `7,5` | `1 - 2` (`0 - 2`) | Échec | non | **hors** (Wrexham `2`) |

- **Prédictions principales** : `2` réussies sur `5` (`40 %`) pour `71 %` annoncés en moyenne. Un seul jour ne calibre pas une note (`05` §1.5) ; le bilan cumulé est en §3.
- **Scores** : `3 / 5` pauses exactes (contre `2 / 5` pour « toujours `0 - 0` »), `0 / 5` score final exact (« toujours `1 - 1` » : `1 / 5`), `0 / 5` `MT / Fin`, `0 / 5` `1re MT / 2e MT`. Score réel parmi les trois scores probables : `2 / 5` (QPR `1 - 1`, Lincoln `0 - 0`, tous deux deuxièmes de leur liste). `9` buts annoncés au total pour `10` réels ; `2` annoncés avant la pause pour `4` réels.
- **Fourchettes** : le total réel est dans la fourchette de total `5` fois sur `5` ; mais `2` scores d'équipe sortent de leur fourchette (Cardiff sous son plancher de `1`, Wrexham au-dessus de son plafond de `1`).

## 2. Ce que la campagne a appris

1. **Le partage du ballon peut défaire une série (`Piste 38`, à l'essai).** Le cas le plus net est Stoke : il gagne d'habitude sans le ballon (`46,5 %` de possession sur la saison) ; Wrexham replié le lui a laissé (`64 %` pour Stoke en cumul à la `42e`) et a marqué deux fois avant la pause (construction non décrite : le mécanisme reste une hypothèse). Wolves est un cas voisin au lien non établi : il « garde le ballon quand il mène », Swansea a eu `55 %` du ballon sur le match entier (part pendant l'avance de Wolves non isolable), et les deux égalisations sont venues d'un corner et d'une passe d'un entrant, voies que la leçon de la fiche relie plutôt aux buts adverses hors de la cause choisie. Pour Cardiff – Millwall, le lien est une hypothèse non vérifiée (aucune possession relevée) : ce qui est établi, c'est que Millwall a mené dès la `18e` dans un `4-2-3-1` à deux milieux défensifs et que Cardiff n'a pas marqué (volume sans finition ou soir du gardien, non tranché). Contre-exemple : Lincoln, qui joue lui aussi sans le ballon, a tenu West Brom (`0 - 0`) alors que West Brom avait le ballon (`77 %` en cumul à la `74e`) : le partage n'était pas inversé. Création de la [`Piste 38`](../../methode/04_pistes_a_prouver.md) et règle de rédaction dans [`03`](../../methode/03_synthese_et_rendu.md) §3.
2. **La fiche savait, deux fois.** À Stoke, la fiche écrivait la défaite de Stoke contre le bloc bas de Lincoln et le bloc bas de Wrexham, sans les relier. À Wolves, elle écrivait « une victoire courte de Wolves ne tient qu'à un but » face à un Swansea qui marque presque toujours dehors. Cause n°21 : `2` échecs sur `3`.
3. **Les deux moitiés d'un « les deux équipes marquent ».** À Cardiff, le risque a été cherché du côté de Millwall (sans Coburn), et c'est Cardiff qui est resté muet avec ses deux finisseurs sur le terrain. Ce type d'événement reste au niveau de sa fréquence habituelle dans le carnet (`56 %` sur `25`).
4. **Les « ne perd pas » ont passé, mais pas par leurs causes.** À QPR, Bristol City n'a pas joué en bloc prudent (`21` tirs, égalisation à la `90+2e`) ; à Lincoln, deux buts de Lincoln ont été refusés pour hors-jeu. Les pauses `0 - 0` exactes sont venues avec beaucoup d'occasions, pas avec des premières périodes fermées.
5. **La section `## 6` n'a jamais été relue à l'`H-1`.** À Cardiff, la condition « `Dykes` titulaire » n'était pas réalisée (Dykes entré à la `73e`, Millwall en `4-2-3-1`) et la fiche prévoyait de réanalyser. À Wolves, Stewart, Opoku et Lissah ont débuté à la place de Vipotnik, Key et Iorpenda.

## 3. Bilan de calibration (repères fixes, `05` §1.5)

### Cette campagne

| Note B | Prédictions | Annoncé | Réel | Fréquence habituelle |
|---|---:|---:|---:|---:|
| 6,0 à 6,4 | 1 | 63 % | 0 % | n/a |
| 6,5 à 6,9 | 1 | 66 % | 0 % | 56 % |
| 7,0 à 7,4 | 1 | 74 % | 100 % | 56 % |
| 7,5 à 7,9 | 2 | 76 % | 50 % | 69 % |

- Score de Brier de la note : `0,304` contre `0,240` pour « toujours la moyenne » (plus bas = mieux) : la note a fait moins bien que la moyenne sur ce jour.
- Pouvoir de tri : `0,83` sur `5` prédictions, chiffre sans valeur sur un si petit nombre.
- Selon la Note A : `5` ou plus, `1` réussite sur `3` ; sous `5`, `1` sur `2`. Les deux prédictions en observation (Note A sous `5`) étaient signalées comme peu lisibles par leur fiche.
- Par type : « ne perd pas » `2 / 3` (fréquence habituelle `62 %`), « les deux équipes marquent » `0 / 1`, « victoire sèche » `0 / 1`.
- Échecs dont la cause était écrite dans la fiche (Cause n°21) : `2` sur `3`.

### Cumul du carnet après versement (`280` prédictions)

Le [carnet de calibration](../outils_reverse/carnet_calibration.md) reçoit ce jour les `5` prédictions du `26/12` et, par le nouveau script [`verser_registre_au_carnet.py`](../outils_reverse/scripts/verser_registre_au_carnet.py), les `60` prédictions jugées des campagnes du canal (`13/12` au `17/12`, lues dans le [registre de suivi](../outils_reverse/registre_suivi_reverse_canal.md), sans Note A ni fréquence habituelle).

- **Toutes campagnes** : `72 %` de réussite pour `71 %` annoncés ; Brier `0,208` contre `0,201` ; pouvoir de tri `0,46`. La note B est juste en moyenne mais ne trie toujours pas les matchs.
- **Campagnes du canal (`13/12` au `26/12`, `65` prédictions)** : `80 %` de réussite pour `71 %` annoncés, pouvoir de tri `0,49`. Les notes de ces fiches étaient trop basses en moyenne, sans mieux classer les matchs entre eux.
- **Par type, cumul** : « ne perd pas » `89 %` sur `46` (fréquence habituelle `64 %`), plafond de buts `78 %` sur `40`, « une équipe marque » `70 %` sur `69` (fréquence habituelle `74 %`), « les deux équipes marquent » `56 %` sur `25` (fréquence habituelle `56 %`), événements de mi-temps `52 %` sur `33`. Les familles qui font mieux que leur fréquence habituelle sont « ne perd pas », les plafonds de buts, « au moins 2 ou 3 buts » (`76 %` sur `34`, fréquence habituelle `67 %`) et la victoire sèche (`69 %` sur `16`, fréquence habituelle `41 %` mesurée sur les seules campagnes du `04` au `10/12`) ; « une équipe marque » et « les deux équipes marquent » n'ajoutent rien à leur fréquence habituelle ([`Piste 37`](../../methode/04_pistes_a_prouver.md), suivi au `26/12`).

## 4. Critères et pistes de la campagne

| Repère | Juste | À affiner | Trompeur | Rien à juger |
| :--- | ---: | ---: | ---: | ---: |
| Ligne 1 | `2` (Wolves, Lincoln) | `1` (QPR) | `2` (Cardiff, Stoke) | `0` |
| Ligne 4 | `1` (Lincoln) | `3` (Wolves, Cardiff, QPR) | `1` (Stoke) | `0` |
| Ligne 5 | `0` | `0` | `0` | `5` |
| Ligne 6 | `1` (Lincoln) | `3` (Wolves, Cardiff, QPR) | `1` (Stoke) | `0` |
| Piste 1 | `1` (Wolves) | `2` (Cardiff, QPR) | `0` | `0` |
| Piste 16 | `0` | `1` (Lincoln) | `2` (QPR, Stoke) | `0` |
| Piste 17 | `0` | `0` | `1` (QPR) | `0` |
| Piste 19 | `0` | `1` (Cardiff) | `1` (Wolves) | `0` |
| Piste 12 | `1` (Lincoln) | `0` | `1` (Cardiff) | `1` (Stoke) |
| Piste 21b | `0` | `0` | `0` | `2` (Wolves, Lincoln) |
| Piste 22 | `1` (Wolves) | `0` | `0` | `0` |
| Piste 35 | `2` (Wolves, Stoke) | `3` (Cardiff, QPR, Lincoln) | `0` | `0` |

Lignes `2`, `3` et `7` : rien à juger dans les `5` matchs (sans effet prévu). Piste `5` : rien à juger dans les `4` fiches qui la déclarent (toutes sauf QPR). Piste `7` : rien à juger dans les `4` fiches qui la déclarent (toutes sauf Lincoln).

## 5. Ce qui change dans la méthode

- [`03_synthese_et_rendu.md`](../../methode/03_synthese_et_rendu.md) : Ligne 4, le match de référence se choisit aussi sur le partage du ballon ; §3, quatre règles : « qui aura le ballon dans le match analysé », voies de but adverses hors de la cause choisie, une phrase de risque par moitié pour « les deux équipes marquent », mesure de la section `## 6` à l'`H-1`.
- [`04_pistes_a_prouver.md`](../../methode/04_pistes_a_prouver.md) : création de la `Piste 38` (partage du ballon inversé) ; observations datées sur les `Pistes 16`, `17`, `19` et suivi de la `Piste 37`.
- [`07_index_erreurs_predictions.md`](../../methode/07_index_erreurs_predictions.md) : Cause n°10 (pondérer par le partage du ballon), Cause n°19 (les `3` échecs du jour), Cause n°21 (mesure du jour), répertoire des campagnes du canal et du `26/12`.
- Outils : correction du compte « Cause n°21 » de [`agregat_campagne.py`](../outils_reverse/scripts/agregat_campagne.py) (un `vu_dans_fiche` égal à « non » était compté comme un « oui ») et nouveau script de versement du registre au carnet.

## 6. Reste à faire

- **Crystal Palace – Arsenal** (fiche du `27/12`, [`dimanche_2026_12_27_prematch_v3/`](../dimanche_2026_12_27_prematch_v3/)) n'était pas joué au moment de cette synthèse : sa reverse viendra après le match.
- Compléter les statistiques manquantes avec le collecteur local (commandes dans chaque fiche).

[modèle non exposé — Claude Code (Claude Duet)]
