#!/usr/bin/env python3
"""Run cumulative lecture blocks and print outputs for paste into lecture-script.md."""
from __future__ import annotations

import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent / "campus_bb_picks.csv"
FEATS = ["aisle_walk_m", "weight_g", "sku_count", "rush_flag"]
TARGET = "delay_flag"
SPLIT_SEED = 2616


def banner(name: str) -> None:
    print(f"\n=== {name} ===")


def main() -> None:
    if not DATA.is_file():
        print("missing", DATA, file=sys.stderr)
        sys.exit(1)

    import numpy as np
    import pandas as pd
    from sklearn.model_selection import train_test_split
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.preprocessing import MinMaxScaler, StandardScaler
    from sklearn.tree import DecisionTreeClassifier

    banner("t1_load_scale_gap")
    df = pd.read_csv(DATA)
    print("rows", len(df))
    print("weight_g_mean", int(df["weight_g"].mean()))
    print("aisle_walk_m_mean", round(df["aisle_walk_m"].mean(), 1))
    print("delay_rate", round(df[TARGET].mean(), 3))

    banner("t1_raw_ranges")
    print("weight_min_max", int(df["weight_g"].min()), int(df["weight_g"].max()))
    print("aisle_min_max", round(df["aisle_walk_m"].min(), 1), round(df["aisle_walk_m"].max(), 1))

    banner("t1_distance_share")
    train, test = train_test_split(df, test_size=0.2, random_state=SPLIT_SEED, stratify=df[TARGET])
    pair = train[FEATS].iloc[:2].values.astype(float)
    sq = (pair[0] - pair[1]) ** 2
    print("weight_sq_dist_share", round(sq[1] / sq.sum(), 3))
    z_pair = StandardScaler().fit(train[FEATS]).transform(pair)
    sq_z = (z_pair[0] - z_pair[1]) ** 2
    print("weight_share_after_z", round(sq_z[1] / sq_z.sum(), 3))

    banner("t1_knn_unscaled")
    knn_raw = KNeighborsClassifier(n_neighbors=7).fit(train[FEATS], train[TARGET])
    print("train", len(train), "test", len(test))
    print("knn_unscaled_test_acc", round(knn_raw.score(test[FEATS], test[TARGET]), 3))

    banner("t2_standard_scaler")
    sc = StandardScaler()
    x_train_z = sc.fit_transform(train[FEATS])
    x_test_z = sc.transform(test[FEATS])
    print("z_col0_mean", round(x_train_z[:, 0].mean(), 3))
    print("z_col0_std", round(x_train_z[:, 0].std(), 3))
    knn_z = KNeighborsClassifier(n_neighbors=7).fit(x_train_z, train[TARGET])
    print("knn_scaled_test_acc", round(knn_z.score(x_test_z, test[TARGET]), 3))

    banner("t2_minmax")
    mm = MinMaxScaler()
    x_train_mm = mm.fit_transform(train[FEATS])
    print("mm_col1_min", round(x_train_mm[:, 1].min(), 3))
    print("mm_col1_max", round(x_train_mm[:, 1].max(), 3))
    knn_mm = KNeighborsClassifier(n_neighbors=7).fit(x_train_mm, train[TARGET])
    print("knn_minmax_test_acc", round(knn_mm.score(mm.transform(test[FEATS]), test[TARGET]), 3))

    banner("t3_tree_no_scale")
    tree = DecisionTreeClassifier(max_depth=4, random_state=0).fit(train[FEATS], train[TARGET])
    tree_z = DecisionTreeClassifier(max_depth=4, random_state=0).fit(x_train_z, train[TARGET])
    print("tree_raw_test", round(tree.score(test[FEATS], test[TARGET]), 3))
    print("tree_z_test", round(tree_z.score(x_test_z, test[TARGET]), 3))

    banner("t4_leakage_vs_train_fit")
    leaky = StandardScaler().fit(df[FEATS])
    z_leak = leaky.transform(test[FEATS])
    print("leaky_test_z_mean", round(z_leak[:, 0].mean(), 3))
    clean = StandardScaler().fit(train[FEATS])
    z_clean = clean.transform(test[FEATS])
    print("trainfit_test_z_mean", round(z_clean[:, 0].mean(), 3))
    knn_leak = KNeighborsClassifier(n_neighbors=7).fit(
        leaky.transform(train[FEATS]), train[TARGET]
    )
    knn_clean = KNeighborsClassifier(n_neighbors=7).fit(
        clean.transform(train[FEATS]), train[TARGET]
    )
    print("knn_leak_test", round(knn_leak.score(z_leak, test[TARGET]), 3))
    print("knn_clean_test", round(knn_clean.score(z_clean, test[TARGET]), 3))


if __name__ == "__main__":
    main()