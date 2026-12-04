#!/usr/bin/env python3
"""Generate 120 invented Meesho-style reseller rows (seed 2611)."""
from pathlib import Path

import numpy as np
import pandas as pd

RNG = np.random.default_rng(2611)
N = 120
ROOT = Path(__file__).resolve().parent

# Three latent segments: hobby, power, risk
n_per = [42, 40, 38]
segments = np.array(["hobby"] * n_per[0] + ["power"] * n_per[1] + ["risk"] * n_per[2])
RNG.shuffle(segments)

rows = []
for i, seg in enumerate(segments.tolist()):
    if seg == "hobby":
        active = int(RNG.integers(3, 12))
        orders = int(RNG.integers(2, 18))
        ret = float(RNG.uniform(0.02, 0.12))
        aov = float(RNG.uniform(180, 420))
    elif seg == "power":
        active = int(RNG.integers(18, 30))
        orders = int(RNG.integers(55, 130))
        ret = float(RNG.uniform(0.05, 0.18))
        aov = float(RNG.uniform(320, 780))
    else:
        active = int(RNG.integers(8, 22))
        orders = int(RNG.integers(20, 70))
        ret = float(RNG.uniform(0.22, 0.48))
        aov = float(RNG.uniform(250, 650))
    rows.append(
        {
            "reseller_id": 4001 + i,
            "active_days_30": active,
            "orders_30": orders,
            "return_rate": round(ret, 3),
            "avg_order_value_inr": round(aov, 1),
        }
    )

df = pd.DataFrame(rows)
# Edge: one outlier hobby with high orders; two tied order counts
df.loc[5, "orders_30"] = 95
df.loc[17, "orders_30"] = 40
df.loc[88, "orders_30"] = 40
df.loc[0, "return_rate"] = 0.001

out = ROOT / "meesho_reseller_activity.csv"
df.to_csv(out, index=False)
print("wrote", out, "rows", len(df))