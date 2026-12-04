import json
from pathlib import Path

BASE = Path(
    r"c:\Users\OmniM\Code\Football-analysis\evaluations\reverse_analyse_samedi_2026_11_28_v3\data_postmatch"
)
INDEX = json.loads((BASE / "index.json").read_text(encoding="utf-8"))

TARGET_NUMS = ["13", "16", "17", "18", "19", "01", "02", "28", "29", "30", "31", "10"]


def get_stat_val(periods_dict, period_key, keys):
    p = periods_dict.get(period_key, {})
    for group in p.get("stats", []):
        for item in group.get("stats", []):
            k = item.get("key") or item.get("title")
            if k in keys:
                return item.get("stats")
    return None


def parse_match(num: str) -> dict:
    info = INDEX[num]
    mid = info["id"]
    d = json.loads((BASE / f"{num}_{mid}.json").read_text(encoding="utf-8"))
    header = d.get("header", {})
    teams = header.get("teams", [{}, {}])
    home_name = teams[0].get("name", info["home"])
    away_name = teams[1].get("name", info["away"])
    home_id = teams[0].get("id")
    away_id = teams[1].get("id")
    score_str = header.get("status", {}).get("scoreStr")
    ht_score = header.get("status", {}).get("halfTime")

    # Events (goals, red cards, missed pens, etc.)
    events_raw = d.get("content", {}).get("matchFacts", {}).get("events", {}).get("events", [])
    goals = []
    red_cards = []
    yellow_counts = {"home": 0, "away": 0}
    missed_pens = []
    for ev in events_raw:
        t = ev.get("type")
        side = "home" if ev.get("isHome") else "away"
        tm = ev.get("timeStr") or str(ev.get("time", ""))
        if ev.get("overloadTime"):
            tm = f"{ev.get('time')}+{ev.get('overloadTime')}"
        player = ev.get("player", {}).get("name") or ev.get("nameStr", "")
        if t == "Goal":
            assist = ev.get("assistStr") or ev.get("assistInput") or ""
            og = " (CSC)" if ev.get("ownGoal") else ""
            pen = (
                " (pen)"
                if ev.get("isPenalty") or "Penalty" in str(ev.get("goalDescription", ""))
                else ""
            )
            goals.append(
                f"{tm}' {side.upper()} {player}{og}{pen} [{ev.get('newScore')}]"
                + (f" (ast: {assist})" if assist else "")
            )
        elif t == "Card":
            card_type = ev.get("card", "")
            if "Red" in card_type or "YellowRed" in card_type:
                red_cards.append(f"{tm}' {side.upper()} {player} ({card_type})")
            elif card_type == "Yellow":
                yellow_counts[side] += 1
        elif t == "MissedPenalty":
            missed_pens.append(f"{tm}' {side.upper()} {player}")

    # Compute HT score from events if header halfTime missing
    if not ht_score:
        ht_h, ht_a = 0, 0
        for ev in events_raw:
            if ev.get("type") == "Goal" and (ev.get("time") or 0) <= 45:
                if ev.get("isHome"):
                    ht_h += 1
                else:
                    ht_a += 1
        ht_score = f"{ht_h} - {ht_a}"

    # Period stats
    periods = d.get("content", {}).get("stats", {}).get("Periods", {})
    stat_keys = {
        "possession": ["BallPossesion", "Ball possession"],
        "xg": ["expected_goals", "Expected goals (xG)"],
        "xg_open": ["expected_goals_open_play", "xG open play"],
        "xg_sp": ["expected_goals_set_play", "xG set play"],
        "xgot": ["expected_goals_on_target", "xG on target (xGOT)"],
        "big_chances": ["big_chance", "Big chances"],
        "big_chances_missed": ["big_chance_missed_title", "Big chances missed"],
        "shots": ["total_shots", "Total shots"],
        "shots_on_target": ["ShotsOnTarget", "Shots on target"],
        "shots_inside_box": ["shots_inside_box", "Shots inside box"],
        "blocked_shots": ["blocked_shots", "Blocked shots"],
        "corners": ["corners", "Corners"],
        "fouls": ["fouls", "Fouls committed"],
        "gk_saves": ["keeper_saves", "Keeper saves"],
    }
    stats_out = {}
    for pk in ["FirstHalf", "SecondHalf", "All"]:
        stats_out[pk] = {}
        for sname, keys in stat_keys.items():
            stats_out[pk][sname] = get_stat_val(periods, pk, keys)

    # Lineups & formations & ratings
    lineup = d.get("content", {}).get("lineup", {})
    ht_lineup = lineup.get("homeTeam", {})
    at_lineup = lineup.get("awayTeam", {})
    h_form = ht_lineup.get("formation")
    a_form = at_lineup.get("formation")

    def extract_key_players(team_lineup):
        starters = team_lineup.get("starters", [])
        subs = team_lineup.get("subs", [])
        gk = None
        top_players = []
        worst_players = []
        for p in starters:
            name = p.get("name", "")
            pos = p.get("positionId")
            rating = p.get("performance", {}).get("rating")
            if pos == 11 or p.get("usualPlayingPositionId") == 0:
                gk = {"name": name, "rating": rating}
            if rating is not None:
                top_players.append((float(rating), name))
        top_players.sort(reverse=True)
        sub_used = []
        for p in subs:
            ev = p.get("performance", {}).get("substitutionEvents", [])
            if ev:
                r = p.get("performance", {}).get("rating")
                sub_used.append(f"{p.get('name')} ({ev[0].get('time')}', r={r})")
        return {
            "gk": gk,
            "top3": top_players[:3],
            "bottom2": top_players[-2:] if len(top_players) >= 2 else top_players,
            "subs_used": sub_used,
            "unavailable": [u.get("name") for u in team_lineup.get("unavailable", [])][:8],
        }

    # Shots list (for checking shot quality / timeline)
    shots_raw = d.get("content", {}).get("shotmap", {}).get("shots", [])
    h_shots_2h = [s for s in shots_raw if s.get("teamId") == home_id and (s.get("min") or 0) > 45]
    a_shots_2h = [s for s in shots_raw if s.get("teamId") == away_id and (s.get("min") or 0) > 45]

    return {
        "num": num,
        "id": mid,
        "league": info["league"],
        "home": home_name,
        "away": away_name,
        "score_ft": score_str,
        "score_ht": ht_score,
        "formations": f"{h_form} vs {a_form}",
        "goals": goals,
        "red_cards": red_cards,
        "missed_pens": missed_pens,
        "yellow_counts": yellow_counts,
        "stats": stats_out,
        "home_players": extract_key_players(ht_lineup),
        "away_players": extract_key_players(at_lineup),
        "shots_2h_count": {"home": len(h_shots_2h), "away": len(a_shots_2h)},
    }


