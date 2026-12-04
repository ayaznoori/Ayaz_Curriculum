#!/usr/bin/env python3
"""Build messy hostel_room_scores.csv (120 rows) for cleaning lecture."""
import os

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(
    ROOT,
    "..",
    "..",
    "lecture-02-from-numpy-to-pandas-series-and-dataframes",
    "data",
    "hostel_room_scores.csv",
)
OUT = os.path.join(ROOT, "hostel_room_scores.csv")

rng = np.random.default_rng(2611)
df = pd.read_csv(BASE)
assert len(df) == 120

miss_score_idx = rng.choice(df.index, size=12, replace=False)
df.loc[miss_score_idx, "clean_score"] = np.nan

miss_insp_idx = rng.choice(df.index, size=8, replace=False)
df["inspected"] = df["inspected"].astype(object)
df.loc[miss_insp_idx, "inspected"] = np.nan

# Overwrite five rows with exact copies of five others (still 120 rows).
dup_from = rng.choice(df.index, size=5, replace=False)
dup_to = rng.choice(df.index, size=5, replace=False)
for src, dst in zip(dup_from, dup_to):
    df.loc[dst] = df.loc[src].values

df.to_csv(OUT, index=False)
print(f"wrote {OUT} rows={len(df)}")