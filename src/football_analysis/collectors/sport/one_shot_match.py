"""One-shot match data & PNG visual orchestrator (Branch A strict, zero odds/tips)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from football_analysis.collectors.sport.club_environment import scrape_club_environment
from football_analysis.collectors.sport.corner_distribution import extract_corner_facts
from football_analysis.collectors.sport.local_press import scrape_local_press
from football_analysis.collectors.sport.match_index_visual import (
    compute_match_index,
    fetch_vitibet_entries,
    find_vitibet_entry,
    render_match_index_png,
)
from football_analysis.collectors.sport.passing_networks import generate_passing_networks
from football_analysis.collectors.sport.players_to_watch import generate_players_to_watch
from football_analysis.collectors.sport.prematch_stats_extractor import (
    MatchRecord,
    load_team_competition_records,
)
from football_analysis.collectors.sport.prematch_visuals import generate_prematch_visuals_triplet
from football_analysis.collectors.sport.pressure_curves import render_team_board_png
from football_analysis.collectors.sport.score_distribution import (
    ScenarioAdjustment,
    TeamHalfRates,
    compute_score_distribution,
    derive_first_half_profile,
    derive_halftime_feedback,
    format_distribution_markdown,
    render_score_distribution_png,
)


def _avg_opt(vals: list[float | None]) -> float | None:
    clean = [v for v in vals if v is not None]
    return (sum(clean) / len(clean)) if clean else None


def _build_half_rates(name: str, recs: list[MatchRecord]) -> TeamHalfRates:
    n = max(1, len(recs))
    return TeamHalfRates(
        name=name,
        h1_gf=sum(r.h1_gf for r in recs) / n,
        h1_ga=sum(r.h1_ga for r in recs) / n,
        h2_gf=sum(r.h2_gf for r in recs) / n,
        h2_ga=sum(r.h2_ga for r in recs) / n,
        h1_xg_for=_avg_opt([r.h1_xg_for for r in recs]),
        h1_xg_against=_avg_opt([r.h1_xg_against for r in recs]),
        h2_xg_for=_avg_opt([r.h2_xg_for for r in recs]),
        h2_xg_against=_avg_opt([r.h2_xg_against for r in recs]),
    )


def _load_raw_boards(
    recs: list[MatchRecord], cache_dir: Path, limit: int = 6
) -> list[dict[str, Any]]:
    raws: list[dict[str, Any]] = []
    for r in recs[-limit:]:
        p = cache_dir / f"match_{r.match_id}.json"
        if p.exists():
            raws.append(json.loads(p.read_text(encoding="utf-8")))
    return raws


def generate_boussole_and_index_visuals(
    home_id: int,
    away_id: int,
    cutoff_utc: str,
    out_dir: Path,
    prefix: str,
    competition_name: str | None = None,
    cache_dir: Path | None = None,
    use_vitibet: bool = True,
    md_out: Path | None = None,
) -> dict[str, Any]:
    """Generate 06_boussole_scores.png and 07_indice_niveau.png for one match."""
    out_dir.mkdir(parents=True, exist_ok=True)
    cdir = cache_dir or (out_dir / "_cache")
    h_name, comp, h_recs = load_team_competition_records(
        home_id, cutoff_utc, competition_name, cdir
    )
    a_name, _, a_recs = load_team_competition_records(
        away_id, cutoff_utc, comp or competition_name, cdir
    )

    hr_h = _build_half_rates(h_name, [r for r in h_recs if r.is_home])
    hr_a = _build_half_rates(a_name, [r for r in a_recs if not r.is_home])
    neutral = compute_score_distribution(hr_h, hr_a)
    fh = derive_first_half_profile(h_recs, a_recs)
    fb = derive_halftime_feedback(h_recs, a_recs)
    adjusted = compute_score_distribution(
        hr_h,
        hr_a,
        ScenarioAdjustment(
            label=f"Ajusté ({fh.home_regime} vs {fh.away_regime})",
            home_h1_mult=fh.home_h1_mult,
            away_h1_mult=fh.away_h1_mult,
            first_half_zero_mult=fh.zero_lock_mult,
            state_feedback=fb,
        ),
    )

    p_boussole = out_dir / f"{prefix}_06_boussole_scores.png"
    render_score_distribution_png(neutral, adjusted, p_boussole)

    if md_out is not None:
        md_out.parent.mkdir(parents=True, exist_ok=True)
        corners = extract_corner_facts(h_name, a_name, h_recs, a_recs)
        md_txt = format_distribution_markdown(neutral, adjusted) + "\n\n" + str(corners)
        md_out.write_text(md_txt, encoding="utf-8")

    ve = None
    if use_vitibet:
        ve = find_vitibet_entry(fetch_vitibet_entries(), h_name, a_name)
    idx_res = compute_match_index(h_name, a_name, comp, h_recs, a_recs, vitibet_entry=ve)
    p_index = out_dir / f"{prefix}_07_indice_niveau.png"
    render_match_index_png(idx_res, p_index)

    return {
        "home": h_name,
        "away": a_name,
        "competition": comp,
        "boussole_png": str(p_boussole),
        "index_png": str(p_index),
        "index_source": idx_res.source,
        "index_val": idx_res.index_val,
        "g_home": idx_res.g_home,
        "g_away": idx_res.g_away,
        "probs_1x2": list(idx_res.probs_1x2),
        "power_home": idx_res.power_home,
        "form_diff": idx_res.form_diff,
    }


def collect_match_one_shot(
    home_id: int,
    away_id: int,
    cutoff_utc: str,
    out_dir: Path,
    prefix: str,
    competition_name: str | None = None,
    league_slug: str = "premier-league",
    match_date: str | None = None,
    cache_dir: Path | None = None,
    use_vitibet: bool = True,
    skip_press: bool = False,
    skip_networks: bool = False,
) -> dict[str, Any]:
    """Collect all recoverable Branch A stats, press, weather and PNGs in one shot."""
    planches = out_dir / "planches"
    data_dir = out_dir / "data_prematch"
    cdir = cache_dir or (data_dir / "cache")
    planches.mkdir(parents=True, exist_ok=True)
    cdir.mkdir(parents=True, exist_ok=True)

    p1, p2, p3 = generate_prematch_visuals_triplet(
        home_id, away_id, cutoff_utc, planches, prefix, competition_name, cdir
    )
    vis = generate_boussole_and_index_visuals(
        home_id,
        away_id,
        cutoff_utc,
        planches,
        prefix,
        competition_name,
        cdir,
        use_vitibet=use_vitibet,
        md_out=data_dir / f"boussole_{prefix}.md",
    )
    h_name, comp, h_recs = load_team_competition_records(
        home_id, cutoff_utc, competition_name, cdir
    )
    a_name, _, a_recs = load_team_competition_records(away_id, cutoff_utc, comp, cdir)

    p4, p5 = (
        planches / f"{prefix}_04_pression_domicile.png",
        planches / f"{prefix}_05_pression_exterieur.png",
    )
    h_raws, a_raws = _load_raw_boards(h_recs, cdir), _load_raw_boards(a_recs, cdir)
    if h_raws:
        render_team_board_png(h_raws, home_id, p4)
    if a_raws:
        render_team_board_png(a_raws, away_id, p5)

    steps: dict[str, Any] = {
        "base_planches": [str(p1), str(p2), str(p3)],
        "pressure_boards": [str(p4) if h_raws else None, str(p5) if a_raws else None],
        "boussole_and_index": vis,
    }

    try:
        ptw = generate_players_to_watch(
            teams=[h_name, a_name],
            league=league_slug,
            output_dir=data_dir / "players_to_watch" / prefix,
            cache_dir=cdir,
            cutoff_utc=cutoff_utc,
            provider="auto",
        )
        steps["players_to_watch"] = {"status": "OK", "count": len(ptw.get("images", []))}
    except Exception as exc:  # noqa: BLE001
        steps["players_to_watch"] = {"status": "ERROR", "detail": str(exc)}

    if not skip_networks:
        try:
            nets = generate_passing_networks(
                [h_name, a_name],
                league_hint=comp,
                cutoff_utc=cutoff_utc,
                output_dir=planches / "passing_networks",
                cache_dir=cdir,
            )
            steps["passing_networks"] = {"status": "OK", "teams": nets}
        except Exception as exc:  # noqa: BLE001
            steps["passing_networks"] = {"status": "SKIPPED", "detail": str(exc)}

    if not skip_press:
        try:
            rep_lp = scrape_local_press(
                h_name,
                away_team_name=a_name,
                out_path=str(data_dir / "local_press" / f"{prefix}_press.xlsx"),
            )
            steps["local_press"] = {"status": rep_lp.status}
        except Exception as exc:  # noqa: BLE001
            steps["local_press"] = {"status": "ERROR", "detail": str(exc)}

    try:
        rep_env = scrape_club_environment(
            h_name,
            away_club_name=a_name,
            match_date=match_date or cutoff_utc[:10],
            out_path=str(data_dir / "env" / f"{prefix}_env.xlsx"),
        )
        steps["club_environment"] = {"status": rep_env.status}
    except Exception as exc:  # noqa: BLE001
        steps["club_environment"] = {"status": "ERROR", "detail": str(exc)}

    return {"match": f"{h_name} vs {a_name}", "competition": comp, "steps": steps}
