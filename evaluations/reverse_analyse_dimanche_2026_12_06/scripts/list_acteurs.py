#!/usr/bin/env python3
"""Liste les faits acteurs des résumés de lots au-delà d'un numéro de match."""
import json
import pathlib
import sys

base = pathlib.Path(__file__).resolve().parents[1]
floor = int(sys.argv[1]) if len(sys.argv) > 1 else 0
for path in sorted(base.glob("_resume_batch*.json")):
    data = json.loads(path.read_text(encoding="utf-8"))
    for match in data["matchs"]:
        if int(match["num"]) < floor:
            continue
        for act in match.get("acteurs", []) or []:
            print(f"{match['num']}|{act.get('type')}|{act.get('nom')}|{(act.get('fait') or '')[:230]}")
