import matplotlib.pyplot as plt
import pandas as pd
from sklearn.preprocessing import StandardScaler
from pathlib import Path

p = Path(__file__).resolve().parent.parent / "data/seller_a_ml_rows.csv"
df = pd.read_csv(p)
oh = pd.get_dummies(df["category"], prefix="cat")
fig, ax = plt.subplots(figsize=(6, 4), dpi=200)
oh.sum().plot(kind="bar", ax=ax)
ax.set_ylabel("rows flagged")
fig.tight_layout()
fig.savefig("01_onehot_column_counts.png")
plt.close()
sc = StandardScaler()
z = sc.fit_transform(df[["price_rupees"]])
fig, ax = plt.subplots(figsize=(7, 4), dpi=200)
ax.hist(df["price_rupees"], bins=15, alpha=0.6, label="raw")
ax.hist(z, bins=15, alpha=0.6, label="z-score")
ax.legend()
fig.tight_layout()
fig.savefig("02_price_before_after_scale.png")
plt.close()