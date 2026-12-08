# Mémoire vivante des acteurs du football (`acteurs/`)

Ce répertoire capitalise, au fil de nos analyses pré-match et de nos reverse-analyses, une **connaissance concrète et vérifiée des acteurs du football** :

- `equipes/` : signatures collectives, équilibre réel des associations vs empilement de stars (`Piste 22`), **régime propre d'entame en `1re` mi-temps (`Sprinter 1'-30'`, `Usure 31'-45+'`, `Verrou frais 0 - 0` ou `Fragile d'entame` — `Piste 29` / `Cause n°13`)**, **réaction habituelle en `2e` mi-temps selon les `4` états du score à la pause (`si MÈNE`, `à 0 - 0`, `si NUL 1-1+`, `si MENÉ` — `Piste 19` / `Cause n°12`)**, **adaptation de la configuration et du style de jeu selon le score en cours (`à 0 - 0`, `mène`, `mené` — `Piste 36`)** et comportement en match sec à élimination directe après la `65e` minute (`Piste 27`), mutations de bloc (`Piste 16`), comportement domicile/extérieur et par mi-temps (`Piste 13`), mécanique de corners (`Ligne 7`), dépendances vitales (`Ligne 6` / `Piste 1`).
- `joueurs/` : **poste et ligne réels sur le terrain (`ailier` vs `latéral`, `stoppeur` vs `sentinelle`)**, niveau réel des gardiens titulaires **et des gardiens n°2 alignés en coupe (`Ligne 5` / `Piste 26`)**, profils de finition tir par tir (`Piste 21b` : « Occasions ≠ Buts »), dépendance de l'équipe à leur présence (`Ligne 6`), **état physique / historique de blessures (`Piste 20`)** et **profil disciplinaire — fautes, cartons, jeu rude ou penaltys concédés (`Piste 21a`)**.
- `entraineurs/` : plans de jeu favoris, verrouillage des `3` premiers matchs vs limites d'intérim d'urgence (`Piste 7`), gestion des rotations européennes ligne par ligne (`Piste 5`), **politique de composition et de gardien en coupe nationale (`Catégories 1 / 2a / 2b / 3` et maintien du n°1 vs gardien de coupe — `Piste 26`)**, **minute habituelle du `1er` changement tactique (`45e` vs `65e+`) et impact réel du banc (`Cause n°12`)**, changements réactifs et adaptations de la configuration/style selon le score en cours (`Piste 16` / `Piste 36`).
- `arbitres/` : sévérité réelle sur les fautes et cartons, propension aux penaltys (`Piste 8`) et conditions réelles d'allumage sur les matchs heurtés (`Piste 21a`).

---

## Règles de fonctionnement (anti-bruit et anti-obsolescence)

1. **Double-Aveugle strict** : aucune cote ni aucune mention de bookmaker n'entre jamais dans `acteurs/`.
2. **Faits datés et sourcés uniquement** : on crée ou enrichit une fiche uniquement lorsqu'un fait marquant et réutilisable a été observé sur un match réel (jamais de fiches vides ni d'étiquettes vagues du type « bon joueur » ou « arbitre sévère » sans preuve datée).
3. **Séparation obligatoire entre trait durable et tendance temporaire** :
   - *Traits durables observés* : style tactique installé, rôle structurel, profil d'arbitrage sur plusieurs dizaines de matchs.
   - *Tendances temporaires (à re-vérifier)* : forme du moment, série de surrégime d'un gardien, crise de confiance ou dynamique d'effondrement — **jamais traitées comme des vérités éternelles** ; elles doivent être recontrôlées si l'acteur change de club, d'entraîneur ou de forme.
4. **Cycle d'usage** :
   - **Avant une analyse pré-match** : vérifier si des acteurs du match (équipes, joueurs clés, entraîneurs, arbitre) ont déjà une fiche ici et croiser leurs notes avec les données fraîches du jour.
   - **Après chaque reverse-analyse** : ajouter une ligne datée aux acteurs qui ont marqué le match (ou créer leur fiche si un profil net vient d'apparaître).

---

## Modèle standard d'une fiche acteur

```markdown
# [Nom de l'acteur] — [Catégorie : Équipe / Joueur / Entraîneur / Arbitre]

- **Contexte actuel** : [Club / Compétition / Poste] *(mis à jour le `AAAA-MM-JJ`)*

## Traits durables observés
- ...

## Tendances temporaires (à re-vérifier avant chaque match)
- ...

## Journal des matchs marquants
- **`JJ/MM/AAAA` — [Match]** : [Fait concret observé + enseignement utile]
```

### Complément obligatoire pour les fiches `entraineurs/` (profil comportemental — `Piste 25`)
Chaque fiche d'entraîneur doit aussi documenter, dès que des faits datés sont observés :
- **Joueurs protégés & gestion des cadres** : qui il préserve sur le banc pour l'impact en `2e` mi-temps (`46e`–`65e`) vs qui il fait enchaîner sans souffler.
- **Comportement après les gros matchs / grosses compositions** : rotation ligne par ligne, relâchement / sorties précoces à `+2` buts, ou empilement de stars.
- **Prise de décision en cours de match** : changements réactifs rapides quand mené vs gestion conservatrice.
- **Habitudes en coupe nationale (`Piste 26`)** : catégorie habituelle de composition alignée selon le tour et l'écart de division (`Catégorie 1` onze-type `>= 7/11` ou doublures internationales encadrées d'un top `4`, `Catégorie 2a` mixte `5–6/11` avec gardien n°1, `Catégorie 2b` mixte avec gardien n°2 ou verrou vital coupé, `Catégorie 3` bis `<= 4/11` décousue) et maintien du gardien n°1 ou titularisation systématique du gardien n°2.
