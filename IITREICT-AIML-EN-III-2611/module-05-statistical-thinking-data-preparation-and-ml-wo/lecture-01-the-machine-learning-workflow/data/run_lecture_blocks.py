#!/usr/bin/env python3
"""Run lecture code blocks; stdout pasted into lecture-script.md."""
from pathlib import Path

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
df = pd.read_csv(ROOT / "merchant_qr_payments.csv")

print("=== block1 ===")
print(len(df), round(df["success_flag"].mean(), 3))

print("=== block2 ===")
stages = ["frame", "prepare", "split", "train", "evaluate"]
print(" -> ".join(stages), "rows", len(df))

print("=== block3 ===")
print("supervised_label", df["success_flag"].name, "labeled_rows", len(df))

print("=== block4 ===")
feat = df[["txn_amount_inr", "network_delay_ms"]].fillna(df[["txn_amount_inr", "network_delay_ms"]].median())
km = KMeans(n_clusters=3, random_state=2611, n_init=10)
labels = km.fit_predict(feat)
print("unsupervised_clusters", len(set(labels)))

print("=== block5 ===")
X = df[["txn_amount_inr", "hour_of_day", "weekend_flag", "network_delay_ms"]].fillna(df["network_delay_ms"].median())
y = df["success_flag"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=2611)
print(len(X_train), len(X_test))

print("=== block6 ===")
scaler = StandardScaler()
X_tr = scaler.fit_transform(X_train)
X_te = scaler.transform(X_test)
model = LogisticRegression(random_state=2611, max_iter=500)
model.fit(X_tr, y_train)
pred = model.predict(X_te)
print(round(accuracy_score(y_test, pred), 3))

print("=== block7 ===")
pipe = Pipeline(
    [("scale", StandardScaler()), ("clf", LogisticRegression(random_state=2611, max_iter=500))]
)
pipe.fit(X_train, y_train)
print(pipe.predict(X_test[:3]).tolist(), round(pipe.score(X_test, y_test), 3))

print("=== block8 closing ===")
print(round(df["success_flag"].mean(), 3), len(X_train), len(X_test), round(pipe.score(X_test, y_test), 3))