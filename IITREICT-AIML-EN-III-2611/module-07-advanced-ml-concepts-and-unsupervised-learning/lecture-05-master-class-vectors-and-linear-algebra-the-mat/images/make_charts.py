"""Offline charts from meesho_reseller_engagement.csv — same numbers as lecture-script.md."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "meesho_reseller_engagement.csv")
OUT = Path(__file__).resolve().parent


def vec(row):
    return np.array([row.monthly_orders, row.avg_basket_inr], dtype=float)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=200)
    plt.close(fig)


# 01 scatter with highlighted resellers
fig, ax = plt.subplots(figsize=(9, 5))
ax.scatter(df["monthly_orders"], df["avg_basket_inr"], alpha=0.35, s=28, label="All 120")
for rid, color in [
    ("R003", "#16a34a"),
    ("R004", "#16a34a"),
    ("R005", "#dc2626"),
    ("R006", "#7c3aed"),
]:
    r = df.loc[df["reseller_id"] == rid].iloc[0]
    ax.scatter(r.monthly_orders, r.avg_basket_inr, s=120, color=color, edgecolors="black")
    ax.annotate(rid, (r.monthly_orders, r.avg_basket_inr), xytext=(4, 4), textcoords="offset points", fontsize=9)
ax.set_xlabel("monthly_orders")
ax.set_ylabel("avg_basket_inr")
ax.set_title("Reseller rows as 2-D vectors (orders, basket)")
ax.legend(loc="upper right", fontsize=8)
save(fig, "01_orders_basket_scatter.png")

# 02 vector lengths
labels = ["R001", "R002", "R005", "R006"]
norms = [np.linalg.norm(vec(df.loc[df.reseller_id == rid].iloc[0])) for rid in labels]
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(labels, norms, color=["#2563eb", "#2563eb", "#dc2626", "#7c3aed"])
ax.set_ylabel("Vector length (Euclidean norm)")
ax.set_title("Length of (monthly_orders, avg_basket_inr) vectors")
save(fig, "02_vector_lengths.png")

# 03 pairwise distances
pairs = [("R003", "R004"), ("R005", "R006"), ("R005", "R002"), ("R006", "R001")]
dist_labels, dists = [], []
for a, b in pairs:
    va = vec(df.loc[df.reseller_id == a].iloc[0])
    vb = vec(df.loc[df.reseller_id == b].iloc[0])
    dist_labels.append(f"{a}-{b}")
    dists.append(float(np.linalg.norm(va - vb)))
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(dist_labels, dists, color="#d97706")
ax.set_ylabel("Euclidean distance")
ax.set_title("Distance between reseller pairs in feature space")
plt.setp(ax.get_xticklabels(), rotation=15, ha="right")
save(fig, "03_pairwise_distances.png")

# 04 cosine similarities
cos_pairs = [("R003", "R004"), ("R006", "R001"), ("R005", "R006"), ("R001", "R001x2")]
cos_vals = []
for item in cos_pairs:
    if item[1] == "R001x2":
        va = vec(df.loc[df.reseller_id == "R001"].iloc[0])
        vb = 2 * va
        lab = "R001 vs 2×R001"
    else:
        a, b = item
        va = vec(df.loc[df.reseller_id == a].iloc[0])
        vb = vec(df.loc[df.reseller_id == b].iloc[0])
        lab = f"{a}-{b}"
    na, nb = np.linalg.norm(va), np.linalg.norm(vb)
    cos_vals.append(float(np.dot(va, vb) / (na * nb)))
    dist_labels.append(lab)
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(["R003-R004", "R006-R001", "R005-R006", "R001 vs 2×R001"], cos_vals, color="#7c3aed")
ax.set_ylim(0, 1.05)
ax.set_ylabel("Cosine similarity")
ax.set_title("Direction match between vectors")
plt.setp(ax.get_xticklabels(), rotation=12, ha="right")
save(fig, "04_cosine_similarity.png")

# 05 component-wise add demo R001+R002
v1 = vec(df.loc[df.reseller_id == "R001"].iloc[0])
v2 = vec(df.loc[df.reseller_id == "R002"].iloc[0])
s = v1 + v2
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.bar(["orders", "basket"], [v1[0], v1[1]], label="R001", width=0.35, align="center")
ax.bar(["orders", "basket"], [v2[0], v2[1]], label="R002", width=0.35, align="edge", alpha=0.7)
ax.bar(["orders", "basket"], [s[0], s[1]], label="R001+R002", width=0.25, color="#16a34a", alpha=0.5)
ax.set_title("Component-wise sum of two vectors")
ax.legend(fontsize=8)
save(fig, "05_vector_sum_components.png")

print("wrote charts to", OUT)