results = {}
lines = []
for num in TARGET_NUMS:
    r = parse_match(num)
    results[num] = r
    s1 = r["stats"]["FirstHalf"]
    s2 = r["stats"]["SecondHalf"]
    sa = r["stats"]["All"]
    lines.append(
        f"=== #{num} {r['home']} {r['score_ft']} {r['away']} (MT: {r['score_ht']}) | {r['league']} | {r['formations']} ==="
    )
    lines.append(f"  Goals: {' ; '.join(r['goals']) if r['goals'] else 'NONE'}")
    if r["red_cards"]:
        lines.append(f"  RED CARDS: {' ; '.join(r['red_cards'])}")
    if r["missed_pens"]:
        lines.append(f"  MISSED PENS: {' ; '.join(r['missed_pens'])}")
    lines.append(
        f"  Yellows: H={r['yellow_counts']['home']} / A={r['yellow_counts']['away']} | Fouls: {sa['fouls']} | Corners: 1H={s1['corners']} 2H={s2['corners']} All={sa['corners']}"
    )
    lines.append(f"  Poss: 1H={s1['possession']} 2H={s2['possession']} All={sa['possession']}")
    lines.append(
        f"  xG: 1H={s1['xg']} 2H={s2['xg']} All={sa['xg']} | Open={sa['xg_open']} SP={sa['xg_sp']} xGOT={sa['xgot']}"
    )
    lines.append(
        f"  BigCh: 1H={s1['big_chances']} 2H={s2['big_chances']} All={sa['big_chances']} (missed={sa['big_chances_missed']})"
    )
    lines.append(
        f"  Shots: 1H={s1['shots']} (onT={s1['shots_on_target']}) | 2H={s2['shots']} (onT={s2['shots_on_target']}) | All={sa['shots']} (inBox={sa['shots_inside_box']}, onT={sa['shots_on_target']}, blk={sa['blocked_shots']}) | Saves={sa['gk_saves']}"
    )
    lines.append(
        f"  Home GK={r['home_players']['gk']} | Top={r['home_players']['top3']} | Bot={r['home_players']['bottom2']}"
    )
    lines.append(
        f"  Away GK={r['away_players']['gk']} | Top={r['away_players']['top3']} | Bot={r['away_players']['bottom2']}"
    )
    lines.append("")

(BASE / "parsed_12_matches.json").write_text(
    json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
)
summary_txt = "\n".join(lines)
(BASE / "parsed_12_matches.txt").write_text(summary_txt, encoding="utf-8")
print(summary_txt)
