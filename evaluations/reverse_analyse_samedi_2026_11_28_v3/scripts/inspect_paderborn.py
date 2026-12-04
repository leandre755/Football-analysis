import json
from pathlib import Path

d = json.loads(
    Path(
        r"c:\Users\OmniM\Code\Football-analysis\evaluations\reverse_analyse_samedi_2026_11_28_v3\data_postmatch\19_5881239.json"
    ).read_text(encoding="utf-8")
)
lu = d["content"]["lineup"]
for side in ["homeTeam", "awayTeam"]:
    t = lu[side]
    print(f"=== {t['name']} ({t.get('formation')}) ===")
    for p in t["starters"]:
        ev = [e["time"] for e in p.get("performance", {}).get("substitutionEvents", [])]
        print(
            f"  STARTER {p['name']:22s} (pos={p.get('positionId')}, r={p.get('performance', {}).get('rating')}, sub={ev})"
        )
    for p in t["subs"]:
        ev = [e["time"] for e in p.get("performance", {}).get("substitutionEvents", [])]
        if ev:
            print(
                f"  SUB_IN  {p['name']:22s} (r={p.get('performance', {}).get('rating')}, min={ev})"
            )

shots = d["content"]["shotmap"]["shots"]
hid = d["header"]["teams"][0]["id"]
print("\n=== ALL GOALS & BIG SHOTS (CHRONOLOGICAL) ===")
for s in shots:
    side = "PAD" if s["teamId"] == hid else "S04"
    if s.get("eventType") == "Goal" or (s.get("expectedGoals") or 0) >= 0.25:
        print(
            f"  {s['min']:>2}' {side} {s['playerName']:22s} | {str(s.get('eventType')):12s} | {str(s.get('situation')):14s} | xg={round(s.get('expectedGoals') or 0, 3)} xgot={round(s.get('expectedGoalsOnTarget') or 0, 3)}"
        )

print("\n=== TIMELINE EVENTS ===")
for ev in d["content"]["matchFacts"]["events"]["events"]:
    if ev.get("type") in ["Goal", "Card", "Substitution"]:
        side = "PAD" if ev.get("isHome") else "S04"
        tm = ev.get("timeStr") or str(ev.get("time"))
        if ev.get("type") == "Goal":
            print(
                f"  {tm}' GOAL {side} {ev.get('player', {}).get('name')} [{ev.get('newScore')}] (ast: {ev.get('assistStr')})"
            )
        elif ev.get("type") == "Substitution":
            sw = ev.get("swap", [])
            if len(sw) == 2:
                print(f"  {tm}' SUB  {side} IN={sw[0].get('name')} / OUT={sw[1].get('name')}")
        elif ev.get("type") == "Card":
            print(f"  {tm}' CARD {side} {ev.get('player', {}).get('name')} ({ev.get('card')})")

periods = d["content"]["stats"]["Periods"]
for pk in ["FirstHalf", "SecondHalf", "All"]:
    print(f"\n--- {pk} ---")
    for g in periods[pk]["stats"]:
        for it in g["stats"]:
            if it["title"] in [
                "Expected goals (xG)",
                "xG open play",
                "xG set play",
                "Big chances",
                "Total shots",
                "Shots on target",
                "Shots inside box",
                "Keeper saves",
                "Duels won",
                "Aerial duels won",
                "Tackles won",
                "Clearances",
                "Touches in opposition box",
            ]:
                print(f"  {it['title']}: {it['stats']}")
