# Reverse-analyse — Al-Fayha `2 - 4` Al Nassr

- **Compétition et coup d'envoi** : Saudi Pro League, `16e` journée (365scores, Gulf News), mercredi `16/12/2026`, Al Majma'ah Sports City Stadium. Heure : `17:30` UTC selon la fiche d'avant-match, `16:00` heure du Royaume-Uni (donc UTC) selon statz.ai : écart non tranché. Arbitre : Abdullah Al Owaidan (365scores, statz.ai). Entraîneurs : Fábio Carille (Al-Fayha) et Ange Postecoglou (Al Nassr), selon 365scores.
- **Fiche d'avant-match** : `analyses/2026-12-16/analyse_mercredi_16_12_2026.md`, §5 (« Fiche : Al-Fayha – Al Nassr »), plus le §1 (tri), le §7 et la mise à jour du `15/12` (match écarté du coupon). Fiche courte : `Lignes 1, 2, 6` et un TL;DR ; pas de score annoncé, pas de Note A, pas de piste nommée. Pré-analyse à J-2, aucune reprise `H-1` trouvée.
- **Sources du match** (lues le `20/12/2026`) : 365scores (score, pause, buts et passeurs, onzes, remplaçants, absents, buts attendus, tirs, cadrés, grosses occasions, possession, corners, arbitre), statz.ai (systèmes, corners, fautes, cartons, tirs), allfootballapp (type de chaque but, onzes, remplaçants, buts attendus et tirs de Ronaldo), Gulf News (date, vérification vidéo du but de la `66e`, classement), Khel Now (date, but de la `8e` sur corner, tirs). Toutes datées du `16/12/2026` ou du `17/12/2026` et décrivant les mêmes buteurs : c'est bien le match analysé.
- **Données manquantes** : remplacements (minutes et paires entrant-sortant), minutes et noms des cartons, découpage par mi-temps des statistiques, action du but d'Alfa Semedo. Désaccords entre sources : tirs `8 - 21` (365scores, statz.ai, allfootballapp) contre `8 - 23` (Khel Now) ; cadrés `3 - 9` (365scores, statz.ai, Gulf News) contre `3 - 11` (Khel Now) ; buts attendus `1,73 - 2,54` (365scores) contre `1,71 - 2,59` (allfootballapp) ; minute du but de Lázaro `45+1'` (365scores, statz.ai, Gulf News), `45+2'` (Khel Now) ou `47'` (chronologie d'allfootballapp, dont le récit le place pourtant avant la pause). Les valeurs de 365scores sont retenues ci-dessous. Systèmes : `4-4-2` pour Al-Fayha et `4-2-3-1` pour Al Nassr selon statz.ai, alors que la répartition des onzes de 365scores suggère d'autres dispositions (non tranché). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx al_fayha_al_nassr_16_12.xlsx --out-md al_fayha_al_nassr_16_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | absent de la fiche | `1 - 2` (Al Nassr devant) | Rien à juger |
| Score final | absent de la fiche | `2 - 4` | Rien à juger |
| `MT / Fin` | absent de la fiche | `V2 / V2` | Rien à juger |
| `1re MT / 2e MT` séparées | absent de la fiche | `V2 / V2` (`1 - 2` puis `1 - 2`) | Rien à juger |
| **Prédiction principale : victoire d'Al Nassr** | Note B `7,0 / 10` (hors coupon) | `2 - 4` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (365scores pour les minutes et passeurs, allfootballapp pour le type ; score recalculé à chaque but) : `8'` Mohamed Simakan pour Al Nassr, de la tête sur un ballon d'Ângelo (`0 - 1`) ; Khel Now précise que ce ballon venait d'un corner. `35'` Samú Costa, à bout portant sur un centre d'Ângelo (`0 - 2`). `45+1'` Lázaro pour Al-Fayha, dans les six mètres, passe de Fashion Sakala (`1 - 2`). `66'` Cristiano Ronaldo, de la tête sur un centre du couloir droit de Nawaf Boushal, but confirmé après vérification vidéo (Gulf News) (`1 - 3`). `73'` Alfa Semedo pour Al-Fayha, action non décrite (`2 - 3`). `82'` Ronaldo, reprise à bout portant sur une passe de Samú Costa (`2 - 4`). Aucun penalty cité par les sources lues.
- **Occasions et ballon (Al-Fayha à domicile - Al Nassr à l'extérieur, match entier, 365scores)** : buts attendus `1,73 - 2,54`, avantage Al Nassr ; tirs `8 - 21`, avantage Al Nassr ; tirs cadrés `3 - 9`, avantage Al Nassr ; grosses occasions `3 - 7`, avantage Al Nassr ; possession `40 % - 60 %`, avantage Al Nassr ; corners `2 - 17` (365scores, recoupé par statz.ai), avantage Al Nassr. Ronaldo seul : `6` tirs, `3` cadrés, `1,36` but attendu (allfootballapp). Découpage par mi-temps : absent des sources lues.
- **Discipline** (statz.ai) : fautes `6 - 9` (Al-Fayha - Al Nassr) ; cartons jaunes `2 - 0`, joueurs et minutes non donnés ; `0` carton rouge.

## 2. Composition et lecture d'entraîneur

- **Al Nassr (Postecoglou ; `4-2-3-1` selon statz.ai)**, onze selon 365scores et allfootballapp : Bento (gardien), Salem Al Najdi, Nader Al Sharari, Mohamed Simakan, Nawaf Boushal, Samú Costa, Rakan Al-Ghamdi, Sadio Mané, João Félix, Ângelo, Cristiano Ronaldo : tous **titulaires (sortie non lue)**. Remplaçants inscrits sur la feuille (365scores) : Alkhaibari, Al-Najei, Ghareeb, Ayman Yahya, Al-Hamdan, Al-Najjar, Saad Al Nasser, Abdulkareem, Haqawi : **sur le banc, entrée non lue**. Absents selon 365scores : Abdulelah Al-Amri, Iñigo Martínez, Mubarak Al-Buainain, Sultan Al Ghanam (absents des deux listes). Khel Now évoque des problèmes de blessures dans la défense d'Al Nassr.
- **Al-Fayha (Carille ; `4-4-2` selon statz.ai)**, onze selon 365scores et allfootballapp : Orlando Mosquera (gardien), Omar Colley, Ziyad Al Sahafi, Mohammed Al-Baqawi, Ali Al-Hussain, Hugo Moura, Alfa Semedo (buteur à la `73e`), Yago Souza, Rayan Enad, Fashion Sakala (passeur à la `45+1e`), Lázaro (buteur à la `45+1e`) : tous **titulaires (sortie non lue)**. Remplaçants inscrits : Al-Harthi, Al Dakheel, Al Dowaish, Al-Jaadi, Al Beshe, Al Habeeb, Hazazi, Al-Jabri, Al-Abdulmonam : **sur le banc, entrée non lue**.
- **Joueurs annoncés au pré-match** : Ronaldo et João Félix, cités pour un « risque de suspension à vérifier » après leurs avertissements contre Al Shabab : **titulaires (sortie non lue)**, donc ni l'un ni l'autre suspendu. Samú Costa (buteur contre Al Shabab selon la fiche) : titulaire (sortie non lue), buteur à la `35e` et passeur à la `82e`. Bento (penalty arrêté contre Al Shabab selon la fiche) : titulaire (sortie non lue). Aucun joueur d'Al-Fayha n'est nommé dans la fiche.
- **Absences** : la fiche écrivait « aucun blessé signalé ». 365scores liste quatre absents chez Al Nassr, dont deux défenseurs centraux de métier selon l'usage (Iñigo Martínez, Al-Amri ; postes déduits, non donnés par la source). **Écart de lecture** : l'axe défensif d'Al Nassr était remanié (Simakan et Al Sharari associés, déduit de l'ordre de 365scores), ce que la fiche n'a pas vu.
- **Lecture d'entraîneur** : la fiche ne donnait ni onze probable ni système ; changements de Postecoglou et de Carille non lus. Rien à comparer.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Al Nassr mène `0 - 2` dès la `35e`** : tête de Simakan sur un ballon d'Ângelo à la `8e` (corner selon Khel Now), Samú Costa sur un autre centre d'Ângelo à la `35e`.
2. **Al-Fayha revient deux fois à un but** : Lázaro dans le temps additionnel de la première mi-temps (`1 - 2`), Alfa Semedo à la `73e` (`2 - 3`), après le premier but de Ronaldo à la `66e`.
3. **Ronaldo ferme le match à la `82e`** (`2 - 4`), à bout portant sur une passe de Samú Costa. Sur le match entier, Al Nassr tire `21` fois contre `8` et obtient `17` corners contre `2` ; la part de ces totaux par mi-temps n'est pas isolable au dossier.

### 3.2 Ce qui a tenu

- **La victoire d'Al Nassr** (`Ligne 1`, `Ligne 2`) : la fiche la fondait sur un écart de niveau (Al Nassr `2e`, Al-Fayha `12e`) et sur la forme d'Al Nassr (`5` victoires de suite, dont le `2 - 1` renversé contre Al Shabab), sans écrire comment cet écart produirait des buts. *Création*, sur le match entier : `21` tirs, `9` cadrés, `7` grosses occasions et `2,54` buts attendus pour Al Nassr, contre `8`, `3`, `3` et `1,73` pour Al-Fayha ; `17` corners contre `2`. Les buts d'Al Nassr viennent de centres : deux d'Ângelo (`8e`, `35e`), un de Boushal (`66e`), plus un ballon arrêté selon Khel Now pour le premier. *Conversion*, à part : `4` buts sur `9` tirs cadrés, au-dessus des buts attendus (`+1,46`), par trois buteurs (Simakan, Samú Costa, Ronaldo deux fois). Le résultat ne dépend ni d'un penalty ni d'une exclusion.
- **Les joueurs cités d'Al Nassr étaient là** (`Ligne 6`, partie avertissements) : Ronaldo, João Félix, Samú Costa et Bento ont débuté ; le risque de suspension ne s'est pas réalisé.

### 3.3 Ce qui a manqué

- **L'état de la défense d'Al Nassr** (`Ligne 6`) : la fiche n'avait vu aucune absence. Quatre joueurs manquaient, dont deux défenseurs centraux selon l'usage (déduit). Al Nassr encaisse `2` buts et `1,73` but attendu pour `8` tirs adverses, soit une qualité d'occasions concédées élevée (`3` grosses occasions). Le lien entre l'axe remanié et ces occasions est plausible, non tranché : l'action du but d'Alfa Semedo n'est pas décrite, et celui de Lázaro naît dans les six mètres sur une passe de Sakala, sans précision sur la défense.
- **L'attaque d'Al-Fayha à domicile** (`Ligne 1`) : la fiche relevait `15` buts marqués en `7` réceptions, sans dire par qui ni comment, et ne l'a pas fait peser. Al-Fayha marque deux fois. Comme la prédiction ne portait que sur le vainqueur, cette lecture n'a rien coûté ; elle aurait compté pour un score ou une cage inviolée.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la victoire d'Al Nassr par l'écart de niveau et la domination sur les centres et les ballons arrêtés (`17` corners contre `2`).
- **Lisible avec une meilleure collecte** : les absences dans la défense d'Al Nassr, que 365scores affichait.
- **Non tranché** : l'origine du but d'Alfa Semedo, les remplacements, la part de la défense remaniée dans les buts encaissés.

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « victoire d'Al Nassr »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement est passé sans dépendre d'un fait isolé, Al Nassr n'ayant jamais été rejoint au score. La part « écart de niveau `+4,0` » n'avait pas de mécanisme écrit (comment Al Nassr crée contre ce bloc) ; le match montre une voie (les centres et les corners), que la fiche n'avait pas nommée.
- **Note A** : absente de la fiche ; rien à juger.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Ligne 1` | Al-Fayha à domicile `3` victoires, `2` nuls, `2` défaites (`15` marqués, `13` encaissés) ; Al Nassr dehors `4` victoires, `1` nul, `2` défaites ; `2e` contre `12e` | Al Nassr gagne `2 - 4` ; Al-Fayha marque `2` fois | Juste sur le vainqueur |
| `Ligne 2` | Al Nassr sur `5` victoires de suite, dont un `2 - 1` renversé contre Al Shabab | sixième victoire de suite toutes compétitions (allfootballapp) | Juste, sans mécanisme écrit à juger au-delà du résultat |
| `Ligne 6`, absences | aucun blessé signalé | quatre absents chez Al Nassr selon 365scores, dont Iñigo Martínez et Al-Amri | Faux (absences manquées) ; sans effet sur la prédiction principale |
| `Ligne 6`, avertissements | Ronaldo et Félix avertis, risque de suspension | les deux titulaires | Risque non réalisé ; sans effet sur la prédiction |
| `Ligne 6`, composition au coup d'envoi | composition officielle connue seulement au coup d'envoi | sans annonce à vérifier sur le terrain | Rien à juger : sans effet prévu au pré-match |
| Hors coupon | match écarté du coupon (composition tardive) | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 3` | absente de la fiche | — | Rien à juger : non activée au pré-match |
| `Ligne 4` | absente de la fiche | — | Rien à juger : non activée au pré-match |
| `Ligne 5` | absente de la fiche (`null` pour tout le document) | — | Rien à juger : non activée au pré-match |
| `Ligne 7` | absente de la fiche (`null` pour tout le document) | corners `2 - 17` (Al-Fayha - Al Nassr), sans annonce à juger | Rien à juger : non activée au pré-match |
| Boussole | `null` | — | Rien à juger : non activée au pré-match |
| Pistes à l'essai, `Verrous 1` et `2` | absents de la fiche (aucune piste nommée) | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (collecte des absences)** : quand une fiche écrit « aucun blessé signalé » à J-2, elle doit nommer la source consultée ; ici une page de match (365scores) listait quatre absents d'Al Nassr. Une absence qui touche l'axe défensif du favori ne change pas forcément le vainqueur, mais elle change toute annonce sur ses buts encaissés.
- **Proposition (écart de niveau sans mécanisme)** : un « écart de niveau » noté `+4,0` doit nommer la voie par laquelle le favori crée contre ce bloc (centres, ballons arrêtés, profondeur) ; ici, les centres d'Ângelo et de Boushal et `17` corners, absents de la fiche.

## 7. À reporter dans `acteurs/`

- **equipes/al_nassr.md** : `16/12/2026`, Al-Fayha `2 - 4` Al Nassr (pause `1 - 2`) ; `21` tirs, `9` cadrés, `2,54` buts attendus, `17` corners, `60 %` du ballon sur le match entier (365scores) ; trois buts sur centre (deux d'Ângelo, un de Boushal), dont deux de la tête ; quatre absents (Al-Amri, Iñigo Martínez, Al-Buainain, Al Ghanam) ; `2` buts et `1,73` but attendu concédés sur `8` tirs ; `4-2-3-1` selon statz.ai.
- **equipes/al_fayha.md** (à créer si absent) : `16/12/2026`, perd `2 - 4` à domicile contre le `2e` ; marque deux fois (Lázaro, Alfa Semedo) pour `1,73` but attendu ; `2` corners contre `17` ; `4-4-2` selon statz.ai ; septième défaite de championnat selon Gulf News.
- **joueurs/cristiano_ronaldo.md** : `16/12/2026`, titulaire (sortie non lue), doublé : tête à la `66e` sur centre de Boushal, reprise à bout portant à la `82e` sur passe de Samú Costa ; `6` tirs, `3` cadrés, `1,36` but attendu ; joue malgré l'avertissement du `12/12` relevé par la fiche.
- **joueurs/angelo_gabriel.md** (Al Nassr) : `16/12/2026`, titulaire (sortie non lue), deux passes décisives sur centre (`8e`, `35e`), `5` occasions créées (allfootballapp).
- **joueurs/mohamed_simakan.md** (Al Nassr) : `16/12/2026`, titulaire (sortie non lue), buteur de la tête à la `8e` (sur corner selon Khel Now) ; associé à Al Sharari dans l'axe en l'absence d'Iñigo Martínez et d'Al-Amri (association déduite de l'ordre de 365scores).
- **joueurs/samu_costa.md** (Al Nassr) : `16/12/2026`, titulaire (sortie non lue), buteur à la `35e`, passeur à la `82e`.
- **joueurs/lazaro.md** et **joueurs/alfa_semedo.md** (Al-Fayha) : `16/12/2026`, titulaires (sortie non lue), buteurs à la `45+1e` (dans les six mètres, passe de Sakala) et à la `73e` (action non décrite).
- **joueurs/** gardiens : Bento (Al Nassr) titulaire, `2` buts encaissés sur `3` tirs cadrés ; Orlando Mosquera (Al-Fayha) titulaire, `4` buts encaissés sur `9` tirs cadrés.
- **entraineurs/ange_postecoglou.md** (Al Nassr) : `16/12/2026`, victoire `2 - 4` à Al-Fayha avec Ronaldo, Mané, João Félix et Ângelo titulaires ; changements non lus.
- **entraineurs/fabio_carille.md** (Al-Fayha) : `16/12/2026`, défaite `2 - 4` contre Al Nassr ; changements non lus.
- **arbitres/abdullah_al_owaidan.md** (à créer si absent) : `16/12/2026`, Al-Fayha - Al Nassr ; `2` jaunes pour Al-Fayha, `0` pour Al Nassr, `0` rouge, `15` fautes au total (statz.ai) ; vérification vidéo sur le but de la `66e`.

[Claude — Claude Duet]
