#!/usr/bin/env python3
"""Charts from nykaa_pack_minutes.csv — dpi 200."""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "nykaa_pack_minutes.csv"
OUT = ROOT

df = pd.read_csv(DATA)
tr, te = df.iloc[:72], df.iloc[72:]
feats = ["distance_km", "item_count", "gift_wrap_flag"]

plt.rcParams.update({"font.size": 11})

fig, ax = plt.subplots(figsize=(9, 5))
ax.scatter(tr["distance_km"], tr["pack_minutes"], alpha=0.65, label="train")
ax.scatter(te["distance_km"], te["pack_minutes"], alpha=0.65, marker="x", label="test")
ax.set_xlabel("distance_km")
ax.set_ylabel("pack_minutes")
ax.set_title("Distance versus pack minutes (120 Nykaa-style rows)")
ax.legend()
fig.tight_layout()
fig.savefig(OUT / "01_distance_pack_scatter.png", dpi=200)
plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4))
corr_val = tr["item_count"].corr(tr["units_volume_cm3"])
ax.bar(
    ["item_count vs units_volume_cm3"],
    [corr_val],
    color="#2563eb",
)
ax.set_ylim(0, 1.05)
ax.set_ylabel("Pearson correlation on train")
ax.set_title(f"Train correlation {corr_val:.3f} shows multicollinearity risk")
fig.tight_layout()
fig.savefig(OUT / "02_item_volume_corr_bar.png", dpi=200)
plt.close(fig)

good = LinearRegression().fit(tr[feats], tr["pack_minutes"])
bad_cols = ["distance_km", "item_count", "units_volume_cm3"]
bad = LinearRegression().fit(tr[bad_cols], tr["pack_minutes"])
labels = ["distance", "item_count", "gift_wrap", "units_volume"]
vals = list(good.coef_) + [0.0]
vals_bad = list(bad.coef_)
fig, ax = plt.subplots(figsize=(9, 5))
x = range(3)
ax.bar([i - 0.2 for i in x], vals[:3], width=0.35, label="keep gift_wrap model")
ax.bar([i + 0.2 for i in x], vals_bad, width=0.35, label="with volume column")
ax.set_xticks(x)
ax.set_xticklabels(["distance_km", "item_count", "third feature"])
ax.set_ylabel("coefficient value")
ax.set_title("Coefficients flip when volume joins item_count")
ax.legend()
fig.tight_layout()
fig.savefig(OUT / "03_coef_compare_bars.png", dpi=200)
plt.close(fig)

ms = LinearRegression().fit(tr[["distance_km"]], tr["pack_minutes"])
mm = LinearRegression().fit(tr[feats], tr["pack_minutes"])
r2_s = r2_score(te["pack_minutes"], ms.predict(te[["distance_km"]]))
r2_m = r2_score(te["pack_minutes"], mm.predict(te[feats]))
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(["simple distance", "multi three features"], [r2_s, r2_m], color=["#d97706", "#16a34a"])
ax.set_ylim(0, 1.05)
ax.set_ylabel("R-squared on test rows")
ax.set_title(f"Test R2 simple {r2_s:.3f} versus multi {r2_m:.3f}")
fig.tight_layout()
fig.savefig(OUT / "04_simple_vs_multi_r2.png", dpi=200)
plt.close(fig)

gift_means = tr.groupby("gift_wrap_flag")["pack_minutes"].mean()
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(["no gift wrap", "gift wrap"], gift_means.values, color=["#7c3aed", "#dc2626"])
ax.set_ylabel("mean pack_minutes train")
ax.set_title("Gift wrap adds pack time on train slice")
fig.tight_layout()
fig.savefig(OUT / "05_gift_wrap_mean_bar.png", dpi=200)
plt.close(fig)

print("wrote charts to", OUT)