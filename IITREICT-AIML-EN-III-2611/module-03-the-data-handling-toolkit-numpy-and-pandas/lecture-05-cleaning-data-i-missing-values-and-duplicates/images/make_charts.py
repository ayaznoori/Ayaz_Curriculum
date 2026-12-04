#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/hostel_room_scores.csv")
plt.rcParams.update({"font.size": 11})

miss = df.isna().sum().sort_values(ascending=False)
miss = miss[miss > 0]
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
miss.plot(kind="barh", ax=ax, color="#2563eb")
ax.set_title("Missing cells per column")
fig.tight_layout()
fig.savefig("images/01_missing_by_column.png")
plt.close()

score = pd.to_numeric(df["clean_score"], errors="coerce")
fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
ax.bar(
    ["missing", "present"],
    [int(score.isna().sum()), int(score.notna().sum())],
    color=["#dc2626", "#16a34a"],
)
ax.set_title("Clean score missing versus present")
fig.tight_layout()
fig.savefig("images/02_score_missing_bar.png")
plt.close()

ded = df.drop_duplicates()
fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
ax.bar(["before", "after"], [len(df), len(ded)], color=["#d97706", "#16a34a"])
ax.set_title("Rows before and after exact duplicate drop")
fig.tight_layout()
fig.savefig("images/03_duplicate_drop_bar.png")
plt.close()

score_num = pd.to_numeric(df["clean_score"], errors="coerce")
df2 = df.assign(clean_score=score_num)
raw_n = float(df2.loc[df2["block"] == "North", "clean_score"].mean())
ded2 = df2.drop_duplicates()
fix_n = float(ded2.loc[ded2["block"] == "North", "clean_score"].mean())
fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
ax.bar(["raw upload", "after dedupe"], [raw_n, fix_n], color=["#94a3b8", "#7c3aed"])
ax.set_title("North block mean clean score")
ax.set_ylim(0, 100)
fig.tight_layout()
fig.savefig("images/04_north_mean_bar.png")
plt.close()

pipe = df.drop_duplicates(keep="first").dropna(subset=["inspected"]).copy()
s = pd.to_numeric(pipe["clean_score"], errors="coerce")
pipe["clean_score"] = s.fillna(s.median())
fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
ax.bar(
    ["raw upload", "clean pipeline"],
    [len(df), len(pipe)],
    color=["#94a3b8", "#16a34a"],
)
ax.set_title("Rows ready for block ranking report")
fig.tight_layout()
fig.savefig("images/05_pipeline_rows_bar.png")
plt.close()

print("ok")