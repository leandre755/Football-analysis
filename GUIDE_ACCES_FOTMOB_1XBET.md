# Guide d'accès aux données FotMob et aux cotes 1xBet

Ce guide explique pourquoi les appels directs à `/api/data/...` sur FotMob échouent en **`401 Non autorisé`**, et montre la méthode fiable qui fonctionne dans ce dépôt pour récupérer les données sportives (**FotMob**) et les cotes (**1xBet**, exclusivement en Branche B).

---

## 1. FotMob : pourquoi `401` et comment récupérer les données (`HTTP 200`)

### Ce qui ne fonctionne pas
Les points d'entrée API directs (`https://www.fotmob.com/api/data/matchDetails?matchId=...`, `/api/data/teams`, `/api/data/leagues`, `/api/data/matches`) renvoient **`401 Non autorisé`** depuis le `03/12/2026`. Il ne faut plus les appeler ni chercher à contourner cette protection.

### Ce qui fonctionne : les pages publiques SSR (`__NEXT_DATA__`)
Les pages HTML publiques de FotMob renvoient **`HTTP 200`** et embarquent l'intégralité du JSON du match, de la ligue ou de l'équipe dans la balise `<script id="__NEXT_DATA__">...</script>`.

- **Page match (URL canonique obligatoire)** :
  - Utiliser **`https://www.fotmob.com/match/<matchId>`** (exemple vérifié : `https://www.fotmob.com/match/5955140` → `TS Galaxy vs Richards Bay`).
  - **Piège critique à éviter** : ne jamais utiliser les URLs de type `/matches/<slug>#<matchId>` — le fragment `#<matchId>` n'est pas envoyé au serveur HTTP et peut rediriger vers le match retour ou un autre match. Toujours contrôler ensuite que `props["pageProps"]["general"]["matchId"] == <matchId>`.
- **Page ligue** : `https://www.fotmob.com/leagues/<leagueId>/overview`
- **Page équipe** : `https://www.fotmob.com/teams/<teamId>/overview`

### Exemple Python (avec `fetch_url` du dépôt)

```python
import json
import re
from football_analysis.collectors.core.http_client import fetch_url

match_id = 5955140
res = fetch_url(f"https://www.fotmob.com/match/{match_id}", timeout=15)
assert res.status_code == 200

m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', res.text, re.S)
page_props = json.loads(m.group(1))["props"]["pageProps"]

assert int(page_props["general"]["matchId"]) == match_id
# Contenu disponible : page_props["general"], page_props["header"], page_props["content"]
# (lineup, stats, shotmap, matchFacts, etc.)
```

### Exemple PowerShell (équivalent à la commande qui bloquait)

```powershell
$r = Invoke-WebRequest -Uri "https://www.fotmob.com/match/5955140" -Headers @{ "User-Agent" = "Mozilla/5.0" } -TimeoutSec 20 -UseBasicParsing
if ($r.Content -match '<script id="__NEXT_DATA__"[^>]*>(.*?)</script>') {
    $data = $Matches[1] | ConvertFrom-Json
    $pp = $data.props.pageProps
    "$($pp.general.homeTeam.name) vs $($pp.general.awayTeam.name) | matchId=$($pp.general.matchId)"
}
```

---

## 2. 1xBet : comment récupérer les cotes (Branche B uniquement)

> **Rappel Double-Aveugle (`AGENTS.md` & `methode/06_guide_coupons_marche.md`)** : ne jamais lire ni enregistrer de cotes dans les dossiers d'analyse pure (`evaluations/..._prematch/`). Les cotes vont uniquement dans un dossier marché séparé (`evaluations/..._marche/`).

### Option A — Via le collecteur du dépôt

```powershell
.venv\Scripts\python.exe -m football_analysis.collectors.cli odds-1xbet --match "Team A vs Team B" --date 2026-12-07 --out evaluations/..._marche/cotes.xlsx
```

### Option B — Via les endpoints publics `service-api` (`LineFeed` pré-match / `LiveFeed` en direct)

1. **Pré-match (`LineFeed`)** :
   - Recherche par nom d'équipe : `https://1xbet.com/service-api/LineFeed/Web_SearchZip?text=<equipe>&limit=25&lng=fr`
   - Liste des matchs : `https://1xbet.com/service-api/LineFeed/Get1x2_VZip?sports=1&count=250&lng=fr&mode=4`
   - Détail complet d'un match (`gid = match["I"]`) :
     `https://1xbet.com/service-api/LineFeed/GetGameZip?id=<gid>&lng=fr&isSubGames=true&GroupEvents=true&countevents=400&grMode=4`
2. **En direct (`LiveFeed`)** : remplacer `LineFeed` par `LiveFeed` dans les mêmes URLs.
3. **Sous-marchés (Corners, Mi-temps, Cartons)** : lire le tableau `SG` renvoyé dans `Value` par `GetGameZip`, repérer le sous-jeu voulu (`sg["I"]`, `sg["TG"]`, `sg["PN"]`), puis appeler :
   `https://1xbet.com/service-api/LineFeed/GetGameZip?id=<sg_id>&lng=fr&isSubGames=false&GroupEvents=true&countevents=250&grMode=4`
4. **Parsing normalisé** : utiliser `parse_game_options(detail)` dans `src/football_analysis/collectors/market/odds_1xbet_parser.py` (attention : certains groupes `Group_15` / `Group_62` dans les sous-jeux correspondent aux totaux par équipe `T_11`/`T_12` et `T_13`/`T_14`).

### Exemple Python minimal (`1xBet`)

```python
from urllib.parse import quote_plus
from football_analysis.collectors.core.http_client import fetch_url
from football_analysis.collectors.market.odds_1xbet_parser import parse_game_options, select_best_game

res = fetch_url(f"https://1xbet.com/service-api/LineFeed/Web_SearchZip?text={quote_plus('Milan')}&limit=25&lng=fr")
game = select_best_game(res.as_json(), "AC Milan vs Parma", "2026-12-06")
if game:
    detail = fetch_url(
        f"https://1xbet.com/service-api/LineFeed/GetGameZip?id={game['I']}&lng=fr&isSubGames=true&GroupEvents=true&countevents=400&grMode=4"
    ).as_json()["Value"]
    options = parse_game_options(detail)
```

*(Si `1xBet` est indisponible en direct, appliquer la chaîne de repli prévue dans `methode/06_guide_coupons_marche.md` sans contourner de protection anti-bot.)*
