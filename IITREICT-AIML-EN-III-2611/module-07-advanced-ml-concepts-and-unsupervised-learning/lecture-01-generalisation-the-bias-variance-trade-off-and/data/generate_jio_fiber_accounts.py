"""Generate jio_fiber_accounts.csv — 120 rows, seed 2611, invented for teaching."""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(2611)
n = 120
monthly_gb = rng.integers(8, 520, size=n)
support_calls_90d = rng.integers(0, 9, size=n)
bill_delay_days = rng.integers(0, 45, size=n)
plan_tenure_months = rng.integers(1, 48, size=n)
peak_evening_share = np.round(rng.uniform(0.15, 0.92, size=n), 2)
# edge cases
monthly_gb[0] = 8
monthly_gb[1] = 519
support_calls_90d[2] = 8
bill_delay_days[3] = 44
peak_evening_share[4] = 0.15
monthly_gb[10] = 120
monthly_gb[11] = 120

risk_score = (
    0.002 * monthly_gb
    + 0.55 * support_calls_90d
    + 0.06 * bill_delay_days
    - 0.04 * plan_tenure_months
    + 0.8 * peak_evening_share
)
order = np.argsort(risk_score)
churn_risk_flag = np.zeros(n, dtype=int)
churn_risk_flag[order[-44:]] = 1
rng.shuffle(churn_risk_flag)

ids = [f"JF{i+1:04d}" for i in range(n)]
df = pd.DataFrame(
    {
        "account_id": ids,
        "monthly_gb": monthly_gb,
        "support_calls_90d": support_calls_90d,
        "bill_delay_days": bill_delay_days,
        "plan_tenure_months": plan_tenure_months,
        "peak_evening_share": peak_evening_share,
        "churn_risk_flag": churn_risk_flag,
    }
)
out = Path(__file__).resolve().parent / "jio_fiber_accounts.csv"
df.to_csv(out, index=False)
print("rows", len(df), "churn_rate", round(df["churn_risk_flag"].mean(), 3))