"""Action 1b orchestrator: snapshot U1-U5 + P1-P5, freeze SHA-256, and evaluate."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Literal

from blind_anonymizer import build_blind_packet, load_bundle, serialize_dataclass
from score_prospective import score_prospective_matches

from football_analysis.engine1.config import Engine1Config
from football_analysis.engine1.evaluator import score_single_match, summarize_eval_rows
from football_analysis.engine1.fotmob_snapshot import build_pre_match_snapshot
from football_analysis.engine1.models import (
    CausalRoleAdjustment,
    FrozenMatchBundle,
    ScoreDistribution,
    SealedGroundTruth,
)
from football_analysis.engine1.power_calc import compute_naive_goals_baseline, predict_match_engine1
from football_analysis.engine1.report_renderer import render_engine1_report

ROOT = Path(__file__).resolve().parent

PROSPECTIVE_MATCHES: tuple[tuple[str, str], ...] = (
    ("U1", "6106253"),
    ("U2", "6106310"),
    ("U3", "6106235"),
    ("U4", "5803000"),
    ("U5", "5881238"),
)
RETROSPECTIVE_MATCHES: tuple[tuple[str, str], ...] = (
    ("P1", "5795515"),
    ("P2", "5868138"),
    ("P3", "5749755"),
    ("P4", "5881228"),
    ("P5", "5802993"),
)


def cmd_snapshot() -> None:
    """Fetch U1-U5 (prospective) first, then P1-P5 (retrospective), and export blind packets."""
    cfg = Engine1Config()
    bundles_dir, sealed_dir, blind_dir = (
        ROOT / "frozen_bundles",
        ROOT / "sealed",
        ROOT / "blind_packets",
    )
    for d in (bundles_dir, sealed_dir, blind_dir):
        d.mkdir(parents=True, exist_ok=True)
    ordered: list[tuple[Literal["retrospective_played", "prospective_unplayed"], str, str]] = []
    for u_item, p_item in zip(PROSPECTIVE_MATCHES, RETROSPECTIVE_MATCHES, strict=True):
        ordered.extend([("prospective_unplayed", *u_item), ("retrospective_played", *p_item)])

    sealed_truths: dict[str, Any] = {}
    fetched: dict[str, FrozenMatchBundle] = {}
    for mode, label, mid in sorted(
        ordered, key=lambda x: 0 if x[0] == "prospective_unplayed" else 1
    ):
        bundle, truth = build_pre_match_snapshot(mid, label, mode, ROOT / "_raw_cache", cfg)
        fetched[label] = bundle
        (bundles_dir / f"{label}_{mid}.json").write_text(
            json.dumps(serialize_dataclass(bundle), ensure_ascii=False, indent=2), encoding="utf-8"
        )
        if truth is not None:
            sealed_truths[label] = serialize_dataclass(truth)
        print(
            f"FROZEN {label} ({mid}) mode={mode} "
            f"started={bundle.started_at_freeze} frozen={bundle.frozen_at_utc}"
        )

    (sealed_dir / "p1_p5_ground_truth.json").write_text(
        json.dumps(sealed_truths, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    mappings = []
    for idx, (_, label, _) in enumerate(ordered, start=1):
        pkt, rev = build_blind_packet(fetched[label], f"M{idx:02d}")
        (blind_dir / f"packet_M{idx:02d}.json").write_text(
            json.dumps(pkt, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        mappings.append(rev)
    (sealed_dir / "packet_mapping.json").write_text(
        json.dumps(mappings, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"SNAPSHOT_COMPLETE: 10 bundles frozen, 10 blind packets written to {blind_dir}")


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _process_bundle(
    b_path: Path,
    roles_data: dict[str, Any],
    cfg: Engine1Config,
) -> tuple[FrozenMatchBundle, Any, Any, tuple[float, float, ScoreDistribution], list[str]]:
    bundle = load_bundle(json.loads(b_path.read_text(encoding="utf-8")))
    r_entry = roles_data.get(bundle.label) or {}
    h_caus = tuple(CausalRoleAdjustment(**c) for c in r_entry.get("home", []))
    a_caus = tuple(CausalRoleAdjustment(**c) for c in r_entry.get("away", []))
    pred_hyb = predict_match_engine1(
        bundle, home_causal=h_caus, away_causal=a_caus, causal_mode="hybrid_v1_2", cfg=cfg
    )
    pred_qnt = predict_match_engine1(bundle, causal_mode="quantitative_only", cfg=cfg)
    naive = compute_naive_goals_baseline(bundle, cfg)
    p_path = ROOT / "predictions" / f"{bundle.label}_{bundle.match_id}.json"
    p_path.write_text(
        json.dumps(
            {
                "hybrid_v1_2": serialize_dataclass(pred_hyb),
                "quantitative_only": serialize_dataclass(pred_qnt),
                "naive_baseline": {
                    "lambda_home": naive[0],
                    "lambda_away": naive[1],
                    "distribution": serialize_dataclass(naive[2]),
                },
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    b_sha = _sha256(b_path)
    rep_path = ROOT / "reports" / f"{bundle.label}_{bundle.match_id}.md"
    rep_path.write_text(render_engine1_report(bundle, pred_hyb, b_sha, cfg), encoding="utf-8")
    shas = (
        [
            f"{b_sha}  frozen_bundles/{b_path.name}",
            f"{_sha256(p_path)}  predictions/{p_path.name}",
            f"{_sha256(rep_path)}  reports/{rep_path.name}",
        ]
        if bundle.mode == "prospective_unplayed"
        else []
    )
    return bundle, pred_hyb, pred_qnt, naive, shas


def cmd_finalize() -> None:
    """Apply verified causal roles, render all 10 reports, write SHA256SUMS, and score P1-P5."""
    cfg = Engine1Config()
    for d in (ROOT / "predictions", ROOT / "reports"):
        d.mkdir(parents=True, exist_ok=True)
    roles_path = ROOT / "causal_roles_verified.json"
    roles_data = json.loads(roles_path.read_text(encoding="utf-8")) if roles_path.exists() else {}
    sealed = json.loads((ROOT / "sealed" / "p1_p5_ground_truth.json").read_text(encoding="utf-8"))

    hybrid_rows, quant_rows, naive_rows, sha_lines = [], [], [], []
    for b_path in sorted((ROOT / "frozen_bundles").glob("*.json")):
        bundle, pred_hyb, pred_qnt, naive, shas = _process_bundle(b_path, roles_data, cfg)
        sha_lines.extend(shas)
        if bundle.mode == "retrospective_played":
            truth = SealedGroundTruth(**sealed[bundle.label])
            lbl = bundle.label
            hybrid_rows.append(
                score_single_match(
                    lbl,
                    pred_hyb.distribution,
                    pred_hyb.lambda_home_1,
                    pred_hyb.lambda_away_1,
                    truth,
                    cfg=cfg,
                )
            )
            quant_rows.append(
                score_single_match(
                    lbl,
                    pred_qnt.distribution,
                    pred_qnt.lambda_home_1,
                    pred_qnt.lambda_away_1,
                    truth,
                    cfg=cfg,
                )
            )
            naive_rows.append(score_single_match(lbl, naive[2], naive[0], naive[1], truth, cfg=cfg))

    (ROOT / "SHA256SUMS.txt").write_text("\n".join(sha_lines) + "\n", encoding="utf-8")
    metrics = {
        "hybrid_v1_2": {
            "summary": summarize_eval_rows(hybrid_rows),
            "rows": [serialize_dataclass(r) for r in hybrid_rows],
        },
        "quantitative_only": {
            "summary": summarize_eval_rows(quant_rows),
            "rows": [serialize_dataclass(r) for r in quant_rows],
        },
        "naive_baseline": {
            "summary": summarize_eval_rows(naive_rows),
            "rows": [serialize_dataclass(r) for r in naive_rows],
        },
        "uniform_random": {"brier": 0.6667, "log_loss": 1.0986},
    }
    (ROOT / "p1_p5_metrics.json").write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps({k: v.get("summary", v) for k, v in metrics.items()}, indent=2))


def cmd_score_prospective() -> None:
    """Delegate post-match U1-U5 scoring to score_prospective module."""
    score_prospective_matches(ROOT, PROSPECTIVE_MATCHES)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("action", choices=("snapshot", "finalize", "score-prospective"))
    args = p.parse_args()
    {
        "snapshot": cmd_snapshot,
        "finalize": cmd_finalize,
        "score-prospective": cmd_score_prospective,
    }[args.action]()


if __name__ == "__main__":
    main()
