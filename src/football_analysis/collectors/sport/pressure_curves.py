"""Minute-by-minute Pressure (per team) and Intensity (global) curves exported as PNG.

Uses only observable on-pitch attacking facts (no sterile possession):
1. Territorial progression (Opta minute-by-minute momentum in opponent's third)
2. Offensive set-piece pressure (shots/actions from corners, free kicks, set pieces)
3. Shot peaks (shot on target / goal > shot off target > blocked shot)
4. Permanent numerical superiority (opponent red card multiplier)

All numeric weights are explicitly tagged as `hypothese_non_sourcee` and configurable.
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from football_analysis.collectors.core.http_client import fetch_url


@dataclass(frozen=True)
class PressureWeights:
    """Calibrated weights (`hypothese_non_sourcee`) for 5-min rolling curves.

    Equivalence scale (inside a 5-min window before smooth saturation):
    - 1 shot on target (18) ~= 2 off-target shots (9) ~= 3.6 blocked shots (5)
    - 1 goal / big box strike gets +4 bonus (22 total)
    - 1 set-piece shot (corner / free-kick) adds +7
    - Sustained territorial progression (momentum 30/min over 5 min * 0.18) ~= 22 (~39%)
    - Red card amplifies opponent's attacking waves by x1.25 permanently
    """

    territorial_scale: float = 0.18
    shot_on_target: float = 18.0
    shot_goal_bonus: float = 4.0
    shot_off_target: float = 9.0
    shot_blocked: float = 5.0
    set_piece_bonus: float = 7.0
    red_card_multiplier: float = 1.25
    window_minutes: int = 5
    pressure_saturation: float = 45.0
    intensity_saturation: float = 55.0


def _saturate(raw_val: float, scale: float) -> float:
    if raw_val <= 0.0:
        return 0.0
    return round(100.0 * (1.0 - math.exp(-raw_val / scale)), 1)


def _load_match(match_id: str | None, json_path: Path | None) -> dict[str, Any]:
    if json_path is not None:
        return json.loads(json_path.read_text(encoding="utf-8"))
    if not match_id:
        raise ValueError("Provide either --match-id or --json.")
    url = f"https://www.fotmob.com/api/data/matchDetails?matchId={match_id}"
    resp = fetch_url(url, timeout=20, retries=2)
    if resp.status_code != 200 or resp.gate is not None:
        raise RuntimeError(
            f"FotMob fetch failed ({match_id}): status={resp.status_code} gate={resp.gate}"
        )
    return resp.as_json()


def _extract_impulses(
    raw: dict[str, Any],
    home_id: Any,
    away_id: Any,
    max_min: int,
    weights: PressureWeights,
) -> tuple[list[float], list[float], list[dict[str, Any]], int | None, int | None]:
    content = raw.get("content") or {}
    mom_pts = ((content.get("momentum") or {}).get("main") or {}).get("data") or []
    shots = (content.get("shotmap") or {}).get("shots") or []
    events = ((content.get("matchFacts") or {}).get("events") or {}).get("events") or []

    imp_h = [0.0] * (max_min + 1)
    imp_a = [0.0] * (max_min + 1)

    for pt in mom_pts:
        m = pt.get("minute")
        v = pt.get("value")
        if isinstance(m, int) and 1 <= m <= max_min and isinstance(v, (int, float)):
            if v > 0:
                imp_h[m] += v * weights.territorial_scale
            elif v < 0:
                imp_a[m] += abs(v) * weights.territorial_scale

    set_piece_situations = {"FromCorner", "SetPiece", "FreeKick"}
    for sh in shots:
        m = sh.get("min")
        if not isinstance(m, int) or m < 1:
            continue
        m = min(m, max_min)
        is_goal = sh.get("eventType") == "Goal"
        if is_goal:
            val = weights.shot_on_target + weights.shot_goal_bonus
        elif sh.get("isOnTarget"):
            val = weights.shot_on_target
        elif sh.get("isBlocked"):
            val = weights.shot_blocked
        else:
            val = weights.shot_off_target
        if sh.get("situation") in set_piece_situations:
            val += weights.set_piece_bonus
        if sh.get("teamId") == home_id:
            imp_h[m] += val
        elif sh.get("teamId") == away_id:
            imp_a[m] += val

    goals: list[dict[str, Any]] = []
    red_h_min: int | None = None
    red_a_min: int | None = None
    for ev in events:
        et = ev.get("type")
        m_raw = ev.get("time")
        m = int(m_raw) if isinstance(m_raw, int) else None
        is_home = bool(ev.get("isHome"))
        if et == "Goal" and m is not None:
            goals.append(
                {
                    "minute": min(m, max_min),
                    "side": "home" if is_home else "away",
                    "player": (ev.get("player") or {}).get("name") or "",
                }
            )
        elif et == "Card" and "Red" in str(ev.get("card") or "") and m is not None:
            if is_home:
                red_h_min = m if red_h_min is None else min(red_h_min, m)
            else:
                red_a_min = m if red_a_min is None else min(red_a_min, m)

    return imp_h, imp_a, goals, red_h_min, red_a_min


def compute_curves(
    raw: dict[str, Any],
    weights: PressureWeights = PressureWeights(),
) -> dict[str, Any]:
    header = raw.get("header") or {}
    teams = header.get("teams") or [{}, {}]
    home_id, away_id = teams[0].get("id"), teams[1].get("id")
    home_name = teams[0].get("name") or "Domicile"
    away_name = teams[1].get("name") or "Extérieur"
    score_str = (header.get("status") or {}).get("scoreStr") or "?"

    content = raw.get("content") or {}
    mom_pts = ((content.get("momentum") or {}).get("main") or {}).get("data") or []
    shots = (content.get("shotmap") or {}).get("shots") or []
    max_min = min(
        105,
        max(
            [90]
            + [int(p.get("minute", 0)) for p in mom_pts if isinstance(p.get("minute"), int)]
            + [int(s.get("min", 0)) for s in shots if isinstance(s.get("min"), int)]
        ),
    )

    imp_h, imp_a, goals, red_h_min, red_a_min = _extract_impulses(
        raw, home_id, away_id, max_min, weights
    )

    w = weights.window_minutes
    p_home, p_away, intensity = [], [], []
    for m in range(1, max_min + 1):
        lo = max(1, m - w + 1)
        span = m - lo + 1
        s_h = sum(imp_h[t] * (0.6 + 0.4 * (t - lo + 1) / span) for t in range(lo, m + 1))
        s_a = sum(imp_a[t] * (0.6 + 0.4 * (t - lo + 1) / span) for t in range(lo, m + 1))
        if red_a_min is not None and m >= red_a_min:
            s_h *= weights.red_card_multiplier
        if red_h_min is not None and m >= red_h_min:
            s_a *= weights.red_card_multiplier
        p_home.append(_saturate(s_h, weights.pressure_saturation))
        p_away.append(_saturate(s_a, weights.pressure_saturation))
        intensity.append(_saturate(s_h + s_a, weights.intensity_saturation))

    def avg(xs: list[float]) -> float:
        return round(sum(xs) / len(xs), 1) if xs else 0.0

    slices = (
        ("1–15'", 0, 15),
        ("16–30'", 15, 30),
        ("31–45'", 30, 45),
        ("46–60'", 45, 60),
        ("61–75'", 60, 75),
        ("76–90+'", 75, len(p_home)),
    )
    blocks = [
        {
            "block": label,
            "home_pressure": avg(p_home[a:b]),
            "away_pressure": avg(p_away[a:b]),
            "intensity": avg(intensity[a:b]),
        }
        for label, a, b in slices
    ]

    return {
        "home_team": home_name,
        "away_team": away_name,
        "score": score_str,
        "minutes": max_min,
        "half_summary": {
            "1H": {
                "home": avg(p_home[:45]),
                "away": avg(p_away[:45]),
                "intensity": avg(intensity[:45]),
            },
            "2H": {
                "home": avg(p_home[45:]),
                "away": avg(p_away[45:]),
                "intensity": avg(intensity[45:]),
            },
        },
        "blocks_15m": blocks,
        "goals": goals,
        "red_cards": {"home_min": red_h_min, "away_min": red_a_min},
        "series": {"home_pressure": p_home, "away_pressure": p_away, "intensity": intensity},
    }


def _draw_ball_marker(ax: Any, x: float, y: float, color: str) -> None:
    """Draw a crisp soccer-ball icon directly on the curve (font-independent)."""
    ax.scatter(
        [x],
        [y],
        s=210,
        facecolor="#ffffff",
        edgecolor=color,
        linewidth=2.0,
        zorder=8,
    )
    ax.scatter(
        [x],
        [y],
        s=52,
        marker="p",
        facecolor=color,
        edgecolor=color,
        zorder=9,
    )


def render_png(res: dict[str, Any], out_path: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    mins = list(range(1, res["minutes"] + 1))
    s = res["series"]
    h1, h2 = res["half_summary"]["1H"], res["half_summary"]["2H"]
    home, away = res["home_team"], res["away_team"]

    bg = "#202225"
    panel_bg = "#26282c"
    grid_col = "#36393f"
    txt_col = "#e5e7eb"
    muted_col = "#9ca3af"
    home_col = "#38bdf8"
    away_col = "#ef4444"
    int_col = "#10b981"

    fig, (ax1, ax2) = plt.subplots(
        2,
        1,
        figsize=(11.5, 6.2),
        dpi=150,
        sharex=True,
        gridspec_kw={"height_ratios": [2.2, 1.1]},
    )
    fig.patch.set_facecolor(bg)

    # Top panel: Team Pressure curves (pure step lines, no fill)
    ax1.set_facecolor(panel_bg)
    ax1.step(mins, s["home_pressure"], where="mid", color=home_col, lw=1.8, label=home)
    ax1.step(mins, s["away_pressure"], where="mid", color=away_col, lw=1.8, label=away)
    ax1.axvline(45, color="#4b5563", ls="-", lw=1.0, zorder=2)

    # Goal soccer-ball icons directly on the scoring team's curve
    for g in res["goals"]:
        gm = max(1, min(res["minutes"], g["minute"]))
        col = home_col if g["side"] == "home" else away_col
        series = s["home_pressure"] if g["side"] == "home" else s["away_pressure"]
        gy = max(series[gm - 1], 8.0)
        _draw_ball_marker(ax1, gm, gy, col)

    # Compact red-card marker directly on the curve
    rc = res["red_cards"]
    for side_key, series_key in (
        ("home_min", "home_pressure"),
        ("away_min", "away_pressure"),
    ):
        rm = rc[side_key]
        if rm is not None:
            rm_c = max(1, min(res["minutes"], rm))
            ry = max(s[series_key][rm_c - 1], 10.0)
            ax1.scatter(
                [rm_c],
                [ry],
                s=110,
                marker="s",
                facecolor="#dc2626",
                edgecolor="#ffffff",
                linewidth=1.1,
                zorder=9,
            )

    ax1.set_ylim(0, 104)
    ax1.set_ylabel("Pression", color=txt_col, fontsize=9.5)
    ax1.tick_params(colors=muted_col, labelsize=9)
    ax1.grid(axis="x", color=grid_col, ls="--", lw=0.7)
    ax1.grid(axis="y", color=grid_col, ls=":", lw=0.5, alpha=0.6)
    for sp in ("top", "right"):
        ax1.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax1.spines[sp].set_color(grid_col)
    leg = ax1.legend(
        loc="lower center",
        bbox_to_anchor=(0.5, 1.01),
        ncol=2,
        frameon=False,
        fontsize=9.5,
    )
    for t in leg.get_texts():
        t.set_color(txt_col)

    # Bottom panel: Global Intensity curve (pure step line, no fill)
    ax2.set_facecolor(panel_bg)
    ax2.step(mins, s["intensity"], where="mid", color=int_col, lw=1.7, label="Intensité globale")
    ax2.axvline(45, color="#4b5563", ls="-", lw=1.0, zorder=2)
    ax2.set_ylim(0, 104)
    ax2.set_xlim(0, res["minutes"])
    ticks = list(range(0, res["minutes"] + 1, 10))
    ax2.set_xticks(ticks)
    ax2.set_xticklabels([f"{t}'" for t in ticks])
    ax2.set_ylabel("Intensité", color=txt_col, fontsize=9.5)
    ax2.tick_params(colors=muted_col, labelsize=9)
    ax2.grid(axis="x", color=grid_col, ls="--", lw=0.7)
    ax2.grid(axis="y", color=grid_col, ls=":", lw=0.5, alpha=0.6)
    for sp in ("top", "right"):
        ax2.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax2.spines[sp].set_color(grid_col)
    leg2 = ax2.legend(loc="upper left", frameon=False, fontsize=9)
    for t in leg2.get_texts():
        t.set_color(txt_col)

    fig.suptitle(
        f"{home} ({res['score']}) {away}  —  "
        f"1re MT : {h1['home']} / {h1['away']} (Int. {h1['intensity']})  |  "
        f"2e MT : {h2['home']} / {h2['away']} (Int. {h2['intensity']})",
        color=txt_col,
        fontsize=10.5,
        fontweight="bold",
        y=0.97,
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    fig.savefig(out_path, dpi=150, facecolor=bg)
    plt.close(fig)


def render_team_board_png(
    raw_matches: list[dict[str, Any]],
    team_id: int,
    out_path: Path,
    weights: PressureWeights = PressureWeights(),
) -> dict[str, Any]:
    """Render a stacked multi-match Pressure board for one team (always blue vs opponents red)."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    rows: list[dict[str, Any]] = []
    team_name = str(team_id)
    for raw in raw_matches:
        header = raw.get("header") or {}
        teams = header.get("teams") or [{}, {}]
        is_home = teams[0].get("id") == team_id
        if is_home:
            team_name = teams[0].get("name") or team_name
            opp_name = teams[1].get("name") or "Adversaire"
            venue = "Dom."
        else:
            team_name = teams[1].get("name") or team_name
            opp_name = teams[0].get("name") or "Adversaire"
            venue = "Ext."
        res = compute_curves(raw, weights=weights)
        s = res["series"]
        team_p = s["home_pressure"] if is_home else s["away_pressure"]
        opp_p = s["away_pressure"] if is_home else s["home_pressure"]
        h1, h2 = res["half_summary"]["1H"], res["half_summary"]["2H"]
        t1, o1 = (h1["home"], h1["away"]) if is_home else (h1["away"], h1["home"])
        t2, o2 = (h2["home"], h2["away"]) if is_home else (h2["away"], h2["home"])
        goals = [
            {"minute": g["minute"], "is_team": (g["side"] == "home") == is_home}
            for g in res["goals"]
        ]
        rc = res["red_cards"]
        red_team = rc["home_min"] if is_home else rc["away_min"]
        red_opp = rc["away_min"] if is_home else rc["home_min"]
        date_str = str((raw.get("general") or {}).get("matchTimeUTCDate") or "")[:10]
        rows.append(
            {
                "date": date_str,
                "venue": venue,
                "opp": opp_name,
                "score": res["score"],
                "minutes": res["minutes"],
                "team_p": team_p,
                "opp_p": opp_p,
                "t1": t1,
                "o1": o1,
                "t2": t2,
                "o2": o2,
                "goals": goals,
                "red_team": red_team,
                "red_opp": red_opp,
            }
        )

    bg, panel_bg, grid_col = "#202225", "#26282c", "#36393f"
    txt_col, muted_col = "#e5e7eb", "#9ca3af"
    team_col, opp_col = "#38bdf8", "#ef4444"

    n_rows = max(1, len(rows))
    fig, axes = plt.subplots(n_rows, 1, figsize=(11.5, 2.05 * n_rows + 1.0), dpi=150, sharex=True)
    if n_rows == 1:
        axes = [axes]
    fig.patch.set_facecolor(bg)

    max_x = max((r["minutes"] for r in rows), default=90)
    for ax, r in zip(axes, rows, strict=False):
        mins = list(range(1, r["minutes"] + 1))
        ax.set_facecolor(panel_bg)
        ax.step(mins, r["team_p"], where="mid", color=team_col, lw=1.7)
        ax.step(mins, r["opp_p"], where="mid", color=opp_col, lw=1.5, alpha=0.9)
        ax.axvline(45, color="#4b5563", ls="-", lw=0.9, zorder=2)

        for g in r["goals"]:
            gm = max(1, min(r["minutes"], g["minute"]))
            col = team_col if g["is_team"] else opp_col
            ser = r["team_p"] if g["is_team"] else r["opp_p"]
            _draw_ball_marker(ax, gm, max(ser[gm - 1], 10.0), col)

        for rm, ser in ((r["red_team"], r["team_p"]), (r["red_opp"], r["opp_p"])):
            if rm is not None:
                rm_c = max(1, min(r["minutes"], rm))
                ax.scatter(
                    [rm_c],
                    [max(ser[rm_c - 1], 10.0)],
                    s=85,
                    marker="s",
                    facecolor="#dc2626",
                    edgecolor="#ffffff",
                    linewidth=1.0,
                    zorder=9,
                )

        ax.set_ylim(0, 106)
        ax.set_yticks([0, 50, 100])
        ax.tick_params(colors=muted_col, labelsize=8.5)
        ax.grid(axis="x", color=grid_col, ls="--", lw=0.65)
        ax.grid(axis="y", color=grid_col, ls=":", lw=0.5, alpha=0.55)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
        for sp in ("left", "bottom"):
            ax.spines[sp].set_color(grid_col)
        ax.set_title(
            f"{r['date']}  |  {r['venue']} vs {r['opp']} ({r['score']})   —   "
            f"1re MT : {r['t1']} / {r['o1']}   |   2e MT : {r['t2']} / {r['o2']}",
            color=txt_col,
            fontsize=9.2,
            loc="left",
            pad=4,
        )

    axes[-1].set_xlim(0, max_x)
    ticks = list(range(0, max_x + 1, 10))
    axes[-1].set_xticks(ticks)
    axes[-1].set_xticklabels([f"{t}'" for t in ticks])

    fig.suptitle(
        f"Planche Pression — {team_name} (bleu) vs {len(rows)} derniers adversaires (rouge)",
        color=txt_col,
        fontsize=11,
        fontweight="bold",
        y=0.992,
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout(rect=(0, 0, 1, 0.965))
    fig.savefig(out_path, dpi=150, facecolor=bg)
    plt.close(fig)
    return {"team": team_name, "matches": len(rows), "out_png": str(out_path)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Courbes calibrées de Pression et d'Intensité exportées en PNG."
    )
    parser.add_argument("--match-id", help="Identifiant FotMob d'un match unique")
    parser.add_argument("--json", type=Path, help="Fichier JSON FotMob local d'un match unique")
    parser.add_argument("--team-id", type=int, help="ID FotMob de l'équipe (mode planche)")
    parser.add_argument(
        "--jsons",
        type=Path,
        nargs="+",
        help="Liste chronologique de fichiers JSON FotMob pour la planche multi-matchs",
    )
    parser.add_argument("--out-png", type=Path, help="Chemin de l'image PNG à générer")
    args = parser.parse_args(argv)

    if args.team_id and args.jsons:
        if not args.out_png:
            raise ValueError("--out-png is required in --team-id board mode.")
        raw_list = [json.loads(p.read_text(encoding="utf-8")) for p in args.jsons]
        info = render_team_board_png(raw_list, args.team_id, args.out_png)
        print(f"TEAM BOARD saved: {info['team']} ({info['matches']} matches) -> {info['out_png']}")
        return 0

    raw = _load_match(args.match_id, args.json)
    res = compute_curves(raw)
    h1, h2 = res["half_summary"]["1H"], res["half_summary"]["2H"]
    print(f"{res['home_team']} ({res['score']}) {res['away_team']}")
    print(
        f"  1H -> {res['home_team']}: {h1['home']} | {res['away_team']}: {h1['away']} "
        f"| Intensite: {h1['intensity']}"
    )
    print(
        f"  2H -> {res['home_team']}: {h2['home']} | {res['away_team']}: {h2['away']} "
        f"| Intensite: {h2['intensity']}"
    )
    for b in res["blocks_15m"]:
        print(
            f"  {b['block']:7s} | H={b['home_pressure']:5.1f} "
            f"| A={b['away_pressure']:5.1f} | Int={b['intensity']:5.1f}"
        )
    if args.out_png:
        render_png(res, args.out_png)
        print(f"PNG saved: {args.out_png}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
