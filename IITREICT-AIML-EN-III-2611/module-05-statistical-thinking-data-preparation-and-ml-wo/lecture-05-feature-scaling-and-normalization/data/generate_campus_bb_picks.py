#!/usr/bin/env python3
"""Generate campus_bb_picks.csv — 120 rows, fixed seed, invented for teaching."""
from __future__ import annotations

import random
from pathlib import Path

import pandas as pd

SEED = 1633
N = 120
OUT = Path(__file__).resolve().parent / "campus_bb_picks.csv"


def main() -> None:
    rng = random.Random(SEED)
    rows = []
    for i in range(1, N + 1):
        aisle_walk_m = round(rng.uniform(8, 92), 1)
        weight_g = rng.randint(120, 4200)
        if i in {12, 67, 108}:  # heavy outliers
            weight_g = rng.randint(4400, 5200)
        sku_count = rng.randint(1, 14)
        if i in {55, 56}:  # tie aisle values
            aisle_walk_m = 40.0
        rush = 1 if rng.random() < 0.22 else 0
        base = 0.04 * weight_g + 0.35 * aisle_walk_m + sku_count * 1.8 + rush * 7
        pick_time = int(round(base + rng.gauss(0, 4)))
        pick_time = max(18, min(pick_time, 240))
        delay_flag = 1 if pick_time > 85 else 0
        rows.append(
            {
                "pick_id": f"BB{i:04d}",
                "aisle_walk_m": aisle_walk_m,
                "weight_g": weight_g,
                "sku_count": sku_count,
                "rush_flag": rush,
                "pick_time_sec": pick_time,
                "delay_flag": delay_flag,
            }
        )
    df = pd.DataFrame(rows)
    assert len(df) == N
    assert df["pick_id"].is_unique
    assert df["delay_flag"].sum() >= 18
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print("wrote", OUT, "rows", len(df), "delay_rate", round(df["delay_flag"].mean(), 3))


if __name__ == "__main__":
    main()