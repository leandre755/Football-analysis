"""Couche client I/O isolée (FotMob SSR, Opta PerformFeeds F24, Sofascore, StatsBomb, Scrapling)."""

import json
import os
import pathlib
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from datetime import UTC, datetime
from typing import Any

from models import COMPETITION_REGISTRY

GOOGLE_SANDBOX_UA = (
    "Mozilla/5.0 (compatible; Google-Agent; "
    "+https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"
)
LOCAL_BROWSER_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
STATSBOMB_BASE = "https://raw.githubusercontent.com/statsbomb/open-data/master/data"
SOFASCORE_BASE = "https://www.sofascore.com/api/v1"
FOTMOB_BASE = "https://www.fotmob.com"
OPTA_SDAPI_BASE = "https://api.performfeeds.com/soccerdata/matchevent/1hugdxmjczoe21vm8x6kz0zx82"
DEFAULT_TIMEOUT_SEC = 15
MAX_RETRY_ATTEMPTS = 2


def _is_google_sandbox() -> bool:
    """Détecte si le script tourne dans la VM sandbox Google ou sur un PC local."""
    return pathlib.Path("/working_dir").exists() or bool(os.environ.get("GOOGLE_AGENT_SANDBOX"))


def build_default_headers(url: str) -> dict[str, str]:
    """Construit les en-têtes HTTP adaptés à l'environnement (PC local vs VM sandbox)."""
    if _is_google_sandbox():
        hdrs = {"User-Agent": GOOGLE_SANDBOX_UA, "Accept": "application/json, text/html, */*"}
    else:
        hdrs = {
            "User-Agent": os.environ.get("FOOTBALL_SCRAPER_UA", LOCAL_BROWSER_UA),
            "Accept": "application/json, text/html, */*",
            "Accept-Language": "fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7",
        }
    if "performfeeds.com" in url:
        hdrs.update({"Referer": "https://pub.fotmob.com/", "Origin": "https://pub.fotmob.com"})
    elif "sofascore.com" in url and not _is_google_sandbox():
        hdrs.update(
            {"Referer": "https://www.sofascore.com/", "Origin": "https://www.sofascore.com"}
        )
    return hdrs


class NetworkIOError(RuntimeError):
    """Erreur levée lors d'un échec réseau après le nombre borné de tentatives."""


