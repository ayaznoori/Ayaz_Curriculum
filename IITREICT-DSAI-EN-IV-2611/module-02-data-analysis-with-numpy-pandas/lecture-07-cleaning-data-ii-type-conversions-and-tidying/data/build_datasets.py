#!/usr/bin/env python3
"""Messy type and category fields for lecture 07 (extends lecture-06 raw file)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

RNG = np.random.default_rng(2707)
ROOT = Path(__file__).resolve().parent
SRC = ROOT.parents[1] / (
    "lecture-06-cleaning-data-i-missing-values-duplicates-and-o/data/campus_restaurants.csv"
)
OUT = ROOT / "campus_restaurants_messy.csv"


def main() -> None:
    df = pd.read_csv(SRC)
    df = df.drop_duplicates(subset=["restaurant_name", "area"], keep="first").reset_index(drop=True)
    n = len(df)

    # Messy cost text
    cost = pd.to_numeric(df["cost_for_two"], errors="coerce")
    df["cost_for_two"] = cost.apply(lambda x: f"Rs {int(x)}" if pd.notna(x) else "")
    bad = RNG.choice(n, 6, replace=False)
    df.loc[bad[0], "cost_for_two"] = " 1,200 "
    df.loc[bad[1], "cost_for_two"] = "1200/-"
    df.loc[bad[2], "cost_for_two"] = "unknown"

    # Area label variants
    area_map = {
        "Hostel Lane": ["hostel lane", "HOSTEL LANE", "Hostel  Lane"],
        "Main Gate": ["main gate", "Main  Gate"],
        "Tech Park": ["tech park", "TechPark"],
        "Lake View": ["lake view", "LakeView"],
        "Market Road": ["market road", "MARKET ROAD"],
    }
    for std, variants in area_map.items():
        idx = df.index[df["area"] == std].tolist()
        if not idx:
            continue
        pick = RNG.choice(idx)
        df.at[pick, "area"] = RNG.choice(variants)

    # Cuisine spacing
    cui_idx = df.index[df["cuisine"] == "North Indian"].tolist()[:3]
    for i in cui_idx:
        df.at[i, "cuisine"] = RNG.choice([" north indian ", "North  Indian", "north indian"])

    yes_idx = df.index[df["online_order"] == "Yes"].tolist()[:15]
    for j, i in enumerate(yes_idx):
        df.at[i, "online_order"] = ["Y", "yes", " YES ", "Yes"][j % 4]
    no_idx = df.index[df["online_order"] == "No"].tolist()[:12]
    for j, i in enumerate(no_idx):
        df.at[i, "online_order"] = ["N", "no", " NO ", "No"][j % 4]

    # rating as strings with stray spaces
    rat = pd.to_numeric(df["rating"], errors="coerce")
    df["rating"] = rat.apply(lambda x: f" {x:.1f} " if pd.notna(x) else "")

    df = df.rename(columns={"restaurant_name": "Name", "cost_for_two": "CostForTwo"})
    df.to_csv(OUT, index=False)
    print(f"wrote {OUT} rows={len(df)} cols={list(df.columns)}")


if __name__ == "__main__":
    main()