"""Mandatory 3-image PNG pre-match visual generator (Facts + Why, Home Stats, Away Stats).

Before writing any match analysis, agents must generate and visually inspect:
1. `<prefix>_01_faits_et_tendances.png`: Match, half-time, corner & card facts + `Pourquoi`.
2. `<prefix>_02_stats_domicile.png`: Home/Away/Total table (halves, distributions, corners).
3. `<prefix>_03_stats_exterieur.png`: Same table for the away team.
"""

from __future__ import annotations

import argparse
import textwrap
from pathlib import Path

import matplotlib
import matplotlib.patches as patches
import matplotlib.pyplot as plt

from football_analysis.collectors.sport.prematch_stats_extractor import (
    MatchRecord,
    extract_causal_facts,
    load_team_competition_records,
    summarize_split,
)

matplotlib.use("Agg")

_STATS_ROWS: list[tuple[str | None, str, str]] = [
    ("BILAN GÉNÉRAL (MÊME COMPÉTITION)", "", ""),
    (None, "Matchs joués", "n"),
    (None, "Victoires / Nuls / Défaites", "wdl"),
    (None, "Taux de Victoire", "win_pct"),
    (None, "Buts (Marqués : Encaissés)", "goals"),
    (None, "Moy. Marqués", "avg_gf"),
    (None, "Moy. Encaissés", "avg_ga"),
    (None, "Les Deux Équipes Marquent", "btts"),
    (None, "Cages Inviolées (0 encaissé)", "cs"),
    (None, "Sans Marquer (0 inscrit)", "fts"),
    ("CROISEMENT PAR MI-TEMPS (MARQUÉS & ENCAISSÉS)", "", ""),
    (None, "Bilan 1re MT pause (V - N - D)", "h1_wdl"),
    (None, "Score 0 - 0 à la pause", "h1_0_0"),
    (None, "1er but en 1re MT (M : E)", "h1_first_goal"),
    (None, "3 dern. 1res MT (M-3 → M-1)", "h1_last3"),
    (None, "Buts 1re Mi-Temps (M : E)", "h1_goals"),
    (None, "1re MT avec au moins 1 but", "h1_any"),
    (None, "1re MT — Marque / Encaisse", "h1_sc_conc"),
    (None, "Buts 2e Mi-Temps (M : E)", "h2_goals"),
    (None, "2e MT avec au moins 1 but", "h2_any"),
    (None, "2e MT — Marque / Encaisse", "h2_sc_conc"),
    ("DYNAMIQUE INTER-MI-TEMPS, TRANCHES DE 15 MIN & BANC", "", ""),
    (None, "Tirs pour (cadrés) 1re | 2e MT", "h1_h2_shots"),
    (None, "Tirs subis (cadrés) 1re | 2e MT", "h1_h2_shots_ag"),
    (None, "Buts attendus 1re | 2e MT (M:E)", "h1_h2_xg"),
    (None, "Grosses occ. 1re | 2e MT (M:E)", "h1_h2_bc"),
    (None, "Corners obtenus 1re / 2e MT", "h1_h2_cor"),
    (None, "Corners concédés 1re / 2e MT", "h1_h2_cor_ag"),
    (None, "Tirs moy. 1re MT (15 | 30 | 45+)", "shots_15m_h1"),
    (None, "Occ. franches 1re MT (15|30|45+)", "chances_15m_h1"),
    (None, "Tirs moy. 2e MT (60 | 75 | 90+)", "shots_15m_h2"),
    (None, "Occ. franches 2e MT (60|75|90+)", "chances_15m_h2"),
    (None, "Buts 1re MT 15' | 30' | 45+ (M:E)", "goals_15m_h1"),
    (None, "Buts 2e MT 60' | 75' | 90+ (M:E)", "goals_15m_h2"),
    (None, "2e MT si MÈNE à la pause", "h2_when_lead"),
    (None, "2e MT à 0 - 0 à la pause", "h2_when_0_0"),
    (None, "2e MT si NUL 1-1+ à la pause", "h2_when_sdraw"),
    (None, "2e MT si MENÉ à la pause", "h2_when_trail"),
    (None, "Corners 2e MT si MÈNE (M:E)", "cor_2h_when_lead"),
    (None, "Corners 2e MT à 0 - 0 (M:E)", "cor_2h_when_0_0"),
    (None, "Corners 2e MT si MENÉ (M:E)", "cor_2h_when_trail"),
    (None, "1er chgt (pauses) | Banc (M:E)", "bench_impact"),
    ("DISTRIBUTION DES BUTS DE L'ÉQUIPE (MARQUÉS)", "", ""),
    (None, "0 But marqué", "gf_0"),
    (None, "1 But marqué", "gf_1"),
    (None, "2 Buts marqués", "gf_2"),
    (None, "3 Buts marqués", "gf_3"),
    (None, "4+ Buts marqués", "gf_4p"),
    ("DISTRIBUTION DES BUTS ENCAISSÉS", "", ""),
    (None, "0 But encaissé", "ga_0"),
    (None, "1 But encaissé", "ga_1"),
    (None, "2 Buts encaissés", "ga_2"),
    (None, "3+ Buts encaissés", "ga_3p"),
    ("CORNERS, OCCASIONS, CARTONS & FAUTES (MOY./MATCH)", "", ""),
    (None, "Corners obtenus / concédés", "corners"),
    (None, "Grosses occasions créées / subies", "big_chances"),
    (None, "Cartons équipe (jaunes/m & rouges)", "cards"),
    (None, "Fautes commises / match", "fouls"),
]


