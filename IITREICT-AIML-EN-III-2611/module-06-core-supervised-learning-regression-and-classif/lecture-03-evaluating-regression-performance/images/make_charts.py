"""Offline charts from flipkart_last_mile.csv — same numbers as lecture-script.md."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "flipkart_last_mile.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
m1 = LinearRegression().fit(tr[["distance_km"]], tr["delivery_days"])
m2 = LinearRegression().fit(tr[["distance_km", "weight_kg"]], tr["delivery_days"])
p1 = m1.predict(va[["distance_km"]])
p2 = m2.predict(va[["distance_km", "weight_kg"]])
mae1 = mean_absolute_error(va["delivery_days"], p1)
mse1 = mean_squared_error(va["delivery_days"], p1)
rmse1 = mse1**0.5
mae2 = mean_absolute_error(va["delivery_days"], p2)
rmse2 = mean_squared_error(va["delivery_days"], p2) ** 0.5
r2_1 = r2_score(va["delivery_days"], p1)
r2_2 = r2_score(va["delivery_days"], p2)
res = va["delivery_days"] - p2

plt.rcParams.update({"figure.dpi": 200, "font.size": 10})

fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(["MAE", "MSE", "RMSE"], [mae1, mse1, rmse1], color=["#2563eb", "#16a34a", "#d97706"])
ax.set_ylabel("days (MSE is squared days)")
ax.set_title("Validation error sizes — one-feature line")
for i, v in enumerate([mae1, mse1, rmse1]):
    ax.text(i, v + 0.02, f"{v:.3f}", ha="center")
fig.tight_layout()
fig.savefig(ROOT / "images" / "01_mae_mse_rmse_bars.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4))
ax.scatter(p2, res, alpha=0.75, c="#7c3aed", edgecolors="white", linewidths=0.5)
ax.axhline(0, color="#dc2626", linestyle="--", linewidth=1)
ax.set_xlabel("predicted delivery_days")
ax.set_ylabel("residual (actual − predicted)")
ax.set_title("Validation residuals vs prediction — two-feature line")
fig.tight_layout()
fig.savefig(ROOT / "images" / "02_residuals_vs_predicted.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(["distance only", "distance + weight"], [r2_1, r2_2], color=["#2563eb", "#16a34a"])
ax.set_ylim(0, 1)
ax.set_ylabel("R² on validation")
ax.set_title("Explained variance rises with a second feature")
for i, v in enumerate([r2_1, r2_2]):
    ax.text(i, v + 0.02, f"{v:.3f}", ha="center")
fig.tight_layout()
fig.savefig(ROOT / "images" / "03_r2_compare_bar.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(["MAE", "RMSE"], [mae2, rmse2], color=["#2563eb", "#d97706"])
ax.set_ylabel("days")
ax.set_title("Per-day fine metric — two-feature validation")
for i, v in enumerate([mae2, rmse2]):
    ax.text(i, v + 0.02, f"{v:.3f}", ha="center")
fig.tight_layout()
fig.savefig(ROOT / "images" / "04_mae_rmse_fine_bar.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(res, bins=8, color="#16a34a", edgecolor="white")
ax.set_xlabel("residual (days)")
ax.set_ylabel("shipment count")
ax.set_title(f"Residual spread — std {res.std():.3f}")
fig.tight_layout()
fig.savefig(ROOT / "images" / "05_residual_hist.png")
plt.close(fig)

print("wrote charts")