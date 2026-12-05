# -*- coding: utf-8 -*-
"""Compute exact venue splits from summary_XX.json records (pre-match, data already < kickoff)."""
import json, glob, os

PACK = r"C:\Users\OmniM\AppData\Local\Temp\opencode\pack_05_12_2026\data_prematch"

def summarize(records, venue):
    sel = [r for r in records if (r["is_home"] if venue == "home" else not r["is_home"])]
    n = len(sel)
    if n == 0:
        return "aucun match"
    def s(key):
        return sum(r[key] for r in sel)
    gf, ga = s("gf"), s("ga")
    h1f, h1a = s("h1_gf"), s("h1_ga")
    h2f, h2a = s("h2_gf"), s("h2_ga")
    wins = sum(1 for r in sel if r["gf"] > r["ga"])
    draws = sum(1 for r in sel if r["gf"] == r["ga"])
    losses = sum(1 for r in sel if r["gf"] < r["ga"])
    pts = 3 * wins + draws
    btts = sum(1 for r in sel if r["gf"] > 0 and r["ga"] > 0)
    cs = sum(1 for r in sel if r["ga"] == 0)
    fail = sum(1 for r in sel if r["gf"] == 0)
    dist_f = {k: sum(1 for r in sel if r["gf"] == k) for k in (0, 1, 2, 3)}
    dist_f["4+"] = sum(1 for r in sel if r["gf"] >= 4)
    dist_a = {k: sum(1 for r in sel if r["ga"] == k) for k in (0, 1, 2, 3)}
    dist_a["4+"] = sum(1 for r in sel if r["ga"] >= 4)
    zero_ht = sum(1 for r in sel if r["h1_gf"] == 0 and r["h1_ga"] == 0)
    ht_lead = sum(1 for r in sel if r["h1_gf"] > r["h1_ga"])
    ht_draw = sum(1 for r in sel if r["h1_gf"] == r["h1_ga"])
    ht_trail = sum(1 for r in sel if r["h1_gf"] < r["h1_ga"])
    first_goal = sum(1 for r in sel if r["h1_first_goal"] == 1)
    first_goal_against = sum(1 for r in sel if r["h1_first_goal"] == -1)
    cor_f = s("corners_for"); cor_a = s("corners_against")
    h1_cor_f = s("h1_cor_for"); h1_cor_a = s("h1_cor_against")
    h2_cor_f = s("h2_cor_for"); h2_cor_a = s("h2_cor_against")
    yel = s("yellow_for"); red = s("red_for"); fouls = s("fouls_for")
    bc_f = s("big_chances_for"); bc_a = s("big_chances_against")
    xgf = s("h1_xg_for") + s("h2_xg_for"); xga = s("h1_xg_against") + s("h2_xg_against")
    sub_min = [r["first_tactical_sub_min"] for r in sel if r.get("first_tactical_sub_min")]
    ht_subs = s("halftime_subs")
    bench_gf = s("bench_gf")
    lines = [
        f"  {n} matchs | {wins}V {draws}N {losses}D ({pts} pts, {pts/n:.2f}/match) | buts {gf}:{ga} "
        f"({gf/n:.2f} marques / {ga/n:.2f} encaisses)",
        f"  1re MT {h1f}:{h1a} | 2e MT {h2f}:{h2a} | 0-0 a la pause {zero_ht}/{n} ({100*zero_ht/n:.0f}%) | "
        f"MT mene {ht_lead}/nul {ht_draw}/menee {ht_trail} | 1er but pour {first_goal} / contre {first_goal_against}",
        f"  BTTS {btts}/{n} ({100*btts/n:.0f}%) | cage inviolee {cs}/{n} ({100*cs/n:.0f}%) | sans marquer {fail}/{n}",
        f"  marques {dist_f} | encaisses {dist_a}",
        f"  xG {xgf/n:.2f} / xGA {xga/n:.2f} | grosses occasions {bc_f/n:.2f} creees / {bc_a/n:.2f} subies",
        f"  corners {cor_f/n:.2f} obtenus ({h1_cor_f/n:.2f} 1re MT / {h2_cor_f/n:.2f} 2e MT) vs "
        f"{cor_a/n:.2f} concedes ({h1_cor_a/n:.2f} 1re / {h2_cor_a/n:.2f} 2e)",
        f"  jaunes {yel} | rouges {red} | fautes {fouls} ({fouls/n:.1f}/match) | "
        f"1er changement moyen {sum(sub_min)/len(sub_min):.0f}' | changements a la pause {ht_subs} | buts du banc {bench_gf}",
    ]
    return "\n".join(lines)

for path in sorted(glob.glob(os.path.join(PACK, "summary_*.json"))):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    print("=" * 100)
    print(f"{d['prefix']} : {d['home']} vs {d['away']} ({d['competition']}, {d['kickoff_utc']})")
    print(f"-- DOMICILE {d['home']} ({len(d['home_records'])} matchs en cache) --")
    print(summarize(d["home_records"], "home"))
    print(f"-- EXTERIEUR {d['away']} ({len(d['away_records'])} matchs en cache) --")
    print(summarize(d["away_records"], "away"))
