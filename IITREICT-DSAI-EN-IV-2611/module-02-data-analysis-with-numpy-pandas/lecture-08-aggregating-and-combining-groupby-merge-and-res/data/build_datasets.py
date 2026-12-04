#!/usr/bin/env python3
"""Clean restaurants plus area notes table for lecture 08."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
SRC = ROOT.parents[1] / (
    "lecture-06-cleaning-data-i-missing-values-duplicates-and-o/data/campus_restaurants.csv"
)


def clean_restaurants(df: pd.DataFrame) -> pd.DataFrame:
    out = df.drop_duplicates(subset=["restaurant_name", "area"], keep="first")
    out = out.dropna(subset=["votes"])
    rating = pd.to_numeric(out["rating"], errors="coerce")
    out = out.copy()
    out["rating"] = rating.fillna(rating.median())
    cost = pd.to_numeric(out["cost_for_two"], errors="coerce")
    q1, q3 = cost.quantile(0.25), cost.quantile(0.75)
    hi = q3 + 1.5 * (q3 - q1)
    out["cost_for_two"] = cost.clip(upper=hi)
    out["online_order"] = out["online_order"].replace("", "No").fillna("No")
    return out.reset_index(drop=True)


def main() -> None:
    raw = pd.read_csv(SRC)
    restaurants = clean_restaurants(raw)
    restaurants.to_csv(ROOT / "campus_restaurants.csv", index=False)

    areas = (
        restaurants.groupby("area", as_index=False)
        .agg(venue_count=("restaurant_name", "count"), avg_rating=("rating", "mean"))
        .round({"avg_rating": 2})
    )
    notes = pd.DataFrame(
        {
            "area": areas["area"],
            "footfall_note": [
                "High at lunch",
                "Busy weekends",
                "Quiet mornings",
                "Evening peak",
                "Student rush",
            ][: len(areas)],
            "parking_slots": [12, 8, 20, 6, 10][: len(areas)],
        }
    )
    notes.to_csv(ROOT / "campus_area_notes.csv", index=False)
    print("restaurants", len(restaurants), "areas", len(notes))


if __name__ == "__main__":
    main()