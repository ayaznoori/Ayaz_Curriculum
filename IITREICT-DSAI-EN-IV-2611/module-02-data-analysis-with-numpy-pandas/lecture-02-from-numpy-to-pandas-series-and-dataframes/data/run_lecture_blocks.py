#!/usr/bin/env python3
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import pandas as pd
import numpy as np

scores = np.array([88, 92, 76])
print("=== T1 array to series ===")
ser = pd.Series(scores, index=["H101", "H102", "H103"])
print(ser.dtype, ser.index[1], ser.iloc[0])

print("=== T2 dict to df ===")
data = {
    "room": ["H101", "H102", "H103"],
    "block": ["North", "North", "South"],
    "clean_score": [88, 92, 76],
}
mini = pd.DataFrame(data)
print(mini.shape)
print(mini.columns.tolist())
print(mini.iloc[1, 0], mini.iloc[2, 2])

print("=== T3 list columns align ===")
rooms = ["H201", "H202", "H203", "H204"]
blocks = ["East", "East", "East", "South"]
scores2 = [81, 90, 95, 70]
df2 = pd.DataFrame({"room": rooms, "block": blocks, "clean_score": scores2})
print(len(df2), df2["block"].unique().tolist())

print("=== T4 inspect ===")
print(df2.head(2).to_string(index=False))
print("rows", len(df2), "cols", len(df2.columns))
print("mean_score", round(df2["clean_score"].mean(), 1))