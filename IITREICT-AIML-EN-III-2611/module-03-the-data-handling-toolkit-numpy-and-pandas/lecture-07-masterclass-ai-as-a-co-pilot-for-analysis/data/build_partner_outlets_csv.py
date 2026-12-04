#!/usr/bin/env python3
"""Build food_partner_outlets_messy.csv — 120 rows, fixed seed."""
import csv
import random
from datetime import date, timedelta

random.seed(42)

CITIES = [
    ("bangalore", "Bengaluru", "BLR"),
    ("hyderabad", "Hyderabad", "HYD"),
    ("pune", "Pune", "PUN"),
    ("chennai", "Chennai", "CHN"),
]
ZONES = ["north zone", "North", "south zone", "South", "east", "west zone"]

rows = []
for i in range(1, 121):
    outlet = f"OUT-{i:03d}"
    city_pack = CITIES[(i - 1) % len(CITIES)]
    city = city_pack[i % 3]
    zone = ZONES[i % len(ZONES)]
    base_rating = round(3.0 + (i % 20) * 0.1, 1)
    if i % 17 == 0:
        rating_text = "unknown"
    elif i % 5 == 0:
        rating_text = f" {base_rating} stars "
    else:
        rating_text = str(base_rating)

    orders = 800 + (i * 13) % 900
    if i % 11 == 0:
        monthly_orders_txt = "n/a"
    elif i % 7 == 0:
        monthly_orders_txt = f"{orders:,} orders"
    else:
        monthly_orders_txt = str(orders)

    start = date(2023, 1, 1) + timedelta(days=i * 9)
    if i % 13 == 0:
        live_since = "TBD"
    elif i % 6 == 0:
        live_since = start.strftime("%d-%m-%Y")
    else:
        live_since = start.strftime("%Y-%m-%d")

    rows.append(
        {
            "outlet_code": outlet,
            "city_name": city,
            "zone_label": zone,
            "rating_text": rating_text,
            "monthly_orders_txt": monthly_orders_txt,
            "live_since": live_since,
        }
    )

path = "food_partner_outlets_messy.csv"
with open(path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)
print(len(rows), path)