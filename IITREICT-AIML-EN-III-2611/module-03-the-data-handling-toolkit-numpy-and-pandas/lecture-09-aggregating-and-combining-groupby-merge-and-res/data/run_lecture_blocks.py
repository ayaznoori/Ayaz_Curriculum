#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import pandas as pd

o = pd.read_csv("data/campus_quick_orders.csv")
n = pd.read_csv("data/campus_block_notes.csv")

print("=== T1 groupby ===")
by_block = o.groupby("block_name")["units"].sum().sort_values(ascending=False)
print(by_block.index[0])
print(int(by_block.iloc[0]))

print("=== T2 merge ===")
merged = o.merge(n, on="block_name", how="left")
print(int(merged.shape[0]))
print(merged.loc[merged["block_name"] == "Hostel Quad", "rush_note"].iloc[0])

print("=== T3 pivot ===")
pivot = pd.pivot_table(
    o, values="unit_rating", index="block_name", columns="product_category", aggfunc="mean"
)
print(int(pivot.shape[0]))
print(round(float(pivot.loc["Hostel Quad", "Snacks"]), 2))

print("=== T4 melt ===")
long = pivot.reset_index().melt(
    id_vars="block_name", var_name="product_category", value_name="mean_rating"
)
print(int(long.shape[0]))
print(int(long.dropna().shape[0]))

print("=== Closing ===")
hq = o.loc[o["block_name"] == "Hostel Quad"]
print(round(float(hq["unit_rating"].mean()), 2))
print(int(hq["units"].sum()))