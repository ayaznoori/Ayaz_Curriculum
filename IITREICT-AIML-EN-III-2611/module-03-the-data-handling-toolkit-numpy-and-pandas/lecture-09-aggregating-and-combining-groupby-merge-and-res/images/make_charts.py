#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import matplotlib.pyplot as plt
import pandas as pd

o = pd.read_csv("data/campus_quick_orders.csv")
n = pd.read_csv("data/campus_block_notes.csv")
plt.rcParams.update({"font.size": 11})

by_block = o.groupby("block_name")["units"].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
by_block.plot(kind="bar", ax=ax, color="#2563eb")
ax.set_title("Total units sold by campus block after groupby")
ax.tick_params(axis="x", rotation=20)
fig.tight_layout()
fig.savefig("images/01_units_by_block.png")
plt.close()

merged = o.merge(n, on="block_name", how="left")
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
locker = merged.groupby("block_name")["locker_count"].first().sort_index()
ax.bar(locker.index, locker.values, color="#16a34a")
ax.set_title("Locker count per block after merge")
ax.tick_params(axis="x", rotation=20)
fig.tight_layout()
fig.savefig("images/02_lockers_by_block.png")
plt.close()

pivot = pd.pivot_table(
    o, values="unit_rating", index="block_name", columns="product_category", aggfunc="mean"
)
fig, ax = plt.subplots(figsize=(9, 5), dpi=200)
im = ax.imshow(pivot.values, aspect="auto", cmap="Purples")
ax.set_xticks(range(len(pivot.columns)))
ax.set_xticklabels(pivot.columns, rotation=30, ha="right")
ax.set_yticks(range(len(pivot.index)))
ax.set_yticklabels(pivot.index)
ax.set_title("Mean unit rating pivot: block by category")
fig.colorbar(im, ax=ax, fraction=0.046)
fig.tight_layout()
fig.savefig("images/03_rating_pivot_heat.png")
plt.close()

long = pivot.reset_index().melt(
    id_vars="block_name", var_name="product_category", value_name="mean_rating"
)
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.hist(long["mean_rating"].dropna(), bins=10, color="#d97706", edgecolor="white")
ax.set_title("Distribution of mean ratings after melt from pivot")
fig.tight_layout()
fig.savefig("images/04_melt_rating_hist.png")
plt.close()

cat = o.groupby("product_category")["order_line_id"].count().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
cat.plot(kind="barh", ax=ax, color="#7c3aed")
ax.set_title("Order line count by product category")
fig.tight_layout()
fig.savefig("images/05_category_counts.png")
plt.close()

print("ok")