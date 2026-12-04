"""Run cumulative lecture blocks; paste stdout into lecture-script.md."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parent
df = pd.read_csv(ROOT / "zomato_partner_sla.csv")
TARGET = "sla_miss_flag"
NUM = ["distance_km", "basket_rupees", "item_count", "rain_flag"]
CAT = ["zone"]

print("=== block 1 load ===")
print("rows", len(df), "miss_rate", round(df[TARGET].mean(), 3))

train, test = train_test_split(
    df, test_size=0.2, random_state=2615, stratify=df[TARGET]
)
train, val = train_test_split(
    train, test_size=0.25, random_state=2615, stratify=train[TARGET]
)
print("=== block 2 split ===")
print("train", len(train), "val", len(val), "test", len(test))

pre = ColumnTransformer(
    [
        ("num", StandardScaler(), NUM),
        ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), CAT),
    ]
)

candidates = {
    "logit": LogisticRegression(max_iter=500, random_state=2611),
    "tree_shallow": DecisionTreeClassifier(max_depth=3, random_state=2611),
    "tree_deep": DecisionTreeClassifier(max_depth=None, random_state=2611),
}

print("=== block 3 validation leaderboard ===")
rows = []
for name, est in candidates.items():
    pipe = Pipeline([("pre", pre), ("clf", est)])
    pipe.fit(train, train[TARGET])
    p_tr = pipe.predict(train)
    p_va = pipe.predict(val)
    rows.append(
        (
            name,
            round(accuracy_score(train[TARGET], p_tr), 3),
            round(recall_score(train[TARGET], p_tr), 3),
            round(accuracy_score(val[TARGET], p_va), 3),
            round(recall_score(val[TARGET], p_va), 3),
            round(f1_score(val[TARGET], p_va), 3),
        )
    )
for r in rows:
    print(r)

print("=== block 4 pick winner on val recall ===")
best = max(rows, key=lambda x: (x[4], x[5]))
print("winner", best[0], "val_recall", best[4], "val_f1", best[5])

winner = candidates[best[0]]
final = Pipeline([("pre", pre), ("clf", winner)])
final.fit(train, train[TARGET])
p_te = final.predict(test)
print("=== block 5 locked test readout ===")
print(
    "test_recall",
    round(recall_score(test[TARGET], p_te), 3),
    "test_f1",
    round(f1_score(test[TARGET], p_te), 3),
)

readout = {
    "problem": "zomato_partner_sla_miss",
    "winner": best[0],
    "val_recall": best[4],
    "val_f1": best[5],
    "test_recall": round(recall_score(test[TARGET], p_te), 3),
    "test_f1": round(f1_score(test[TARGET], p_te), 3),
    "rule": "pick highest validation recall, break ties with validation F1",
}
print("=== readout dict ===")
print(json.dumps(readout, indent=2))