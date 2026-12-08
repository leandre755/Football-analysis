"""Data contracts, sorting, status resolution, and odd formatting for 1xBet mobile coupons."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any, Literal

from football_analysis.collectors.market.coupon_math import (
    BetType,
    CouponEvaluation,
    evaluate_coupon_math,
    normalize_bet_type,
)

BetStatus = Literal["accepte", "gagne", "perdu", "rembourse"]
MatchState = Literal["not_started", "live", "finished"]
CouponTheme = Literal["light", "dark"]

STATUS_LABELS_FR: dict[BetStatus, str] = {
    "accepte": "Accepté",
    "gagne": "Gagné",
    "perdu": "Perdu",
    "rembourse": "Remboursé",
}


def format_1xbet_odd(value: float) -> str:
    """Format an odd with up to 3 decimals, trimming trailing zeros like 1xBet mobile UI."""
    rounded = round(float(value), 3)
    text = f"{rounded:.3f}".rstrip("0").rstrip(".")
    if "." not in text:
        return f"{text}.0"
    return text


def parse_kickoff_sort_key(kickoff_utc: str) -> tuple[int, str]:
    """Parse DD.MM.YYYY (HH:MM) or ISO-8601 into a comparable UTC timestamp."""
    raw = kickoff_utc.strip()
    for fmt in ("%d.%m.%Y (%H:%M)", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%d %H:%M"):
        try:
            dt = datetime.strptime(raw, fmt).replace(tzinfo=UTC)
            return (int(dt.timestamp()), raw)
        except ValueError:
            continue
    try:
        dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        return (int(dt.timestamp()), raw)
    except ValueError:
        return (2**31 - 1, raw)


def format_kickoff_1xbet(kickoff_utc: str) -> str:
    """Ensure kickoff string uses 1xBet mobile format 'DD.MM.YYYY (HH:MM)'."""
    raw = kickoff_utc.strip()
    for fmt in ("%d.%m.%Y (%H:%M)", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%d %H:%M"):
        try:
            dt = datetime.strptime(raw, fmt).replace(tzinfo=UTC)
            return dt.strftime("%d.%m.%Y (%H:%M)")
        except ValueError:
            continue
    try:
        dt = datetime.fromisoformat(raw.replace("Z", "+00:00")).astimezone(UTC)
        return dt.strftime("%d.%m.%Y (%H:%M)")
    except ValueError:
        return raw


@dataclass(frozen=True, slots=True)
class CouponBet:
    """Single event card inside a 1xBet mobile coupon."""

    sport_competition: str
    kickoff_utc: str
    home_team: str
    away_team: str
    selection_label: str
    odd: float
    note_b: float = 0.0
    selection_subtitle: str | None = None
    league_badge: str | None = None
    match_state: MatchState = "not_started"
    score_main: str | None = None
    score_periods: str | None = None
    status: BetStatus = "accepte"
    home_logo: str | None = None
    away_logo: str | None = None
    block_label: str | None = None

    def __post_init__(self) -> None:
        if self.odd <= 1.0:
            raise ValueError(
                f"Invalid bookmaker odd {self.odd} for {self.home_team} vs {self.away_team}"
            )
        if not self.home_team.strip() or not self.away_team.strip():
            raise ValueError("Both home_team and away_team must be non-empty.")
        if not self.selection_label.strip():
            raise ValueError("selection_label must be non-empty.")


@dataclass(frozen=True, slots=True)
class CouponSpec:
    """Full specification of a 1xBet-style coupon ticket across all 10 mobile bet types."""

    coupon_type: str
    created_at_utc: str
    bets: list[CouponBet] = field(default_factory=list)
    bet_type: BetType | None = None
    system_k: int | None = None
    reinvest_fraction: float = 1.0
    odd_override: float | None = None
    theme: CouponTheme = "light"
    sort_by_probability: bool = True
    ticket_kind_override: str | None = None
    status_override: BetStatus | None = None

    def __post_init__(self) -> None:
        if not self.coupon_type.strip():
            raise ValueError("coupon_type must be non-empty.")
        if not self.bets:
            raise ValueError("CouponSpec requires at least one bet.")
        resolved = normalize_bet_type(self.bet_type, len(self.bets))
        object.__setattr__(self, "bet_type", resolved)
        n = len(self.bets)
        if resolved == "simple" and n != 1:
            raise ValueError(f"Pari simple requires exactly 1 bet, got {n}.")
        if resolved != "simple" and n < 2:
            raise ValueError(f"Bet type '{resolved}' requires at least 2 bets, got {n}.")
        if resolved == "systeme":
            if n < 3:
                raise ValueError(f"Système requires at least 3 bets, got {n}.")
            if self.system_k is not None and not (2 <= self.system_k < n):
                raise ValueError(
                    f"Invalid system_k={self.system_k} for {n} bets (must be 2..{n - 1})."
                )
        if resolved == "chanceux" and not (2 <= n <= 8):
            raise ValueError(f"Chanceux requires 2 to 8 bets (1xBet §4.10), got {n}.")
        if resolved == "patent" and not (3 <= n <= 8):
            raise ValueError(f"Patent requires 3 to 8 bets (1xBet §4.11), got {n}.")
        if not (0.0 < self.reinvest_fraction <= 1.0):
            raise ValueError("reinvest_fraction must be in (0.0, 1.0].")

    def ordered_bets(self) -> list[CouponBet]:
        """Order bets from highest Note B to lowest, keeping Pari multiple blocks contiguous."""
        if not self.sort_by_probability:
            return list(self.bets)

        def _sort_key(item: tuple[int, CouponBet]) -> tuple[float, int, int]:
            return (
                -round(float(item[1].note_b), 4),
                parse_kickoff_sort_key(item[1].kickoff_utc)[0],
                item[0],
            )

        if any(b.block_label for b in self.bets):
            groups: list[tuple[tuple[int, int], str, list[tuple[int, CouponBet]]]] = []
            by_lbl: dict[str, list[tuple[int, CouponBet]]] = {}
            for idx, b in enumerate(self.bets):
                lbl = (b.block_label or "").strip()
                if not lbl:
                    groups.append(((2, idx), "", [(idx, b)]))
                elif lbl not in by_lbl:
                    by_lbl[lbl] = [(idx, b)]
                    low = lbl.lower()
                    digits = "".join(ch for ch in low if ch.isdigit())
                    prio = (0, 0) if low == "lobby" else (1, int(digits) if digits else 9999)
                    groups.append((prio, lbl, by_lbl[lbl]))
                else:
                    by_lbl[lbl].append((idx, b))
            for _, _, items in groups:
                items.sort(key=_sort_key)
            groups.sort(key=lambda g: (g[0], _sort_key(g[2][0])))
            return [b for _, _, items in groups for _, b in items]

        indexed = list(enumerate(self.bets))
        indexed.sort(key=_sort_key)
        return [bet for _, bet in indexed]

    @property
    def evaluation(self) -> CouponEvaluation:
        """Compute full 1xBet settlement and return metadata on the ordered coupon legs."""
        assert self.bet_type is not None
        return evaluate_coupon_math(
            self.ordered_bets(),
            bet_type=self.bet_type,
            system_k=self.system_k,
            reinvest_fraction=self.reinvest_fraction,
            odd_override=self.odd_override,
            title_override=self.ticket_kind_override,
            status_override=self.status_override,
        )

    @property
    def ticket_kind_label(self) -> str:
        """Return localized 1xBet ticket header title."""
        return self.evaluation.header_title

    @property
    def combined_odd(self) -> float:
        """Return ticket return multiplier / combined odd."""
        return self.evaluation.display_odd or 0.0

    @property
    def finished_count(self) -> int:
        """Count settled or finished events for 'K de N terminés'."""
        return sum(
            1
            for bet in self.bets
            if bet.match_state == "finished" or bet.status in ("gagne", "perdu", "rembourse")
        )

    @property
    def resolved_status(self) -> BetStatus:
        """Derive overall coupon status according to its 1xBet bet type."""
        return self.evaluation.status

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> CouponSpec:
        """Parse a CouponSpec from a JSON-compatible dictionary."""
        raw_bets = payload.get("bets")
        if not isinstance(raw_bets, list) or not raw_bets:
            raise ValueError("JSON payload must contain a non-empty 'bets' list.")
        bets = [
            CouponBet(
                sport_competition=str(b["sport_competition"]),
                kickoff_utc=str(b["kickoff_utc"]),
                home_team=str(b["home_team"]),
                away_team=str(b["away_team"]),
                selection_label=str(b["selection_label"]),
                odd=float(b["odd"]),
                note_b=float(b.get("note_b", 0.0)),
                selection_subtitle=b.get("selection_subtitle"),
                league_badge=b.get("league_badge"),
                match_state=b.get("match_state", "not_started"),
                score_main=b.get("score_main"),
                score_periods=b.get("score_periods"),
                status=b.get("status", "accepte"),
                home_logo=b.get("home_logo"),
                away_logo=b.get("away_logo"),
                block_label=b.get("block_label"),
            )
            for b in raw_bets
        ]
        sys_k = payload.get("system_k")
        odd_ov = payload.get("odd_override")
        return cls(
            coupon_type=str(payload["coupon_type"]),
            created_at_utc=str(payload["created_at_utc"]),
            bets=bets,
            bet_type=normalize_bet_type(payload.get("bet_type"), len(bets)),
            system_k=int(sys_k) if sys_k is not None else None,
            reinvest_fraction=float(payload.get("reinvest_fraction", 1.0)),
            odd_override=float(odd_ov) if odd_ov is not None else None,
            theme=payload.get("theme", "light"),
            sort_by_probability=bool(payload.get("sort_by_probability", True)),
            ticket_kind_override=payload.get("ticket_kind_override"),
            status_override=payload.get("status_override"),
        )
