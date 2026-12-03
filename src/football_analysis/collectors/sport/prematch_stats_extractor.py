"""Pre-match statistical distributions (Home/Away/Total, halves, corners, cards) & causal facts.

Enforces two strict methodological guardrails:
1. Ligne 3 competition wall: only finished matches from the target competition are aggregated.
2. Anti-contamination wall (`AGENTS.md` §3.4 #2): parsed `match_dt < cutoff_dt`.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from football_analysis.collectors.core.http_client import fetch_url
from football_analysis.collectors.sport.halftime_dynamics import (
    ZERO_SIX_BANDS,
    SixBands,
    parse_half_period_stats,
)
from football_analysis.collectors.sport.halftime_summary import (
    extract_interhalf_facts,
    summarize_halftime_dynamics,
)


@dataclass(frozen=True)
class MatchRecord:
    """Single finished same-competition match strictly prior to target kickoff."""

    match_id: str
    utc_time: str
    is_home: bool
    opponent: str
    gf: int
    ga: int
    h1_gf: int
    h1_ga: int
    h2_gf: int
    h2_ga: int
    corners_for: int | None
    corners_against: int | None
    yellow_for: int | None
    red_for: int
    red_against: int
    fouls_for: int | None
    fouls_against: int | None
    big_chances_for: int | None
    big_chances_against: int | None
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


def _parse_utc(iso_str: str) -> datetime | None:
    s = iso_str.strip()
    if not s:
        return None
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
        return dt if dt.tzinfo is not None else dt.replace(tzinfo=UTC)
    except ValueError:
        return None


def _fetch_cached_json(url: str, cache_file: Path | None) -> dict[str, Any]:
    if cache_file is not None and cache_file.exists():
        return json.loads(cache_file.read_text(encoding="utf-8"))
    resp = fetch_url(url, timeout=20, retries=2)
    if resp.status_code != 200 or resp.gate is not None:
        raise RuntimeError(f"FotMob fetch failed ({url}): {resp.status_code} {resp.gate}")
    data = resp.as_json()
    if cache_file is not None:
        cache_file.parent.mkdir(parents=True, exist_ok=True)
        cache_file.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return data


def _to_int(val: Any) -> int | None:
    if val is None or val == "":
        return None
    try:
        return int(float(str(val).strip()))
    except (TypeError, ValueError):
        return None


def _pct(count: int, total: int) -> str:
    return f"{round(100 * count / total)} %" if total > 0 else "—"


def _avg_opt(vals: list[int]) -> str:
    return f"{sum(vals) / len(vals):.1f}" if vals else "null"


def parse_match_record(raw: dict[str, Any], team_id: int) -> MatchRecord:
    """Extract full-time, half-time, corner, card, foul and big-chance facts for `team_id`."""
    hdr = raw.get("header") or {}
    teams = hdr.get("teams") or [{}, {}]
    is_home = int(teams[0].get("id") or 0) == int(team_id)
    opp = str((teams[1] if is_home else teams[0]).get("name") or "?")
    st = hdr.get("status") or {}
    parts = str(st.get("scoreStr") or "0 - 0").split("-")
    h_ft = int(parts[0].strip()) if len(parts) == 2 and parts[0].strip().isdigit() else 0
    a_ft = int(parts[1].strip()) if len(parts) == 2 and parts[1].strip().isdigit() else 0

    evts = ((raw.get("content") or {}).get("matchFacts") or {}).get("events") or {}
    ev_list = (evts.get("events") or [])[:400]
    has_ht = any(e.get("type") == "Half" and e.get("halfStrShort") == "HT" for e in ev_list)
    in_2h = False
    h1_h = h1_a = red_h = red_a = 0
    for ev in ev_list:
        if ev.get("type") == "Half" and ev.get("halfStrShort") == "HT":
            in_2h = True
        elif ev.get("type") == "Goal":
            in_second = in_2h if has_ht else ((_to_int(ev.get("time")) or 0) > 45)
            if not in_second:
                h1_h, h1_a = (h1_h + 1, h1_a) if ev.get("isHome") else (h1_h, h1_a + 1)
        elif ev.get("type") == "Card" and "Red" in str(ev.get("card") or ""):
            red_h, red_a = (red_h + 1, red_a) if ev.get("isHome") else (red_h, red_a + 1)

    smap: dict[str, list[Any]] = {}
    periods = ((raw.get("content") or {}).get("stats") or {}).get("Periods") or {}
    for grp in (periods.get("All") or {}).get("stats") or []:
        for it in grp.get("stats") or []:
            if it.get("key") and isinstance(it.get("stats"), list) and len(it["stats"]) == 2:
                smap[it["key"]] = it["stats"]

    def pair(k: str) -> tuple[int | None, int | None]:
        arr = smap.get(k)
        if not arr:
            return None, None
        v0, v1 = _to_int(arr[0]), _to_int(arr[1])
        return (v0, v1) if is_home else (v1, v0)

    cf, ca = pair("corners")
    yf, _ = pair("yellow_cards")
    ff, fa = pair("fouls")
    bcf, bca = pair("big_chance")
    h2_h, h2_a = max(0, h_ft - h1_h), max(0, a_ft - h1_a)
    hp = parse_half_period_stats(raw, is_home=is_home, team_id=team_id)
    return MatchRecord(
        match_id=str((raw.get("general") or {}).get("matchId") or ""),
        utc_time=str(st.get("utcTime") or ""),
        is_home=is_home,
        opponent=opp,
        gf=h_ft if is_home else a_ft,
        ga=a_ft if is_home else h_ft,
        h1_gf=h1_h if is_home else h1_a,
        h1_ga=h1_a if is_home else h1_h,
        h2_gf=h2_h if is_home else h2_a,
        h2_ga=h2_a if is_home else h2_h,
        corners_for=cf,
        corners_against=ca,
        yellow_for=yf,
        red_for=red_h if is_home else red_a,
        red_against=red_a if is_home else red_h,
        fouls_for=ff,
        fouls_against=fa,
        big_chances_for=bcf,
        big_chances_against=bca,
        h1_xg_for=hp.h1_xg_for,
        h1_xg_against=hp.h1_xg_against,
        h2_xg_for=hp.h2_xg_for,
        h2_xg_against=hp.h2_xg_against,
        h1_bc_for=hp.h1_bc_for,
        h1_bc_against=hp.h1_bc_against,
        h2_bc_for=hp.h2_bc_for,
        h2_bc_against=hp.h2_bc_against,
        h1_shots_for=hp.h1_shots_for,
        h1_shots_against=hp.h1_shots_against,
        h2_shots_for=hp.h2_shots_for,
        h2_shots_against=hp.h2_shots_against,
        h1_sot_for=hp.h1_sot_for,
        h1_sot_against=hp.h1_sot_against,
        h2_sot_for=hp.h2_sot_for,
        h2_sot_against=hp.h2_sot_against,
        h1_cor_for=hp.h1_cor_for,
        h1_cor_against=hp.h1_cor_against,
        h2_cor_for=hp.h2_cor_for,
        h2_cor_against=hp.h2_cor_against,
        goals_15m=hp.goals_15m,
        shots_15m=hp.shots_15m,
        chances_15m=hp.chances_15m,
        h1_first_goal=hp.h1_first_goal,
        first_tactical_sub_min=hp.first_tactical_sub_min,
        halftime_subs=hp.halftime_subs,
        bench_gf=hp.bench_gf,
        bench_ga=hp.bench_ga,
    )


def _infer_target_competition(fxs: list[dict[str, Any]], cutoff_dt: datetime) -> str:
    """Pick the competition of the target fixture (`>= cutoff_dt`), else dominant prior league."""
    upcoming: list[tuple[datetime, str]] = []
    prior_counts: Counter[str] = Counter()
    for fx in fxs:
        comp = str((fx.get("tournament") or {}).get("name") or "")
        st = fx.get("status") or {}
        fdt = _parse_utc(str(st.get("utcTime") or ""))
        if not comp or fdt is None:
            continue
        if fdt >= cutoff_dt:
            upcoming.append((fdt, comp))
        elif st.get("finished"):
            prior_counts[comp] += 1
    if upcoming:
        upcoming.sort(key=lambda x: x[0])
        return upcoming[0][1]
    return prior_counts.most_common(1)[0][0] if prior_counts else ""


def load_team_competition_records(
    team_id: int,
    cutoff_utc: str,
    competition_name: str | None = None,
    cache_dir: Path | None = None,
) -> tuple[str, str, list[MatchRecord]]:
    """Fetch team fixtures and return `(team_name, comp_name, chronological_records)`."""
    cutoff_dt = _parse_utc(cutoff_utc)
    if cutoff_dt is None:
        raise ValueError(f"Invalid ISO UTC cutoff: {cutoff_utc}")
    t_cache = cache_dir / f"team_{team_id}.json" if cache_dir else None
    tdata = _fetch_cached_json(f"https://www.fotmob.com/api/data/teams?id={team_id}", t_cache)
    team_name = str((tdata.get("details") or {}).get("name") or f"Team {team_id}")
    fxs = ((tdata.get("fixtures") or {}).get("allFixtures") or {}).get("fixtures") or []
    target_comp = competition_name or _infer_target_competition(fxs, cutoff_dt)
    records: list[MatchRecord] = []
    for fx in fxs:
        comp = str((fx.get("tournament") or {}).get("name") or "")
        st = fx.get("status") or {}
        fdt = _parse_utc(str(st.get("utcTime") or ""))
        if comp != target_comp or not st.get("finished") or fdt is None or fdt >= cutoff_dt:
            continue
        mid = str(fx.get("id"))
        m_cache = cache_dir / f"match_{mid}.json" if cache_dir else None
        url = f"https://www.fotmob.com/api/data/matchDetails?matchId={mid}"
        records.append(parse_match_record(_fetch_cached_json(url, m_cache), team_id))
    records.sort(key=lambda r: r.utc_time)
    return team_name, target_comp, records


def summarize_split(recs: list[MatchRecord]) -> dict[str, str]:
    """Compute exact strings for one column (`Domicile`, `Extérieur`, or `Total`)."""
    n = len(recs)
    if n == 0:
        return {"n": "0"}
    w = sum(1 for r in recs if r.gf > r.ga)
    d = sum(1 for r in recs if r.gf == r.ga)
    cf = [r.corners_for for r in recs if r.corners_for is not None]
    ca = [r.corners_against for r in recs if r.corners_against is not None]
    bcf = [r.big_chances_for for r in recs if r.big_chances_for is not None]
    bca = [r.big_chances_against for r in recs if r.big_chances_against is not None]
    yf = [r.yellow_for for r in recs if r.yellow_for is not None]
    ff = [r.fouls_for for r in recs if r.fouls_for is not None]
    h1_m = _pct(sum(1 for r in recs if r.h1_gf > 0), n)
    h1_e = _pct(sum(1 for r in recs if r.h1_ga > 0), n)
    h2_m = _pct(sum(1 for r in recs if r.h2_gf > 0), n)
    h2_e = _pct(sum(1 for r in recs if r.h2_ga > 0), n)
    return {
        "n": str(n),
        "wdl": f"{w} - {d} - {n - w - d}",
        "win_pct": _pct(w, n),
        "goals": f"{sum(r.gf for r in recs)} : {sum(r.ga for r in recs)}",
        "avg_gf": f"{sum(r.gf for r in recs) / n:.2f}",
        "avg_ga": f"{sum(r.ga for r in recs) / n:.2f}",
        "btts": _pct(sum(1 for r in recs if r.gf > 0 and r.ga > 0), n),
        "cs": _pct(sum(1 for r in recs if r.ga == 0), n),
        "fts": _pct(sum(1 for r in recs if r.gf == 0), n),
        "h1_goals": f"{sum(r.h1_gf for r in recs)} : {sum(r.h1_ga for r in recs)}",
        "h1_any": _pct(sum(1 for r in recs if (r.h1_gf + r.h1_ga) > 0), n),
        "h1_sc_conc": f"{h1_m} / {h1_e}",
        "h2_goals": f"{sum(r.h2_gf for r in recs)} : {sum(r.h2_ga for r in recs)}",
        "h2_any": _pct(sum(1 for r in recs if (r.h2_gf + r.h2_ga) > 0), n),
        "h2_sc_conc": f"{h2_m} / {h2_e}",
        "gf_0": _pct(sum(1 for r in recs if r.gf == 0), n),
        "gf_1": _pct(sum(1 for r in recs if r.gf == 1), n),
        "gf_2": _pct(sum(1 for r in recs if r.gf == 2), n),
        "gf_3": _pct(sum(1 for r in recs if r.gf == 3), n),
        "gf_4p": _pct(sum(1 for r in recs if r.gf >= 4), n),
        "ga_0": _pct(sum(1 for r in recs if r.ga == 0), n),
        "ga_1": _pct(sum(1 for r in recs if r.ga == 1), n),
        "ga_2": _pct(sum(1 for r in recs if r.ga == 2), n),
        "ga_3p": _pct(sum(1 for r in recs if r.ga >= 3), n),
        "corners": f"{_avg_opt(cf)} / {_avg_opt(ca)}",
        "big_chances": f"{_avg_opt(bcf)} / {_avg_opt(bca)}",
        "cards": f"{_avg_opt(yf)} j. ({sum(r.red_for for r in recs)} r.)",
        "fouls": _avg_opt(ff),
        **summarize_halftime_dynamics(recs),
    }


def _tail_streak(recs: list[MatchRecord], pred: Any) -> list[MatchRecord]:
    out: list[MatchRecord] = []
    for r in reversed(recs):
        if not pred(r):
            break
        out.append(r)
    return list(reversed(out))


def _why_context(sub: list[MatchRecord]) -> str:
    bf = [r.big_chances_for for r in sub if r.big_chances_for is not None]
    ba = [r.big_chances_against for r in sub if r.big_chances_against is not None]
    reds = sum(r.red_for + r.red_against for r in sub)
    parts = [f"adv. récents : {', '.join(r.opponent for r in sub[-3:])}"]
    if bf and ba:
        parts.append(
            f"{sum(bf) / len(bf):.1f} gr. occ. créées/m vs {sum(ba) / len(ba):.1f} subies/m"
        )
    if reds:
        parts.append(f"{reds} carton(s) rouge(s) inclus")
    parts.append("croiser avec gardien et onze H-1")
    return "Pourquoi : " + " ; ".join(parts) + "."


def extract_causal_facts(
    team_name: str,
    recs: list[MatchRecord],
    venue_is_home: bool,
) -> list[dict[str, str]]:
    """Build notable facts (streaks, season rates, halves, venue splits, corners, cards) + `why`."""
    if not recs:
        return []
    facts: list[dict[str, str]] = []
    v_recs = [r for r in recs if r.is_home == venue_is_home]
    v_lbl = "Dom." if venue_is_home else "Ext."

    for pred, label in [
        (lambda r: r.gf > 0, "matchs consécutifs en marquant"),
        (lambda r: r.ga > 0, "matchs de suite en encaissant un but"),
        (lambda r: r.gf > 0 and r.ga > 0, "matchs consécutifs avec buts des deux équipes"),
        (lambda r: r.gf <= r.ga, "matchs consécutifs sans victoire"),
        (lambda r: r.gf >= r.ga, "matchs consécutifs sans défaite"),
        (lambda r: r.h1_gf == 0, "matchs de suite sans marquer en 1re mi-temps"),
    ]:
        st = _tail_streak(recs, pred)
        if len(st) >= 3:
            facts.append(
                {"team": team_name, "num": str(len(st)), "fact": label, "why": _why_context(st)}
            )

    btts_n = sum(1 for r in recs if r.gf > 0 and r.ga > 0)
    cs_n = sum(1 for r in recs if r.ga == 0)
    if len(recs) >= 6 and btts_n / len(recs) >= 0.75:
        fact_txt = (
            f"des matchs avec buts des deux équipes ({btts_n}/{len(recs)}, {cs_n} cage inviolée)"
        )
        facts.append(
            {
                "team": team_name,
                "num": f"{round(100 * btts_n / len(recs))}%",
                "fact": fact_txt,
                "why": _why_context(recs[-6:]),
            }
        )

    if len(v_recs) >= 3:
        for v_pred, v_text in [
            (lambda r: r.gf > 0, f"matchs ({v_lbl.lower()}) de suite en marquant"),
            (lambda r: r.ga > 0, f"matchs ({v_lbl.lower()}) de suite en encaissant"),
            (lambda r: r.gf <= r.ga, f"matchs ({v_lbl.lower()}) de suite sans victoire"),
        ]:
            vst = _tail_streak(v_recs, v_pred)
            if len(vst) >= 3:
                facts.append(
                    {
                        "team": f"{team_name} ({v_lbl})",
                        "num": str(len(vst)),
                        "fact": v_text,
                        "why": _why_context(vst),
                    }
                )
        h1_open = [r for r in v_recs if (r.h1_gf + r.h1_ga) > 0]
        if len(h1_open) / len(v_recs) >= 0.75:
            m1, e1 = sum(r.h1_gf for r in v_recs), sum(r.h1_ga for r in v_recs)
            facts.append(
                {
                    "team": f"{team_name} ({v_lbl})",
                    "num": f"{len(h1_open)}/{len(v_recs)}",
                    "fact": f"matchs ({v_lbl.lower()}) avec but en 1re mi-temps ({m1} M : {e1} E)",
                    "why": _why_context(v_recs),
                }
            )
        h2_b, h1_b = sum(r.h2_gf for r in v_recs), sum(r.h1_gf for r in v_recs)
        h1_ga_tot = sum(r.h1_ga for r in v_recs)
        if h2_b >= 5 and h2_b >= 2 * max(1, h1_b):
            facts.append(
                {
                    "team": f"{team_name} ({v_lbl})",
                    "num": f"{h2_b}/{h1_b + h2_b}",
                    "fact": f"buts marqués ({v_lbl.lower()}) en 2e mi-temps ({h1_b} en 1re MT)",
                    "why": (
                        "Pourquoi : montée de pression après la pause et impact du banc ; "
                        f"attention aux {h1_ga_tot} but(s) encaissé(s) en 1re MT."
                    ),
                }
            )

    rec6 = recs[-6:]
    h2_ga6, h1_ga6 = sum(r.h2_ga for r in rec6), sum(r.h1_ga for r in rec6)
    if h2_ga6 >= 5 and h2_ga6 >= 2 * max(1, h1_ga6):
        facts.append(
            {
                "team": team_name,
                "num": f"{h2_ga6}/{h1_ga6 + h2_ga6}",
                "fact": f"derniers buts encaissés concédés en 2e mi-temps ({h1_ga6} en 1re MT)",
                "why": _why_context(rec6),
            }
        )
    cf = [r.corners_for for r in rec6 if r.corners_for is not None]
    ca = [r.corners_against for r in rec6 if r.corners_against is not None]
    yf = [r.yellow_for for r in rec6 if r.yellow_for is not None]
    ff = [r.fouls_for for r in rec6 if r.fouls_for is not None]
    if cf and ca and (sum(cf) / len(cf) >= 6.0 or sum(ca) / len(ca) >= 6.5):
        why_c = "Pourquoi : attaque par les ailes ou bloc bas subissant des centres (Ligne 7)."
        facts.append(
            {
                "team": team_name,
                "num": f"{sum(cf) / len(cf):.1f}",
                "fact": f"corners obtenus/m sur 6 matchs ({sum(ca) / len(ca):.1f} concédés/m)",
                "why": why_c,
            }
        )
    if yf and sum(yf) / len(yf) >= 2.4:
        f_str = f", {sum(ff) / len(ff):.1f} fautes/m" if ff else ""
        reds6 = sum(r.red_for for r in rec6)
        why_y = "Pourquoi : duels en retard ; à croiser avec l'arbitre désigné (Piste 8)."
        facts.append(
            {
                "team": team_name,
                "num": f"{sum(yf) / len(yf):.1f}",
                "fact": f"cartons jaunes/m sur 6 matchs ({reds6} rouge(s){f_str})",
                "why": why_y,
            }
        )
    facts.extend(extract_interhalf_facts(team_name, recs, venue_is_home=venue_is_home))
    return facts
