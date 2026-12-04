"""Offline charts from zomato_partner_sla.csv — not learner-facing."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "zomato_partner_sla.csv"
OUT = Path(__file__).resolve().parent

df = pd.read_csv(DATA)
TARGET = "sla_miss_flag"
NUM = ["distance_km", "basket_rupees", "item_count", "rain_flag"]
CAT = ["zone"]
train, test = train_test_split(
    df, test_size=0.2, random_state=2615, stratify=df[TARGET]
)
train, val = train_test_split(
    train, test_size=0.25, random_state=2615, stratify=train[TARGET]
)
pre = ColumnTransformer(
    [
        ("num", StandardScaler(), NUM),
        ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), CAT),
    ]
)

plt.rcParams.update({"font.size": 11})


def bar_chart(labels, values, title, ylabel, fname, colors=None):
    fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
    cols = colors or ["#2563eb"] * len(labels)
    ax.bar(labels, values, color=cols, edgecolor="#1e293b", linewidth=0.6)
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    for i, v in enumerate(values):
        ax.text(i, v + 0.02, f"{v:.3f}", ha="center", fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT / fname)
    plt.close(fig)


bar_chart(
    ["sla_miss_flag rate"],
    [df[TARGET].mean()],
    "Zomato-style partner orders: SLA miss rate on 120 rows",
    "Rate",
    "01_miss_rate_bar.png",
)

bar_chart(
    ["train", "validation", "test"],
    [len(train), len(val), len(test)],
    "Stratified split sizes (seed 2615)",
    "Rows",
    "02_split_sizes_bar.png",
    ["#2563eb", "#16a34a", "#d97706"],
)

models = {
    "logit": LogisticRegression(max_iter=500, random_state=2611),
    "tree depth 3": DecisionTreeClassifier(max_depth=3, random_state=2611),
    "tree unlimited": DecisionTreeClassifier(max_depth=None, random_state=2611),
}
val_recalls = []
for est in models.values():
    pipe = Pipeline([("pre", pre), ("clf", est)])
    pipe.fit(train, train[TARGET])
    val_recalls.append(recall_score(val[TARGET], pipe.predict(val)))

bar_chart(
    list(models.keys()),
    val_recalls,
    "Validation recall by candidate model",
    "Recall",
    "03_val_recall_by_model.png",
    ["#7c3aed", "#2563eb", "#dc2626"],
)

train_accs = []
val_accs = []
for est in models.values():
    pipe = Pipeline([("pre", pre), ("clf", est)])
    pipe.fit(train, train[TARGET])
    train_accs.append((pipe.predict(train) == train[TARGET]).mean())
    val_accs.append((pipe.predict(val) == val[TARGET]).mean())

x = range(len(models))
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
w = 0.35
ax.bar([i - w / 2 for i in x], train_accs, width=w, label="train accuracy", color="#2563eb")
ax.bar([i + w / 2 for i in x], val_accs, width=w, label="validation accuracy", color="#16a34a")
ax.set_xticks(list(x))
ax.set_xticklabels(list(models.keys()), rotation=15, ha="right")
ax.set_title("Train versus validation accuracy — spot the gap")
ax.set_ylabel("Accuracy")
ax.legend()
fig.tight_layout()
fig.savefig(OUT / "04_train_val_accuracy.png")
plt.close(fig)

depths = [2, 3, 4, 5, None]
depth_labels = ["2", "3", "4", "5", "none"]
depth_val = []
for d in depths:
    pipe = Pipeline(
        [
            ("pre", pre),
            ("clf", DecisionTreeClassifier(max_depth=d, random_state=2611)),
        ]
    )
    pipe.fit(train, train[TARGET])
    depth_val.append(recall_score(val[TARGET], pipe.predict(val)))

bar_chart(
    depth_labels,
    depth_val,
    "Tree depth sweep on validation recall only",
    "Validation recall",
    "05_depth_sweep_val_recall.png",
    ["#d97706"] * len(depth_labels),
)

pipe_final = Pipeline(
    [
        ("pre", pre),
        ("clf", DecisionTreeClassifier(max_depth=4, random_state=2611)),
    ]
)
pipe_final.fit(train, train[TARGET])
pred_te = pipe_final.predict(test)
bar_chart(
    ["test recall", "test F1"],
    [
        recall_score(test[TARGET], pred_te),
        f1_score(test[TARGET], pred_te),
    ],
    "Locked test readout for depth-4 tree winner",
    "Score",
    "06_test_readout_bar.png",
    ["#16a34a", "#2563eb"],
)

print("Wrote PNGs to", OUT)