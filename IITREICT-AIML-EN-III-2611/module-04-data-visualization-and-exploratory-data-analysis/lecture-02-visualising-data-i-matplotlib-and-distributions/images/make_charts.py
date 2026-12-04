#!/usr/bin/env python3
import os

import matplotlib.pyplot as plt
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "images")
os.makedirs(OUT, exist_ok=True)

df = pd.read_csv(os.path.join(DATA, "campus_delivery_stats.csv"))
plt.rcParams.update({"font.size": 10})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=200)
    plt.close(fig)


fig, ax = plt.subplots(figsize=(9, 4))
counts = df["zone"].value_counts().sort_index()
ax.bar(counts.index, counts.values, color="#2563eb")
ax.set_title("Order count by campus zone (120 rows)")
ax.set_xlabel("zone")
ax.set_ylabel("Orders")
ax.tick_params(axis="x", rotation=25)
save(fig, "01_order_count_by_zone.png")

fig, ax = plt.subplots(figsize=(9, 4))
ax.hist(
    df["delivery_minutes"],
    bins=[0, 10, 15, 20, 25, 30, 35, 40, 70],
    color="#16a34a",
    edgecolor="white",
)
ax.axvline(28, color="#dc2626", linestyle="--", linewidth=2, label="28 min promise")
ax.set_title("Histogram of delivery minutes")
ax.set_xlabel("Minutes")
ax.set_ylabel("Orders")
ax.legend(loc="upper right")
save(fig, "02_delivery_hist_bins.png")

fig, ax = plt.subplots(figsize=(9, 4))
means = df.groupby("zone")["delivery_minutes"].mean()
ax.bar(means.index, means.values, color="#7c3aed")
ax.set_title("Mean delivery minutes by zone (invented)")
ax.set_xlabel("Zone")
ax.set_ylabel("Minutes")
save(fig, "03_mean_minutes_by_zone.png")

fig, ax = plt.subplots(figsize=(9, 4))
rain = df.groupby("rain_flag")["delivery_minutes"].median()
ax.bar(["Dry", "Rain"], rain.values, color=["#2563eb", "#dc2626"])
ax.set_title("Median minutes by rain flag (invented)")
ax.set_ylabel("Median minutes")
for i, v in enumerate(rain.values):
    ax.text(i, v + 0.5, f"{v:.0f}", ha="center")
save(fig, "04_rain_median_minutes.png")

fig, ax = plt.subplots(figsize=(9, 4))
zones = sorted(df["zone"].unique())
data = [df.loc[df.zone == z, "delivery_minutes"] for z in zones]
ax.boxplot(data, tick_labels=zones)
ax.set_title("Delivery minutes by zone")
ax.set_ylabel("Minutes")
ax.tick_params(axis="x", rotation=25)
save(fig, "05_zone_boxplot.png")

fig, ax = plt.subplots(figsize=(9, 4))
over = (df["delivery_minutes"] > 33).sum()
under = len(df) - over
ax.bar(["At or below 33 min", "Above 33 min"], [under, over], color=["#16a34a", "#dc2626"])
ax.set_title("Orders vs 33 minute rain promise")
ax.set_ylabel("Order count")
for i, v in enumerate([under, over]):
    ax.text(i, v + 1, str(int(v)), ha="center")
save(fig, "06_above_33_minutes.png")

print("wrote charts to", OUT)