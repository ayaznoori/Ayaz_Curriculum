import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pathlib import Path

p = Path(__file__).resolve().parent.parent / "data/seller_a_parcel_features.csv"
df = pd.read_csv(p)
fig, ax = plt.subplots(figsize=(6, 4), dpi=200)
ax.boxplot(df["pack_minutes"], vert=True)
ax.set_ylabel("pack minutes")
fig.tight_layout()
fig.savefig("01_pack_minutes_boxplot.png")
plt.close()
fig, ax = plt.subplots(figsize=(6, 4), dpi=200)
ax.scatter(df["pack_minutes"], df["delivery_hours"], alpha=0.5, s=18)
ax.set_xlabel("pack minutes")
ax.set_ylabel("delivery hours")
fig.tight_layout()
fig.savefig("02_scatter_pack_delivery.png")
plt.close()
num = df[["pack_minutes", "delivery_hours", "on_time"]]
fig, ax = plt.subplots(figsize=(5, 4), dpi=200)
sns.heatmap(num.corr(), annot=True, fmt=".2f", ax=ax)
fig.tight_layout()
fig.savefig("03_corr_heatmap.png")
plt.close()
seg = df.groupby("zone")["on_time"].mean().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(7, 4), dpi=200)
seg.plot(kind="bar", ax=ax, color="#2563eb")
ax.set_ylabel("on_time rate")
fig.tight_layout()
fig.savefig("04_on_time_by_zone.png")
plt.close()