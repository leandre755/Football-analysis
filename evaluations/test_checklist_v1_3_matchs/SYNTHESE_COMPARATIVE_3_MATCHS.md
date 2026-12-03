# Synthèse comparative — Test terrain de la Check-list Active v1 sur `3` matchs

Ce test applique uniquement les `3` lignes de [`02_checklist_active.md`](../../methode/02_checklist_active.md) — **Force à Domicile vs Extérieur**, **Forme récente sur `6` matchs** et **Distinction selon la compétition** — en mettant volontairement de côté le prestige des clubs, afin de mesurer quelle part de vérité les seules prestations dégagent déjà.

> **Transparence temporelle** : ces `3` rencontres ayant eu lieu le `25/11/2026`, ce banc a été mené le `26/11/2026` en reconstruisant **100 % des bilans et moyennes strictement avant chaque coup d'envoi** (`utcTime < target_kickoff_utc`, `0` fuite post-match dans les fiches d'avant-match, confrontation au résultat ajoutée séparément après rédaction). L'identification initiale des affiches ayant croisé les scores finaux du `25/11`, ce test valide la mécanique logique et la qualité de lecture sur données réelles plutôt qu'un pronostic prospectif aveugle.

---

## Tableau récapitulatif des `3` matchs

| Match | Compétition | Ce que disent les `3` lignes (sans prestige) | Estimation pré-match (`sur 10`) | Score réel (`25/11/2026`) | Verdict de lecture |
|---|---|---|---|---|---|
| **[Sabah FK – FC Barcelone](01_sabah_fk_vs_barcelone.md)** | Ligue des Champions | Avantage net Barcelone, match très ouvert (`2.94` xG concédés par Sabah chez lui en C1 ; `2.48` xG créés dehors par Barcelone) | Barcelone `7–8` / Nul `1–2` / Sabah `1` | **`1 - 4`** (`xG` `1.14` vs `4.13`) | **Très juste** sur l'écart, le volume offensif et l'ouverture du jeu |
| **[Slavia Prague – Villarreal](02_slavia_prague_vs_villarreal.md)** | Ligue des Champions | Match serré avec léger avantage Slavia au jeu (`1.83` vs `1.25` xG en C1) mais gros doute sur sa finition européenne et l'écart de ligue | Slavia `4` / Nul `3` / Villarreal `3` | **`0 - 1`** (`xG` `0.97` vs `1.05`) | **Scénario serré confirmé** (`52 %` poss., `13` tirs Slavia), mais **limite d'efficacité** devant le but et écart `LaLiga`/`1. Liga` décisif |
| **[Pisa – Modena](03_pisa_vs_modena.md)** | Serie B | Avantage Modena ou nul (`2.17` pts/m dehors contre `1.33` chez lui pour Pisa ; `0.66` xG subi/m sur `6` matchs pour Modena) | Modena `4–5` / Nul `3` / Pisa `2–3` | **`1 - 1`** (`xG` `1.32` vs `1.71`) | **Très juste** sur la supériorité de maîtrise de Modena (`1.71` vs `1.32` xG) et sur le danger offensif de Pisa à domicile (`16` tirs) |

---

## Ce que ce test prouve sur la Check-list Active v1

1. **Oui, `3` lignes bien construites suffisent déjà à lire la vraie tenue d'un match** : sur `Sabah – Barcelone` (`1 - 4`) comme sur `Pisa – Modena` (`1 - 1`, où Modena domine aux occasions mais Pisa reste dangereux devant son public), le simple croisement entre terrain du jour, régularité en points sur `6` matchs et séparation des compétitions colle de près à ce qui s'est passé sur la pelouse.
2. **Ne pas regarder la réputation évite les pièges faciles… et révèle où la check-list doit s'affiner** : sur `Slavia – Villarreal`, les prestations pures montraient honnêtement que Villarreal n'avait aucune marge facile à Prague (`0-0` à la pause, `0.97` contre `1.05` xG). Mais le `0 - 1` final rappelle une limite réelle : en Ligue des Champions, un club d'un grand championnat qui concède beaucoup par ailleurs peut quand même punir sur `1` transition (`3` grosses occasions contre `1`) un club tchèque qui manque d'efficacité (`1` seul tir cadré sur `13` frappes).
3. **Intérêt concret de garder nos pistes séparées sans alourdir la check-list** : ces `3` fiches montrent exactement pourquoi nous notons d'abord les `3` lignes éprouvées, puis nous observons à part ce qui manque (ex. l'écart d'exigence entre deux championnats nationaux en coupe d'Europe ou l'écart entre occasions créées et précision devant le but) avant de l'ajouter un jour par reverse-analyse.
