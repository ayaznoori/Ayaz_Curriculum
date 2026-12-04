#!/usr/bin/env python3
"""Run all lecture-script code blocks in one namespace."""
import pandas as pd

df = pd.read_csv("data/campus_eats_listings.csv")

print("=== Topic 1 ===")
rating = pd.to_numeric(df["rating"], errors="coerce")
good = df.loc[(rating >= 4.0) & (df["votes"] >= 200)]
print(len(good))

lib = df.loc[(df["area_block"] == "Library Lane") & (rating >= 4.0)]
print(len(lib))

print("=== Topic 2 ===")
top = df.sort_values(["votes", "rating"], ascending=[False, False], na_position="last")
print(top["outlet_name"].iloc[0])
print(int(top["votes"].iloc[0]))

top_r = df.sort_values("rating", ascending=False, na_position="last")
print(top_r["outlet_name"].iloc[0])

print("=== Topic 3 ===")
cost = pd.to_numeric(df["cost_for_two"], errors="coerce")
df = df.copy()
df["cost_per_vote"] = cost / df["votes"]
print(round(float(df["cost_per_vote"].median()), 2))

dfc = df.copy()
dfc["rupees_per_star"] = cost / pd.to_numeric(dfc["rating"], errors="coerce")
print(round(float(dfc["rupees_per_star"].median()), 1))

print("=== Topic 4 ===")
dates = pd.to_datetime(df["last_review_date"])
spring = df.loc[dates >= "2025-03-01"]
print(spring.shape[0])
print(spring.sort_values("votes", ascending=False)["outlet_name"].iloc[0])

df["review_month"] = dates.dt.month
print(int(df["review_month"].mode().iloc[0]))

df["review_weekday"] = dates.dt.day_name()
print(df["review_weekday"].value_counts().index[0])

rating = pd.to_numeric(df["rating"], errors="coerce")
short = df.loc[(rating >= 4.5) & (df["votes"] >= 400) & (dates >= "2025-03-01")]
short = short.sort_values(["votes", "rating"], ascending=[False, False])
print(len(short))
print(short["outlet_name"].iloc[0])

print("=== Closing ===")
wing = df.loc[df["area_block"] == "East Wing"]
print(int(wing.shape[0]))
print(round(float(pd.to_numeric(wing["rating"], errors="coerce").mean()), 2))