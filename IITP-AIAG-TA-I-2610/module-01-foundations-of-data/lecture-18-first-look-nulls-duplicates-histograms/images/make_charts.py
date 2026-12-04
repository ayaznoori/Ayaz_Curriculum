import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
p = Path(__file__).resolve().parent.parent / "data/seller_a_parcel_scans.csv"
df = pd.read_csv(p)
before = len(df)
ded = df.drop_duplicates()
fig, ax = plt.subplots(figsize=(7, 4), dpi=200)
ax.bar(["before", "after"], [before, len(ded)], color=["#dc2626", "#16a34a"])
ax.set_ylabel("row count")
ax.set_title("Parcel scan rows")
fig.tight_layout()
fig.savefig("01_row_count_before_after.png")
plt.close()
med = df["pack_minutes"].median()
clean = df.drop_duplicates().copy()
clean["pack_minutes"] = clean["pack_minutes"].fillna(med)
fig, ax = plt.subplots(figsize=(8, 4), dpi=200)
ax.hist(clean["pack_minutes"], bins=12, color="#2563eb", edgecolor="white")
ax.set_xlabel("pack minutes")
ax.set_ylabel("count")
fig.tight_layout()
fig.savefig("02_pack_minutes_histogram.png")
plt.close()
