#!/usr/bin/env python3
"""Run cumulative lecture blocks and print outputs for paste into lecture-script.md."""
from __future__ import annotations

import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent / "campus_fresh_sla.csv"
FEATS = ["distance_km", "basket_rupees", "item_count", "rain_flag"]
TARGET = "sla_miss_flag"
SPLIT_SEED = 2615


def banner(name: str) -> None:
    print(f"\n=== {name} ===")


def main() -> None:
    if not DATA.is_file():
        print("missing", DATA, file=sys.stderr)
        sys.exit(1)

    import pandas as pd
    from sklearn.model_selection import train_test_split
    from sklearn.tree import DecisionTreeClassifier

    banner("t1_load")
    df = pd.read_csv(DATA)
    print("rows", len(df))
    print("target", TARGET, "miss_rate", round(df[TARGET].mean(), 3))

    banner("t1_split_holdout")
    train, test = train_test_split(df, test_size=0.2, random_state=SPLIT_SEED, stratify=df[TARGET])
    print(len(train), len(test))
    print("test_miss_rate", round(test[TARGET].mean(), 3))

    banner("t2_three_way")
    train2, rest = train_test_split(df, test_size=0.4, random_state=SPLIT_SEED, stratify=df[TARGET])
    val, test2 = train_test_split(rest, test_size=0.5, random_state=SPLIT_SEED, stratify=rest[TARGET])
    print(len(train2), len(val), len(test2))

    banner("t2_tune_depth")
    best_depth, best_val = 2, 0.0
    for depth in [2, 4, 8, None]:
        m = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(
            train2[FEATS], train2[TARGET]
        )
        sc = m.score(val[FEATS], val[TARGET])
        if sc > best_val:
            best_val, best_depth = sc, depth
    print("best_depth", best_depth, "val_score", round(best_val, 3))

    banner("t3_overfit")
    deep = DecisionTreeClassifier(max_depth=None, random_state=0).fit(train2[FEATS], train2[TARGET])
    shallow = DecisionTreeClassifier(max_depth=3, random_state=0).fit(train2[FEATS], train2[TARGET])
    print(
        "deep_train",
        round(deep.score(train2[FEATS], train2[TARGET]), 3),
        "deep_val",
        round(deep.score(val[FEATS], val[TARGET]), 3),
    )
    print(
        "shallow_train",
        round(shallow.score(train2[FEATS], train2[TARGET]), 3),
        "shallow_val",
        round(shallow.score(val[FEATS], val[TARGET]), 3),
    )

    banner("t4_final_test")
    final = DecisionTreeClassifier(max_depth=3, random_state=0).fit(
        pd.concat([train2, val]), pd.concat([train2, val])[TARGET],
    )
    # fit on train+val features only
    tv = pd.concat([train2, val], ignore_index=True)
    final = DecisionTreeClassifier(max_depth=3, random_state=0).fit(tv[FEATS], tv[TARGET])
    print("test_rows_used_in_fit", 0)
    print("final_test_score", round(final.score(test2[FEATS], test2[TARGET]), 3))
    print("test_held_until_now", len(test2))

    banner("closing")
    print(int(df[TARGET].sum()), "misses", "of", len(df))


if __name__ == "__main__":
    main()