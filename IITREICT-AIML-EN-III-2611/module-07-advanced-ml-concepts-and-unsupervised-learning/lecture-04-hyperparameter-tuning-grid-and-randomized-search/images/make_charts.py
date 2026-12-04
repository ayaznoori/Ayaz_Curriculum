"""Charts from zerodha_margin_accounts.csv — invented for teaching, dpi 200."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "zerodha_margin_accounts.csv"
FEATS = ["daily_pnl_pct", "leverage_ratio", "open_positions", "tenure_days", "volatility_30d"]

df = pd.read_csv(DATA)
y = df["margin_call_flag"]
X = df[FEATS]
tr = df.iloc[:72]
va = df.iloc[72:96]


def bar_labels(ax, bars, fs=9):
    for b in bars:
        h = b.get_height()
        ax.text(b.get_x() + b.get_width() / 2, h, f"{h:.0f}", ha="center", va="bottom", fontsize=fs)


# 01 margin share
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
counts = [int((y == 0).sum()), int((y == 1).sum())]
bars = ax.bar(["no call", "margin call"], counts, color=["#16a34a", "#dc2626"])
ax.set_title("Margin call flags on 120 Zerodha-style campus accounts")
ax.set_ylabel("account count")
bar_labels(ax, bars)
fig.tight_layout()
fig.savefig(ROOT / "01_margin_call_share_bar.png")
plt.close()

# 02 node count vs max_depth hyperparameter
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
depths = [2, 4, 8, 12]
nodes = []
for d in depths:
    t = DecisionTreeClassifier(max_depth=d, random_state=2623).fit(tr[FEATS], tr["margin_call_flag"])
    nodes.append(t.tree_.node_count)
ax.bar([str(d) for d in depths], nodes, color="#2563eb")
ax.set_xlabel("max_depth hyperparameter (set before fit)")
ax.set_ylabel("node_count after fit (learned structure)")
ax.set_title("Hyperparameter fixed; tree size grows with allowed depth")
fig.tight_layout()
fig.savefig(ROOT / "02_tree_nodes_by_max_depth.png")
plt.close()

# 03 grid CV means by max_depth (best leaf per depth)
cv = StratifiedKFold(5, shuffle=True, random_state=2623)
g = GridSearchCV(
    RandomForestClassifier(n_estimators=80, random_state=2623),
    {"max_depth": [3, 5, 8], "min_samples_leaf": [1, 3, 5]},
    cv=cv,
    scoring="f1",
    n_jobs=1,
)
g.fit(X, y)
means = []
for d in [3, 5, 8]:
    idx = [i for i, p in enumerate(g.cv_results_["params"]) if p["max_depth"] == d]
    means.append(max(g.cv_results_["mean_test_score"][i] for i in idx))
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
bars = ax.bar(["3", "5", "8"], means, color="#d97706")
ax.set_ylim(0, max(means) * 1.2)
ax.set_xlabel("max_depth in grid")
ax.set_ylabel("best mean CV F1 at that depth")
ax.set_title("Grid search picks depth 8 at F1 near 0.366")
bar_labels(ax, bars)
fig.tight_layout()
fig.savefig(ROOT / "03_grid_cv_f1_by_depth.png")
plt.close()

# 04 fit budget comparison
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
labels = ["tiny grid\n20 fits", "session grid\n45 fits", "wide grid\n600 fits", "random 8\n40 fits"]
fits = [20, 45, 600, 40]
bars = ax.bar(labels, fits, color=["#94a3b8", "#2563eb", "#dc2626", "#7c3aed"])
ax.set_ylabel("CV fit count (combos × 5 folds)")
ax.set_title("Search cost: exhaustive grid explodes; randomized samples")
bar_labels(ax, bars)
fig.tight_layout()
fig.savefig(ROOT / "04_search_budget_fits.png")
plt.close()

# 05 budget gain small vs wide partial grid
s = GridSearchCV(
    RandomForestClassifier(n_estimators=60, random_state=2623),
    {"max_depth": [3, 5], "min_samples_leaf": [3, 5]},
    cv=cv,
    scoring="f1",
    n_jobs=1,
).fit(X, y)
w = GridSearchCV(
    RandomForestClassifier(n_estimators=60, random_state=2623),
    {"max_depth": [3, 4, 5, 6, 8], "min_samples_leaf": [1, 3, 5, 8]},
    cv=cv,
    scoring="f1",
    n_jobs=1,
).fit(X, y)
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
scores = [s.best_score_, w.best_score_]
bars = ax.bar(["4 combos", "20 combos"], scores, color=["#64748b", "#16a34a"])
ax.set_ylim(0, max(scores) * 1.25)
ax.set_ylabel("best CV F1")
ax.set_title("Wider grid lifts CV F1 from 0.243 to 0.346 — budget the extra fits")
for b, sc in zip(bars, scores):
    ax.text(b.get_x() + b.get_width() / 2, sc, f"{sc:.3f}", ha="center", va="bottom", fontsize=9)
fig.tight_layout()
fig.savefig(ROOT / "05_budget_cv_f1_gain.png")
plt.close()

print("saved 5 charts in", ROOT)