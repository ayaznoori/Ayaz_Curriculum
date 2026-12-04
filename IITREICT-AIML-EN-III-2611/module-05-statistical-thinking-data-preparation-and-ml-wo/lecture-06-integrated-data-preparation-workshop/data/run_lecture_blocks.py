#!/usr/bin/env python3
"""Run integrated prep workshop code blocks; print outputs for lecture-script.md."""
from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "campus_fresh_raw_messy.csv"
LOG = ROOT / "prep_log.json"
TARGET = "sla_miss_flag"


def clean_raw(raw: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    log: list[str] = []
    n0 = len(raw)
    log.append(f"loaded {n0} raw rows")
    df = raw.drop_duplicates(subset=["order_id"], keep="first").copy()
    log.append(f"drop_duplicate_order_id removed {n0 - len(df)} rows")
    df["distance_km"] = (
        df["distance_km"].astype(str).str.replace("km", "", case=False).str.strip()
    )
    df["distance_km"] = pd.to_numeric(df["distance_km"], errors="coerce")
    df["basket_rupees"] = (
        df["basket_rupees"].astype(str).str.replace(",", "").replace({"": np.nan, "NA": np.nan})
    )
    df["basket_rupees"] = pd.to_numeric(df["basket_rupees"], errors="coerce")
    df["item_count"] = pd.to_numeric(
        df["item_count"].astype(str).str.replace(",", ""), errors="coerce"
    )
    df["zone"] = df["zone"].str.strip().str.title()
    rain_map = {"yes": 1, "no": 0, "1": 1, "0": 0, 1: 1, 0: 0}
    df["rain_flag"] = df["rain_flag"].map(lambda x: rain_map.get(x, x))
    df["rain_flag"] = pd.to_numeric(df["rain_flag"], errors="coerce").fillna(0).astype(int)
    bad_date = pd.to_datetime(df["order_date"], errors="coerce").isna() & df["order_date"].notna()
    df.loc[bad_date, "order_date"] = pd.NA
    df["slot_label"] = df["slot_label"].replace("", "unknown")
    df["driver_note"] = df["driver_note"].fillna("on time")
    med_basket = df["basket_rupees"].median()
    df["basket_rupees"] = df["basket_rupees"].fillna(med_basket)
    log.append(f"median_impute_basket_rupees {int(med_basket)}")
    df = df.dropna(subset=["distance_km", "item_count"]).copy()
    log.append(f"rows_after_clean {len(df)}")
    return df, log


def engineer(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["order_date"] = pd.to_datetime(out["order_date"], errors="coerce")
    out["order_dow"] = out["order_date"].dt.day_of_week.fillna(0).astype(int)
    out["is_weekend"] = (out["order_dow"] >= 5).astype(int)
    out["note_len"] = out["driver_note"].astype(str).str.len()
    out["avg_item_rupees"] = (out["basket_rupees"] / out["item_count"]).round(2)
    return out


def main() -> None:
    raw = pd.read_csv(RAW)
    print("block1")
    print("raw_rows", len(raw))
    print("dup_order_ids", int(raw["order_id"].duplicated().sum()))

    clean, clog = clean_raw(raw)
    print("block1_extend")
    print("clean_rows", len(clean))
    print("clog_tail", clog[-1])

    df = engineer(clean)
    print("block2")
    train, test = train_test_split(
        df, test_size=0.2, random_state=2615, stratify=df[TARGET]
    )
    train, val = train_test_split(
        train, test_size=0.25, random_state=2615, stratify=train[TARGET]
    )
    print("train", len(train), "val", len(val), "test", len(test))
    print("test_miss_rate", round(test[TARGET].mean(), 3))

    print("block2_extend")
    leaky = StandardScaler().fit(df[["distance_km", "basket_rupees"]])
    honest = StandardScaler().fit(train[["distance_km", "basket_rupees"]])
    test_dist = test["distance_km"].iloc[0]
    z_leak = (test_dist - leaky.mean_[0]) / leaky.scale_[0]
    z_hon = (test_dist - honest.mean_[0]) / honest.scale_[0]
    print("z_leaky_first_test_dist", round(z_leak, 3))
    print("z_honest_first_test_dist", round(z_hon, 3))

    print("block3")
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
    x_val = prep.transform(val)
    x_test = prep.transform(test)
    m = DecisionTreeClassifier(max_depth=3, random_state=0).fit(x_train, train[TARGET])
    print("matrix_width", x_train.shape[1])
    print("val_score", round(m.score(x_val, val[TARGET]), 3))
    print("test_score", round(m.score(x_test, test[TARGET]), 3))

    full_log = {
        "clean_steps": clog,
        "split": {"train": len(train), "val": len(val), "test": len(test), "seed": 2615},
        "dropped_columns": ["order_id", "order_date", "driver_note", "delivery_minutes"],
        "matrix_width": int(x_train.shape[1]),
        "val_score": round(m.score(x_val, val[TARGET]), 3),
        "test_score": round(m.score(x_test, test[TARGET]), 3),
    }
    LOG.write_text(json.dumps(full_log, indent=2))
    print("block3_extend")
    print("log_keys", len(full_log))
    print("wrote", LOG.name)

    print("block4_peer")
    peer = {"median_on_all": "leak", "drop_late_word": "good", "fit_scaler_on_train": "good"}
    rubric = sum(v == "good" for v in peer.values())
    print("peer_good_count", rubric, "of", len(peer))

    print("closing")
    print("final_rows", len(df), "prep_fitted_on", "train_only")


if __name__ == "__main__":
    main()