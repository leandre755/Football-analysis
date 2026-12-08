"""Pixel-faithful 1xBet mobile 'Détails du pari' PNG coupon renderer (Branch B)."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from football_analysis.collectors.market.coupon_assets import (
    fit_crest_square,
    load_club_crest,
    load_ui_font,
)
from football_analysis.collectors.market.coupon_icons import (
    make_back_arrow_icon,
    make_bet_type_icon,
    make_fallback_crest,
    make_football_icon,
    make_layers_icon,
    make_three_dots_icon,
)
from football_analysis.collectors.market.coupon_models import (
    STATUS_LABELS_FR,
    BetStatus,
    CouponBet,
    CouponSpec,
    CouponTheme,
    format_1xbet_odd,
    format_kickoff_1xbet,
)

_BASE_WIDTH = 472.0


@dataclass(frozen=True, slots=True)
class _Palette:
    page_bg: tuple[int, int, int, int]
    panel_bg: tuple[int, int, int, int]
    topbar_bg: tuple[int, int, int, int]
    divider: tuple[int, int, int, int]
    chrome_ink: tuple[int, int, int, int]
    primary_ink: tuple[int, int, int, int]
    subtitle_ink: tuple[int, int, int, int]
    muted_ink: tuple[int, int, int, int]
    league_pill: tuple[int, int, int, int]
    live_pill: tuple[int, int, int, int]
    shadow_rgba: tuple[int, int, int, int]
    status_colors: dict[BetStatus, tuple[int, int, int, int]]


_LIGHT_PALETTE = _Palette(
    page_bg=(236, 239, 244, 255),
    panel_bg=(255, 255, 255, 255),
    topbar_bg=(255, 255, 255, 255),
    divider=(234, 239, 245, 255),
    chrome_ink=(86, 118, 146, 255),
    primary_ink=(20, 43, 60, 255),
    subtitle_ink=(44, 64, 83, 255),
    muted_ink=(118, 133, 145, 255),
    league_pill=(100, 130, 236, 255),
    live_pill=(229, 57, 53, 255),
    shadow_rgba=(18, 38, 63, 15),
    status_colors={
        "accepte": (43, 125, 233, 255),
        "gagne": (52, 168, 83, 255),
        "perdu": (214, 76, 71, 255),
        "rembourse": (224, 142, 38, 255),
    },
)

_DARK_PALETTE = _Palette(
    page_bg=(10, 11, 13, 255),
    panel_bg=(28, 29, 33, 255),
    topbar_bg=(28, 27, 32, 255),
    divider=(44, 47, 54, 255),
    chrome_ink=(130, 142, 155, 255),
    primary_ink=(242, 245, 248, 255),
    subtitle_ink=(186, 196, 206, 255),
    muted_ink=(128, 139, 152, 255),
    league_pill=(92, 122, 230, 255),
    live_pill=(229, 57, 53, 255),
    shadow_rgba=(0, 0, 0, 90),
    status_colors={
        "accepte": (74, 148, 232, 255),
        "gagne": (67, 184, 98, 255),
        "perdu": (224, 90, 85, 255),
        "rembourse": (235, 158, 52, 255),
    },
)


def _palette_for(theme: CouponTheme) -> _Palette:
    return _DARK_PALETTE if theme == "dark" else _LIGHT_PALETTE


def _text_size(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont) -> tuple[int, int]:
    if not text:
        return (0, 0)
    bbox = draw.textbbox((0, 0), text, font=font)
    return (bbox[2] - bbox[0], bbox[3] - bbox[1])


def _wrap_lines(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.ImageFont,
    max_width: int,
    max_lines: int = 3,
) -> list[str]:
    words = text.split()
    if not words:
        return [""]
    lines: list[str] = []
    cur = words[0]
    for word in words[1:]:
        cand = f"{cur} {word}"
        if _text_size(draw, cand, font)[0] <= max_width:
            cur = cand
        else:
            lines.append(cur)
            cur = word
    lines.append(cur)
    if len(lines) > max_lines:
        kept = lines[: max_lines - 1]
        tail = " ".join(lines[max_lines - 1 :])
        while len(tail) > 1 and _text_size(draw, f"{tail}…", font)[0] > max_width:
            tail = tail[:-1].rstrip()
        kept.append(f"{tail}…")
        return kept
    return lines


@dataclass(slots=True)
class _CardLayout:
    bet: CouponBet
    home_lines: list[str]
    away_lines: list[str]
    sel_lines: list[str]
    teams_block_h: int
    period_h: int
    sel_block_h: int
    total_h: int


def _measure_card(
    draw: ImageDraw.ImageDraw,
    bet: CouponBet,
    s: float,
    f_team: ImageFont.ImageFont,
    f_sel: ImageFont.ImageFont,
    f_sub: ImageFont.ImageFont,
) -> _CardLayout:
    team_max_w = round(104 * s)
    home_lines = _wrap_lines(draw, bet.home_team, f_team, team_max_w, max_lines=3)
    away_lines = _wrap_lines(draw, bet.away_team, f_team, team_max_w, max_lines=3)
    line_step_team = round(20 * s)
    max_team_lines = max(len(home_lines), len(away_lines))
    teams_block_h = max(round(42 * s), max_team_lines * line_step_team)

    has_periods = bool(bet.score_periods and bet.score_periods.strip())
    period_h = round(22 * s) if has_periods else 0

    sel_max_w = round(332 * s)
    sel_lines = _wrap_lines(draw, bet.selection_label, f_sel, sel_max_w, max_lines=2)
    sel_step = round(20 * s)
    sel_block_h = len(sel_lines) * sel_step
    if bet.selection_subtitle:
        sel_block_h += round(4 * s) + _text_size(draw, bet.selection_subtitle, f_sub)[1]

    # Header (66*s) + teams + period + gap (14*s) + selection + status/padding (45*s)
    total_h = round(66 * s) + teams_block_h + period_h + round(14 * s) + sel_block_h + round(45 * s)
    return _CardLayout(
        bet=bet,
        home_lines=home_lines,
        away_lines=away_lines,
        sel_lines=sel_lines,
        teams_block_h=teams_block_h,
        period_h=period_h,
        sel_block_h=sel_block_h,
        total_h=total_h,
    )


def _draw_pill(
    draw: ImageDraw.ImageDraw,
    x: int,
    cy: float,
    text: str,
    font: ImageFont.ImageFont,
    bg: tuple[int, int, int, int],
    s: float,
) -> int:
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    px, py = round(7 * s), round(3.2 * s)
    pw, ph = tw + 2 * px, th + 2 * py
    y0 = round(cy - ph / 2.0)
    draw.rounded_rectangle((x, y0, x + pw, y0 + ph), radius=round(6 * s), fill=bg)
    draw.text((x + px - bbox[0], y0 + py - bbox[1]), text, font=font, fill=(255, 255, 255, 255))
    return pw


def _draw_lines_centered_y(
    draw: ImageDraw.ImageDraw,
    lines: list[str],
    x_anchor: int,
    cy: int,
    line_step: int,
    font: ImageFont.ImageFont,
    fill: tuple[int, int, int, int],
    *,
    align_right: bool,
) -> None:
    bboxes = [draw.textbbox((0, 0), ln, font=font) for ln in lines]
    first_top = bboxes[0][1]
    last_bot = (len(lines) - 1) * line_step + bboxes[-1][3]
    ink_h = last_bot - first_top
    y_start = cy - ink_h / 2.0 - first_top
    for idx, (ln, bb) in enumerate(zip(lines, bboxes, strict=True)):
        lw = bb[2] - bb[0]
        tx = (x_anchor - lw - bb[0]) if align_right else (x_anchor - bb[0])
        draw.text((tx, y_start + idx * line_step), ln, font=font, fill=fill)


def render_coupon_png(
    spec: CouponSpec,
    out_path: str | Path,
    *,
    width_px: int = 1080,
    logo_cache_dir: Path | None = None,
) -> Path:
    """Render a complete 1xBet mobile 'Détails du pari' PNG at exact dynamic height."""
    target = Path(out_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    cache_dir = logo_cache_dir or (target.parent / ".crest_cache")

    s = width_px / _BASE_WIDTH
    pal = _palette_for(spec.theme)
    bets = spec.ordered_bets()

    f_appbar = load_ui_font("medium", round(20.5 * s))
    f_meta_sm = load_ui_font("regular", round(13.2 * s))
    f_combo = load_ui_font("bold", round(19.0 * s))
    f_row_lbl = load_ui_font("regular", round(15.8 * s))
    f_row_bold = load_ui_font("medium", round(16.8 * s))
    f_row_med = load_ui_font("medium", round(16.2 * s))
    f_card_meta = load_ui_font("regular", round(13.6 * s))
    f_pill = load_ui_font("bold", round(10.5 * s))
    f_team = load_ui_font("medium", round(15.4 * s))
    f_vs = load_ui_font("bold", round(20.5 * s))
    f_sel = load_ui_font("medium", round(15.6 * s))
    f_sub = load_ui_font("regular", round(13.2 * s))
    f_odd = load_ui_font("medium", round(16.8 * s))
    f_stat_lbl = load_ui_font("regular", round(14.6 * s))
    f_stat_val = load_ui_font("medium", round(15.0 * s))

    probe = ImageDraw.Draw(Image.new("RGBA", (16, 16)))
    layouts = [_measure_card(probe, b, s, f_team, f_sel, f_sub) for b in bets]
    ev = spec.evaluation

    ic_layers = make_layers_icon(round(17 * s), pal.chrome_ink, pal.panel_bg)
    summary_rows: list[
        tuple[Image.Image | None, str, str, ImageFont.ImageFont, tuple[int, int, int, int]]
    ] = []
    if ev.show_events_row:
        fin_n = spec.finished_count
        fin_txt = f"{fin_n} de {len(bets)} terminés" if fin_n > 0 else ""
        summary_rows.append(
            (ic_layers, f"Évènements : {len(bets)}", fin_txt, f_row_med, pal.primary_ink)
        )
    if ev.variants_count is not None:
        summary_rows.append(
            (None, "Variantes :", str(ev.variants_count), f_row_med, pal.primary_ink)
        )
    if ev.display_odd is not None:
        summary_rows.append(
            (None, "Cote :", format_1xbet_odd(ev.display_odd), f_row_bold, pal.primary_ink)
        )
    summary_rows.append((None, "Mise :", "", f_row_med, pal.primary_ink))
    summary_rows.append(
        (None, "Statut :", STATUS_LABELS_FR[ev.status], f_row_med, pal.status_colors[ev.status])
    )

    block_headers: list[str | None] = []
    for idx, b in enumerate(bets):
        lbl = (b.block_label or "").strip()
        prev = (bets[idx - 1].block_label or "").strip() if idx > 0 else ""
        block_headers.append(lbl if (lbl and lbl != prev) else None)
    block_hdr_h = round(30 * s)
    blocks_extra_h = sum(block_hdr_h for bh in block_headers if bh is not None)

    topbar_h = round(56 * s)
    summary_h = round((82 + 30 * len(summary_rows)) * s)
    header_total_h = topbar_h + summary_h
    list_top_pad = round(12 * s)
    card_gap = round(11 * s)
    list_bot_pad = round(18 * s)
    cards_sum_h = (
        sum(lay.total_h for lay in layouts) + card_gap * max(0, len(layouts) - 1) + blocks_extra_h
    )
    canvas_h = header_total_h + list_top_pad + cards_sum_h + list_bot_pad

    canvas = Image.new("RGBA", (width_px, canvas_h), pal.page_bg)
    draw = ImageDraw.Draw(canvas)

    # 1. Top App Bar + Summary Panel (seamless white sheet as in real 1xBet UI)
    draw.rectangle((0, 0, width_px, topbar_h), fill=pal.topbar_bg)
    draw.rectangle((0, topbar_h, width_px, header_total_h), fill=pal.panel_bg)

    ic_back = make_back_arrow_icon(round(24 * s), pal.chrome_ink)
    ic_dots = make_three_dots_icon(round(23 * s), pal.chrome_ink)
    canvas.alpha_composite(ic_back, (round(18 * s), (topbar_h - ic_back.height) // 2))
    canvas.alpha_composite(
        ic_dots, (width_px - round(16 * s) - ic_dots.width, (topbar_h - ic_dots.height) // 2)
    )
    tb = draw.textbbox((0, 0), "Détails du pari", font=f_appbar)
    draw.text(
        ((width_px - (tb[2] - tb[0])) / 2 - tb[0], (topbar_h - (tb[3] - tb[1])) / 2 - tb[1]),
        "Détails du pari",
        font=f_appbar,
        fill=pal.chrome_ink,
    )

    # 2. Ticket Kind Header (date · coupon_type, Simple / Combiné / Système / Chaîne / ...)
    ic_type = make_bet_type_icon(ev.bet_type, round(34 * s), pal.chrome_ink, pal.panel_bg)
    canvas.alpha_composite(ic_type, (round(20 * s), topbar_h + round(17 * s)))
    created_txt = f"{format_kickoff_1xbet(spec.created_at_utc)} · {spec.coupon_type}"
    draw.text(
        (round(68 * s), topbar_h + round(13 * s)), created_txt, font=f_meta_sm, fill=pal.muted_ink
    )
    draw.text(
        (round(68 * s), topbar_h + round(34 * s)),
        ev.header_title,
        font=f_combo,
        fill=pal.primary_ink,
    )

    div_y = topbar_h + round(68 * s)
    draw.line([(0, div_y), (width_px, div_y)], fill=pal.divider, width=max(1, round(1 * s)))

    # 3. Dynamic Summary Rows (Évènements?, Variantes?, Cote, Mise [empty amount], Statut)
    pad_l, pad_r = round(20 * s), width_px - round(20 * s)
    row_y = div_y + round(12 * s)
    row_step = round(30 * s)
    for row_ic, left_lbl, right_val, val_font, val_col in summary_rows:
        if row_ic is not None:
            canvas.alpha_composite(row_ic, (pad_l, row_y + round(3 * s)))
            draw.text(
                (pad_l + round(24 * s), row_y), left_lbl, font=f_row_med, fill=pal.primary_ink
            )
        else:
            draw.text((pad_l, row_y), left_lbl, font=f_row_lbl, fill=pal.muted_ink)
        if right_val:
            rw, _ = _text_size(draw, right_val, val_font)
            draw.text((pad_r - rw, row_y), right_val, font=val_font, fill=val_col)
        row_y += row_step

    # 4. Event Cards (with optional Pari multiple 'Lobby' / 'Bloc k' headers)
    ball_icon = make_football_icon(round(25 * s), pal.chrome_ink, pal.panel_bg)
    card_margin_x = round(14 * s)
    card_w = width_px - 2 * card_margin_x
    card_rad = round(14 * s)
    crest_box = round(38 * s)
    cur_y = header_total_h + list_top_pad

    # Soft shadow layer for all cards
    shadow_layer = Image.new("RGBA", (width_px, canvas_h), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(shadow_layer)
    tmp_y = cur_y
    for lay, bhdr in zip(layouts, block_headers, strict=True):
        if bhdr is not None:
            tmp_y += block_hdr_h
        sdraw.rounded_rectangle(
            (
                card_margin_x,
                tmp_y + round(2 * s),
                card_margin_x + card_w,
                tmp_y + lay.total_h + round(2 * s),
            ),
            radius=card_rad,
            fill=pal.shadow_rgba,
        )
        tmp_y += lay.total_h + card_gap
    shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(radius=max(1, round(3.5 * s))))
    canvas.alpha_composite(shadow_layer)

    for lay, bhdr in zip(layouts, block_headers, strict=True):
        if bhdr is not None:
            draw.text(
                (card_margin_x + round(6 * s), cur_y + round(5 * s)),
                bhdr,
                font=f_row_med,
                fill=pal.chrome_ink,
            )
            cur_y += block_hdr_h
        bet = lay.bet
        cx0, cx1 = card_margin_x, card_margin_x + card_w
        draw.rounded_rectangle(
            (cx0, cur_y, cx1, cur_y + lay.total_h), radius=card_rad, fill=pal.panel_bg
        )

        in_l = cx0 + round(16 * s)
        in_r = cx1 - round(16 * s)
        canvas.alpha_composite(ball_icon, (in_l, cur_y + round(16 * s)))

        meta_x = in_l + round(36 * s)
        comp_lines = _wrap_lines(
            draw, bet.sport_competition, f_card_meta, in_r - meta_x, max_lines=1
        )
        draw.text(
            (meta_x, cur_y + round(12 * s)), comp_lines[0], font=f_card_meta, fill=pal.muted_ink
        )

        ko_str = format_kickoff_1xbet(bet.kickoff_utc)
        ko_y = cur_y + round(33 * s)
        draw.text((meta_x, ko_y), ko_str, font=f_card_meta, fill=pal.muted_ink)
        kb = draw.textbbox((meta_x, ko_y), ko_str, font=f_card_meta)
        pill_x = kb[2] + round(8 * s)
        ko_cy = (kb[1] + kb[3]) / 2.0
        if bet.match_state == "live":
            pw = _draw_pill(draw, pill_x, ko_cy, "EN DIRECT", f_pill, pal.live_pill, s)
            pill_x += pw + round(6 * s)
        if bet.league_badge:
            _draw_pill(draw, pill_x, ko_cy, bet.league_badge, f_pill, pal.league_pill, s)

        # Teams & Center Score / VS
        mid_x = width_px // 2
        teams_top = cur_y + round(64 * s)
        cy_team = teams_top + lay.teams_block_h // 2

        home_crest_raw = load_club_crest(bet.home_logo, cache_dir=cache_dir)
        away_crest_raw = load_club_crest(bet.away_logo, cache_dir=cache_dir)
        home_crest = (
            fit_crest_square(home_crest_raw, crest_box)
            if home_crest_raw is not None
            else make_fallback_crest(bet.home_team, crest_box, pal.chrome_ink)
        )
        away_crest = (
            fit_crest_square(away_crest_raw, crest_box)
            if away_crest_raw is not None
            else make_fallback_crest(bet.away_team, crest_box, pal.chrome_ink)
        )

        hc_x = mid_x - round(39 * s) - home_crest.width
        ac_x = mid_x + round(39 * s)
        canvas.alpha_composite(home_crest, (hc_x, cy_team - home_crest.height // 2))
        canvas.alpha_composite(away_crest, (ac_x, cy_team - away_crest.height // 2))

        center_txt = (
            bet.score_main.strip()
            if (bet.score_main and bet.match_state != "not_started")
            else "VS"
        )
        cb = draw.textbbox((0, 0), center_txt, font=f_vs)
        draw.text(
            (mid_x - (cb[2] - cb[0]) / 2 - cb[0], cy_team - (cb[3] - cb[1]) / 2 - cb[1]),
            center_txt,
            font=f_vs,
            fill=pal.primary_ink,
        )

        t_step = round(20 * s)
        _draw_lines_centered_y(
            draw,
            lay.home_lines,
            hc_x - round(10 * s),
            cy_team,
            t_step,
            f_team,
            pal.primary_ink,
            align_right=True,
        )
        _draw_lines_centered_y(
            draw,
            lay.away_lines,
            ac_x + away_crest.width + round(10 * s),
            cy_team,
            t_step,
            f_team,
            pal.primary_ink,
            align_right=False,
        )

        cursor_y = teams_top + lay.teams_block_h
        if bet.score_periods and bet.score_periods.strip():
            pw, _ = _text_size(draw, bet.score_periods.strip(), f_card_meta)
            draw.text(
                (mid_x - pw / 2, cursor_y + round(3 * s)),
                bet.score_periods.strip(),
                font=f_card_meta,
                fill=pal.muted_ink,
            )
            cursor_y += lay.period_h

        cursor_y += round(14 * s)
        sel_step = round(20 * s)
        for idx, sline in enumerate(lay.sel_lines):
            draw.text((in_l, cursor_y + idx * sel_step), sline, font=f_sel, fill=pal.primary_ink)

        odd_str = format_1xbet_odd(bet.odd)
        ow, _ = _text_size(draw, odd_str, f_odd)
        odd_y = cursor_y + (len(lay.sel_lines) - 1) * sel_step
        if bet.selection_subtitle:
            sub_y = cursor_y + len(lay.sel_lines) * sel_step + round(3 * s)
            draw.text((in_l, sub_y), bet.selection_subtitle, font=f_sub, fill=pal.subtitle_ink)
            odd_y = cursor_y + round(6 * s)
        draw.text((in_r - ow, odd_y), odd_str, font=f_odd, fill=pal.primary_ink)

        stat_y = cursor_y + lay.sel_block_h + round(11 * s)
        draw.text((in_l, stat_y), "Statut :", font=f_stat_lbl, fill=pal.muted_ink)
        b_stat_str = STATUS_LABELS_FR[bet.status]
        bsw, _ = _text_size(draw, b_stat_str, f_stat_val)
        draw.text(
            (in_r - bsw, stat_y), b_stat_str, font=f_stat_val, fill=pal.status_colors[bet.status]
        )

        cur_y += lay.total_h + card_gap

    canvas.convert("RGB").save(target, format="PNG", optimize=True)
    return target


def render_coupon_from_json(
    spec_json_path: str | Path,
    out_png_path: str | Path,
    *,
    width_px: int = 1080,
    logo_cache_dir: Path | None = None,
) -> dict[str, object]:
    """Load a JSON coupon specification, render its 1xBet mobile PNG, and return summary metrics."""
    payload = json.loads(Path(spec_json_path).read_text(encoding="utf-8-sig"))
    spec = CouponSpec.from_dict(payload)
    out = render_coupon_png(spec, out_png_path, width_px=width_px, logo_cache_dir=logo_cache_dir)
    with Image.open(out) as rendered:
        w, h = rendered.size
    ev = spec.evaluation
    return {
        "coupon_type": spec.coupon_type,
        "bet_type": ev.bet_type,
        "ticket_kind": ev.header_title,
        "events_count": len(spec.bets),
        "variants_count": ev.variants_count,
        "combined_odd": format_1xbet_odd(ev.display_odd or 0.0),
        "status": STATUS_LABELS_FR[ev.status],
        "out_png": str(out),
        "dimensions_px": [w, h],
    }
