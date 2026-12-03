"""Render Passing Networks PNG charts and Markdown sheets (per-match & 6-match average)."""

from __future__ import annotations

import argparse
import pathlib
import re
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.patches as patches
import matplotlib.pyplot as plt

from football_analysis.collectors.sport.passing_network_data import (
    collect_team_passing_networks,
)

_HOME_COLOR = "#0B7AC2"
_AWAY_COLOR = "#1E2B6B"


def _draw_pitch(ax: Any, side_net: dict[str, Any], accent: str) -> None:
    ax.set_xlim(-2, 102)
    ax.set_ylim(-2, 102)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(patches.Rectangle((0, 0), 100, 100, lw=1.2, ec="#CBD5E1", fc="#FFFFFF", zorder=1))
    ax.add_patch(patches.Rectangle((66.7, 0), 33.3, 100, lw=0, fc=accent, alpha=0.08, zorder=1))
    ax.plot([50, 50], [0, 100], color="#CBD5E1", lw=1.0, zorder=2)
    ax.add_patch(patches.Circle((50, 50), 9.15, lw=1.0, ec="#CBD5E1", fc="none", zorder=2))
    ax.add_patch(
        patches.Rectangle((0, 21.1), 16.5, 57.8, lw=1.0, ec="#CBD5E1", fc="none", zorder=2)
    )
    ax.add_patch(
        patches.Rectangle((83.5, 21.1), 16.5, 57.8, lw=1.0, ec="#CBD5E1", fc="none", zorder=2)
    )
    ax.add_patch(patches.Rectangle((0, 36.8), 5.5, 26.4, lw=1.0, ec="#CBD5E1", fc="none", zorder=2))
    ax.add_patch(
        patches.Rectangle((94.5, 36.8), 5.5, 26.4, lw=1.0, ec="#CBD5E1", fc="none", zorder=2)
    )

    f3 = side_net["final_third_pct"]
    for y_pos, key in ((86, "left"), (50, "center"), (14, "right")):
        ax.text(
            96.5,
            y_pos,
            f"{f3[key]}%",
            fontsize=8.5,
            color="#64748B",
            ha="right",
            va="center",
            fontweight="semibold",
            zorder=3,
        )

    pos_map = {n["name"]: (n["x"], n["y"]) for n in side_net["nodes"]}
    links = [lk for lk in side_net["links"] if lk["passes"] >= 2]
    max_p = max((lk["passes"] for lk in links), default=1)
    for lk in links[:28]:
        if lk["a"] not in pos_map or lk["b"] not in pos_map:
            continue
        x1, y1 = pos_map[lk["a"]]
        x2, y2 = pos_map[lk["b"]]
        ratio = lk["passes"] / max_p
        lw = 0.7 + 4.0 * ratio
        alpha = 0.20 + 0.65 * ratio
        ax.plot([x1, x2], [y1, y2], color="#1E293B", lw=lw, alpha=alpha, zorder=4)

    max_t = max((n["touches"] for n in side_net["nodes"]), default=1)
    for nd in side_net["nodes"]:
        size = 240 + 520 * (nd["touches"] / max_t)
        ax.scatter(
            nd["x"],
            nd["y"],
            s=size,
            color=accent,
            edgecolors="#FFFFFF",
            linewidths=1.5,
            zorder=5,
        )
        ax.text(
            nd["x"],
            nd["y"],
            str(nd["shirt"] or ""),
            color="#FFFFFF",
            fontsize=8,
            fontweight="bold",
            ha="center",
            va="center",
            zorder=6,
        )
        ax.text(
            nd["x"],
            max(nd["y"] - 5.2, 2.0),
            nd["short"],
            color="#0F172A",
            fontsize=7.5,
            ha="center",
            va="top",
            fontweight="semibold",
            zorder=6,
        )


def _draw_links_table(ax: Any, side_net: dict[str, Any], is_avg: bool) -> None:
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.text(0, 92, "Strongest links", fontsize=9, fontweight="bold", color="#334155")
    ax.text(72, 92, "Share", fontsize=9, fontweight="bold", color="#334155", ha="right")
    ax.text(
        98,
        92,
        "Passes/m" if is_avg else "Passes",
        fontsize=9,
        fontweight="bold",
        color="#334155",
        ha="right",
    )
    ax.plot([0, 100], [84, 84], color="#E2E8F0", lw=1.0)

    for idx, lk in enumerate(side_net["links"][:5]):
        y = 70 - idx * 16
        a_s = lk["a"].split()[-1]
        b_s = lk["b"].split()[-1]
        val = lk.get("passes_per_match", lk["passes"]) if is_avg else lk["passes"]
        ax.text(0, y, f"{a_s} ↔ {b_s}", fontsize=8.8, fontweight="semibold", color="#0F172A")
        ax.text(72, y, f"{lk['share_pct']:.1f}%", fontsize=8.8, color="#334155", ha="right")
        ax.text(98, y, f"{val}", fontsize=8.8, color="#0F172A", ha="right")
        ax.plot([0, 100], [y - 6, y - 6], color="#F1F5F9", lw=0.8)


