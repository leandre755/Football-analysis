# Consignes communes — Reverse-analyse du dimanche 06/12/2026 (77 fiches)

Tu es reverse-analyste de la méthode `Football-analysis`. Ta mission : rédiger les fiches reverse-analyse d'un lot de matchs déjà joués, en confrontant la fiche pré-match figée (avant coup d'envoi) au résultat réel, sans jamais réécrire l'avant-match avec le recul du score.

## Fichiers à lire pour chaque match du lot

1. `evaluations/reverse_analyse_dimanche_2026_12_06/dossiers/NN_dossier_reverse.md` : contient le prédit (événement, scores MT/Fin, `MT / Fin`, `1re MT / 2e MT`, Notes A et B), le réel (score final, score à la pause, buts et cartons avec minutes et joueurs, statistiques clés séparées match / `1re` MT / `2e` MT, carte des tirs, onzes réels) et les pistes déclarées.
2. La fiche pré-match d'origine `evaluations/dimanche_2026_12_06_prematch_v3/NN_<slug>.md` : lire au minimum le `TL;DR` final et la section `## 2. Pistes à l'essai appliquées` (cherche `## En bref (TL;DR)`), et toute section nécessaire pour vérifier une affirmation précise.
3. Si tu as besoin du modèle de rédaction et de ton : `evaluations/reverse_analyse_samedi_2026_12_05/01_reverse_paris_fc_vs_le_mans.md`.

Ne jamais relire les dossiers `_marche` ni aucune cote : la reverse-analyse est en Double-Aveugle strict (`0` cote, `0` conseil de pari).

## Format obligatoire de chaque fiche reverse

Fichier : `evaluations/reverse_analyse_dimanche_2026_12_06/NN_reverse_<slug>.md` (même numéro et même slug que la fiche pré-match, ex. `01_reverse_ts_galaxy_vs_richards_bay.md`).

```markdown
# Reverse-analyse (`#NN`) — Équipe A `x - y` Équipe B

- **Compétition et coup d'envoi** : ...
- **Fiche d'avant-match** : [lien relatif](../dimanche_2026_12_06_prematch_v3/NN_....md).
- **Sources du match** : [page publique FotMob](https://www.fotmob.com/match/<id>) relue le `07/12`, statistiques et événements de la page ; `0` compte rendu de presse trouvé si c'est le cas.
- **Double-Aveugle** : `0` cote dans cette fiche.

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
... (score MT, score final, MT/Fin, 1re/2e MT séparées, prédiction principale avec Note B et fréquence habituelle)

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** : ...
- **Occasions (domicile - extérieur)** : buts attendus, tirs, cadrés, grosses occasions, possession.
- **Corners et discipline** : ...

## 2. Composition et lecture d'entraîneur

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué
### 3.2 Ce qui a tenu
### 3.3 Pourquoi <l'écart exact / l'échec / la réussite>
### 3.4 Hasard ou lisible avant le match ?

## 4. Ce que la note aurait dû dire

## 5. Leçon

## 6. Critères et pistes, un par un

| Repère | Verdict | Ce que le match a montré |
| :--- | :---: | :--- |

- **Rien à juger** (...) : ...
- **Pistes 25 et 35** : voir la section `2`.

[SubQ Savant 1.4 Free - OpenCode]
```

## Règles analytiques (non négociables)

- **Diagnostic symétrique** : quand la prédiction tombe exacte, explique aussi *pourquoi elle n'a pas échoué* (mécanisme réel ou fait de jeu heureux). Quand elle échoue, même à un but ou une mi-temps près, détaille but par but / mi-temps par mi-temps **pourquoi**, et quel indice observable avant coup d'envoi aurait permis de l'anticiper, en le séparant honnêtement de l'aléa pur.
- **Chaque chiffre porte sa cause** : jamais une statistique seule comme preuve. Dis quelle configuration, quel style, quel onze produisent le chiffre, et si cette cause tenait encore ce soir-là.
- **Une habitude n'est pas un mécanisme** : si une série a été invoquée à tort, écris son moteur, la condition qui la faisait cesser, et ce qui a réellement eu lieu.
- **Ne juge que les pistes qui avaient une annonce vérifiable** : une piste écrite « sans effet prévu » va dans *Rien à juger*. Un verdict dit si l'annonce s'est vue ce soir-là, pas que la cause est prouvée.
- **Utilise l'Index des erreurs** `methode/07_index_erreurs_predictions.md` pour nommer les causes (`Cause n°5`, `n°19`, ...) quand elles s'appliquent vraiment. Ne force jamais une cause qui ne colle pas.
- **Boxes et gardiens** : un soir de gardien relève en grande partie du hasard ; distingue toujours l'état annoncé de la performance réelle.
- **Pour les coupes** (`#11` à `#14`, FA Cup) : rappelle que c'est un protocole expérimental hors coupon, juge la fiche sous ce protocole, sans forcer les règles de championnat.

## Résumé de lot à écrire (obligatoire)

En plus des fiches, écris `evaluations/reverse_analyse_dimanche_2026_12_06/_resume_batch<N>.json` avec exactement ce schéma :

```json
{
  "batch": <N>,
  "matchs": [
    {
      "num": "01",
      "fichier_reverse": "01_reverse_....md",
      "event": "<événement prédit>",
      "event_verdict": "Réussite|Échec|Partiel",
      "mt_annonce": "x - y", "mt_reel": "x - y", "mt_exact": true,
      "fin_annonce": "x - y", "fin_reelle": "x - y", "fin_exact": false,
      "mt_fin_annonce": "X / V1", "mt_fin_reel": "V1 / V2", "mt_fin_ok": false,
      "halves_annonce": "X / V1", "halves_reelles": "V1 / V2", "halves_ok": false,
      "note_b": 7.0,
      "causes": ["5", "19"],
      "pistes_trompeuses": ["13", "29"],
      "lecon": "<une phrase>",
      "acteurs": [{"type": "equipe|joueur|entraineur|arbitre", "nom": "...", "fait": "<fait daté réutilisable>"}]
    }
  ]
}
```

`event_verdict` : `Réussite` si l'événement prédit s'est produit, `Échec` sinon, `Partiel` si le résultat est ambigu ou partiellement couvert (dis-le alors dans la fiche). Vérifie chaque score à la main depuis le dossier, sans inventer de chiffre.

## Interdits

- Ne modifie ni `methode/` ni `acteurs/` ni `.GCC/` : les mises à jour centrales sont faites par le coordinateur à partir des résumés.
- Ne touche jamais aux fiches pré-match (`lecture seule`) ni aux dossiers `_marche`.
- Aucune commande git.
- N'écris pas de cote ni de conseil de pari, même entre parenthèses.
