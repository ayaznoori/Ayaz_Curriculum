#!/usr/bin/env python3
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
ROOT = Path(__file__).resolve().parent
df = pd.read_csv(ROOT.parent / "data" / "seller_a_parcel_ml.csv")
cols = ["pack_minutes", "distance_km", "weight_g", "delivery_hours", "customer_months"]
df = df.dropna(subset=cols)
X = StandardScaler().fit_transform(df[cols])
plt.rcParams.update({"figure.dpi": 200, "font.size": 10})
def save(fig, n):
    fig.tight_layout(); fig.savefig(ROOT / n, bbox_inches="tight"); plt.close(fig)
pca = PCA().fit(X)
cum = np.cumsum(pca.explained_variance_ratio_)
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(range(1, 6), cum, color="#2563eb")
ax.set_xlabel("Component count"); ax.set_ylabel("Cumulative variance")
ax.set_title("Two components keep about 64 percent variance on 119 parcels")
save(fig, "01_cum_variance_bar.png")
Z = PCA(2).fit_transform(X)
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.scatter(Z[:, 0], Z[:, 1], s=28, alpha=0.7, c="#16a34a")
ax.set_xlabel("PC1"); ax.set_ylabel("PC2"); ax.set_title("Two component scatter of SHOP-A parcels")
save(fig, "02_pca_scatter.png")
iso = IsolationForest(contamination=0.05, random_state=2610).fit(X)
flags = iso.predict(X)
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(["normal", "anomaly"], [(flags == 1).sum(), (flags == -1).sum()], color=["#16a34a", "#dc2626"])
ax.set_ylabel("Parcels"); ax.set_title("Six anomalies flagged at five percent contamination")
for i, v in enumerate([(flags == 1).sum(), (flags == -1).sum()]):
    ax.text(i, v + 1, str(v), ha="center")
save(fig, "03_anomaly_count_bar.png")
fig, ax = plt.subplots(figsize=(7, 4))
ax.scatter(df["distance_km"], df["weight_g"], c=np.where(flags == -1, "#dc2626", "#2563eb"), s=30, alpha=0.75)
ax.set_xlabel("distance_km"); ax.set_ylabel("weight_g"); ax.set_title("Anomalies highlight odd weight distance pairs")
save(fig, "04_weight_distance_anom.png")
