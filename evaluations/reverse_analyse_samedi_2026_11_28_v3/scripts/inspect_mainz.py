import json
from pathlib import Path

d = json.loads(
    Path(
        r"c:\Users\OmniM\Code\Football-analysis\evaluations\reverse_analyse_samedi_2026_11_28_v3\data_postmatch\17_5881238.json"
    ).read_text(encoding="utf-8")
)
lu = d["content"]["lineup"]
for side in ["homeTeam", "awayTeam"]:
    t = lu[side]
    print(f"=== {t['name']} ({t.get('formation')}) ===")
    for p in t["starters"]:
        ev = [e["time"] for e in p.get("performance", {}).get("substitutionEvents", [])]
        print(
            f"  STARTER {p['name']} (pos={p.get('positionId')}, r={p.get('performance', {}).get('rating')}, sub={ev})"
        )
    for p in t["subs"]:
        ev = [e["time"] for e in p.get("performance", {}).get("substitutionEvents", [])]
        if ev:
            print(f"  SUB_IN  {p['name']} (r={p.get('performance', {}).get('rating')}, min={ev})")
    print(
        "  Unused key subs:",
        [p["name"] for p in t["subs"] if not p.get("performance", {}).get("substitutionEvents")],
    )

shots = d["content"]["shotmap"]["shots"]
hid = d["header"]["teams"][0]["id"]
print("\n=== MAINZ SHOTS ===")
for s in shots:
    if s["teamId"] == hid:
        print(
            f"  {s['min']:>2}' {s['playerName']:22s} | {str(s.get('eventType')):12s} | {str(s.get('situation')):14s} | xg={s.get('expectedGoals')} xgot={s.get('expectedGoalsOnTarget')} blk={s.get('isBlocked')}"
        )

print("\n=== UNION SHOTS ===")
for s in shots:
    if s["teamId"] != hid:
        print(
            f"  {s['min']:>2}' {s['playerName']:22s} | {str(s.get('eventType')):12s} | {str(s.get('situation')):14s} | xg={s.get('expectedGoals')} xgot={s.get('expectedGoalsOnTarget')} blk={s.get('isBlocked')}"
        )

periods = d["content"]["stats"]["Periods"]
for pk in ["FirstHalf", "SecondHalf", "All"]:
    print(f"\n--- {pk} ---")
    for g in periods[pk]["stats"]:
        for it in g["stats"]:
            if it["title"] in [
                "Accurate passes",
                "Accurate crosses",
                "Duels won",
                "Aerial duels won",
                "Tackles won",
                "Blocked shots",
                "Clearances",
                "Big chances",
                "Expected goals (xG)",
                "xG open play",
                "xG set play",
                "Total shots",
                "Shots on target",
                "Shots inside box",
                "Shots outside box",
                "Keeper saves",
                "Touches in opposition box",
            ]:
                print(f"  {it['title']}: {it['stats']}")
