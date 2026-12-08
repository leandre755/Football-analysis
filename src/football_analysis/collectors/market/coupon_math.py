"""Official 1xBet settlement and return-multiplier rules for all 10 mobile bet types."""

from __future__ import annotations

import math
from dataclasses import dataclass
from itertools import combinations
from typing import TYPE_CHECKING, Literal

if TYPE_CHECKING:
    from football_analysis.collectors.market.coupon_models import BetStatus, CouponBet

BetType = Literal[
    "simple",
    "combine",
    "systeme",
    "chaine",
    "pari_multiple",
    "conditionnel",
    "anti_accumulateur",
    "chanceux",
    "patent",
    "simples_multi",
]

BET_TYPE_ALIASES: dict[str, BetType] = {
    "simple": "simple",
    "pari_simple": "simple",
    "pari simple": "simple",
    "combine": "combine",
    "combiné": "combine",
    "systeme": "systeme",
    "système": "systeme",
    "system": "systeme",
    "chaine": "chaine",
    "chaîne": "chaine",
    "chain": "chaine",
    "pari_multiple": "pari_multiple",
    "pari multiple": "pari_multiple",
    "multibet": "pari_multiple",
    "conditionnel": "conditionnel",
    "pari_conditionnel": "conditionnel",
    "pari conditionnel": "conditionnel",
    "anti_accumulateur": "anti_accumulateur",
    "anti-accumulateur": "anti_accumulateur",
    "anti_combine": "anti_accumulateur",
    "chanceux": "chanceux",
    "lucky": "chanceux",
    "patent": "patent",
    "simples_multi": "simples_multi",
    "simples (multi)": "simples_multi",
}


def normalize_bet_type(raw: str | None, n_bets: int) -> BetType:
    """Resolve user/JSON bet_type string (with French accents/aliases) into canonical BetType."""
    if raw is None or not raw.strip():
        return "simple" if n_bets == 1 else "combine"
    key = raw.strip().lower()
    if key not in BET_TYPE_ALIASES:
        valid = ", ".join(sorted(set(BET_TYPE_ALIASES.values())))
        raise ValueError(f"Unsupported 1xBet bet_type '{raw}'. Expected one of: {valid}")
    resolved = BET_TYPE_ALIASES[key]
    return "simple" if (resolved == "combine" and n_bets == 1) else resolved


@dataclass(frozen=True, slots=True)
class CouponEvaluation:
    """Computed 1xBet header metadata, return multiplier (per 1 unit total stake), and status."""

    bet_type: BetType
    header_title: str
    show_events_row: bool
    variants_count: int | None
    display_odd: float | None
    status: BetStatus
    net_profitable: bool | None


def _leg_factor(bet: CouponBet, *, assume_open_wins: bool) -> float:
    if bet.status == "perdu":
        return 0.0
    if bet.status == "rembourse":
        return 1.0
    if bet.status == "gagne":
        return float(bet.odd)
    return float(bet.odd) if assume_open_wins else 1.0


def _eval_k_combos(factors: list[float], k: int) -> tuple[int, float]:
    n = len(factors)
    combos = math.comb(n, k)
    if combos == 0:
        return (0, 0.0)
    total = sum(math.prod(factors[i] for i in idxs) for idxs in combinations(range(n), k))
    return (combos, total / combos)


def _eval_chain(bets: list[CouponBet]) -> tuple[float, BetStatus]:
    """1xBet §4.4 Chain: sequential chain account starting with 1.0 unit stake."""
    account = 1.0
    saw_open = False
    for bet in bets:
        st = bet.status
        if st == "accepte":
            saw_open = True
            st = "gagne"
        stake = min(1.0, account)
        account -= stake
        if st == "gagne":
            account += stake * float(bet.odd)
        elif st == "rembourse":
            account += stake
        if account <= 1e-9:
            return (0.0, "accepte" if saw_open else "perdu")
    if saw_open:
        return (account, "accepte")
    if all(b.status == "rembourse" for b in bets):
        return (1.0, "rembourse")
    return (account, "gagne")


