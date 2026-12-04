#!/usr/bin/env python3
import os

import matplotlib.pyplot as plt
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "images")
os.makedirs(OUT, exist_ok=True)

df = pd.read_csv(os.path.join(DATA, "campus_delivery_stats.csv"))
m = df["delivery_minutes"]
mean_h = m.mean()
median_h = m.median()
plt.rcParams.update({"font.size": 10})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=200)
    plt.close(fig)


fig, ax = plt.subplots(figsize=(9, 4))
ax.hist(m, bins=14, color="#2563eb", edgecolor="white")
ax.axvline(median_h, color="#16a34a", linestyle="--", linewidth=2, label=f"median {median_h:.0f}")
ax.axvline(mean_h, color="#dc2626", linestyle=":", linewidth=2, label=f"mean {mean_h:.2f}")
ax.set_title("Delivery minutes on 120 campus orders")
ax.set_xlabel("delivery_minutes")
ax.set_ylabel("Order count")
ax.legend(loc="upper right")
save(fig, "01_delivery_minutes_hist.png")

fig, ax = plt.subplots(figsize=(9, 4))
stats = df.groupby("zone")["delivery_minutes"].agg(["mean", "median"])
stats.plot(kind="bar", ax=ax, color=["#7c3aed", "#d97706"])
ax.set_title("Mean and median delivery minutes by zone")
ax.set_xlabel("zone")
ax.set_ylabel("Minutes")
ax.tick_params(axis="x", rotation=0)
save(fig, "02_zone_mean_median.png")

fig, ax = plt.subplots(figsize=(9, 4))
bp = ax.boxplot(m, orientation="vertical", patch_artist=True)
bp["boxes"][0].set_facecolor("#16a34a")
ax.set_title("Boxplot of delivery_minutes with IQR fences")
ax.set_ylabel("delivery_minutes")
ax.set_xticklabels(["All orders"])
save(fig, "03_delivery_boxplot.png")

fig, ax = plt.subplots(figsize=(9, 4))
ax.scatter(df["distance_km"], df["delivery_minutes"], alpha=0.55, c="#2563eb")
ax.set_title("Distance km vs delivery minutes (r ≈ 0.33)")
ax.set_xlabel("distance_km")
ax.set_ylabel("delivery_minutes")
save(fig, "04_distance_vs_minutes.png")

fig, ax = plt.subplots(figsize=(9, 4))
counts = df["basket_rupees"].value_counts().sort_index()
ax.bar(counts.index.astype(str), counts.values, color="#d97706")
ax.set_title("Basket value counts (mode at 199 rupees)")
ax.set_xlabel("basket_rupees")
ax.set_ylabel("Orders")
ax.tick_params(axis="x", rotation=45)
save(fig, "05_basket_counts.png")

fig, ax = plt.subplots(figsize=(9, 4))
rain = df.groupby("rain_flag")["delivery_minutes"].median()
ax.bar(["Dry (0)", "Rain (1)"], rain.values, color=["#2563eb", "#dc2626"])
ax.set_title("Median delivery minutes by rain flag")
ax.set_ylabel("Median minutes")
save(fig, "06_rain_median.png")

print("wrote charts to", OUT)