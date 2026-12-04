import json
import urllib.request
from pathlib import Path

BASE = Path(
    r"c:\Users\OmniM\Code\Football-analysis\evaluations\reverse_analyse_samedi_2026_11_28_v3\data_postmatch"
)
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json",
}


def get_json(url: str) -> dict:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


REMAINING = [
    ("04", "Angers", "Lens"),
    ("14", "Torino", "Lazio"),
    ("03", "Ipswich", "Aston Villa"),
    ("11", "Elche", "Atlético"),
    ("20", "Stuttgart", "Frankfurt"),
    ("32", "Motherwell", "Hibernian"),
    ("05", "Paris Saint-Germain", "Lorient"),
    ("06", "Le Mans", "Lille"),
    ("07", "Nice", "Troyes"),
    ("08", "Le Havre", "Strasbourg"),
    ("15", "Inter", "Genoa"),
    ("12", "Real Madrid", "Alavés"),
]

data = get_json("https://www.fotmob.com/api/data/matches?date=20261128")
found = {}
for league in data.get("leagues", []):
    for m in league.get("matches", []):
        h = m.get("home", {}).get("name", "")
        a = m.get("away", {}).get("name", "")
        for num, hs, as_ in REMAINING:
            if hs.lower() in h.lower() and as_.lower() in a.lower():
                st = m.get("status", {})
                found[num] = {
                    "num": num,
                    "id": m.get("id"),
                    "league": league.get("name", ""),
                    "home": h,
                    "away": a,
                    "started": st.get("started"),
                    "finished": st.get("finished"),
                    "scoreStr": st.get("scoreStr"),
                    "liveTime": st.get("liveTime", {}).get("short"),
                }

finished_now = []
for num, hs, as_ in REMAINING:
    info = found.get(num)
    if not info:
        continue
    tag = (
        "FINISHED"
        if info["finished"]
        else (f"LIVE({info['liveTime']})" if info["started"] else "UPCOMING")
    )
    print(f"#{num} [{tag}] id={info['id']} | {info['home']} vs {info['away']} | {info['scoreStr']}")
    if info["finished"]:
        finished_now.append(info)


def get_stat_val(periods_dict, period_key, keys):
    p = periods_dict.get(period_key, {})
    for group in p.get("stats", []):
        for item in group.get("stats", []):
            if (item.get("key") or item.get("title")) in keys:
                return item.get("stats")
    return None


for info in finished_now:
    num = info["num"]
    mid = info["id"]
    d = get_json(f"https://www.fotmob.com/api/data/matchDetails?matchId={mid}")
    (BASE / f"{num}_{mid}.json").write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    print(
        f"\n================ DETAILED #{num} {info['home']} {info['scoreStr']} {info['away']} ================"
    )
    lu = d["content"]["lineup"]
    for side in ["homeTeam", "awayTeam"]:
        t = lu[side]
        print(f"--- {t['name']} ({t.get('formation')}) ---")
        for p in t["starters"]:
            ev = [e["time"] for e in p.get("performance", {}).get("substitutionEvents", [])]
            print(
                f"  STARTER {p['name']:22s} (r={p.get('performance', {}).get('rating')}, sub={ev})"
            )
        for p in t["subs"]:
            ev = [e["time"] for e in p.get("performance", {}).get("substitutionEvents", [])]
            if ev:
                print(
                    f"  SUB_IN  {p['name']:22s} (r={p.get('performance', {}).get('rating')}, min={ev})"
                )
    print("--- EVENTS ---")
    for ev in d["content"]["matchFacts"]["events"]["events"]:
        t = ev.get("type")
        side = "HOME" if ev.get("isHome") else "AWAY"
        tm = ev.get("timeStr") or str(ev.get("time"))
        if t == "Goal":
            print(
                f"  {tm}' GOAL {side} {ev.get('player', {}).get('name')} [{ev.get('newScore')}] (ast: {ev.get('assistStr')})"
            )
        elif t == "Card" and ("Red" in str(ev.get("card"))):
            print(f"  {tm}' RED  {side} {ev.get('player', {}).get('name')} ({ev.get('card')})")
        elif t == "MissedPenalty":
            print(f"  {tm}' MISS_PEN {side} {ev.get('player', {}).get('name')}")
    periods = d["content"]["stats"]["Periods"]
    for pk in ["FirstHalf", "SecondHalf", "All"]:
        print(f"--- {pk} ---")
        for g in periods[pk]["stats"]:
            for it in g["stats"]:
                if it["title"] in [
                    "Ball possession",
                    "Expected goals (xG)",
                    "xG open play",
                    "xG set play",
                    "xG on target (xGOT)",
                    "Big chances",
                    "Big chances missed",
                    "Total shots",
                    "Shots on target",
                    "Shots inside box",
                    "Blocked shots",
                    "Corners",
                    "Fouls committed",
                    "Keeper saves",
                    "Duels won",
                    "Clearances",
                ]:
                    print(f"  {it['title']}: {it['stats']}")
    shots = d["content"]["shotmap"]["shots"]
    hid = d["header"]["teams"][0]["id"]
    print("--- GOALS & BIG SHOTS ---")
    for s in shots:
        side = "H" if s["teamId"] == hid else "A"
        if s.get("eventType") == "Goal" or (s.get("expectedGoals") or 0) >= 0.25:
            print(
                f"  {s['min']:>2}' {side} {s['playerName']:22s} | {str(s.get('eventType')):12s} | {str(s.get('situation')):14s} | xg={round(s.get('expectedGoals') or 0, 3)} xgot={round(s.get('expectedGoalsOnTarget') or 0, 3)}"
            )