class FootballIOClient:
    """Client I/O multiplateforme (FotMob SSR + Opta PerformFeeds F24 + Sofascore + StatsBomb)."""

    def __init__(
        self, cache_dir: pathlib.Path | None = None, timeout: int = DEFAULT_TIMEOUT_SEC
    ) -> None:
        self.timeout = timeout
        self.cache_dir = cache_dir or (pathlib.Path(tempfile.gettempdir()) / "football_stats_cache")
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def fetch_raw_text(self, url: str, extra_headers: dict[str, str] | None = None) -> str:
        """Exécute une requête HTTP GET avec timeout et fallback Scrapling si 403 local."""
        headers = build_default_headers(url)
        if extra_headers:
            headers.update(extra_headers)
        last_err: Exception | None = None
        for _ in range(MAX_RETRY_ATTEMPTS):
            req = urllib.request.Request(url, headers=headers)
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    return resp.read().decode("utf-8", errors="replace")
            except urllib.error.HTTPError as err:
                last_err = err
                if err.code == 403 and not _is_google_sandbox():
                    return self.fetch_html_with_scrapling(url, mode="stealthy")
            except (urllib.error.URLError, TimeoutError) as err:
                last_err = err
        raise NetworkIOError(f"Échec de requête sur {url} : {last_err}")

    def fetch_json(self, url: str, extra_headers: dict[str, str] | None = None) -> Any:
        """Récupère et met en cache un payload JSON valide (rejette tout JSON d'erreur 403)."""
        safe_key = url.replace("https://", "").translate(str.maketrans("/?:&=%#", "_______"))
        cache_file = self.cache_dir / f"{safe_key[:140]}.json"
        if cache_file.exists() and cache_file.stat().st_size > 0:
            cached = json.loads(cache_file.read_text(encoding="utf-8"))
            if not (isinstance(cached, dict) and "error" in cached and len(cached) == 1):
                return cached
        raw = self.fetch_raw_text(url, extra_headers).strip()
        if raw.startswith("<"):
            b1, b2 = raw.find("{"), raw.rfind("}")
            if b1 != -1 and b2 > b1:
                raw = raw[b1 : b2 + 1]
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as err:
            raise NetworkIOError(f"Réponse JSON invalide sur {url} : {err}") from err
        if isinstance(data, dict) and isinstance(data.get("error"), dict):
            raise NetworkIOError(f"API {url} a renvoyé une erreur HTTP {data['error'].get('code')}")
        cache_file.write_text(json.dumps(data), encoding="utf-8")
        return data

    def fetch_fotmob_next_data(self, path_or_url: str) -> dict[str, Any]:
        """Extrait le JSON __NEXT_DATA__ d'une page publique FotMob (zéro blocage 403)."""
        url = path_or_url if path_or_url.startswith("http") else f"{FOTMOB_BASE}{path_or_url}"
        safe_key = "nextdata_" + url.replace("https://", "").translate(
            str.maketrans("/?:&=%#", "_______")
        )
        cache_file = self.cache_dir / f"{safe_key[:140]}.json"
        if cache_file.exists() and cache_file.stat().st_size > 0:
            return json.loads(cache_file.read_text(encoding="utf-8"))
        html = self.fetch_raw_text(url)
        marker = html.find('id="__NEXT_DATA__"')
        if marker == -1:
            raise NetworkIOError(f"Balise __NEXT_DATA__ introuvable sur {url}")
        start_b = html.find("{", marker)
        end_s = html.find("</script>", start_b)
        page_props = json.loads(html[start_b:end_s]).get("props", {}).get("pageProps", {})
        cache_file.write_text(json.dumps(page_props), encoding="utf-8")
        return dict(page_props)

    def fetch_opta_f24_matchevent(self, opta_match_id: str) -> dict[str, Any]:
        """Charge le flux Opta PerformFeeds F24 (matchevent, ~1700 événements x,y) d'un match."""
        data = self.fetch_json(f"{OPTA_SDAPI_BASE}/{opta_match_id}?_rt=c&_fmt=json")
        return dict(data) if isinstance(data, dict) else {}

    def search_fotmob_entity(self, query: str, entity_type: str = "team") -> dict[str, Any]:
        """Recherche une équipe ou un joueur via l'API publique FotMob (HTTP 200 partout)."""
        term = urllib.parse.quote_plus(query.strip())
        groups = self.fetch_json(f"{FOTMOB_BASE}/api/data/search/suggest?term={term}")
        if isinstance(groups, list):
            for grp in groups:
                for item in grp.get("suggestions", []):
                    if item.get("type") == entity_type:
                        return dict(item)
        raise NetworkIOError(f"Entité '{query}' ({entity_type}) introuvable sur FotMob.")

    @staticmethod
    def fetch_html_with_scrapling(url: str, mode: str = "stealthy") -> str:
        """Utilise Scrapling en décodant `page.body` et en vérifiant `page.status < 400`."""
        try:
            if mode == "fetcher":
                from scrapling.fetchers import Fetcher

                page = Fetcher.get(url, impersonate="chrome", stealthy_headers=True)
            else:
                from scrapling.fetchers import StealthyFetcher

                page = StealthyFetcher.fetch(
                    url, headless=True, solve_cloudflare=True, network_idle=True
                )
            if getattr(page, "status", 200) >= 400:
                raise NetworkIOError(f"Scrapling ({mode}) a reçu HTTP {page.status} sur {url}")
            raw_b = getattr(page, "body", b"")
            return raw_b.decode("utf-8", errors="replace") if raw_b else str(page.text or "")
        except ImportError as exc:
            raise NetworkIOError("Scrapling requis: pip install 'scrapling[all]'") from exc

    def search_sofascore_entity(self, query: str, entity_type: str = "team") -> dict[str, Any]:
        """Recherche une équipe ou un joueur sur Sofascore API."""
        data = self.fetch_json(f"{SOFASCORE_BASE}/search/all?q={urllib.parse.quote(query.strip())}")
        for item in data.get("results", []):
            if item.get("type") == entity_type and isinstance(item.get("entity"), dict):
                return item["entity"]
        raise NetworkIOError(f"Entité '{query}' ({entity_type}) introuvable sur Sofascore.")

    def fetch_sofascore_match_bundle(self, event_id: int | str) -> dict[str, Any]:
        """Charge event, statistics, lineups, shotmap et incidents depuis Sofascore."""
        base = f"{SOFASCORE_BASE}/event/{event_id}"
        bundle: dict[str, Any] = {
            "event": self.fetch_json(base).get("event", {}),
            "source_url": f"{base}/statistics",
        }
        for ep in ("statistics", "lineups", "shotmap", "incidents"):
            try:
                bundle[ep] = self.fetch_json(f"{base}/{ep}")
            except NetworkIOError:
                bundle[ep] = {}
        return bundle

    def fetch_statsbomb_events(self, match_id: int | str) -> tuple[list[dict[str, Any]], str]:
        """Charge les événements d'un match StatsBomb Open Data et retourne (events, url)."""
        url = f"{STATSBOMB_BASE}/events/{match_id}.json"
        data = self.fetch_json(url)
        if not isinstance(data, list):
            raise NetworkIOError(f"Format inattendu pour les événements du match {match_id}")
        return data, url

    def fetch_competition_schedule(
        self, league_query: str | None, all_competitions: bool = False
    ) -> list[dict[str, Any]]:
        """Récupère le calendrier StatsBomb Open Data (archives 2018-2024)."""
        seasons: list[tuple[int, int, str]] = []
        if all_competitions or not league_query:
            for entries in COMPETITION_REGISTRY.values():
                seasons.extend(entries)
        else:
            ql = league_query.strip().lower()
            for entries in COMPETITION_REGISTRY.values():
                seasons.extend([e for e in entries if ql in e[2].lower()])
            if not seasons:
                seasons.append(COMPETITION_REGISTRY["FIFA World Cup"][0])
        all_matches, seen = [], set()
        for comp_id, season_id, comp_label in seasons:
            try:
                s_matches = self.fetch_json(f"{STATSBOMB_BASE}/matches/{comp_id}/{season_id}.json")
            except NetworkIOError:
                continue
            for m in s_matches if isinstance(s_matches, list) else []:
                mid = int(m.get("match_id", 0))
                if mid and mid not in seen:
                    seen.add(mid)
                    m["_competition_label"] = comp_label
                    all_matches.append(m)
        return all_matches


