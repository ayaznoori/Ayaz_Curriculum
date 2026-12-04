#!/usr/bin/env python3
"""Generate 120 daily unit rows for Seller A SHOP-A (seed 42)."""
import csv
import random
from pathlib import Path

random.seed(42)
ROOT = Path(__file__).resolve().parent
rows = []
for day in range(1, 121):
    base = random.randint(18, 42)
    surge = random.choice([0, 0, 0, 5, 8])
    units = base + surge
    block = random.choice(["N", "S", "E", "W"])
    rows.append((day, units, block))

with (ROOT / "shop_a_daily_units.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["day_id", "units_sold", "city_zone"])
    w.writerows(rows)
print("wrote", len(rows), "rows")