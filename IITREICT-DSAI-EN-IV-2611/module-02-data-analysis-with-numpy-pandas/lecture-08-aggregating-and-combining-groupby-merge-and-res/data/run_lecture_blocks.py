#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import pandas as pd

r = pd.read_csv("data/campus_restaurants.csv")
n = pd.read_csv("data/campus_area_notes.csv")

print("=== T1 groupby ===")
by_area = r.groupby("area")["votes"].sum().sort_values(ascending=False)
print(by_area.index[0])
print(int(by_area.iloc[0]))

print("=== T2 merge ===")
merged = r.merge(n, on="area", how="left")
print(int(merged.shape[0]))
print(merged.loc[merged["area"] == "Hostel Lane", "footfall_note"].iloc[0])

print("=== T3 pivot ===")
pivot = pd.pivot_table(r, values="rating", index="area", columns="cuisine", aggfunc="mean")
print(int(pivot.shape[0]))
print(round(float(pivot.loc["Hostel Lane", "Cafe"]), 2))

print("=== T4 melt ===")
long = pivot.reset_index().melt(id_vars="area", var_name="cuisine", value_name="mean_rating")
print(int(long.shape[0]))
print(int(long.dropna().shape[0]))

print("=== Closing ===")
hostel = r.loc[r["area"] == "Hostel Lane"]
print(round(float(hostel["rating"].mean()), 2))
print(int(hostel["votes"].sum()))