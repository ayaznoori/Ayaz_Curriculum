"""Generate 120-row invented Meesho-style reseller engagement file (seed 42)."""
import csv
from pathlib import Path

import numpy as np

RNG = np.random.default_rng(42)
OUT = Path(__file__).resolve().parent / "meesho_reseller_engagement.csv"

rows = []
for i in range(1, 121):
    rid = f"R{i:03d}"
    monthly_orders = int(RNG.integers(5, 180))
    avg_basket_inr = int(RNG.integers(120, 950))
    return_rate_pct = round(float(RNG.uniform(0, 22)), 1)
    wishlist_saves = int(RNG.integers(0, 60))
    rows.append(
        {
            "reseller_id": rid,
            "monthly_orders": monthly_orders,
            "avg_basket_inr": avg_basket_inr,
            "return_rate_pct": return_rate_pct,
            "wishlist_saves": wishlist_saves,
        }
    )

# Planned edge cases (overwrite specific rows)
rows[0] = {**rows[0], "monthly_orders": 12, "avg_basket_inr": 220}  # small
rows[1] = {**rows[1], "monthly_orders": 175, "avg_basket_inr": 910}  # large
rows[2] = {**rows[2], "monthly_orders": 40, "avg_basket_inr": 500, "return_rate_pct": 0.0}
rows[3] = {**rows[3], "monthly_orders": 40, "avg_basket_inr": 500, "return_rate_pct": 5.0}  # tie on 2D
rows[4] = {**rows[4], "monthly_orders": 165, "avg_basket_inr": 88}  # many orders, tiny basket
rows[5] = {**rows[5], "monthly_orders": 8, "avg_basket_inr": 880}  # few orders, huge basket
rows[6] = {**rows[6], "monthly_orders": 0, "avg_basket_inr": 0, "wishlist_saves": 0}  # zero vector slice

fieldnames = list(rows[0].keys())
with OUT.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    w.writerows(rows)

print(f"wrote {len(rows)} rows to {OUT.name}")