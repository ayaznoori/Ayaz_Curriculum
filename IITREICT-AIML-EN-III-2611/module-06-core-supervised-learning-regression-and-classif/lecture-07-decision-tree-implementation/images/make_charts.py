#!/usr/bin/env python3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "delhivery_lane_manifest.csv"
FEATS = ["distance_km", "weight_kg", "is_cod"]
TARGET = "late_flag"

plt.rcParams.update({"figure.dpi": 200, "font.size": 10})


def save(fig, name: str) -> None:
    fig.tight_layout()
    fig.savefig(ROOT / name, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    df = pd.read_csv(DATA)
    tr, va = df.iloc[:72], df.iloc[72:96]

    m_full = DecisionTreeClassifier(random_state=42).fit(tr[FEATS], tr[TARGET])
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(["nodes", "depth"], [m_full.tree_.node_count, m_full.get_depth()], color=["#2563eb", "#7c3aed"])
    ax.set_title(f"Unlimited tree: {m_full.tree_.node_count} nodes, depth {m_full.get_depth()}")
    ax.set_ylabel("Count")
    for i, v in enumerate([m_full.tree_.node_count, m_full.get_depth()]):
        ax.text(i, v + 0.5, str(v), ha="center")
    save(fig, "01_tree_size_nodes_depth.png")

    depths = [1, 2, 3, 4, 6]
    tr_acc, va_acc = [], []
    for d in depths:
        m = DecisionTreeClassifier(max_depth=d, random_state=42).fit(tr[FEATS], tr[TARGET])
        tr_acc.append(accuracy_score(tr[TARGET], m.predict(tr[FEATS])))
        va_acc.append(accuracy_score(va[TARGET], m.predict(va[FEATS])))
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(depths, tr_acc, marker="o", color="#2563eb", label="train")
    ax.plot(depths, va_acc, marker="s", color="#16a34a", label="validation")
    ax.set_xlabel("max_depth")
    ax.set_ylabel("accuracy")
    ax.set_ylim(0.5, 1.05)
    ax.set_title("Validation peaks near depth 3 on 72 train lanes")
    ax.legend()
    save(fig, "02_depth_vs_accuracy.png")

    m3 = DecisionTreeClassifier(max_depth=3, random_state=42).fit(tr[FEATS], tr[TARGET])
    fig, ax = plt.subplots(figsize=(6, 4))
    labels = ["train", "validation"]
    vals = [
        accuracy_score(tr[TARGET], m3.predict(tr[FEATS])),
        accuracy_score(va[TARGET], m3.predict(va[FEATS])),
    ]
    ax.bar(labels, vals, color=["#2563eb", "#16a34a"])
    ax.set_ylim(0, 1.05)
    ax.set_title("Depth 3: train 0.903 vs validation 0.833")
    for b, v in zip(labels, vals):
        ax.text(b, v + 0.02, f"{v:.3f}", ha="center")
    save(fig, "03_depth3_train_val_acc.png")

    feat_names = ["distance_km", "weight_kg", "is_cod"]
    root_i = m3.tree_.feature[0]
    root_t = m3.tree_.threshold[0]
    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.axis("off")
    ax.text(
        0.5,
        0.55,
        f"Root rule: if {feat_names[root_i]} <= {root_t:.2f} go left",
        ha="center",
        fontsize=12,
        bbox=dict(boxstyle="round", facecolor="#e0f2fe"),
    )
    ax.text(0.5, 0.25, "Shallow trees read like hub checklists", ha="center", fontsize=11)
    save(fig, "04_root_business_rule.png")

    late_rate = df.groupby("is_cod")["late_flag"].mean()
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(["prepaid", "COD"], [late_rate.get(0, 0), late_rate.get(1, 0)], color="#d97706")
    ax.set_ylim(0, 0.5)
    ax.set_ylabel("late_flag rate")
    ax.set_title("COD lanes run hotter on late_flag in manifest")
    save(fig, "05_late_rate_by_cod.png")

    importances = m3.feature_importances_
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.barh(feat_names, importances, color="#7c3aed")
    ax.set_xlim(0, 1)
    ax.set_title("Feature importances at depth 3")
    save(fig, "06_feature_importance_depth3.png")


if __name__ == "__main__":
    main()