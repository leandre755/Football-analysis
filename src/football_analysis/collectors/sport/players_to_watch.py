"""Render Players to watch PNG cards and Markdown sheets for pre-match analysis."""

from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

from football_analysis.collectors.sport.fotmob_players_to_watch import (
    fetch_fotmob_squad_players,
)
from football_analysis.collectors.sport.xgstat_client import (
    MAX_TEAMS_LIMIT,
    SUPPORTED_LEAGUES,
    fetch_league_wide_data,
    load_image_asset,
    resolve_team_slug,
)
from football_analysis.collectors.sport.xgstat_metrics import (
    CATEGORIES_CONFIG,
    SCALE_FG_RGB,
    compute_categories_from_squads,
    compute_row_metrics,
    generate_markdown_sheet,
)

_FONT_CANDIDATES: dict[str, tuple[str, ...]] = {
    "bold": (
        "C:/Windows/Fonts/segoeuib.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ),
    "semibold": (
        "C:/Windows/Fonts/seguisb.ttf",
        "C:/Windows/Fonts/segoeuib.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ),
    "medium": (
        "C:/Windows/Fonts/seguisb.ttf",
        "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "/usr/share/fonts/opentype/inter/Inter-Medium.otf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ),
    "regular": (
        "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "/usr/share/fonts/opentype/inter/Inter-Regular.otf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ),
}


def _load_font(weight: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in _FONT_CANDIDATES.get(weight, _FONT_CANDIDATES["regular"]):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def make_monogram_avatar(display_name: str, size: int = 44) -> Image.Image:
    """Render a circular monogram fallback when a player portrait is unavailable."""
    avatar = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(avatar)
    draw.ellipse(
        [2, 2, size - 3, size - 3],
        fill=(238, 240, 243, 255),
        outline=(215, 218, 224, 255),
        width=1,
    )
    tokens = [re.sub(r"[^A-Za-zÀ-ÿ]", "", t) for t in display_name.split()]
    tokens = [t for t in tokens if t]
    initials = "PL" if not tokens else tokens[-1][:2].upper()
    font = _load_font("bold", 15)
    bbox = draw.textbbox((0, 0), initials, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((size - tw) / 2, (size - th) / 2 - 2), initials, font=font, fill=(95, 102, 114, 255))
    return avatar


def _draw_sort_arrows(
    draw: ImageDraw.ImageDraw,
    x: float,
    y_center: float,
    *,
    mode: str = "both",
    color: tuple[int, int, int] = (160, 160, 160),
) -> None:
    if mode == "up":
        draw.line(
            [(x, y_center + 2), (x + 4, y_center - 2), (x + 8, y_center + 2)], fill=color, width=2
        )
    else:
        draw.line(
            [(x, y_center - 2), (x + 3.5, y_center - 5.5), (x + 7, y_center - 2)],
            fill=color,
            width=1,
        )
        draw.line(
            [(x, y_center + 2), (x + 3.5, y_center + 5.5), (x + 7, y_center + 2)],
            fill=color,
            width=1,
        )


def _draw_header_and_tabs(
    draw: ImageDraw.ImageDraw,
    cat_cfg: dict[str, Any],
    fonts: dict[str, Any],
) -> None:
    draw.rounded_rectangle([44, 10, 48, 28], radius=2, fill=(10, 88, 255, 255))
    draw.text((60, 7), "Players to watch", font=fonts["title"], fill=(23, 23, 23, 255))
    draw.text((223, 10), cat_cfg["window_label"], font=fonts["sub"], fill=(115, 115, 115, 255))
    draw.line([(383, 19), (933, 19)], fill=(226, 226, 226, 255), width=1)
    draw.text((949, 9), "All rankings", font=fonts["link"], fill=(10, 88, 255, 255))
    draw.line([(1057, 15), (1062, 19), (1057, 23)], fill=(10, 88, 255, 255), width=2)

    pills = (
        ("top-rated", "Top rated", 38, 135),
        ("trending", "Trending", 145, 237),
        ("overperformers", "Overperformers", 247, 395),
        ("underperformers", "Underperformers", 405, 564),
        ("chance-creators", "Chance Creators", 574, 728),
    )
    for pid, plabel, px0, px1 in pills:
        active = pid == cat_cfg["id"]
        bg = (23, 23, 23, 255) if active else (242, 242, 242, 255)
        fg = (255, 255, 255, 255) if active else (23, 23, 23, 255)
        draw.rounded_rectangle([px0, 40, px1, 76], radius=18, fill=bg)
        bbox = draw.textbbox((0, 0), plabel, font=fonts["pill"])
        tx = px0 + (px1 - px0 - (bbox[2] - bbox[0])) / 2
        draw.text((tx, 48), plabel, font=fonts["pill"], fill=fg)


def render_category_image(
    cat_cfg: dict[str, Any],
    players: list[dict[str, Any]],
    scope_title: str,
    scope_detail: str,
    b64_cache: dict[str, str],
    out_path: Path,
) -> None:
    """Render a 1093x667 PNG card matching the Players to watch design."""
    width, height = 1093, 667
    img = Image.new("RGBA", (width, height), (250, 250, 250, 255))
    draw = ImageDraw.Draw(img)
    fonts = {
        "title": _load_font("bold", 19),
        "sub": _load_font("regular", 15),
        "link": _load_font("medium", 16),
        "pill": _load_font("medium", 15),
        "th": _load_font("semibold", 14),
        "rank": _load_font("medium", 16),
        "name": _load_font("semibold", 16),
        "team": _load_font("semibold", 15),
        "num": _load_font("medium", 16),
        "foot_b": _load_font("bold", 17),
        "foot_r": _load_font("regular", 15),
    }

    draw.line([(13, 0), (13, height)], fill=(226, 226, 226, 255), width=1)
    _draw_header_and_tabs(draw, cat_cfg, fonts)

    x0, y0, x1, y1 = 38, 94, 1075, 662
    draw.rounded_rectangle(
        [x0, y0, x1, y1],
        radius=14,
        fill=(255, 255, 255, 255),
        outline=(226, 226, 226, 255),
        width=1,
    )
    draw.rounded_rectangle([x0 + 1, y0 + 1, x1 - 1, 143], radius=13, fill=(250, 250, 250, 255))
    draw.rectangle([x0 + 1, 130, x1 - 1, 143], fill=(250, 250, 250, 255))
    draw.line([(x0, 143), (x1, 143)], fill=(216, 216, 216, 255), width=1)

    has_delta = bool(cat_cfg["has_delta_col"])
    cols = (676, 776, 856, 975, 1049) if has_delta else (676, 795, 920, 1049, None)
    c_rat, c_frm, c_pri, c_sec, c_del = cols

    th_col = (50, 50, 50, 255)
    draw.text((63, 110), "#", font=fonts["th"], fill=th_col)
    _draw_sort_arrows(draw, 80, 119, mode="up", color=(40, 40, 40))
    draw.text((134, 110), "Name", font=fonts["th"], fill=th_col)
    draw.text((410, 110), "Team", font=fonts["th"], fill=th_col)
    draw.text(
        (c_rat - draw.textbbox((0, 0), "Rating", font=fonts["th"])[2], 110),
        "Rating",
        font=fonts["th"],
        fill=th_col,
    )
    draw.text(
        (c_frm - draw.textbbox((0, 0), cat_cfg["form_col_label"], font=fonts["th"])[2], 110),
        cat_cfg["form_col_label"],
        font=fonts["th"],
        fill=th_col,
    )
    draw.text(
        (
            c_pri - 14 - draw.textbbox((0, 0), cat_cfg["primary_col_label"], font=fonts["th"])[2],
            110,
        ),
        cat_cfg["primary_col_label"],
        font=fonts["th"],
        fill=th_col,
    )
    _draw_sort_arrows(draw, c_pri - 9, 118)
    draw.text(
        (
            c_sec - 14 - draw.textbbox((0, 0), cat_cfg["secondary_col_label"], font=fonts["th"])[2],
            110,
        ),
        cat_cfg["secondary_col_label"],
        font=fonts["th"],
        fill=th_col,
    )
    _draw_sort_arrows(draw, c_sec - 9, 118)
    if has_delta and c_del:
        draw.text(
            (c_del - 14 - draw.textbbox((0, 0), "Δ", font=fonts["th"])[2], 110),
            "Δ",
            font=fonts["th"],
            fill=th_col,
        )
        _draw_sort_arrows(draw, c_del - 9, 118)

    for idx, player in enumerate(players[:8]):
        ry0 = 143 + idx * 55
        ry1, rcenter = ry0 + 55, ry0 + 27
        row = compute_row_metrics(player, cat_cfg)
        rw = draw.textbbox((0, 0), str(idx + 1), font=fonts["rank"])[2]
        draw.text(
            (80 - rw / 2, rcenter - 10), str(idx + 1), font=fonts["rank"], fill=(35, 35, 35, 255)
        )

        avatar = load_image_asset(player.get("imageDataURL"), b64_cache)
        if avatar:
            resized = avatar.resize((46, 46), Image.Resampling.LANCZOS)
            img.paste(resized, (140, ry1 - 48), resized)
        else:
            mono = make_monogram_avatar(row["display_name"], size=44)
            img.paste(mono, (141, rcenter - 22), mono)

        draw.text(
            (194, rcenter - 10), row["display_name"], font=fonts["name"], fill=(23, 23, 23, 255)
        )
        badge = load_image_asset(row["team"]["badge_url"], b64_cache)
        if badge:
            b_res = badge.resize((22, 22), Image.Resampling.LANCZOS)
            img.paste(b_res, (411, rcenter - 11), b_res)
        draw.text(
            (442, rcenter - 10),
            row["team"]["abbrev"],
            font=fonts["team"],
            fill=(108, 108, 108, 255),
        )
        draw.text(
            (c_rat - draw.textbbox((0, 0), row["rating_str"], font=fonts["num"])[2], rcenter - 10),
            row["rating_str"],
            font=fonts["num"],
            fill=(23, 23, 23, 255),
        )

        for b_idx, bar in enumerate(row["bars"][:5]):
            bx0 = c_frm - 41 + b_idx * 9
            bh = max(4, round(20 * (bar["pct"] / 100.0)))
            by0, by1 = rcenter + 10 - bh, rcenter + 10
            bcol = bar["color"] + (255,)
            draw.rectangle([bx0, by0 + 1, bx0 + 5, by1 - 1], fill=bcol)
            draw.rectangle([bx0 + 1, by0, bx0 + 4, by1], fill=bcol)

        draw.text(
            (c_pri - draw.textbbox((0, 0), row["primary_str"], font=fonts["num"])[2], rcenter - 10),
            row["primary_str"],
            font=fonts["num"],
            fill=(23, 23, 23, 255),
        )
        s_col = (23, 23, 23, 255)
        if row["secondary_is_delta"]:
            s_col = (
                SCALE_FG_RGB[1] + (255,)
                if row["secondary_val"] > 0
                else ((217, 68, 86, 255) if row["secondary_val"] < 0 else (115, 115, 115, 255))
            )
        draw.text(
            (
                c_sec - draw.textbbox((0, 0), row["secondary_str"], font=fonts["num"])[2],
                rcenter - 10,
            ),
            row["secondary_str"],
            font=fonts["num"],
            fill=s_col,
        )
        if has_delta and c_del:
            draw.text(
                (
                    c_del - draw.textbbox((0, 0), row["delta_str"], font=fonts["num"])[2],
                    rcenter - 10,
                ),
                row["delta_str"],
                font=fonts["num"],
                fill=row["delta_color"] + (255,),
            )
        draw.line([(x0 + 1, ry1), (x1 - 1, ry1)], fill=(226, 226, 226, 255), width=1)

    draw.text((63, 600), scope_title, font=fonts["foot_b"], fill=(23, 23, 23, 255))
    draw.text((63, 626), scope_detail, font=fonts["foot_r"], fill=(115, 115, 115, 255))
    draw.line([(1035, 617), (1042, 624), (1035, 631)], fill=(70, 70, 70, 255), width=2)
    img.convert("RGB").save(out_path, "PNG", optimize=True)


def generate_players_to_watch(
    *,
    teams: list[str] | None = None,
    league: str = "premier-league",
    mode: str = "teams",
    min_minutes: int = 90,
    output_dir: Path,
    cache_dir: Path,
    force_live: bool = False,
    cutoff_utc: str | None = None,
    provider: str = "auto",
) -> dict[str, Any]:
    """Generate the 5 Players to watch PNG cards and 5 Markdown sheets."""
    output_dir.mkdir(parents=True, exist_ok=True)
    cache_dir.mkdir(parents=True, exist_ok=True)
    use_fotmob = provider == "fotmob" or (provider == "auto" and league not in SUPPORTED_LEAGUES)
    league_cfg = SUPPORTED_LEAGUES.get(league) or {
        "name": league.replace("-", " ").title(),
        "url": "https://www.fotmob.com",
    }

    squads_path = cache_dir / (
        "fotmob_squads_cache.json" if use_fotmob else "xgstat_squads_cache.json"
    )
    b64_path = cache_dir / "xgstat_images_b64.json"
    squads_cache = (
        json.loads(squads_path.read_text(encoding="utf-8")) if squads_path.exists() else {}
    )
    b64_cache = json.loads(b64_path.read_text(encoding="utf-8")) if b64_path.exists() else {}

    if not use_fotmob and mode == "league" and not teams:
        result = fetch_league_wide_data(
            league, cache_json_path=str(cache_dir / "xgstat_clean_data.json"), force_live=force_live
        )
    else:
        raw = teams if teams else list(league_cfg.get("default_teams") or [])
        tokens = [tok.strip() for item in raw for tok in item.split(",") if tok.strip()]
        if not tokens or len(tokens) > MAX_TEAMS_LIMIT:
            raise ValueError(
                f"Team count must be between 1 and {MAX_TEAMS_LIMIT} (got {len(tokens)})."
            )
        if use_fotmob:
            slugs = [re.sub(r"[^a-z0-9]+", "-", tok.lower()).strip("-") for tok in tokens]
            for tok, slug in zip(tokens, slugs, strict=True):
                if force_live or not squads_cache.get(slug):
                    squads_cache[slug] = fetch_fotmob_squad_players(
                        tok,
                        league_hint=league_cfg["name"],
                        cutoff_utc=cutoff_utc,
                    )
        else:
            slugs = [resolve_team_slug(tok) for tok in tokens]
        result = compute_categories_from_squads(
            slugs,
            squads_cache,
            min_minutes=min_minutes,
            force_live=force_live if not use_fotmob else False,
            cutoff_utc=cutoff_utc,
        )
        squads_path.write_text(
            json.dumps(squads_cache, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    generated: list[dict[str, str]] = []
    for cfg in CATEGORIES_CONFIG:
        players = result["categories"].get(cfg["id"], [])
        img_out = output_dir / cfg["img_filename"]
        md_out = output_dir / cfg["md_filename"]
        render_category_image(
            cfg, players, result["scope_title"], result["scope_detail"], b64_cache, img_out
        )
        generate_markdown_sheet(
            cfg,
            players,
            league_cfg,
            result["team_names"],
            result["team_slugs"],
            result["rated_count"],
            md_out,
        )
        generated.append({"category": cfg["id"], "png": str(img_out), "md": str(md_out)})

    b64_path.write_text(json.dumps(b64_cache), encoding="utf-8")
    return {"scope_title": result["scope_title"], "generated": generated}


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate Players to watch PNG cards and MD sheets."
    )
    parser.add_argument(
        "--teams", nargs="+", default=None, help="1 to 10 teams (slug, name, or abbrev)."
    )
    parser.add_argument(
        "--league",
        default="premier-league",
        help="Target league slug/name (xG Stat for top-6, FotMob for all other eligible leagues).",
    )
    parser.add_argument("--provider", choices=("auto", "xgstat", "fotmob"), default="auto")
    parser.add_argument("--mode", choices=("teams", "league"), default="teams")
    parser.add_argument("--min-minutes", type=int, default=90)
    parser.add_argument(
        "--cutoff-utc", default=None, help="Double-Blind UTC cutoff (YYYY-MM-DD or ISO)."
    )
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--cache-dir", required=True, type=Path)
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    summary = generate_players_to_watch(
        teams=args.teams,
        league=args.league,
        mode=args.mode,
        min_minutes=args.min_minutes,
        output_dir=args.output_dir,
        cache_dir=args.cache_dir,
        force_live=args.live,
        cutoff_utc=args.cutoff_utc,
        provider=args.provider,
    )
    print(f"[OK] {summary['scope_title']} -> {len(summary['generated'])} PNG + MD generated.")


if __name__ == "__main__":
    main()
