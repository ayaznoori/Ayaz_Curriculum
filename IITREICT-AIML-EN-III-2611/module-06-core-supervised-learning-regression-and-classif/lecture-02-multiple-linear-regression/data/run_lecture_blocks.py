#!/usr/bin/env python3
"""Run cumulative lecture blocks; stdout must match lecture-script.md."""
from __future__ import annotations

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

df = pd.read_csv("data/nykaa_pack_minutes.csv")
print(df.shape[0], len(df.columns))

tr = df.iloc[:72]
te = df.iloc[72:]
feats = ["distance_km", "item_count", "gift_wrap_flag"]
m = LinearRegression().fit(tr[feats], tr["pack_minutes"])
print(
    round(float(m.coef_[0]), 3),
    round(float(m.coef_[1]), 3),
    round(float(m.coef_[2]), 3),
    round(float(m.intercept_), 3),
)

print(round(tr["item_count"].corr(tr["units_volume_cm3"]), 3))

cols = ["distance_km", "item_count", "units_volume_cm3"]
mb = LinearRegression().fit(tr[cols], tr["pack_minutes"])
print(
    round(float(mb.coef_[0]), 3),
    round(float(mb.coef_[1]), 3),
    round(float(mb.coef_[2]), 3),
)

ms = LinearRegression().fit(tr[["distance_km"]], tr["pack_minutes"])
mm = LinearRegression().fit(tr[feats], tr["pack_minutes"])
print(
    round(r2_score(te["pack_minutes"], ms.predict(te[["distance_km"]])), 3),
    round(r2_score(te["pack_minutes"], mm.predict(te[feats])), 3),
)

m_keep = LinearRegression().fit(tr[feats], tr["pack_minutes"])
print(round(r2_score(te["pack_minutes"], m_keep.predict(te[feats])), 3))

print(round(float(m.coef_[0]), 3), round(float(m.coef_[1]), 3))

print("multi_lr_ready", True)