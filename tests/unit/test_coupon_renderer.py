"""Unit tests for the 1xBet mobile coupon engine across all 10 bet types, states, and themes."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from PIL import Image

from football_analysis.collectors.market.coupon_math import BET_TYPE_ALIASES, normalize_bet_type
from football_analysis.collectors.market.coupon_models import (
    BetStatus,
    CouponBet,
    CouponSpec,
    MatchState,
    format_1xbet_odd,
    format_kickoff_1xbet,
)
from football_analysis.collectors.market.coupon_renderer import (
    render_coupon_from_json,
    render_coupon_png,
)


def _bet(
    home: str,
    away: str,
    odd: float,
    *,
    status: BetStatus = "accepte",
    state: MatchState = "not_started",
    note_b: float = 7.5,
    kickoff: str = "06.12.2026 (15:00)",
    block_label: str | None = None,
    score_main: str | None = None,
) -> CouponBet:
    return CouponBet(
        sport_competition="Football . Angleterre. Premier League",
        kickoff_utc=kickoff,
        home_team=home,
        away_team=away,
        selection_label="1X2. V1",
        odd=odd,
        note_b=note_b,
        match_state=state,
        score_main=score_main,
        status=status,
        block_label=block_label,
    )


def test_format_1xbet_odd_and_kickoff() -> None:
    assert format_1xbet_odd(12.707001) == "12.707"
    assert format_1xbet_odd(1.48) == "1.48"
    assert format_1xbet_odd(2.70) == "2.7"
    assert format_1xbet_odd(1.325) == "1.325"
    assert format_1xbet_odd(2.00) == "2.0"
    assert format_kickoff_1xbet("2026-12-06T17:30:00Z") == "06.12.2026 (17:30)"
    assert format_kickoff_1xbet("06.12.2026 (17:30)") == "06.12.2026 (17:30)"


def test_sorting_orders_by_note_b_desc_then_date_asc() -> None:
    bets = [
        _bet("Séville", "Málaga", 1.119, note_b=7.0, kickoff="07.12.2026 (20:00)"),
        _bet("Plymouth Parkway", "Barnet", 1.373, note_b=7.5, kickoff="06.12.2026 (17:30)"),
        _bet("Viborg", "SønderjyskE", 1.35, note_b=7.0, kickoff="07.12.2026 (18:00)"),
        _bet("Sarpsborg 08", "Brann", 1.305, note_b=7.5, kickoff="06.12.2026 (13:30)"),
    ]
    spec = CouponSpec(coupon_type="Coupon socle", created_at_utc="06.12.2026 (12:52)", bets=bets)
    assert [b.home_team for b in spec.ordered_bets()] == [
        "Sarpsborg 08",
        "Plymouth Parkway",
        "Viborg",
        "Séville",
    ]


def test_simple_and_combine_evaluation() -> None:
    single = CouponSpec(
        "Solo", "06.12.2026 (12:00)", [_bet("A", "B", 1.85, status="gagne", state="finished")]
    )
    assert single.evaluation.bet_type == "simple"
    assert single.ticket_kind_label == "Simple"
    assert single.evaluation.show_events_row is False
    assert single.evaluation.variants_count is None
    assert single.combined_odd == pytest.approx(1.85)
    assert single.resolved_status == "gagne"
    assert single.evaluation.net_profitable is True

    with pytest.raises(ValueError, match="Pari simple requires exactly 1 bet"):
        CouponSpec(
            "Solo",
            "06.12.2026 (12:00)",
            [_bet("A", "B", 1.5), _bet("C", "D", 1.6)],
            bet_type="simple",
        )

    comb_push = CouponSpec(
        "Petite cote",
        "06.12.2026 (12:00)",
        [
            _bet("A", "B", 1.8, status="rembourse", state="finished"),
            _bet("C", "D", 1.6, status="gagne", state="finished"),
        ],
        bet_type="combine",
    )
    assert comb_push.ticket_kind_label == "Combiné"
    assert comb_push.resolved_status == "gagne"
    assert comb_push.combined_odd == pytest.approx(1.6)


def test_systeme_settlement_and_profitability() -> None:
    # Système 2/3 with 2 wins at 1.80 and 1 loss -> wins (1.8*1.8)/3 = 1.08x (>1.0 profitable!)
    bets_2_of_3 = [
        _bet("A", "B", 1.8, status="gagne", state="finished"),
        _bet("C", "D", 1.8, status="gagne", state="finished"),
        _bet("E", "F", 1.8, status="perdu", state="finished"),
    ]
    spec_win = CouponSpec(
        "Grosse cote", "06.12.2026 (12:00)", bets_2_of_3, bet_type="systeme", system_k=2
    )
    ev = spec_win.evaluation
    assert ev.header_title == "Système 2/3"
    assert ev.variants_count == 3
    assert ev.status == "gagne"
    assert ev.display_odd == pytest.approx(1.08)
    assert ev.net_profitable is True

    # 2 losses in 2/3 -> Perdu (0.0)
    bets_1_of_3 = [
        bets_2_of_3[0],
        bets_2_of_3[2],
        _bet("G", "H", 1.8, status="perdu", state="finished"),
    ]
    spec_lost = CouponSpec(
        "Grosse cote", "06.12.2026 (12:00)", bets_1_of_3, bet_type="systeme", system_k=2
    )
    assert spec_lost.resolved_status == "perdu"
    assert spec_lost.combined_odd == pytest.approx(0.0)


def test_chaine_survival_partial_stake_and_bankruptcy() -> None:
    # 1xBet §4.4 Chain: starts at 1.0; M1 @1.5->1.5; M3 @1.6->2.1; M5 loses->1.1; M7 @1.5->1.6
    bets_survive = [
        _bet("M1", "M2", 1.5, status="gagne", note_b=8.5),
        _bet("M3", "M4", 1.6, status="gagne", note_b=8.0),
        _bet("M5", "M6", 1.4, status="perdu", note_b=7.5),
        _bet("M7", "M8", 1.5, status="gagne", note_b=7.0),
    ]
    spec_ok = CouponSpec("Coupon socle", "06.12.2026 (12:00)", bets_survive, bet_type="chaine")
    assert spec_ok.ticket_kind_label == "Chaîne"
    assert spec_ok.resolved_status == "gagne"
    assert spec_ok.combined_odd == pytest.approx(1.6)
    assert spec_ok.evaluation.net_profitable is True

    # Step 1 loses immediately -> account drops to 0.0 -> Perdu even if later legs win
    bets_dead = [
        _bet("M1", "M2", 1.5, status="perdu", note_b=8.5),
        _bet("M3", "M4", 2.0, status="gagne", note_b=8.0),
    ]
    spec_dead = CouponSpec("Coupon socle", "06.12.2026 (12:00)", bets_dead, bet_type="chaine")
    assert spec_dead.resolved_status == "perdu"
    assert spec_dead.combined_odd == pytest.approx(0.0)

    # Partial stake (< 1.0) on open leg: 1.4 win -> 1.4; loss -> 0.4; open @ 2.0 -> projected 0.8
    bets_partial = [
        _bet("M1", "M2", 1.4, status="gagne", note_b=8.5),
        _bet("M3", "M4", 1.5, status="perdu", note_b=8.0),
        _bet("M5", "M6", 2.0, status="accepte", note_b=7.5),
    ]
    spec_part = CouponSpec("Coupon socle", "06.12.2026 (12:00)", bets_partial, bet_type="chaine")
    assert spec_part.resolved_status == "accepte"
    assert spec_part.combined_odd == pytest.approx(0.8)


def test_pari_multiple_lobby_and_blocs() -> None:
    # Lobby @ 1.50 (wins) + 3 Blocs @ 1.60 in system 2/3 (2 win, 1 loses):
    # Lobby=1.50 * ((1.6*1.6)/3) = 1.50 * 0.853333 = 1.28x!
    bets = [
        _bet("B2", "X", 1.6, status="gagne", note_b=7.5, block_label="Bloc 2"),
        _bet("Pilier", "Y", 1.5, status="gagne", note_b=8.5, block_label="Lobby"),
        _bet("B1", "Z", 1.6, status="gagne", note_b=7.5, block_label="Bloc 1"),
        _bet("B3", "W", 1.6, status="perdu", note_b=7.0, block_label="Bloc 3"),
    ]
    spec = CouponSpec(
        "Petite cote", "06.12.2026 (12:00)", bets, bet_type="pari_multiple", system_k=2
    )
    ordered = spec.ordered_bets()
    assert [b.block_label for b in ordered] == ["Lobby", "Bloc 1", "Bloc 2", "Bloc 3"]
    assert spec.evaluation.variants_count == 3
    assert spec.resolved_status == "gagne"
    assert spec.combined_odd == pytest.approx(1.28)

    # If Lobby loses, entire Pari multiple loses even if all blocs win
    bets_lobby_lost = [
        _bet("Pilier", "Y", 1.5, status="perdu", note_b=8.5, block_label="Lobby"),
        _bet("B1", "Z", 1.6, status="gagne", note_b=7.5, block_label="Bloc 1"),
        _bet("B2", "X", 1.6, status="gagne", note_b=7.5, block_label="Bloc 2"),
    ]
    spec_lost = CouponSpec(
        "Petite cote", "06.12.2026 (12:00)", bets_lobby_lost, bet_type="pari_multiple", system_k=1
    )
    assert spec_lost.resolved_status == "perdu"


def test_conditionnel_anti_acc_chanceux_patent_simples_multi() -> None:
    # Conditional: Step 1 wins @ 2.0, reinvest 50% (banks 1.0); Step 2 loses -> returns 1.0
    cond = CouponSpec(
        "Petite cote",
        "06.12.2026 (12:00)",
        [
            _bet("A", "B", 2.0, status="gagne", note_b=8.0),
            _bet("C", "D", 1.8, status="perdu", note_b=7.5),
        ],
        bet_type="conditionnel",
        reinvest_fraction=0.5,
    )
    assert cond.resolved_status == "gagne"
    assert cond.combined_odd == pytest.approx(1.0)

    # Anti-Accumulateur: wins if >= 1 leg loses, loses if all legs win
    anti_win = CouponSpec(
        "Test Anti",
        "06.12.2026 (12:00)",
        [_bet("A", "B", 1.5, status="gagne"), _bet("C", "D", 1.8, status="perdu")],
        bet_type="anti_accumulateur",
    )
    assert anti_win.resolved_status == "gagne"
    anti_lose = CouponSpec(
        "Test Anti",
        "06.12.2026 (12:00)",
        [_bet("A", "B", 1.5, status="gagne"), _bet("C", "D", 1.8, status="gagne")],
        bet_type="anti_accumulateur",
    )
    assert anti_lose.resolved_status == "perdu"

    # Chanceux (§4.10): 3 legs -> 7 variants; 1 win @ 2.10 pays 0.30 ('gagne', net_profitable=False)
    lucky = CouponSpec(
        "Grosse cote",
        "06.12.2026 (12:00)",
        [
            _bet("A", "B", 2.1, status="gagne"),
            _bet("C", "D", 2.0, status="perdu"),
            _bet("E", "F", 2.0, status="perdu"),
        ],
        bet_type="chanceux",
    )
    assert lucky.evaluation.variants_count == 7
    assert lucky.resolved_status == "gagne"
    assert lucky.combined_odd == pytest.approx(0.3)
    assert lucky.evaluation.net_profitable is False

    # Patent (§4.11): 3 legs -> 4 variants (no singles!); 1 win = 'perdu', 2 wins @ 2.0 = 1.0
    pat_lose = CouponSpec(
        "Grosse cote",
        "06.12.2026 (12:00)",
        [
            _bet("A", "B", 2.0, status="gagne"),
            _bet("C", "D", 2.0, status="perdu"),
            _bet("E", "F", 2.0, status="perdu"),
        ],
        bet_type="patent",
    )
    assert pat_lose.evaluation.variants_count == 4
    assert pat_lose.resolved_status == "perdu"

    pat_win = CouponSpec(
        "Grosse cote",
        "06.12.2026 (12:00)",
        [
            _bet("A", "B", 2.0, status="gagne"),
            _bet("C", "D", 2.0, status="gagne"),
            _bet("E", "F", 2.0, status="perdu"),
        ],
        bet_type="patent",
    )
    assert pat_win.resolved_status == "gagne"
    assert pat_win.combined_odd == pytest.approx(1.0)

    # Simples (multi): 3 legs @ 1.80, 2 wins + 1 loss -> (1.8 + 1.8 + 0)/3 = 1.20x
    sm = CouponSpec(
        "Grosse cote",
        "06.12.2026 (12:00)",
        [
            _bet("A", "B", 1.8, status="gagne"),
            _bet("C", "D", 1.8, status="gagne"),
            _bet("E", "F", 1.8, status="perdu"),
        ],
        bet_type="simples_multi",
    )
    assert sm.evaluation.variants_count == 3
    assert sm.resolved_status == "gagne"
    assert sm.combined_odd == pytest.approx(1.2)
    assert sm.evaluation.net_profitable is True


def test_render_all_10_bet_types_without_bottom_clipping(tmp_path: Path) -> None:
    all_types = sorted(set(BET_TYPE_ALIASES.values()))
    assert len(all_types) == 10
    assert normalize_bet_type("Système", 4) == "systeme"
    assert normalize_bet_type("Chaîne", 5) == "chaine"

    base_three = [
        _bet(
            "Brentford",
            "Manchester City",
            1.85,
            status="gagne",
            state="finished",
            score_main="2 : 1",
            block_label="Lobby",
        ),
        _bet(
            "Barcelone",
            "Celta de Vigo",
            1.75,
            status="gagne",
            state="finished",
            score_main="1 : 0",
            block_label="Bloc 1",
        ),
        _bet(
            "Mansfield Town",
            "Stockport County",
            1.80,
            status="accepte",
            state="live",
            score_main="0 : 0",
            block_label="Bloc 2",
        ),
    ]
    for btype in all_types:
        bets = [base_three[0]] if btype == "simple" else base_three
        theme = "dark" if btype in ("systeme", "pari_multiple") else "light"
        spec_json = tmp_path / f"{btype}.json"
        spec_json.write_text(
            json.dumps(
                {
                    "coupon_type": f"Test {btype}",
                    "created_at_utc": "06.12.2026 (15:00)",
                    "bet_type": btype,
                    "theme": theme,
                    "bets": [
                        {
                            "sport_competition": b.sport_competition,
                            "kickoff_utc": b.kickoff_utc,
                            "home_team": b.home_team,
                            "away_team": b.away_team,
                            "selection_label": b.selection_label,
                            "odd": b.odd,
                            "match_state": b.match_state,
                            "score_main": b.score_main,
                            "status": b.status,
                            "block_label": b.block_label if btype == "pari_multiple" else None,
                        }
                        for b in bets
                    ],
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        out_png = tmp_path / f"{btype}.png"
        meta = render_coupon_from_json(
            spec_json, out_png, width_px=540, logo_cache_dir=tmp_path / "cache"
        )
        assert meta["bet_type"] == btype
        with Image.open(out_png) as img:
            assert img.size[0] == 540
            expected_bg = (10, 11, 13) if theme == "dark" else (236, 239, 244)
            assert img.getpixel((270, img.size[1] - 2)) == expected_bg

    # Direct call smoke test
    out_direct = render_coupon_png(
        CouponSpec("Solo", "06.12.2026 (15:00)", [base_three[0]]),
        tmp_path / "direct_solo.png",
        width_px=540,
        logo_cache_dir=tmp_path / "cache",
    )
    assert out_direct.exists()
