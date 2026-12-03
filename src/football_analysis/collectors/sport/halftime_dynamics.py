"""Per-match parser for `1re`/`2e` mi-temps stats, `6` × `15`-min bands (`shotmap`) & bench subs.

Extracts strictly pre-kickoff facts from FotMob match JSON without extra network requests:
1. `FirstHalf` vs `SecondHalf` content (expected goals, big chances, shots, on target, corners).
2. `6` × `15`-minute bands (`1-15'`, `16-30'`, `31-45+'`, `46-60'`, `61-75'`, `76-90+'`) for goals,
   total shots, and high-danger chances (`>= 0.25` expected) from `shotmap` + `events`.
3. Substitution timing (`1er` tactical sub `>= 45'`, halftime subs `45-46'`, bench goals `swap[0]`).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

SixBands = tuple[
    tuple[int, int],
    tuple[int, int],
    tuple[int, int],
    tuple[int, int],
    tuple[int, int],
    tuple[int, int],
]
ZERO_SIX_BANDS: SixBands = ((0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0))


@dataclass(frozen=True)
class HalfPeriodParsed:
    """Per-match `1re` vs `2e` mi-temps metrics, `6` × `15`-min bands, and bench impact."""

    h1_xg_for: float | None = None
    h1_xg_against: float | None = None
    h2_xg_for: float | None = None
    h2_xg_against: float | None = None
    h1_bc_for: int | None = None
    h1_bc_against: int | None = None
    h2_bc_for: int | None = None
    h2_bc_against: int | None = None
    h1_shots_for: int | None = None
    h1_shots_against: int | None = None
    h2_shots_for: int | None = None
    h2_shots_against: int | None = None
    h1_sot_for: int | None = None
    h1_sot_against: int | None = None
    h2_sot_for: int | None = None
    h2_sot_against: int | None = None
    h1_cor_for: int | None = None
    h1_cor_against: int | None = None
    h2_cor_for: int | None = None
    h2_cor_against: int | None = None
    goals_15m: SixBands = ZERO_SIX_BANDS
    shots_15m: SixBands | None = None
    chances_15m: SixBands | None = None
    h1_first_goal: int = 0
    first_tactical_sub_min: int | None = None
    halftime_subs: int = 0
    bench_gf: int = 0
    bench_ga: int = 0


def _to_float(val: Any) -> float | None:
    if val is None or val == "":
        return None
    try:
        return float(str(val).strip())
    except (TypeError, ValueError):
        return None


def _to_int(val: Any) -> int | None:
    flt = _to_float(val)
    return int(flt) if flt is not None else None


def _band_index(in_2h: bool, minute: int) -> int:
    if not in_2h:
        return 0 if minute <= 15 else (1 if minute <= 30 else 2)
    return 3 if minute <= 60 else (4 if minute <= 75 else 5)


def _to_six_bands(rows: list[list[int]]) -> SixBands:
    return (
        (rows[0][0], rows[0][1]),
        (rows[1][0], rows[1][1]),
        (rows[2][0], rows[2][1]),
        (rows[3][0], rows[3][1]),
        (rows[4][0], rows[4][1]),
        (rows[5][0], rows[5][1]),
    )


def _period_map(periods: dict[str, Any], period_key: str) -> dict[str, list[Any]]:
    out: dict[str, list[Any]] = {}
    p_obj = periods.get(period_key) or {}
    for grp in p_obj.get("stats") or []:
        for it in grp.get("stats") or []:
            st = it.get("stats")
            if (
                it.get("key")
                and isinstance(st, list)
                and len(st) == 2
                and (st[0] is not None or st[1] is not None)
            ):
                out[str(it["key"])] = st
    return out


def _pair_float(
    smap: dict[str, list[Any]], key: str, is_home: bool
) -> tuple[float | None, float | None]:
    arr = smap.get(key)
    if not arr:
        return None, None
    v0, v1 = _to_float(arr[0]), _to_float(arr[1])
    return (v0, v1) if is_home else (v1, v0)


def _pair_int(smap: dict[str, list[Any]], key: str, is_home: bool) -> tuple[int | None, int | None]:
    arr = smap.get(key)
    if not arr:
        return None, None
    v0, v1 = _to_int(arr[0]), _to_int(arr[1])
    return (v0, v1) if is_home else (v1, v0)


def _parse_shotmap_15m(
    raw: dict[str, Any], team_id: int
) -> tuple[SixBands | None, SixBands | None]:
    shotmap = (raw.get("content") or {}).get("shotmap")
    if not isinstance(shotmap, dict) or "shots" not in shotmap:
        return None, None
    shots = shotmap.get("shots")
    if not isinstance(shots, list):
        return None, None
    s_bins = [[0, 0] for _ in range(6)]
    c_bins = [[0, 0] for _ in range(6)]
    for sh in shots[:250]:
        if sh.get("isOwnGoal"):
            continue
        period = str(sh.get("period") or "")
        if period not in ("FirstHalf", "SecondHalf", ""):
            continue
        minute = _to_int(sh.get("min")) or 0
        in_2h = period == "SecondHalf" or (period == "" and minute > 45)
        b_idx = _band_index(in_2h, minute)
        side = 0 if _to_int(sh.get("teamId")) == int(team_id) else 1
        s_bins[b_idx][side] += 1
        xg = _to_float(sh.get("expectedGoals")) or 0.0
        if xg >= 0.25:
            c_bins[b_idx][side] += 1
    return _to_six_bands(s_bins), _to_six_bands(c_bins)


def parse_half_period_stats(
    raw: dict[str, Any], is_home: bool, team_id: int = 0
) -> HalfPeriodParsed:
    """Extract `FirstHalf`/`SecondHalf` metrics, `6` × `15`-min bands and bench goals."""
    periods = ((raw.get("content") or {}).get("stats") or {}).get("Periods") or {}
    fh = _period_map(periods, "FirstHalf")
    sh = _period_map(periods, "SecondHalf")

    h1_xg_f, h1_xg_a = _pair_float(fh, "expected_goals", is_home)
    h2_xg_f, h2_xg_a = _pair_float(sh, "expected_goals", is_home)
    h1_bc_f, h1_bc_a = _pair_int(fh, "big_chance", is_home)
    h2_bc_f, h2_bc_a = _pair_int(sh, "big_chance", is_home)
    h1_sh_f, h1_sh_a = _pair_int(fh, "total_shots", is_home)
    h2_sh_f, h2_sh_a = _pair_int(sh, "total_shots", is_home)
    h1_sot_f, h1_sot_a = _pair_int(fh, "ShotsOnTarget", is_home)
    h2_sot_f, h2_sot_a = _pair_int(sh, "ShotsOnTarget", is_home)
    h1_cor_f, h1_cor_a = _pair_int(fh, "corners", is_home)
    h2_cor_f, h2_cor_a = _pair_int(sh, "corners", is_home)

    evts = (((raw.get("content") or {}).get("matchFacts") or {}).get("events") or {}).get(
        "events"
    ) or []
    bounded_evts = evts[:400]
    has_ht_marker = any(
        e.get("type") == "Half" and e.get("halfStrShort") == "HT" for e in bounded_evts
    )
    in_2h = False
    g_bins = [[0, 0] for _ in range(6)]
    subs_for_ids: set[str] = set()
    subs_for_names: set[str] = set()
    subs_ag_ids: set[str] = set()
    subs_ag_names: set[str] = set()
    tactical_sub_mins: list[int] = []
    ht_subs = 0
    h1_first_goal = 0
    bench_gf = bench_ga = 0

    for ev in bounded_evts:
        etype = ev.get("type")
        if etype == "Half" and ev.get("halfStrShort") == "HT":
            in_2h = True
            continue
        for_team = bool(ev.get("isHome")) == is_home
        minute = _to_int(ev.get("time")) or 0
        is_2h_ev = in_2h if has_ht_marker else (minute > 45)

        if etype == "Substitution":
            swap = ev.get("swap") or []
            if swap and isinstance(swap[0], dict):
                sid = str(swap[0].get("id") or "").strip()
                sname = str(swap[0].get("name") or "").strip()
                if for_team:
                    if sid:
                        subs_for_ids.add(sid)
                    if sname:
                        subs_for_names.add(sname)
                    if is_2h_ev:
                        tactical_sub_mins.append(max(45, minute))
                        if minute <= 46:
                            ht_subs += 1
                else:
                    if sid:
                        subs_ag_ids.add(sid)
                    if sname:
                        subs_ag_names.add(sname)
        elif etype == "Goal":
            if not is_2h_ev and h1_first_goal == 0:
                h1_first_goal = 1 if for_team else -1
            g_bins[_band_index(is_2h_ev, minute)][0 if for_team else 1] += 1
            if not ev.get("ownGoal"):
                pid = str(ev.get("playerId") or (ev.get("player") or {}).get("id") or "").strip()
                pname = str((ev.get("player") or {}).get("name") or ev.get("nameStr") or "").strip()
                in_for = (pid and pid in subs_for_ids) or (pname and pname in subs_for_names)
                in_ag = (pid and pid in subs_ag_ids) or (pname and pname in subs_ag_names)
                if for_team and in_for:
                    bench_gf += 1
                elif not for_team and in_ag:
                    bench_ga += 1

    shots_15m, chances_15m = _parse_shotmap_15m(raw, team_id) if team_id else (None, None)
    return HalfPeriodParsed(
        h1_xg_for=h1_xg_f,
        h1_xg_against=h1_xg_a,
        h2_xg_for=h2_xg_f,
        h2_xg_against=h2_xg_a,
        h1_bc_for=h1_bc_f,
        h1_bc_against=h1_bc_a,
        h2_bc_for=h2_bc_f,
        h2_bc_against=h2_bc_a,
        h1_shots_for=h1_sh_f,
        h1_shots_against=h1_sh_a,
        h2_shots_for=h2_sh_f,
        h2_shots_against=h2_sh_a,
        h1_sot_for=h1_sot_f,
        h1_sot_against=h1_sot_a,
        h2_sot_for=h2_sot_f,
        h2_sot_against=h2_sot_a,
        h1_cor_for=h1_cor_f,
        h1_cor_against=h1_cor_a,
        h2_cor_for=h2_cor_f,
        h2_cor_against=h2_cor_a,
        goals_15m=_to_six_bands(g_bins),
        shots_15m=shots_15m,
        chances_15m=chances_15m,
        h1_first_goal=h1_first_goal,
        first_tactical_sub_min=min(tactical_sub_mins) if tactical_sub_mins else None,
        halftime_subs=ht_subs,
        bench_gf=bench_gf,
        bench_ga=bench_ga,
    )
