"""Offline charts from airtel_prepaid_alerts.csv — same numbers as lecture-script.md."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "airtel_prepaid_alerts.csv")
tr, va = df.iloc[:72], df.iloc[72:96]
f = ["amount_inr", "tenure_months", "is_night", "device_swaps_30d"]
pred = (
    LogisticRegression(max_iter=500, random_state=2611)
    .fit(tr[f], tr["fraud_flag"])
    .predict_proba(va[f])[:, 1]
    >= 0.5
).astype(int)
cm = confusion_matrix(va["fraud_flag"], pred)
tn, fp, fn, tp = cm.ravel()
acc = accuracy_score(va["fraud_flag"], pred)
naive = accuracy_score(va["fraud_flag"], [0] * len(va))
prec = precision_score(va["fraud_flag"], pred, zero_division=0)
rate = va["fraud_flag"].mean()

plt.rcParams.update({"figure.dpi": 200, "font.size": 10})

fig, ax = plt.subplots(figsize=(7, 4))
labels = ["TN", "FP", "FN", "TP"]
vals = [tn, fp, fn, tp]
colors = ["#2563eb", "#dc2626", "#d97706", "#16a34a"]
ax.bar(labels, vals, color=colors)
ax.set_ylabel("validation alert count")
ax.set_title("Confusion matrix cells at threshold 0.5")
for i, v in enumerate(vals):
    ax.text(i, v + 0.15, str(v), ha="center")
fig.tight_layout()
fig.savefig(ROOT / "images" / "01_cm_cell_bars.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(["model accuracy", "always-legit"], [acc, naive], color=["#7c3aed", "#94a3b8"])
ax.set_ylim(0, 1)
ax.set_ylabel("accuracy on 24 validation rows")
ax.set_title("Accuracy can lose to a majority guess")
for i, v in enumerate([acc, naive]):
    ax.text(i, v + 0.02, f"{v:.3f}", ha="center")
fig.tight_layout()
fig.savefig(ROOT / "images" / "02_accuracy_vs_naive.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(["true hold (TP)", "false alarm (FP)"], [tp, fp], color=["#16a34a", "#dc2626"])
ax.set_ylabel("count among predicted fraud")
ax.set_title(f"Precision 0.25 means {fp} false alarms per {tp + fp} holds")
for i, v in enumerate([tp, fp]):
    ax.text(i, v + 0.05, str(v), ha="center")
fig.tight_layout()
fig.savefig(ROOT / "images" / "03_precision_alert_mix.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(["legit (0)", "fraud (1)"], [(va["fraud_flag"] == 0).sum(), va["fraud_flag"].sum()], color=["#2563eb", "#d97706"])
ax.set_ylabel("validation row count")
ax.set_title("Imbalanced validation slice")
for i, v in enumerate([(va["fraud_flag"] == 0).sum(), int(va["fraud_flag"].sum())]):
    ax.text(i, v + 0.3, str(v), ha="center")
fig.tight_layout()
fig.savefig(ROOT / "images" / "04_val_class_balance.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 4))
names = ["fraud rate", "accuracy", "precision"]
vals3 = [rate, acc, prec]
ax.bar(names, vals3, color=["#d97706", "#7c3aed", "#16a34a"])
ax.set_ylim(0, 1)
ax.set_title("Validation brief — three numbers together")
for i, v in enumerate(vals3):
    ax.text(i, v + 0.02, f"{v:.3f}", ha="center")
fig.tight_layout()
fig.savefig(ROOT / "images" / "05_metric_panel_bars.png")
plt.close(fig)

print("charts written")