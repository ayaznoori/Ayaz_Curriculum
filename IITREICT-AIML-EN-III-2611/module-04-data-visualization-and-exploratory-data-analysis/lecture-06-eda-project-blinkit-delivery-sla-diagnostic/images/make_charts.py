"""Charts from blinkit_sla_orders.csv (dpi 200)."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data/blinkit_sla_orders.csv")
df["order_value_inr"] = pd.to_numeric(df["order_value_inr"], errors="coerce")
out = Path(__file__).resolve().parent


def bar_chart(path, labels, values, title, ylabel, color="#2563eb"):
    plt.figure(figsize=(9, 4.5), dpi=200)
    plt.bar(labels, values, color=color)
    plt.title(title, fontsize=13)
    plt.ylabel(ylabel)
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    plt.savefig(path)
    plt.close()


store_mean = df.groupby("store")["delivery_min"].mean().sort_values(ascending=False)
bar_chart(
    out / "01_mean_minutes_by_store.png",
    store_mean.index,
    store_mean.values,
    "Mean delivery minutes by dark store (120 invented Blinkit-style orders)",
    "Minutes",
)

rush = df.assign(rush=lambda d: (d.order_hour >= 19).map({True: "rush_19plus", False: "off_peak"}))
rush_miss = rush.groupby("rush")["met_sla"].apply(lambda s: (s == "no").mean() * 100)
bar_chart(
    out / "02_miss_pct_rush_vs_offpeak.png",
    list(rush_miss.index),
    list(rush_miss.values),
    "Share of orders missing 18-minute SLA by rush flag",
    "Percent missed",
    color="#16a34a",
)

cat_miss = df.groupby("category")["met_sla"].apply(lambda s: (s == "no").mean() * 100).sort_values(ascending=False)
bar_chart(
    out / "03_miss_pct_by_category.png",
    cat_miss.index,
    cat_miss.values,
    "Missed SLA rate by product category",
    "Percent missed",
    color="#d97706",
)

rain_miss = df.groupby("rain")["met_sla"].apply(lambda s: (s == "no").mean() * 100)
bar_chart(
    out / "04_miss_pct_rain.png",
    ["dry", "rain"],
    [rain_miss.loc[0], rain_miss.loc[1]],
    "Missed SLA rate dry versus rain flag",
    "Percent missed",
    color="#7c3aed",
)

hr = df.groupby("order_hour")["delivery_min"].mean().sort_index()
plt.figure(figsize=(9, 4.5), dpi=200)
plt.plot(hr.index, hr.values, marker="o", color="#dc2626")
plt.title("Mean delivery minutes by order hour", fontsize=13)
plt.xlabel("Hour of day")
plt.ylabel("Minutes")
plt.tight_layout()
plt.savefig(out / "05_mean_minutes_by_hour.png")
plt.close()

on_time = (df["met_sla"] == "yes").mean() * 100
bar_chart(
    out / "06_sla_met_share.png",
    ["met SLA", "missed SLA"],
    [on_time, 100 - on_time],
    "Share of orders meeting 18-minute SLA target",
    "Percent",
    color="#0d9488",
)

print("charts ok")