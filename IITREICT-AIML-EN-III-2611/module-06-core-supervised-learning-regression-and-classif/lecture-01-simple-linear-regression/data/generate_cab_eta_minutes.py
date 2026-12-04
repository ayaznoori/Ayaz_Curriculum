#!/usr/bin/env python3
"""Generate cab_eta_extra_minutes.csv — 120 rows, invented for teaching."""
from __future__ import annotations

import random
from pathlib import Path

import pandas as pd

SEED = 2616
N = 120
TRUE_W = 2.5
OUT = Path(__file__).resolve().parent / "cab_eta_extra_minutes.csv"


def main() -> None:
    rng = random.Random(SEED)
    rows = []
    for i in range(1, N + 1):
        distance = round(rng.uniform(0.5, 12.0), 2)
        if i in {9, 63, 104}:  # smallest / largest / tie distance edge
            distance = min(distance, 0.5) if i == 9 else max(distance, 12.0)
        noise = rng.gauss(0, 0.9)
        extra = TRUE_W * distance + noise
        if i == 44:
            extra += 8.0  # one high residual outlier
        extra = round(max(0.3, extra), 2)
        rows.append(
            {
                "trip_id": f"OL{i:04d}",
                "distance_km": distance,
                "extra_eta_min": extra,
            }
        )
    df = pd.DataFrame(rows)
    assert len(df) == N
    x = df["distance_km"].to_numpy()
    y = df["extra_eta_min"].to_numpy()
    w_star = (x * y).sum() / (x * x).sum()
    assert abs(w_star - TRUE_W) < 0.15
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print("wrote", OUT, "rows", len(df), "w_star", round(float(w_star), 4))


if __name__ == "__main__":
    main()