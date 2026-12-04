#!/usr/bin/env python3
"""Build messy campus_restaurants.csv for lecture 06 from lecture-05 base."""
from __future__ import annotations

import shutil
from pathlib import Path

import numpy as np
import pandas as pd

RNG = np.random.default_rng(2611)
ROOT = Path(__file__).resolve().parent
SRC = ROOT.parents[1] / "lecture-05-filtering-sorting-and-deriving-columns/data/campus_restaurants.csv"
OUT = ROOT / "campus_restaurants.csv"


def main() -> None:
    df = pd.read_csv(SRC)
    n = len(df)
    assert 100 <= n <= 150, n

    # Extra missing ratings (some already blank)
    miss_rating = RNG.choice(n, size=8, replace=False)
    df.loc[miss_rating, "rating"] = np.nan

    # Missing votes and cost
    df.loc[RNG.choice(n, 6, replace=False), "votes"] = np.nan
    bad_cost_idx = RNG.choice(n, 5, replace=False)
    df.loc[bad_cost_idx, "cost_for_two"] = np.nan

    # Empty-string online_order on a few rows
    df.loc[RNG.choice(n, 4, replace=False), "online_order"] = ""

    # Duplicate rows (exact copies)
    dup_rows = df.iloc[RNG.choice(n, 5, replace=False)].copy()
    df = pd.concat([df, dup_rows], ignore_index=True)

    # Near-duplicate (same name, tiny vote diff) for drop_duplicates subset demo
    twin = df.iloc[12].copy()
    twin["votes"] = int(twin["votes"]) + 1 if pd.notna(twin["votes"]) else 201
    df = pd.concat([df, twin.to_frame().T], ignore_index=True)

    # Cost outliers for IQR (push a few very high)
    out_idx = RNG.choice(len(df), 3, replace=False)
    df.loc[out_idx, "cost_for_two"] = [4800, 5200, 6100]

    # One extreme vote outlier
    df.loc[RNG.choice(len(df), 1), "votes"] = 9999

    df.to_csv(OUT, index=False)
    print(f"wrote {OUT} rows={len(df)}")


if __name__ == "__main__":
    main()