"""Generate seller_a_listing_lines.csv — 120 rows, seed 261017, for lecture 17."""
from pathlib import Path

import numpy as np
import pandas as pd

RNG = np.random.default_rng(261017)
CATEGORIES = ("kurta", "top", "jeans")
WEEKS = [f"2026-W{i:02d}" for i in range(1, 13)]
ROWS = []
lid = 1
for week in WEEKS:
    for _ in range(10):
        cat = RNG.choice(CATEGORIES)
        units = int(RNG.integers(1, 14))
        price = round(float(RNG.uniform(299, 1999)), 2)
        ROWS.append(
            {
                "line_id": lid,
                "shop_code": "SHOP-A",
                "category": cat,
                "week_label": week,
                "units_sold": units,
                "listing_price_inr": price,
            }
        )
        lid += 1

df = pd.DataFrame(ROWS)
# Planned edge cases for the AI cleaning prompt in Topic 4
df.loc[df["line_id"].isin([7, 41, 88]), "week_label"] = ""
df.loc[df["line_id"].isin([15, 62, 99]), "units_sold"] = np.nan
df.loc[df.index[5], "listing_price_inr"] = np.nan
out = Path(__file__).resolve().parent / "seller_a_listing_lines.csv"
df.to_csv(out, index=False)
print(len(df), df["category"].nunique(), int(df["units_sold"].isna().sum()))