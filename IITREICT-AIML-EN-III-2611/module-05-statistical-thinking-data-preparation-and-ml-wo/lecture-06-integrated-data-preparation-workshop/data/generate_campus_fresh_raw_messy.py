#!/usr/bin/env python3
"""Messy campus fresh export for the integrated prep workshop — 125 rows before clean."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

SEED = 1706
SRC = (
    Path(__file__).resolve().parents[2]
    / "lecture-03-feature-engineering-strategies/data/campus_fresh_features.csv"
)
OUT = Path(__file__).resolve().parent / "campus_fresh_raw_messy.csv"


def main() -> None:
    df = pd.read_csv(SRC)
    assert len(df) == 120
    messy = df.astype(
        {
            "distance_km": "string",
            "basket_rupees": "string",
            "item_count": "string",
            "zone": "string",
            "rain_flag": "string",
            "slot_label": "string",
            "driver_note": "string",
            "order_date": "string",
        }
    ).copy()
    messy.loc[0, "distance_km"] = "5.32 km"
    messy.loc[1, "distance_km"] = "1.46km"
    messy.loc[2, "basket_rupees"] = ""
    messy.loc[3, "basket_rupees"] = "NA"
    messy.loc[4, "item_count"] = "9,"
    messy.loc[5, "zone"] = "north"
    messy.loc[6, "zone"] = "EAST"
    messy.loc[7, "rain_flag"] = "yes"
    messy.loc[8, "rain_flag"] = "no"
    messy.loc[9, "slot_label"] = ""
    messy.loc[10, "driver_note"] = ""
    messy.loc[11, "order_date"] = "2026-13-40"
    dup = messy.iloc[12:14].copy()
    dup.iloc[0, messy.columns.get_loc("order_id")] = "AM0012"
    dup.iloc[1, messy.columns.get_loc("order_id")] = "AM0099"
    messy = pd.concat([messy, dup], ignore_index=True)
    assert len(messy) == 122
    OUT.parent.mkdir(parents=True, exist_ok=True)
    messy.to_csv(OUT, index=False)
    print("wrote", OUT, "rows", len(messy))


if __name__ == "__main__":
    main()