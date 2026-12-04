"""Run cumulative lecture blocks; paste stdout into lecture-script.md."""
import math

import numpy as np
import pandas as pd

ROOT = __file__.replace("data/run_lecture_blocks.py", "")
df = pd.read_csv("data/meesho_reseller_engagement.csv")


def row_vec(rid):
    r = df.loc[df["reseller_id"] == rid].iloc[0]
    return np.array([r["monthly_orders"], r["avg_basket_inr"]], dtype=float)


def cosine(a, b):
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na == 0 or nb == 0:
        return float("nan")
    return float(np.dot(a, b) / (na * nb))


print("BLOCK1")
n = len(df)
v1 = row_vec("R001")
print(n, [int(x) for x in v1], round(float(np.linalg.norm(v1)), 4))

print("BLOCK2")
v2 = row_vec("R002")
print([int(x) for x in v1 + v2])
print([int(x) for x in v2 - v1])
print([int(x) for x in 3 * v1])

print("BLOCK3")
v3, v4, v5, v6 = row_vec("R003"), row_vec("R004"), row_vec("R005"), row_vec("R006")
print(round(float(np.linalg.norm(v3 - v4)), 4))
print(round(float(np.linalg.norm(v5 - v6)), 4))
print(round(float(np.linalg.norm(v5 - v2)), 4))

print("BLOCK4")
print(round(float(np.dot(v5, v6)), 1), round(cosine(v5, v6), 3))
print(round(cosine(v6, v1), 3), round(cosine(v3, v4), 3))
print(round(cosine(v1, 2 * v1), 3))