def parse_iso_utc(date_str: str) -> datetime:
    """Convertit une chaîne ISO (YYYY-MM-DD ou YYYY-MM-DDTHH:MM:SSZ) en datetime UTC."""
    clean = date_str.strip()
    if clean.endswith("Z"):
        clean = clean.split(".", maxsplit=1)[0].rstrip("Z") + "+00:00"
    elif "T" not in clean and " " not in clean:
        clean = f"{clean}T00:00:00+00:00"
    dt = datetime.fromisoformat(clean)
    return dt.replace(tzinfo=UTC) if dt.tzinfo is None else dt.astimezone(UTC)


def extract_match_utc_string(match_meta: dict[str, Any]) -> str:
    """Construit l'horodatage ISO UTC exact d'un match (FotMob, Sofascore ou StatsBomb)."""
    if isinstance(match_meta.get("status"), dict) and match_meta["status"].get("utcTime"):
        return str(match_meta["status"]["utcTime"]).split(".", maxsplit=1)[0].rstrip("Z") + "Z"
    if match_meta.get("startTimestamp"):
        dt = datetime.fromtimestamp(int(match_meta["startTimestamp"]), tz=UTC)
        return dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    m_date = str(match_meta.get("match_date", "1970-01-01")).strip()
    kick_off = str(match_meta.get("kick_off") or "00:00:00").strip().split(".", maxsplit=1)[0]
    return f"{m_date}T{kick_off or '00:00:00'}Z"


def is_strictly_before(match_date_utc: str, before_iso: str | None) -> bool:
    """Mur temporel strict : vérifie match_date_utc < --before pour éviter toute fuite."""
    return True if not before_iso else (parse_iso_utc(match_date_utc) < parse_iso_utc(before_iso))
