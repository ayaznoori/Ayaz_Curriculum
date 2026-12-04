#!/usr/bin/env python3
"""Charts from campus_delivery_stats.csv — dpi 200."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "campus_delivery_stats.csv"
OUT = ROOT
df = pd.read_csv(DATA)
sns.set_theme(style="whitegrid")

fig, ax = plt.subplots(figsize=(9, 5))
sns.scatterplot(
    data=df,
    x="distance_km",
    y="delivery_minutes",
    hue="rain_flag",
    palette={0: "#2563eb", 1: "#dc2626"},
    ax=ax,
)
ax.set_title("Delivery minutes vs trip distance (hue = rain)")
ax.set_xlabel("Distance (km)")
ax.set_ylabel("Delivery minutes")
fig.tight_layout()
fig.savefig(OUT / "01_scatter_distance_minutes.png", dpi=200)
plt.close(fig)

g = sns.pairplot(
    df[["distance_km", "delivery_minutes", "basket_rupees"]],
    diag_kind="hist",
    height=2.2,
    plot_kws={"alpha": 0.65, "s": 35},
)
g.fig.suptitle("Pair grid: distance, minutes, basket", y=1.02)
g.savefig(OUT / "02_pairplot_numeric.png", dpi=200)
plt.close("all")

fig, ax = plt.subplots(figsize=(8, 5))
order = (
    df.groupby("zone")["delivery_minutes"]
    .mean()
    .sort_values(ascending=False)
    .index
)
sns.barplot(
    data=df,
    x="zone",
    y="delivery_minutes",
    order=order,
    estimator="mean",
    errorbar=None,
    color="#16a34a",
    ax=ax,
)
ax.set_title("Mean delivery minutes by campus zone")
ax.set_ylabel("Mean minutes")
fig.tight_layout()
fig.savefig(OUT / "03_zone_mean_bar.png", dpi=200)
plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 5))
sns.countplot(
    data=df,
    x="rain_flag",
    hue="rain_flag",
    palette=["#60a5fa", "#f87171"],
    legend=False,
    ax=ax,
)
ax.set_title("Order count: dry vs rain flag")
ax.set_xlabel("Rain flag")
fig.tight_layout()
fig.savefig(OUT / "04_rain_count.png", dpi=200)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="basket_rupees",
    y="delivery_minutes",
    alpha=0.7,
    color="#7c3aed",
    ax=ax,
)
ax.set_title("Basket value vs delivery minutes (weak link)")
fig.tight_layout()
fig.savefig(OUT / "05_basket_scatter.png", dpi=200)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
sns.barplot(
    data=df,
    x="zone",
    y="delivery_minutes",
    estimator="median",
    errorbar=None,
    color="#d97706",
    ax=ax,
)
ax.set_title("Median delivery minutes by zone (closing slide)")
fig.tight_layout()
fig.savefig(OUT / "06_zone_median_bar.png", dpi=200)
plt.close(fig)

print("wrote 6 PNGs to", OUT)