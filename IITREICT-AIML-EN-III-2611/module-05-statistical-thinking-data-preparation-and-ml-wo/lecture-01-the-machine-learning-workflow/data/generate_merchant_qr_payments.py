#!/usr/bin/env python3
"""Generate 120 invented PhonePe-style merchant QR rows (fixed seed)."""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
RNG = np.random.default_rng(2611)
n = 120
merchant_types = ["kirana", "cafe", "salon", "pharmacy", "stationery"]
mt = RNG.choice(merchant_types, n, p=[0.35, 0.2, 0.15, 0.15, 0.15])
txn = RNG.lognormal(mean=6.2, sigma=0.55, size=n).round(2)
txn = np.clip(txn, 12, 2500)
txn[[2, 17, 88]] = [12.0, 2500.0, 2499.5]  # floor and cap edge
hour = RNG.integers(8, 23, n)
weekend = RNG.integers(0, 2, n)
delay = RNG.gamma(2.2, 180, n).round(1)
delay[[5, 41, 99]] = [0.0, 4200.0, np.nan]  # tie floor and outlier
delay[[12, 63, 101]] = np.nan  # missing for prepare step
high_delay = delay > 900
low_amt = txn < 80
p_fail = 0.12 + 0.35 * high_delay.astype(float) + 0.08 * low_amt.astype(float)
p_fail = np.nan_to_num(p_fail, nan=0.35)
success = (RNG.random(n) > p_fail).astype(int)
success[[7, 44]] = 0  # repeated fail pattern
success[[8, 45]] = 1  # same inputs, different outcome (ties)
df = pd.DataFrame(
    {
        "payment_id": [f"PP{i:04d}" for i in range(1, n + 1)],
        "merchant_type": mt,
        "txn_amount_inr": txn,
        "hour_of_day": hour,
        "weekend_flag": weekend,
        "network_delay_ms": delay,
        "success_flag": success,
    }
)
out = ROOT / "merchant_qr_payments.csv"
df.to_csv(out, index=False)
print("wrote", out, "rows", len(df))