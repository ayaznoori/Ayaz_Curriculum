#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/hostel_inspection_messy.csv")
plt.rcParams.update({"font.size": 11})

score_raw = df["ScoreTxt"].astype(str).str.replace("pts", "", regex=False).str.strip()
scores = pd.to_numeric(score_raw, errors="coerce")

fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.bar(["numeric score", "still blank"], [scores.notna().sum(), scores.isna().sum()], color=["#16a34a", "#dc2626"])
ax.set_title("Clean scores after stripping pts and to_numeric")
fig.tight_layout()
fig.savefig("images/01_score_parse_bar.png")
plt.close()

dates = pd.to_datetime(df["InspectDt"], dayfirst=True, errors="coerce")
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.bar(["parsed date", "bad text"], [dates.notna().sum(), dates.isna().sum()], color=["#2563eb", "#dc2626"])
ax.set_title("Inspection dates after to_datetime with dayfirst")
fig.tight_layout()
fig.savefig("images/02_date_parse_bar.png")
plt.close()

blk = df["blk"].astype(str).str.strip().str.lower().str.replace(r"\s+", " ", regex=True)
fig, ax = plt.subplots(figsize=(9, 5), dpi=200)
blk.value_counts().head(8).plot(kind="barh", ax=ax, color="#d97706")
ax.set_title("Block labels before lower and map")
fig.tight_layout()
fig.savefig("images/03_block_raw_counts.png")
plt.close()

blk_map = {
    "east block": "East",
    "north block": "North",
    "north": "North",
    "south block": "South",
    "south blk": "South",
    "west block": "West",
    "west": "West",
}
std_blk = blk.map(blk_map)
fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
std_blk.value_counts().plot(kind="bar", ax=ax, color="#7c3aed")
ax.set_title("Blocks after standard labels")
ax.tick_params(axis="x", rotation=0)
fig.tight_layout()
fig.savefig("images/04_block_std_bar.png")
plt.close()

fee_raw = (
    df["mess_fee_rupees"]
    .astype(str)
    .str.replace("Rs", "", regex=False)
    .str.replace("INR", "", regex=False)
    .str.replace("/-", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.replace("--", "", regex=False)
    .str.strip()
)
fees = pd.to_numeric(fee_raw, errors="coerce")
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.hist(fees.dropna(), bins=10, color="#16a34a", edgecolor="white")
ax.set_title("Mess fee rupees ready for mean and compare")
ax.set_xlabel("Rupees per month")
fig.tight_layout()
fig.savefig("images/05_mess_fee_hist_tidy.png")
plt.close()

print("ok")