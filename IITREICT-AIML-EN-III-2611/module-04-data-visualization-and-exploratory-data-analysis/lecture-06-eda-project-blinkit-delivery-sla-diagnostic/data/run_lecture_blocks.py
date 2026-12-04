"""Run cumulative lecture blocks for output verification."""

import os
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)

df = pd.read_csv("data/blinkit_sla_orders.csv")
print("=== T1 load ===")
print(df.shape[0], df.columns.tolist()[:4])
print("=== T1 misses ===")
print(int((df["met_sla"] == "no").sum()))
df["order_value_inr"] = pd.to_numeric(df["order_value_inr"], errors="coerce")
print("=== T2 clean ===")
print(int(df["order_value_inr"].isna().sum()), round(df["delivery_min"].mean(), 2))
print("=== T2 over sla ===")
print(int((df["delivery_min"] > 18).sum()))
print("=== T2 miss pct ===")
print(round((df["met_sla"] == "no").mean() * 100, 1))
print("=== T2 store peak ===")
by = df.groupby("store")["delivery_min"].mean().sort_values()
print(by.idxmax(), round(by.max(), 2))
df["rush_hour"] = df["order_hour"] >= 19
rush_miss = df.groupby("rush_hour")["met_sla"].apply(lambda s: (s == "no").mean())
print("=== T3 rush ===")
print(round(rush_miss[True] * 100, 1), round(rush_miss[False] * 100, 1))
print("=== T3 store ===")
print(df.groupby("store")["delivery_min"].mean().idxmax())
print("=== T3 category ===")
print(df.groupby("category")["met_sla"].apply(lambda s: (s == "no").mean()).idxmax())
print("=== T3 rain ===")
print(round((df.loc[df.rain == 1, "met_sla"] == "no").mean() * 100, 1))
print("=== T4 median ===")
print(round(float(df["delivery_min"].median()), 1))
print("=== Closing ===")
print(int(df.shape[0]))