#!/usr/bin/env python3
"""Draw the five lecture charts from data/parcels.csv (mentor tool, not for learners)."""
import csv
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
BLUE, GREEN, AMBER, PURPLE, RED, GREY = "#2563eb", "#16a34a", "#d97706", "#7c3aed", "#dc2626", "#94a3b8"
with open(HERE.parent / "data" / "parcels.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
hours = [int(r["delivery_hours"]) for r in rows]
packing = [int(r["packing_minutes"]) for r in rows]
ratings = [int(r["buyer_rating"]) for r in rows]


def mean(v):
    return sum(v) / len(v)


def median(v):
    o = sorted(v)
    m = len(o) // 2
    return (o[m - 1] + o[m]) / 2


def sd(v):
    m = mean(v)
    return (sum((x - m) ** 2 for x in v) / (len(v) - 1)) ** 0.5


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / name, dpi=200)
    plt.close(fig)


mh, mdh, sdh = mean(hours), median(hours), sd(hours)
mp, sdp = mean(packing), sd(packing)
assert (round(mh, 2), mdh, round(sdh, 2), round(mp, 2), round(sdp, 2)) == (48.98, 38.5, 31.52, 29.86, 4.81)

# 1 delivery histogram, mean and median
fig, ax = plt.subplots(figsize=(9, 5))
ax.hist(hours, bins=range(0, 216, 12), color=BLUE, edgecolor="white")
ax.axvline(mdh, color=GREEN, linestyle="--", linewidth=2)
ax.axvline(mh, color=RED, linestyle="--", linewidth=2)
ax.text(mdh - 2, 36, f"median {mdh}", color=GREEN, ha="right", fontsize=12, fontweight="bold", bbox=dict(facecolor="white", edgecolor="none", pad=2))
ax.text(mh + 2, 33, f"mean {mh:.2f}", color=RED, ha="left", fontsize=12, fontweight="bold", bbox=dict(facecolor="white", edgecolor="none", pad=2))
ax.annotate("4 remote parcels\n158 to 203 hours", xy=(180, 1), xytext=(150, 14), fontsize=11, color=AMBER,
            arrowprops=dict(arrowstyle="->", color=AMBER))
ax.set_xlabel("Delivery time (hours)")
ax.set_ylabel("Number of parcels")
ax.set_title("Seller A SHOP-A: delivery times, 120 parcels")
save(fig, "01_delivery_hours_mean_median.png")

# 2 packing histogram, one SD band
lo, hi = mp - sdp, mp + sdp
inside = sum(1 for x in packing if lo <= x <= hi)
assert inside == 74
fig, ax = plt.subplots(figsize=(9, 5))
ax.axvspan(lo, hi, color=GREEN, alpha=0.18)
ax.hist(packing, bins=range(15, 42, 2), color=BLUE, edgecolor="white")
ax.axvline(mp, color=RED, linestyle="--", linewidth=2)
ax.text(mp, 27, f"mean {mp:.2f}", color=RED, ha="center", fontsize=12, fontweight="bold", bbox=dict(facecolor="white", edgecolor="none", pad=2))
ax.text(mp, 24.5, f"{lo:.1f} to {hi:.1f} minutes: {inside} of 120 parcels", color=GREEN, ha="center", fontsize=11, fontweight="bold")
ax.set_xlabel("Packing time (minutes)")
ax.set_ylabel("Number of parcels")
ax.set_ylim(0, 30)
ax.set_title("Packing times with one standard deviation either side of the mean")
save(fig, "02_packing_minutes_one_sd_band.png")

# 3 z flags
limit = mh + 2 * sdh
flag = [i for i, h in enumerate(hours) if (h - mh) / sdh > 2]
assert [i + 1 for i in flag] == [52, 97, 113, 115] and round(limit, 1) == 112.0
fig, ax = plt.subplots(figsize=(9, 5))
ax.scatter(range(1, 121), hours, s=22, color=[RED if i in flag else BLUE for i in range(120)])
ax.axhline(limit, color=AMBER, linestyle="--", linewidth=2)
ax.text(2, limit + 5, f"mean + 2 SD = {limit:.1f} hours", color=AMBER, fontsize=11, fontweight="bold")
for i in flag:
    ax.text(i + 1, hours[i] + 5, str(i + 1), ha="center", fontsize=10, color=RED, fontweight="bold")
ax.set_xlabel("Parcel number")
ax.set_ylabel("Delivery time (hours)")
ax.set_ylim(0, 230)
ax.set_title("Parcels with a z-score above 2")
save(fig, "03_delivery_hours_z_flags.png")

# 4 three shapes
fig, axes = plt.subplots(1, 3, figsize=(12, 4.2))
axes[0].hist(packing, bins=range(15, 42, 2), color=GREEN, edgecolor="white")
axes[0].set_title(f"Packing minutes\nroughly symmetric: mean {mp:.2f}, median {median(packing)}")
axes[1].hist(hours, bins=range(0, 216, 12), color=BLUE, edgecolor="white")
axes[1].set_title(f"Delivery hours\nright-skewed: mean {mh:.2f}, median {mdh}")
rc = Counter(ratings)
assert [rc[s] for s in range(1, 6)] == [6, 8, 12, 30, 64]
axes[2].bar(range(1, 6), [rc[s] for s in range(1, 6)], color=PURPLE)
axes[2].set_title(f"Ratings\nleft-skewed: mean {mean(ratings):.2f}, median {median(ratings)}")
for a, x in zip(axes, ["minutes", "hours", "rating (1 to 5)"]):
    a.set_xlabel(x)
axes[0].set_ylabel("Number of parcels")
save(fig, "04_three_shapes.png")

# 5 late parcel rules
old = sum(1 for h in hours if h > mh)
assert old == 42
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(["Slower than the mean", "z-score above 2"], [old, len(flag)], color=[GREY, RED], width=0.5)
for b, v in zip(bars, [old, len(flag)]):
    ax.text(b.get_x() + b.get_width() / 2, v + 1, str(v), ha="center", fontsize=14, fontweight="bold")
ax.set_ylabel("Parcels called late")
ax.set_ylim(0, 50)
ax.set_title("Seller A SHOP-A: two rules for a late parcel")
save(fig, "05_late_parcels_old_vs_new_rule.png")
print("charts ok")
