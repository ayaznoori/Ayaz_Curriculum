#!/usr/bin/env python3
"""Run lecture code blocks; stdout is pasted into lecture-script.md."""
from pathlib import Path

import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parent
LECTURE = ROOT.parent
df = pd.read_csv(ROOT / "campus_delivery_stats.csv")

print("=== T1 example ===")
sns.set_theme(style="whitegrid")
print(len(df), df["zone"].nunique())

print("=== T1 extending hue ===")
print(
    round(
        df.groupby("rain_flag")["delivery_minutes"].median().to_dict()[0],
        1,
    ),
    round(
        df.groupby("rain_flag")["delivery_minutes"].median().to_dict()[1],
        1,
    ),
)

print("=== T2 example scatter ===")
r_dist = df["delivery_minutes"].corr(df["distance_km"])
r_basket = df["delivery_minutes"].corr(df["basket_rupees"])
print(round(r_dist, 3), round(r_basket, 3))

print("=== T2 extending pairplot corr ===")
cols = ["distance_km", "delivery_minutes", "basket_rupees"]
print(round(df[cols].corr().loc["distance_km", "delivery_minutes"], 3))

print("=== T2 extending basket ===")
print("weak" if abs(r_basket) < 0.2 else "strong")

print("=== T3 bar zone ===")
zone_mean = df.groupby("zone")["delivery_minutes"].mean()
print(zone_mean.round(2).to_string())
print(zone_mean.idxmax())

print("=== T3 count rain ===")
print(df["rain_flag"].value_counts().sort_index().to_string())

print("=== T4 chart pick distance ===")
print("scatter" if abs(r_dist) >= 0.2 else "bar")

print("=== T4 chart pick zone compare ===")
print("barplot")

print("=== T4 chart pick how many rain ===")
print("countplot")

print("=== closing ===")
print(round(r_dist, 3), round(r_basket, 3), zone_mean.idxmax())