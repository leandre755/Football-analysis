# Reverse-analyse — Atromitos `0 - 3` AEK Athènes

- **Compétition et coup d'envoi** : Super League grecque, match en retard (« αναβληθέν », selon iefimerida ; journée non donnée), mercredi `16/12/2026`, `17:00` UTC selon la fiche d'avant-match, à Peristeri.
- **Fiche d'avant-match** : Claude Doc « Mercredi 16 décembre 2026 : analyses et coupon socle », section 7, « Fiche : Atromitos – AEK Athènes » (lue en entier), et fichier `analyses/2026-12-16/analyse_mercredi_16_12_2026.md` (§1, §6 et mise à jour du `15/12` à `00:45` UTC qui fait entrer le match dans le coupon). Pré-analyse à J-2, compositions inconnues, aucune reprise `H-1` trouvée. Les rangs, séries et résultats antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12/2026`) : iefimerida.gr (compte rendu daté du `16/12/2026` à `20:52` : pause, buts et actions, onzes, remplacements, occasions), tanea.gr (chronique datée du `16/12/2026` à `22:20` : mouvement tactique de la pause, entraîneur d'AEK, séquence de `21` minutes). Les pages statshub, ESPN, Fox Sports et Sportinglife trouvées renvoient toutes à d'anciens matchs entre ces deux équipes (`07/12/2025`, `15/03/2026`) : écartées.
- **Données manquantes** : tirs, tirs cadrés, buts attendus, possession, corners, fautes, cartons (aucun carton cité par la presse lue, ce qui n'établit pas qu'il n'y en a pas eu), systèmes de jeu, banc des remplaçants non entrés, arbitre, entraîneur d'Atromitos. Minute du troisième but : `78'` selon iefimerida, `77'` selon tanea (écart d'une minute, non tranché ; `78'` retenu ci-dessous). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx atromitos_aek_16_12.xlsx --out-md atromitos_aek_16_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `0 - 1` (AEK devant) | `0 - 0` | Raté |
| Score final | `1 - 2` | `0 - 3` | Raté (issue juste) |
| `MT / Fin` | `V2 / V2` | `X / V2` | Raté |
| `1re MT / 2e MT` séparées | `V2 / X` (`0 - 1` puis `1 - 1`, déduit des deux scores de la fiche) | `X / V2` (`0 - 0` puis `0 - 3`) | Raté |
| **Prédiction principale : victoire d'AEK** | Note B `7,0 / 10` | `0 - 3` | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Note A** : absente de la fiche AEK. Variantes de score : absentes de la fiche.
- **Buts** (iefimerida ; score recalculé à chaque but) : `57'` Vitalis pour AEK (`0 - 1`), au bout d'une percée individuelle dans l'axe, un une-deux avec Zini et une frappe dans le but vide ; `62'` Mager (`0 - 2`), frappe du gauche après un ballon de Marin qui a résisté à la pression ; `78'` Jović (`0 - 3`), en contre, lancé par Mager, seul face au gardien Chouteziotis (action de départ examinée pour une faute de Pilios sur Ofori, but validé). Les trois buts viennent du jeu courant ; aucun penalty, aucun but de la tête, aucun but contre son camp cité.
- **Occasions citées par iefimerida** : pour AEK, Koita au-dessus (`5'`), frappe lointaine de Zini et double arrêt de Chouteziotis (`9'`), tête de Zini sur coup franc de Mager captée (`37'`), reprise de Zini sur la barre (`56'`), frappe de Jović sur la barre (minute non donnée, en seconde période) ; pour Atromitos, Papadopoulos à côté (`16'`, premier tir d'Atromitos), frappe lointaine de Tsoumper arrêtée par Strakosha (`31'`), tête de Perea sur centre de Lyratzis (`52'`), tête de Perea à côté (`84'`). tanea écrit qu'AEK n'a eu « aucune frappe cadrée satisfaisante » en première mi-temps et qu'il est entré `4` fois dans la surface d'Atromitos pendant les `21` minutes de sa domination en seconde période.
- **Occasions et ballon en chiffres** : tirs, cadrés, buts attendus, possession, corners : absents des sources lues.
- **Discipline** : cartons et fautes non cités par les sources lues.

## 2. Composition et lecture d'entraîneur

- **AEK (Nikolić selon tanea ; système non donné par les sources)**, onze selon iefimerida : Strakosha (gardien, titulaire), Rota, Moukoundi, Relvas, Pilios, Marin (titulaires) ; Zini (titulaire sorti à la `75e`), Mager (titulaire sorti à la `82e`, buteur à la `62e`, passeur à la `78e`), Koita (titulaire sorti à la `82e`), Vitalis (titulaire sorti à la `88e`, buteur à la `57e`), Jović (titulaire sorti à la `88e`, buteur à la `78e`). Entrants : Gacinović (entrant à la `75e` pour Zini), Kairinen (entrant à la `82e` pour Mager), João Mário (entrant à la `82e` pour Koita), Mantalos (entrant à la `88e` pour Vitalis), Argyriou (entrant à la `88e` pour Jović). Noms transcrits du grec par l'auteur de cette fiche (déduit).
- **Atromitos (entraîneur non nommé par les sources lues ; système non donné)**, onze selon iefimerida : Chouteziotis (gardien, titulaire), Mountes, Mitoglou, Garcia, Lyratzis, Tsoumper, Perea (titulaires) ; Papadopoulos (titulaire sorti à la `70e`), Tsingaras (titulaire sorti à la `70e`), Sertzinio (titulaire sorti à la `70e`), Magnusson (titulaire sorti à la `81e`). Entrants : Tzovaras (entrant à la `70e` pour Papadopoulos), Moutoussamy (entrant à la `70e` pour Tsingaras), Ofori (entrant à la `70e` pour Sertzinio), Tsagdis (entrant à la `81e` pour Magnusson).
- **Joueurs annoncés au pré-match** : la fiche AEK ne nomme aucun joueur. Elle cite seulement, sans nom, « le buteur titulaire » d'AEK comme incertitude : Jović, avant-centre selon l'usage, a débuté et marqué (son rôle de « buteur titulaire » au sens de la fiche est déduit). Absences : « pas d'absence connue (`null`) » selon la fiche ; rien à comparer.
- **Rotation annoncée** (« 3e match en 8 jours pour AEK, donc une rotation est possible ») : l'ampleur de la rotation n'est **pas mesurable au dossier**, faute du onze d'AEK contre Volos et contre Galatasaray dans les sources lues.
- **Lecture d'entraîneur** : selon tanea, Nikolić a échangé les positions de Mager et de Koita au début de la seconde période, ce que le chroniqueur relie au déblocage ; les deux premiers buts arrivent `12` et `17` minutes après la reprise, et Mager marque le deuxième et donne le troisième. Le lien de cause entre ce changement et les buts est l'avis d'un chroniqueur, plausible, non vérifiable sans les positions ni les données par période (non tranché). Atromitos fait trois changements simultanés à la `70e`, à `0 - 2`.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Une première mi-temps fermée** : `0 - 0`. tanea écrit qu'Atromitos a beaucoup couru et fermé les couloirs de passe, et qu'AEK n'a pas eu de frappe cadrée satisfaisante ; iefimerida cite quand même deux arrêts de Chouteziotis (`9'`, `37'`) et un arrêt de Strakosha (`31'`).
2. **Un échange de positions à la pause, puis `21` minutes d'AEK** : Nikolić échange Mager et Koita (tanea). Zini touche la barre à la `56e`, Vitalis ouvre à la `57e`, Mager double à la `62e`, Jović touche la barre puis marque en contre à la `78e`.
3. **Atromitos ne marque pas** : `0` but ; ses occasions citées sont une frappe lointaine arrêtée et deux têtes de Perea (`52e`, `84e`). Création chiffrée absente des sources lues.

### 3.2 Ce qui a tenu

- **La victoire d'AEK** (`Ligne 1`, `Ligne 4`) : la fiche la fondait sur un profil d'adversaire, pas sur une série nue. Atromitos à domicile avait perdu contre les deux autres gros du championnat (Panathinaikos `0 - 4`, Olympiacos `1 - 2` le `13/12`, selon la fiche) et n'avait battu que le dernier ; AEK, `3e`, est de ce profil de géant. Ce profil était bien présent sur le terrain. *Création* : AEK a eu les occasions les plus nombreuses citées par la presse (`5` pour AEK contre `4` pour Atromitos dans la liste d'iefimerida, sans chiffres de tirs), et `4` entrées dans la surface en `21` minutes selon tanea. *Conversion*, à part : `3` buts, tous en jeu courant, par trois buteurs différents (Vitalis, Mager, Jović), dont deux sur action construite et un en contre à `0 - 2`. Le résultat ne dépend d'aucun fait isolé (penalty, exclusion, erreur de gardien citée).
- **Un pari sans nombre de buts** (`Création et conversion`) : la fiche ne prédisait que le vainqueur, faute de lire la conversion d'AEK hors de chez lui. Ce choix a protégé la prédiction principale de l'écart sur le score.

### 3.3 Ce qui a manqué

- **Le `0 - 1` à la pause** : la fiche annonçait AEK devant à la pause sans écrire de mécanisme pour ce moment (aucune ligne ne traite la première mi-temps). Le `0 - 0` vient, selon tanea, d'un Atromitos qui a fermé les couloirs avant la pause, et le déblocage d'un réglage d'AEK à la pause. Ce qui aurait permis de le voir : la fiche notait elle-même qu'AEK ne marquait qu'`1` but par match à l'extérieur (`5` en `5` déplacements) ; une équipe qui convertit peu dehors a peu de raisons d'être devant à la pause sans déclencheur nommé.
- **Le `1 - 2` final** : AEK a gagné `0 - 3`. La fiche donnait à Atromitos un but sans le justifier (aucune ligne ne décrit comment Atromitos marquerait) et à AEK `2` buts alors qu'elle écrivait une conversion faible dehors. Les deux erreurs vont en sens contraires : Atromitos n'a pas marqué, AEK a marqué plus que sa moyenne extérieure relevée par la fiche. La part du réglage de la pause et celle de l'ouverture du match après le `0 - 1` (Atromitos obligé de sortir, but en contre à la `78e`) sont plausibles, non isolables au dossier.
- **La conversion faible d'AEK hors de chez lui** (`Création et conversion`) : la fiche écrivait « seulement `1` par match à l'extérieur : la conversion hors de chez lui est plus faible », sans en donner la cause (qui finissait, quels adversaires). AEK marque `3` fois. La série était un résultat sans mécanisme ; elle n'avait pas de force pour prédire, et la fiche l'a d'ailleurs gardée hors de la prédiction principale.
- **La fatigue d'AEK** (`Ligne 6 et fraîcheur`, risque principal du coupon) : AEK a marqué ses trois buts entre la `57e` et la `78e` ; aucun signe de baisse en fin de match n'est cité. Données physiques absentes : non mesurable au dossier.

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : la victoire d'AEK, par le profil d'adversaire (Atromitos battu chez lui par les deux autres gros).
- **Non lisible avec la fiche** : le `0 - 0` à la pause et l'ampleur, qui dépendent d'un réglage à la pause et d'un match ouvert après le `0 - 2`.
- **Non tranché** : l'effet réel de l'échange Mager–Koita, l'ampleur de la rotation d'AEK, la création chiffrée des deux équipes.

## 4. Ce que la note aurait dû dire

- **Note B `7,0 / 10` sur « victoire d'AEK »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement est passé avec trois buts d'écart, sans dépendre d'un fait isolé. Le retrait de `0,5` pour « conversion plus faible dehors et fatigue » n'avait pas de cause écrite pour la conversion ; il ne se juge pas sur un match.
- **Note A** : absente de la fiche ; rien à juger. Les scores annoncés (`0 - 1`, `1 - 2`) ont tous deux manqué, ce qui aurait dû se traduire par une lisibilité du score faible.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Ligne 1` | Atromitos `1` victoire en `6` réceptions ; AEK `3e`, mais `2` victoires sur `5` dehors | AEK gagne `0 - 3` à Peristeri | Juste sur le sens ; la série extérieure d'AEK n'a pas pesé |
| `Ligne 4` | Atromitos battu chez lui par les deux autres gros, AEK du même profil | défaite d'Atromitos `0 - 3` | Juste |
| `Ligne 2` | AEK sort de `4-0`, `1-0`, `3-2` et d'un `3-3` en Europe | victoire d'AEK | Juste, sans mécanisme écrit à juger au-delà du résultat |
| `Ligne 6 et fraîcheur` | 3e match en 8 jours, rotation possible ; pas d'absence connue | onze d'AEK connu, onzes précédents non lus ; buts entre la `57e` et la `78e` | Rien à juger : non mesurable au dossier (onzes d'AEK contre Volos et Galatasaray, données physiques absents) |
| Création et conversion | conversion d'AEK plus faible dehors (`1` but par match) ; pas de nombre de buts prédit | `3` buts d'AEK en jeu courant ; tirs et buts attendus absents | Trompeur sur ce match (série sans cause) ; sans effet sur la prédiction principale |
| Robustesse composition | rotation légère : la prédiction tient ; grosse rotation : risque de nul | ampleur de la rotation non mesurable ; Jović titulaire | Rien à juger : non mesurable au dossier (onzes précédents absents) |
| Score à la pause et score final | `0 - 1`, puis `1 - 2` | `0 - 0`, puis `0 - 3` | Faux |
| `Ligne 3` | absente de la fiche | — | Rien à juger : non activée au pré-match |
| `Ligne 5` | `null` (pas de buts attendus) | — | Rien à juger : non activée au pré-match |
| `Ligne 7` | `null` (pas de corners) | — | Rien à juger : non activée au pré-match |
| Boussole | `null` | — | Rien à juger : non activée au pré-match |
| Pistes à l'essai, `Verrous 1` et `2` | absents de la fiche (aucune piste nommée) | — | Rien à juger : non activée au pré-match |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Confirmation (Cause n°3, création contre conversion)** : une moyenne de buts à l'extérieur sans cause (qui finit, contre qui) ne dit rien du match suivant ; la fiche l'a gardée hors de la prédiction principale, ce qui était juste, mais l'a quand même laissée peser sur le score (`1 - 2`) et sur la note (`-0,5`).
- **Proposition (scores annoncés)** : un score à la pause ne s'écrit qu'avec un mécanisme pour la première mi-temps (qui ouvre, comment) ; à défaut, la fiche écrit le `0 - 0` comme scénario par défaut contre un bloc qui ferme, ou ne donne pas de score à la pause.
- **Proposition (but du receveur)** : un but accordé au receveur dans le score final doit nommer sa voie (coup de pied arrêté, joueur, couloir) ; sans voie écrite, le score central reste à `0` pour lui.

## 7. À reporter dans `acteurs/`

- **equipes/aek_athenes.md** : `16/12/2026`, Atromitos `0 - 3` AEK (pause `0 - 0`), match en retard ; trois buts en jeu courant entre la `57e` et la `78e`, par Vitalis, Mager et Jović ; selon tanea, échange des positions de Mager et Koita à la pause, avant les `21` minutes de domination ; troisième match en huit jours selon la fiche d'avant-match.
- **equipes/atromitos.md** (à créer si absent) : `16/12/2026`, perd `0 - 3` contre AEK après Panathinaikos `0 - 4` et Olympiacos `1 - 2` à domicile (selon la fiche d'avant-match) ; première mi-temps fermée (`0 - 0`), couloirs fermés selon tanea ; triple changement à la `70e` à `0 - 2`.
- **joueurs/luka_jovic.md** : `16/12/2026`, titulaire (sorti à la `88e`), buteur à la `78e` en contre sur passe de Mager, une frappe sur la barre.
- **joueurs/mager.md** (AEK, prénom non donné par les sources) : `16/12/2026`, titulaire (sorti à la `82e`), buteur du gauche à la `62e`, passeur à la `78e` ; poste changé à la pause selon tanea.
- **joueurs/vitalis.md** (AEK, prénom non donné par les sources) : `16/12/2026`, titulaire (sorti à la `88e`), buteur à la `57e` après une percée dans l'axe.
- **joueurs/zini.md** (AEK) : `16/12/2026`, titulaire (sorti à la `75e`), une reprise sur la barre (`56e`), deux tentatives arrêtées.
- **joueurs/** gardiens : Strakosha (AEK) titulaire, un arrêt cité (`31e`), cage inviolée ; Chouteziotis (Atromitos) titulaire, arrêts cités aux `9e` et `37e`, `3` buts encaissés.
- **joueurs/perea.md** (Atromitos) : `16/12/2026`, titulaire, deux têtes (`52e`, `84e`), principale menace citée d'Atromitos.
- **entraineurs/nikolic.md** (AEK, prénom non donné par les sources) : `16/12/2026`, réglage à la pause (Mager et Koita échangés) suivi de trois buts ; cinq changements entre la `75e` et la `88e`.
- **arbitres/** : arbitre non nommé par les sources lues ; cartons non cités.

[Claude — Claude Duet]
