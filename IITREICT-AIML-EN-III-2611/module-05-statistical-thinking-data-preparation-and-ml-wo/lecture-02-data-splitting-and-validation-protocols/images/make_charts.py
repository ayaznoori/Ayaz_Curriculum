#!/usr/bin/env python3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "campus_fresh_sla.csv"
FEATS = ["distance_km", "basket_rupees", "item_count", "rain_flag"]
TARGET = "sla_miss_flag"
SEED = 2615

plt.rcParams.update({"figure.dpi": 200, "font.size": 10})


def save(fig, name: str) -> None:
    fig.tight_layout()
    fig.savefig(ROOT / name, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    df = pd.read_csv(DATA)
    train, rest = train_test_split(df, test_size=0.4, random_state=SEED, stratify=df[TARGET])
    val, test = train_test_split(rest, test_size=0.5, random_state=SEED, stratify=rest[TARGET])

    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ["train", "validation", "test"]
    vals = [len(train), len(val), len(test)]
    ax.bar(bars, vals, color=["#2563eb", "#16a34a", "#d97706"])
    ax.set_ylabel("Row count")
    ax.set_title("Campus fresh SLA rows after 60/20/20 split")
    for b, v in zip(bars, vals):
        ax.text(b, v + 1, str(v), ha="center")
    save(fig, "01_split_sizes_bar.png")

    fig, ax = plt.subplots(figsize=(6, 4))
    miss = df[TARGET].mean()
    ax.bar(["all rows"], [miss], color="#7c3aed")
    ax.set_ylim(0, 1)
    ax.set_ylabel("SLA miss rate")
    ax.set_title(f"Target sla_miss_flag rate {miss:.2f} on 120 orders")
    save(fig, "02_miss_rate_bar.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    deep = DecisionTreeClassifier(max_depth=None, random_state=0).fit(train[FEATS], train[TARGET])
    shallow = DecisionTreeClassifier(max_depth=3, random_state=0).fit(train[FEATS], train[TARGET])
    labels = ["deep train", "deep val", "shallow train", "shallow val"]
    scores = [
        deep.score(train[FEATS], train[TARGET]),
        deep.score(val[FEATS], val[TARGET]),
        shallow.score(train[FEATS], train[TARGET]),
        shallow.score(val[FEATS], val[TARGET]),
    ]
    ax.bar(labels, scores, color=["#dc2626", "#f87171", "#2563eb", "#93c5fd"])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Accuracy")
    ax.set_title("Memorising train rows vs validation check")
    plt.setp(ax.xaxis.get_majorticklabels(), rotation=25, ha="right")
    save(fig, "03_overfit_train_val_bar.png")

    depths = [2, 4, 8]
    val_scores = []
    for d in depths:
        m = DecisionTreeClassifier(max_depth=d, random_state=0).fit(train[FEATS], train[TARGET])
        val_scores.append(m.score(val[FEATS], val[TARGET]))
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar([str(d) for d in depths], val_scores, color="#16a34a")
    ax.set_xlabel("max_depth tuned on validation")
    ax.set_ylabel("Validation accuracy")
    ax.set_title("Validation guides depth choice")
    save(fig, "04_depth_val_scores_bar.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(df["delivery_minutes"], bins=18, color="#0ea5e9", edgecolor="white")
    ax.axvline(33, color="#dc2626", linestyle="--", label="33 min SLA cut")
    ax.set_xlabel("Delivery minutes")
    ax.set_ylabel("Orders")
    ax.set_title("Delivery minutes with SLA cut at 33")
    ax.legend()
    save(fig, "05_delivery_minutes_hist.png")

    fig, ax = plt.subplots(figsize=(6, 4))
    rates = [train[TARGET].mean(), val[TARGET].mean(), test[TARGET].mean()]
    ax.bar(bars, rates, color=["#2563eb", "#16a34a", "#d97706"])
    ax.set_ylim(0, 0.7)
    ax.set_ylabel("Miss rate")
    ax.set_title("Stratified miss rate by split")
    save(fig, "06_split_miss_rate_bar.png")

    print("wrote charts to", ROOT)


if __name__ == "__main__":
    main()