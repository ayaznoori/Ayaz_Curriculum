#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import pandas as pd

df = pd.read_csv("data/food_partner_outlets_messy.csv")

print("=== T1 audit ===")
chk = pd.DataFrame(
    {
        "column": df.columns,
        "dtype": [str(df[c].dtype) for c in df.columns],
        "missing": [int(df[c].isna().sum()) for c in df.columns],
    }
)
print(chk.to_string(index=False))
print(int(df.shape[0]))

print("=== T2 rating parse ===")
rat = (
    df["rating_text"]
    .astype(str)
    .str.replace("stars", "", regex=False)
    .str.strip()
)
rat_num = pd.to_numeric(rat, errors="coerce")
print(int(rat_num.isna().sum()))
print(round(float(rat_num.median()), 1))

print("=== T2 orders parse ===")
ord_raw = (
    df["monthly_orders_txt"]
    .astype(str)
    .str.replace("orders", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)
orders = pd.to_numeric(ord_raw, errors="coerce")
print(int(orders.isna().sum()))
print(int(orders.sum()))

print("=== T3 city std ===")
city = df["city_name"].astype(str).str.strip().str.lower()
city_map = {
    "bangalore": "Bengaluru",
    "bengaluru": "Bengaluru",
    "blr": "Bengaluru",
    "hyderabad": "Hyderabad",
    "hyd": "Hyderabad",
    "pune": "Pune",
    "pun": "Pune",
    "chennai": "Chennai",
    "chn": "Chennai",
}
city_std = city.map(city_map)
print(int(city_std.isna().sum()))
print(city_std.value_counts().to_dict())

print("=== T3 hypotheses ===")
work = df.assign(rating=rat_num, orders=orders, city=city_std)
q1 = work.groupby("city")["rating"].mean().idxmin()
low = round(float(work.groupby("city")["rating"].mean().min()), 2)
q2 = int(work.loc[work["orders"] > 1500].shape[0])
print(q1, low, q2)

print("=== T4 pattern ===")
band = work.assign(high_orders=work["orders"] >= 1500)
pat = (
    band.groupby("city")
    .agg(mean_rating=("rating", "mean"), high_order_rows=("high_orders", "sum"))
    .round(2)
)
pat = pat.sort_values("mean_rating")
print(pat.iloc[0]["mean_rating"], int(pat.iloc[0]["high_order_rows"]))
print(pat.index[0])

print("=== Closing ===")
print(int(work["rating"].notna().sum()), int(work["orders"].notna().sum()), int(work.shape[0]))