"""Regenere les 2 planches visuelles (boussole_scores + indice_niveau) depuis les records du pack.

Le CLI officiel (`match-visuals`) exige un cache FotMob API impossible a reconstituer ici
(API 401, cache non livre). Ce script reutilise exactement les memes fonctions du depot
(score_distribution, first_half_profile, score_distribution_visual, match_index_visual)
mais charge les records deja collectes dans `summary_*.json` du pack, SANS reseau.
Il imprime aussi la boussole texte regeneree pour la comparer a `boussoles_*.md` du pack.
"""

from __future__ import annotations

import dataclasses
import json
import sys
from pathlib import Path

from football_analysis.collectors.sport.first_half_profile import derive_first_half_profile
from football_analysis.collectors.sport.match_index_visual import (
    compute_match_index,
    render_match_index_png,
)
from football_analysis.collectors.sport.prematch_stats_extractor import MatchRecord
from football_analysis.collectors.sport.score_distribution import (
    ScenarioAdjustment,
    TeamHalfRates,
    compute_score_distribution,
    derive_halftime_feedback,
    format_distribution_markdown,
)
from football_analysis.collectors.sport.score_distribution_visual import (
    render_score_distribution_png,
)

FIELDS = {f.name for f in dataclasses.fields(MatchRecord)}


def build_records(raw: list[dict]) -> list[MatchRecord]:
    out = []
    for r in raw:
        data = {k: v for k, v in r.items() if k in FIELDS}
        if "goals_15m" in data and data["goals_15m"] is not None:
            data["goals_15m"] = tuple(tuple(p) for p in data["goals_15m"])
        for key in ("shots_15m", "chances_15m"):
            if data.get(key) is not None:
                data[key] = tuple(tuple(p) for p in data[key])
        out.append(MatchRecord(**data))
    return out


def avg_opt(vals):
    clean = [v for v in vals if v is not None]
    return (sum(clean) / len(clean)) if clean else None


def half_rates(name: str, recs: list[MatchRecord]) -> TeamHalfRates:
    n = max(1, len(recs))
    return TeamHalfRates(
        name=name,
        h1_gf=sum(r.h1_gf for r in recs) / n,
        h1_ga=sum(r.h1_ga for r in recs) / n,
        h2_gf=sum(r.h2_gf for r in recs) / n,
        h2_ga=sum(r.h2_ga for r in recs) / n,
        h1_xg_for=avg_opt([r.h1_xg_for for r in recs]),
        h1_xg_against=avg_opt([r.h1_xg_against for r in recs]),
        h2_xg_for=avg_opt([r.h2_xg_for for r in recs]),
        h2_xg_against=avg_opt([r.h2_xg_against for r in recs]),
    )


def main(summary_path: Path, out_dir: Path) -> int:
    data = json.loads(summary_path.read_text(encoding="utf-8"))
    prefix = data["prefix"]
    home_name, away_name = data["home"], data["away"]
    comp = data["competition"]
    h_recs = build_records(data["home_records"])
    a_recs = build_records(data["away_records"])

    hr_h = half_rates(home_name, [r for r in h_recs if r.is_home])
    hr_a = half_rates(away_name, [r for r in a_recs if not r.is_home])
    neutral = compute_score_distribution(hr_h, hr_a)
    fh = derive_first_half_profile(h_recs, a_recs)
    fb = derive_halftime_feedback(h_recs, a_recs)
    adjusted = compute_score_distribution(
        hr_h,
        hr_a,
        ScenarioAdjustment(
            label=f"Ajuste ({fh.home_regime} vs {fh.away_regime})",
            home_h1_mult=fh.home_h1_mult,
            away_h1_mult=fh.away_h1_mult,
            first_half_zero_mult=fh.zero_lock_mult,
            state_feedback=fb,
        ),
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    p_b = out_dir / f"{prefix}_06_boussole_scores.png"
    render_score_distribution_png(neutral, adjusted, p_b)

    idx = compute_match_index(home_name, away_name, comp, h_recs, a_recs, vitibet_entry=None)
    p_i = out_dir / f"{prefix}_07_indice_niveau.png"
    render_match_index_png(idx, p_i)

    print(f"== {prefix} : {p_b.name} + {p_i.name}")
    regen = format_distribution_markdown(neutral) + "\n" + format_distribution_markdown(adjusted)
    pack_md = (summary_path.parent / f"boussoles_{prefix}.md").read_text(encoding="utf-8")
    pack_core = pack_md.split("### Boussole Corners")[0]
    import re

    def nums(t: str) -> list[str]:
        return re.findall(r"\d+(?:\.\d+)?", t)

    if nums(pack_core) == nums(regen):
        print("PARITE NUMERIQUE OK : boussole regeneree identique au pack")
    else:
        print("PARITE NUMERIQUE DIFFERENTE : verifier a la main")
        print("pack :", " ".join(nums(pack_core)))
        print("regen:", " ".join(nums(regen)))
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]), Path(sys.argv[2])))
