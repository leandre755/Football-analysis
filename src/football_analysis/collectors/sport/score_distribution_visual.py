"""Render PNG visual card for Score Distribution Compass (Branch A only)."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

import matplotlib

matplotlib.use("Agg")
import matplotlib.patches as patches
import matplotlib.pyplot as plt

if TYPE_CHECKING:
    from football_analysis.collectors.sport.score_distribution import DistributionSummary

_BG = "#0F172A"
_CARD = "#1E293B"
_BORDER = "#334155"
_TEXT = "#F8FAFC"
_MUTED = "#94A3B8"
_HOME_C = "#38BDF8"
_DRAW_C = "#94A3B8"
_AWAY_C = "#FB923C"
_ACCENT = "#22C55E"


def _draw_1x2_bar(
    ax: plt.Axes, y: float, probs: tuple[float, float, float], h_lbl: str, a_lbl: str
) -> None:
    p1, px, p2 = probs
    x = 0.04
    w = 0.92
    h = 0.13
    w1, wx, w2 = w * p1, w * px, w * p2
    for xi, wi, col, lbl_short, lbl_full in (
        (x, w1, _HOME_C, f"{round(100 * p1)}%", f"{h_lbl} {round(100 * p1)}%"),
        (x + w1, wx, _DRAW_C, f"{round(100 * px)}%", f"N {round(100 * px)}%"),
        (x + w1 + wx, w2, _AWAY_C, f"{round(100 * p2)}%", f"{a_lbl} {round(100 * p2)}%"),
    ):
        ax.add_patch(patches.Rectangle((xi, y), wi, h, fc=col, ec=_BG, lw=1.0))
        if wi >= 0.08:
            lbl = lbl_full if wi >= 0.19 else lbl_short
            ax.text(
                xi + wi / 2,
                y + h / 2,
                lbl,
                color="#0F172A",
                fontsize=8.0 if wi >= 0.19 else 7.5,
                fontweight="bold",
                ha="center",
                va="center",
            )


def _draw_top_scores(
    ax: plt.Axes,
    x: float,
    y_start: float,
    title: str,
    scores: list[tuple[str, float]],
    accent: str,
) -> None:
    ax.text(x, y_start, title, color=_MUTED, fontsize=8.5, fontweight="bold")
    for idx, (sc, pr) in enumerate(scores[:5]):
        yy = y_start - 0.085 * (idx + 1)
        ax.text(x, yy, sc, color=_TEXT, fontsize=9, fontweight="bold")
        bar_w = min(0.24, 0.24 * (pr / 0.30))
        ax.add_patch(patches.Rectangle((x + 0.09, yy + 0.005), bar_w, 0.045, fc=accent, alpha=0.8))
        ax.text(x + 0.35, yy, f"{round(100 * pr)}%", color=_TEXT, fontsize=8.5)


def render_score_distribution_png(
    neutral: DistributionSummary,
    adjusted: DistributionSummary,
    out_path: Path,
) -> Path:
    """Render a 4-panel PNG comparing neutral vs adjusted score distributions."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig = plt.figure(figsize=(13.5, 8.2), dpi=150, facecolor=_BG)
    gs = fig.add_gridspec(
        2, 2, left=0.04, right=0.96, top=0.87, bottom=0.05, wspace=0.14, hspace=0.18
    )

    fig.text(
        0.5,
        0.945,
        f"BOUSSOLE DE DISTRIBUTION DES SCORES — {adjusted.home_name} vs {adjusted.away_name}",
        color=_TEXT,
        fontsize=13,
        fontweight="bold",
        ha="center",
    )
    fig.text(
        0.5,
        0.912,
        f"Passe 1 : Neutre | Passe 2 : {adjusted.scenario_label}",
        color=_MUTED,
        fontsize=9.5,
        ha="center",
    )

    h_short = adjusted.home_name[:12]
    a_short = adjusted.away_name[:12]

    # Panel 1: 1re mi-temps
    ax1 = fig.add_subplot(gs[0, 0], facecolor=_CARD)
    ax1.set_xlim(0, 1)
    ax1.set_ylim(0, 1)
    ax1.axis("off")
    ax1.add_patch(patches.Rectangle((0, 0), 1, 1, fc=_CARD, ec=_BORDER, lw=1.2))
    ax1.text(0.04, 0.90, "1RE MI-TEMPS (ENTAME)", color=_HOME_C, fontsize=10.5, fontweight="bold")
    h1_line = (
        f"Attendu : {adjusted.exp_h1[0]:.2f} - {adjusted.exp_h1[1]:.2f}  |  "
        f"0-0 : {round(100 * adjusted.h1_zero_zero)}%  |  "
        f"2+ buts : {round(100 * adjusted.h1_over_1_5)}%"
    )
    ax1.text(0.04, 0.82, h1_line, color=_TEXT, fontsize=8.8)
    _draw_1x2_bar(ax1, 0.63, adjusted.h1_1x2, h_short, a_short)
    _draw_top_scores(ax1, 0.04, 0.52, "Top 5 Ajusté", adjusted.h1_top_scores, _HOME_C)
    _draw_top_scores(ax1, 0.52, 0.52, "Top 5 Neutre", neutral.h1_top_scores, _DRAW_C)

    # Panel 2: Match complet
    ax2 = fig.add_subplot(gs[0, 1], facecolor=_CARD)
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.axis("off")
    ax2.add_patch(patches.Rectangle((0, 0), 1, 1, fc=_CARD, ec=_BORDER, lw=1.2))
    ax2.text(0.04, 0.90, "MATCH COMPLET (90 MIN)", color=_ACCENT, fontsize=10.5, fontweight="bold")
    ft_line = (
        f"Attendu : {adjusted.exp_ft[0]:.2f} - {adjusted.exp_ft[1]:.2f}  |  "
        f"2 éq. marq. : {round(100 * adjusted.ft_btts)}%  |  "
        f"3+ buts : {round(100 * adjusted.ft_over_2_5)}%"
    )
    ax2.text(0.04, 0.82, ft_line, color=_TEXT, fontsize=8.8)
    _draw_1x2_bar(ax2, 0.63, adjusted.ft_1x2, h_short, a_short)
    _draw_top_scores(ax2, 0.04, 0.52, "Top 5 Ajusté", adjusted.ft_top_scores, _ACCENT)
    _draw_top_scores(ax2, 0.52, 0.52, "Top 5 Neutre", neutral.ft_top_scores, _DRAW_C)

    # Panel 3: Marginales 0 / 1 / 2 / 3+ buts par équipe
    ax3 = fig.add_subplot(gs[1, 0], facecolor=_CARD)
    ax3.set_xlim(0, 1)
    ax3.set_ylim(0, 1)
    ax3.axis("off")
    ax3.add_patch(patches.Rectangle((0, 0), 1, 1, fc=_CARD, ec=_BORDER, lw=1.2))
    ax3.text(
        0.04,
        0.90,
        "PROBABILITÉS PAR NOMBRE DE BUTS (AJUSTÉ)",
        color=_TEXT,
        fontsize=10,
        fontweight="bold",
    )
    buckets = ("0", "1", "2", "3+")
    for row_i, (lbl, probs, col) in enumerate(
        (
            (f"{h_short} (Fin)", adjusted.home_ft_probs, _HOME_C),
            (f"{a_short} (Fin)", adjusted.away_ft_probs, _AWAY_C),
            (f"{h_short} (1re MT)", adjusted.home_h1_probs, "#7DD3FC"),
            (f"{a_short} (1re MT)", adjusted.away_h1_probs, "#FDBA74"),
        )
    ):
        yy = 0.72 - row_i * 0.18
        ax3.text(0.04, yy + 0.03, lbl, color=_TEXT, fontsize=8.8, fontweight="bold")
        for bi, b in enumerate(buckets):
            val = probs.get(b, 0.0)
            bx = 0.34 + bi * 0.155
            ax3.add_patch(
                patches.Rectangle(
                    (bx, yy),
                    0.14,
                    0.11,
                    fc=col,
                    alpha=0.18 + 0.72 * min(1.0, val * 1.4),
                    ec=_BORDER,
                )
            )
            ax3.text(
                bx + 0.07,
                yy + 0.055,
                f"{b}: {round(100 * val)}%",
                color=_TEXT,
                fontsize=8.2,
                fontweight="bold",
                ha="center",
                va="center",
            )

    # Panel 4: Rythme inter-mi-temps
    ax4 = fig.add_subplot(gs[1, 1], facecolor=_CARD)
    ax4.set_xlim(0, 1)
    ax4.set_ylim(0, 1)
    ax4.axis("off")
    ax4.add_patch(patches.Rectangle((0, 0), 1, 1, fc=_CARD, ec=_BORDER, lw=1.2))
    ax4.text(
        0.04,
        0.90,
        "RYTHME INTER-MI-TEMPS & LISIBILITÉ",
        color=_TEXT,
        fontsize=10,
        fontweight="bold",
    )
    ax4.text(0.04, 0.80, f"1re MT : {adjusted.h1_readability}", color=_HOME_C, fontsize=8.5)
    ax4.text(0.04, 0.72, f"Rythme : {adjusted.rhythm_readability}", color=_ACCENT, fontsize=8.5)
    _draw_top_scores(ax4, 0.04, 0.56, "MT / Fin", adjusted.mt_fin_top, _HOME_C)
    _draw_top_scores(ax4, 0.52, 0.56, "1re / 2e MT séparées", adjusted.h1_h2_top, _AWAY_C)

    fig.savefig(out_path, dpi=150, facecolor=_BG)
    plt.close(fig)
    return out_path
