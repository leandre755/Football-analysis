# Reverse-analyse — KV Mechelen `0 - 4` Union Saint-Gilloise

- **Compétition et coup d'envoi** : Pro League belge (`14e` journée selon la fiche d'avant-match), dimanche `13/12/2026`, `17:30` UTC, Achter de Kazerne (AFAS Stadion), Malines.
- **Fiche d'avant-match** : Google Doc « 12_mechelen_vs_union » (dossier « Soir » du `13/12`), prédiction **figée et envoyée avant le coup d'envoi** : « Union gagne », Note B `6,0 / 10`. La fiche a été rédigée après coup sans changer la prédiction ; sa section « Écart avec la lecture rapide » proposait « Union marque » (note autour de `8,3`) : ce n'est pas la prédiction jugée. L'INDEX du soir confirme « Union gagne (figée) », `6,0`, `0-1 / 1-2`, aucune reprise. Les rangs, absences, entraîneurs et chiffres d'avant-match cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : ESPN (page match et page statistiques des joueurs du match `401878916`, datées du `13/12/2026`, saison 2026-27 : score, buts et minutes, penalty, onzes, systèmes, remplacements, possession, tirs, tirs cadrés, passes, corners, hors-jeu, fautes, arrêts, nombre de passes décisives par joueur) ; voetbalkrant.com (titres du direct daté « 13/12/2026 18:30 · Speeldag 14 · Achter de Kazerne », lus dans les résultats de recherche, pages bloquées depuis ce poste : « Sykes kopt op de lat », « De 0-3 van Zeneli afgekeurd voor buitenspel », « Kricfalusi doet mee aan Union-feest en kopt 0-4 binnen »). Les pages ESPN `401866273` et rusg.brussels lues concernaient le match d'avril `2026` : écartées.
- **Données manquantes** : score à la pause non écrit par les sources (déduit `0 - 2` des minutes des buts) ; buts attendus, grosses occasions, cartons, arbitre, découpage par mi-temps des statistiques ; action de chaque but, faute du penalty, minute du but refusé et de la barre de Sykes ; lien entre passes décisives et buts ; bancs complets. Les postes des joueurs dans le match ne sont pas donnés (seul l'ordre ESPN et le système affiché). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx mechelen_union_13_12.xlsx --out-md mechelen_union_13_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (Union devant) | `0 - 2` (déduit des minutes des buts) | Raté (issue juste) |
| Score final | `1 - 2` (central), variante figée `0 - 1` | `0 - 4` | Raté (issue juste) |
| `MT / Fin` | `V2 / V2` | `V2 / V2` | Juste |
| `1re MT / 2e MT` séparées | `V2 / X` (`0 - 1` puis `1 - 1`) | `V2 / V2` (`0 - 2` puis `0 - 2`) | Raté sur la 2e MT |
| **Prédiction principale : Union gagne** | Note B `6,0 / 10` | `0 - 4` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (ESPN ; score recalculé à chaque but) : `32'` Besfort Zeneli (`0 - 1`), `35'` Raul Florucz (`0 - 2`), `73'` Kevin Rodríguez sur **penalty** (`0 - 3`), entrant à la `61e` pour Florucz, `86'` Ondřej Kričfaluši, de la tête selon le titre voetbalkrant (`0 - 4`). Passes décisives selon ESPN, sans lien avec un but précis : Smith `2`, Mofokeng `1`. Mofokeng étant sorti à la `61e`, sa passe porte sur le premier ou le deuxième but (déduit). La faute qui a donné le penalty n'est décrite par aucune source lue : sa part de hasard reste **non tranchée**. Les actions des trois buts de jeu ne sont pas décrites au-delà de la tête de Kričfaluši : origine (coup de pied arrêté ou jeu courant) **non tranchée**.
- **Autres faits** (titres voetbalkrant, minutes absentes) : un but de Zeneli qui aurait fait `0 - 3` refusé pour hors-jeu, donc entre la `35e` et la `73e` (déduit) ; une tête de Sykes sur la barre (score au moment de l'action non tranché).
- **Occasions et ballon (Malines à domicile - Union à l'extérieur, match entier, ESPN)** : possession `38 % - 62 %`, avantage Union ; tirs `7 - 17`, avantage Union ; tirs cadrés `2 - 5`, avantage Union ; tirs contrés `2 - 4` ; passes `351 - 575` (réussite `74 % - 82 %`) ; corners `3 - 4` ; hors-jeu `0 - 6` ; arrêts : De Wolf (Malines) `1`, Koffi (Union) `2`. Les `5` tirs cadrés d'Union donnent `4` buts et `1` arrêt. Part de ces totaux après le `0 - 2` de la `35e` : non isolable au dossier. Buts attendus : absents des sources lues.
- **Discipline** : fautes `12 - 11` (Malines - Union) ; cartons et arbitre : non trouvés.

## 2. Composition et lecture d'entraîneur

- **Malines (intérim Van Handenhoven–Magerman selon la fiche ; `3-4-3` selon ESPN, la fiche attendait un `3-4-2-1`)** : De Wolf (gardien, titulaire), Hammar, Praet, Koudou, Van Brederode, Van Meirvenne (titulaires) ; Decoene (titulaire sorti à la `45e`), Diouf (titulaire sorti à la `45e`), Lohunanu-Mbasi (titulaire sorti à la `68e`), Michez (titulaire sorti à la `74e`), Corbanie (titulaire sorti à la `79e`). Entrants : Eerdhuijzen (entrant à la `45e` pour Decoene), Marsà (entrant à la `45e` pour Diouf), Kireev (entrant à la `68e` pour Lohunanu-Mbasi), Antonio (entrant à la `74e` pour Michez), Salifou (entrant à la `79e` pour Corbanie).
- **Joueurs de Malines annoncés au pré-match** : les dix titulaires probables du pack hors Marijnissen sont titulaires (De Wolf, Corbanie, Diouf, Michez, Hammar, Praet, Koudou, Van Meirvenne, Van Brederode, Lohunanu-Mbasi) ; le « remplaçant inconnu » de Marijnissen est Decoene, titulaire (déduit : seul titulaire hors du onze probable ; son poste n'est pas donné par la source). Marijnissen, suspendu selon la fiche : ni titulaire ni entrant ; banc non lu. Struyf, Ayodele, Hjelde, St. Jago, blessés selon la fiche : ni titulaires ni entrants ; banc non lu.
- **Union (David Hubert, `3-4-2-1` selon ESPN)** : Koffi (gardien, titulaire), Sykes, Kričfaluši, De Roeve, Smith, Schoofs (titulaires) ; Mofokeng (titulaire sorti à la `61e`), Florucz (titulaire sorti à la `61e`, buteur), Patris (titulaire sorti à la `76e`), Van de Perre (titulaire sorti à la `76e`), Zeneli (titulaire sorti à la `81e`, buteur). Entrants : Aquino (entrant à la `61e` pour Mofokeng), Kevin Rodríguez (entrant à la `61e` pour Florucz, buteur sur penalty), Chibani (entrant à la `76e` pour Patris), Zorgane (entrant à la `76e` pour Van de Perre), Olaru (entrant à la `81e` pour Zeneli).
- **Joueurs d'Union annoncés au pré-match** : le onze probable ysscores est conforme aux onze titulaires. ESPN range Patris avec Sykes et Kričfaluši derrière, et De Roeve avec Smith, Schoofs et Van de Perre au milieu, alors que la fiche plaçait De Roeve en défense et Patris en piston droit : poste réel **non tranché** (la source ne donne qu'un ordre d'affichage). Sylla (suspendu) et Havenaar (blessé) selon la fiche : ni titulaires ni entrants ; banc non lu. Biondic et Mac Allister (blessés anciens) : ni titulaires ni entrants ; banc non lu. Chibani et Zorgane, annoncés au banc : entrants à la `76e`. Rodríguez, cité au `Verrou 1` (« sans Rodríguez au départ ») : entrant à la `61e`, buteur.
- **Lecture d'entraîneur** (`Piste 35`) : côté Union, la rotation annoncée (défense et pivot renouvelés, couloirs et attaque gardés) est exactement celle du match. Côté Malines, l'intérim change deux joueurs à la pause, à `0 - 2` : Decoene (poste non donné par la source) et Diouf (défense à trois selon la fiche). Le motif (tactique ou physique) n'est pas donné par les sources : non tranché.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Union garde le ballon dès le départ** : `62 %` de possession et `575` passes contre `351` sur le match entier. La part de première période est non isolable au dossier.
2. **Deux buts d'Union en trois minutes, de la `32e` à la `35e`** : Zeneli puis Florucz, les deux attaquants titulaires du onze retouché. Leur construction n'est pas décrite ; Mofokeng a donné une des deux passes décisives (déduit).
3. **Malines change deux joueurs à la pause** sans que le match se resserre : un but de Zeneli est refusé pour hors-jeu à `0 - 2`, Union est pris `6` fois hors-jeu sur le match, ce qui montre des courses dans le dos de la défense de Malines (mécanisme probable, déduit du nombre de hors-jeu, non décrit par les sources).
4. **Les entrants d'Union finissent le travail** : Rodríguez, entré à la `61e`, marque le penalty de la `73e` ; Kričfaluši, défenseur, marque de la tête à la `86e`.
5. **Malines ne cadre que `2` tirs sur `7`** : Koffi fait `2` arrêts ; Michez, l'attaquant que la fiche désignait, sort à la `74e` sans but.

### 3.2 Ce qui a tenu

- **La victoire d'Union** (`Lignes 1, 2, 4`, `Verrou 1` côté Union) : la fiche la fondait sur l'écart `1er` contre `16e`, le pressing et les couloirs d'Union, gardés malgré la rotation, face à une défense de Malines privée de Marijnissen et de `4` blessés. *Création*, sur le match entier : Union tire `17` fois, cadre `5` fois et a le ballon `62 %` du temps, avec les joueurs annoncés (Patris, Smith, Zeneli, Mofokeng, Florucz). *Conversion*, à part : `4` buts sur `5` tirs cadrés, par Zeneli, Florucz, Rodríguez (penalty) et Kričfaluši ; le pressing lui-même n'est pas mesuré au dossier (aucune donnée de récupérations hautes), donc la part du pressing dans les buts est non tranchée. Le deuxième but à la `35e` met Union à deux buts d'avance sans dépendre d'un fait tardif.
- **La lecture de la rotation d'Union** (`Piste 35`, `Ligne 6`) : le onze probable est conforme ; Hubert garde Koffi, Kričfaluši, Patris, Smith, Van de Perre, Zeneli et Mofokeng, comme écrit. La crainte associée (défense inédite Sykes–Kričfaluši–De Roeve qui laisserait marquer Malines) ne s'est pas réalisée : `0` but, `2` tirs cadrés concédés.
- **Le refus du `0 - 0` à la pause** (`Piste 29`) : la porte `ET` était déclarée non remplie (Malines jamais à `0 - 0` à la pause dans ses `6` réceptions du pack). La pause se termine avec deux buts. Le comment donné (Union plus frais en début de match) n'est pas vérifiable : les tirs par période sont non isolables au dossier.
- **Le trait « bloc bas » de Vanderbiest non prolongé** (`Ligne 1`) : la fiche refusait de prolonger un trait dont le porteur était parti. Malines n'a pas tenu un bloc bas efficace (`4` buts encaissés) ; son plan réel n'est pas décrit, donc ce point confirme seulement qu'aucun poids n'était à donner à l'ancien trait.

### 3.3 Pourquoi `0 - 4` au lieu de `1 - 2`, et pourquoi Malines n'a pas marqué

- **Le but de Malines était annoncé sur un mécanisme qui ne s'est pas produit** (`Verrou 1` côté Malines, `Piste 1`, `Piste 5`) : la fiche voyait Malines marquer après l'heure par Michez, dans le dos de Smith, quand les pistons d'Union fatigueraient à `72` heures de Lyon. *Création* de Malines : `7` tirs, `2` cadrés sur le match entier. *Conversion* : `0` but ; Michez sort à la `74e`. Rien dans les sources ne montre une baisse d'Union après l'heure : Union marque deux fois entre la `73e` et la `86e`. La fatigue annoncée ne s'est pas vue au score ; Hubert a remplacé Patris à la `76e` par Chibani, ce qui a pu la couvrir (déduit, non mesurable au dossier).
- **La « conversion » de Malines était appuyée sur une série** : « Malines a marqué dans `4` réceptions sur `6` ». La fiche limitait déjà ce chiffre (`2` buts en `3` matchs contre le haut du tableau) mais en tirait quand même `1` but, sans moteur présent : le moteur de ces buts était l'équipe de Vanderbiest, et la défense d'Union recomposée n'était pas un mécanisme de création pour Malines, seulement une incertitude. Une incertitude sur la défense adverse ne vaut pas un but prédit.
- **L'ampleur d'Union a été bridée par la rotation** : la fiche réduisait Union à `2` buts parce que Rodríguez ne débutait pas et que Florucz était « seul finisseur prouvé ». Florucz et Zeneli marquent avant la pause, puis Rodríguez entre et marque. La lecture « attaque retouchée = moins de buts » oubliait que le meilleur finisseur restait disponible pour la seconde période.
- **Le scénario de la seconde mi-temps est inversé** (`Verrou 2`) : `1 - 1` annoncé, `0 - 2` réel. Le penalty de la `73e` compte dans cet écart ; son action n'est pas décrite (non tranchée).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la victoire d'Union, le refus du `0 - 0` à la pause, le maintien des couloirs et de l'attaque d'Union dans la rotation.
- **Non mesurable** : la part du pressing d'Union dans les buts, la fatigue des pistons après l'heure, le duel Michez - Smith.
- **Non tranché** : l'action du penalty, l'origine des deux premiers buts, le motif des deux changements de Malines à la pause.

## 4. Ce que la note aurait dû dire

- **Note B `6,0 / 10` sur « Union gagne »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement est passé largement et tôt (deux buts d'avance à la `35e`), sans que le frein principal nommé (défense d'Union inédite, but de Malines) se réalise. Le retrait de `-0,3` pour la conversion reposait en partie sur un but de Malines sans moteur présent ; ce volet est faux sur ce match, sans que cela suffise à dire que `6,0` était trop bas.
- **« Union marque » (lecture rigoureuse, non jugée)** : aurait aussi passé ; cela confirme la remarque de la fiche sur la meilleure facilité de réalisation de cet événement, sans recalibrer sa note.
- **Note A** : absente de la fiche ; la « lisibilité du rythme » était dite « Moyenne — sensible à la fatigue d'Union après l'heure ». Le rythme réel (deux buts avant la pause, deux après l'heure) n'a pas suivi cette sensibilité.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1` côté Union | Union `2` buts | Union `4` buts | Juste sur le but, sous-estimé sur l'ampleur |
| `Verrou 1` côté Malines | Malines `1` but (Michez, défense d'Union recomposée) | `0` but, `2` tirs cadrés | Faux |
| `Verrou 2` (scénario) | `0 - 1` à la pause, Malines marque après l'heure, `1 - 2` | `0 - 2` à la pause, `0 - 4` | Faux sur le déroulé, juste sur l'issue |
| `Ligne 1` | signal modéré pour Union ; série extérieure non prolongée, seul le style (pressing, couloirs) prolongé ; bloc bas de Vanderbiest non prolongé | Union gagne `0 - 4` avec Patris et Smith titulaires ; pressing non mesuré | Juste sur l'issue ; mécanisme du pressing non mesurable au dossier |
| `Ligne 2` | contraste de forme, mais forme de Malines liée à Vanderbiest | Malines battu nettement sous l'intérim | Juste |
| `Ligne 3` | cloison vérifiée, Europe et Coupe pour la fatigue seulement | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | signal fort (`1er` contre `16e`), pondéré par la rotation | victoire nette d'Union malgré la rotation | Juste |
| `Ligne 5` | gardiens à poids nul | De Wolf `1` arrêt, Koffi `2` | Rien à juger : sans effet prévu au pré-match |
| `Ligne 6` | rotation d'Union en défense et au pivot ; Malines sans Marijnissen | onze d'Union conforme ; Decoene titulaire (déduit remplaçant de Marijnissen) ; Malines encaisse `4` buts | Juste sur les feuilles ; effet de la défense d'Union inédite non réalisé |
| `Ligne 7` | corners non retenus | corners `3 - 4` (Malines - Union) | Rien à juger : sans effet prévu au pré-match |
| `Piste 5` | baisse possible des pistons d'Union après l'heure ; Malines frais | Union marque à la `73e` et à la `86e` ; Patris remplacé à la `76e` | Faux sur l'effet au score ; fatigue elle-même non mesurable au dossier |
| `Piste 1` | défenses moins rodées des deux côtés ; Malines peut marquer | Malines encaisse `4` buts ; Union n'encaisse pas | Juste côté Malines, faux côté Union |
| `Piste 35` | rotation d'Union lue (défense et pivot) ; effet de l'intérim sans effet prévu | onze d'Union conforme ; deux changements de Malines à la pause | Juste sur la lecture d'Union ; volet intérim : Rien à juger, sans effet prévu au pré-match |
| `Piste 29` | porte `ET` du `0 - 0` non remplie, pause avec un but | `0 - 2` à la pause | Juste |
| `Piste 32` | aucun croisement net de couloirs | — | Rien à juger : sans effet prévu au pré-match |
| Boussole | repère de départ sans poids causal (`64 %` pour Union, `1,05 - 2,28` attendus) | — | Rien à juger : sans effet prévu au pré-match |
| Autres pistes | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Verrou 1`, but de l'outsider)** : un but de l'équipe la plus faible ne s'écrit que sur un mécanisme présent (joueur et action qui crée, contre quel défaut adverse) ; une défense adverse « inédite » ou « recomposée » est une incertitude, pas une cause de but. Sans mécanisme, le score central garde l'outsider à `0`.
- **Confirmation (Cause n°3, création contre conversion, sens inverse)** : la fiche a réduit la conversion d'Union parce que son meilleur finisseur ne débutait pas ; un finisseur au banc reste un finisseur pour la seconde période. Pour une équipe qui fait tourner, la conversion s'estime sur les `90` minutes, entrants compris.
- **Piste 5 (fatigue ligne par ligne)** : la fatigue après un match européen à `72` heures ne s'est pas vue au score quand l'entraîneur avait déjà renouvelé deux lignes et pouvait changer les pistons ; à écrire comme condition (« si les pistons ne sont pas relevés »), pas comme fait.

## 7. À reporter dans `acteurs/`

- **equipes/kv_mechelen.md** : `13/12/2026`, premier match de l'intérim Van Handenhoven–Magerman (selon la fiche) : `0 - 4` contre Union (pause `0 - 2`, déduit) ; `3-4-3` selon ESPN ; `38 %` du ballon, `7` tirs dont `2` cadrés sur le match entier ; deux changements à la pause (Decoene, Diouf) ; `0` hors-jeu.
- **equipes/union_saint_gilloise.md** : `13/12/2026`, `72` heures après Lyon `2 - 2` (selon la fiche), rotation en défense et au pivot (Sykes, De Roeve, Schoofs, Florucz titulaires) : victoire `0 - 4` à Malines ; `62 %` du ballon, `17` tirs dont `5` cadrés, `6` hors-jeu ; `0` but encaissé avec une défense que le pack ne montrait jamais.
- **joueurs/besfort_zeneli.md** : `13/12/2026`, titulaire, buteur à la `32e`, un but refusé pour hors-jeu à `0 - 2`, sorti à la `81e`.
- **joueurs/raul_florucz.md** : `13/12/2026`, titulaire, buteur à la `35e`, sorti à la `61e`.
- **joueurs/kevin_rodriguez.md** : `13/12/2026`, entrant à la `61e` pour Florucz, tireur du penalty de la `73e` (marqué).
- **joueurs/ondrej_kricfalusi.md** : `13/12/2026`, titulaire en défense (poste exact non donné), buteur de la tête à la `86e` (selon voetbalkrant).
- **joueurs/ross_sykes.md** : `13/12/2026`, titulaire, une tête sur la barre (minute non trouvée).
- **joueurs/** passeurs d'Union : Smith `2` passes décisives, Mofokeng `1` (ESPN, buts non liés).
- **joueurs/michez.md** (Malines, attaquant désigné par la fiche) : `13/12/2026`, titulaire sorti à la `74e`, sans but ; Malines `2` tirs cadrés sur le match.
- **joueurs/** gardiens : De Wolf (Malines) `1` arrêt, `4` buts encaissés ; Koffi (Union) `2` arrêts, `0` but encaissé.
- **entraineurs/david_hubert.md** : `13/12/2026`, rotation après l'Europe ciblée sur la défense et le pivot, couloirs et attaque gardés ; double changement offensif à la `61e` (Aquino, Rodríguez) puis Chibani et Zorgane à la `76e` ; l'entrant Rodríguez marque.
- **entraineurs/** intérim de Malines (Van Handenhoven–Magerman, selon la fiche) : `13/12/2026`, premier match, `3-4-3` selon ESPN, deux changements à la pause à `0 - 2`.
- **arbitres/** : arbitre non nommé par les sources lues ; `1` penalty sifflé pour Union ; cartons non trouvés.

[Claude — Claude Duet]
