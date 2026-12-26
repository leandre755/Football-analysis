# Reverse-analyse — SC Braga `4 - 2` Egnatia

- **Compétition et coup d'envoi** : Ligue Conférence UEFA, phase de ligue, `6e` et dernière journée, jeudi `17/12/2026`, `20:00` UTC, Estádio Municipal de Braga (`7 339` spectateurs selon Sky Sports).
- **Fiche d'avant-match** : `analyses/2026-12-17/conference_league/04_braga_vs_egnatia.md` (compositions officielles `null` à l'écriture, aucune reprise `H-1` trouvée dans les fichiers du canal). Les rangs, entraîneurs, séries et chiffres antérieurs cités ci-dessous viennent de cette fiche.
- **Sources du match** (lues le `20/12`) : soccerstats.com (score à la pause, buts et minutes, possession, corners, part du temps en tête), statz.ai (score, buts, systèmes, tirs, tirs cadrés, corners, fautes, cartons par équipe, passes), footballcritic.com (onzes de départ avec postes et liste des remplaçants, date `17/12/2026` vérifiée), Sky Sports (commentaire minute par minute : buts, passeurs, tirs, arrêts, corners, cartons, remplacements), *A Bola* et RTP (comptes rendus : action de chaque but, classement final). uefa.com (page compositions) n'a renvoyé qu'une coquille sans données.
- **Données manquantes** : buts attendus, grosses occasions et arrêts comptés par une source (les arrêts ci-dessous sont **déduits** des tirs cadrés et des buts, et recoupés avec le commentaire Sky) ; découpage par mi-temps de la possession et des tirs (le commentaire Sky lu est coupé entre la `32e` et la `35e`) ; arbitre (aucune source lue ne le nomme : celui de la fiche, Martin Matoša, n'est pas confirmé) ; météo et état réel de la pelouse. Les systèmes divergent pour Egnatia (`4-3-3` selon statz.ai, `4-4-2` selon footballcritic). La collecte n'est donc **pas complète** au sens de `05` (règle bloquante n°1). Commande à lancer en local pour compléter (identifiant Sofascore du match à reporter) :
  `python src/football_analysis/collectors/sport/match_stats_bundle/football_match_stats_scraper.py --mode match --match-id <id_sofascore> --out-xlsx braga_egnatia_17_12.xlsx --out-md braga_egnatia_17_12.md`
- **Double-Aveugle** : `0` cote dans cette fiche.

---

## 1. Prédit contre réel

| Repère | Prédit | Réel | Verdict |
| :--- | :--- | :--- | :---: |
| Score à la pause | `1 - 0` (Braga devant) | `2 - 2` | Raté |
| Score final | `2 - 0` (central), variantes `2 - 1` et `1 - 0` | `4 - 2` | Raté (issue juste) |
| `MT / Fin` | `V1 / V1` | `X / V1` | Raté |
| `1re MT / 2e MT` séparées | `V1 / V1` (`1 - 0` puis `1 - 0`) | `X / V1` (`2 - 2` puis `2 - 0`) | Raté sur la `1re`, juste sur la `2e` |
| **Prédiction principale : Braga marque au moins un but** | Note B `8,0 / 10` | premier but à la `9e` (Pau Víctor) | **RÉUSSITE** |

`V1` : l'équipe à domicile devant ; `X` : égalité ; `V2` : l'équipe visiteuse devant.

- **Buts** (soccerstats, statz.ai, Sky Sports ; score recalculé à chaque but) :
  - `9'` **Pau Víctor** pour Braga (`1 - 0`) : à la `8e`, le tir de Milošević est repoussé par Dajsinani et Pau Víctor reprend le ballon, pied droit dans les six mètres côté droit (Sky, *A Bola*). Ce qui précède le tir de Milošević (attaque placée ou transition) : non tranché.
  - `32'` **Diogo Travassos** pour Braga (`2 - 0`) : frappe du pied gauche depuis le côté gauche de la surface, passe de Ricardo Horta, au terme d'une action collective sur la gauche (Sky, *A Bola*).
  - `35'` **Daniel Adjessa** pour Egnatia (`2 - 1`) : centre venu de la gauche, mauvaise intervention d'Arrey-Mbi dans la surface, frappe du gauche d'Adjessa (*A Bola*, RTP, Sky).
  - `41'` **Ildi Gruda** pour Egnatia (`2 - 2`) : long ballon d'Andrey Yago vers Guillem Jaime, qui sert Gruda dans l'axe ; *A Bola* parle d'une « desatenção defensiva », RTP d'une brèche sur le côté gauche de Braga.
  - `54'` **Gabriel Silva** pour Braga (`3 - 2`), entrant à la `45e` : centre de Víctor Gómez depuis la droite, reprise au second poteau (Sky, *A Bola*, RTP).
  - `68'` **Ricardo Horta** pour Braga (`4 - 2`) : frappe du droit dans l'axe de la surface, passe de Víctor Gómez « following a set piece situation » selon Sky ; RTP décrit une bonne construction à droite. Origine exacte (coup de pied arrêté direct ou suite d'action) : non tranchée entre les deux sources.
  - Aucune source lue ne signale de penalty ni de but contre son camp.
