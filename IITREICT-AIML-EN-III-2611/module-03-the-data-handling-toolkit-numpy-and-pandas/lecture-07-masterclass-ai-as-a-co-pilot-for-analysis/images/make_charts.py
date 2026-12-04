#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/food_partner_outlets_messy.csv")
plt.rcParams.update({"font.size": 11})

rat = df["rating_text"].astype(str).str.replace("stars", "", regex=False).str.strip()
rat_num = pd.to_numeric(rat, errors="coerce")
ord_raw = (
    df["monthly_orders_txt"]
    .astype(str)
    .str.replace("orders", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)
orders = pd.to_numeric(ord_raw, errors="coerce")
city = df["city_name"].astype(str).str.strip().str.lower()
city_map = {
    "bangalore": "Bengaluru",
    "bengaluru": "Bengaluru",
    "blr": "Bengaluru",
    "hyderabad": "Hyderabad",
    "hyd": "Hyderabad",
    "pune": "Pune",
    "pun": "Pune",
    "chennai": "Chennai",
    "chn": "Chennai",
}
work = df.assign(rating=rat_num, orders=orders, city=city.map(city_map))

fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
miss = df.isna().sum()
ax.bar(miss.index, miss.values, color="#2563eb")
ax.set_title("Missing cells per column after read_csv")
ax.tick_params(axis="x", rotation=25)
fig.tight_layout()
fig.savefig("images/01_missing_by_column_v1.png")
plt.close()

fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.bar(["parsed rating", "bad rating text"], [rat_num.notna().sum(), rat_num.isna().sum()], color=["#16a34a", "#dc2626"])
ax.set_title("Partner ratings after strip stars and to_numeric")
fig.tight_layout()
fig.savefig("images/02_rating_parse_bar_v1.png")
plt.close()

fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
ax.bar(["parsed orders", "still missing"], [orders.notna().sum(), orders.isna().sum()], color=["#16a34a", "#dc2626"])
ax.set_title("Monthly orders after strip commas and orders text")
fig.tight_layout()
fig.savefig("images/03_orders_parse_bar_v1.png")
plt.close()

means = work.groupby("city")["rating"].mean().sort_values()
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
means.plot(kind="bar", ax=ax, color="#d97706")
ax.set_title("Mean partner rating by city after tidy labels")
ax.tick_params(axis="x", rotation=0)
fig.tight_layout()
fig.savefig("images/04_mean_rating_by_city_v1.png")
plt.close()

pat = work.groupby("city").agg(high=("orders", lambda s: (s >= 1500).sum()))
fig, ax = plt.subplots(figsize=(8, 5), dpi=200)
pat["high"].plot(kind="bar", ax=ax, color="#7c3aed")
ax.set_title("Outlets with at least 1500 monthly orders by city")
ax.tick_params(axis="x", rotation=0)
fig.tight_layout()
fig.savefig("images/05_high_order_outlets_v1.png")
plt.close()

print("ok")