def render_facts_png(
    home_name: str,
    away_name: str,
    comp_name: str,
    facts: list[dict[str, str]],
    out_png: Path,
) -> Path:
    """Render Image 1: `FAITS ET TENDANCES (+ LEUR POURQUOI)`."""
    fallback = {
        "team": home_name,
        "num": "0",
        "fact": "Aucune série extrême détectée",
        "why": "Pourquoi : échantillon équilibré.",
    }
    rows = facts[:14] if facts else [fallback]
    fig_h = max(3.4, 1.55 + 1.08 * len(rows))
    fig, ax = plt.subplots(figsize=(13.5, fig_h), dpi=150)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, len(rows) + 1.6)
    ax.axis("off")

    title = (
        f"FAITS, MI-TEMPS, CORNERS/CARTONS & LEUR POURQUOI — "
        f"{home_name} vs {away_name} ({comp_name})"
    )
    ax.text(1.8, len(rows) + 1.0, title, fontsize=12.0, fontweight="bold", color="#1E3A5F")
    ax.plot([1.8, 98.2], [len(rows) + 0.65, len(rows) + 0.65], color="#CBD5E1", lw=1.2)

    for idx, item in enumerate(rows):
        y = len(rows) - 0.35 - idx
        is_home_team = item["team"].startswith(home_name)
        badge_bg = "#E2E8F0" if is_home_team else "#FEF3C7"
        badge_fg = "#0F172A" if is_home_team else "#78350F"
        ax.add_patch(
            patches.FancyBboxPatch(
                (1.8, y - 0.42),
                27.2,
                0.84,
                boxstyle="round,pad=0.03,rounding_size=0.10",
                facecolor=badge_bg,
                edgecolor="none",
            )
        )
        ax.add_patch(
            patches.FancyBboxPatch(
                (29.6, y - 0.42),
                68.6,
                0.84,
                boxstyle="round,pad=0.03,rounding_size=0.10",
                facecolor="#F8FAFC",
                edgecolor="#E2E8F0",
                lw=0.7,
            )
        )
        team_wrapped = "\n".join(textwrap.wrap(item["team"], width=24)[:2])
        ax.text(
            15.4,
            y,
            team_wrapped,
            ha="center",
            va="center",
            fontsize=8.9,
            fontweight="bold",
            color=badge_fg,
        )
        ax.text(
            31.0,
            y + 0.20,
            item["num"],
            ha="left",
            va="center",
            fontsize=11.8,
            fontweight="bold",
            color="#0369A1",
        )
        ax.text(
            39.0,
            y + 0.20,
            item["fact"],
            ha="left",
            va="center",
            fontsize=9.4,
            fontweight="bold",
            color="#0F172A",
        )
        why_lines = "\n".join(textwrap.wrap(item["why"], width=102)[:2])
        ax.text(
            31.0,
            y - 0.16,
            why_lines,
            ha="left",
            va="center",
            fontsize=7.8,
            style="italic",
            color="#475569",
        )

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)
    return out_png


