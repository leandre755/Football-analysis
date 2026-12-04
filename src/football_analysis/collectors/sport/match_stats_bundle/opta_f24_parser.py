"""Fusion multi-fournisseurs : enrichissement des 22 métriques via le flux Opta F24 (matchevent)."""

from collections import defaultdict
from typing import Any
from urllib.parse import parse_qs, urlparse

from metrics_engine import classify_corridor, compute_xt_gain, is_progressive_action
from models import CorridorMatchRow, PlayerMatchRow, TeamMatchRow

OPTA_OUTLET_KEY = "1hugdxmjczoe21vm8x6kz0zx82"
SHOT_TYPES = {13, 14, 15, 16}
ON_BALL_TYPES = {1, 3, 4, 7, 8, 13, 14, 15, 16, 49}


def extract_opta_match_id_from_props(page_props: dict[str, Any]) -> str | None:
    """Extrait l'UUID Opta PerformFeeds (`matchid`) depuis `content.superlive.superLiveUrl`."""
    sl_url = str(page_props.get("content", {}).get("superlive", {}).get("superLiveUrl", ""))
    if not sl_url or "matchid=" not in sl_url:
        return None
    vals = parse_qs(urlparse(sl_url).query).get("matchid", [])
    return vals[0].strip() if vals and vals[0].strip() else None


def _qualifiers_dict(ev: dict[str, Any]) -> dict[int, str]:
    """Convertit la liste `qualifier` d'un événement Opta F24 en dictionnaire `{id: value}`."""
    return {
        int(q["qualifierId"]): str(q.get("value", "1"))
        for q in ev.get("qualifier", [])
        if "qualifierId" in q
    }


def _opta_corridor(y_opta: float) -> str:
    """En Opta F24, y=100 est l'aile gauche et y=0 est l'aile droite -> inversion vers 0..100."""
    return classify_corridor(100.0 - float(y_opta), pitch_width=100.0)


def _build_opta_player_map(
    page_props: dict[str, Any], opta_payload: dict[str, Any], home_cid: str
) -> dict[str, str]:
    """Associe chaque `playerId` Opta au nom exact du joueur dans FotMob via `(is_home, shirt)`."""
    lineup = page_props.get("content", {}).get("lineup", {})
    shirt_to_fm: dict[tuple[bool, int], str] = {
        (side_k == "homeTeam", int(p.get("shirtNumber", 0) or 0)): str(p["name"])
        for side_k in ("homeTeam", "awayTeam")
        for lst_k in ("starters", "subs")
        for p in lineup.get(side_k, {}).get(lst_k, [])
        if int(p.get("shirtNumber", 0) or 0) and p.get("name")
    }
    pid_map: dict[str, str] = {}
    for ev in opta_payload.get("liveData", {}).get("event", []):
        if ev.get("typeId") != 34:
            continue
        is_h = str(ev.get("contestantId", "")) == home_cid
        q_map = _qualifiers_dict(ev)
        pids = [x.strip() for x in q_map.get(30, "").split(",") if x.strip()]
        shirts = [int(x.strip()) for x in q_map.get(59, "").split(",") if x.strip().isdigit()]
        for opid, sn in zip(pids, shirts, strict=False):
            if (is_h, sn) in shirt_to_fm:
                pid_map[opid] = shirt_to_fm[(is_h, sn)]
    return pid_map


