"""Window-function lecture charts from campus_snack_orders.csv (dpi 200)."""
import csv
import sqlite3
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "data"
rows = list(csv.DictReader((DATA / "campus_snack_orders.csv").open(encoding="utf-8")))

rev_block = defaultdict(int)
daily = defaultdict(int)
for r in rows:
    line = int(r["qty"]) * int(r["unit_price_rupees"])
    rev_block[r["block_code"]] += line
    daily[r["order_date"]] += line

plt.rcParams.update({"font.size": 10})

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar(["GROUP BY\nblock", "Window\nkeeps lines"], [3, 120], color=["#dc2626", "#2563eb"])
ax.set_title("Row count: grouped block totals vs full order log")
ax.set_ylabel("rows")
for i, v in enumerate([3, 120]):
    ax.text(i, v + 2, str(v), ha="center")
plt.tight_layout()
fig.savefig(BASE / "01_group_vs_detail_rows.png")
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
blocks = sorted(rev_block)
ax.bar(blocks, [rev_block[b] for b in blocks], color=["#16a34a", "#d97706", "#7c3aed"])
ax.set_title("Block revenue (SUM qty×price) — window PARTITION BY block_code")
for i, b in enumerate(blocks):
    ax.text(i, rev_block[b] + 40, str(rev_block[b]), ha="center")
plt.tight_layout()
fig.savefig(BASE / "02_block_revenue_bars.png")
plt.close(fig)

dates = sorted(daily)
run = []
s = 0
for d in dates:
    s += daily[d]
    run.append(s)
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.plot(dates, run, marker="o", color="#2563eb")
ax.set_title("Running campus revenue by order_date (SUM OVER ordered dates)")
ax.set_ylabel("rupees")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()
fig.savefig(BASE / "03_running_total_line.png")
plt.close(fig)

mov3 = []
for i in range(len(dates)):
    window_dates = dates[max(0, i - 2) : i + 1]
    window_vals = [daily[d] for d in window_dates]
    mov3.append(sum(window_vals) / len(window_vals))
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.plot(dates, [daily[d] for d in dates], label="day_rev", alpha=0.5, color="#94a3b8")
ax.plot(dates, mov3, marker="o", label="3-day moving avg", color="#d97706")
ax.set_title("Daily revenue and 3-day moving average")
ax.legend(loc="upper left")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()
fig.savefig(BASE / "04_mov3_line.png")
plt.close(fig)

conn = sqlite3.connect(":memory:")
conn.executescript((DATA / "campus_snack_joins.sql").read_text(encoding="utf-8"))
top = conn.execute(
    """
    WITH snack_rev AS (
      SELECT m.food_group, o.snack_name, SUM(o.qty * o.unit_price_rupees) AS rev
      FROM campus_snack_orders o
      INNER JOIN campus_snack_menu m ON o.snack_name = m.snack_name
      GROUP BY m.food_group, o.snack_name)
    SELECT food_group, snack_name, rev FROM (
      SELECT *, ROW_NUMBER() OVER (PARTITION BY food_group ORDER BY rev DESC, snack_name) AS rn
      FROM snack_rev) WHERE rn = 1 ORDER BY food_group
    """
).fetchall()
labels = [f"{fg}\n{sn}" for fg, sn, _ in top]
vals = [v for _, _, v in top]
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.barh(labels[::-1], vals[::-1], color="#7c3aed")
ax.set_title("Top snack revenue within each food_group (ROW_NUMBER = 1)")
ax.set_xlabel("rupees")
plt.tight_layout()
fig.savefig(BASE / "05_top_snack_per_group.png")
plt.close(fig)

lines = []
for r in rows:
    if r["block_code"] == "BLOCK-A":
        lines.append((int(r["order_id"]), int(r["qty"]) * int(r["unit_price_rupees"])))
lines.sort(key=lambda x: (-x[1], x[0]))
top6 = lines[:6]
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.barh([f"id {i}" for i, _ in top6][::-1], [v for _, v in top6][::-1], color="#0d9488")
ax.set_title("BLOCK-A line totals: ROW_NUMBER vs RANK (top 6 lines)")
ax.set_xlabel("rupees")
plt.tight_layout()
fig.savefig(BASE / "06_block_a_top_lines.png")
plt.close(fig)

print("wrote 6 PNGs")