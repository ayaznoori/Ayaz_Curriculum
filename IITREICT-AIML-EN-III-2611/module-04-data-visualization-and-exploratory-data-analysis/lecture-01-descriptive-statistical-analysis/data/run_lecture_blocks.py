#!/usr/bin/env python3
"""Run lecture code blocks; stdout is pasted into lecture-script.md."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
df = pd.read_csv(ROOT / "campus_delivery_stats.csv")
m = df["delivery_minutes"]

print("=== block1 ===")
print(int(len(df)), round(m.mean(), 2), float(m.median()), int(m.mode()[0]))

print("=== block2 ===")
print(int(m.min()), int(m.max()), int(m.max() - m.min()))

print("=== block3 ===")
print(round(m.std(ddof=1), 2), round(m.var(ddof=1), 2))

print("=== block4 ===")
q1, q3 = m.quantile(0.25), m.quantile(0.75)
print(float(q1), float(q3), round(q3 - q1, 2))

print("=== block5 ===")
iqr = q3 - q1
lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
out = df[(m < lo) | (m > hi)]
print(round(lo, 2), round(hi, 2), len(out))

print("=== block6 ===")
print(round(m.mean(), 2), float(m.median()), round(m.mean() - m.median(), 2))

print("=== block7 ===")
print(round(df["delivery_minutes"].corr(df["distance_km"]), 3))
print(round(df["delivery_minutes"].corr(df["basket_rupees"]), 3))

print("=== block8 ===")
print(round(df.groupby("zone")["delivery_minutes"].median().min(), 1))
print(round(df.groupby("zone")["delivery_minutes"].median().max(), 1))
print(float(df.groupby("rain_flag")["delivery_minutes"].median()[0]))
print(float(df.groupby("rain_flag")["delivery_minutes"].median()[1]))