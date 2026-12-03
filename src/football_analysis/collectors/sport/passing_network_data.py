"""Opta F24 + FotMob passing network data extractor (single match & N-match average)."""

from __future__ import annotations

import json
import pathlib
import re
import urllib.request
from collections import defaultdict
from typing import Any

from football_analysis.collectors.core.http_client import fetch_url
from football_analysis.collectors.sport.fotmob_players_to_watch import (
    _extract_next_data,
    _fetch_team_recent_fixtures,
    resolve_fotmob_team,
)

_FOTMOB_BASE = "https://www.fotmob.com"
_OPTA_SDAPI_BASE = "https://api.performfeeds.com/soccerdata/matchevent/1hugdxmjczoe21vm8x6kz0zx82"
_ON_BALL_TYPES = {1, 2, 3, 4, 7, 8, 13, 14, 15, 16, 49, 50, 61}
_TIMEOUT_SEC = 15


def _cache_read(cache_dir: pathlib.Path, key: str) -> dict[str, Any] | None:
    p = cache_dir / f"{key}.json"
    if p.exists() and p.stat().st_size > 0:
        return json.loads(p.read_text(encoding="utf-8"))
    return None


def _cache_write(cache_dir: pathlib.Path, key: str, data: dict[str, Any]) -> None:
    cache_dir.mkdir(parents=True, exist_ok=True)
    (cache_dir / f"{key}.json").write_text(json.dumps(data), encoding="utf-8")


def _fetch_fotmob_match_props(page_url: str, cache_dir: pathlib.Path) -> dict[str, Any]:
    safe = "fm_" + re.sub(r"[^a-zA-Z0-9]+", "_", page_url).strip("_")[:100]
    cached = _cache_read(cache_dir, safe)
    if cached is not None:
        return cached
    full_url = page_url if page_url.startswith("http") else f"{_FOTMOB_BASE}{page_url}"
    out = fetch_url(full_url, timeout=_TIMEOUT_SEC, retries=1)
    if out.status_code != 200 or ("__NEXT_DATA__" not in out.text and out.gate is not None):
        raise RuntimeError(f"FotMob match failed ({out.gate or out.status_code}): {full_url}")
    props = _extract_next_data(out.text).get("props", {}).get("pageProps", {})
    _cache_write(cache_dir, safe, props)
    return props