def _eval_conditional(bets: list[CouponBet], reinvest_fraction: float) -> tuple[float, BetStatus]:
    """1xBet §4.8 Conditional: sequential steps staking reinvest_fraction of prior return."""
    banked = 0.0
    active_stake = 1.0
    saw_open = False
    last_idx = len(bets) - 1
    for idx, bet in enumerate(bets):
        st = bet.status
        if st == "accepte":
            saw_open = True
            st = "gagne"
        if st == "perdu":
            if saw_open:
                return (banked, "accepte")
            return (banked, "gagne" if banked > 1e-9 else "perdu")
        payout = active_stake * (1.0 if st == "rembourse" else float(bet.odd))
        if idx == last_idx:
            banked += payout
        else:
            next_stake = payout * reinvest_fraction
            banked += payout - next_stake
            active_stake = next_stake
    if saw_open:
        return (banked, "accepte")
    if all(b.status == "rembourse" for b in bets):
        return (1.0, "rembourse")
    return (banked, "gagne")


def _eval_multibet(bets: list[CouponBet], system_k: int | None) -> tuple[int, float, BetStatus]:
    """1xBet §4.7 Pari multiple: optional mandatory Lobby leg(s) × system across Blocs."""
    lobby = [b for b in bets if (b.block_label or "").strip().lower() == "lobby"]
    others = [b for b in bets if (b.block_label or "").strip().lower() != "lobby"]
    if not others:
        others, lobby = lobby, []

    blocks: list[list[CouponBet]] = []
    by_name: dict[str, list[CouponBet]] = {}
    for b in others:
        lbl = (b.block_label or "").strip()
        if not lbl:
            blocks.append([b])
        else:
            if lbl not in by_name:
                by_name[lbl] = []
                blocks.append(by_name[lbl])
            by_name[lbl].append(b)

    b_count = len(blocks)
    k = system_k if system_k is not None else (max(1, b_count - 1) if b_count >= 2 else 1)
    k = min(max(1, k), b_count)
    combos = math.comb(b_count, k)
    if any(b.status == "perdu" for b in lobby):
        return (combos, 0.0, "perdu")

    surviving = sum(1 for grp in blocks if not any(b.status == "perdu" for b in grp))
    if surviving < k:
        return (combos, 0.0, "perdu")

    has_open = any(b.status == "accepte" for b in bets)
    lobby_fac = math.prod(_leg_factor(b, assume_open_wins=has_open) for b in lobby)
    block_facs = [
        math.prod(_leg_factor(b, assume_open_wins=has_open) for b in grp) for grp in blocks
    ]
    _, sys_mult = _eval_k_combos(block_facs, k)
    final_mult = lobby_fac * sys_mult
    if has_open:
        return (combos, final_mult, "accepte")
    if all(b.status == "rembourse" for b in bets):
        return (combos, 1.0, "rembourse")
    return (combos, final_mult, "gagne")


def _finalize(
    bet_type: BetType,
    default_title: str,
    show_events: bool,
    variants: int | None,
    calc_odd: float,
    calc_status: BetStatus,
    *,
    odd_override: float | None,
    title_override: str | None,
    status_override: BetStatus | None,
) -> CouponEvaluation:
    st = status_override or calc_status
    odd_val = odd_override if odd_override is not None else calc_odd
    prof = None if st == "accepte" else (st == "gagne" and odd_val > 1.0)
    return CouponEvaluation(
        bet_type, title_override or default_title, show_events, variants, odd_val, st, prof
    )


