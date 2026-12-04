#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/hostel_room_scores.csv")
plt.rcParams.update({"font.size": 11})

counts = df.groupby("block")["room"].count().sort_values(ascending=True)
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
counts.plot(kind="barh", ax=ax, color="#2563eb")
ax.set_title("Inspection row count by block label (120 rows)")
ax.set_xlabel("Count")
fig.tight_layout()
fig.savefig("images/01_count_by_block_bar.png")
plt.close()

hi = (df["clean_score"] >= 90).sum()
mid = ((df["clean_score"] >= 80) & (df["clean_score"] < 90)).sum()
low = (df["clean_score"] < 80).sum()
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.bar(["score >= 90", "80-89", "under 80"], [hi, mid, low], color=["#16a34a", "#d97706", "#dc2626"])
ax.set_title("Rows picked by boolean clean score filters")
ax.set_ylabel("Row count")
for i, v in enumerate([hi, mid, low]):
    ax.text(i, v + 1, str(int(v)), ha="center")
fig.tight_layout()
fig.savefig("images/02_score_filter_buckets.png")
plt.close()

north = df.loc[df["block"] == "North", "clean_score"]
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.hist(north, bins=8, color="#7c3aed", edgecolor="white")
ax.set_title("North block clean scores after loc slice (46 rows)")
ax.set_xlabel("Clean score")
ax.set_ylabel("Count")
fig.tight_layout()
fig.savefig("images/03_north_score_hist.png")
plt.close()

east = df.loc[df["block"] == "East"]
yes_n = (east["inspected"] == True).sum()
no_n = (east["inspected"] == False).sum()
fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
ax.bar(["Inspected", "Not inspected"], [yes_n, no_n], color=["#2563eb", "#94a3b8"])
ax.set_title("East block inspected flag after boolean slice")
ax.set_ylabel("Count")
fig.tight_layout()
fig.savefig("images/04_east_inspected_bar.png")
plt.close()

fig, ax = plt.subplots(figsize=(10, 5), dpi=200)
ax.plot(range(10), df.iloc[:10, 2].values, marker="o", color="#16a34a")
ax.set_title("First ten rows by position: clean_score column (iloc)")
ax.set_xlabel("Row position 0-9")
ax.set_ylabel("Clean score")
fig.tight_layout()
fig.savefig("images/05_first_ten_scores_line.png")
plt.close()

print("saved charts")