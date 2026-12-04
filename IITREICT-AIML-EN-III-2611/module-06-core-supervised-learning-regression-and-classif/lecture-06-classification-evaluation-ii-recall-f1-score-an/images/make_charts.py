#!/usr/bin/env python3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_score, recall_score
from sklearn.metrics import confusion_matrix

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "airtel_prepaid_alerts.csv"
FEATS = ["amount_inr", "tenure_months", "is_night", "device_swaps_30d"]

plt.rcParams.update({"figure.dpi": 200, "font.size": 10})


def save(fig, name: str) -> None:
    fig.tight_layout()
    fig.savefig(ROOT / name, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    df = pd.read_csv(DATA)
    tr, va = df.iloc[:72], df.iloc[72:96]
    m = LogisticRegression(max_iter=500, random_state=2611).fit(tr[FEATS], tr["fraud_flag"])
    p_va = m.predict_proba(va[FEATS])[:, 1]
    pred_hi = (p_va >= 0.5).astype(int)
    pred_lo = (p_va >= 0.06).astype(int)

    fig, ax = plt.subplots(figsize=(6, 4))
    rate = df["fraud_flag"].mean()
    ax.bar(["fraud_flag rate"], [rate], color="#7c3aed")
    ax.set_ylim(0, 0.25)
    ax.set_ylabel("Share of alerts")
    ax.set_title(f"Rare fraud rate {rate:.2f} on 120 prepaid alerts")
    save(fig, "01_fraud_rate_bar.png")

    tn, fp, fn, tp = confusion_matrix(va["fraud_flag"], pred_hi).ravel()
    fig, ax = plt.subplots(figsize=(7, 4))
    labels = ["TN", "FP", "FN", "TP"]
    vals = [tn, fp, fn, tp]
    ax.bar(labels, vals, color=["#2563eb", "#f97316", "#dc2626", "#16a34a"])
    ax.set_ylabel("Validation rows at cutoff 0.5")
    ax.set_title("Confusion cells: three missed frauds (FN=3)")
    for b, v in zip(labels, vals):
        ax.text(b, v + 0.1, str(v), ha="center")
    save(fig, "02_confusion_cells_val_05.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    metrics = ["precision", "recall", "F1"]
    hi = [
        precision_score(va["fraud_flag"], pred_hi, zero_division=0),
        recall_score(va["fraud_flag"], pred_hi),
        f1_score(va["fraud_flag"], pred_hi),
    ]
    lo = [
        precision_score(va["fraud_flag"], pred_lo, zero_division=0),
        recall_score(va["fraud_flag"], pred_lo),
        f1_score(va["fraud_flag"], pred_lo),
    ]
    x = range(len(metrics))
    w = 0.35
    ax.bar([i - w / 2 for i in x], hi, w, label="cutoff 0.5", color="#2563eb")
    ax.bar([i + w / 2 for i in x], lo, w, label="cutoff 0.06", color="#16a34a")
    ax.set_xticks(list(x))
    ax.set_xticklabels(metrics)
    ax.set_ylim(0, 0.85)
    ax.set_title("Recall rises when cutoff drops; precision falls")
    ax.legend()
    save(fig, "03_metric_compare_cutoffs.png")

    thresholds = [0.5, 0.2, 0.1, 0.08, 0.06, 0.04]
    recs, f1s = [], []
    for t in thresholds:
        pr = (p_va >= t).astype(int)
        recs.append(recall_score(va["fraud_flag"], pr))
        f1s.append(f1_score(va["fraud_flag"], pr))
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(thresholds, recs, marker="o", color="#16a34a", label="recall")
    ax.plot(thresholds, f1s, marker="s", color="#d97706", label="F1")
    ax.set_xlabel("Probability cutoff on validation")
    ax.set_ylabel("Score")
    ax.set_title("F1 peaks near 0.06 while recall climbs")
    ax.invert_xaxis()
    ax.legend()
    save(fig, "04_recall_f1_vs_threshold.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    pol = ["missed fraud cost", "false alarm cost", "balanced desk"]
    pick = ["recall", "precision", "F1"]
    scores = [
        recall_score(va["fraud_flag"], pred_lo),
        precision_score(va["fraud_flag"], pred_hi, zero_division=0),
        f1_score(va["fraud_flag"], pred_lo),
    ]
    ax.bar(pol, scores, color=["#dc2626", "#2563eb", "#d97706"])
    ax.set_ylim(0, 0.85)
    ax.set_ylabel("Validation score at chosen cutoff")
    ax.set_title("Metric choice tracks business pain")
    plt.setp(ax.xaxis.get_majorticklabels(), rotation=15, ha="right")
    save(fig, "05_metric_selection_bar.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ["train", "validation", "test"]
    vals = [72, 24, 24]
    ax.bar(bars, vals, color=["#2563eb", "#16a34a", "#d97706"])
    ax.set_ylabel("Alert count")
    ax.set_title("72 train, 24 validation, 24 test holdout")
    for b, v in zip(bars, vals):
        ax.text(b, v + 1, str(v), ha="center")
    save(fig, "06_split_sizes_bar.png")

    print("wrote charts to", ROOT)


if __name__ == "__main__":
    main()