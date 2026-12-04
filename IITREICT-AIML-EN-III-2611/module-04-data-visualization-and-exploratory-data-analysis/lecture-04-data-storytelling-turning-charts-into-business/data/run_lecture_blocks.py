"""Run all lecture code blocks in order (cumulative namespace)."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
LECTURE = ROOT.parent
import os

os.chdir(LECTURE)

df = pd.read_csv("data/campus_delivery_stats.csv")
sla = 28

print("=== T1 insight ===")
pct = (df["delivery_minutes"] <= sla).mean() * 100
print(round(pct, 1))

print("=== T1 extend rain ===")
dry = df[df["rain_flag"] == 0]
rain = df[df["rain_flag"] == 1]
print(round((dry["delivery_minutes"] <= sla).mean() * 100, 1))
print(round((rain["delivery_minutes"] <= sla).mean() * 100, 1))

print("=== T2 arc ===")
steps = ["context", "chart", "insight", "ask"]
print(steps[0], steps[-1])

print("=== T2 extend zone chart ===")
z = df.groupby("zone")["delivery_minutes"].apply(lambda s: (s <= sla).mean() * 100)
print(z.idxmin(), round(z.min(), 1))

print("=== T3 honest delta ===")
df = df.sort_values("order_id")
mid = len(df) // 2
early = (df.iloc[:mid]["delivery_minutes"] <= sla).mean() * 100
late = (df.iloc[mid:]["delivery_minutes"] <= sla).mean() * 100
print(round(early, 1), round(late, 1), round(late - early, 1))

print("=== T3 extend clutter ===")
print(int(df["zone"].nunique()))

print("=== T4 rain ===")
print(int(df["rain_flag"].sum()))

print("=== T4 extend ===")
print(round((rain["delivery_minutes"] > 33).mean() * 100, 1))

print("=== Closing ===")
print(int(df.shape[0]))
print(int((df["delivery_minutes"] <= sla).sum()))