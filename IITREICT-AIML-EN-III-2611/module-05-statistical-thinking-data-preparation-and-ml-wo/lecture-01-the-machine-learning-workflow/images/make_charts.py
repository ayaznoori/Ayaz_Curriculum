#!/usr/bin/env python3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "merchant_qr_payments.csv"
OUT = ROOT
df = pd.read_csv(DATA)

plt.rcParams.update({"font.size": 11})


def save(name, fig):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=200)
    plt.close(fig)


# 01 success vs fail counts
fig, ax = plt.subplots(figsize=(9, 4.5))
counts = df["success_flag"].value_counts().sort_index()
labels = ["Failed (0)", "Success (1)"]
ax.bar(labels, [counts.get(0, 0), counts.get(1, 0)], color=["#f87171", "#34d399"])
ax.set_ylabel("Payment count")
ax.set_title("120 invented QR payments: success_flag counts (success rate 0.825)")
save("01_success_flag_counts.png", fig)

# 02 workflow split sizes
X = df[["txn_amount_inr", "hour_of_day", "weekend_flag", "network_delay_ms"]].fillna(
    df["network_delay_ms"].median()
)
y = df["success_flag"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=2611)
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(["Train", "Test"], [len(X_train), len(X_test)], color=["#60a5fa", "#a78bfa"])
ax.set_ylabel("Rows")
ax.set_title("Holdout split: 90 train and 30 test (random_state=2611)")
for i, v in enumerate([len(X_train), len(X_test)]):
    ax.text(i, v + 1, str(v), ha="center")
save("02_train_test_split_bar.png", fig)

# 03 unsupervised cluster sizes
feat = df[["txn_amount_inr", "network_delay_ms"]].fillna(df[["txn_amount_inr", "network_delay_ms"]].median())
km = KMeans(n_clusters=3, random_state=2611, n_init=10)
labels = km.fit_predict(feat)
clus = pd.Series(labels).value_counts().sort_index()
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar([f"Cluster {i}" for i in clus.index], clus.values, color="#fbbf24")
ax.set_ylabel("Merchants in cluster")
ax.set_title("KMeans on amount and delay (no success_flag): 3 groups")
save("03_kmeans_cluster_sizes.png", fig)

# 04 test accuracy manual vs pipeline
pipe = Pipeline(
    [("scale", StandardScaler()), ("clf", LogisticRegression(random_state=2611, max_iter=500))]
)
pipe.fit(X_train, y_train)
acc = pipe.score(X_test, y_test)
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(["Test accuracy"], [acc], color="#4ade80", width=0.4)
ax.set_ylim(0, 1)
ax.set_title(f"Pipeline score on held-out test rows: {acc:.3f}")
ax.text(0, acc + 0.02, f"{acc:.3f}", ha="center")
save("04_test_accuracy_bar.png", fig)

# 05 delay vs amount scatter coloured by success
fig, ax = plt.subplots(figsize=(9, 4.5))
sub = df.dropna(subset=["network_delay_ms"])
ok = sub[sub["success_flag"] == 1]
bad = sub[sub["success_flag"] == 0]
ax.scatter(ok["network_delay_ms"], ok["txn_amount_inr"], alpha=0.6, label="Success", c="#34d399", s=35)
ax.scatter(bad["network_delay_ms"], bad["txn_amount_inr"], alpha=0.7, label="Failed", c="#f87171", s=35)
ax.set_xlabel("Network delay (ms)")
ax.set_ylabel("Txn amount (INR)")
ax.set_title("Supervised signal: failures cluster at higher delay")
ax.legend(loc="upper right")
save("05_delay_amount_scatter.png", fig)

# 06 workflow stage row funnel
fig, ax = plt.subplots(figsize=(9, 4.5))
stages = ["All rows", "After fillna", "Train", "Test"]
vals = [120, len(X), len(X_train), len(X_test)]
ax.plot(stages, vals, marker="o", color="#2563eb", linewidth=2)
ax.set_ylabel("Row count")
ax.set_title("Prepare and split shrink nothing except the holdout")
for x, v in zip(stages, vals):
    ax.text(x, v + 2, str(v), ha="center")
save("06_workflow_row_funnel.png", fig)

print("charts written to", OUT)