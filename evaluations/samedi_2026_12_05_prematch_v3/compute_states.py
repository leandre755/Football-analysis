# -*- coding: utf-8 -*-
"""Halftime-state feedback + 15-min goal bands per team/venue from summary_XX.json (pre-match data)."""
import json, glob, os

PACK = r"C:\Users\OmniM\AppData\Local\Temp\opencode\pack_05_12_2026\data_prematch"

def state_block(records, venue):
    sel = [r for r in records if (r["is_home"] if venue == "home" else not r["is_home"])]
    out = []
    for label, cond in (("si MENE", lambda r: r["h1_gf"] > r["h1_ga"]),
                        ("a 0-0", lambda r: r["h1_gf"] == 0 and r["h1_ga"] == 0),
                        ("si NUL 1-1+", lambda r: r["h1_gf"] == r["h1_ga"] and r["h1_gf"] > 0),
                        ("si MENEE", lambda r: r["h1_gf"] < r["h1_ga"])):
        group = [r for r in sel if cond(r)]
        if group:
            gf = sum(r["h2_gf"] for r in group); ga = sum(r["h2_ga"] for r in group)
            out.append(f"{label}: {len(group)} match(s) 2e MT {gf}:{ga}")
        else:
            out.append(f"{label}: 0 match")
    bands = []
    for i, name in enumerate(("1'-15'", "16'-30'", "31'-45+'", "46'-60'", "61'-75'", "76'-90+'")):
        gf = sum(r["goals_15m"][i][0] for r in sel); ga = sum(r["goals_15m"][i][1] for r in sel)
        bands.append(f"{name} {gf}:{ga}")
    return " | ".join(out) + "\n    tranches 15 min : " + " | ".join(bands)

for path in sorted(glob.glob(os.path.join(PACK, "summary_*.json"))):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    print("=" * 100)
    print(f"{d['prefix']} : {d['home']} vs {d['away']}")
    print(f"-- {d['home']} (DOMICILE) --\n    " + state_block(d["home_records"], "home"))
    print(f"-- {d['away']} (EXTERIEUR) --\n    " + state_block(d["away_records"], "away"))
