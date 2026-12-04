#!/usr/bin/env python3
import os

import matplotlib.pyplot as plt
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "images")
os.makedirs(OUT, exist_ok=True)

rooms = pd.read_csv(os.path.join(DATA, "hostel_room_scores.csv"))
eats = pd.read_csv(os.path.join(DATA, "campus_eats_listings.csv"))

plt.rcParams.update({"font.size": 10})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=200)
    plt.close(fig)


fig, ax = plt.subplots(figsize=(9, 4))
rooms.groupby("block")["clean_score"].mean().reindex(["North", "East", "South"]).plot(
    kind="bar", ax=ax, color=["#2563eb", "#16a34a", "#d97706"]
)
ax.set_title("Mean clean score by hostel block (120 rows)")
ax.set_ylabel("Mean score")
ax.set_xlabel("Block")
save(fig, "01_block_mean_clean_score.png")

fig, ax = plt.subplots(figsize=(9, 4))
ax.hist(rooms["clean_score"], bins=12, color="#7c3aed", edgecolor="white")
ax.set_title("Distribution of clean_score in hostel_room_scores.csv")
ax.set_xlabel("clean_score")
ax.set_ylabel("Room rows")
save(fig, "02_clean_score_hist.png")

fig, ax = plt.subplots(figsize=(9, 4))
head = rooms.head(8).reset_index(drop=True)
ax.barh(head.index.astype(str), head["clean_score"], color="#dc2626")
ax.set_yticks(range(len(head)))
ax.set_yticklabels(head["room"])
ax.set_title("First eight rows by file order (head preview)")
ax.set_xlabel("clean_score")
ax.invert_yaxis()
save(fig, "03_head_eight_scores.png")

fig, ax = plt.subplots(figsize=(9, 4))
counts = rooms["inspected"].value_counts()
ax.bar(["inspected True", "inspected False"], counts.values, color=["#16a34a", "#b45309"])
ax.set_title("Inspected flag counts after load")
ax.set_ylabel("Rows")
save(fig, "04_inspected_counts.png")

fig, ax = plt.subplots(figsize=(9, 4))
eats.groupby("area_block")["rating"].mean().sort_values().plot(
    kind="barh", ax=ax, color="#2563eb"
)
ax.set_title("Mean outlet rating by area (campus_eats_listings.csv)")
ax.set_xlabel("Mean rating")
save(fig, "05_eats_rating_by_area.png")

fig, ax = plt.subplots(figsize=(9, 4))
ax.scatter(eats["votes"], eats["rating"], alpha=0.6, c="#d97706")
ax.set_title("Votes vs rating on Zomato-style campus listings")
ax.set_xlabel("votes")
ax.set_ylabel("rating")
save(fig, "06_votes_vs_rating.png")

print("wrote charts to", OUT)