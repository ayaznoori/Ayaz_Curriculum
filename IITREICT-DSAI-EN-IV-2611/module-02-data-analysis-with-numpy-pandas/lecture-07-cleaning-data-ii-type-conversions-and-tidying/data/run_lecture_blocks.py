#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import pandas as pd

df = pd.read_csv("data/campus_restaurants_messy.csv")

print("=== T1 dtype ===")
print(str(df["CostForTwo"].dtype))

print("=== T2 parse cost ===")
raw = (
    df["CostForTwo"]
    .astype(str)
    .str.replace("Rs", "", regex=False)
    .str.replace("/-", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)
cost = pd.to_numeric(raw, errors="coerce")
print(int(cost.isna().sum()))
print(round(float(cost.median()), 1))

print("=== T3 area ===")
area = df["area"].astype(str).str.strip().str.lower().str.replace(r"\s+", " ", regex=True)
print(int(area.nunique()))
area_map = {
    "hostel lane": "Hostel Lane",
    "main gate": "Main Gate",
    "tech park": "Tech Park",
    "techpark": "Tech Park",
    "lake view": "Lake View",
    "lakeview": "Lake View",
    "market road": "Market Road",
}
std = area.map(area_map)
print(int(std.nunique()))
print(std.value_counts().index[0])

print("=== T4 tidy frame ===")
tidy = df.rename(columns={"Name": "restaurant_name", "CostForTwo": "cost_for_two"})
tidy["cost_for_two"] = cost
tidy["area"] = std
yn = tidy["online_order"].astype(str).str.strip().str.upper().str.startswith("Y")
tidy["online_order"] = yn.map({True: "Yes", False: "No"})
print(tidy.columns[0], tidy.columns[5])
print(int(tidy["cost_for_two"].notna().sum()))

print("=== Closing ===")
print(round(float(tidy["cost_for_two"].median()), 1), int(tidy.shape[0]))