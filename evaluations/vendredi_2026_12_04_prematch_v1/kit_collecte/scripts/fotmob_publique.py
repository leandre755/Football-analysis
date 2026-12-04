"""Accès en lecture seule aux pages publiques FotMob.

Aucun identifiant, aucun en-tête d'authentification, aucun contournement : on lit la page
HTML publique et on prend le bloc de données qu'elle embarque (__NEXT_DATA__).
"""

from __future__ import annotations

import json
import re
import time
import unicodedata

from scrapling.fetchers import Fetcher

BASE = "https://www.fotmob.com"
PAUSE_S = 0.3


def lire_page(url: str, timeout: int = 40) -> tuple[int, str]:
    """Retourne (code HTTP, texte). Code 0 si la requête échoue."""
    try:
        resp = Fetcher.get(
            url,
            timeout=timeout,
            retries=1,
            stealthy_headers=True,
            impersonate="chrome",
            follow_redirects="safe",
        )
    except Exception as exc:  # réseau, délai dépassé : on le signale et on continue
        print(f"  ! requête échouée ({type(exc).__name__}) : {url}")
        time.sleep(PAUSE_S)
        return 0, ""
    code = int(getattr(resp, "status", 0) or 0)
    body = getattr(resp, "body", b"")
    texte = body.decode("utf-8", errors="replace") if isinstance(body, bytes) else str(body)
    time.sleep(PAUSE_S)
    return code, texte


def page_props(html: str) -> dict:
    """Bloc `pageProps` de __NEXT_DATA__ (vide si la page n'en contient pas)."""
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        return {}
    return (json.loads(m.group(1)).get("props") or {}).get("pageProps") or {}


def normaliser(texte: str) -> str:
    """Minuscules, sans accents ni ponctuation : 'Alavés' -> 'alaves'."""
    brut = unicodedata.normalize("NFKD", texte or "")
    sans_accent = "".join(c for c in brut if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", sans_accent.lower())


def fixtures_equipe(obj: dict) -> list[dict]:
    """Liste des rencontres d'une équipe (passées et à venir) dans la page SSR."""
    return ((obj.get("fixtures") or {}).get("allFixtures") or {}).get("fixtures") or []
