"""Couche client I/O isolée (réseau HTTP, cache disque, Scrapling et filtre temporel)."""

import json
import pathlib
import urllib.error
import urllib.request
from datetime import UTC, datetime
from typing import Any

from models import COMPETITION_REGISTRY

USER_AGENT = (
    "Mozilla/5.0 (compatible; Google-Agent; "
    "+https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"
)
STATSBOMB_BASE = "https://raw.githubusercontent.com/statsbomb/open-data/master/data"
SOFASCORE_BASE = "https://www.sofascore.com/api/v1"
DEFAULT_TIMEOUT_SEC = 15
MAX_RETRY_ATTEMPTS = 2


class NetworkIOError(RuntimeError):
    """Erreur levée lors d'un échec réseau après le nombre borné de tentatives."""


class FootballIOClient:
    """Client I/O centralisé avec timeout explicite, cache local et support Scrapling."""

    def __init__(
        self,
        cache_dir: pathlib.Path | None = None,
        timeout: int = DEFAULT_TIMEOUT_SEC,
    ) -> None:
        self.timeout = timeout
        self.cache_dir = cache_dir or pathlib.Path("/tmp/football_stats_cache")
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def fetch_json(self, url: str, extra_headers: dict[str, str] | None = None) -> Any:
        """Récupère un payload JSON avec cache disque, timeout strict et tentatives bornées."""
        safe_key = url.replace("https://", "").replace("/", "_").replace("?", "_")
        cache_file = self.cache_dir / f"{safe_key}.json"
        if cache_file.exists() and cache_file.stat().st_size > 0:
            return json.loads(cache_file.read_text(encoding="utf-8"))

        headers = {"User-Agent": USER_AGENT, "Accept": "application/json, text/plain, */*"}
        if extra_headers:
            headers.update(extra_headers)

        last_err: Exception | None = None
        for _attempt in range(MAX_RETRY_ATTEMPTS):
            req = urllib.request.Request(url, headers=headers)
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    raw = resp.read().decode("utf-8", errors="replace")
                    data = json.loads(raw)
                    cache_file.write_text(raw, encoding="utf-8")
                    return data
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as err:
                last_err = err
        raise NetworkIOError(f"Échec de requête JSON sur {url} : {last_err}")

    @staticmethod
    def fetch_html_with_scrapling(url: str, mode: str = "stealthy") -> str:
        """Contourne Cloudflare Turnstile (FBref / WhoScored) via Scrapling."""
        try:
            if mode == "fetcher":
                from scrapling.fetchers import Fetcher

                page = Fetcher.get(url, stealthy_headers=True)
                return str(page.html_content or page.text)
            if mode == "dynamic":
                from scrapling.fetchers import DynamicFetcher

                page = DynamicFetcher.fetch(url, headless=True, network_idle=True)
                return str(page.html_content or page.text)
            from scrapling.fetchers import StealthyFetcher

            page = StealthyFetcher.fetch(
                url,
                headless=True,
                solve_cloudflare=True,
                network_idle=True,
            )
            return str(page.html_content or page.text)
        except ImportError as exc:
            raise NetworkIOError(
                "Scrapling requis: pip install 'scrapling[all]' && scrapling install"
            ) from exc

    def fetch_statsbomb_events(self, match_id: int | str) -> tuple[list[dict[str, Any]], str]:
        """Charge les événements d'un match StatsBomb Open Data et retourne (events, url)."""
        url = f"{STATSBOMB_BASE}/events/{match_id}.json"
        data = self.fetch_json(url)
        if not isinstance(data, list):
            raise NetworkIOError(f"Format inattendu pour les événements du match {match_id}")
        return data, url

    def fetch_competition_schedule(
        self,
        league_query: str | None,
        all_competitions: bool = False,
    ) -> list[dict[str, Any]]:
        """Récupère les métadonnées de matchs d'une compétition ou de toutes les compétitions."""
        selected_seasons: list[tuple[int, int, str]] = []
        if all_competitions or not league_query:
            for entries in COMPETITION_REGISTRY.values():
                selected_seasons.extend(entries)
        else:
            q_low = league_query.strip().lower()
            for entries in COMPETITION_REGISTRY.values():
                exact = [e for e in entries if q_low == e[2].lower() or q_low in e[2].lower()]
                if exact:
                    selected_seasons.extend(exact)
            if not selected_seasons:
                for comp_key, entries in COMPETITION_REGISTRY.items():
                    if q_low in comp_key.lower():
                        selected_seasons.append(entries[0])
            if not selected_seasons:
                selected_seasons.append(COMPETITION_REGISTRY["FIFA World Cup"][0])

        all_matches: list[dict[str, Any]] = []
        seen_ids: set[int] = set()
        for comp_id, season_id, comp_label in selected_seasons:
            url = f"{STATSBOMB_BASE}/matches/{comp_id}/{season_id}.json"
            try:
                season_matches = self.fetch_json(url)
            except NetworkIOError:
                continue
            if not isinstance(season_matches, list):
                continue
            for m in season_matches:
                m_id = int(m.get("match_id", 0))
                if m_id and m_id not in seen_ids:
                    seen_ids.add(m_id)
                    m["_competition_label"] = comp_label
                    m["_schedule_url"] = url
                    all_matches.append(m)
        return all_matches


def parse_iso_utc(date_str: str) -> datetime:
    """Convertit une chaîne ISO (YYYY-MM-DD ou YYYY-MM-DDTHH:MM:SSZ) en datetime UTC."""
    clean = date_str.strip()
    if clean.endswith("Z"):
        clean = clean[:-1] + "+00:00"
    if "T" not in clean and " " not in clean:
        clean = f"{clean}T00:00:00+00:00"
    dt = datetime.fromisoformat(clean)
    if dt.tzinfo is None:
        return dt.replace(tzinfo=UTC)
    return dt.astimezone(UTC)


def extract_match_utc_string(match_meta: dict[str, Any]) -> str:
    """Construit l'horodatage ISO UTC exact d'un match à partir de match_date et kick_off."""
    m_date = str(match_meta.get("match_date", "1970-01-01")).strip()
    kick_off = str(match_meta.get("kick_off") or "00:00:00").strip()
    if "." in kick_off:
        kick_off = kick_off.split(".", maxsplit=1)[0]
    if not kick_off:
        kick_off = "00:00:00"
    return f"{m_date}T{kick_off}Z"


def is_strictly_before(match_date_utc: str, before_iso: str | None) -> bool:
    """Mur temporel strict : vérifie match_date_utc < --before pour éviter toute fuite."""
    if not before_iso:
        return True
    dt_match = parse_iso_utc(match_date_utc)
    dt_cutoff = parse_iso_utc(before_iso)
    return dt_match < dt_cutoff
