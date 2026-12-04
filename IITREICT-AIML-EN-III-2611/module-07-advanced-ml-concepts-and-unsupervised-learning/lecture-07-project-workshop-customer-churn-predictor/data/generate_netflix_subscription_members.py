"""Generate netflix_subscription_members.csv — 120 rows, seed 2624, invented for teaching."""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(2624)
n = 120
monthly_watch_hours = np.round(rng.uniform(2.0, 118.0, size=n), 1)
days_since_login = rng.integers(0, 75, size=n)
profile_count = rng.integers(1, 6, size=n)
promo_months_used = rng.integers(0, 5, size=n)
tenure_months = rng.integers(1, 48, size=n)
weekend_share = np.round(rng.uniform(0.12, 0.88, size=n), 2)
plan_tier = rng.choice(["Basic", "Standard", "Premium"], size=n, p=[0.35, 0.4, 0.25])

# edge cases
monthly_watch_hours[0] = 2.0
monthly_watch_hours[1] = 118.0
days_since_login[2] = 74
profile_count[3] = 5
promo_months_used[4] = 4
tenure_months[5] = 1
weekend_share[6] = 0.88
monthly_watch_hours[10] = monthly_watch_hours[11] = 45.0
days_since_login[12] = 0
plan_tier[13] = "Basic"
plan_tier[14] = "Premium"

basic = (plan_tier == "Basic").astype(float)
risk = (
    0.055 * np.maximum(50 - monthly_watch_hours, 0)
    + 0.065 * days_since_login
    + 0.45 * promo_months_used
    - 0.03 * tenure_months
    - 1.2 * weekend_share
    + 1.1 * basic
    + rng.normal(0, 0.4, size=n)
)
churn_prob = 1 / (1 + np.exp(-(risk - np.median(risk))))
churn_flag = (rng.uniform(0, 1, size=n) < churn_prob).astype(int)
if churn_flag.sum() < 38:
    order = np.argsort(churn_prob)
    churn_flag[:] = 0
    churn_flag[order[-42:]] = 1
elif churn_flag.sum() > 46:
    order = np.argsort(churn_prob)
    churn_flag[:] = 0
    churn_flag[order[-42:]] = 1
rng.shuffle(churn_flag)

ids = [f"NF{i+1:04d}" for i in range(n)]
df = pd.DataFrame(
    {
        "member_id": ids,
        "monthly_watch_hours": monthly_watch_hours,
        "days_since_login": days_since_login,
        "profile_count": profile_count,
        "promo_months_used": promo_months_used,
        "tenure_months": tenure_months,
        "weekend_share": weekend_share,
        "plan_tier": plan_tier,
        "churn_flag": churn_flag,
    }
)
out = Path(__file__).resolve().parent / "netflix_subscription_members.csv"
df.to_csv(out, index=False)
print("rows", len(df), "churn_rate", round(df["churn_flag"].mean(), 3))