"""Post-match prospective scorer for frozen U1-U5 predictions."""

from __future__ import annotations

import json
from pathlib import Path

from blind_anonymizer import serialize_dataclass

from football_analysis.engine1.config import Engine1Config
from football_analysis.engine1.evaluator import score_single_match, summarize_eval_rows
from football_analysis.engine1.fotmob_cache import CachedFotmobFetcher
from football_analysis.engine1.fotmob_extractors import extract_match_scores_and_npxg
from football_analysis.engine1.models import ScoreDistribution, SealedGroundTruth


def score_prospective_matches(
    root: Path,
    prospective_matches: tuple[tuple[str, str], ...],
) -> None:
    """Score frozen U1-U5 predictions after final whistles (live verification)."""
    cfg = Engine1Config()
    fetcher = CachedFotmobFetcher(root / "_raw_cache")
    rows = []
    for label, mid in prospective_matches:
        md = fetcher.get_json(
            f"/api/data/matchDetails?matchId={mid}", f"post_{mid}", bypass_cache=True
        )
        if not (md.get("general") or {}).get("finished"):
            print(f"PENDING {label} ({mid}) not finished yet")
            continue
        h_id = int((md.get("general") or {}).get("homeTeam", {}).get("id") or 0)
        gf, ga, npxg_f, npxg_a, _, ht_h, ht_a = extract_match_scores_and_npxg(md, h_id)
        truth = SealedGroundTruth(mid, gf, ga, ht_h, ht_a, npxg_f, npxg_a)
        p_raw = json.loads(
            (root / "predictions" / f"{label}_{mid}.json").read_text(encoding="utf-8")
        )["hybrid_v1_2"]
        d_raw = p_raw["distribution"]
        dist = ScoreDistribution(
            **{
                **d_raw,
                "top3_raw_scores": tuple(tuple(x) for x in d_raw["top3_raw_scores"]),
                "top3_ht_ft": tuple(tuple(x) for x in d_raw["top3_ht_ft"]),
            }
        )
        rows.append(
            score_single_match(
                label, dist, p_raw["lambda_home_1"], p_raw["lambda_away_1"], truth, cfg=cfg
            )
        )
    print(
        json.dumps(
            {"summary": summarize_eval_rows(rows), "rows": [serialize_dataclass(r) for r in rows]},
            indent=2,
        )
    )
