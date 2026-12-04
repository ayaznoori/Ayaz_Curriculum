#!/usr/bin/env python3
"""Invented campus quick-commerce orders for lecture 09 (seed frozen)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
BLOCKS = [
    "North Gate",
    "Library Wing",
    "Sports Complex",
    "Hostel Quad",
    "Admin Block",
]
CATEGORIES = ["Snacks", "Beverages", "Staples", "Personal", "Dairy"]


def main() -> None:
    rng = np.random.default_rng(261109)
    n = 120
    block_name = rng.choice(BLOCKS, size=n)
    product_category = rng.choice(CATEGORIES, size=n)
    units = rng.integers(1, 25, size=n)
    unit_price = rng.integers(20, 180, size=n)
    line_total_rupees = units * unit_price
    unit_rating = rng.uniform(3.0, 4.8, size=n).round(2)
    # eight ratings missing for teaching (filled in lecture with median)
    miss_ix = rng.choice(n, size=8, replace=False)
    unit_rating = unit_rating.astype(object)
    unit_rating[miss_ix] = np.nan

    orders = pd.DataFrame(
        {
            "order_line_id": [f"OL{i:04d}" for i in range(1, n + 1)],
            "block_name": block_name,
            "product_category": product_category,
            "units": units,
            "unit_rating": unit_rating,
            "line_total_rupees": line_total_rupees,
        }
    )
    # Hostel Quad gets higher units on purpose
    boost = orders["block_name"] == "Hostel Quad"
    orders.loc[boost, "units"] = orders.loc[boost, "units"] + 12

    rating_num = pd.to_numeric(orders["unit_rating"], errors="coerce")
    orders["unit_rating"] = rating_num.fillna(rating_num.median()).round(2)

    orders.to_csv(ROOT / "campus_quick_orders.csv", index=False)

    notes = pd.DataFrame(
        {
            "block_name": BLOCKS,
            "rush_note": [
                "Evening rush",
                "Quiet afternoons",
                "Match-day spike",
                "Late-night peak",
                "Office hour lull",
            ],
            "locker_count": [14, 9, 18, 22, 7],
        }
    )
    notes.to_csv(ROOT / "campus_block_notes.csv", index=False)
    print("orders", len(orders), "notes", len(notes))


if __name__ == "__main__":
    main()