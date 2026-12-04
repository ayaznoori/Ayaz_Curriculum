#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import pandas as pd

df = pd.read_csv("data/campus_restaurants.csv")
rating = pd.to_numeric(df["rating"], errors="coerce")

print("=== T1 multi filter ===")
good = df.loc[(rating >= 4.0) & (df["votes"] >= 200)]
print(len(good))

print("=== T2 sort ===")
top = df.sort_values(["votes", "rating"], ascending=[False, False], na_position="last")
print(top["restaurant_name"].iloc[0])
print(int(top["votes"].iloc[0]))

print("=== T3 derived ===")
cost = pd.to_numeric(df["cost_for_two"], errors="coerce")
df = df.copy()
df["cost_per_vote"] = cost / df["votes"]
print(round(float(df["cost_per_vote"].median()), 2))

print("=== T4 business ===")
dates = pd.to_datetime(df["last_review_date"])
spring = df.loc[dates >= "2025-03-01"]
print(spring.shape[0])
print(spring.sort_values("votes", ascending=False)["restaurant_name"].iloc[0])

print("=== T4 month col ===")
df["review_month"] = dates.dt.month
print(int(df["review_month"].mode().iloc[0]))

print("=== Closing ===")
hostel = df.loc[df["area"] == "Hostel Lane"]
print(int(hostel.shape[0]))
print(round(float(pd.to_numeric(hostel["rating"], errors="coerce").mean()), 2))