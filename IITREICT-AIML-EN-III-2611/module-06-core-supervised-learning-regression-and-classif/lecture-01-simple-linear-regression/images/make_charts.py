#!/usr/bin/env python3
"""Charts from cab_eta_extra_minutes.csv — dpi 200."""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "cab_eta_extra_minutes.csv"
DPI = 200

df = pd.read_csv(DATA)
tr, te = df.iloc[:72], df.iloc[72:]
m = LinearRegression().fit(tr[["distance_km"]], tr["extra_eta_min"])
mall = LinearRegression().fit(df[["distance_km"]], df["extra_eta_min"])
pred_te = m.predict(te[["distance_km"]])

plt.rcParams.update({"font.size": 11})

fig, ax = plt.subplots(figsize=(9, 5))
ax.scatter(tr["distance_km"], tr["extra_eta_min"], alpha=0.55, s=22, label="train 72")
ax.scatter(te["distance_km"], te["extra_eta_min"], alpha=0.55, s=22, marker="x", label="test 48")
xs = np.linspace(df["distance_km"].min(), df["distance_km"].max(), 60)
ax.plot(xs, m.coef_[0] * xs + m.intercept_, color="#16a34a", linewidth=2, label="fit on train")
ax.set_xlabel("distance_km")
ax.set_ylabel("extra_eta_min")
ax.set_title("Ola-style campus trips: distance versus extra ETA minutes")
ax.legend(loc="upper left")
fig.tight_layout()
fig.savefig(ROOT / "01_distance_eta_scatter.png", dpi=DPI)
plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(
    ["train-only slope", "all-rows slope"],
    [m.coef_[0], mall.coef_[0]],
    color=["#2563eb", "#dc2626"],
)
ax.set_ylabel("minutes gained per km")
ax.set_title("Fitting on all 120 rows shifts the slope slightly")
fig.tight_layout()
fig.savefig(ROOT / "02_train_vs_all_slope.png", dpi=DPI)
plt.close(fig)

resid = te["extra_eta_min"].to_numpy() - pred_te
fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(resid, bins=12, color="#7c3aed", edgecolor="white")
ax.axvline(0, color="#64748b", linestyle="--")
ax.set_xlabel("prediction error on test (actual minus predicted)")
ax.set_ylabel("trip count")
ax.set_title("Test errors cluster near zero with a few outliers")
fig.tight_layout()
fig.savefig(ROOT / "03_test_residual_hist.png", dpi=DPI)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 4))
ax.scatter(te["extra_eta_min"], pred_te, alpha=0.7, color="#d97706")
lim = max(te["extra_eta_min"].max(), pred_te.max()) + 1
ax.plot([0, lim], [0, lim], linestyle="--", color="#64748b", label="perfect line")
ax.set_xlabel("actual extra_eta_min on test")
ax.set_ylabel("predicted extra_eta_min")
ax.set_title("Predicted versus actual on held-out trips")
ax.legend()
fig.tight_layout()
fig.savefig(ROOT / "04_pred_vs_actual_test.png", dpi=DPI)
plt.close(fig)

te2 = te.copy()
te2["abs_err"] = np.abs(resid)
te2["bucket"] = pd.cut(te2["distance_km"], bins=[0, 4, 8, 13], labels=["0-4 km", "4-8 km", "8+ km"])
mae_bucket = te2.groupby("bucket", observed=True)["abs_err"].mean()
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(mae_bucket.index.astype(str), mae_bucket.values, color="#2563eb")
ax.set_ylabel("mean absolute error (minutes)")
ax.set_title(f"Overall test MAE {mean_absolute_error(te['extra_eta_min'], pred_te):.2f} minutes")
fig.tight_layout()
fig.savefig(ROOT / "05_mae_by_distance_bucket.png", dpi=DPI)
plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(["intercept b0", "slope b1"], [m.intercept_, m.coef_[0]], color=["#16a34a", "#2563eb"])
ax.set_ylabel("minutes")
ax.set_title("Learned line: base minutes plus minutes per km")
fig.tight_layout()
fig.savefig(ROOT / "06_intercept_slope_bar.png", dpi=DPI)
plt.close(fig)

print("saved 6 charts in", ROOT)