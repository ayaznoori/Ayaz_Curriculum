"""Charts from jio_fiber_accounts.csv numbers — dpi 200."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "jio_fiber_accounts.csv")
f = ["monthly_gb", "support_calls_90d", "bill_delay_days", "plan_tenure_months", "peak_evening_share"]
tr, va = df.iloc[:72], df.iloc[72:96]
Xtr, ytr = tr[f], tr["churn_risk_flag"]
Xva, yva = va[f], va["churn_risk_flag"]
cv = StratifiedKFold(5, shuffle=True, random_state=2611)
IMG = Path(__file__).resolve().parent

plt.rcParams.update({"font.size": 10})

# 01 churn share
fig, ax = plt.subplots(figsize=(5, 4))
counts = df["churn_risk_flag"].value_counts().sort_index()
ax.bar(["stay (0)", "churn risk (1)"], [counts.get(0, 0), counts.get(1, 0)], color=["#16a34a", "#dc2626"])
ax.set_ylabel("account count")
ax.set_title("Churn risk labels on 120 Jio-style fiber accounts")
fig.tight_layout()
fig.savefig(IMG / "01_churn_share_bar.png", dpi=200)
plt.close()

# 02 train vs val by depth
depths = [1, 2, 3, 5, 8, 12]
tr_ac, va_ac = [], []
for d in depths:
    m = DecisionTreeClassifier(max_depth=d, random_state=2611).fit(Xtr, ytr)
    tr_ac.append(accuracy_score(ytr, m.predict(Xtr)))
    va_ac.append(accuracy_score(yva, m.predict(Xva)))
fig, ax = plt.subplots(figsize=(7, 4))
x = range(len(depths))
w = 0.35
ax.bar([i - w / 2 for i in x], tr_ac, width=w, label="train", color="#2563eb")
ax.bar([i + w / 2 for i in x], va_ac, width=w, label="validation", color="#d97706")
ax.set_xticks(list(x))
ax.set_xticklabels([str(d) for d in depths])
ax.set_xlabel("tree max_depth")
ax.set_ylabel("accuracy")
ax.set_ylim(0, 1.05)
ax.legend()
ax.set_title("Train versus validation accuracy as depth grows")
fig.tight_layout()
fig.savefig(IMG / "02_train_val_by_depth.png", dpi=200)
plt.close()

# 03 five-fold scores depth 3
scores = cross_val_score(
    DecisionTreeClassifier(max_depth=3, random_state=2611), df[f], df["churn_risk_flag"], cv=cv, scoring="accuracy"
)
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar([f"fold {i+1}" for i in range(5)], scores, color="#7c3aed")
ax.axhline(scores.mean(), color="#dc2626", linestyle="--", label=f"mean {scores.mean():.3f}")
ax.set_ylabel("accuracy")
ax.set_ylim(0, 1.05)
ax.legend()
ax.set_title("Five-fold cross-validation scores at max_depth 3")
fig.tight_layout()
fig.savefig(IMG / "03_cv_five_folds_depth3.png", dpi=200)
plt.close()

# 04 train minus val gap
gap = [t - v for t, v in zip(tr_ac, va_ac)]
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar([str(d) for d in depths], gap, color="#0891b2")
ax.set_xlabel("tree max_depth")
ax.set_ylabel("train accuracy minus validation accuracy")
ax.set_title("Memorising gap widens on deep trees")
fig.tight_layout()
fig.savefig(IMG / "04_train_minus_val_gap.png", dpi=200)
plt.close()

# 05 cv mean by depth
cv_means = []
for d in depths:
    cv_means.append(
        cross_val_score(
            DecisionTreeClassifier(max_depth=d, random_state=2611), df[f], df["churn_risk_flag"], cv=cv, scoring="accuracy"
        ).mean()
    )
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(depths, cv_means, marker="o", color="#16a34a")
ax.set_xlabel("tree max_depth")
ax.set_ylabel("mean CV accuracy")
ax.set_ylim(0.4, 0.75)
ax.set_title("Cross-validation mean peaks at shallow depth")
fig.tight_layout()
fig.savefig(IMG / "05_cv_mean_by_depth.png", dpi=200)
plt.close()

print("saved 5 charts to", IMG)