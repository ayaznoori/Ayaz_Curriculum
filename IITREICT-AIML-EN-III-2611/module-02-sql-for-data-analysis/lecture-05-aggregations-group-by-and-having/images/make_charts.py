"""Aggregation charts from campus_snack_orders.csv (dpi 200)."""
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
rows = list(csv.DictReader((BASE.parent / "data" / "campus_snack_orders.csv").open(encoding="utf-8")))
rev_snack = defaultdict(int)
pieces_snack = defaultdict(int)
rev_block = defaultdict(int)
for r in rows:
    line = int(r["qty"]) * int(r["unit_price_rupees"])
    rev_snack[r["snack_name"]] += line
    pieces_snack[r["snack_name"]] += int(r["qty"])
    rev_block[r["block_code"]] += line

top_rev = sorted(rev_snack.items(), key=lambda x: (-x[1], x[0]))[:6]
plt.rcParams.update({"font.size": 10})

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.barh([n for n, _ in top_rev][::-1], [v for _, v in top_rev][::-1], color="#2563eb")
ax.set_title("Revenue by snack (SUM qty×price, top 6)")
ax.set_xlabel("rupees")
plt.tight_layout()
fig.savefig(BASE / "01_snack_revenue_bars.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
blocks = sorted(rev_block)
ax.bar(blocks, [rev_block[b] for b in blocks], color=["#16a34a", "#d97706", "#7c3aed"])
ax.set_title("Revenue by block code (GROUP BY block_code)")
for i, b in enumerate(blocks):
    ax.text(i, rev_block[b] + 40, str(rev_block[b]), ha="center")
plt.tight_layout()
fig.savefig(BASE / "02_block_revenue.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
top_p = sorted(pieces_snack.items(), key=lambda x: (-x[1], x[0]))[:6]
ax.bar([n for n, _ in top_p], [v for _, v in top_p], color="#0d9488")
ax.set_title("Total pieces ordered by snack (SUM qty)")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
fig.savefig(BASE / "03_pieces_by_snack.png")
plt.close(fig)

having = [(n, v) for n, v in rev_snack.items() if v >= 400]
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.barh([n for n, _ in sorted(having, key=lambda x: -x[1])], [v for _, v in sorted(having, key=lambda x: -x[1])], color="#dc2626")
ax.set_title("Snacks with revenue ≥ 400 (HAVING threshold)")
plt.tight_layout()
fig.savefig(BASE / "04_having_revenue.png")
plt.close(fig)

print("wrote 4 PNGs")