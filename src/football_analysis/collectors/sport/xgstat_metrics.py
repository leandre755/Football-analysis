"""Pure metric computation and Markdown sheet generation for Players to watch."""

from __future__ import annotations

import math
import re
import unicodedata
from pathlib import Path
from typing import Any

from football_analysis.collectors.sport.xgstat_client import (
    TEAM_META,
    fetch_team_squad_players,
)

SCALE_BG_RGB: dict[int, tuple[int, int, int]] = {
    1: (18, 165, 148),
    2: (23, 171, 121),
    3: (33, 176, 100),
    4: (45, 179, 63),
    5: (125, 195, 40),
    6: (246, 207, 14),
    7: (249, 159, 21),
    8: (242, 105, 43),
    9: (236, 79, 59),
    10: (227, 39, 64),
}

SCALE_FG_RGB: dict[int, tuple[int, int, int]] = {
    1: (12, 110, 97),
    4: (26, 106, 37),
    8: (170, 68, 9),
    9: (169, 34, 15),
    10: (172, 21, 41),
}

CATEGORIES_CONFIG: list[dict[str, Any]] = [
    {
        "id": "top-rated",
        "label": "Top rated",
        "window": 0,
        "img_filename": "1_top_rated.png",
        "md_filename": "fiche_1_top_rated.md",
        "title_fr": "Fiche 1 : Top Rated (Joueurs les mieux notés de la saison)",
        "question": "Who is the best this season?",
        "question_fr": "Qui sont les joueurs les plus performants cette saison ?",
        "window_label": "Over this season",
        "form_col_label": "Rating form",
        "primary_col_label": "xGI",
        "secondary_col_label": "G+A",
        "has_delta_col": True,
        "spark_field": "overallRating",
        "spark_threshold": 7.5,
        "sentiment": "positive",
        "description_fr": (
            "Classe les joueurs du périmètre sélectionné ayant obtenu la meilleure note moyenne "
            "sur la saison. Les barres **Rating form** montrent les 5 derniers matchs, tandis que "
            "**xGI**, **G+A** et **Δ** mesurent la contribution offensive cumulée."
        ),
    },
    {
        "id": "trending",
        "label": "Trending",
        "window": 3,
        "img_filename": "2_trending.png",
        "md_filename": "fiche_2_trending.md",
        "title_fr": "Fiche 2 : Trending (Joueurs en pleine dynamique offensive)",
        "question": "Who is in the best form?",
        "question_fr": "Quels joueurs affichent la meilleure dynamique offensive récente ?",
        "window_label": "the last 3–5 matches",
        "form_col_label": "xGI form",
        "primary_col_label": "xGI",
        "secondary_col_label": "G+A",
        "has_delta_col": True,
        "spark_field": "xGI",
        "spark_threshold": 0.7,
        "sentiment": "positive",
        "description_fr": (
            "Identifie les joueurs des clubs ciblés qui génèrent le plus grand volume "
            "d'implications de buts attendues (**xGI**) sur leurs dernières rencontres "
            "(seuil vert à `0.70` par match)."
        ),
    },
    {
        "id": "overperformers",
        "label": "Overperformers",
        "window": 5,
        "img_filename": "3_overperformers.png",
        "md_filename": "fiche_3_overperformers.md",
        "title_fr": "Fiche 3 : Overperformers (Surperformance à la finition)",
        "question": "Who is outscoring their xG?",
        "question_fr": "Quels joueurs marquent nettement plus que leurs occasions attendues ?",
        "window_label": "the last 5 matches",
        "form_col_label": "xG form",
        "primary_col_label": "Goals",
        "secondary_col_label": "vs xG",
        "has_delta_col": False,
        "spark_field": "xG",
        "spark_threshold": 0.5,
        "sentiment": "positive",
        "description_fr": (
            "Met en lumière les finisseurs les plus cliniques des équipes sélectionnées sur les "
            "5 derniers matchs (écart positif entre buts réels et buts attendus)."
        ),
    },
    {
        "id": "underperformers",
        "label": "Underperformers",
        "window": 5,
        "img_filename": "4_underperformers.png",
        "md_filename": "fiche_4_underperformers.md",
        "title_fr": "Fiche 4 : Underperformers (Sous-performance / Occasions manquées)",
        "question": "Who is wasting chances?",
        "question_fr": "Quels joueurs se procurent de grosses occasions mais sous-performent ?",
        "window_label": "the last 5 matches",
        "form_col_label": "xG form",
        "primary_col_label": "Goals",
        "secondary_col_label": "vs xG",
        "has_delta_col": False,
        "spark_field": "xG",
        "spark_threshold": 0.5,
        "sentiment": "negative",
        "description_fr": (
            "Recense les joueurs des clubs ciblés affichant le plus fort déficit entre buts réels "
            "et qualité des occasions obtenues sur les 5 derniers matchs (profils à surveiller "
            "pour la Piste 12 et la Piste 21b)."
        ),
    },
    {
        "id": "chance-creators",
        "label": "Chance Creators",
        "window": 5,
        "img_filename": "5_chance_creators.png",
        "md_filename": "fiche_5_chance_creators.md",
        "title_fr": "Fiche 5 : Chance Creators (Meilleurs créateurs d'occasions)",
        "question": "Who creates the most chances?",
        "question_fr": "Quels joueurs créent les meilleures occasions pour leurs coéquipiers ?",
        "window_label": "the last 5 matches",
        "form_col_label": "xA form",
        "primary_col_label": "xA",
        "secondary_col_label": "Assists",
        "has_delta_col": True,
        "spark_field": "xA",
        "spark_threshold": 0.5,
        "sentiment": "positive",
        "description_fr": (
            "Classe les meilleurs passeurs créatifs des équipes sélectionnées sur les 5 derniers "
            "matchs selon leurs passes décisives attendues (**xA**, seuil vert à `0.50`)."
        ),
    },
]