def render_match_network_png(match_net: dict[str, Any], out_png: pathlib.Path) -> None:
    """Render a side-by-side Home vs Away passing network PNG for one match."""
    fig = plt.figure(figsize=(13, 8.2), facecolor="#FFFFFF")
    gs = fig.add_gridspec(2, 2, height_ratios=[3.2, 1.4], hspace=0.08, wspace=0.08)

    h, a = match_net["home"], match_net["away"]
    date_lbl = match_net["date_utc"][:10]
    fig.suptitle(
        f"Passing networks · {h['team']} {match_net['score']} {a['team']} ({date_lbl})",
        fontsize=13,
        fontweight="bold",
        color="#0F172A",
        y=0.97,
    )

    for col, (side_net, clr) in enumerate(((h, _HOME_COLOR), (a, _AWAY_COLOR))):
        ax_p = fig.add_subplot(gs[0, col])
        ax_p.set_title(
            f"{side_net['team']}  ({side_net['completed_passes']} passes"
            f" · {side_net['pass_pct']}%)",
            fontsize=10.5,
            fontweight="bold",
            color=clr,
            pad=6,
        )
        _draw_pitch(ax_p, side_net, clr)
        ax_t = fig.add_subplot(gs[1, col])
        _draw_links_table(ax_t, side_net, is_avg=False)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=150, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


def render_average_network_png(avg_net: dict[str, Any], out_png: pathlib.Path) -> None:
    """Render the N-match average passing network PNG for one team."""
    fig = plt.figure(figsize=(7.5, 8.2), facecolor="#FFFFFF")
    gs = fig.add_gridspec(2, 1, height_ratios=[3.2, 1.4], hspace=0.08)
    n_m = avg_net["matches_count"]
    fig.suptitle(
        f"Réseau moyen ({n_m} derniers matchs) · {avg_net['team']}",
        fontsize=12.5,
        fontweight="bold",
        color="#0F172A",
        y=0.97,
    )
    ax_p = fig.add_subplot(gs[0, 0])
    ax_p.set_title(
        f"{avg_net['completed_passes_avg']} passes réussies/match · {avg_net['pass_pct']}%",
        fontsize=10,
        color=_HOME_COLOR,
        fontweight="bold",
        pad=6,
    )
    _draw_pitch(ax_p, avg_net, _HOME_COLOR)
    ax_t = fig.add_subplot(gs[1, 0])
    _draw_links_table(ax_t, avg_net, is_avg=True)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=150, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


def write_match_network_md(match_net: dict[str, Any], out_md: pathlib.Path) -> None:
    """Write Markdown summary for a single match passing network."""
    h, a = match_net["home"], match_net["away"]
    lines = [
        (
            f"# Réseau de passes — {h['team']} {match_net['score']}"
            f" {a['team']} ({match_net['date_utc'][:10]})"
        ),
        "",
        f"**Compétition :** {match_net['competition']} | **Match ID :** `{match_net['match_id']}`",
        "",
    ]
    for s in (h, a):
        f3 = s["final_third_pct"]
        lines.extend(
            [
                (
                    f"## {s['team']} (`{s['completed_passes']}` passes réussies"
                    f" / `{s['attempted_passes']}`, `{s['pass_pct']}%`)"
                ),
                (
                    "- **Partage dernier tiers (Gauche / Axe / Droite) :**"
                    f" `{f3['left']}%` / `{f3['center']}%` / `{f3['right']}%`"
                ),
                "",
                "| Duo le plus actif | Part (%) | Passes |",
                "| :--- | ---: | ---: |",
            ]
        )
        for lk in s["links"][:10]:
            lines.append(f"| {lk['a']} ↔ {lk['b']} | {lk['share_pct']}% | {lk['passes']} |")
        lines.extend(
            [
                "",
                "| Joueur | N° | x moy. | y moy. | Ballons joués |",
                "| :--- | ---: | ---: | ---: | ---: |",
            ]
        )
        for nd in s["nodes"]:
            lines.append(
                f"| {nd['name']} | {nd['shirt']} | {nd['x']} | {nd['y']} | {nd['touches']} |"
            )
        lines.append("")
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n".join(lines), encoding="utf-8")


