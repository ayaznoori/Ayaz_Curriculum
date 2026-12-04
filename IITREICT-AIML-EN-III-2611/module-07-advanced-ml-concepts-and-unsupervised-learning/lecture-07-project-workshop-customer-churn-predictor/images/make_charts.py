"""Offline charts from netflix_subscription_members.csv — not learner-facing."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.metrics import precision_score, recall_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "netflix_subscription_members.csv"
OUT = Path(__file__).resolve().parent
TARGET = "churn_flag"
NUM = [
    "monthly_watch_hours",
    "days_since_login",
    "profile_count",
    "promo_months_used",
    "tenure_months",
    "weekend_share",
]
CAT = ["plan_tier"]
SEED = 2624

df = pd.read_csv(DATA)
train, test = train_test_split(df, test_size=0.2, random_state=SEED, stratify=df[TARGET])
train, val = train_test_split(train, test_size=0.25, random_state=SEED, stratify=train[TARGET])
pre = ColumnTransformer(
    [
        ("num", StandardScaler(), NUM),
        ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), CAT),
    ]
)
cv = StratifiedKFold(5, shuffle=True, random_state=SEED)

plt.rcParams.update({"font.size": 11})


def bar_chart(labels, values, title, ylabel, fname, colors=None):
    fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
    cols = colors or ["#2563eb"] * len(labels)
    ax.bar(labels, values, color=cols, edgecolor="#1e293b", linewidth=0.6)
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ymax = max(values) * 1.15 if max(values) else 1.0
    ax.set_ylim(0, ymax)
    for i, v in enumerate(values):
        ax.text(i, v + ymax * 0.02, f"{v:.3f}", ha="center", fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT / fname)
    plt.close(fig)


bar_chart(
    ["churn_flag rate"],
    [df[TARGET].mean()],
    "Netflix-style members: churn rate on 120 invented rows",
    "Rate",
    "01_churn_rate_bar.png",
)

bar_chart(
    ["train", "validation", "test"],
    [len(train), len(val), len(test)],
    "Stratified split sizes (seed 2624)",
    "Rows",
    "02_split_sizes_bar.png",
    ["#2563eb", "#16a34a", "#d97706"],
)

tuned = {}
for tag, est, grid in [
    (
        "forest",
        RandomForestClassifier(n_estimators=80, random_state=SEED),
        {"max_depth": [3, 5, 8], "min_samples_leaf": [1, 3]},
    ),
    (
        "gbm",
        GradientBoostingClassifier(random_state=SEED),
        {"n_estimators": [60, 100], "max_depth": [2, 3]},
    ),
]:
    g = GridSearchCV(est, grid, cv=cv, scoring="f1", n_jobs=1)
    pipe = Pipeline([("pre", pre), ("clf", g)])
    pipe.fit(train, train[TARGET])
    best = pipe.named_steps["clf"].best_estimator_
    m = Pipeline([("pre", pre), ("clf", best)])
    m.fit(train, train[TARGET])
    p_va = m.predict(val)
    tuned[tag] = recall_score(val[TARGET], p_va)

bar_chart(
    list(tuned.keys()),
    list(tuned.values()),
    "Tuned models: validation recall on 24 held-out members",
    "Recall",
    "03_val_recall_by_model.png",
    ["#64748b", "#2563eb"],
)

winner = max(tuned, key=tuned.get)
best_pipe = Pipeline(
    [
        ("pre", pre),
        (
            "clf",
            GradientBoostingClassifier(max_depth=2, n_estimators=60, random_state=SEED),
        ),
    ]
)
g = GridSearchCV(
    GradientBoostingClassifier(random_state=SEED),
    {"n_estimators": [60, 100], "max_depth": [2, 3]},
    cv=cv,
    scoring="f1",
    n_jobs=1,
)
pipe = Pipeline([("pre", pre), ("clf", g)])
pipe.fit(train, train[TARGET])
best = pipe.named_steps["clf"].best_estimator_
best_pipe = Pipeline([("pre", pre), ("clf", best)])
best_pipe.fit(train, train[TARGET])
probs = best_pipe.predict_proba(val.drop(columns=["member_id", TARGET]))[:, 1]
threshs = [0.25, 0.35, 0.45, 0.55]
recs, precs = [], []
for t in threshs:
    pred = (probs >= t).astype(int)
    recs.append(recall_score(val[TARGET], pred))
    precs.append(precision_score(val[TARGET], pred, zero_division=0))

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
x = range(len(threshs))
w = 0.35
ax.bar([i - w / 2 for i in x], recs, width=w, label="recall", color="#2563eb")
ax.bar([i + w / 2 for i in x], precs, width=w, label="precision", color="#16a34a")
ax.set_xticks(list(x))
ax.set_xticklabels([str(t) for t in threshs])
ax.set_title("Validation precision-recall trade-off by probability cutoff")
ax.set_xlabel("Cutoff")
ax.set_ylabel("Score")
ax.set_ylim(0, 1.05)
ax.legend()
fig.tight_layout()
fig.savefig(OUT / "04_threshold_tradeoff_bar.png", dpi=200)
plt.close(fig)

fit_all = pd.concat([train, val])
best_pipe.fit(fit_all, fit_all[TARGET])
X_test = test.drop(columns=["member_id", TARGET])
te_probs = best_pipe.predict_proba(X_test)[:, 1]
top = (
    test.assign(churn_prob=te_probs)
    .sort_values("churn_prob", ascending=False)
    .head(6)
)
bar_chart(
    top["member_id"].tolist(),
    top["churn_prob"].tolist(),
    "Top six test members by predicted churn probability",
    "Probability",
    "05_top_risk_members_bar.png",
    ["#dc2626"] * 6,
)

pick = 0.35
te_pred = (te_probs >= pick).astype(int)
bar_chart(
    ["test recall", "test precision"],
    [
        recall_score(test[TARGET], te_pred),
        precision_score(test[TARGET], te_pred, zero_division=0),
    ],
    "Holdout readout at cutoff 0.35 for tuned gradient boosting",
    "Score",
    "06_test_readout_bar.png",
    ["#2563eb", "#16a34a"],
)

print("charts written to", OUT)