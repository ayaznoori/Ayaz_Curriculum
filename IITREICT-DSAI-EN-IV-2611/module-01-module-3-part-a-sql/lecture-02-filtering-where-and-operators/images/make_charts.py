"""Filter-themed charts from campus_snack_orders.csv (dpi 200)."""
import csv
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "data" / "campus_snack_orders.csv"
rows = list(csv.DictReader(DATA.open(encoding="utf-8")))

big_qty = sum(1 for r in rows if int(r["qty"]) >= 4)
by_block = Counter(r["block_code"] for r in rows if int(r["qty"]) >= 4)
null_note = sum(1 for r in rows if not (r.get("special_note") or "").strip())

plt.rcParams.update({"font.size": 10})

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar(["qty under 4", "qty at least 4"], [120 - big_qty, big_qty], color=["#94a3b8", "#2563eb"])
ax.set_title("Orders with quantity at least 4 versus smaller orders")
ax.set_ylabel("Row count")
for i, v in enumerate([120 - big_qty, big_qty]):
    ax.text(i, v + 1, str(v), ha="center")
plt.tight_layout()
fig.savefig(BASE / "01_qty_filter_counts.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar(by_block.keys(), by_block.values(), color=["#16a34a", "#d97706", "#7c3aed"])
ax.set_title("Big-quantity orders (qty ≥ 4) by block code")
ax.set_ylabel("Rows")
plt.tight_layout()
fig.savefig(BASE / "02_big_orders_by_block.png")
plt.close(fig)

prices = [int(r["unit_price_rupees"]) for r in rows if 20 <= int(r["unit_price_rupees"]) <= 35]
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.hist(prices, bins=8, color="#0d9488", edgecolor="white")
ax.set_title("Unit prices between 20 and 35 rupees (WHERE BETWEEN)")
ax.set_xlabel("unit_price_rupees")
plt.tight_layout()
fig.savefig(BASE / "03_between_price_hist.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar(["with note", "NULL note"], [120 - null_note, null_note], color=["#2563eb", "#dc2626"])
ax.set_title("Rows with special_note filled versus IS NULL")
for i, v in enumerate([120 - null_note, null_note]):
    ax.text(i, v + 0.5, str(v), ha="center")
plt.tight_layout()
fig.savefig(BASE / "04_null_note_counts.png")
plt.close(fig)

print("wrote 4 PNGs in", BASE)