"""Join lecture charts from campus_snack_joins.db (dpi 200)."""
import sqlite3
import subprocess
from pathlib import Path

import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "data"
DB = Path("/tmp/campus_snack_join_charts.db")
subprocess.run(["sqlite3", str(DB)], input=(DATA / "campus_snack_joins.sql").read_text(encoding="utf-8"), check=True, text=True)
con = sqlite3.connect(DB)
cur = con.cursor()

orders = cur.execute("SELECT COUNT(*) FROM campus_snack_orders").fetchone()[0]
matched = cur.execute(
    """SELECT COUNT(*) FROM campus_snack_orders o
    INNER JOIN campus_snack_menu m ON m.snack_name = o.snack_name"""
).fetchone()[0]
plt.rcParams.update({"font.size": 10})
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar(["order rows", "inner join rows"], [orders, matched], color=["#2563eb", "#16a34a"])
ax.set_title("Order log vs INNER JOIN to printed menu")
for i, v in enumerate([orders, matched]):
    ax.text(i, v + 1, str(v), ha="center")
plt.tight_layout()
fig.savefig(BASE / "01_inner_orders_vs_matched.png")
plt.close(fig)

rows = cur.execute(
    """SELECT b.block_code, COUNT(o.order_id)
    FROM campus_hostel_blocks b
    LEFT JOIN campus_snack_orders o ON o.block_code = b.block_code
    GROUP BY b.block_code ORDER BY b.block_code"""
).fetchall()
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar([r[0] for r in rows], [r[1] for r in rows], color="#d97706")
ax.set_title("Orders per hostel block (LEFT JOIN keeps empty block)")
for i, (b, c) in enumerate(rows):
    ax.text(i, c + 0.5, str(c), ha="center")
plt.tight_layout()
fig.savefig(BASE / "02_orders_per_block_left.png")
plt.close(fig)

groups = cur.execute(
    """SELECT m.food_group, SUM(o.qty * o.unit_price_rupees)
    FROM campus_snack_orders o
    INNER JOIN campus_snack_menu m ON m.snack_name = o.snack_name
    WHERE o.order_date >= '2025-11-10'
    GROUP BY m.food_group ORDER BY 2 DESC"""
).fetchall()
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.barh([g for g, _ in groups][::-1], [v for _, v in groups][::-1], color="#7c3aed")
ax.set_title("Revenue by food group since 2025-11-10 (join + GROUP BY)")
ax.set_xlabel("rupees")
plt.tight_layout()
fig.savefig(BASE / "03_revenue_by_food_group.png")
plt.close(fig)

fan = cur.execute(
    """SELECT COUNT(*) FROM campus_snack_orders o
    INNER JOIN campus_snack_tags t ON t.snack_name = o.snack_name"""
).fetchone()[0]
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar(["order rows", "after tag join"], [orders, fan], color=["#0d9488", "#dc2626"])
ax.set_title("Row count can grow when one snack has many tags")
for i, v in enumerate([orders, fan]):
    ax.text(i, v + 1, str(v), ha="center")
plt.tight_layout()
fig.savefig(BASE / "04_tag_join_fanout.png")
plt.close(fig)

con.close()
print("wrote 4 PNGs")