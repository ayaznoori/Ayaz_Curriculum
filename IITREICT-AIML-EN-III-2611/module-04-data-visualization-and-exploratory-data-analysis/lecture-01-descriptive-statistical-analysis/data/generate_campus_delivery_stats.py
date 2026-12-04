#!/usr/bin/env python3
"""Invented Swiggy-style campus delivery slips — 120 rows, seed 2611."""
import csv
import random
from pathlib import Path

random.seed(2611)
ROOT = Path(__file__).resolve().parent
ZONES = ["North", "East", "South", "West"]
rows = []
for i in range(1, 121):
    zone = ZONES[(i - 1) % 4]
    distance = round(random.uniform(0.8, 6.5), 2)
    base = 14 + distance * 3.2 + random.gauss(0, 2.5)
    delivery = max(12, round(base))
    if random.random() < 0.04:
        delivery = random.randint(52, 68)
    basket = random.choice([149, 199, 249, 299, 349, 399, 449, 499])
    if random.random() < 0.12:
        basket = random.choice([149, 149, 199, 199])
    rain = 1 if random.random() < 0.28 else 0
    if rain:
        delivery = delivery + random.randint(3, 9)
    rows.append(
        {
            "order_id": f"SW{i:04d}",
            "zone": zone,
            "delivery_minutes": delivery,
            "distance_km": distance,
            "basket_rupees": basket,
            "rain_flag": rain,
        }
    )
outliers = [18, 47, 89, 104]
for idx in outliers:
    rows[idx - 1]["delivery_minutes"] = random.choice([58, 61, 64, 67])
rows[0]["basket_rupees"] = 149
rows[1]["basket_rupees"] = 149
rows[2]["basket_rupees"] = 199
rows[3]["basket_rupees"] = 199

path = ROOT / "campus_delivery_stats.csv"
with path.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)
print("wrote", path, "rows", len(rows))