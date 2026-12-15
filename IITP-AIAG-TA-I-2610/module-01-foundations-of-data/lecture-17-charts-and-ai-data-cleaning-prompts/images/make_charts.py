"""Regenerate lecture-17 PNGs from seller_a_listing_lines.csv (dpi 200)."""
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data/seller_a_listing_lines.csv"
OUT = Path(__file__).resolve().parent
df = pd.read_csv(DATA)
tot = df.groupby("category")["units_sold"].sum()

fig, ax = plt.subplots(figsize=(8, 4), dpi=200)
tot.sort_values().plot(kind="bar", ax=ax, color="#2563eb")
fig.tight_layout()
fig.savefig(OUT / "01_units_by_category_bar.png")
plt.close()

kurta = df[(df["category"] == "kurta") & df["week_label"].notna()].sort_values("week_label")
wk = kurta.groupby("week_label", as_index=False)["units_sold"].sum()
fig, ax = plt.subplots(figsize=(8, 4), dpi=200)
ax.plot(wk["week_label"], wk["units_sold"], marker="o", color="#16a34a")
ax.tick_params(axis="x", rotation=45)
fig.tight_layout()
fig.savefig(OUT / "02_kurta_units_line.png")
plt.close()

scatter = df.dropna(subset=["units_sold", "listing_price_inr"])
fig, ax = plt.subplots(figsize=(8, 4), dpi=200)
ax.scatter(scatter["listing_price_inr"], scatter["units_sold"], alpha=0.6, color="#d97706")
fig.tight_layout()
fig.savefig(OUT / "03_price_units_scatter.png")
plt.close()

plot_df = df.dropna(subset=["units_sold"]).copy()
fig, ax = plt.subplots(figsize=(8, 4), dpi=200)
sns.scatterplot(data=plot_df, x="listing_price_inr", y="units_sold", hue="category", ax=ax)
fig.tight_layout()
fig.savefig(OUT / "04_seaborn_hue_scatter.png")
plt.close()

wk_tot = df.dropna(subset=["units_sold"])
wk_tot = wk_tot[wk_tot["week_label"].notna()].groupby("week_label")["units_sold"].sum()
fig, ax = plt.subplots(figsize=(8, 4), dpi=200)
wk_tot.sort_index().plot(kind="bar", ax=ax, color="#7c3aed")
ax.tick_params(axis="x", rotation=45)
fig.tight_layout()
fig.savefig(OUT / "05_weekly_units_before_clean.png")
plt.close()