def evaluate_coupon_math(
    bets: list[CouponBet],
    *,
    bet_type: BetType,
    system_k: int | None = None,
    reinvest_fraction: float = 1.0,
    odd_override: float | None = None,
    title_override: str | None = None,
    status_override: BetStatus | None = None,
) -> CouponEvaluation:
    """Evaluate exact 1xBet title, variants, display odd, and ticket status for all 10 bet types."""
    n = len(bets)
    statuses = [b.status for b in bets]
    has_open = any(s == "accepte" for s in statuses)
    all_push = all(s == "rembourse" for s in statuses)
    lost_n = sum(1 for s in statuses if s == "perdu")
    facs = [_leg_factor(b, assume_open_wins=has_open) for b in bets]
    kw = {
        "odd_override": odd_override,
        "title_override": title_override,
        "status_override": status_override,
    }

    if bet_type == "simple":
        b0 = bets[0]
        c_odd = 1.0 if b0.status == "rembourse" else float(b0.odd)
        return _finalize("simple", "Simple", False, None, c_odd, b0.status, **kw)

    if bet_type == "combine":
        prod = math.prod(1.0 if b.status == "rembourse" else float(b.odd) for b in bets)
        st: BetStatus = (
            "perdu"
            if lost_n > 0
            else ("accepte" if has_open else ("rembourse" if all_push else "gagne"))
        )
        return _finalize("combine", "Combiné", True, None, prod, st, **kw)

    if bet_type == "systeme":
        k = system_k if system_k is not None else max(2, n - 1)
        combos, mult = _eval_k_combos(facs, k)
        if n - lost_n < k:
            return _finalize("systeme", f"Système {k}/{n}", True, combos, 0.0, "perdu", **kw)
        st = "accepte" if has_open else ("rembourse" if all_push else "gagne")
        return _finalize("systeme", f"Système {k}/{n}", True, combos, mult, st, **kw)

    if bet_type == "chaine":
        mult, st = _eval_chain(bets)
        return _finalize("chaine", "Chaîne", True, None, mult, st, **kw)

    if bet_type == "pari_multiple":
        combos, mult, st = _eval_multibet(bets, system_k)
        return _finalize("pari_multiple", "Pari multiple", True, combos, mult, st, **kw)

    if bet_type == "conditionnel":
        mult, st = _eval_conditional(bets, reinvest_fraction)
        return _finalize("conditionnel", "Pari conditionnel", True, None, mult, st, **kw)

    if bet_type == "anti_accumulateur":
        acc = math.prod(1.0 if b.status == "rembourse" else float(b.odd) for b in bets)
        inv_fair = acc / max(1e-6, acc - 1.0)
        c_odd = 1.0 if all_push else max(1.01, 1.0 + (inv_fair - 1.0) * 0.93)
        st = (
            "gagne"
            if lost_n >= 1
            else ("accepte" if has_open else ("rembourse" if all_push else "perdu"))
        )
        return _finalize("anti_accumulateur", "Anti-Accumulateur", True, None, c_odd, st, **kw)

    if bet_type in ("chanceux", "patent"):
        is_pat = bet_type == "patent"
        combos = ((1 << n) - n - 1) if is_pat else ((1 << n) - 1)
        sum_ret = math.prod(1.0 + f for f in facs) - 1.0 - (sum(facs) if is_pat else 0.0)
        min_wins = 2 if is_pat else 1
        title = "Patent" if is_pat else "Chanceux"
        if n - lost_n < min_wins:
            return _finalize(bet_type, title, True, combos, 0.0, "perdu", **kw)
        st = "accepte" if has_open else ("rembourse" if all_push else "gagne")
        return _finalize(bet_type, title, True, combos, max(0.0, sum_ret / combos), st, **kw)

    mult = sum(facs) / n
    if lost_n == n:
        return _finalize("simples_multi", "Simples (multi)", True, n, 0.0, "perdu", **kw)
    st = "accepte" if has_open else ("rembourse" if all_push else "gagne")
    return _finalize("simples_multi", "Simples (multi)", True, n, mult, st, **kw)
