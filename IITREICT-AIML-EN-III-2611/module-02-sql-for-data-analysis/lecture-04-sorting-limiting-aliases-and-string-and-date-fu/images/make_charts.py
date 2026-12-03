"""Sort/string/date charts from campus_snack_orders.csv (dpi 200)."""
import csv
from pathlib import Path

import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
rows = list(csv.DictReader((BASE.parent / "data" / "campus_snack_orders.csv").open(encoding="utf-8")))
qty_sorted = sorted((int(r["qty"]), int(r["order_id"])) for r in rows)
top8 = qty_sorted[-8:][::-1]
lengths = [len(r["snack_name"]) for r in rows]
recent = sum(1 for r in rows if r["order_date"] >= "2025-11-10")
window = sum(1 for r in rows if "2025-11-17" <= r["order_date"] <= "2025-11-23")

plt.rcParams.update({"font.size": 10})

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.barh([f"order {oid}" for q, oid in top8], [q for q, _ in top8], color="#2563eb")
ax.set_title("Top eight quantities (ORDER BY qty DESC, LIMIT 8)")
plt.tight_layout()
fig.savefig(BASE / "01_top_qty_limit8.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.hist(lengths, bins=range(6, 20), color="#16a34a", edgecolor="white")
ax.set_title("Snack name length in characters (LENGTH)")
ax.set_xlabel("characters")
plt.tight_layout()
fig.savefig(BASE / "02_name_length_hist.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar(["since 2025-11-10", "17–23 Nov window"], [recent, window], color=["#d97706", "#7c3aed"])
for i, v in enumerate([recent, window]):
    ax.text(i, v + 1, str(v), ha="center")
ax.set_title("Time-window row counts for date filters")
plt.tight_layout()
fig.savefig(BASE / "03_date_window_counts.png")
plt.close(fig)

by_date = {}
for r in rows:
    by_date[r["order_date"]] = by_date.get(r["order_date"], 0) + 1
dates = sorted(by_date)
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.plot(dates, [by_date[d] for d in dates], marker="o", color="#dc2626")
ax.set_title("Order rows per order_date in the log")
ax.set_xticklabels(dates, rotation=45, ha="right")
plt.tight_layout()
fig.savefig(BASE / "04_orders_by_date.png")
plt.close(fig)

print("wrote 4 PNGs")