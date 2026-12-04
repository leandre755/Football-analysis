"""MatchIndexEngine level-gap calculator & PNG visualizer (Branch A only, zero odds/tips)."""

from __future__ import annotations

import html as _html
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

import matplotlib

matplotlib.use("Agg")
import matplotlib.patches as patches
import matplotlib.pyplot as plt

from football_analysis.collectors.sport.match_index_engine import (
    MatchIndexEngine,
    TeamStats,
)

if TYPE_CHECKING:
    from football_analysis.collectors.sport.prematch_stats_extractor import MatchRecord

_BG = "#0F172A"
_CARD = "#1E293B"
_BORDER = "#334155"
_TEXT = "#F8FAFC"
_MUTED = "#94A3B8"
_HOME_C = "#38BDF8"
_AWAY_C = "#FB923C"
_ACCENT = "#22C55E"


@dataclass(frozen=True)
class WindowStats:
    """Normalized per-match rates for one observation window."""

    matches: int
    gf_m: float
    ga_m: float
    pts_m: float


@dataclass(frozen=True)
class MatchIndexResult:
    """Pure sport level-gap index from MatchIndexEngine (`0` betting tip)."""

    home_name: str
    away_name: str
    competition: str
    is_valid: bool
    home_venue: WindowStats
    away_venue: WindowStats
    home_form: WindowStats
    away_form: WindowStats
    home_all: WindowStats
    away_all: WindowStats
    eg_venue: tuple[float, float]
    eg_form: tuple[float, float]
    eg_all: tuple[float, float]
    power_home: float
    form_diff: float
    g_home: float
    g_away: float
    index_val: float
    probs_1x2: tuple[int, int, int]
    source: str = "Modèle calibré (55/32/13)"


@dataclass(frozen=True)
class VitibetEntry:
    """Pure sport index & 1/X/2 probabilities scraped from vitibet.com (zero tips/odds)."""

    home: str
    away: str
    index_val: float
    probs_1x2: tuple[int, int, int]


_VITIBET_URL = "https://www.vitibet.com/index.php?clanek=quicktips&sekce=fotbal&lang=en"
_TEAM_RE = re.compile(r"livescore-team-name[^>]*>([^<]+)</span>")
_IDX_RE = re.compile(r"idx-val[^>]*>([^<]+)</div>")
_PCT_RE = re.compile(
    r"pct-item[^>]*>\s*<div[^>]*>[^<]*</div>\s*<div class=['\"]prob-val['\"][^>]*>([^<]+)</div>",
    re.S,
)


