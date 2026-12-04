#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import pandas as pd

df = pd.read_csv("data/campus_restaurants.csv")
names = df["restaurant_name"].tolist()
print("=== T1 list slice ===")
print(names[0], names[2])
print(names[1:3])

print("=== T1 label vs position ===")
print("label row", df.loc[0, "restaurant_name"])
print("same via iloc", df.iloc[0, 0])

print("=== T2 loc single cell ===")
df_idx = df.set_index("restaurant_name")
print(df_idx.loc["Canteen A", "area"])

print("=== T2 loc row slice ===")
row = df_idx.loc["Canteen C", ["cuisine", "votes"]]
print(row.tolist())

print("=== T2 loc label range ===")
hostel = df_idx.loc[df_idx["area"] == "Hostel Lane", ["area", "rating"]]
print(int(hostel.shape[0]))

print("=== T3 iloc cell ===")
print(df.iloc[2, 2])

print("=== T3 iloc block ===")
print(df.iloc[0:2, 0:3].shape)

print("=== T3 iloc last row col ===")
print(df.iloc[-1, 0])

print("=== T4 boolean filter ===")
votes_hi = df.loc[df["votes"] >= 800, "restaurant_name"]
print(int(votes_hi.shape[0]))
print(votes_hi.iloc[0])

print("=== T4 targeted slice ===")
slice_df = df.loc[(df["area"] == "Lake View") & (df["online_order"] == "Yes"), ["restaurant_name", "cost_for_two"]]
print(slice_df.shape[0], slice_df["restaurant_name"].iloc[0])

print("=== Closing mean rating slice ===")
lv = df.loc[df["area"] == "Lake View", "rating"]
rating = pd.to_numeric(lv, errors="coerce")
print(round(float(rating.mean()), 2))