def write_average_network_md(avg_net: dict[str, Any], out_md: pathlib.Path) -> None:
    """Write Markdown summary for the N-match average passing network."""
    f3 = avg_net["final_third_pct"]
    lines = [
        f"# Réseau de passes moyen ({avg_net['matches_count']} matchs) — {avg_net['team']}",
        "",
        (
            f"- **Moyenne passes réussies / match :**"
            f" `{avg_net['completed_passes_avg']}` (`{avg_net['pass_pct']}%` de réussite)"
        ),
        (
            "- **Partage dernier tiers (Gauche / Axe / Droite) :**"
            f" `{f3['left']}%` / `{f3['center']}%` / `{f3['right']}%`"
        ),
        "",
        "## Circuits les plus fréquents (Top 10)",
        "| Duo | Part (%) | Passes totales | Passes / match |",
        "| :--- | ---: | ---: | ---: |",
    ]
    for lk in avg_net["links"][:10]:
        lines.append(
            f"| {lk['a']} ↔ {lk['b']} | {lk['share_pct']}% | {lk['passes']}"
            f" | {lk['passes_per_match']} |"
        )
    lines.extend(
        [
            "",
            "## Positions moyennes des joueurs principaux",
            "| Joueur | N° | Matchs | x moy. | y moy. | Ballons / match |",
            "| :--- | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for nd in avg_net["nodes"]:
        lines.append(
            f"| {nd['name']} | {nd['shirt']} | {nd['apps']}"
            f" | {nd['x']} | {nd['y']} | {nd['touches']} |"
        )
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n".join(lines), encoding="utf-8")


def generate_passing_networks(
    teams: list[str],
    *,
    league_hint: str | None = None,
    cutoff_utc: str | None = None,
    last_n: int = 5,
    avg_n: int = 6,
    output_dir: pathlib.Path,
    cache_dir: pathlib.Path,
) -> list[dict[str, Any]]:
    """Generate per-match PNG+MD (last_n) and average PNG+MD (avg_n) for each team."""
    summaries: list[dict[str, Any]] = []
    for team_q in teams:
        t_name, match_nets, avg_net = collect_team_passing_networks(
            team_q, league_hint=league_hint, cutoff_utc=cutoff_utc, avg_n=avg_n, cache_dir=cache_dir
        )
        t_slug = re.sub(r"[^a-z0-9]+", "_", t_name.lower()).strip("_")
        t_dir = output_dir / t_slug
        for idx, mn in enumerate(reversed(match_nets[-last_n:]), start=1):
            stem = f"M-{idx}_{mn['match_id']}"
            render_match_network_png(mn, t_dir / f"{stem}.png")
            write_match_network_md(mn, t_dir / f"{stem}.md")
        render_average_network_png(avg_net, t_dir / f"moyenne_{avg_n}_matchs.png")
        write_average_network_md(avg_net, t_dir / f"moyenne_{avg_n}_matchs.md")
        summaries.append({"team": t_name, "matches": len(match_nets), "dir": str(t_dir)})
    return summaries


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Opta F24 Passing Networks PNG + MD.")
    parser.add_argument("--teams", nargs="+", required=True, help="One or more team names.")
    parser.add_argument("--league", default=None, help="Competition name filter.")
    parser.add_argument("--last-n", type=int, default=5, help="Per-match networks count.")
    parser.add_argument("--avg-n", type=int, default=6, help="Average network window.")
    parser.add_argument("--cutoff-utc", default=None, help="Double-Blind UTC cutoff.")
    parser.add_argument("--output-dir", required=True, type=pathlib.Path)
    parser.add_argument("--cache-dir", required=True, type=pathlib.Path)
    args = parser.parse_args()
    res = generate_passing_networks(
        args.teams,
        league_hint=args.league,
        cutoff_utc=args.cutoff_utc,
        last_n=args.last_n,
        avg_n=args.avg_n,
        output_dir=args.output_dir,
        cache_dir=args.cache_dir,
    )
    for item in res:
        print(f"[OK] {item['team']} ({item['matches']} matchs) -> {item['dir']}")


if __name__ == "__main__":
    main()
