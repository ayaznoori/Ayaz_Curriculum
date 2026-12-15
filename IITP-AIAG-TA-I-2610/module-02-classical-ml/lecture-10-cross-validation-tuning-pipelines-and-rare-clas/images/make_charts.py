#!/usr/bin/env python3
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import StratifiedKFold
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import cross_val_score
ROOT = Path(__file__).resolve().parent
df = pd.read_csv(ROOT.parent / "data" / "seller_a_parcel_ml.csv")
feats = ["distance_km", "pack_minutes", "weight_g", "customer_months"]
plt.rcParams.update({"figure.dpi": 200, "font.size": 10})
def save(fig, name):
    fig.tight_layout(); fig.savefig(ROOT / name, bbox_inches="tight"); plt.close(fig)
fig, ax = plt.subplots(figsize=(6, 4))
late = int(df["late_flag"].sum()); on = len(df) - late
ax.bar(["on time", "late"], [on, late], color=["#16a34a", "#dc2626"])
ax.set_ylabel("Parcels"); ax.set_title("16 late parcels among 120 SHOP-A rows")
for i, v in enumerate([on, late]): ax.text(i, v + 1, str(v), ha="center")
save(fig, "01_late_share_bar.png")
z = df.groupby("zone")["late_flag"].mean()
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(z.index, z.values, color="#2563eb")
ax.set_ylabel("Late rate"); ax.set_title("Late rate by zone on 120 parcels")
save(fig, "02_late_rate_by_zone.png")
cv = StratifiedKFold(5, shuffle=True, random_state=2610)
sc = cross_val_score(LogisticRegression(max_iter=500), df[feats], df["late_flag"], cv=cv, scoring="f1")
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar([f"fold {i+1}" for i in range(5)], sc, color="#d97706")
ax.set_ylim(0, max(0.45, float(sc.max()) + 0.05)); ax.set_ylabel("F1")
ax.set_title("Five fold F1 scores on rare late class")
save(fig, "03_cv_f1_by_fold.png")
fig, ax = plt.subplots(figsize=(6, 4))
ax.scatter(df["distance_km"], df["pack_minutes"], c=df["late_flag"], cmap="coolwarm", alpha=0.7, s=30)
ax.set_xlabel("distance_km"); ax.set_ylabel("pack_minutes"); ax.set_title("Late flags spread across distance and pack time")
save(fig, "04_distance_vs_pack.png")
