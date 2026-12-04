#!/usr/bin/env python3
"""Generate campus_fresh_sla.csv — 120 rows, fixed seed, invented for teaching."""
from __future__ import annotations

import random
from pathlib import Path

import pandas as pd

SEED = 1522
N = 120
ZONES = ["North", "East", "South", "West"]
OUT = Path(__file__).resolve().parent / "campus_fresh_sla.csv"


def main() -> None:
    rng = random.Random(SEED)
    rows = []
    for i in range(1, N + 1):
        zone = ZONES[(i - 1) % 4]
        rain = 1 if rng.random() < 0.28 else 0
        distance = round(rng.uniform(0.8, 8.5), 2)
        basket = rng.choice([99, 149, 199, 249, 349])
        items = rng.randint(2, 14)
        base = 18 + distance * 2.4 + rain * 6 + items * 0.35
        if i in {7, 44, 91}:  # outliers
            base += 22
        delivery = int(round(base + rng.gauss(0, 3)))
        delivery = max(12, min(delivery, 58))
        sla_miss = 1 if delivery > 33 else 0
        rows.append(
            {
                "order_id": f"AM{i:04d}",
                "zone": zone,
                "delivery_minutes": delivery,
                "distance_km": distance,
                "basket_rupees": basket,
                "item_count": items,
                "rain_flag": rain,
                "sla_miss_flag": sla_miss,
            }
        )
    df = pd.DataFrame(rows)
    assert len(df) == N
    assert df["order_id"].is_unique
    assert df["sla_miss_flag"].sum() >= 20
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print("wrote", OUT, "rows", len(df), "sla_miss_rate", round(df["sla_miss_flag"].mean(), 3))


if __name__ == "__main__":
    main()