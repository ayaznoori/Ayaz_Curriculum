#!/usr/bin/env python3
"""Charts from campus_delivery_stats.csv — dpi 200."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "campus_delivery_stats.csv"
SLA = 28

df = pd.read_csv(DATA)
df = df.sort_values("order_id")
mid = len(df) // 2
early = df.iloc[:mid]
late = df.iloc[mid:]
labels = ["First half\nof export", "Second half\nof export"]
rates = [
    (early["delivery_minutes"] <= SLA).mean() * 100,
    (late["delivery_minutes"] <= SLA).mean() * 100,
]


def save(fig, name):
    fig.savefig(ROOT / name, dpi=200, bbox_inches="tight")
    plt.close(fig)


# 01 truncated SLA bars (y 40–65)
fig, ax = plt.subplots(figsize=(7, 4.5))
bars = ax.bar(labels, rates, color=["#16a34a", "#dc2626"], width=0.5)
ax.set_ylim(40, 65)
ax.set_ylabel("Share meeting 28 min SLA (%)")
ax.set_title("Truncated axis — SLA share looks like a cliff")
for b, v in zip(bars, rates):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.3, f"{v:.1f}%", ha="center", fontsize=11)
save(fig, "01_truncated_sla_bars.png")

# 02 honest SLA bars (y 0–100)
fig, ax = plt.subplots(figsize=(7, 4.5))
bars = ax.bar(labels, rates, color=["#16a34a", "#dc2626"], width=0.5)
ax.set_ylim(0, 100)
ax.set_ylabel("Share meeting 28 min SLA (%)")
ax.set_title("Honest axis — same bars, true scale")
for b, v in zip(bars, rates):
    ax.text(b.get_x() + b.get_width() / 2, v + 2, f"{v:.1f}%", ha="center", fontsize=11)
save(fig, "02_honest_sla_bars.png")

# 03 rain vs dry SLA share
dry = df[df["rain_flag"] == 0]
rain = df[df["rain_flag"] == 1]
rd_labels = ["Dry days", "Rain days"]
rd_rates = [
    (dry["delivery_minutes"] <= SLA).mean() * 100,
    (rain["delivery_minutes"] <= SLA).mean() * 100,
]
fig, ax = plt.subplots(figsize=(6, 4.5))
bars = ax.bar(rd_labels, rd_rates, color=["#2563eb", "#9333ea"], width=0.45)
ax.set_ylim(0, 100)
ax.set_ylabel("Share meeting 28 min SLA (%)")
ax.set_title("Rain splits SLA — call it out on the insight slide")
for b, v in zip(bars, rd_rates):
    ax.text(b.get_x() + b.get_width() / 2, v + 2, f"{v:.1f}%", ha="center", fontsize=11)
save(fig, "03_rain_dry_sla.png")

# 04 narrative slide order
slide_labels = ["1 Context", "2 Chart", "3 Insight", "4 Ask"]
fig, ax = plt.subplots(figsize=(8, 3.5))
y = list(range(len(slide_labels)))
ax.barh(y, [1, 1, 1, 1], color=["#dbeafe", "#dcfce7", "#fef3c7", "#ede9fe"])
ax.set_yticks(y)
ax.set_yticklabels(slide_labels)
ax.set_xlim(0, 1.4)
ax.set_xticks([])
ax.set_title("Four-slide stakeholder arc")
for i, txt in enumerate(["why we look", "show evidence", "state metric", "name owner"]):
    ax.text(0.55, i, txt, va="center", fontsize=10)
save(fig, "04_narrative_order.png")

# 05 zone SLA rates (clutter-free single message)
z = df.groupby("zone")["delivery_minutes"].apply(lambda s: (s <= SLA).mean() * 100)
z = z.sort_values()
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.barh(z.index, z.values, color="#0d9488")
ax.set_xlim(0, 100)
ax.set_xlabel("Share meeting 28 min SLA (%)")
ax.set_title("North zone is lowest — one bar chart, four zones")
for i, v in enumerate(z.values):
    ax.text(v + 1.5, i, f"{v:.1f}%", va="center", fontsize=10)
save(fig, "05_zone_sla_bars.png")

# 06 overall SLA headline
overall = (df["delivery_minutes"] <= SLA).mean() * 100
fig, ax = plt.subplots(figsize=(5, 4))
ax.bar(["Campus export"], [overall], color="#1d4ed8", width=0.35)
ax.set_ylim(0, 100)
ax.set_ylabel("Share meeting 28 min SLA (%)")
ax.set_title("Headline insight — about half meet the dry promise")
ax.text(0, overall + 3, f"{overall:.1f}%", ha="center", fontsize=12, fontweight="bold")
save(fig, "06_overall_sla_insight.png")

print("Wrote charts to", ROOT)