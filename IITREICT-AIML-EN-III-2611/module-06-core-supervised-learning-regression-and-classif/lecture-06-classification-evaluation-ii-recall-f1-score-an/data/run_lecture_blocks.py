#!/usr/bin/env python3
"""Run lecture cells in cumulative namespace (mirrors verify)."""
from pathlib import Path
import os
import textwrap

ROOT = Path(__file__).resolve().parent.parent
BLOCKS = [
    """
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, recall_score
df = pd.read_csv("data/airtel_prepaid_alerts.csv")
tr, va, te = df.iloc[:72], df.iloc[72:96], df.iloc[96:]
f = ["amount_inr", "tenure_months", "is_night", "device_swaps_30d"]
print("rows", len(df), "fraud_rate", round(df["fraud_flag"].mean(), 3))
""",
    """
m = LogisticRegression(max_iter=500, random_state=2611).fit(tr[f], tr["fraud_flag"])
p_va = m.predict_proba(va[f])[:, 1]
pred = (p_va >= 0.5).astype(int)
print(confusion_matrix(va["fraud_flag"], pred).tolist())
""",
    """
tn, fp, fn, tp = confusion_matrix(va["fraud_flag"], pred).ravel()
print("false_negatives", fn, "recall_at_05", round(recall_score(va["fraud_flag"], pred), 3))
""",
    """
manual_recall = round(tp / (tp + fn), 3)
print("manual_recall", manual_recall)
""",
    """
from sklearn.metrics import f1_score, precision_score
print("precision_at_05", round(precision_score(va["fraud_flag"], pred, zero_division=0), 3))
print("f1_at_05", round(f1_score(va["fraud_flag"], pred), 3))
""",
    """
CUT = 0.06
pred_lo = (p_va >= CUT).astype(int)
print("recall_at_06", round(recall_score(va["fraud_flag"], pred_lo), 3))
print("f1_at_06", round(f1_score(va["fraud_flag"], pred_lo), 3))
""",
    """
print("precision_focus", round(precision_score(va["fraud_flag"], pred, zero_division=0), 3))
print("recall_focus", round(recall_score(va["fraud_flag"], pred_lo), 3))
""",
    """
pred_te = (m.predict_proba(te[f])[:, 1] >= CUT).astype(int)
print("test_recall", round(recall_score(te["fraud_flag"], pred_te), 3))
print("test_precision", round(precision_score(te["fraud_flag"], pred_te, zero_division=0), 3))
""",
    """
print("report", f"Fraud holds — validation recall {recall_score(va['fraud_flag'], pred_lo):.2f} at cutoff {CUT}; test recall {recall_score(te['fraud_flag'], pred_te):.2f} on {len(te)} alerts.")
""",
]

ns = {}
os.chdir(ROOT)
for i, block in enumerate(BLOCKS, 1):
    print("--- block", i, "---")
    exec(textwrap.dedent(block), ns)