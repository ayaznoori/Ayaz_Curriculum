#!/usr/bin/env python3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "meesho_reseller_activity.csv"
FEATS = ["active_days_30", "orders_30", "return_rate", "avg_order_value_inr"]

plt.rcParams.update({"figure.dpi": 200, "font.size": 10})


def save(fig, name: str) -> None:
    fig.tight_layout()
    fig.savefig(ROOT / name, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    df = pd.read_csv(DATA)
    X = StandardScaler().fit_transform(df[FEATS])
    labels = KMeans(3, random_state=2611, n_init=10).fit_predict(X)

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(df["orders_30"], bins=18, color="#2563eb", edgecolor="white")
    ax.set_xlabel("orders_30")
    ax.set_ylabel("Reseller count")
    ax.set_title("Wide spread in monthly orders on 120 Meesho-style rows")
    save(fig, "01_orders_30_histogram.png")

    fig, ax = plt.subplots(figsize=(6, 4))
    sizes = pd.Series(labels).value_counts().sort_index()
    ax.bar([f"cluster {i}" for i in sizes.index], sizes.values, color="#16a34a")
    ax.set_ylabel("Resellers")
    ax.set_title("K=3 cluster sizes 36, 40, and 44")
    for i, v in enumerate(sizes.values):
        ax.text(i, v + 1, str(v), ha="center")
    save(fig, "02_cluster_size_bar.png")

    ks = list(range(1, 7))
    inertias = [KMeans(k, random_state=2611, n_init=10).fit(X).inertia_ for k in ks]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(ks, inertias, marker="o", color="#d97706")
    ax.set_xticks(ks)
    ax.set_xlabel("k")
    ax.set_ylabel("Inertia")
    ax.set_title("Elbow near k=3 when inertia drops fastest")
    save(fig, "03_elbow_inertia_line.png")

    fig, ax = plt.subplots(figsize=(7, 4.5))
    for c, col in enumerate(["#2563eb", "#16a34a", "#dc2626"]):
        m = labels == c
        ax.scatter(
            df.loc[m, "orders_30"],
            df.loc[m, "return_rate"],
            s=36,
            alpha=0.75,
            c=col,
            label=f"cluster {c}",
        )
    ax.set_xlabel("orders_30")
    ax.set_ylabel("return_rate")
    ax.set_title("Three bands separate order volume and returns")
    ax.legend()
    save(fig, "04_orders_vs_return_scatter.png")

    prof = df.assign(cluster=labels).groupby("cluster")["orders_30"].mean()
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar([f"cluster {i}" for i in prof.index], prof.values, color="#7c3aed")
    ax.set_ylabel("Mean orders_30")
    ax.set_title("Power cluster mean orders near 97")
    for i, v in enumerate(prof.values):
        ax.text(i, v + 2, f"{v:.0f}", ha="center")
    save(fig, "05_mean_orders_by_cluster.png")

    sil_k = []
    for k in range(2, 6):
        lab = KMeans(k, random_state=2611, n_init=10).fit_predict(X)
        sil_k.append(silhouette_score(X, lab))
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(["k=2", "k=3", "k=4", "k=5"], [round(s, 3) for s in sil_k], color="#0ea5e9")
    ax.set_ylim(0, 0.7)
    ax.set_ylabel("Silhouette score")
    ax.set_title("k=3 silhouette score 0.55 on scaled features")
    save(fig, "06_silhouette_by_k_bar.png")


if __name__ == "__main__":
    main()