def _norm_team(name: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", " ", name.lower()).strip()
    for stop in ("fc", "afc", "cf", "sc", "united", "city", "hotspur", "club"):
        cleaned = re.sub(rf"\b{stop}\b", "", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def parse_vitibet_html(page: str) -> list[VitibetEntry]:
    """Parse pure sport INDEX & 1/X/2 from Vitibet HTML in O(N) time (zero tips/odds)."""
    entries: list[VitibetEntry] = []
    for chunk in page.split("livescore-match-teams-col")[1:]:
        block = chunk[:3000]
        teams = _TEAM_RE.findall(block)
        idx_m = _IDX_RE.search(block)
        pcts = _PCT_RE.findall(block)
        if len(teams) < 2 or not idx_m or len(pcts) < 3:
            continue
        try:
            idx_val = float(idx_m.group(1).strip())
            p1 = int(pcts[0].strip().rstrip("%"))
            px = int(pcts[1].strip().rstrip("%"))
            p2 = int(pcts[2].strip().rstrip("%"))
        except ValueError:
            continue
        entries.append(
            VitibetEntry(
                home=_html.unescape(teams[0]).strip(),
                away=_html.unescape(teams[1]).strip(),
                index_val=idx_val,
                probs_1x2=(p1, px, p2),
            )
        )
    return entries


def fetch_vitibet_entries(timeout: float = 15.0) -> list[VitibetEntry]:
    """Fetch pure sport INDEX & 1/X/2 from vitibet.com via IPv4 curl (returns [] if off)."""
    try:
        proc = subprocess.run(
            [
                "curl.exe",
                "-4",
                "-m",
                str(max(2, int(timeout))),
                "-sL",
                "-A",
                "Mozilla/5.0",
                _VITIBET_URL,
            ],
            capture_output=True,
            timeout=timeout + 2.0,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return []
    if proc.returncode != 0 or not proc.stdout:
        return []
    return parse_vitibet_html(proc.stdout.decode("utf-8", "ignore"))


def find_vitibet_entry(
    entries: list[VitibetEntry], home_name: str, away_name: str
) -> VitibetEntry | None:
    """Match a fixture against scraped Vitibet entries by normalized team names."""
    hn, an = _norm_team(home_name), _norm_team(away_name)
    for e in entries:
        eh, ea = _norm_team(e.home), _norm_team(e.away)
        if (hn in eh or eh in hn) and (an in ea or ea in an):
            return e
    return None


def _win_stats(recs: list[MatchRecord]) -> WindowStats:
    n = len(recs)
    if n == 0:
        return WindowStats(0, 0.0, 0.0, 0.0)
    gf = sum(r.gf for r in recs) / n
    ga = sum(r.ga for r in recs) / n
    pts = sum(3 if r.gf > r.ga else (1 if r.gf == r.ga else 0) for r in recs) / n
    return WindowStats(n, gf, ga, pts)


def _clamp(v: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, v))


def _to_team_stats(name: str, league: str, recs: list[MatchRecord]) -> TeamStats:
    def _agg(sub: list[MatchRecord]) -> tuple[int, int, int, int]:
        pts = sum(3 if r.gf > r.ga else (1 if r.gf == r.ga else 0) for r in sub)
        return len(sub), sum(r.gf for r in sub), sum(r.ga for r in sub), pts

    ap, agf, aga, apts = _agg(recs)
    hp, hgf, hga, hpts = _agg([r for r in recs if r.is_home])
    wp, wgf, wga, wpts = _agg([r for r in recs if not r.is_home])
    fp, fgf, fga, fpts = _agg(recs[-6:])
    return TeamStats(
        name=name,
        league=league,
        all_p=ap,
        all_gf=agf,
        all_ga=aga,
        all_pts=apts,
        home_p=hp,
        home_gf=hgf,
        home_ga=hga,
        home_pts=hpts,
        away_p=wp,
        away_gf=wgf,
        away_ga=wga,
        away_pts=wpts,
        form_p=fp,
        form_gf=fgf,
        form_ga=fga,
        form_pts=fpts,
    )


def compute_match_index(
    home_name: str,
    away_name: str,
    competition: str,
    home_recs: list[MatchRecord],
    away_recs: list[MatchRecord],
    vitibet_entry: VitibetEntry | None = None,
) -> MatchIndexResult:
    """Use vitibet.com directly when available, else fallback to MatchIndexEngine (55/32/13)."""
    hv = _win_stats([r for r in home_recs if r.is_home])
    av = _win_stats([r for r in away_recs if not r.is_home])
    hf, af = _win_stats(home_recs[-6:]), _win_stats(away_recs[-6:])
    ha, aa = _win_stats(home_recs), _win_stats(away_recs)

    eg_v = (0.5 * (hv.gf_m + av.ga_m), 0.5 * (av.gf_m + hv.ga_m))
    eg_f = (0.5 * (hf.gf_m + af.ga_m), 0.5 * (af.gf_m + hf.ga_m))
    eg_a = (0.5 * (ha.gf_m + aa.ga_m), 0.5 * (aa.gf_m + ha.ga_m))

    pred = MatchIndexEngine().compute_prediction(
        _to_team_stats(home_name, competition, home_recs),
        _to_team_stats(away_name, competition, away_recs),
    )
    index_val = vitibet_entry.index_val if vitibet_entry is not None else pred.index
    probs = (
        vitibet_entry.probs_1x2
        if vitibet_entry is not None
        else (
            pred.prob_home,
            pred.prob_draw,
            pred.prob_away,
        )
    )
    source = "vitibet.com (direct)" if vitibet_entry is not None else "Modèle calibré (55/32/13)"

    return MatchIndexResult(
        home_name=home_name,
        away_name=away_name,
        competition=competition,
        is_valid=pred.is_valid,
        home_venue=hv,
        away_venue=av,
        home_form=hf,
        away_form=af,
        home_all=ha,
        away_all=aa,
        eg_venue=eg_v,
        eg_form=eg_f,
        eg_all=eg_a,
        power_home=pred.power_home,
        form_diff=pred.form_diff,
        g_home=pred.expected_goals_home,
        g_away=pred.expected_goals_away,
        index_val=index_val,
        probs_1x2=probs,
        source=source,
    )


def render_match_index_png(res: MatchIndexResult, out_path: Path) -> Path:
    """Render clean PNG visual for the MatchIndexEngine level-gap index (zero tips)."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig = plt.figure(figsize=(12.5, 6.8), dpi=150, facecolor=_BG)
    ax = fig.add_axes([0.04, 0.05, 0.92, 0.88], facecolor=_BG)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(
        0.5,
        0.95,
        f"INDICE D'ÉCART DE NIVEAU — {res.home_name} vs {res.away_name} ({res.competition})",
        color=_TEXT,
        fontsize=12.5,
        fontweight="bold",
        ha="center",
    )
    status = (
        "Échantillon valide (>= 6 matchs / 3 terrain)" if res.is_valid else "Échantillon partiel"
    )
    ax.text(
        0.5,
        0.90,
        f"Repère sportif pur ({res.source} · Terrain 55% · Saison 32% · Forme 6m 13%) — {status}",
        color=_MUTED,
        fontsize=9,
        ha="center",
    )

    # Top KPI card & gauge
    ax.add_patch(patches.Rectangle((0.02, 0.58), 0.96, 0.27, fc=_CARD, ec=_BORDER, lw=1.2))
    idx_col = _HOME_C if res.index_val >= 0.35 else (_AWAY_C if res.index_val <= -0.35 else _MUTED)
    edge_txt = (
        f"Avantage {res.home_name} (+{res.g_home - res.g_away:.2f} but)"
        if res.index_val > 0.15
        else (
            f"Avantage {res.away_name} ({res.g_home - res.g_away:.2f} but)"
            if res.index_val < -0.15
            else "Équilibre parfait"
        )
    )
    ax.text(
        0.05, 0.78, f"INDICE : {res.index_val:+.2f}", color=idx_col, fontsize=15, fontweight="bold"
    )
    ax.text(0.32, 0.785, edge_txt, color=_TEXT, fontsize=11, fontweight="bold")
    summary_line = (
        f"Buts attendus (Modèle Index) : {res.g_home:.2f} - {res.g_away:.2f}  |  "
        f"Force terrain : {res.power_home:+.2f}  |  Écart forme 6m : {res.form_diff:+.2f}"
    )
    ax.text(0.05, 0.71, summary_line, color=_MUTED, fontsize=9.2)
    ax.text(
        0.95,
        0.785,
        f"1 / N / 2 : {res.probs_1x2[0]}% / {res.probs_1x2[1]}% / {res.probs_1x2[2]}%",
        color=_ACCENT,
        fontsize=10.5,
        fontweight="bold",
        ha="right",
    )

    # Gauge bar [-5.0, +5.0]
    gx, gw, gy, gh = 0.08, 0.84, 0.62, 0.045
    ax.add_patch(patches.Rectangle((gx, gy), gw / 2, gh, fc=_AWAY_C, alpha=0.25, ec=_BORDER))
    ax.add_patch(
        patches.Rectangle((gx + gw / 2, gy), gw / 2, gh, fc=_HOME_C, alpha=0.25, ec=_BORDER)
    )
    ax.plot([gx + gw / 2, gx + gw / 2], [gy - 0.01, gy + gh + 0.01], color=_TEXT, lw=1.2)
    pos = gx + gw * ((_clamp(res.index_val, -5.0, 5.0) + 5.0) / 10.0)
    ax.scatter([pos], [gy + gh / 2], s=140, color=idx_col, edgecolors=_TEXT, zorder=5)
    ax.text(gx, gy - 0.025, f"-5.0 ({res.away_name[:12]})", color=_AWAY_C, fontsize=8, ha="left")
    ax.text(gx + gw / 2, gy - 0.025, "0.0", color=_MUTED, fontsize=8, ha="center")
    ax.text(
        gx + gw, gy - 0.025, f"+5.0 ({res.home_name[:12]})", color=_HOME_C, fontsize=8, ha="right"
    )

    # 3 Windows breakdown
    ax.add_patch(patches.Rectangle((0.02, 0.04), 0.96, 0.49, fc=_CARD, ec=_BORDER, lw=1.2))
    headers = (
        "Fenêtre",
        f"{res.home_name[:14]} (Pts/m | Buts)",
        f"{res.away_name[:14]} (Pts/m | Buts)",
        "Buts croisés (EG)",
        "Écart Pts/m",
    )
    xs = (0.04, 0.25, 0.50, 0.74, 0.90)
    for xh, txt in zip(xs, headers, strict=True):
        ax.text(xh, 0.46, txt, color=_MUTED, fontsize=8.8, fontweight="bold")
    ax.plot([0.04, 0.96], [0.43, 0.43], color=_BORDER, lw=1.0)

    rows = (
        ("Terrain (55%)", res.home_venue, res.away_venue, res.eg_venue),
        ("Saison (32%)", res.home_all, res.away_all, res.eg_all),
        ("Forme 6m (13%)", res.home_form, res.away_form, res.eg_form),
    )
    for idx, (lbl, hw, aw, eg) in enumerate(rows):
        yy = 0.33 - idx * 0.115
        ax.text(xs[0], yy, lbl, color=_TEXT, fontsize=9.5, fontweight="bold")
        ax.text(
            xs[1],
            yy,
            f"{hw.pts_m:.2f} pts/m | {hw.gf_m:.2f}:{hw.ga_m:.2f} ({hw.matches}m)",
            color=_HOME_C,
            fontsize=9,
        )
        ax.text(
            xs[2],
            yy,
            f"{aw.pts_m:.2f} pts/m | {aw.gf_m:.2f}:{aw.ga_m:.2f} ({aw.matches}m)",
            color=_AWAY_C,
            fontsize=9,
        )
        ax.text(
            xs[3], yy, f"{eg[0]:.2f} - {eg[1]:.2f}", color=_TEXT, fontsize=9.2, fontweight="bold"
        )
        dp = hw.pts_m - aw.pts_m
        ax.text(
            xs[4],
            yy,
            f"{dp:+.2f}",
            color=_HOME_C if dp > 0 else (_AWAY_C if dp < 0 else _MUTED),
            fontsize=9.2,
            fontweight="bold",
        )

    fig.savefig(out_path, dpi=150, facecolor=_BG)
    plt.close(fig)
    return out_path
