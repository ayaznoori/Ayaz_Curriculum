"""Run cumulative lecture blocks; paste stdout into lecture-script.md."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_score, recall_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent
df = pd.read_csv(ROOT / "netflix_subscription_members.csv")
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

print("=== block 1 load ===")
print("rows", len(df), "churn_rate", round(df[TARGET].mean(), 3))

train, test = train_test_split(
    df, test_size=0.2, random_state=SEED, stratify=df[TARGET]
)
train, val = train_test_split(
    train, test_size=0.25, random_state=SEED, stratify=train[TARGET]
)
print("=== block 2 split ===")
print("train", len(train), "val", len(val), "test", len(test))

pre = ColumnTransformer(
    [
        ("num", StandardScaler(), NUM),
        ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), CAT),
    ]
)

print("=== block 3 base pipeline ===")
base = Pipeline(
    [
        ("pre", pre),
        ("clf", LogisticRegression(max_iter=500, random_state=SEED)),
    ]
)
base.fit(train, train[TARGET])
pv = base.predict(val)
print(
    "logit_val",
    "recall",
    round(recall_score(val[TARGET], pv), 3),
    "prec",
    round(precision_score(val[TARGET], pv), 3),
)

cv = StratifiedKFold(5, shuffle=True, random_state=SEED)
grids = {
    "forest": (
        RandomForestClassifier(n_estimators=80, random_state=SEED),
        {"max_depth": [3, 5, 8], "min_samples_leaf": [1, 3]},
    ),
    "gbm": (
        GradientBoostingClassifier(random_state=SEED),
        {"n_estimators": [60, 100], "max_depth": [2, 3]},
    ),
}
print("=== block 4 tune candidates ===")
tuned = {}
for tag, (est, grid) in grids.items():
    g = GridSearchCV(est, grid, cv=cv, scoring="f1", n_jobs=1)
    pipe = Pipeline([("pre", pre), ("clf", g)])
    pipe.fit(train, train[TARGET])
    best = pipe.named_steps["clf"].best_estimator_
    tuned[tag] = Pipeline([("pre", pre), ("clf", best)])
    tuned[tag].fit(train, train[TARGET])
    p_va = tuned[tag].predict(val)
    print(
        tag,
        pipe.named_steps["clf"].best_params_,
        "cv_f1",
        round(pipe.named_steps["clf"].best_score_, 3),
        "val_recall",
        round(recall_score(val[TARGET], p_va), 3),
        "val_prec",
        round(precision_score(val[TARGET], p_va), 3),
    )

winner = max(
    tuned,
    key=lambda k: (
        recall_score(val[TARGET], tuned[k].predict(val)),
        f1_score(val[TARGET], tuned[k].predict(val)),
    ),
)
print("=== block 5 winner ===")
print("winner", winner)

probs = tuned[winner].predict_proba(val)[:, 1]
threshs = [0.25, 0.35, 0.45, 0.55]
print("=== block 6 threshold tradeoff ===")
for t in threshs:
    pred = (probs >= t).astype(int)
    print(
        "t",
        t,
        "recall",
        round(recall_score(val[TARGET], pred), 3),
        "prec",
        round(precision_score(val[TARGET], pred), 3),
    )

PICK = 0.35
pred_pick = (probs >= PICK).astype(int)
print("=== block 7 pick threshold ===")
print("pick_t", PICK, "val_recall", round(recall_score(val[TARGET], pred_pick), 3))

fit_all = pd.concat([train, val])
tuned[winner].fit(fit_all, fit_all[TARGET])
score_df = test[["member_id", TARGET]].copy()
X_test = test.drop(columns=["member_id", TARGET])
score_df["churn_prob"] = tuned[winner].predict_proba(X_test)[:, 1]
score_df = score_df.sort_values("churn_prob", ascending=False).reset_index(drop=True)
print("=== block 8 top at-risk ===")
for i in range(5):
    r = score_df.iloc[i]
    print(r["member_id"], round(r["churn_prob"], 3), int(r[TARGET]))

print("=== block 9 test metrics at pick_t ===")
te_probs = tuned[winner].predict_proba(X_test)[:, 1]
te_pred = (te_probs >= PICK).astype(int)
print(
    "test_recall",
    round(recall_score(test[TARGET], te_pred), 3),
    "test_prec",
    round(precision_score(test[TARGET], te_pred), 3),
)