def render_team_stats_png(
    team_name: str,
    role_label: str,
    comp_name: str,
    recs: list[MatchRecord],
    out_png: Path,
) -> Path:
    """Render Image 2 or 3: `APERÇU DES STATISTIQUES (Domicile | Extérieur | Total)`."""
    home_s = summarize_split([r for r in recs if r.is_home])
    away_s = summarize_split([r for r in recs if not r.is_home])
    tot_s = summarize_split(recs)
    active_col = 1 if role_label == "DOMICILE" else 2
    venue_txt = "JOUE À DOMICILE" if active_col == 1 else "JOUE À L'EXTÉRIEUR"

    total_rows = len(_STATS_ROWS)
    fig_h = max(16.2, 0.37 * total_rows + 1.5)
    fig, ax = plt.subplots(figsize=(13.0, fig_h), dpi=150)
    fig.patch.set_facecolor("#F8FAFC")
    ax.set_facecolor("#F8FAFC")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, total_rows + 2.4)
    ax.axis("off")

    ax.text(
        2.5,
        total_rows + 1.65,
        f"APERÇU DES STATISTIQUES — {team_name.upper()} ({venue_txt} · {comp_name})",
        fontsize=11.6,
        fontweight="bold",
        color="#0B3B75",
    )
    headers = [
        ("STATISTIQUE", 3.5, "left"),
        ("DOMICILE", 50.5, "center"),
        ("EXTÉRIEUR", 69.5, "center"),
        ("TOTAL", 88.5, "center"),
    ]
    hy = total_rows + 0.75
    ax.add_patch(patches.Rectangle((2.0, hy - 0.42), 96.0, 0.85, facecolor="#E2E8F0"))
    for h_title, x_pos, align in headers:
        ax.text(
            x_pos,
            hy,
            h_title,
            ha=align,
            va="center",
            fontsize=9.2,
            fontweight="bold",
            color="#0B3B75",
        )

    for idx, (sec, label, key) in enumerate(_STATS_ROWS):
        y = total_rows - 0.25 - idx
        if sec is not None:
            ax.add_patch(
                patches.Rectangle(
                    (2.0, y - 0.42), 96.0, 0.82, facecolor="#EFF6FF", edgecolor="#CBD5E1", lw=0.5
                )
            )
            ax.text(
                3.5,
                y,
                sec,
                ha="left",
                va="center",
                fontsize=8.5,
                fontweight="bold",
                color="#1E40AF",
            )
            continue
        row_bg = "#FFFFFF" if idx % 2 == 0 else "#F8FAFC"
        ax.add_patch(
            patches.Rectangle(
                (2.0, y - 0.42), 96.0, 0.84, facecolor=row_bg, edgecolor="#E2E8F0", lw=0.4
            )
        )
        ax.add_patch(patches.Rectangle((79.0, y - 0.42), 19.0, 0.84, facecolor="#F1F5F9"))
        active_x = 41.0 if active_col == 1 else 60.0
        ax.add_patch(
            patches.Rectangle((active_x, y - 0.42), 19.0, 0.84, facecolor="#FEF9C3", alpha=0.55)
        )

        w1 = "bold" if active_col == 1 else "normal"
        w2 = "bold" if active_col == 2 else "normal"
        ax.text(
            3.5, y, label, ha="left", va="center", fontsize=8.6, fontweight="bold", color="#1E293B"
        )
        ax.text(
            50.5, y, home_s.get(key, "—"), ha="center", va="center", fontsize=8.7, fontweight=w1
        )
        ax.text(
            69.5, y, away_s.get(key, "—"), ha="center", va="center", fontsize=8.7, fontweight=w2
        )
        ax.text(
            88.5,
            y,
            tot_s.get(key, "—"),
            ha="center",
            va="center",
            fontsize=8.8,
            fontweight="bold",
            color="#0B3B75",
        )

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)
    return out_png


def _rank_key(item: dict[str, str]) -> float:
    num_s = item["num"].strip()
    if ":" in num_s:
        parts = num_s.split(":")
        try:
            a, b = float(parts[0]), float(parts[1])
            return abs(b - a) + max(a, b)
        except ValueError:
            return 0.0
    raw = num_s.replace("%", "").split("/")[0]
    try:
        val = float(raw)
        return val / 10.0 if "%" in num_s else val
    except ValueError:
        return 0.0


def generate_prematch_visuals_triplet(
    home_id: int,
    away_id: int,
    cutoff_utc: str,
    out_dir: Path,
    prefix: str,
    competition_name: str | None = None,
    cache_dir: Path | None = None,
) -> tuple[Path, Path, Path]:
    """Fetch `< cutoff_utc` same-competition matches and generate all `3` mandatory PNG sheets."""
    h_name, comp, h_recs = load_team_competition_records(
        home_id, cutoff_utc, competition_name, cache_dir
    )
    a_name, _, a_recs = load_team_competition_records(
        away_id, cutoff_utc, comp or competition_name, cache_dir
    )
    combined = sorted(
        extract_causal_facts(h_name, h_recs, venue_is_home=True)
        + extract_causal_facts(a_name, a_recs, venue_is_home=False),
        key=_rank_key,
        reverse=True,
    )
    p1 = render_facts_png(
        h_name, a_name, comp, combined, out_dir / f"{prefix}_01_faits_et_tendances.png"
    )
    p2 = render_team_stats_png(
        h_name, "DOMICILE", comp, h_recs, out_dir / f"{prefix}_02_stats_domicile.png"
    )
    p3 = render_team_stats_png(
        a_name, "EXTÉRIEUR", comp, a_recs, out_dir / f"{prefix}_03_stats_exterieur.png"
    )
    return p1, p2, p3


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Génère les 3 planches PNG pré-match obligatoires."
    )
    parser.add_argument("--home-id", type=int, required=True, help="ID FotMob équipe domicile")
    parser.add_argument("--away-id", type=int, required=True, help="ID FotMob équipe extérieur")
    parser.add_argument(
        "--cutoff-utc", required=True, help="Horodatage ISO UTC strict (< coup d'envoi)"
    )
    parser.add_argument("--out-dir", type=Path, required=True, help="Dossier de sortie des 3 PNG")
    parser.add_argument("--prefix", required=True, help="Préfixe des fichiers générés")
    parser.add_argument(
        "--competition", default=None, help="Nom exact de la compétition (optionnel)"
    )
    parser.add_argument("--cache-dir", type=Path, default=None, help="Cache JSON local optionnel")
    args = parser.parse_args(argv)
    p1, p2, p3 = generate_prematch_visuals_triplet(
        args.home_id,
        args.away_id,
        args.cutoff_utc,
        args.out_dir,
        args.prefix,
        args.competition,
        args.cache_dir,
    )
    print(f"GENERATED_3_PNGS: {p1} | {p2} | {p3}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
