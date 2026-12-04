#!/usr/bin/env python3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "campus_bb_picks.csv"
FEATS = ["aisle_walk_m", "weight_g", "sku_count", "rush_flag"]
TARGET = "delay_flag"
SEED = 2616

plt.rcParams.update({"figure.dpi": 200, "font.size": 10})


def save(fig, name: str) -> None:
    fig.tight_layout()
    fig.savefig(ROOT / name, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    df = pd.read_csv(DATA)
    train, test = train_test_split(df, test_size=0.2, random_state=SEED, stratify=df[TARGET])

    fig, ax = plt.subplots(figsize=(7, 4))
    labels = ["aisle_walk_m mean", "weight_g mean"]
    vals = [df["aisle_walk_m"].mean(), df["weight_g"].mean()]
    ax.bar(labels, vals, color=["#2563eb", "#dc2626"])
    ax.set_ylabel("Units on raw columns")
    ax.set_title("Meters vs grams on the same pick table")
    for i, v in enumerate(vals):
        ax.text(i, v * 1.02, f"{v:.0f}" if i else f"{v:.1f}", ha="center")
    save(fig, "01_raw_feature_scale_bar.png")

    fig, ax = plt.subplots(figsize=(6, 4))
    pair = train[FEATS].iloc[:2].values.astype(float)
    sq = (pair[0] - pair[1]) ** 2
    share_raw = sq[1] / sq.sum()
    z_pair = StandardScaler().fit(train[FEATS]).transform(pair)
    sq_z = (z_pair[0] - z_pair[1]) ** 2
    share_z = sq_z[1] / sq_z.sum()
    ax.bar(["raw distance", "after z-score"], [share_raw, share_z], color=["#d97706", "#16a34a"])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Share from weight_g term")
    ax.set_title("Weight dominates raw Euclidean distance between two picks")
    save(fig, "02_weight_distance_share.png")

    fig, ax = plt.subplots(figsize=(6, 4))
    rate = df[TARGET].mean()
    ax.bar(["delay_flag rate"], [rate], color="#7c3aed")
    ax.set_ylim(0, 1)
    ax.set_ylabel("Fraction delayed")
    ax.set_title(f"Pick delay rate {rate:.2f} on 120 invented rows")
    save(fig, "03_delay_rate_bar.png")

    knn_raw = KNeighborsClassifier(n_neighbors=7).fit(train[FEATS], train[TARGET])
    sc = StandardScaler()
    xz = sc.fit_transform(train[FEATS])
    xt = sc.transform(test[FEATS])
    knn_z = KNeighborsClassifier(n_neighbors=7).fit(xz, train[TARGET])
    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ["KNN raw feats", "KNN z-scored"]
    scores = [knn_raw.score(test[FEATS], test[TARGET]), knn_z.score(xt, test[TARGET])]
    ax.bar(bars, scores, color=["#dc2626", "#2563eb"])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Test accuracy")
    ax.set_title("Seven-neighbour KNN on 24 held-out picks")
    for b, v in zip(bars, scores):
        ax.text(b, v + 0.02, f"{v:.3f}", ha="center")
    save(fig, "04_knn_raw_vs_scaled_acc.png")

    tree_raw = DecisionTreeClassifier(max_depth=4, random_state=0).fit(train[FEATS], train[TARGET])
    tree_z = DecisionTreeClassifier(max_depth=4, random_state=0).fit(xz, train[TARGET])
    fig, ax = plt.subplots(figsize=(7, 4))
    bars2 = ["tree raw", "tree z-scored"]
    scores2 = [tree_raw.score(test[FEATS], test[TARGET]), tree_z.score(xt, test[TARGET])]
    ax.bar(bars2, scores2, color=["#16a34a", "#86efac"])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Test accuracy")
    ax.set_title("Depth-4 tree test score unchanged by scaling")
    save(fig, "05_tree_scaling_flat.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(df["pick_time_sec"], bins=14, color="#2563eb", edgecolor="white")
    ax.axvline(85, color="#dc2626", linestyle="--", label="85 s delay cut")
    ax.set_xlabel("Pick time (seconds)")
    ax.set_ylabel("Pick count")
    ax.set_title("Pick time distribution with delay threshold")
    ax.legend()
    save(fig, "06_pick_time_hist.png")


if __name__ == "__main__":
    main()