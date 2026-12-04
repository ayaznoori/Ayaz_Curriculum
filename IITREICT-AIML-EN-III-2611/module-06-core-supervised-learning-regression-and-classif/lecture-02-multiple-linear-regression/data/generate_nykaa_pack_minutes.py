#!/usr/bin/env python3
"""Generate nykaa_pack_minutes.csv — 120 rows, invented for teaching."""
from __future__ import annotations

import random
from pathlib import Path

import pandas as pd

SEED = 2618
N = 120
OUT = Path(__file__).resolve().parent / "nykaa_pack_minutes.csv"


def main() -> None:
    rng = random.Random(SEED)
    rows = []
    for i in range(1, N + 1):
        distance_km = round(rng.uniform(0.6, 9.2), 2)
        if i in {8, 88}:  # ties
            distance_km = 3.5
        item_count = rng.randint(1, 11)
        if i in {33, 101}:  # outliers
            item_count = 12
        units_volume_cm3 = round(item_count * rng.uniform(44, 56) + rng.gauss(0, 25), 1)
        units_volume_cm3 = max(40.0, units_volume_cm3)
        gift_wrap_flag = 1 if rng.random() < 0.28 else 0
        base = 4.5 + 1.15 * distance_km + 0.82 * item_count + 2.4 * gift_wrap_flag
        pack_minutes = round(base + rng.gauss(0, 0.9), 2)
        pack_minutes = max(5.0, min(pack_minutes, 28.0))
        rows.append(
            {
                "pack_id": f"NK{i:04d}",
                "distance_km": distance_km,
                "item_count": item_count,
                "units_volume_cm3": units_volume_cm3,
                "gift_wrap_flag": gift_wrap_flag,
                "pack_minutes": pack_minutes,
            }
        )
    df = pd.DataFrame(rows)
    assert len(df) == N
    assert df["pack_id"].is_unique
    corr = df["item_count"].corr(df["units_volume_cm3"])
    assert corr > 0.9, corr
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print("wrote", OUT, "rows", len(df), "corr_ic_vol", round(corr, 3))


if __name__ == "__main__":
    main()