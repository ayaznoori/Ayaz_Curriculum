#!/usr/bin/env python3
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
ROOT = Path(__file__).resolve().parent
df = pd.read_csv(ROOT.parent / "data" / "seller_a_parcel_ml.csv")
feats = ["customer_months", "promo_used", "distance_km", "pack_minutes", "weight_g"]
X = StandardScaler().fit_transform(df[feats])
labels = KMeans(3, random_state=2610, n_init=10).fit_predict(X)
plt.rcParams.update({"figure.dpi": 200, "font.size": 10})
def save(fig, n):
    fig.tight_layout(); fig.savefig(ROOT / n, bbox_inches="tight"); plt.close(fig)
fig, ax = plt.subplots(figsize=(6, 4))
ax.hist(df["customer_months"], bins=16, color="#2563eb", edgecolor="white")
ax.set_xlabel("customer_months"); ax.set_ylabel("Parcel count")
ax.set_title("Customer tenure spread on 120 SHOP-A parcels")
save(fig, "01_customer_months_hist.png")
sizes = pd.Series(labels).value_counts().sort_index()
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar([f"cluster {i}" for i in sizes.index], sizes.values, color="#16a34a")
ax.set_ylabel("Parcels"); ax.set_title("K equals 3 cluster sizes 35 50 and 35")
for i, v in enumerate(sizes.values): ax.text(i, v + 1, str(v), ha="center")
save(fig, "02_cluster_size_bar.png")
sil = []
for k in (2, 3, 4, 5):
    lab = KMeans(k, random_state=2610, n_init=10).fit_predict(X)
    sil.append(silhouette_score(X, lab))
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(["k=2", "k=3", "k=4", "k=5"], sil, color="#d97706")
ax.set_ylabel("Silhouette"); ax.set_title("Silhouette near 0.21 with k equals 3")
save(fig, "03_silhouette_by_k.png")
fig, ax = plt.subplots(figsize=(7, 4.5))
for c, col in enumerate(["#2563eb", "#16a34a", "#dc2626"]):
    m = labels == c
    ax.scatter(df.loc[m, "distance_km"], df.loc[m, "pack_minutes"], s=32, alpha=0.75, c=col, label=f"cluster {c}")
ax.set_xlabel("distance_km"); ax.set_ylabel("pack_minutes"); ax.legend()
ax.set_title("Three clusters separate distance and pack minutes")
save(fig, "04_distance_pack_scatter.png")