- **Occasions et ballon (Braga à domicile - Egnatia à l'extérieur, match entier)** : tirs `23 - 10`, avantage Braga ; tirs cadrés `9 - 4`, avantage Braga (statz.ai) ; possession `51 % - 49 %` (soccerstats et statz.ai), quasi égale ; passes `499 - 485` (statz.ai) ; corners `7 - 4`, avantage Braga (soccerstats, statz.ai ; recompté dans le commentaire Sky : Braga `19e`, `28e`, `45e`, `57e`, `71e`, `74e`, `85e` ; Egnatia `3e`, `51e`, `90+2e`, `90+3e`). Arrêts déduits : Dajsinani `5` (`9` cadrés moins `4` buts ; Sky en liste `5`, aux `8e`, `11e`, `21e`, `23e` et `29e`), Fontes `2` (`4` cadrés moins `2` buts ; Sky : Albanese à la `43e`, Diabaté à la `88e`). Braga en tête pendant `76 %` du temps, Egnatia `0 %` (soccerstats). Buts attendus et grosses occasions : absents des sources lues.
- **Discipline** : fautes `10 - 10` (statz.ai) ; cartons jaunes `3 - 1` (Braga : Gabri Martínez `27e`, Travassos `42e`, Flinto Costa `89e` ; Egnatia : Medeiros `64e`, selon Sky) ; `0` carton rouge.

## 2. Composition et lecture d'entraîneur

- **Braga (Franclim Carvalho, `4-2-3-1` selon statz.ai et footballcritic)**, titulaires selon footballcritic, minutes selon Sky : Bernardo Fontes (gardien, titulaire) ; Víctor Gómez (latéral droit, titulaire, passeur décisif à la `54e` et à la `68e`) ; Sergio Barcia (titulaire) ; Bright Arrey-Mbi (titulaire sorti à la `45e`) ; Diogo Travassos (latéral **gauche** selon footballcritic, titulaire, buteur à la `32e`, averti à la `42e`) ; Jean-Baptiste Gorby (titulaire) ; João Moutinho (titulaire sorti à la `61e`) ; Ricardo Horta (titulaire sorti à la `72e`, buteur et passeur) ; Pau Víctor (titulaire, buteur) ; Gabri Martínez (titulaire sorti à la `45e`, averti à la `27e`) ; Jovan Milošević (titulaire sorti à la `61e`). Entrants : Adrian Bajrami (entrant à la `45e` pour Arrey-Mbi), Gabriel Silva (entrant à la `45e` pour Gabri Martínez, buteur à la `54e`), Flinto Costa (entrant à la `61e` pour Milošević, averti à la `89e`), Demir Tıknaz (entrant à la `61e` pour Moutinho), Mario Dorgeles (entrant à la `72e` pour Horta). Banc sans entrer (liste footballcritic) : Tiago Sá, Fran Navarro, Vitor Carvalho, Gabriel Vieira, Huseinbašić, João Carvalho, Diego Rodrigues, Afonso Sousa.
- **Joueurs de Braga annoncés au pré-match** (dernier onze connu, celui de Brann) : Fontes, Barcia, Moutinho, Pau Víctor, Horta, Gabri Martínez titulaires, conformes ; Travassos titulaire mais à gauche, alors que la fiche l'annonçait latéral droit ; Adrian Barišić (ni titulaire ni entrant, absent de la liste des remplaçants de footballcritic, donc absent des deux listes) ; Bajrami (entrant à la `45e` pour Arrey-Mbi, alors qu'annoncé titulaire) ; Tıknaz (entrant à la `61e` pour Moutinho, alors qu'annoncé titulaire) ; Fran Navarro (banc sans entrer, alors qu'annoncé titulaire) ; Milošević, Dorgeles et Gabriel Silva, cités comme relais possibles (Milošević titulaire, Dorgeles et Gabriel Silva entrants) ; Huseinbašić (banc sans entrer) ; Niakaté et Lagerbielke (absents des deux listes). Víctor Gómez, Arrey-Mbi et Gorby, titulaires, n'étaient pas dans le dernier onze connu. Écart au dernier onze connu : `4` titulaires sur `11` (déduit par comparaison des deux listes).
- **Egnatia (Nevil Dede, `4-3-3` selon statz.ai, `4-4-2` selon footballcritic : système non tranché)**, titulaires selon footballcritic : Mario Dajsinani (gardien, titulaire) ; Guillem Jaime (titulaire sorti à la `70e`, passeur décisif à la `41e`) ; Eneo Bitri (titulaire) ; Numan Ajetovikj (titulaire sorti à la `70e`) ; Andrey Yago (titulaire) ; Karim Loukili (titulaire sorti à la `70e`) ; Alessandro Albanese (titulaire) ; Albano Aleksi (titulaire sorti à la `55e`) ; Fernando Medeiros (titulaire, averti à la `64e`) ; Daniel Adjessa (titulaire sorti à la `79e`, buteur à la `35e`) ; Ildi Gruda (titulaire, buteur à la `41e`). Entrants : Altin Kryeziu (entrant à la `55e` pour Aleksi), Ibrahim Diabaté (entrant à la `70e` pour Loukili), Zamiq Əliyev (entrant à la `70e` pour Ajetovikj), Geralb Smajli (entrant à la `70e` pour Guillem Jaime), Jurguens Montenegro (entrant à la `79e` pour Adjessa). Banc sans entrer (liste footballcritic) : Ndreca, Beqja, Puja, Tandilashvili, Kacbufi.
- **Joueurs d'Egnatia annoncés au pré-match** (dernier onze connu, celui de Kauno) : Dajsinani, Guillem Jaime, Bitri, Ajetovikj, Yago, Aleksi, Medeiros, Gruda, Adjessa, Albanese titulaires, conformes ; Kryeziu (entrant à la `55e` pour Aleksi, alors qu'annoncé titulaire) ; Loukili, cité comme entrant offensif si Egnatia est mené (titulaire) ; Beqja, même rôle (banc sans entrer) ; Smajli, même rôle (entrant à la `70e` pour Guillem Jaime) ; Bakayoko (absent des deux listes, blessé selon la fiche).
- **Lecture d'entraîneur** (`Piste 35`, section `0`) : la fiche voyait Carvalho reconduire ses titulaires et changer vers la `56e`-`62e` ; il a changé `4` titulaires par rapport au dernier onze connu et fait ses deux premiers changements **dès la mi-temps**, à `2 - 2`, dont un défenseur (Bajrami pour Arrey-Mbi, l'homme mis en cause sur le `2 - 1`) et un ailier (Gabriel Silva pour Gabri Martínez, averti). Le lien entre ce double changement et le `2 - 2` est déduit de l'ordre des faits ; *A Bola* rapporte seulement que Carvalho a parlé à son équipe à la pause pour corriger son attitude. Dede change pour la première fois à la `55e`, dans la fourchette annoncée (`54e`-`70e`). Le plan prêté à Egnatia (bloc médian ou bas, contres) ne se retrouve pas : `49 %` de possession sur le match entier, et *A Bola* décrit un Egnatia entreprenant et pressant en début de match.

