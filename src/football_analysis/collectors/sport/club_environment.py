"""Club stadium, exact altitude, weather/temperatures, and away travel collector."""

from __future__ import annotations

import math
from datetime import date, timedelta
from pathlib import Path
from typing import Any

from football_analysis.collectors.core.excel_writer import write_workbook_report
from football_analysis.collectors.core.http_client import fetch_url
from football_analysis.collectors.core.models import SheetSpec, WorkbookReport, utc_now_iso
from football_analysis.collectors.sport.geo_resolver import (
    fetch_club_wikipedia_context,
    geocode_club_stadium,
)

_HOURLY_VARS = (
    "temperature_2m,apparent_temperature,precipitation,wind_speed_10m,relative_humidity_2m"
)


def _haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return round(2 * 6371.0 * math.atan2(math.sqrt(a), math.sqrt(1 - a)), 1)


def _fetch_elevation(lat: float, lon: float) -> float | None:
    out = fetch_url(
        "https://api.open-meteo.com/v1/elevation",
        params={"latitude": str(lat), "longitude": str(lon)},
        stealthy_headers=False,
    )
    if out.status_code != 200:
        return None
    elevs = out.as_json().get("elevation") or []
    return float(elevs[0]) if elevs else None


def _fetch_weather(
    lat: float,
    lon: float,
    match_date: str | None,
) -> tuple[list[list[Any]], list[str]]:
    today = date.today()
    params: dict[str, str] = {
        "latitude": str(lat),
        "longitude": str(lon),
        "hourly": _HOURLY_VARS,
        "timezone": "auto",
    }
    if match_date:
        target = date.fromisoformat(match_date)
        if target > today + timedelta(days=15):
            return [], ["HORIZON_METEO_DEPASSE : date > 15 jours, prévision laissée à null."]
        endpoint = (
            "https://archive-api.open-meteo.com/v1/archive"
            if target < today
            else "https://api.open-meteo.com/v1/forecast"
        )
        params.update({"start_date": match_date, "end_date": match_date})
    else:
        endpoint = "https://api.open-meteo.com/v1/forecast"
        params["forecast_days"] = "3"

    out = fetch_url(endpoint, params=params, stealthy_headers=False)
    if out.status_code != 200:
        return [], [f"Météo indisponible (HTTP {out.status_code})."]

    h = out.as_json().get("hourly") or {}
    times = h.get("time") or []
    cols = [
        h.get("temperature_2m") or [],
        h.get("apparent_temperature") or [],
        h.get("precipitation") or [],
        h.get("wind_speed_10m") or [],
        h.get("relative_humidity_2m") or [],
    ]
    rows = [
        [ts] + [col[idx] if idx < len(col) else None for col in cols]
        for idx, ts in enumerate(times[:72])
    ]
    return rows, []


def _build_travel_sheet(
    home_name: str,
    home_geo: dict[str, Any],
    away_name: str,
) -> SheetSpec:
    away_geo = geocode_club_stadium(away_name)
    air_km = road_km = road_h = None
    if away_geo:
        air_km = _haversine_km(away_geo["lat"], away_geo["lon"], home_geo["lat"], home_geo["lon"])
        osrm = fetch_url(
            f"https://router.project-osrm.org/route/v1/driving/"
            f"{away_geo['lon']},{away_geo['lat']};{home_geo['lon']},{home_geo['lat']}",
            params={"overview": "false"},
            stealthy_headers=False,
        )
        if osrm.status_code == 200:
            routes = osrm.as_json().get("routes") or []
            if routes:
                road_km = round(float(routes[0]["distance"]) / 1000.0, 1)
                road_h = round(float(routes[0]["duration"]) / 3600.0, 2)
    return SheetSpec(
        name="Deplacement_Adversaire",
        columns=[
            "away_club",
            "away_city",
            "home_club",
            "home_city",
            "km_vol_oiseau",
            "km_route",
            "duree_route_h",
        ],
        rows=[
            [
                away_name,
                away_geo["city"] if away_geo else None,
                home_name,
                home_geo["city"],
                air_km,
                road_km,
                road_h,
            ]
        ],
    )


def scrape_club_environment(
    club_name: str,
    *,
    away_club_name: str | None = None,
    match_date: str | None = None,
    out_path: str | Path,
) -> WorkbookReport:
    """Collect stadium coordinates, elevation, hourly temperatures, and travel distance."""
    wiki = fetch_club_wikipedia_context(club_name)
    geo = geocode_club_stadium(club_name, wiki_ctx=wiki)
    if not geo:
        report = WorkbookReport(
            source="OpenStreetMap + Open-Meteo + Wikipedia",
            query=club_name,
            entity_type="club_environment",
            status="NOT_FOUND",
            fetched_at_utc=utc_now_iso(),
            provenance_url="https://nominatim.openstreetmap.org/",
            collection_mode="LIVE",
            warnings=["Club ou stade introuvable via Nominatim."],
        )
        write_workbook_report(report, out_path)
        return report

    elevation_m = _fetch_elevation(geo["lat"], geo["lon"])
    weather_rows, warnings = _fetch_weather(geo["lat"], geo["lon"], match_date)
    club_rows = [
        ["club_query", club_name],
        ["lieu_resolu", geo["display_name"]],
        ["ville", geo["city"]],
        ["pays", geo["country"]],
        ["latitude", geo["lat"]],
        ["longitude", geo["lon"]],
        ["altitude_m", elevation_m],
        ["stade_wikipedia", wiki["wiki_title"]],
        ["capacite_stade", wiki["capacity"]],
        ["pelouse_surface", wiki["surface"]],
        ["ouverture_stade", wiki["opened"]],
    ]
    sheets = [
        SheetSpec(name="Club_Stade_Altitude", columns=["Champ", "Valeur"], rows=club_rows),
        SheetSpec(
            name="Temperatures_Meteo",
            columns=[
                "heure_locale",
                "temperature_c",
                "temperature_ressentie_c",
                "precipitation_mm",
                "vent_kmh",
                "humidite_pct",
            ],
            rows=weather_rows,
        ),
    ]
    if away_club_name:
        sheets.append(_build_travel_sheet(club_name, geo, away_club_name))

    prov = f"https://api.open-meteo.com/v1/elevation?latitude={geo['lat']}&longitude={geo['lon']}"
    report = WorkbookReport(
        source="OpenStreetMap + Open-Meteo + Wikipedia",
        query=f"{club_name} vs {away_club_name}" if away_club_name else club_name,
        entity_type="club_environment",
        status="OK",
        fetched_at_utc=utc_now_iso(),
        provenance_url=prov,
        collection_mode="LIVE",
        sheets=sheets,
        warnings=warnings,
    )
    write_workbook_report(report, out_path)
    return report
