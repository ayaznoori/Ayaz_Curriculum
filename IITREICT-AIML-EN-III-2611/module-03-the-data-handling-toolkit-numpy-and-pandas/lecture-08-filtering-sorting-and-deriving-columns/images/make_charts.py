#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/campus_eats_listings.csv")
rating = pd.to_numeric(df["rating"], errors="coerce")
plt.rcParams.update({"font.size": 11})

good = (rating >= 4.0) & (df["votes"] >= 200)
fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
ax.bar(["kept", "dropped"], [good.sum(), (~good).sum()], color=["#16a34a", "#dc2626"])
ax.set_title("Outlets after rating and vote filters")
fig.tight_layout()
fig.savefig("images/01_filter_kept_bar.png")
plt.close()

top10 = df.sort_values("votes", ascending=False).head(10)
fig, ax = plt.subplots(figsize=(10, 5), dpi=200)
ax.barh(top10["outlet_name"], top10["votes"], color="#2563eb")
ax.set_title("Top 10 outlets by votes after sort")
ax.invert_yaxis()
fig.tight_layout()
fig.savefig("images/02_top_votes_bar.png")
plt.close()

cost = pd.to_numeric(df["cost_for_two"], errors="coerce")
cpv = cost / df["votes"]
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.hist(cpv.dropna(), bins=12, color="#d97706", edgecolor="white")
ax.set_title("Derived cost per vote column")
ax.set_xlabel("Rupees per vote")
fig.tight_layout()
fig.savefig("images/03_cost_per_vote_hist.png")
plt.close()

dates = pd.to_datetime(df["last_review_date"])
months = dates.dt.month.value_counts().sort_index()
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
months.plot(kind="bar", ax=ax, color="#7c3aed")
ax.set_title("Review month counts from parsed dates")
ax.set_xlabel("Month number")
fig.tight_layout()
fig.savefig("images/04_reviews_by_month.png")
plt.close()

spring = df.loc[dates >= "2025-03-01"]
fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
ax.bar(["before Mar", "Mar onward"], [len(df) - len(spring), len(spring)], color=["#94a3b8", "#16a34a"])
ax.set_title("March-onward review window slice")
fig.tight_layout()
fig.savefig("images/05_spring_window_bar.png")
plt.close()

weekdays = dates.dt.day_name().value_counts().sort_values(ascending=True)
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
weekdays.plot(kind="barh", ax=ax, color="#0d9488")
ax.set_title("Review weekday counts after dt.day_name")
fig.tight_layout()
fig.savefig("images/06_weekday_counts.png")
plt.close()

print("ok")