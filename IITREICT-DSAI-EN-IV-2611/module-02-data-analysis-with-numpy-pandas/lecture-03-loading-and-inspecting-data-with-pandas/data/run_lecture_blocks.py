#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import pandas as pd

df = pd.read_csv("data/campus_restaurants.csv")
print("=== T1 load shape ===")
print(df.shape[0], df.shape[1])

print("=== T2 head info ===")
print(df.head(2)["restaurant_name"].tolist())
print(df.info())
print("dtypes object", (df.dtypes == "object").sum())

print("=== T3 describe ===")
desc = df.describe()
print("rating_mean", round(float(pd.to_numeric(df["rating"], errors="coerce").mean()), 2))
print("cost_median", float(pd.to_numeric(df["cost_for_two"], errors="coerce").median()))
print("votes_std", round(float(df["votes"].std()), 1))

print("=== T3 quartiles ===")
cost = pd.to_numeric(df["cost_for_two"], errors="coerce")
print("q25", cost.quantile(0.25), "q75", cost.quantile(0.75))

print("=== T4 issues ===")
bad_cost = df[df["cost_for_two"] == "unknown"]["restaurant_name"].iloc[0]
blank_rating = df.loc[df["rating"].isna(), "restaurant_name"].iloc[0]
print("bad_cost", bad_cost)
print("blank_rating", blank_rating)

print("=== T4 first look ===")
by_area = df.groupby("area")["restaurant_name"].count().sort_values(ascending=False)
print(by_area.index[0], int(by_area.iloc[0]))