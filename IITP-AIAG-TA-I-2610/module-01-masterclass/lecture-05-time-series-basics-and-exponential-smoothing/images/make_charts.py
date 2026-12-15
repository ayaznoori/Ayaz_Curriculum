#!/usr/bin/env python3
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
ROOT = Path(__file__).resolve().parent
df = pd.read_csv(ROOT.parent / "data" / "irctc_daily_bookings.csv", parse_dates=["booking_date"])
plt.rcParams.update({"figure.dpi": 200, "font.size": 10})
def save(fig, n):
    fig.tight_layout(); fig.savefig(ROOT / n, bbox_inches="tight"); plt.close(fig)
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(df["booking_date"].iloc[:14], df["bookings"].iloc[:14], marker="o", color="#2563eb")
ax.set_ylabel("Bookings"); ax.set_title("First two weeks show weekly bumps on the route")
save(fig, "01_booking_week_line.png")
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(["train 96 days", "holdout 24 days"], [96, 24], color=["#16a34a", "#d97706"])
for i, v in enumerate([96, 24]): ax.text(i, v + 1, str(v), ha="center")
ax.set_title("Time-ordered split on 120 booking days")
save(fig, "02_train_test_split.png")
from statsmodels.tsa.seasonal import seasonal_decompose
dec = seasonal_decompose(df.set_index("booking_date")["bookings"].iloc[:96], model="additive", period=7)
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(dec.trend.dropna().index, dec.trend.dropna(), color="#d97706")
ax.set_ylabel("Trend"); ax.set_title("Trend climbs to about 327 on day 96")
save(fig, "03_decompose_trend_bar.png")
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(["alpha 0.35", "alpha 0.85"], [0.35, 0.85], color=["#2563eb", "#7c3aed"])
ax.set_ylim(0, 1); ax.set_title("Higher alpha tracks recent bookings more tightly")
save(fig, "04_alpha_compare.png")
