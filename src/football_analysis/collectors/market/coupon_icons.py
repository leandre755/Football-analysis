"""Supersampled anti-aliased vector icons matching the 1xBet mobile 'Détails du pari' UI."""

from __future__ import annotations

import math

from PIL import Image, ImageDraw

from football_analysis.collectors.market.coupon_assets import load_ui_font
from football_analysis.collectors.market.coupon_math import BetType

RGBA = tuple[int, int, int, int]


def _supersample(size_px: int, factor: int = 4) -> tuple[Image.Image, ImageDraw.ImageDraw, int]:
    hi = size_px * factor
    img = Image.new("RGBA", (hi, hi), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img), hi


def make_back_arrow_icon(size_px: int, color: RGBA) -> Image.Image:
    """Render the 1xBet top-left back arrow (←)."""
    img, draw, hi = _supersample(size_px)
    stroke = max(4, round(hi * 0.088))
    cy = hi // 2
    x_left, x_right, head = round(hi * 0.16), round(hi * 0.84), round(hi * 0.30)
    draw.line([(x_left + stroke // 2, cy), (x_right, cy)], fill=color, width=stroke)
    draw.line([(x_left, cy), (x_left + head, cy - head)], fill=color, width=stroke)
    draw.line([(x_left, cy), (x_left + head, cy + head)], fill=color, width=stroke)
    r = stroke // 2
    for px, py in (
        (x_left, cy),
        (x_right, cy),
        (x_left + head, cy - head),
        (x_left + head, cy + head),
    ):
        draw.ellipse((px - r, py - r, px + r, py + r), fill=color)
    return img.resize((size_px, size_px), Image.Resampling.LANCZOS)


def make_three_dots_icon(size_px: int, color: RGBA) -> Image.Image:
    """Render the 1xBet top-right vertical 3-dots overflow menu icon (⋮)."""
    img, draw, hi = _supersample(size_px)
    cx, r = hi // 2, max(3, round(hi * 0.082))
    for frac in (0.23, 0.50, 0.77):
        cy = round(hi * frac)
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color)
    return img.resize((size_px, size_px), Image.Resampling.LANCZOS)


def _draw_toggle_pill(
    draw: ImageDraw.ImageDraw,
    hi: int,
    top_y: int,
    pill_h: int,
    fill_color: RGBA,
    cutout_color: RGBA,
    *,
    knob_left: bool,
) -> None:
    pad_x = round(hi * 0.06)
    rad = round(pill_h * 0.42)
    draw.rounded_rectangle((pad_x, top_y, hi - pad_x, top_y + pill_h), radius=rad, fill=fill_color)
    kr = round(pill_h * 0.24)
    ky = top_y + pill_h // 2
    slot_h = max(3, round(pill_h * 0.14))
    if knob_left:
        kx = pad_x + round(pill_h * 0.48)
        sx0, sx1 = kx + kr + round(hi * 0.08), hi - pad_x - round(hi * 0.12)
    else:
        kx = hi - pad_x - round(pill_h * 0.48)
        sx0, sx1 = pad_x + round(hi * 0.12), kx - kr - round(hi * 0.08)
    draw.ellipse((kx - kr, ky - kr, kx + kr, ky + kr), fill=cutout_color)
    draw.rounded_rectangle(
        (sx0, ky - slot_h // 2, sx1, ky + slot_h // 2), radius=slot_h // 2, fill=cutout_color
    )


def make_combine_icon(size_px: int, fill_color: RGBA, cutout_color: RGBA) -> Image.Image:
    """Render the 1xBet stacked double-toggle 'Combiné' badge icon."""
    img, draw, hi = _supersample(size_px)
    pill_h = round(hi * 0.36)
    _draw_toggle_pill(draw, hi, round(hi * 0.10), pill_h, fill_color, cutout_color, knob_left=True)
    _draw_toggle_pill(draw, hi, round(hi * 0.54), pill_h, fill_color, cutout_color, knob_left=False)
    return img.resize((size_px, size_px), Image.Resampling.LANCZOS)


def make_bet_type_icon(
    bet_type: BetType, size_px: int, fill_color: RGBA, cutout_color: RGBA
) -> Image.Image:
    """Render the dedicated 1xBet header icon for any of the 10 mobile bet types."""
    if bet_type == "combine":
        return make_combine_icon(size_px, fill_color, cutout_color)

    img, draw, hi = _supersample(size_px)
    c = hi // 2
    if bet_type == "simple":
        pill_h = round(hi * 0.42)
        _draw_toggle_pill(
            draw, hi, (hi - pill_h) // 2, pill_h, fill_color, cutout_color, knob_left=True
        )
    elif bet_type == "pari_multiple":
        # Exact circle + vertical opposite arrows (⇅) from 1xBet Pari multiple mobile screen
        r = round(hi * 0.44)
        draw.ellipse((c - r, c - r, c + r, c + r), fill=fill_color)
        sw = max(4, round(hi * 0.075))
        lx, rx = round(hi * 0.39), round(hi * 0.61)
        y_top, y_bot, head = round(hi * 0.27), round(hi * 0.73), round(hi * 0.12)
        draw.line([(lx, y_top), (lx, y_bot - head // 2)], fill=cutout_color, width=sw)
        draw.polygon(
            [(lx, y_bot + sw // 2), (lx - head, y_bot - head), (lx + head, y_bot - head)],
            fill=cutout_color,
        )
        draw.line([(rx, y_bot), (rx, y_top + head // 2)], fill=cutout_color, width=sw)
        draw.polygon(
            [(rx, y_top - sw // 2), (rx - head, y_top + head), (rx + head, y_top + head)],
            fill=cutout_color,
        )
    elif bet_type == "systeme":
        nodes = [
            (c, round(hi * 0.20)),
            (round(hi * 0.20), round(hi * 0.76)),
            (round(hi * 0.80), round(hi * 0.76)),
        ]
        sw = max(4, round(hi * 0.085))
        for i in range(3):
            draw.line([nodes[i], nodes[(i + 1) % 3]], fill=fill_color, width=sw)
        nr, ir = round(hi * 0.14), round(hi * 0.06)
        for nx, ny in nodes:
            draw.ellipse((nx - nr, ny - nr, nx + nr, ny + nr), fill=fill_color)
            draw.ellipse((nx - ir, ny - ir, nx + ir, ny + ir), fill=cutout_color)
    elif bet_type == "chaine":
        sw = max(5, round(hi * 0.095))
        r1 = (round(hi * 0.10), round(hi * 0.22), round(hi * 0.62), round(hi * 0.60))
        r2 = (round(hi * 0.38), round(hi * 0.40), round(hi * 0.90), round(hi * 0.78))
        draw.rounded_rectangle(r1, radius=round(hi * 0.18), outline=fill_color, width=sw)
        draw.rounded_rectangle(r2, radius=round(hi * 0.18), outline=cutout_color, width=sw + 6)
        draw.rounded_rectangle(r2, radius=round(hi * 0.18), outline=fill_color, width=sw)
    elif bet_type == "conditionnel":
        pad = round(hi * 0.10)
        bh = round(hi * 0.30)
        draw.rounded_rectangle(
            (pad, pad, round(hi * 0.56), pad + bh), radius=round(bh * 0.35), fill=fill_color
        )
        draw.rounded_rectangle(
            (round(hi * 0.44), hi - pad - bh, hi - pad, hi - pad),
            radius=round(bh * 0.35),
            fill=fill_color,
        )
        sw = max(4, round(hi * 0.075))
        draw.line(
            [
                (round(hi * 0.28), pad + bh),
                (round(hi * 0.28), hi - pad - bh // 2),
                (round(hi * 0.42), hi - pad - bh // 2),
            ],
            fill=fill_color,
            width=sw,
        )
    elif bet_type == "anti_accumulateur":
        pill_h = round(hi * 0.36)
        _draw_toggle_pill(
            draw, hi, round(hi * 0.10), pill_h, fill_color, cutout_color, knob_left=True
        )
        _draw_toggle_pill(
            draw, hi, round(hi * 0.54), pill_h, fill_color, cutout_color, knob_left=False
        )
        sw = max(5, round(hi * 0.09))
        p0, p1 = (round(hi * 0.14), round(hi * 0.86)), (round(hi * 0.86), round(hi * 0.14))
        draw.line([p0, p1], fill=cutout_color, width=sw + 8)
        draw.line([p0, p1], fill=fill_color, width=sw)
    elif bet_type == "chanceux":
        r = round(hi * 0.44)
        draw.ellipse((c - r, c - r, c + r, c + r), fill=fill_color)
        lr, off = round(hi * 0.12), round(hi * 0.13)
        for dx, dy in ((-off, -off), (off, -off), (-off, off), (off, off)):
            draw.ellipse((c + dx - lr, c + dy - lr, c + dx + lr, c + dy + lr), fill=cutout_color)
    elif bet_type == "patent":
        pad = round(hi * 0.10)
        draw.rounded_rectangle(
            (pad, pad, hi - pad, hi - pad), radius=round(hi * 0.20), fill=fill_color
        )
        pts = [
            (round(hi * 0.24), round(hi * 0.68)),
            (round(hi * 0.24), round(hi * 0.36)),
            (round(hi * 0.39), round(hi * 0.50)),
            (c, round(hi * 0.30)),
            (round(hi * 0.61), round(hi * 0.50)),
            (round(hi * 0.76), round(hi * 0.36)),
            (round(hi * 0.76), round(hi * 0.68)),
        ]
        draw.polygon(pts, fill=cutout_color)
    else:  # simples_multi
        pill_h = round(hi * 0.22)
        for fy in (0.12, 0.39, 0.66):
            _draw_toggle_pill(
                draw, hi, round(hi * fy), pill_h, fill_color, cutout_color, knob_left=True
            )
    return img.resize((size_px, size_px), Image.Resampling.LANCZOS)


def make_layers_icon(size_px: int, fill_color: RGBA, bg_color: RGBA) -> Image.Image:
    """Render the 1xBet stacked-diamond layers icon next to 'Évènements : N'."""
    img, draw, hi = _supersample(size_px)
    cx, hw, hh = hi // 2, round(hi * 0.44), round(hi * 0.20)
    stroke = max(3, round(hi * 0.07))
    for cy_frac in (0.68, 0.50, 0.32):
        cy = round(hi * cy_frac)
        pts_out = [
            (cx, cy - hh - stroke),
            (cx + hw + stroke, cy),
            (cx, cy + hh + stroke),
            (cx - hw - stroke, cy),
        ]
        pts_in = [(cx, cy - hh), (cx + hw, cy), (cx, cy + hh), (cx - hw, cy)]
        draw.polygon(pts_out, fill=bg_color)
        draw.polygon(pts_in, fill=fill_color)
    return img.resize((size_px, size_px), Image.Resampling.LANCZOS)


def _regular_polygon(
    cx: float, cy: float, radius: float, sides: int, angle_deg: float
) -> list[tuple[float, float]]:
    return [
        (
            cx + radius * math.cos(math.radians(angle_deg + i * (360.0 / sides))),
            cy + radius * math.sin(math.radians(angle_deg + i * (360.0 / sides))),
        )
        for i in range(sides)
    ]


def make_football_icon(size_px: int, ball_color: RGBA, seam_color: RGBA) -> Image.Image:
    """Render the 1xBet 5-pentagon soccer ball icon (solid patches + clean white channels)."""
    img, _draw, hi = _supersample(size_px)
    cx = cy = hi / 2.0
    r_ball = hi * 0.45
    mask = Image.new("L", (hi, hi), 0)
    ImageDraw.Draw(mask).ellipse((cx - r_ball, cy - r_ball, cx + r_ball, cy + r_ball), fill=255)
    layer = Image.new("RGBA", (hi, hi), (0, 0, 0, 0))
    ldraw = ImageDraw.Draw(layer)
    ldraw.ellipse((cx - r_ball, cy - r_ball, cx + r_ball, cy + r_ball), fill=ball_color)
    halo_pts = _regular_polygon(cx, cy, r_ball * 0.47, 5, -90.0)
    ldraw.polygon(halo_pts, fill=seam_color)
    ldraw.polygon(_regular_polygon(cx, cy, r_ball * 0.30, 5, -90.0), fill=ball_color)
    chan_w = max(4, round(hi * 0.082))
    for i in range(5):
        ang = math.radians(-90.0 + i * 72.0)
        ldraw.line(
            [halo_pts[i], (cx + r_ball * 1.08 * math.cos(ang), cy + r_ball * 1.08 * math.sin(ang))],
            fill=seam_color,
            width=chan_w,
        )
    img.paste(layer, (0, 0), mask)
    return img.resize((size_px, size_px), Image.Resampling.LANCZOS)


def make_fallback_crest(team_name: str, box_px: int, accent: RGBA) -> Image.Image:
    """Render a clean monogram shield if a club crest cannot be fetched."""
    img, draw, hi = _supersample(box_px, factor=2)
    pad = round(hi * 0.08)
    pts = [
        (pad, pad + round(hi * 0.06)),
        (hi // 2, pad),
        (hi - pad, pad + round(hi * 0.06)),
        (hi - pad, round(hi * 0.58)),
        (hi // 2, hi - pad),
        (pad, round(hi * 0.58)),
    ]
    draw.polygon(pts, fill=(235, 241, 248, 255), outline=accent)
    words = [w for w in team_name.replace("-", " ").split() if w]
    initials = "".join(w[0].upper() for w in words[:2]) or "?"
    font = load_ui_font("bold", round(hi * 0.28))
    bbox = draw.textbbox((0, 0), initials, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((hi - tw) / 2, (hi - th) / 2 - bbox[1]), initials, font=font, fill=accent)
    return img.resize((box_px, box_px), Image.Resampling.LANCZOS)