## 3. Pourquoi ça a tenu, pourquoi ça a manqué

### 3.1 Comment le match s'est réellement joué

1. **Braga ouvre tôt et domine la première demi-heure** : but à la `9e` sur un rebond, puis cinq arrêts de Dajsinani entre la `8e` et la `29e` (dont deux têtes de Barcia sur centres de Víctor Gómez et de Horta, `21e` et `29e`) ; `2 - 0` à la `32e`.
2. **Egnatia égalise en six minutes sur deux erreurs défensives de Braga** : à la `35e`, une mauvaise intervention d'Arrey-Mbi sur un centre de la gauche ; à la `41e`, un enchaînement en trois passes (Yago, Guillem Jaime, Gruda) dans une brèche du côté gauche portugais. `2 - 2` à la pause.
3. **Carvalho change deux joueurs à la pause, Braga reprend l'avance** : Gabriel Silva, entré à la `45e`, marque à la `54e` sur un centre de Víctor Gómez ; Horta ajoute le `4 - 2` à la `68e` sur une passe de Víctor Gómez. Après la pause, le commentaire Sky lu note cinq tirs d'Egnatia (`53e` deux fois, `58e`, `70e`, `88e`), dont un seul cadré (`88e`), et deux corners albanais dans le temps additionnel.

