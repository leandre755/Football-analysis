"""Collecte live des cotes 1xBet pour le coupon LDC du 08/12/2026 à 20:00 UTC.

Utilise le module market existant (Web_SearchZip -> GetGameZip -> parse_game_options),
sauvegarde toutes les options dans un JSON par match.
"""
import json
from pathlib import Path

from football_analysis.collectors.core.http_client import fetch_url
from football_analysis.collectors.market.odds_1xbet import _BASE_FEED
from football_analysis.collectors.market.odds_1xbet_parser import (
    extract_first_team, parse_game_options, select_best_game,
)

OUT = Path(__file__).parent
MATCHES = [
    ("03_bayern_vs_slavia", "Bayern München vs Slavia Prague"),
    ("04_villa_vs_psg", "Aston Villa vs Paris Saint-Germain"),
    ("05_roma_vs_sporting", "Roma vs Sporting CP"),
    ("06_manutd_vs_leipzig", "Manchester United vs RB Leipzig"),
    ("07_barca_vs_mancity", "Barcelona vs Manchester City"),
    ("08_aek_vs_galatasaray", "AEK Athens vs Galatasaray"),
    ("09_napoli_vs_brugge", "Napoli vs Club Brugge"),
]
DATE = "2026-12-08"

for prefix, query in MATCHES:
    first_team = extract_first_team(query)
    search_url = f"{_BASE_FEED}/Web_SearchZip?text={first_team}&limit=25&lng=fr"
    out = fetch_url(search_url)
    chosen = None
    prov = out.final_url
    if out.status_code == 200:
        try:
            chosen = select_best_game(out.as_json(), query, DATE)
        except Exception as exc:  # noqa: BLE001
            print(prefix, "select_best_game erreur:", exc)
    if chosen is None:
        feed_url = f"{_BASE_FEED}/Get1x2_VZip?sports=1&count=250&lng=fr&mode=4"
        feed_out = fetch_url(feed_url)
        if feed_out.status_code == 200:
            try:
                chosen = select_best_game(feed_out.as_json(), query, DATE)
                prov = feed_out.final_url
            except Exception as exc:  # noqa: BLE001
                print(prefix, "feed erreur:", exc)
    options = []
    gid = chosen.get("I") if chosen else None
    if chosen is not None and gid and not chosen.get("GE"):
        detail_url = (f"{_BASE_FEED}/GetGameZip?id={gid}&lng=fr"
                      "&isSubGames=true&GroupEvents=true&countevents=250&grMode=4")
        det = fetch_url(detail_url)
        if det.status_code == 200:
            try:
                val = det.as_json().get("Value")
                if isinstance(val, dict):
                    chosen = val
                    prov = det.final_url
            except Exception:
                pass
    if chosen is not None:
        options = parse_game_options(chosen)
    data = {
        "prefix": prefix,
        "query": query,
        "date": DATE,
        "game_id": gid,
        "source_url": prov,
        "nb_options": len(options),
        "options": [
            {k: getattr(o, k, None) for k in ("market", "selection", "odd", "label", "name", "value")} if not isinstance(o, dict)
            else o
            for o in options
        ],
    }
    (OUT / f"cotes_{prefix}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(prefix, "| gid:", gid, "| options:", len(options))
