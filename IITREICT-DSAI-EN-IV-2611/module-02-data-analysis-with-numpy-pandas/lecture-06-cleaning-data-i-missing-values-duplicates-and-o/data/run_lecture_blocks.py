#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import pandas as pd

df = pd.read_csv("data/campus_restaurants.csv")

print("=== T1 detect ===")
print(int(df.isna().sum().sum()))
print(int(df["rating"].isna().sum()))

print("=== T2 median fill ===")
rating = pd.to_numeric(df["rating"], errors="coerce")
med = rating.median()
filled = rating.fillna(med)
print(round(float(med), 2))
print(int(filled.isna().sum()))

print("=== T2 drop votes ===")
work = df.copy()
work["rating"] = filled
clean_votes = work.dropna(subset=["votes"])
print(int(clean_votes.shape[0]))

print("=== T3 duplicates ===")
print(int(df.duplicated().sum()))
deduped = df.drop_duplicates()
print(int(deduped.shape[0]))

print("=== T3 subset dedup ===")
keyed = df.drop_duplicates(subset=["restaurant_name", "area"], keep="first")
print(int(keyed.shape[0]))

print("=== T4 IQR ===")
cost = pd.to_numeric(df["cost_for_two"], errors="coerce")
q1, q3 = cost.quantile([0.25, 0.75])
iqr = q3 - q1
hi = q3 + 1.5 * iqr
out_n = int(((cost < q1 - 1.5 * iqr) | (cost > hi)).sum())
print(round(float(q1), 1), round(float(q3), 1))
print(out_n)
print(round(float(hi), 1))

print("=== T4 cap ===")
print(round(float(cost.clip(upper=hi).max()), 1))

print("=== Closing ===")
pipe = df.drop_duplicates(subset=["restaurant_name", "area"], keep="first")
pipe = pipe.dropna(subset=["votes"])
r2 = pd.to_numeric(pipe["rating"], errors="coerce").fillna(
    pd.to_numeric(pipe["rating"], errors="coerce").median()
)
pipe = pipe.copy()
pipe["rating"] = r2
c2 = pd.to_numeric(pipe["cost_for_two"], errors="coerce")
q1, q3 = c2.quantile([0.25, 0.75])
hi2 = q3 + 1.5 * (q3 - q1)
pipe["cost_for_two"] = c2.clip(upper=hi2)
print(int(pipe.shape[0]))
print(round(float(pipe["rating"].mean()), 2))