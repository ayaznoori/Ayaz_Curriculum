#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/campus_restaurants.csv")
plt.rcParams.update({"font.size": 11})

# 01 restaurants per area
counts = df.groupby("area")["restaurant_name"].count().sort_values(ascending=True)
fig, ax = plt.subplots(figsize=(10, 6), dpi=200)
counts.plot(kind="barh", ax=ax, color="#2563eb")
ax.set_title("Restaurant count by area label (120 rows)")
ax.set_xlabel("Count")
fig.tight_layout()
fig.savefig("images/01_count_by_area_bar.png")
plt.close()

# 02 votes threshold
thr = (df["votes"] >= 800).sum()
mid = ((df["votes"] >= 400) & (df["votes"] < 800)).sum()
low = (df["votes"] < 400).sum()
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.bar(["votes >= 800", "400-799", "under 400"], [thr, mid, low], color=["#16a34a", "#d97706", "#dc2626"])
ax.set_title("Rows picked by boolean vote filters")
ax.set_ylabel("Restaurant count")
for i, v in enumerate([thr, mid, low]):
    ax.text(i, v + 1, str(int(v)), ha="center")
fig.tight_layout()
fig.savefig("images/02_vote_filter_buckets.png")
plt.close()

# 03 Hostel Lane rating hist
hl = df.loc[df["area"] == "Hostel Lane", "rating"]
hl_num = pd.to_numeric(hl, errors="coerce").dropna()
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.hist(hl_num, bins=8, color="#7c3aed", edgecolor="white")
ax.set_title("Hostel Lane ratings after loc slice (25 rows)")
ax.set_xlabel("Rating")
ax.set_ylabel("Count")
fig.tight_layout()
fig.savefig("images/03_hostel_lane_rating_hist.png")
plt.close()

# 04 Lake View online order
lv = df.loc[df["area"] == "Lake View"]
yes_n = (lv["online_order"] == "Yes").sum()
no_n = (lv["online_order"] == "No").sum()
fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
ax.bar(["Yes", "No"], [yes_n, no_n], color=["#2563eb", "#94a3b8"])
ax.set_title("Lake View online_order after boolean slice")
ax.set_ylabel("Count")
fig.tight_layout()
fig.savefig("images/04_lake_view_online_bar.png")
plt.close()

# 05 iloc position: first 10 votes
fig, ax = plt.subplots(figsize=(10, 5), dpi=200)
ax.plot(range(10), df.iloc[:10, 4].values, marker="o", color="#16a34a")
ax.set_title("First ten rows by position: votes column (iloc)")
ax.set_xlabel("Row position 0-9")
ax.set_ylabel("Votes")
fig.tight_layout()
fig.savefig("images/05_first_ten_votes_line.png")
plt.close()

print("saved charts")