def _process_pass_and_carry(
    ev: dict[str, Any],
    q_map: dict[int, str],
    p_name: str,
    side: str,
    prev_state: dict[str, Any],
    p_acc: dict[str, dict[str, float | int]],
    c_acc: dict[str, dict[str, dict[str, float | int]]],
) -> None:
    """Accumule xT, passes progressives, courses progressives et centres depuis Opta F24."""
    tid, cid = int(ev.get("typeId", 0)), str(ev.get("contestantId", ""))
    per = int(ev.get("periodId", 1))
    sx, sy = float(ev.get("x", 0.0)), float(ev.get("y", 0.0))

    if (
        prev_state.get("cid") == cid
        and prev_state.get("per") == per
        and prev_state.get("end_x") is not None
        and tid in (1, 3, 13, 14, 15, 16)
    ):
        px, py = float(prev_state["end_x"]), float(prev_state["end_y"])
        if abs(sx - px) + abs(sy - py) <= 45.0:
            c_xt = compute_xt_gain(px, py, sx, sy, 100.0, 100.0)
            p_acc[p_name]["xt"] = float(p_acc[p_name]["xt"]) + c_xt
            corr_c = _opta_corridor(py)
            c_acc[side][corr_c]["xt"] = float(c_acc[side][corr_c]["xt"]) + c_xt
            if is_progressive_action(px, py, sx, sy, 100.0, 100.0):
                p_acc[p_name]["prgc"] = int(p_acc[p_name]["prgc"]) + 1

    if tid == 1:
        corr = _opta_corridor(sy)
        if 2 in q_map and 6 not in q_map:
            c_acc[side][corr]["cross"] = int(c_acc[side][corr]["cross"]) + 1
        if ev.get("outcome") == 1 and 140 in q_map and 141 in q_map:
            ex, ey = float(q_map[140]), float(q_map[141])
            if 6 not in q_map:
                p_xt = compute_xt_gain(sx, sy, ex, ey, 100.0, 100.0)
                p_acc[p_name]["xt"] = float(p_acc[p_name]["xt"]) + p_xt
                c_acc[side][corr]["xt"] = float(c_acc[side][corr]["xt"]) + p_xt
                if is_progressive_action(sx, sy, ex, ey, 100.0, 100.0):
                    p_acc[p_name]["prgp"] = int(p_acc[p_name]["prgp"]) + 1
                    c_acc[side][corr]["prgp"] = int(c_acc[side][corr]["prgp"]) + 1
            prev_state.update({"cid": cid, "per": per, "end_x": ex, "end_y": ey})
        else:
            prev_state["end_x"] = None
    elif tid in (3, 7, 8, 49) and ev.get("outcome") == 1:
        prev_state.update({"cid": cid, "per": per, "end_x": sx, "end_y": sy})
    elif tid in SHOT_TYPES:
        prev_state["end_x"] = None


def _credit_possession_chains_and_sca(
    events: list[dict[str, Any]],
    pid_map: dict[str, str],
    shot_xg_by_id: dict[int, float],
    p_acc: dict[str, dict[str, float | int]],
) -> None:
    """Calcule SCA, GCA, xAG, xGChain et xGBuildup sur les séquences de possession Opta F24."""
    ev_by_team_eid: dict[tuple[str, int], dict[str, Any]] = {}
    chains: list[list[dict[str, Any]]] = []
    cur_chain: list[dict[str, Any]] = []
    cur_cid, cur_per = "", -1

    for ev in events:
        tid = int(ev.get("typeId", 0))
        if tid not in ON_BALL_TYPES:
            continue
        cid = str(ev.get("contestantId", ""))
        per, eid = int(ev.get("periodId", 1)), int(ev.get("eventId", 0))
        if eid:
            ev_by_team_eid[(cid, eid)] = ev
        if not ((tid in (1, 3, 4, 49) and ev.get("outcome") == 1) or (tid in SHOT_TYPES)):
            continue
        if cid != cur_cid or per != cur_per:
            if cur_chain:
                chains.append(cur_chain)
            cur_chain, cur_cid, cur_per = [ev], cid, per
        else:
            cur_chain.append(ev)
    if cur_chain:
        chains.append(cur_chain)

    for ch in chains:
        if not any(int(e.get("typeId", 0)) in SHOT_TYPES for e in ch):
            continue
        non_shot_prob, shooters, assisters = 1.0, set(), set()
        for idx_ev, ev in enumerate(ch):
            tid = int(ev.get("typeId", 0))
            if tid not in SHOT_TYPES:
                continue
            s_xg = float(shot_xg_by_id.get(int(ev.get("id", 0)), 0.0))
            non_shot_prob *= max(0.0, 1.0 - s_xg)
            sh_name = pid_map.get(str(ev.get("playerId", "")), "")
            if sh_name:
                shooters.add(sh_name)
            q_map, cid = _qualifiers_dict(ev), str(ev.get("contestantId", ""))
            sca_p: list[str] = []
            if 55 in q_map and q_map[55].isdigit():
                rel = ev_by_team_eid.get((cid, int(q_map[55])))
                a_name = pid_map.get(str((rel or {}).get("playerId", "")), "")
                if a_name:
                    p_acc[a_name]["xag"] = float(p_acc[a_name]["xag"]) + s_xg
                    assisters.add(a_name)
                    sca_p.append(a_name)
            for prev_ev in reversed(ch[:idx_ev]):
                if len(sca_p) >= 2:
                    break
                pt = int(prev_ev.get("typeId", 0))
                pn = pid_map.get(str(prev_ev.get("playerId", "")), "")
                if (pt in (1, 3, 4) or pt in SHOT_TYPES) and pn and pn not in sca_p:
                    sca_p.append(pn)
            for sp in sca_p[:2]:
                p_acc[sp]["sca"] = int(p_acc[sp]["sca"]) + 1
                if tid == 16:
                    p_acc[sp]["gca"] = int(p_acc[sp]["gca"]) + 1

        chain_xg = 1.0 - non_shot_prob
        for p_name in {pid_map.get(str(e.get("playerId", "")), "") for e in ch} - {""}:
            p_acc[p_name]["xgc"] = float(p_acc[p_name]["xgc"]) + chain_xg
            if p_name not in shooters and p_name not in assisters:
                p_acc[p_name]["xgb"] = float(p_acc[p_name]["xgb"]) + chain_xg


