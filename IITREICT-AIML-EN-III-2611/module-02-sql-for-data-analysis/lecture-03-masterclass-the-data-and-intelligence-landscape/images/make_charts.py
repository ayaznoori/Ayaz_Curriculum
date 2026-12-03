"""Concept charts for masterclass (dpi 200, invented shares)."""
from pathlib import Path

import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
plt.rcParams.update({"font.size": 10})

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
stages = ["Create", "Store", "Process", "Share"]
ax.plot(stages, [1, 2, 3, 4], marker="o", color="#2563eb", linewidth=2)
ax.set_title("Information lifecycle stages on a campus insight desk")
ax.set_ylabel("Stage step")
ax.set_ylim(0, 5)
plt.tight_layout()
fig.savefig(BASE / "01_lifecycle_stages.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
labels = ["structured tables", "semi-structured messages", "unstructured notes"]
vals = [55, 25, 20]
ax.bar(labels, vals, color=["#16a34a", "#d97706", "#7c3aed"])
ax.set_title("Invented mix of data shapes at a fest help desk (percent)")
ax.set_ylabel("Share (%)")
for i, v in enumerate(vals):
    ax.text(i, v + 1, str(v) + "%", ha="center")
plt.tight_layout()
fig.savefig(BASE / "02_data_shape_mix.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
roles = ["collect", "model", "decide", "report"]
ax.barh(roles, [30, 20, 25, 25], color="#0d9488")
ax.set_title("Where an analyst spends effort in the analytics loop (invented)")
ax.set_xlabel("Relative focus (%)")
plt.tight_layout()
fig.savefig(BASE / "03_analyst_focus.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
years = ["Rules era", "Big data", "Learning from data"]
ax.bar(years, [1, 2, 3], color=["#94a3b8", "#2563eb", "#dc2626"])
ax.set_title("High-level rise of learning-from-data (concept steps)")
plt.tight_layout()
fig.savefig(BASE / "04_ml_timeline_steps.png")
plt.close(fig)

print("wrote 4 PNGs")