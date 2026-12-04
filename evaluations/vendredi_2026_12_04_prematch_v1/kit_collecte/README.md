# Kit de collecte — matchs du vendredi 4 décembre 2026

Ce kit refait la collecte des données de pré-match pour les 31 rencontres de la liste (30 fournies, plus `Marumo Gallants – Chippa United`, ajoutée après contrôle du registre). Les étapes 1 à 4 lisent des **pages publiques FotMob** et une route de recherche publique. L'étape 5 ajoute le contexte : météo (API publique Open-Meteo), presse locale (résultats de recherche publics) et compositions FotMob. Aucun identifiant, aucun en-tête d'authentification, aucun contournement.

Le kit a été testé sur le lot complet le `03/12/2026`. Étapes 1 à 4 : `31/31` rencontres résolues, `734` pages d'historique en cache, `0` échec, `31/31` visuels produits. Étapes 5 et 6 : `31/31` fichiers météo, presse et FotMob produits, une synthèse pour `31` matchs. Quatre lieux sont géocodés faux et leur météo est écartée, et la presse contient encore des cotes (voir sections 4 et 6).

## 1. Contenu du zip

| Fichier | Rôle |
|---|---|
| `README.md` | Ce mode d'emploi et le contrat de données par match. |
| `matchs_vendredi.json` | La liste d'entrée (31 matchs, avec les alias de noms). |
| `scripts/fotmob_publique.py` | Accès en lecture seule aux pages publiques (utilise `scrapling`). |
| `scripts/01_resoudre_matchs.py` | Retrouve les identifiants FotMob et l'horaire UTC de chaque match. |
| `scripts/02_telecharger_historique.py` | Télécharge l'historique utile et calcule l'éligibilité. |
| `scripts/03_controler_ligues.py` | Contrôle facultatif : toutes les rencontres du jour dans les ligues du registre. |
| `scripts/04_visuels_match.py` | Produit la boussole et l'indice à partir du cache (code du dépôt). |
| `scripts/05_contexte_match.py` | Contexte pré-match : météo, presse locale, compositions FotMob (facultatif, à relancer avant le coup d'envoi). |
| `scripts/06_synthese_contexte.py` | Synthèse lisible du contexte (`SYNTHESE_CONTEXTE.md`), en lecture seule. |

## 2. Prérequis (une seule fois)

Il faut Python 3.12 et `scrapling`. Les étapes 1 à 3 n'ont pas besoin du dépôt.

```powershell
python -m pip install scrapling
```

L'étape 4 (visuels) a besoin du dépôt `Football-analysis` et de son environnement `.venv`. Elle ne fait aucun appel réseau direct : elle lit le cache produit par l'étape 2.

Les étapes 5 et 6 ont aussi besoin du dépôt et de son `.venv`, qui contient `openpyxl` et `scrapling`. L'étape 5 appelle les commandes `club-env` et `local-press` du dépôt. L'étape 6 lit les fichiers produits par l'étape 5 et appelle Open-Meteo une fois par match, pour convertir l'heure du coup d'envoi en heure locale du stade.

## 3. Pas à pas

Placez-vous dans le dossier du kit. Tous les chemins ci-dessous sont relatifs à ce dossier, et la sortie va dans `sortie\`.

```powershell
cd kit_collecte
```

**Étape 1 — identifiants et horaires** (environ 2 minutes pour 31 matchs) :

```powershell
python scripts\01_resoudre_matchs.py --entree matchs_vendredi.json --sortie sortie --date 2026-12-04
```

**Étape 2 — historique et éligibilité** (environ 17 minutes pour 734 pages, à relancer sans risque : les pages déjà présentes sont ignorées) :

```powershell
python scripts\02_telecharger_historique.py --sortie sortie
```

**Étape 3 — contrôle d'exhaustivité** (facultatif, environ 1 minute) :

```powershell
python scripts\03_controler_ligues.py --sortie sortie --date 2026-12-04
```

**Étape 4 — visuels** (environ 6 minutes pour 31 matchs) :

```powershell
python scripts\04_visuels_match.py --resolution sortie\resolution.json --sortie sortie --src C:\Users\OmniM\Code\Football-analysis\src --python C:\Users\OmniM\Code\Football-analysis\.venv\Scripts\python.exe
```

**Étape 5 — contexte pré-match : météo, presse, compositions** (environ 30 minutes pour 31 matchs, les trois étapes enchaînées ; presse et FotMob seuls ont pris environ 21 minutes le `03/12/2026`). À relancer juste avant le coup d'envoi, car les compositions FotMob changent jusqu'au dernier moment :

```powershell
python scripts\05_contexte_match.py --resolution sortie\resolution.json --sortie sortie --src C:\Users\OmniM\Code\Football-analysis\src --python C:\Users\OmniM\Code\Football-analysis\.venv\Scripts\python.exe
```

Pour ne relancer qu'une partie, ajoutez `--etapes meteo`, `--etapes presse` ou `--etapes fotmob` à la fin de la commande. Chaque étape écrit son propre manifeste, donc deux commandes séparées (par exemple `--etapes meteo` et `--etapes presse fotmob`) peuvent tourner en même temps. Pour relancer quelques matchs seulement, ajoutez `--numeros NN` (par exemple `--etapes meteo --numeros 31`) : seules ces entrées du manifeste sont remplacées.

**Étape 6 — synthèse du contexte** (environ 1 minute) :

```powershell
C:\Users\OmniM\Code\Football-analysis\.venv\Scripts\python.exe scripts\06_synthese_contexte.py --resolution sortie\resolution.json --sortie sortie
```

## 4. Ce qu'on attend pour chaque match

Chaque match est identifié par son numéro `NN` (ordre de `resolution.json`) et son identifiant FotMob. Les fichiers de contexte portent le même préfixe `NN_<domicile>_vs_<exterieur>` (minuscules, sans accents).

| Donnée | Emplacement | Contenu attendu |
|---|---|---|
| Identifiants et horaire | `sortie\resolution.json` | `statut_resolution` = `RESOLU`, `domicile.id`, `exterieur.id`, `match.id_match`, `match.utc` (UTC), `match.competition_fotmob`, `croisement_equipe_exterieur` = `true`. |
| Page équipe (domicile et extérieur) | `sortie\cache\team_<id>.json` | Détails de l'équipe et liste de toutes ses rencontres de la saison. |
| Pages de match de l'historique | `sortie\cache\match_<id>.json` | Une page par rencontre **terminée**, de la **même compétition**, **avant** le coup d'envoi, pour chacune des deux équipes. Clés attendues : `general`, `header`, `content`. |
| Comptes et verdict | `sortie\eligibilite.json` | Matchs au total et au bon endroit pour chaque équipe, et `verdict`. |
| Visuels | `sortie\planches\NN_<domicile>_vs_<exterieur>_06_boussole_scores.png` et `_07_indice_niveau.png` | Deux images par match. |
| Bilan des visuels | `sortie\visuels_bilan.json` | Pour chaque match, dans le champ `resultat` : `probs_1x2` (somme `100`), `index_val`, `g_home`, `g_away`, `power_home`, `form_diff`, `index_source`. Un `code_retour` à `0` par match. |
| Météo au coup d'envoi (Open-Meteo) | `sortie\contexte\meteo\NN_<prefixe>.xlsx`, feuille `Temperatures_Meteo` | Heures locales du stade : température, température ressentie, pluie, vent, humidité. Feuille `Club_Stade_Altitude` : lieu résolu, ville, coordonnées, altitude. Feuille `Deplacement_Adversaire` : trajet par la route. |
| Presse locale | `sortie\contexte\presse\NN_<prefixe>.xlsx`, feuilles `Presse_Locale_Club1` et `Presse_Locale_Club2` | Un article par ligne : titre, `published_at` (date de publication), lien, `article_fetch_status` (`FULL_TEXT` si le texte a été lu), `redacted_odds_count` (cotes que le dépôt a reconnues et masquées). |
| Compositions et météo FotMob | `sortie\contexte\fotmob\NN_<prefixe>.json` | `type_lineup_fotmob`, `composition_probable` (seulement si `predicted`), `derniere_composition_connue` (seulement si `lastStarting11`), `composition_confirmee` (autres types, sinon `null`), `meteo_fotmob`. |
| Manifestes de l'étape 5 | `sortie\contexte\manifeste_meteo.json`, `manifeste_presse.json`, `manifeste_fotmob.json` | Une entrée par match et par étape, avec `statut` = `OK` ou `ECHEC`. |
| Synthèse | `sortie\contexte\SYNTHESE_CONTEXTE.md` et `synthese_contexte.json` | Une ligne par match : météo au coup d'envoi, météo FotMob, presse (articles / récents / plein texte), composition. |

**Règles de lecture :**

- Seul l'historique **avant le coup d'envoi** compte (`utc` strictement inférieur à l'horaire du match).
- Aucune cote ni conseil de pari n'est collecté volontairement (Branche B, séparée). Mais le masquage du dépôt est incomplet : la presse peut garder des cotes (par exemple « cuota de 1.25 » ou « odd van 2.15 »). La synthèse compte ces « signaux de cote » par match. **Tant qu'ils ne sont pas nettoyés, le texte de presse ne doit pas entrer dans l'analyse (Branche A).**
- Une valeur absente reste `null`. Rien n'est estimé ni complété à la main.
- Un fichier manquant est un échec à relancer, pas une donnée à inventer.
- Pour une coupe (`statut` = `coupe_experimentale`), le verdict est `COUPE_PROTOCOLE_EXPERIMENTAL` : l'historique est très court (1 match), donc l'indice est peu fiable.
- Les `index_source` valent tous `Modèle calibré (55/32/13)` pour ce lot : aucune entrée directe n'a été trouvée sur la source de référence. C'est à noter dans chaque fiche.
- « Composition probable » = type `predicted` de FotMob, et rien d'autre. Le type `lastStarting11` est le dernier onze de départ connu de l'équipe : ce n'est **pas** une prédiction, il est rangé à part sous `derniere_composition_connue`. Sur le lot du `03/12/2026` : `4` compositions probables, `26` derniers onze connus, `1` match sans composition (FA Cup, Wimborne Town – Bradford).
- Une composition est un instantané. Relancez l'étape 5 puis l'étape 6 avant le match.
- La presse est une recherche publique : elle contient des articles anciens et des pages non journalistiques. La synthèse compte à part les articles publiés dans les `30` jours avant la collecte et avant le coup d'envoi (« récents ») ; elle ne supprime rien.
- La météo Open-Meteo est lue à l'heure locale du stade, convertie avec le décalage renvoyé par Open-Meteo. Si cette heure tombe un autre jour que la feuille météo, la valeur reste `null` et la météo FotMob sert de repère.
- Les lieux de `LIEUX_NON_VERIFIES` (dans `06_synthese_contexte.py`) gardent leur ville géocodée affichée, mais leur météo Open-Meteo est écartée (voir section 6).

## 5. Si la collecte automatique échoue : retour par agent web (dernier recours)

Cette voie n'est à utiliser que si les étapes 1 et 2 ne passent plus. Elle ne remplace pas le cache, et une réponse d'agent web reste un témoignage, pas une preuve.

**Ce qu'on demande à l'agent** (Claude ou Gemini avec navigation) : ouvrir les pages publiques des rencontres et renvoyer les valeurs demandées, sans en inventer.

**Format de retour**, à déposer dans un dossier `retour\` :

- `retour\01_identifiants.csv` : une ligne par match, colonnes
  `numero,competition,domicile,exterieur,id_domicile,id_exterieur,id_match,utc,url_source,heure_recuperation_utc`
- `retour\02_historique.csv` : une ligne par rencontre terminée et antérieure au coup d'envoi, pour chaque équipe, colonnes
  `numero,equipe_id,equipe_nom,id_match,utc,competition,domicile_id,exterieur_id,score_ft,score_mt1,xg_domicile,xg_exterieur,tirs_domicile,tirs_exterieur,tirs_cadres_domicile,tirs_cadres_exterieur,corners_domicile,corners_exterieur,cartons_jaunes_domicile,cartons_jaunes_exterieur,fautes_domicile,fautes_exterieur,grosses_occasions_domicile,grosses_occasions_exterieur,url_source,heure_recuperation_utc`

Règles à imposer à l'agent : une `url_source` et une `heure_recuperation_utc` sur chaque ligne ; une cellule vide quand l'information n'est pas sur la page ; aucune estimation.

**Limite à connaître :** un CSV permet de contrôler les comptes et les identifiants, mais il ne permet pas de produire les planches : le pipeline lit les pages JSON complètes (`cache\`). Un retour CSV reste donc une aide, pas une alternative complète.

À la réception, on recalcule les comptes à partir du CSV et on les compare au cache avant de les retenir.

## 6. Erreurs connues

- **`HTTP 401` sur `api/data/*`** : depuis le `03/12/2026`, les points d'entrée `api/data` de FotMob (matchs, équipes, ligues) renvoient `401`. Le kit ne les utilise pas : il lit les pages publiques `teams`, `matches` et `leagues`. Seule la recherche d'équipes de l'étape 1 passe par `api/data/search/suggest`, qui répondait `200` le `03/12/2026`. Si l'étape 1 renvoie `EQUIPE_DOMICILE_INTROUVABLE` pour tous les matchs, cette recherche est la première cause à vérifier. Ce n'est pas un blocage par adresse IP : les pages publiques répondent normalement depuis le poste.
- **Caractères hors cp1252 (par exemple `ł`) dans la sortie** : si la sortie est redirigée vers un fichier (`> journal.txt`), Python peut s'arrêter avec `UnicodeEncodeError`. Lancez sans redirection, ou ajoutez `-X utf8` juste après `python` (par exemple `python -X utf8 scripts\01_resoudre_matchs.py ...`).
- **`BLOCKED_ANTI_BOT` affiché à tort** : les grandes pages contiennent le mot `turnstile` dans leur code. Le kit contrôle la forme des données (`general`, `header`), pas ce mot.
- **Nom d'équipe différent** (par exemple `Chivas` pour `Guadalajara`, `PSG` pour `Paris Saint-Germain`) : le kit compare aussi l'identifiant de l'adversaire. Si un match reste `NON_TROUVE`, le champ `adversaires_du_jour_du_domicile` montre le nom utilisé par FotMob : ajoutez-le dans `exterieur_alias` (ou `domicile_alias`) de `matchs_vendredi.json`, puis relancez l'étape 1.
- **Coupes** : seul l'essai FA Cup est inscrit. Les autres coupes du `04/12` n'ont pas été contrôlées.
- **Lieu du stade faux ou instable (météo)** : le dépôt retrouve la ville du stade par Wikipédia puis Nominatim, sans contrôle du pays, et le résultat varie d'un passage à l'autre. Constats du `03/12/2026` : Pisa (Indonésie, premier passage) et Boulogne (Essarts-en-Bocage) ont été corrigés par une relance ; Clermont Foot est passé de Clermont-Ferrand à un lieu dans l'Ohio, puis est revenu à Clermont-Ferrand. Quatre lieux restent faux après deux passages : **Annecy FC** (Avignon), **Al Khaleej** (Abu Dhabi puis At Tubi), **Al Ahli** (Dubai) et **Al Nassr FC** (Karbala). Leur météo Open-Meteo est écartée dans la synthèse (liste `LIEUX_NON_VERIFIES`) ; leur météo FotMob reste lisible. Corriger ces lieux demande de fournir des coordonnées de stade vérifiées, ce que le kit ne fait pas encore.
- **Un `ECHEC` isolé à l'étape 5** : un géocodage (Nominatim) ou une requête peut échouer ponctuellement, surtout si plusieurs commandes tournent en même temps. Le cas `Marumo Gallants – Chippa United` du `03/12/2026` a échoué une fois avec « Club ou stade introuvable » et a réussi à la relance. Relancez seulement le ou les matchs concernés avec `--etapes <etape> --numeros NN`, puis relancez l'étape 6.
- **Presse** : la recherche publique renvoie aussi des pages qui ne sont pas des articles (encyclopédies, pages de club) et des articles anciens. Ils restent dans le fichier ; la colonne « récents » de la synthèse permet de les écarter. Les cotes restantes sont comptées dans l'en-tête de la synthèse (voir section 4).
- **Monterrey (météo)** : le coup d'envoi du `03/12` en heure locale tombe un autre jour que la feuille Open-Meteo du `04/12`. La météo Open-Meteo reste `null` ; la météo FotMob sert de repère.

## 7. Ce que ce kit ne couvre pas

Arbitres, joueurs à surveiller, cotes (Branche B, séparée). Pour les compositions, le kit ne garantit rien au-delà de ce que FotMob publie au moment de la collecte : aucune composition officielle n'est attendue avant le coup d'envoi. Ne sont pas contrôlées : Brasileirão Série B, Allsvenskan, Pro League belge `First Division B`, et les coupes autres que la FA Cup.

`[Haiku 5.5 — Claude Code]`
