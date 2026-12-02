#!/usr/bin/env python3
"""One-off generator, fixed seed 7. Writes data/parcels.csv: 120 SHOP-A parcels, invented for teaching.

Planned shapes:
  * packing_minutes   roughly symmetric around 30 minutes
  * delivery_hours    right-skewed: most parcels in 1-3 days, a few remote deliveries over 150 hours
  * buyer_rating      left-skewed: most ratings are 4 or 5 (counts fixed: 6, 8, 12, 30, 64)
"""
import csv
import random
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
random.seed(7)
cities = ["BLR", "MUM", "DEL", "PNQ", "HYD", "PAT"]

packing = [min(45, max(16, round(random.gauss(30, 5)))) for _ in range(120)]

hours = [round(random.lognormvariate(3.75, 0.45)) for _ in range(120)]
hours = [max(18, h) for h in hours]
hours.sort()
for i, v in enumerate([158, 171, 186, 203]):   # four remote deliveries
    hours[-(i + 1)] = v
random.shuffle(hours)

ratings = [1] * 6 + [2] * 8 + [3] * 12 + [4] * 30 + [5] * 64
random.shuffle(ratings)

rows = [(i + 1, "SHOP-A", random.choice(cities), packing[i], hours[i], ratings[i]) for i in range(120)]
with open(HERE / "parcels.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["parcel_id", "shop_code", "city_code", "packing_minutes", "delivery_hours", "buyer_rating"])
    w.writerows(rows)

n = 120
s = sorted(hours)
print("hours mean", sum(hours) / n, "median", (s[59] + s[60]) / 2, "min", s[0], "max", s[-1])
print("hours top counts", Counter(hours).most_common(4))
p = sorted(packing)
print("packing mean", sum(packing) / n, "median", (p[59] + p[60]) / 2, Counter(packing).most_common(3))
print("rating mean", sum(ratings) / n)