def _fetch_opta_f24(opta_id: str, cache_dir: pathlib.Path) -> dict[str, Any]:
    safe = f"opta_{opta_id}"
    cached = _cache_read(cache_dir, safe)
    if cached is not None:
        return cached
    url = f"{_OPTA_SDAPI_BASE}/{opta_id}?_rt=c&_fmt=json"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json, text/plain, */*",
            "Referer": "https://www.fotmob.com/",
            "Origin": "https://www.fotmob.com",
        },
    )
    with urllib.request.urlopen(req, timeout=_TIMEOUT_SEC) as resp:
        data = json.loads(resp.read().decode("utf-8", errors="replace"))
    if isinstance(data, dict):
        _cache_write(cache_dir, safe, data)
        return data
    return {}


def _qualifiers_dict(ev: dict[str, Any]) -> dict[int, str]:
    return {
        int(q["qualifierId"]): str(q.get("value", "1"))
        for q in ev.get("qualifier", [])
        if "qualifierId" in q
    }


def _short_label(full_name: str) -> str:
    parts = full_name.strip().split()
    return parts[-1] if parts else full_name


def _build_lineup_maps(
    page_props: dict[str, Any], opta_payload: dict[str, Any], home_cid: str
) -> tuple[dict[str, dict[str, Any]], set[str]]:
    """Map Opta playerId -> {name, short, shirt, side, starter} and return starter IDs."""
    lineup = (page_props.get("content") or {}).get("lineup") or {}
    fm_by_shirt: dict[tuple[bool, int], dict[str, Any]] = {}
    for side_k in ("homeTeam", "awayTeam"):
        is_h = side_k == "homeTeam"
        for lst_k in ("starters", "subs"):
            for p in (lineup.get(side_k) or {}).get(lst_k, []):
                sn = int(p.get("shirtNumber", 0) or 0)
                if sn and p.get("name"):
                    fm_by_shirt[(is_h, sn)] = {
                        "name": str(p["name"]),
                        "short": _short_label(str(p["name"])),
                        "shirt": sn,
                        "side": "home" if is_h else "away",
                        "starter": lst_k == "starters",
                    }
    pid_info: dict[str, dict[str, Any]] = {}
    starters: set[str] = set()
    for ev in (opta_payload.get("liveData") or {}).get("event", []):
        if ev.get("typeId") != 34:
            continue
        is_h = str(ev.get("contestantId", "")) == home_cid
        q_map = _qualifiers_dict(ev)
        pids = [x.strip() for x in q_map.get(30, "").split(",") if x.strip()]
        shirts = [int(x.strip()) for x in q_map.get(59, "").split(",") if x.strip().isdigit()]
        for opid, sn in zip(pids, shirts, strict=False):
            info = fm_by_shirt.get((is_h, sn))
            if info:
                pid_info[opid] = info
                if info["starter"]:
                    starters.add(opid)
    return pid_info, starters


def _compute_side_network(
    events: list[dict[str, Any]],
    cid: str,
    team_name: str,
    pid_info: dict[str, dict[str, Any]],
    starters: set[str],
    side: str,
) -> dict[str, Any]:
    """Compute passing network stats for one team in one match."""
    pos_x: dict[str, list[float]] = defaultdict(list)
    pos_y: dict[str, list[float]] = defaultdict(list)
    touches: dict[str, int] = defaultdict(int)
    completed = 0
    attempted = 0
    f3_counts = {"left": 0, "center": 0, "right": 0}
    links: dict[tuple[str, str], int] = defaultdict(int)
    side_pids = {pid for pid, info in pid_info.items() if info["side"] == side}

    n_ev = len(events)
    for i, ev in enumerate(events):
        if str(ev.get("contestantId", "")) != cid:
            continue
        pid = str(ev.get("playerId", ""))
        tid = int(ev.get("typeId", 0) or 0)
        if pid in side_pids and tid in _ON_BALL_TYPES:
            sx = float(ev.get("x", 0.0) or 0.0)
            sy = float(ev.get("y", 0.0) or 0.0)
            pos_x[pid].append(sx)
            pos_y[pid].append(sy)
            touches[pid] += 1

        if tid != 1 or pid not in side_pids:
            continue
        q_map = _qualifiers_dict(ev)
        if 5 in q_map or 6 in q_map or 107 in q_map:
            continue
        attempted += 1
        if ev.get("outcome") != 1:
            continue
        completed += 1
        ex = float(q_map.get(140, ev.get("x", 0.0)) or 0.0)
        ey = float(q_map.get(141, ev.get("y", 50.0)) or 50.0)
        if ex >= 66.7 or float(ev.get("x", 0.0) or 0.0) >= 66.7:
            if ey > 66.7:
                f3_counts["left"] += 1
            elif ey < 33.3:
                f3_counts["right"] += 1
            else:
                f3_counts["center"] += 1

        per = int(ev.get("periodId", 1) or 1)
        for j in range(i + 1, min(i + 6, n_ev)):
            nev = events[j]
            if int(nev.get("periodId", 1) or 1) != per:
                break
            if str(nev.get("contestantId", "")) != cid:
                break
            npid = str(nev.get("playerId", ""))
            ntid = int(nev.get("typeId", 0) or 0)
            if npid in side_pids and npid != pid and ntid in _ON_BALL_TYPES:
                pair = tuple(sorted((pid_info[pid]["name"], pid_info[npid]["name"])))
                links[(pair[0], pair[1])] += 1
                break

    nodes: list[dict[str, Any]] = []
    for pid in side_pids:
        if pid not in starters and touches[pid] < 10:
            continue
        if not pos_x[pid]:
            continue
        info = pid_info[pid]
        nodes.append(
            {
                "name": info["name"],
                "short": info["short"],
                "shirt": info["shirt"],
                "starter": info["starter"],
                "x": round(sum(pos_x[pid]) / len(pos_x[pid]), 2),
                "y": round(sum(pos_y[pid]) / len(pos_y[pid]), 2),
                "touches": touches[pid],
            }
        )
    nodes.sort(key=lambda n: n["touches"], reverse=True)
    nodes = nodes[:11]
    kept_names = {n["name"] for n in nodes}

    link_list = [
        {
            "a": a,
            "b": b,
            "passes": cnt,
            "share_pct": round((cnt / completed) * 100.0, 1) if completed else 0.0,
        }
        for (a, b), cnt in links.items()
        if a in kept_names and b in kept_names
    ]
    link_list.sort(key=lambda x: x["passes"], reverse=True)

    f3_tot = sum(f3_counts.values()) or 1
    return {
        "team": team_name,
        "completed_passes": completed,
        "attempted_passes": attempted,
        "pass_pct": round((completed / attempted) * 100.0, 1) if attempted else 0.0,
        "final_third_pct": {
            "left": round(f3_counts["left"] * 100.0 / f3_tot),
            "center": round(f3_counts["center"] * 100.0 / f3_tot),
            "right": round(f3_counts["right"] * 100.0 / f3_tot),
        },
        "nodes": nodes,
        "links": link_list,
    }


def extract_match_passing_network(page_url: str, cache_dir: pathlib.Path) -> dict[str, Any] | None:
    """Extract both teams' passing networks for a single FotMob match."""
    props = _fetch_fotmob_match_props(page_url, cache_dir)
    sl_url = str(((props.get("content") or {}).get("superlive") or {}).get("superLiveUrl") or "")
    m_id_match = re.search(r"matchid=([^&]+)", sl_url)
    if not m_id_match:
        return None
    opta_id = m_id_match.group(1).strip()
    opta = _fetch_opta_f24(opta_id, cache_dir)
    contestants = (opta.get("matchInfo") or {}).get("contestant", [])
    home_c = next((c for c in contestants if c.get("position") == "home"), None)
    away_c = next((c for c in contestants if c.get("position") == "away"), None)
    if not home_c or not away_c:
        return None
    home_cid, away_cid = str(home_c["id"]), str(away_c["id"])
    pid_info, starters = _build_lineup_maps(props, opta, home_cid)
    events = (opta.get("liveData") or {}).get("event", [])

    gen = props.get("general") or {}
    h_name = str((gen.get("homeTeam") or {}).get("name") or home_c.get("name") or "Home")
    a_name = str((gen.get("awayTeam") or {}).get("name") or away_c.get("name") or "Away")
    score_str = str(((props.get("header") or {}).get("status") or {}).get("scoreStr") or "-")
    dt_utc = str(((props.get("header") or {}).get("status") or {}).get("utcTime") or "")
    comp_name = str(gen.get("leagueName") or "")

    return {
        "match_id": str(gen.get("matchId") or ""),
        "date_utc": dt_utc,
        "competition": comp_name,
        "score": score_str,
        "home": _compute_side_network(events, home_cid, h_name, pid_info, starters, "home"),
        "away": _compute_side_network(events, away_cid, a_name, pid_info, starters, "away"),
    }


def collect_team_passing_networks(
    team_query: str,
    *,
    league_hint: str | None = None,
    cutoff_utc: str | None = None,
    avg_n: int = 6,
    cache_dir: pathlib.Path,
) -> tuple[str, list[dict[str, Any]], dict[str, Any]]:
    """Collect last `avg_n` match networks + aggregated `avg_n`-match average network."""
    tid, resolved, slug = resolve_fotmob_team(team_query)
    t_name, fixtures = _fetch_team_recent_fixtures(
        tid, slug, league_hint=league_hint, cutoff_utc=cutoff_utc, max_matches=avg_n
    )
    if not fixtures and league_hint:
        t_name, fixtures = _fetch_team_recent_fixtures(
            tid, slug, league_hint=None, cutoff_utc=cutoff_utc, max_matches=avg_n
        )
    team_name = t_name or resolved

    match_nets: list[dict[str, Any]] = []
    for fx in fixtures:
        p_url = str(fx.get("pageUrl") or "")
        if not p_url:
            continue
        net = extract_match_passing_network(p_url, cache_dir)
        if net is not None:
            match_nets.append(net)

    agg_pos: dict[str, dict[str, Any]] = defaultdict(
        lambda: {"xs": [], "ys": [], "touches": 0, "apps": 0, "shirt": 0, "short": ""}
    )
    agg_links: dict[tuple[str, str], int] = defaultdict(int)
    tot_comp = 0
    tot_att = 0
    f3_sum = {"left": 0.0, "center": 0.0, "right": 0.0}

    for mn in match_nets:
        side_net = mn["home"] if team_name.lower() in mn["home"]["team"].lower() else mn["away"]
        tot_comp += side_net["completed_passes"]
        tot_att += side_net["attempted_passes"]
        for k in ("left", "center", "right"):
            f3_sum[k] += side_net["final_third_pct"][k]
        for nd in side_net["nodes"]:
            ap = agg_pos[nd["name"]]
            ap["xs"].append(nd["x"])
            ap["ys"].append(nd["y"])
            ap["touches"] += nd["touches"]
            ap["apps"] += 1
            ap["shirt"] = nd["shirt"]
            ap["short"] = nd["short"]
        for lk in side_net["links"]:
            pair = tuple(sorted((lk["a"], lk["b"])))
            agg_links[(pair[0], pair[1])] += lk["passes"]

    n_m = len(match_nets) or 1
    avg_nodes = [
        {
            "name": nm,
            "short": d["short"],
            "shirt": d["shirt"],
            "apps": d["apps"],
            "x": round(sum(d["xs"]) / len(d["xs"]), 2),
            "y": round(sum(d["ys"]) / len(d["ys"]), 2),
            "touches": round(d["touches"] / d["apps"], 1),
        }
        for nm, d in agg_pos.items()
    ]
    avg_nodes.sort(key=lambda n: (n["apps"], n["touches"]), reverse=True)
    avg_nodes = avg_nodes[:11]
    kept = {n["name"] for n in avg_nodes}

    avg_links = [
        {
            "a": a,
            "b": b,
            "passes": cnt,
            "passes_per_match": round(cnt / n_m, 1),
            "share_pct": round((cnt / tot_comp) * 100.0, 1) if tot_comp else 0.0,
        }
        for (a, b), cnt in agg_links.items()
        if a in kept and b in kept
    ]
    avg_links.sort(key=lambda x: x["passes"], reverse=True)

    avg_net = {
        "team": team_name,
        "matches_count": len(match_nets),
        "completed_passes_avg": round(tot_comp / n_m, 1),
        "pass_pct": round((tot_comp / tot_att) * 100.0, 1) if tot_att else 0.0,
        "final_third_pct": {k: round(f3_sum[k] / n_m) for k in ("left", "center", "right")},
        "nodes": avg_nodes,
        "links": avg_links,
    }
    return team_name, match_nets, avg_net
