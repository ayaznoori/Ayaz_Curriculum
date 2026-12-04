#!/usr/bin/env python3
"""Generate hostel_inspection_messy.csv (120 rows, seed 42)."""
import csv
import random
from datetime import date, timedelta

random.seed(42)
BLOCK_CANON = ["East", "North", "South", "West"]
BLOCK_MESSY = {
    "East": ["east block", "East Block", "EAST BLOCK", "east  block"],
    "North": ["north block", "North Block", "NORTH", "north  block"],
    "South": ["south block", "South Block", "SOUTH BLOCK", "south blk"],
    "West": ["west block", "West Block", "WEST", "west  block"],
}
START = date(2025, 1, 5)

rows = []
for i in range(120):
    room = f"H{(i % 20 + 1):03d}"
    canon = BLOCK_CANON[i % 4]
    blk = random.choice(BLOCK_MESSY[canon])
    score = random.randint(55, 98)
    score_txt = f" {score} pts " if i % 9 != 0 else f"{score}pts"
    if i % 17 == 0:
        score_txt = " n/a "
    elif i % 23 == 0:
        score_txt = "unknown"
    d = START + timedelta(days=(i * 3) % 90)
    if i % 5 == 0:
        inspect = d.strftime("%d/%m/%Y")
    elif i % 5 == 1:
        inspect = d.strftime("%d-%b-%Y")
    elif i % 5 == 2:
        inspect = f" {d.strftime('%Y-%m-%d')} "
    elif i % 5 == 3:
        inspect = d.strftime("%d %b %Y")
    else:
        inspect = d.isoformat()
    if i % 29 == 0:
        inspect = "TBD"
    elif i % 31 == 0:
        inspect = ""
    fee = random.choice([3200, 3500, 3800, 4100, 4500])
    if i % 7 == 0:
        fee_txt = f"Rs {fee}"
    elif i % 7 == 1:
        fee_txt = f"{fee:,}/-"
    elif i % 7 == 2:
        fee_txt = f" Rs {fee:,} "
    elif i % 7 == 3:
        fee_txt = str(fee)
    elif i % 7 == 4:
        fee_txt = " Rs -- "
    elif i % 7 == 5:
        fee_txt = f"INR {fee}"
    else:
        fee_txt = f"{fee}.0"
    flag = random.choice(["Y", "N", " y ", " no ", "YES", "n"])
    rows.append([room, blk, score_txt, inspect, fee_txt, flag])

out = (
    "/Users/masai/Documents/AIML courses./IITREICT-AIML-EN-III-2611/"
    "module-03-the-data-handling-toolkit-numpy-and-pandas/"
    "lecture-06-cleaning-data-ii-type-conversions-and-tidying/"
    "data/hostel_inspection_messy.csv"
)
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["RoomCode", "blk", "ScoreTxt", "InspectDt", "mess_fee_rupees", "re_inspect_flag"])
    w.writerows(rows)
print(len(rows), "rows ->", out)