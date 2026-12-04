#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/campus_restaurants.csv")
plt.rcParams.update({"font.size": 11})

miss = df.isna().sum().sort_values(ascending=False)
miss = miss[miss > 0]
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
miss.plot(kind="barh", ax=ax, color="#2563eb")
ax.set_title("Missing cells per column")
fig.tight_layout()
fig.savefig("images/01_missing_by_column.png")
plt.close()

rating = pd.to_numeric(df["rating"], errors="coerce")
fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
ax.bar(["missing", "present"], [rating.isna().sum(), rating.notna().sum()], color=["#dc2626", "#16a34a"])
ax.set_title("Rating column missing versus present")
fig.tight_layout()
fig.savefig("images/02_rating_missing_bar.png")
plt.close()

ded = df.drop_duplicates(subset=["restaurant_name", "area"], keep="first")
fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
ax.bar(["before", "after"], [len(df), len(ded)], color=["#d97706", "#16a34a"])
ax.set_title("Rows before and after duplicate drop on name and area")
fig.tight_layout()
fig.savefig("images/03_duplicate_drop_bar.png")
plt.close()

cost = pd.to_numeric(df["cost_for_two"], errors="coerce")
q1, q3 = cost.quantile([0.25, 0.75])
hi = q3 + 1.5 * (q3 - q1)
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.hist(cost.dropna(), bins=14, color="#7c3aed", edgecolor="white")
ax.axvline(hi, color="#dc2626", linestyle="--", label=f"upper fence {hi:.0f}")
ax.set_title("Cost for two with IQR upper fence")
ax.legend()
fig.tight_layout()
fig.savefig("images/04_cost_iqr_hist.png")
plt.close()

pipe_len = len(ded.dropna(subset=["votes"]))
fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
ax.bar(["raw upload", "clean pipeline"], [len(df), pipe_len], color=["#94a3b8", "#16a34a"])
ax.set_title("Partner-ready row count after cleaning pipeline")
fig.tight_layout()
fig.savefig("images/05_pipeline_rows_bar.png")
plt.close()

print("ok")