#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import matplotlib.pyplot as plt
import pandas as pd

r = pd.read_csv("data/campus_restaurants.csv")
n = pd.read_csv("data/campus_area_notes.csv")
plt.rcParams.update({"font.size": 11})

by_area = r.groupby("area")["votes"].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
by_area.plot(kind="bar", ax=ax, color="#2563eb")
ax.set_title("Total votes by campus area after groupby")
ax.tick_params(axis="x", rotation=20)
fig.tight_layout()
fig.savefig("images/01_votes_by_area.png")
plt.close()

merged = r.merge(n, on="area", how="left")
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.bar(merged["area"].unique()[:5], merged.groupby("area")["parking_slots"].first(), color="#16a34a")
ax.set_title("Parking slots per area after merge")
ax.tick_params(axis="x", rotation=20)
fig.tight_layout()
fig.savefig("images/02_parking_by_area.png")
plt.close()

pivot = pd.pivot_table(r, values="rating", index="area", columns="cuisine", aggfunc="mean")
fig, ax = plt.subplots(figsize=(9, 5), dpi=200)
im = ax.imshow(pivot.values, aspect="auto", cmap="Purples")
ax.set_xticks(range(len(pivot.columns)))
ax.set_xticklabels(pivot.columns, rotation=30, ha="right")
ax.set_yticks(range(len(pivot.index)))
ax.set_yticklabels(pivot.index)
ax.set_title("Mean rating pivot: area by cuisine")
fig.colorbar(im, ax=ax, fraction=0.046)
fig.tight_layout()
fig.savefig("images/03_rating_pivot_heat.png")
plt.close()

long = pivot.reset_index().melt(id_vars="area", var_name="cuisine", value_name="mean_rating")
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.hist(long["mean_rating"].dropna(), bins=10, color="#d97706", edgecolor="white")
ax.set_title("Distribution of mean ratings after melt from pivot")
fig.tight_layout()
fig.savefig("images/04_melt_rating_hist.png")
plt.close()

cuisine = r.groupby("cuisine")["restaurant_name"].count().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
cuisine.plot(kind="barh", ax=ax, color="#7c3aed")
ax.set_title("Venue count by cuisine for campus report")
fig.tight_layout()
fig.savefig("images/05_cuisine_counts.png")
plt.close()

print("ok")