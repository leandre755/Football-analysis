import json
import sys
import urllib.request
from pathlib import Path

OUT_DIR = Path(
    r"c:\Users\OmniM\Code\Football-analysis\evaluations\reverse_analyse_samedi_2026_11_28_v3\data_postmatch"
)
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json",
}


def get_json(url: str) -> dict:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


# Our 25 matches mapped by (num, home_substr, away_substr)
MATCHES = [
    ("09", "Real Betis", "Rayo Vallecano"),
    ("13", "Frosinone", "Parma"),
    ("16", "Hamburger", "Bayern"),
    ("17", "Mainz", "Union Berlin"),
    ("18", "Köln", "Elversberg"),
    ("19", "Paderborn", "Schalke"),
    ("01", "Manchester United", "Brentford"),
    ("02", "Leeds", "Coventry"),
    ("28", "Rangers", "Falkirk"),
    ("29", "Aberdeen", "Dundee"),
    ("30", "Dundee United", "St. Johnstone"),
    ("31", "St. Mirren", "Kilmarnock"),
    ("10", "Málaga", "Athletic"),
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
    lname = league.get("name", "")
    for m in league.get("matches", []):
        h = m.get("home", {}).get("name", "")
        a = m.get("away", {}).get("name", "")
        for num, hs, as_ in MATCHES:
            if hs.lower() in h.lower() and as_.lower() in a.lower():
                st = m.get("status", {})
                found[num] = {
                    "num": num,
                    "id": m.get("id"),
                    "league": lname,
                    "home": h,
                    "away": a,
                    "utcTime": st.get("utcTime"),
                    "started": st.get("started"),
                    "finished": st.get("finished"),
                    "scoreStr": st.get("scoreStr"),
                    "reason": st.get("reason", {}).get("short"),
                }

print(f"Found {len(found)} / {len(MATCHES)} matches on FotMob 20261128:")
finished_nums = []
for num, hs, as_ in MATCHES:
    info = found.get(num)
    if not info:
        print(f"  #{num} {hs} vs {as_} -> NOT FOUND")
        continue
    status_tag = "FINISHED" if info["finished"] else ("LIVE" if info["started"] else "UPCOMING")
    print(
        f"  #{num} [{status_tag}] id={info['id']} | {info['home']} vs {info['away']} | {info['scoreStr']} | utc={info['utcTime']}"
    )
    if info["finished"] and num != "09":
        finished_nums.append(num)

print(f"\nNewly finished matches to reverse-analyze: {len(finished_nums)} -> {finished_nums}")

# Save index
(OUT_DIR / "index.json").write_text(
    json.dumps(found, ensure_ascii=False, indent=2), encoding="utf-8"
)

# Fetch matchDetails for each newly finished match
for num in finished_nums:
    mid = found[num]["id"]
    try:
        details = get_json(f"https://www.fotmob.com/api/data/matchDetails?matchId={mid}")
        (OUT_DIR / f"{num}_{mid}.json").write_text(
            json.dumps(details, ensure_ascii=False), encoding="utf-8"
        )
        print(f"  Saved details for #{num} (id={mid})")
    except Exception as e:
        print(f"  ERROR fetching #{num} (id={mid}): {e}")
