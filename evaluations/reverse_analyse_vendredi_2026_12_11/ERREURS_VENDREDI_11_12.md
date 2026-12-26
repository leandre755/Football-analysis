# Fiche des erreurs — vendredi `11/12/2026` (`6` matchs)

- **But** : proposer les ajouts à [`methode/07_index_erreurs_predictions.md`](https://github.com/leandre755/Football-analysis/blob/main/methode/07_index_erreurs_predictions.md), au même format (ce qui pousse à l'erreur, antidote). Rien n'a été écrit dans le dépôt : ce fichier est la proposition.  
- **Fiches reverse** : [`01`](http://01_reverse_udinese_vs_frosinone.md) · [`02`](http://02_reverse_elche_vs_sevilla.md) · [`03`](http://03_reverse_auxerre_vs_toulouse.md) · [`04`](http://04_reverse_almeria_vs_albacete.md) · [`05`](http://05_reverse_hambourg_vs_schalke.md) · [`06`](http://06_reverse_bolton_vs_wrexham.md)

---

## 1\. Les erreurs de la soirée, rangées par cause

| Cause | Matchs | Ce qui s'est passé |
| :---- | :---- | :---- |
| **n°18** score central « moyen » | `01`, `02`, `04`, `06` (et `03`, juste) | `1 - 1` annoncé pour `4` finales sur `6`, `1` réel. `12` buts annoncés, `18` réels. Almería : la fiche décrivait le recul d'Almería et les corners concédés, puis gardait `1 - 0` au centre (réel `3 - 3`). |
| **n°19** habitude prise pour un mécanisme | `02`, `05`, `06` | Séville « a marqué dans ses `7` derniers matchs » avec `14` buts pour `7,48` attendus dehors : un surrégime, pas un moteur ; `0 - 0` à Elche. Étiquettes de la `Piste 29` sans moteur : « verrou frais » de Hambourg (`0 - 3` à la pause), « sprinter d'entame » de Bolton (`0,22` but attendu). |
| **n°2** prémisse de composition non revérifiée | `01`, `03`, `04`, `05` | Toutes les fiches étaient écrites avant les onze officiels. Udinese « sans attaquant, en `5-4-1` » : `Bayo` et `Zaniolo` titulaires en `3-5-2`. Auxerre et Toulouse en `4-2-3-1`, pas dans les systèmes prévus. Almería sans `Pulido` ni `Džodić`, avec `Bonini`. Hambourg avec `Stange` et pas `Daka`. |
| **n°5** gardien | `04`, `05`, `06` | Dans les deux sens : `Mariño` « en état de grâce » prend `3` buts ; `Bazunu` « en dessous » est joueur du match ; `Karius` fait le grand soir que la fiche gardait en variante. |
| **n°7** variance d'exécution | `03`, `04`, `05` | Contre-son-camp de `Tapé` (`79e`) ; `3` montants de Toulouse ; perte de balle de Hambourg à la relance (`0 - 3`). Le penalty d'Almería est jugé comme une occasion (faute de `Lelo` dans sa surface), pas comme du hasard. |
| **Nouvelle : n°20** coups de pied arrêtés absents | `01`, `04`, `05` | `6` des `18` buts viennent d'un corner ou d'un coup franc, plus `1` penalty. Aucune fiche ne comptait les buts sur coups de pied arrêtés. Voir §2. |

## 2\. Proposition : `Cause n°20` — Les coups de pied arrêtés laissés hors du compte des buts (`11/12/2026`)

- **Ce qui pousse à l'erreur** : les fiches jugent la force offensive sur le jeu (buts attendus, grosses occasions, « crée mais convertit mal »). Un attaquant faible dans le jeu peut pourtant marquer sur corner, et une équipe qui recule quand elle mène concède des corners. Le pack ne permet pas de le voir : sa colonne des buts sur coups de pied arrêtés (`buts_cpa`) vaut `0` pour toutes les équipes, ce qui est une donnée manquante, pas une réalité.  
- **Cas du `11/12/2026`** :  
  - *Udinese `2 - 3` Frosinone* : `2` des `5` buts sur corner (`Abankwah` `32e`, `Monterisi` `90+3e`).  
  - *Almería `3 - 3` Albacete* : `2` buts d'Albacete sur corner (`Ortuño` `5e` après un corner joué en retrait, `Pepe Sánchez` `83e`), plus un penalty ; Albacete `8` corners contre `3`.  
  - *Hambourg `1 - 3` Schalke* : coup franc prolongé (`Karaman` `10e`) et tête sur corner (`Bornauw` `83e`), le seul but de Hambourg, celui qui valide la prédiction.  
  - *Contre-exemples* : Bolton \- Wrexham (`5` corners de Wrexham, tête de `Whiteman`, aucun but) ; Elche \- Séville (`6` corners d'Elche, `0` but). Un volume de corners ne fait pas un but : il faut des cibles et un tireur.  
- **Antidote proposé** :  
  1. Pour chaque équipe, relever dans une autre source que le pack les buts marqués et encaissés sur coups de pied arrêtés cette saison, le tireur habituel et les cibles aériennes présentes ce soir.  
  2. Quand la `Ligne 7` donne un écart de corners net, se demander qui en profite sur le score, pas seulement sur le nombre de corners.  
  3. Corriger le collecteur du pack pour que `buts_cpa` soit rempli, ou le marquer « inconnu » au lieu de `0`.

## 3\. Cas à ajouter aux causes existantes

- **`Cause n°18`, cas du `11/12/2026`** : `1 - 1` annoncé `4` fois sur `6`, `1` réel. Le contrôle de la `Cause n°18` a été écrit pour Bolton (deux mécanismes nommés), et la lecture du match était bonne (Wrexham domine) : c'est la finition de Wrexham qui a manqué. À Almería, au contraire, la fiche avait le mécanisme (recul d'Almería, corners concédés) et ne l'a pas porté au score central. *Antidote complémentaire* : quand une fiche décrit un mécanisme qui produit un but, le score central doit le contenir, ou la fiche doit écrire pourquoi il ne jouera pas ce soir.  
- **`Cause n°19`, cas du `11/12/2026`** : Séville « marque dans ses `7` derniers matchs », note `7,1` ; moteur réel : un surrégime de finition (`14` buts pour `7,48` attendus dehors), donc pas une cause qui se prolonge. Réel : `0 - 0`, `3` tirs cadrés. La note aurait dû partir de la fréquence habituelle (`72 %`) et descendre (environ `6,0` à `6,5`), pas monter.  
- **`Cause n°19`, `Piste 29`** : sur `5` matchs où la fiche a utilisé une étiquette de régime d'entame, `0` juste, `2` à affiner, `3` trompeuses. Hambourg : la fiche écrivait elle-même que le « verrou » tenait à la qualité de Stuttgart et du Bayern, puis l'a gardé.  
- **`Cause n°2`, cas du `11/12/2026`** : `4` fiches sur `6` reposaient sur une composition qui n'a pas eu lieu. Le corner d'Udinese a tenu malgré une prémisse fausse (`6` corners), ce qui reste une réussite de hasard pour la cause. *Antidote complémentaire* : à `H-1`, relire seulement la prémisse qui porte la prédiction principale (le système, la pointe, le défenseur annoncé) et baisser la note quand elle tombe.  
- **`Cause n°5`, cas du `11/12/2026`** : `3` lectures de gardien sur `5` trompeuses (`Mariño`, `Bazunu`, et `Dituro` à Elche). Rappel du `05/12` confirmé : la forme d'un gardien est un état, pas une promesse.

## 4\. Ce que la soirée n'a pas montré

- Pas de carton rouge ni de penalty manqué : la `Cause n°7` pèse peu ce soir.  
- La `Note A` (lisibilité du score) était basse partout (`3,5` à `5,0`) et un seul score final est exact : comme le `05/12`, elle a bien annoncé la dispersion.

\[Claude (modèle non précisé) — Claude Duet\]