def slugify_player_name(player: dict[str, Any]) -> str:
    """Build URL-safe slug from player name fields."""
    first = (player.get("firstName") or "").strip()
    last = (player.get("lastName") or "").strip()
    full = f"{first} {last}".strip() or (player.get("shortName") or "").replace(".", "")
    replaced = full.replace("ß", "ss").replace("ø", "o").replace("Ø", "O")
    norm = unicodedata.normalize("NFKD", replaced)
    ascii_str = "".join(ch for ch in norm if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", "-", ascii_str.lower()).strip("-")


def _transform_rating(
    val: float,
    mid: float,
    spread: float,
    limit: float,
    decay: float,
    high: float,
    low: float,
) -> float:
    upper = mid + spread * limit
    lower = mid - spread * limit
    if val > upper:
        ratio = (val - upper) / (high - upper)
        return float("inf") if ratio >= 1 else limit - decay * math.log(1 - ratio)
    if val < lower:
        ratio = (lower - val) / (lower - low)
        return float("-inf") if ratio >= 1 else -(limit - decay * math.log(1 - ratio))
    return (val - mid) / spread


def _season_score(val: float) -> float:
    return _transform_rating(val, 6.5, 0.7, 2.0, 1.6, 10.0, 2.0)


def rating_to_tier(val: float, scale: str = "match") -> int:
    """Map a match or season rating to xG Stat's 1..10 color scale."""
    thresholds = (
        (_season_score(8.5), 1),
        (_season_score(8.0), 2),
        (_season_score(7.5), 3),
        (_season_score(7.0), 4),
        (_season_score(6.5), 5),
        (_season_score(6.0), 6),
        (_season_score(5.5), 7),
        (_season_score(5.0), 8),
        (_season_score(4.0), 9),
    )
    score = (
        _transform_rating(val, 6.94, 0.3, 2.36, 1.03, 9.0, 3.7)
        if scale == "match"
        else _season_score(val)
    )
    for cutoff, tier in thresholds:
        if score >= cutoff - 1e-9:
            return tier
    return 10


def format_player_table_name(player: dict[str, Any]) -> str:
    """Format short display name matching the Players to watch table."""
    short_name = (player.get("shortName") or "").strip()
    first_name = (player.get("firstName") or "").strip()
    last_name = (player.get("lastName") or "").strip()
    full_init = f"{first_name} {last_name}".strip()
    if short_name:
        if re.match(r"^[A-Z]\. ", short_name) and first_name:
            base = f"{first_name.split(' ')[0]} {' '.join(short_name.split(' ')[1:])}".strip()
        else:
            base = short_name
    else:
        base = full_init
    parts = base.split(" ")
    if len(parts) == 1:
        return parts[0]
    abbrev = "".join(
        tok if idx == len(parts) - 1 else (f"{tok[0]}. " if tok else "")
        for idx, tok in enumerate(parts)
    )
    dot_parts = abbrev.split(". ")
    return ". ".join(dot_parts[1:]) if len(dot_parts) > 1 else abbrev


def get_team_info(player: dict[str, Any]) -> dict[str, Any]:
    """Extract normalized club metadata for a player row."""
    raw_tid = player.get("currentTeamId")
    try:
        tid: int | str | None = int(raw_tid) if raw_tid is not None else None
    except (TypeError, ValueError):
        tid = raw_tid
    c_team = player.get("currentTeam") or {}
    meta = TEAM_META.get(tid, {}) if isinstance(tid, int) else {}
    name = c_team.get("name") or c_team.get("officialName") or meta.get("name") or "Unknown"
    alpha = re.sub(r"[^A-Za-z]", "", re.sub(r"^(A?FC|CF)\s+", "", name, flags=re.I))
    abbrev = meta.get("abbrev") or (alpha[:3].upper() if alpha else "CLB")
    slug = meta.get("slug") or re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return {
        "id": tid,
        "name": name,
        "abbrev": abbrev,
        "slug": slug,
        "url": f"https://www.xgstat.com/teams/{slug}",
        "badge_url": c_team.get("imageDataURL"),
    }


def _filter_form_before_cutoff(
    form: list[dict[str, Any]],
    cutoff_utc: str | None,
) -> list[dict[str, Any]]:
    """Enforce Double-Blind temporal wall: keep only matches strictly before cutoff_utc."""
    if not cutoff_utc:
        return form
    kept: list[dict[str, Any]] = []
    for item in form:
        dt_val = str(item.get("dateutc") or item.get("date") or "")
        if not dt_val or dt_val < cutoff_utc:
            kept.append(item)
    return kept


def _sum_form_event(matches: list[dict[str, Any]], ev_type: str) -> int:
    total = 0
    for match in matches:
        for pos in match.get("positives") or []:
            if pos.get("eventType") == ev_type:
                total += int(pos.get("count") or 0)
    return total


def build_window_player(
    player: dict[str, Any],
    window_n: int,
    category_id: str,
    *,
    cutoff_utc: str | None = None,
) -> dict[str, Any]:
    """Compute rolling-window metrics for a player respecting optional cutoff_utc."""
    form = _filter_form_before_cutoff(player.get("form") or [], cutoff_utc)
    if window_n == 0:
        return {**player, "form": form[-5:], "category": category_id}

    stat_matches = form[-window_n:]
    xg_tot = sum(float(m.get("xG") or 0.0) for m in stat_matches)
    xa_tot = sum(float(m.get("xA") or 0.0) for m in stat_matches)
    xgi_tot = sum(float(m.get("xGI") or 0.0) for m in stat_matches)
    goals = _sum_form_event(stat_matches, "goals")
    assists = _sum_form_event(stat_matches, "assists")
    shots = _sum_form_event(stat_matches, "shots")
    return {
        **player,
        "form": form[-5:],
        "goalsTotal": goals,
        "assistsTotal": assists,
        "xGTotal": xg_tot,
        "xATotal": xa_tot,
        "xGITotal": xgi_tot,
        "xGCalcTotal": goals - xg_tot,
        "shotsTotal": shots,
        "category": category_id,
    }


def compute_categories_from_squads(
    team_slugs: list[str],
    squads_cache: dict[str, list[dict[str, Any]]],
    *,
    min_minutes: int = 90,
    force_live: bool = False,
    cutoff_utc: str | None = None,
) -> dict[str, Any]:
    """Build the 5 Players to watch rankings strictly from selected team squads."""
    combined: list[dict[str, Any]] = []
    team_names: list[str] = []
    for slug in team_slugs:
        players = fetch_team_squad_players(slug, squads_cache, force_live=force_live)
        combined.extend(players)
        first_name = players[0].get("currentTeam", {}).get("name") if players else None
        team_names.append(first_name or slug.replace("-", " ").title())

    rated_pool = [
        p
        for p in combined
        if isinstance(p.get("rating"), (int, float))
        and (p.get("minutesOnField") or 0) >= min_minutes
    ]
    if len(rated_pool) < 8:
        rated_pool = [p for p in combined if isinstance(p.get("rating"), (int, float))]

    top_rated = sorted(
        [build_window_player(p, 0, "top-rated", cutoff_utc=cutoff_utc) for p in rated_pool],
        key=lambda x: (x.get("rating") or 0.0, x.get("xGITotal") or 0.0),
        reverse=True,
    )[:8]
    trending = sorted(
        [build_window_player(p, 3, "trending", cutoff_utc=cutoff_utc) for p in rated_pool],
        key=lambda x: (x.get("xGITotal") or 0.0, x.get("rating") or 0.0),
        reverse=True,
    )[:8]

    overperf_pool = []
    for p in rated_pool:
        wp = build_window_player(p, 5, "overperformers", cutoff_utc=cutoff_utc)
        if (
            (wp.get("goalsTotal") or 0) == 0
            and (wp.get("xGTotal") or 0.0) < 0.05
            and (p.get("goalsTotal") or 0) > 0
            and not cutoff_utc
        ):
            wp = {**p, "form": wp["form"], "category": "overperformers"}
        overperf_pool.append(wp)

    overperf = sorted(
        overperf_pool,
        key=lambda x: (
            1 if (x.get("goalsTotal") or 0) > 0 else 0,
            x.get("xGCalcTotal") if x.get("xGCalcTotal") is not None else -999.0,
            x.get("goalsTotal") or 0,
        ),
        reverse=True,
    )[:8]
    underperf = sorted(
        [build_window_player(p, 5, "underperformers", cutoff_utc=cutoff_utc) for p in rated_pool],
        key=lambda x: (
            x.get("xGCalcTotal") if x.get("xGCalcTotal") is not None else 999.0,
            -(x.get("xGTotal") or 0.0),
        ),
    )[:8]
    chance_creators = sorted(
        [build_window_player(p, 5, "chance-creators", cutoff_utc=cutoff_utc) for p in rated_pool],
        key=lambda x: (x.get("xATotal") or 0.0, x.get("assistsTotal") or 0),
        reverse=True,
    )[:8]

    scope_str = " vs ".join(team_names) if len(team_names) == 2 else ", ".join(team_names)
    return {
        "scope_title": f"All {len(rated_pool)} rated players ({scope_str})",
        "scope_detail": f"Filtered on {len(team_slugs)} selected teams · Rating & xG",
        "team_names": team_names,
        "team_slugs": team_slugs,
        "rated_count": len(rated_pool),
        "total_squad_count": len(combined),
        "categories": {
            "top-rated": top_rated,
            "trending": trending,
            "overperformers": overperf,
            "underperformers": underperf,
            "chance-creators": chance_creators,
        },
    }


def _build_spark_bars(
    form_list: list[dict[str, Any]],
    cat_cfg: dict[str, Any],
) -> list[dict[str, Any]]:
    cid = cat_cfg["id"]
    bars: list[dict[str, Any]] = []
    if cid == "top-rated":
        for match in form_list:
            ov = match.get("overallRating")
            if isinstance(ov, (int, float)) and ov > 0:
                pct = round(min(100, max(15, (ov - 4.0) / 5.0 * 100)))
                color = SCALE_BG_RGB.get(rating_to_tier(ov, "match"), (138, 138, 138))
            else:
                pct, color = 25, (210, 210, 210)
            bars.append({"pct": pct, "color": color, "val": float(ov or 0.0)})
    else:
        field = cat_cfg["spark_field"]
        threshold = float(cat_cfg["spark_threshold"])
        high_col = SCALE_BG_RGB[9] if cid == "underperformers" else SCALE_BG_RGB[2]
        for match in form_list:
            val = float(match.get(field) or 0.0)
            if val <= 0:
                bars.append({"pct": 25, "color": (210, 210, 210), "val": 0.0})
            else:
                pct = round(min(100, max(40, (val / threshold) * 100)))
                color = high_col if val >= threshold else (138, 138, 138)
                bars.append({"pct": pct, "color": color, "val": val})
    while len(bars) < 5:
        bars.append({"pct": 25, "color": (232, 232, 232), "val": 0.0})
    return bars


def compute_row_metrics(player: dict[str, Any], cat_cfg: dict[str, Any]) -> dict[str, Any]:
    """Compute exact display strings and colors for one player row."""
    cid = cat_cfg["id"]
    rating = player.get("rating")
    rating_str = f"{rating:.1f}" if isinstance(rating, (int, float)) else "-"
    bars = _build_spark_bars((player.get("form") or [])[-5:], cat_cfg)

    delta: float | None = None
    secondary_is_delta = False
    if cid in ("top-rated", "trending"):
        xgi = float(player.get("xGITotal") or 0.0)
        ga = int(player.get("goalsTotal") or 0) + int(player.get("assistsTotal") or 0)
        delta = ga - xgi
        primary_str, secondary_str, secondary_val = f"{xgi:.1f}", f"{ga}", float(ga)
    elif cid in ("overperformers", "underperformers"):
        goals = int(player.get("goalsTotal") or 0)
        vs_xg = float(player.get("xGCalcTotal") or 0.0)
        sign = "+" if vs_xg >= 0 else "−"
        primary_str, secondary_str = f"{goals}", f"{sign}{abs(vs_xg):.1f}"
        secondary_is_delta, secondary_val = True, vs_xg
    else:
        xa = float(player.get("xATotal") or 0.0)
        assists = int(player.get("assistsTotal") or 0)
        delta = assists - xa
        primary_str, secondary_str, secondary_val = f"{xa:.1f}", f"{assists}", float(assists)

    delta_str, delta_color = "-", (160, 160, 160)
    if delta is not None and abs(delta) >= 0.05:
        sign = "+" if delta >= 0 else "−"
        delta_str = f"{sign}{abs(delta):.1f}"
        if delta > 0:
            delta_color = SCALE_FG_RGB[1] if delta >= 2.0 else SCALE_FG_RGB[4]
        else:
            delta_color = SCALE_FG_RGB[10] if abs(delta) >= 2.0 else SCALE_FG_RGB[8]

    return {
        "display_name": format_player_table_name(player),
        "team": get_team_info(player),
        "rating_str": rating_str,
        "bars": bars,
        "primary_str": primary_str,
        "secondary_str": secondary_str,
        "secondary_is_delta": secondary_is_delta,
        "secondary_val": secondary_val,
        "delta_str": delta_str,
        "delta_color": delta_color,
    }


def generate_markdown_sheet(
    cat_cfg: dict[str, Any],
    players: list[dict[str, Any]],
    league_cfg: dict[str, Any],
    team_names: list[str],
    team_slugs: list[str],
    rated_count: int,
    out_md_path: Path,
) -> None:
    """Write a Double-Blind French Markdown analytical sheet for one category."""
    cid = cat_cfg["id"]
    if team_slugs:
        links = [
            f"[{name}](https://www.xgstat.com/teams/{slug}/squad)"
            for name, slug in zip(team_names, team_slugs, strict=False)
        ]
        scope_banner = (
            f"**Périmètre ciblé (`{len(team_slugs)}` équipes · `{rated_count}` joueurs)** : "
            + " · ".join(links)
        )
    else:
        scope_banner = f"**Périmètre Championnat** : [{league_cfg['name']}]({league_cfg['url']})"

    league_line = (
        f"**Championnat** : [{league_cfg['name']}]({league_cfg['url']}) · Double-Aveugle (`0` cote)"
    )
    lines = [
        f"# {cat_cfg['title_fr']}",
        "",
        league_line,
        scope_banner,
        f"**Fenêtre** : `{cat_cfg['window_label']}` · *{cat_cfg['question_fr']}*",
        "",
        cat_cfg["description_fr"],
        "",
        "## Tableau récapitulatif des 8 joueurs",
        "",
    ]

    if cat_cfg["has_delta_col"]:
        lines.append(
            f"| # | Joueur | Club | Poste | Note | {cat_cfg['form_col_label']} | "
            f"{cat_cfg['primary_col_label']} | {cat_cfg['secondary_col_label']} | Δ |"
        )
        lines.append("|---:|---|---|---|---:|---|---:|---:|---:|")
    else:
        lines.append(
            f"| # | Joueur | Club | Poste | Note | {cat_cfg['form_col_label']} | "
            f"{cat_cfg['primary_col_label']} | {cat_cfg['secondary_col_label']} | xG | Tirs |"
        )
        lines.append("|---:|---|---|---|---:|---|---:|---:|---:|---:|")

    for idx, player in enumerate(players[:8], 1):
        row = compute_row_metrics(player, cat_cfg)
        team = row["team"]
        slug = slugify_player_name(player)
        p_url = f"https://www.xgstat.com/players/{slug}" if slug else league_cfg["players_url"]
        full = (
            f"{player.get('firstName', '')} {player.get('lastName', '')}".strip()
            or row["display_name"]
        )
        pos = player.get("position") or ((player.get("form") or [{}])[-1].get("position")) or "null"
        fmt = "{:.1f}" if cid == "top-rated" else "{:.2f}"
        form_vals = " → ".join(fmt.format(b["val"]) for b in row["bars"])
        if cat_cfg["has_delta_col"]:
            lines.append(
                f"| `{idx}` | [{full}]({p_url}) | {team['name']} (`{team['abbrev']}`) | {pos} | "
                f"`{row['rating_str']}` | `{form_vals}` | `{row['primary_str']}` | "
                f"`{row['secondary_str']}` | `{row['delta_str']}` |"
            )
        else:
            xg_tot = float(player.get("xGTotal") or 0.0)
            shots = int(player.get("shotsTotal") or 0)
            lines.append(
                f"| `{idx}` | [{full}]({p_url}) | {team['name']} (`{team['abbrev']}`) | {pos} | "
                f"`{row['rating_str']}` | `{form_vals}` | `{row['primary_str']}` | "
                f"`{row['secondary_str']}` | `{xg_tot:.2f}` | `{shots}` |"
            )

    out_md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
