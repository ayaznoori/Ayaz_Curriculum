"""Generate zerodha_margin_accounts.csv — 120 rows, seed 2623, invented for teaching."""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(2623)
n = 120
daily_pnl_pct = np.round(rng.uniform(-12.5, 14.0, size=n), 2)
leverage_ratio = np.round(rng.uniform(1.0, 6.5, size=n), 2)
open_positions = rng.integers(0, 18, size=n)
tenure_days = rng.integers(7, 900, size=n)
volatility_30d = np.round(rng.uniform(0.08, 0.92, size=n), 3)

# edge cases
daily_pnl_pct[0] = -12.5
daily_pnl_pct[1] = 14.0
leverage_ratio[2] = 6.5
open_positions[3] = 17
tenure_days[4] = 7
volatility_30d[5] = 0.92
daily_pnl_pct[10] = daily_pnl_pct[11] = -8.0
open_positions[12] = 0

risk = (
    0.22 * np.maximum(-daily_pnl_pct, 0)
    + 0.35 * leverage_ratio
    + 0.04 * open_positions
    - 0.0008 * tenure_days
    + 1.1 * volatility_30d
)
order = np.argsort(risk)
margin_call_flag = np.zeros(n, dtype=int)
margin_call_flag[order[-46:]] = 1
rng.shuffle(margin_call_flag)

ids = [f"ZA{i+1:04d}" for i in range(n)]
df = pd.DataFrame(
    {
        "account_id": ids,
        "daily_pnl_pct": daily_pnl_pct,
        "leverage_ratio": leverage_ratio,
        "open_positions": open_positions,
        "tenure_days": tenure_days,
        "volatility_30d": volatility_30d,
        "margin_call_flag": margin_call_flag,
    }
)
out = Path(__file__).resolve().parent / "zerodha_margin_accounts.csv"
df.to_csv(out, index=False)
print("rows", len(df), "margin_rate", round(df["margin_call_flag"].mean(), 3))