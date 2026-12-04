"""Offline charts for Feature Engineering Strategies (dpi 200)."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "campus_fresh_features.csv"
OUT = Path(__file__).resolve().parent
TARGET = "sla_miss_flag"
BASE = ["distance_km", "basket_rupees", "item_count", "rain_flag"]


def load():
    df = pd.read_csv(DATA)
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["order_dow"] = df["order_date"].dt.day_of_week
    df["is_weekend"] = (df["order_dow"] >= 5).astype(int)
    df["note_len"] = df["driver_note"].str.len()
    df["late_word"] = df["driver_note"].str.contains("late|delay|rain", case=False).astype(int)
    df["avg_item_rupees"] = (df["basket_rupees"] / df["item_count"]).round(2)
    return df


def chart_non_numeric(df):
    non_num = sum(not pd.api.types.is_numeric_dtype(df[c]) for c in df.columns)
    num = len(df.columns) - non_num
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(["numeric", "non_numeric"], [num, non_num], color=["#2563eb", "#f97316"])
    ax.set_title("Campus fresh orders: column types on 120 rows")
    ax.set_ylabel("column count")
    for i, v in enumerate([num, non_num]):
        ax.text(i, v + 0.1, str(v), ha="center")
    fig.tight_layout()
    fig.savefig(OUT / "01_non_numeric_counts.png", dpi=200)
    plt.close(fig)


def chart_dow(df):
    counts = df["order_dow"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(counts.index.astype(str), counts.values, color="#16a34a")
    ax.set_title("Order weekday index counts (0=Mon … 6=Sun)")
    ax.set_xlabel("order_dow")
    ax.set_ylabel("orders")
    fig.tight_layout()
    fig.savefig(OUT / "02_order_dow_hist.png", dpi=200)
    plt.close(fig)


def chart_onehot(train):
    enc = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
    hot = enc.fit_transform(train[["zone", "slot_label"]])
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(["one_hot_width"], [hot.shape[1]], color="#7c3aed")
    ax.set_ylim(0, 10)
    ax.set_title("One-hot width from zone and slot_label on train")
    ax.text(0, hot.shape[1] + 0.2, str(hot.shape[1]), ha="center")
    fig.tight_layout()
    fig.savefig(OUT / "03_onehot_width_bar.png", dpi=200)
    plt.close(fig)


def chart_scores(df):
    train, test = train_test_split(df, test_size=0.2, random_state=2615, stratify=df[TARGET])
    train, val = train_test_split(train, test_size=0.25, random_state=2615, stratify=train[TARGET])
    m0 = DecisionTreeClassifier(max_depth=3, random_state=0).fit(train[BASE], train[TARGET])
    base = m0.score(val[BASE], val[TARGET])
    safe = BASE + ["order_dow", "is_weekend", "avg_item_rupees"]
    enc = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
    Xtr = np.hstack([train[safe].values, enc.fit_transform(train[["zone", "slot_label"]])])
    Xva = np.hstack([val[safe].values, enc.transform(val[["zone", "slot_label"]])])
    m1 = DecisionTreeClassifier(max_depth=3, random_state=0).fit(Xtr, train[TARGET])
    full = m1.score(Xva, val[TARGET])
    fig, ax = plt.subplots(figsize=(7, 4))
    labels = ["base_numeric", "safe_engineered"]
    vals = [base, full]
    ax.bar(labels, vals, color=["#94a3b8", "#2563eb"])
    ax.set_ylim(0, 1)
    ax.set_ylabel("validation accuracy")
    ax.set_title("Validation score after train-only feature prep")
    for i, v in enumerate(vals):
        ax.text(i, v + 0.02, f"{v:.3f}", ha="center")
    fig.tight_layout()
    fig.savefig(OUT / "04_val_score_compare.png", dpi=200)
    plt.close(fig)


def chart_corr(df):
    train, _ = train_test_split(df, test_size=0.2, random_state=2615, stratify=df[TARGET])
    c = train[["late_word", "order_dow", "distance_km", TARGET]].corr()[TARGET].drop(TARGET).abs()
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(c.index, c.values, color=["#dc2626", "#60a5fa", "#16a34a"])
    ax.set_ylim(0, 1.05)
    ax.set_title("Absolute correlation with sla_miss_flag on train")
    ax.set_ylabel("|correlation|")
    fig.tight_layout()
    fig.savefig(OUT / "05_target_corr_bar.png", dpi=200)
    plt.close(fig)


def chart_zone(df):
    counts = df["zone"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(counts.index, counts.values, color="#0ea5e9")
    ax.set_title("Order counts by campus zone on 120 rows")
    ax.set_ylabel("orders")
    fig.tight_layout()
    fig.savefig(OUT / "06_zone_counts.png", dpi=200)
    plt.close(fig)


def main():
    df = load()
    train, _ = train_test_split(df, test_size=0.2, random_state=2615, stratify=df[TARGET])
    train, _ = train_test_split(train, test_size=0.25, random_state=2615, stratify=train[TARGET])
    chart_non_numeric(df)
    chart_dow(df)
    chart_onehot(train)
    chart_scores(df)
    chart_corr(df)
    chart_zone(df)
    print("wrote charts to", OUT)


if __name__ == "__main__":
    main()