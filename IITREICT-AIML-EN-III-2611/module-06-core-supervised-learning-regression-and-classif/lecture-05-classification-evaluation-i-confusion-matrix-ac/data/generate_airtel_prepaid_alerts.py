"""Generate airtel_prepaid_alerts.csv — 120 rows, seed 2611, invented for teaching."""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(2611)
n = 120
amount_inr = rng.integers(49, 2500, size=n)
tenure_months = rng.integers(1, 72, size=n)
is_night = rng.integers(0, 2, size=n)
device_swaps_30d = rng.integers(0, 6, size=n)
# edge cases
amount_inr[0] = 49
amount_inr[1] = 2499
device_swaps_30d[2] = 5
tenure_months[3] = 1

logit = -3.4 + 0.0012 * amount_inr + 0.55 * is_night + 0.42 * device_swaps_30d - 0.03 * tenure_months
prob = 1.0 / (1.0 + np.exp(-logit))
fraud_flag = (rng.random(n) < prob).astype(int)
# rare positives on validation slice (rows 72–95)
fraud_flag[72:96] = 0
fraud_flag[73] = 1
fraud_flag[78] = 1
fraud_flag[85] = 1
fraud_flag[91] = 1

ids = [f"AT{i+1:04d}" for i in range(n)]
df = pd.DataFrame(
    {
        "alert_id": ids,
        "amount_inr": amount_inr,
        "tenure_months": tenure_months,
        "is_night": is_night,
        "device_swaps_30d": device_swaps_30d,
        "fraud_flag": fraud_flag,
    }
)
out = Path(__file__).resolve().parent / "airtel_prepaid_alerts.csv"
df.to_csv(out, index=False)
print("rows", len(df), "fraud_rate", df["fraud_flag"].mean())
print("val fraud", df.iloc[72:96]["fraud_flag"].sum(), "of 24")