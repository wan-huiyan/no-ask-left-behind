#!/usr/bin/env python3
"""Count a score sheet, after checking it against the call and the saved predictions.

Usage: python3 tally.py [folder]   (folder holds score-sheet.json, call-2.md, predictions.md)
"""
import json
import re
import sys
from pathlib import Path

folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
sheet = json.loads((folder / "score-sheet.json").read_text(encoding="utf-8"))
call = (folder / "call-2.md").read_text(encoding="utf-8").splitlines()
predictions = (folder / "predictions.md").read_text(encoding="utf-8")


def on_call(time, quote):
    if not quote.strip() or not any(line.startswith(f"[{time}]") and quote in line for line in call):
        sys.exit(f"quote not found on the {time} line of call-2.md: {quote}")


saved = re.findall(r"(?m)^- (\w+): ", predictions)
scored = [p["id"] for p in sheet["predictions"]]
if sorted(saved) != sorted(scored):  # a prediction left off the sheet would raise the hit rate
    sys.exit(f"predictions.md has {', '.join(saved) or 'none'}; the score sheet has {', '.join(scored) or 'none'}")

rows, counts = [], {"specific": 0, "generic": 0, "answered": 0, "miss": 0}
for p in sheet["predictions"]:
    if f"{p['id']}: {p['text']}" not in predictions:
        sys.exit(f"{p['id']} is not in predictions.md as written")
    if p["verdict"] == "hit":
        on_call(p["time"], p["quote"])
        kind = "generic" if p["generic"] else "specific"
        label, evidence = f"{kind} hit", p["time"]
    elif p["verdict"] in ("answered", "miss"):
        kind = p["verdict"]
        label, evidence = ("answered in the deliverable" if kind == "answered" else "miss"), "-"
    else:
        sys.exit(f"{p['id']}: unknown verdict {p['verdict']!r}")
    counts[kind] += 1
    rows.append(f"{p['id']}  {label:<28} {evidence:<9} {p['text']}")

for u in sheet["unpredicted"]:
    on_call(u["time"], u["quote"])
    rows.append(f"--  {'unpredicted':<28} {u['time']:<9} {u['quote']}")

print("\n".join(rows))
print()
print(f"{sheet['call']}, {sheet['deliverable']}: {counts['specific']} of {len(sheet['predictions'])} specific hits "
      f"(+{counts['generic']} generic); {counts['answered']} answered in the deliverable; "
      f"{counts['miss']} missed; {len(sheet['unpredicted'])} unpredicted")
