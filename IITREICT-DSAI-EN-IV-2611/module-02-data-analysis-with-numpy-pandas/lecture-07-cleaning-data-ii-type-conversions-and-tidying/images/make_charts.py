#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/campus_restaurants_messy.csv")
plt.rcParams.update({"font.size": 11})

raw = (
    df["CostForTwo"]
    .astype(str)
    .str.replace("Rs", "", regex=False)
    .str.replace("/-", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)
cost = pd.to_numeric(raw, errors="coerce")

fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.bar(["parsed", "still blank"], [cost.notna().sum(), cost.isna().sum()], color=["#16a34a", "#dc2626"])
ax.set_title("Cost column after text cleanup and to_numeric")
fig.tight_layout()
fig.savefig("images/01_cost_parse_bar.png")
plt.close()

area = df["area"].astype(str).str.strip().str.lower().str.replace(r"\s+", " ", regex=True)
counts = area.value_counts().head(8)
fig, ax = plt.subplots(figsize=(9, 5), dpi=200)
counts.plot(kind="barh", ax=ax, color="#2563eb")
ax.set_title("Area labels before standardising spelling")
fig.tight_layout()
fig.savefig("images/02_area_raw_counts.png")
plt.close()

area_map = {
    "hostel lane": "Hostel Lane",
    "main gate": "Main Gate",
    "tech park": "Tech Park",
    "techpark": "Tech Park",
    "lake view": "Lake View",
    "lakeview": "Lake View",
    "market road": "Market Road",
}
std = area.map(area_map)
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
std.value_counts().plot(kind="bar", ax=ax, color="#d97706")
ax.set_title("Areas after standard labels")
ax.tick_params(axis="x", rotation=25)
fig.tight_layout()
fig.savefig("images/03_area_std_bar.png")
plt.close()

yn = df["online_order"].astype(str).str.strip().str.upper().str.startswith("Y")
fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
ax.bar(["Yes", "No"], [(yn).sum(), (~yn).sum()], color=["#7c3aed", "#94a3b8"])
ax.set_title("Online order flags after Y/N cleanup")
fig.tight_layout()
fig.savefig("images/04_online_std_bar.png")
plt.close()

fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.hist(cost.dropna(), bins=12, color="#16a34a", edgecolor="white")
ax.set_title("Numeric cost_for_two ready for analysis")
ax.set_xlabel("Rupees")
fig.tight_layout()
fig.savefig("images/05_cost_hist_tidy.png")
plt.close()

print("ok")