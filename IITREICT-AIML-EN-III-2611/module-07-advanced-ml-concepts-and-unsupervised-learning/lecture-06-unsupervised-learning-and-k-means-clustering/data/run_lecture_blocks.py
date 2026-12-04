#!/usr/bin/env python3
"""Cumulative Colab namespace for lecture-06; paste stdout into lecture-script.md."""
from pathlib import Path

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
FEATS = ["active_days_30", "orders_30", "return_rate", "avg_order_value_inr"]

print("=== block1 load ===")
df = pd.read_csv(ROOT / "meesho_reseller_activity.csv")
print(df.shape[0], list(df.columns))

print("=== block2 no target ===")
print("has_churn_label", "churn_flag" in df.columns, "rows", len(df))

print("=== block3 scale ===")
scaler = StandardScaler()
X = scaler.fit_transform(df[FEATS])
print(round(float(X[:, 2].std()), 3), round(float(df["return_rate"].std()), 3))

print("=== block4 kmeans3 ===")
km = KMeans(n_clusters=3, random_state=2611, n_init=10)
labels = km.fit_predict(X)
print(int(km.n_iter_), sorted(pd.Series(labels).value_counts().tolist()))

print("=== block5 elbow ===")
inertias = []
for k in range(1, 7):
    m = KMeans(n_clusters=k, random_state=2611, n_init=10).fit(X)
    inertias.append(round(m.inertia_, 1))
print(inertias)

print("=== block6 profile ===")
df["cluster"] = labels
prof = df.groupby("cluster")[FEATS].mean().round(2)
print(prof.loc[prof["orders_30"].idxmax(), "orders_30"], prof["return_rate"].idxmax())

print("=== block7 silhouette ===")
print(round(silhouette_score(X, labels), 3))

print("=== block8 names ===")
names = {}
for c in sorted(df["cluster"].unique()):
    row = prof.loc[c]
    if row["return_rate"] >= 0.2:
        names[c] = "High-return watchlist"
    elif row["orders_30"] >= 50:
        names[c] = "Power resellers"
    else:
        names[c] = "Weekend hobbyists"
print(names[prof["return_rate"].idxmax()], names[prof["orders_30"].idxmax()])

print("=== closing ===")
print(len(df), 3, round(silhouette_score(X, labels), 3), min(inertias[1] - inertias[0], inertias[2] - inertias[1]))