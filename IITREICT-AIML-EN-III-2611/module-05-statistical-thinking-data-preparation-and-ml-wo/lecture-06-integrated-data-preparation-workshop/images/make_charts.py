"""Charts for Integrated Data Preparation Workshop (dpi 200)."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "campus_fresh_raw_messy.csv"
OUT = Path(__file__).resolve().parent
TARGET = "sla_miss_flag"


def clean(raw: pd.DataFrame) -> pd.DataFrame:
    df = raw.drop_duplicates(subset=["order_id"], keep="first").copy()
    df["distance_km"] = pd.to_numeric(
        df["distance_km"].astype(str).str.replace("km", "", case=False).str.strip(),
        errors="coerce",
    )
    df["basket_rupees"] = pd.to_numeric(
        df["basket_rupees"]
        .astype(str)
        .str.replace(",", "")
        .replace({"": np.nan, "NA": np.nan}),
        errors="coerce",
    )
    df["item_count"] = pd.to_numeric(
        df["item_count"].astype(str).str.replace(",", ""), errors="coerce"
    )
    df["zone"] = df["zone"].str.strip().str.title()
    rain_map = {"yes": 1, "no": 0, "1": 1, "0": 0}
    df["rain_flag"] = df["rain_flag"].map(lambda x: rain_map.get(x, x))
    df["rain_flag"] = pd.to_numeric(df["rain_flag"], errors="coerce").fillna(0).astype(int)
    df.loc[
        pd.to_datetime(df["order_date"], errors="coerce").isna() & df["order_date"].notna(),
        "order_date",
    ] = pd.NA
    df["slot_label"] = df["slot_label"].replace("", "unknown")
    df["driver_note"] = df["driver_note"].fillna("on time")
    df["basket_rupees"] = df["basket_rupees"].fillna(df["basket_rupees"].median())
    df = df.dropna(subset=["distance_km", "item_count"]).copy()
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["order_dow"] = df["order_date"].dt.day_of_week.fillna(0).astype(int)
    df["is_weekend"] = (df["order_dow"] >= 5).astype(int)
    df["note_len"] = df["driver_note"].astype(str).str.len()
    df["avg_item_rupees"] = (df["basket_rupees"] / df["item_count"]).round(2)
    return df


def main() -> None:
    raw = pd.read_csv(DATA)
    df = clean(raw)
    train, test = train_test_split(
        df, test_size=0.2, random_state=2615, stratify=df[TARGET]
    )
    train, val = train_test_split(
        train, test_size=0.25, random_state=2615, stratify=train[TARGET]
    )

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(["raw_export", "after_clean"], [len(raw), len(df)], color=["#f97316", "#2563eb"])
    ax.set_ylabel("row count")
    ax.set_title("Campus fresh SLA rows before and after cleaning")
    for i, v in enumerate([len(raw), len(df)]):
        ax.text(i, v + 1, str(v), ha="center")
    fig.tight_layout()
    fig.savefig(OUT / "01_raw_vs_clean_rows.png", dpi=200)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4))
    sizes = [len(train), len(val), len(test)]
    ax.bar(["train", "val", "test"], sizes, color=["#16a34a", "#d97706", "#7c3aed"])
    ax.set_title("Holdout sizes after stratified split on 120 orders")
    ax.set_ylabel("rows")
    for i, v in enumerate(sizes):
        ax.text(i, v + 1, str(v), ha="center")
    fig.tight_layout()
    fig.savefig(OUT / "02_split_sizes_bar.png", dpi=200)
    plt.close(fig)

    leaky = StandardScaler().fit(df[["distance_km", "basket_rupees"]])
    honest = StandardScaler().fit(train[["distance_km", "basket_rupees"]])
    td = test["distance_km"].iloc[0]
    z_vals = [
        (td - leaky.mean_[0]) / leaky.scale_[0],
        (td - honest.mean_[0]) / honest.scale_[0],
    ]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(["leaky_fit_all", "train_only_fit"], z_vals, color=["#dc2626", "#2563eb"])
    ax.set_ylabel("z-score for first test distance_km")
    ax.set_title("Scaler fit scope changes test z-score")
    fig.tight_layout()
    fig.savefig(OUT / "03_leaky_vs_honest_z.png", dpi=200)
    plt.close(fig)

    num_cols = [
        "distance_km",
        "basket_rupees",
        "item_count",
        "rain_flag",
        "order_dow",
        "is_weekend",
        "note_len",
        "avg_item_rupees",
    ]
    cat_cols = ["zone", "slot_label"]
    prep = ColumnTransformer(
        [
            ("num", StandardScaler(), num_cols),
            ("cat", OneHotEncoder(sparse_output=False, handle_unknown="ignore"), cat_cols),
        ]
    )
    x_train = prep.fit_transform(train)
    m = DecisionTreeClassifier(max_depth=3, random_state=0).fit(x_train, train[TARGET])
    x_val = prep.transform(val)
    x_test = prep.transform(test)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(
        ["matrix_width", "val_acc", "test_acc"],
        [x_train.shape[1], m.score(x_val, val[TARGET]), m.score(x_test, test[TARGET])],
        color=["#7c3aed", "#16a34a", "#2563eb"],
    )
    ax.set_ylim(0, 18)
    ax.set_title("Model-ready matrix width and holdout scores")
    fig.tight_layout()
    fig.savefig(OUT / "04_matrix_and_scores.png", dpi=200)
    plt.close(fig)

    rates = [train[TARGET].mean(), val[TARGET].mean(), test[TARGET].mean()]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(["train", "val", "test"], rates, color=["#16a34a", "#d97706", "#7c3aed"])
    ax.set_ylim(0, 0.7)
    ax.set_ylabel("sla_miss_flag rate")
    ax.set_title("Stratified miss rates stay near 0.49–0.50 across splits")
    fig.tight_layout()
    fig.savefig(OUT / "05_miss_rate_by_split.png", dpi=200)
    plt.close(fig)

    rubric = {"fit_scaler_train": 1, "median_on_train": 1, "median_on_all_rows": 0}
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(list(rubric.keys()), list(rubric.values()), color=["#16a34a", "#16a34a", "#dc2626"])
    ax.set_ylim(0, 1.2)
    ax.set_ylabel("peer rubric (1=good)")
    ax.set_title("Sample peer-review scores on three prep choices")
    plt.xticks(rotation=15, ha="right")
    fig.tight_layout()
    fig.savefig(OUT / "06_peer_rubric_sample.png", dpi=200)
    plt.close(fig)

    print("saved charts to", OUT)


if __name__ == "__main__":
    main()