### 3.2 Ce qui a tenu

- **Le but de Braga** (`Lignes 1, 6`, `Pistes 11, 12, 21b`) : la fiche le fondait sur un Braga qui crée beaucoup chez lui avec plusieurs finisseurs disponibles, face à une défense d'Egnatia qui n'avait gardé aucune cage inviolée en `5` matchs et qui perdait Bakayoko. *Création*, sur le match entier : `23` tirs, `9` cadrés et `7` corners pour Braga ; deux têtes cadrées de Barcia dans l'axe dès la première demi-heure. *Conversion*, à part : `4` buts par `4` joueurs différents (Pau Víctor, Travassos, Gabriel Silva, Horta), dont un entrant, comme la fiche l'écrivait (« la conversion ne dépend pas d'un seul finisseur »). Le premier but arrive à la `9e` : la prédiction ne dépend d'aucun fait tardif.
- **Le refus du `0 - 0` à la pause** (`Piste 29`, porte `ET`) : la fiche refusait la pause vierge parce que Braga marquait avant la pause chez lui à chaque réception, avec son attaque titulaire. Braga marque à la `9e`, Pau Víctor et Horta titulaires.
- **Les finisseurs désignés d'Egnatia** (`Piste 21b`) : la fiche écrivait que la conversion albanaise reposait sur Gruda et Adjessa ; ce sont les deux buteurs.
- **Les lanceurs latéraux d'Egnatia** (`Piste 30`) : la fiche nommait Guillem Jaime et Yago comme ceux qui lancent par les côtés ; le `2 - 2` part d'un long ballon de Yago vers Guillem Jaime, passeur de Gruda (*A Bola*, Sky).
- **La pression portugaise par la droite** (`Piste 32`) : le `3 - 2` et le `4 - 2` viennent de Víctor Gómez, latéral droit, et la tête de Barcia à la `21e` aussi. Le porteur n'est pas celui annoncé (la fiche citait Travassos à droite ; il a joué à gauche selon footballcritic).

### 3.3 Pourquoi `2 - 2` à la pause et `4 - 2` au lieu de `1 - 0` et `2 - 0`

- **Le plafond d'Egnatia reposait sur une série construite contre des attaques faibles** (`Verrou 1`, sens B) : la fiche plaçait Egnatia à `0` but central et `1` au plafond, avec cette raison : « jamais deux buts dehors, jamais un but encaissé par Braga chez lui ». La section `3.B` de la même fiche rangeait pourtant la cage inviolée de Braga parmi les dynamiques qui s'arrêtent (« obtenue contre des attaques faibles (KuPS, Gent à `0,45`) ; elle tient comme tendance, pas comme mur ») : le plafond a donc repris comme garantie une série que la fiche avait elle-même déclassée.
- **La défense centrale portugaise était plus remaniée que prévu** (`Piste 1`, `Ligne 6`) : la fiche attendait la charnière de Brann, Barišić-Barcia, « déjà associée », et n'annonçait « sans effet de score propre » qu'une légère fragilité aérienne. Barišić est absent des deux listes ; Arrey-Mbi, absent de la fiche, est titulaire à côté de Barcia, et Travassos change de côté. Le `2 - 1` naît d'une mauvaise intervention d'Arrey-Mbi, le `2 - 2` d'une brèche côté gauche. Ce qui aurait permis de le voir : la fiche notait que la défense « n'a affronté qu'une attaque qui ne lui a cadré qu'un tir (Brann) », donc que sa solidité n'était pas éprouvée ; une charnière dont l'un des deux joueurs n'est pas connu doit élargir le plafond adverse, pas le laisser à `1`.
- **La voie du but albanais était juste, l'acteur non** (`Piste 31`) : la fiche voyait « un centre ou un corner sur Fontes » comme la voie la plus crédible. Le `2 - 1` vient bien d'un centre de la gauche, mais la presse met en cause Arrey-Mbi, pas le gardien ; la part de Fontes n'est décrite par aucune source (non tranchée).
- **Egnatia n'a pas joué en bloc bas et a renversé un `0 - 2`** (section `C`, `Pistes 19/36`, `Ligne 2`) : la fiche annonçait « mené, Egnatia ne renverse pas » (Craiova, Midtjylland) et un bloc médian ou bas. Mené `0 - 2` à la `32e`, Egnatia revient à `2 - 2` en neuf minutes, avec `49 %` du ballon sur le match entier. Les deux références de la fiche étaient un match où Egnatia avait concédé `2,76` buts attendus (Craiova) et un nul à domicile : aucune ne montrait une défense adverse qui se trompe ; le retour albanais vient des erreurs portugaises, pas d'un changement de plan d'Egnatia qui serait mesurable au dossier.
- **Braga a marqué `4` buts** (`Ligne 4`, `Verrou 1` côté Braga) : la fiche avait neutralisé les deux `4 - 0` à domicile comme obtenus contre les deux plus faibles adversaires et fixé le plafond portugais à `3`, en écrivant « `4` buts n'est pas retenu ». Braga marque `4` contre le `17e`. La seconde mi-temps portugaise (`2 - 0`) suit le mécanisme que la fiche décrivait pour le banc (Gabriel Silva, entrant, buteur) ; c'est le `2 - 2` qui a obligé Braga à continuer d'attaquer, si bien que l'ampleur vient de l'état du score créé par la défense, pas d'un excès de création (déduit).
- **Le second but portugais est venu plus tôt et pas par le chemin écrit** (`Piste 36`) : la fiche voyait le banc frais (`Milošević`, `Dorgeles`) profiter des espaces d'un Egnatia mené et ouvert après l'heure. Les buts de la seconde mi-temps arrivent à la `54e` (Egnatia n'est alors pas mené, `2 - 2`) et à la `68e`, avant les trois changements offensifs albanais de la `70e` ; après eux, Braga tire encore (Flinto Costa, Dorgeles) sans marquer.
- **Le match n'a pas été haché** (`Piste 8`) : la fiche jugeait « plus de `4` cartons jaunes plausible » sous un arbitre à `32,2` fautes par match. Réel : `20` fautes (`10 - 10`) et `4` jaunes, dont `3` portugais ; Kryeziu et Bitri, désignés comme premiers exposés (`Piste 21a`), ne sont pas avertis. L'arbitre n'est confirmé par aucune source lue ; l'effet de la pluie annoncée est non mesurable au dossier (météo réelle absente).

### 3.4 Hasard ou lisible avant le match ?

- **Lisible** : le but de Braga, sa domination aux tirs, la conversion répartie entre plusieurs joueurs, Gruda et Adjessa comme buteurs albanais, les lanceurs latéraux d'Egnatia, la droite portugaise.
- **Lisible en partie** : la fragilité de la défense portugaise (signalée par la `Piste 1` et la section `3.B`, mais sans poids sur le plafond adverse).
- **Hasard au sens de `05`** : les deux erreurs individuelles du `2 - 1` et du `2 - 2`, telles que la presse les décrit ; un pré-match ne prévoit pas une intervention ratée précise.
- **Non tranché** : l'origine du tir de Milošević avant le `1 - 0`, celle du `4 - 2` (coup de pied arrêté ou suite d'action), le rôle de Fontes, l'effet de la pluie.

## 4. Ce que la note aurait dû dire

- **Note B `8,0 / 10` sur « Braga marque au moins un but »** : résultat compatible avec la note (un seul match ne calibre pas une note, `05` §1.5). L'événement arrive à la `9e`, par le mécanisme écrit (création forte, conversion répartie). L'apport affiché (`−0,3`, « cas courant : notre lecture n'ajoute rien ») n'est pas contredit : la pluie et la fatigue, comptées en retrait, ne sont pas mesurables au dossier.
- **Note A `6,0 / 10`** : trop haute au regard du réel. Les deux plafonds (`3` pour Braga, `1` pour Egnatia) sont dépassés et le score à la pause est faux ; seule la direction (victoire de Braga) tient. La fiche signalait deux inconnues lourdes (rotation, pluie) ; la troisième, la charnière portugaise inédite, n'était pas comptée.

## 5. Pistes : verdicts

| Piste ou ligne | Annonce au pré-match | Ce qui s'est passé | Verdict |
| :--- | :--- | :--- | :---: |
| `Verrou 1`, Braga | plancher `1`, central `2`, plafond `3` ; `4` non retenu | `4` buts | Faux (plafond dépassé) |
| `Verrou 1`, Egnatia | plancher `0`, central `0`, plafond `1` (sens B : centre ou corner) | `2` buts, dont un sur centre | Faux (plafond dépassé) ; sens B juste sur la voie du `2 - 1` |
| `Verrou 2` | `1 - 0` à la pause, `2 - 0` à la fin | `2 - 2` à la pause, `4 - 2` à la fin | Faux |
| `Ligne 1` | Braga invaincu et sans but encaissé chez lui ; Egnatia sans cage inviolée | Braga gagne mais encaisse `2` ; Egnatia encaisse `4` | Juste sur l'issue et sur Egnatia ; faux sur la cage portugaise |
| `Ligne 2` | Egnatia en progrès, mais contre du faible et en supériorité numérique | Egnatia marque `2` à onze contre onze chez le `19e`, sur deux erreurs portugaises | Trompeur (la réserve sur l'attaque albanaise n'a pas tenu) |
| `Ligne 3` | cloison de compétition vérifiée | — | Rien à juger : sans effet prévu au pré-match |
| `Ligne 4` | `4 - 0` neutralisés ; match de référence Gent `2 - 0` | `4 - 2` | Trompeur (l'ampleur écartée s'est produite, par l'état du score) |
| `Ligne 5` | gardiens neutres ; bilan offensif d'Egnatia jugé gonflé | Dajsinani `5` arrêts et Fontes `2` (déduits) ; Egnatia marque `2` buts de jeu courant sans rouge ni but contre son camp | Trompeur sur Egnatia ; gardiens : rien de saillant au dossier |
| `Ligne 6` | attaque portugaise complète ; défense centrale amputée mais peu exposée | `4` buteurs portugais ; Barišić absent des deux listes, Arrey-Mbi titulaire et mis en cause sur le `2 - 1` | Juste sur l'attaque ; poids de la défense sous-estimé |
| `Ligne 7` | corners observés, non engagés | corners `7 - 4` (Braga - Egnatia) | Rien à juger : sans effet prévu au pré-match |
| `Piste 1` | légère fragilité aérienne portugaise, sans effet de score propre ; charnière Barišić-Barcia | charnière Barcia-Arrey-Mbi ; `2` buts encaissés sur erreurs défensives | Faux (effet de score réel, charnière annoncée fausse) |
| `Piste 2` | aucun historique au pack | — | Rien à juger : non activée au pré-match |
| `Piste 5` | baisse de tranchant après l'heure ou risque défensif en fin de match | buts portugais aux `54e` et `68e`, `0` but encaissé après la pause ; buts concédés aux `35e` et `41e` | Faux sur le moment annoncé ; lien avec la fatigue non mesurable au dossier |
| `Piste 6` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 7` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 8`, arbitre | match haché, plus de `4` jaunes plausible (observation) | `20` fautes, `4` jaunes ; arbitre non nommé par les sources lues | Faux (observation non engagée) |
| `Piste 8`, météo | pluie forte, ballons qui fusent, glissades | météo réelle absente des sources lues | Rien à juger : non mesurable au dossier (météo réelle absente) |
| `Pistes 11 et 12` | Braga a des occasions nettes et des buteurs multiples ; Egnatia peu de volume | `23 - 10` tirs, `9 - 4` cadrés, `4` buteurs portugais ; Egnatia convertit `2` de ses `4` tirs cadrés | Juste côté Braga ; partiel côté Egnatia (peu de volume, mais conversion haute) |
| `Piste 13`, Braga marque avant la pause | `5 / 5` à domicile, attaque titulaire | but à la `9e` | Juste |
| `Piste 13`, Braga mène à la pause puis gagne la `2e` MT | moteur : conservation et banc | condition jamais réalisée (`2 - 2` à la pause) | Rien à juger : condition jamais réalisée (Braga pas devant à la pause) |
| `Piste 13`, Egnatia mené à la pause | `0 - 0` en `2e` MT sans revenir (Craiova) | condition jamais réalisée (`2 - 2` à la pause) | Rien à juger : condition jamais réalisée (Egnatia pas mené à la pause) |
| `Piste 14` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Pistes 16 et 33` | si Egnatia joue à cinq derrière, Braga centre davantage et ouvre plus lentement | Egnatia à quatre derrière selon les deux sources (`4-3-3` ou `4-4-2`) | Rien à juger : condition jamais réalisée (pas de défense à cinq) |
| `Piste 17` | non activée | — | Rien à juger : non activée au pré-match |
| `Piste 18` | dribbles subis absents du pack | — | Rien à juger : non mesurable au dossier (dribbles subis absents) |
| `Piste 19` volet « Egnatia mené » | ne renverse pas (Craiova, Midtjylland) | mené `0 - 2` à la `32e`, revient à `2 - 2` à la `41e` ; mené `2 - 3` dès la `54e`, ne revient plus | Trompeur (faux sur le premier retard, juste sur le second) |
| `Piste 19` volet « Braga mené » | peu armé s'il est mené | condition jamais réalisée (Braga jamais derrière, `0 %` du temps en tête pour Egnatia) | Rien à juger : condition jamais réalisée (Braga jamais mené) |
| `Piste 36`, Braga menant | garde le ballon, fait entrer des attaquants frais | `51 %` du ballon sur le match entier ; Flinto Costa et Dorgeles entrent à `3 - 2` et `4 - 2`, sans but | Partiel (entrées offensives oui ; possession non dominante, part de chaque période non isolable au dossier) |
| `Piste 36`, Egnatia mené passe plus offensif et ouvre des espaces au banc portugais | Loukili, Beqja, Smajli entrent | Loukili titulaire ; Smajli, Diabaté et Əliyev entrent à la `70e` à `4 - 2` ; aucun but après | Faux (les buts portugais précèdent ces entrées) |
| `Piste 20` | Lagerbielke en zone rouge, absent | Lagerbielke absent des deux listes ; Moutinho sorti à la `61e` | Juste |
| `Piste 21a` | Kryeziu et Bitri premiers exposés à un avertissement | Kryeziu entrant à la `55e`, non averti ; Bitri non averti ; seul jaune albanais : Medeiros (`64e`) | Faux |
| `Piste 21b` | conversion portugaise répartie ; Egnatia porté par Gruda et Adjessa | `4` buteurs portugais ; Gruda et Adjessa seuls buteurs albanais | Juste |
| `Piste 22` | premier but portugais par l'axe ou de la tête plus probable qu'en transition | `1 - 0` sur rebond dans les six mètres ; origine de l'action non décrite ; deux têtes de Barcia cadrées (`21e`, `29e`) | Rien à juger : non mesurable au dossier (origine de l'action du `1 - 0` absente) |
| `Piste 23` | sans effet prévu | — | Rien à juger : sans effet prévu au pré-match |
| `Piste 24` | pas de `0 - 0` final | `4 - 2` | Juste |
| `Piste 25` | Carvalho reconduit et change vers la `56e`-`68e` ; Dede change vers la `62e` | Carvalho : `4` titulaires changés, double changement à la `45e` ; Dede : premier changement à la `55e` | Faux pour Carvalho, juste pour Dede |
| `Piste 29` | porte `ET` non remplie ; Braga devant à la pause | Braga marque à la `9e` mais `2 - 2` à la pause | Juste sur le refus du `0 - 0` ; faux sur l'avance à la pause |
| `Piste 30` | Moutinho base portugaise ; Jaime et Yago lancent Egnatia | Moutinho titulaire sorti à la `61e` ; `2 - 2` lancé par Yago vers Guillem Jaime | Juste côté Egnatia ; rôle de Moutinho non mesurable au dossier |
| `Piste 31` | voie la plus crédible d'un but albanais : centre ou corner sur Fontes | `2 - 1` sur centre de la gauche, mauvaise intervention d'Arrey-Mbi | Juste sur la voie ; part de Fontes non tranchée |
| `Piste 32` | pression portugaise par la droite | `3 - 2` et `4 - 2` sur passes de Víctor Gómez, latéral droit | Juste (porteur différent de celui annoncé) |
| `Piste 34` | boussole corners, repère d'observation | corners `7 - 4` | Rien à juger : sans effet prévu au pré-match |
| `Piste 35` | onzes probables ; Egnatia en bloc bas ou médian | `4` titulaires portugais changés ; Kryeziu remplaçant ; Egnatia à `49 %` du ballon | Faux |
| Section `C`, partage par phase de jeu | Egnatia n'a jamais marqué sur coup de pied arrêté | `2` buts albanais en jeu courant | Juste (aucun but albanais sur coup de pied arrêté) |

## 6. Leçon pour l'index des erreurs (`07`) et pour la méthode

- **Proposition (`Verrou 1`, sens B)** : une série de cages inviolées que la fiche a elle-même classée parmi les dynamiques qui s'arrêtent (obtenue contre des attaques faibles) ne peut pas servir de raison au plafond adverse. Quand la défense du jour est remaniée (charnière dont un joueur n'a pas joué le match de référence), le plafond adverse monte d'un but par défaut.
- **Proposition (`Piste 1`)** : « défense recomposée » s'écrit avec les noms probables des deux centraux ; si l'un d'eux est inconnu au pré-match, la piste ne peut pas être déclarée « sans effet de score ».
- **Proposition (`Piste 19/36`)** : le volet « mené, ne renverse pas » n'est valable que si les matchs de référence comportent une défense adverse du même profil ; contre une défense remaniée, il reste une hypothèse sans poids.
- **Confirmation (Cause n°3, création contre conversion)** : ici, création et conversion de Braga vont dans le même sens (`23` tirs, `4` buts, `4` buteurs) ; ce qui a fait sauter le score est la conversion d'Egnatia (`2` buts sur `4` tirs cadrés), née d'erreurs adverses et non de sa propre création.

## 7. À reporter dans `acteurs/`

- **equipes/braga.md** : `17/12/2026`, Braga `4 - 2` Egnatia (pause `2 - 2`) ; premiers buts encaissés à domicile dans la compétition (`35e`, `41e`), sur deux erreurs défensives selon la presse ; tirs `23 - 10`, cadrés `9 - 4`, possession `51 % - 49 %`, corners `7 - 4` (Braga - Egnatia) ; `4-2-3-1` avec Víctor Gómez à droite et Travassos à gauche ; termine `14e` de la phase de ligue (barrage en février, tête de série selon RTP).
- **equipes/egnatia.md** (à créer) : `17/12/2026`, à Braga, `4-3-3` (statz.ai) ou `4-4-2` (footballcritic), `49 %` du ballon ; revient de `0 - 2` à `2 - 2` avant la pause, puis `0` but après ; `10` tirs, `4` cadrés ; termine `21e` de la phase de ligue (*A Bola*).
- **joueurs/victor_gomez.md** (Braga, latéral droit, à créer) : `17/12/2026`, titulaire, passeur décisif à la `54e` (centre) et à la `68e` ; centre pour la tête de Barcia à la `21e`.
- **joueurs/bright_arrey_mbi.md** (Braga, défenseur central, à créer) : `17/12/2026`, titulaire, mauvaise intervention sur le `2 - 1` selon *A Bola* et RTP, remplacé à la `45e`.
- **joueurs/diogo_travassos.md** (Braga) : `17/12/2026`, aligné latéral **gauche** (footballcritic), buteur à la `32e`, averti à la `42e`.
- **joueurs/gabriel_silva.md** (Braga, à créer) : `17/12/2026`, entrant à la `45e` pour Gabri Martínez, buteur à la `54e` au second poteau.
- **joueurs/ricardo_horta.md** (Braga, à créer) : `17/12/2026`, titulaire sorti à la `72e`, buteur à la `68e` et passeur à la `32e` ; `500e` match pour Braga selon RTP ; la fiche le notait en déficit de finition.
- **joueurs/pau_victor.md** (Braga, à créer) : `17/12/2026`, buteur à la `9e` sur rebond, titulaire.
- **joueurs/ildi_gruda.md** et **joueurs/daniel_adjessa.md** (Egnatia, à créer) : `17/12/2026`, buteurs à la `41e` et à la `35e` ; Adjessa sorti à la `79e`.
- **joueurs/bernardo_fontes.md** : `17/12/2026`, `2` arrêts déduits (`43e`, `88e`), `2` buts encaissés ; part sur le centre du `2 - 1` non décrite.
- **joueurs/mario_dajsinani.md** (Egnatia, à créer) : `17/12/2026`, `5` arrêts déduits, tous avant la `30e`, `4` buts encaissés.
- **entraineurs/franclim_carvalho.md** (à créer) : `17/12/2026`, `4` titulaires changés par rapport au dernier match européen ; double changement à la pause à `2 - 2` (Bajrami, Gabriel Silva), l'entrant marque `9` minutes plus tard.
- **entraineurs/nevil_dede.md** (à créer) : `17/12/2026`, premier changement à la `55e`, triple changement à la `70e` à `4 - 2` ; Loukili titulaire, Kryeziu remplaçant.
- **arbitres/** : arbitre non nommé par les sources lues ; `4` jaunes, `0` rouge, `0` penalty, `20` fautes (statz.ai).

[Claude — Claude Duet]