def enrich_with_opta_f24(
    page_props: dict[str, Any],
    opta_payload: dict[str, Any],
    team_rows: list[TeamMatchRow],
    player_rows: list[PlayerMatchRow],
    corridor_rows: list[CorridorMatchRow],
) -> None:
    """Enrichit en place les 3 tables avec xAG, SCA, GCA, xT, PrgP, PrgC, xGChain et xGBuildup."""
    contestants = opta_payload.get("matchInfo", {}).get("contestant", [])
    home_cid = next((str(c["id"]) for c in contestants if c.get("position") == "home"), "")
    if not home_cid:
        return
    pid_map = _build_opta_player_map(page_props, opta_payload, home_cid)
    shots_list = page_props.get("content", {}).get("shotmap", {}).get("shots", [])
    shot_xg_by_id = {int(s["id"]): float(s.get("expectedGoals", 0.0) or 0.0) for s in shots_list}

    p_acc: dict[str, dict[str, float | int]] = defaultdict(
        lambda: {
            "xag": 0.0,
            "sca": 0,
            "gca": 0,
            "xt": 0.0,
            "prgp": 0,
            "prgc": 0,
            "xgc": 0.0,
            "xgb": 0.0,
        }  # noqa: E501
    )
    c_acc = {
        s: {c: {"xt": 0.0, "prgp": 0, "cross": 0} for c in ("Gauche", "Axe", "Droite")}
        for s in ("home", "away")
    }
    events = opta_payload.get("liveData", {}).get("event", [])
    prev_state: dict[str, Any] = {"cid": "", "per": -1, "end_x": None, "end_y": None}
    for ev in events:
        p_name = pid_map.get(str(ev.get("playerId", "")), "")
        if p_name:
            side = "home" if str(ev.get("contestantId", "")) == home_cid else "away"
            q_d = _qualifiers_dict(ev)
            _process_pass_and_carry(ev, q_d, p_name, side, prev_state, p_acc, c_acc)

    _credit_possession_chains_and_sca(events, pid_map, shot_xg_by_id, p_acc)

    for pr in player_rows:
        st = p_acc[pr.joueur]
        pr.xag, pr.sca, pr.gca = round(float(st["xag"]), 3), int(st["sca"]), int(st["gca"])
        pr.xt = round(float(st["xt"]), 3)
        pr.passes_progressives, pr.courses_progressives = int(st["prgp"]), int(st["prgc"])
        pr.xg_chain, pr.xg_buildup = round(float(st["xgc"]), 3), round(float(st["xgb"]), 3)

    for tr in team_rows:
        tp = [p for p in player_rows if p.equipe == tr.equipe]
        tr.xt = round(sum(float(p.xt or 0.0) for p in tp), 2)
        tr.passes_progressives = sum(int(p.passes_progressives or 0) for p in tp)
        tr.sca, tr.gca = sum(int(p.sca or 0) for p in tp), sum(int(p.gca or 0) for p in tp)
        if "Opta PerformFeeds F24" not in tr.provenance:
            new_p = "FotMob SSR + Opta PerformFeeds F24"
            tr.provenance = tr.provenance.replace("FotMob SSR", new_p)

    home_eq = team_rows[0].equipe if team_rows else ""
    for cr in corridor_rows:
        side = "home" if cr.equipe == home_eq else "away"
        opp_s = "away" if side == "home" else "home"
        cr.xt_genere = round(float(c_acc[side][cr.couloir]["xt"]), 3)
        cr.xt_concede = round(float(c_acc[opp_s][cr.couloir]["xt"]), 3)
        cr.passes_progressives = int(c_acc[side][cr.couloir]["prgp"])
        cr.centres = int(c_acc[side][cr.couloir]["cross"])
