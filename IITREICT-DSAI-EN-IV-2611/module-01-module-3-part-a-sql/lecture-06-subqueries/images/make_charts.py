"""Subquery lecture charts (dpi 200)."""
import sqlite3
import subprocess
from pathlib import Path

import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "data"
DB = Path("/tmp/campus_snack_sub_charts.db")
subprocess.run(
    ["sqlite3", str(DB)],
    input=(DATA / "campus_snack_analytics.sql").read_text(encoding="utf-8"),
    check=True,
    text=True,
)
con = sqlite3.connect(DB)
blocks = con.execute(
    """SELECT block_code, SUM(qty * unit_price_rupees) FROM campus_snack_orders GROUP BY block_code ORDER BY block_code"""
).fetchall()
avg = sum(b[1] for b in blocks) / len(blocks)
plt.rcParams.update({"font.size": 10})
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
colors = ["#2563eb" if b[1] > avg else "#94a3b8" for b in blocks]
ax.bar([b[0] for b in blocks], [b[1] for b in blocks], color=colors)
ax.axhline(avg, color="#dc2626", linestyle="--", label=f"avg block revenue {avg:.0f}")
ax.set_title("Block revenue vs average (subquery in HAVING)")
ax.legend()
plt.tight_layout()
fig.savefig(BASE / "01_block_revenue_vs_avg.png")
plt.close(fig)
above = con.execute(
    """SELECT COUNT(*) FROM campus_snack_orders o
    WHERE o.qty * o.unit_price_rupees > (SELECT AVG(qty*unit_price_rupees) FROM campus_snack_orders)"""
).fetchone()[0]
total = con.execute("SELECT COUNT(*) FROM campus_snack_orders").fetchone()[0]
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar(["all order lines", "above avg line rupees"], [total, above], color=["#16a34a", "#d97706"])
ax.set_title("Lines spending above the table-wide average line total")
for i, v in enumerate([total, above]):
    ax.text(i, v + 1, str(v), ha="center")
plt.tight_layout()
fig.savefig(BASE / "02_above_avg_line_count.png")
plt.close(fig)
spends = con.execute(
    """SELECT student_roll, SUM(qty*unit_price_rupees) AS spend FROM campus_snack_orders
    GROUP BY student_roll ORDER BY spend DESC LIMIT 8"""
).fetchall()
cut = con.execute(
    """SELECT AVG(t) FROM (SELECT SUM(qty*unit_price_rupees) AS t FROM campus_snack_orders GROUP BY student_roll)"""
).fetchone()[0]
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar([s[0] for s in spends], [s[1] for s in spends], color="#7c3aed")
ax.axhline(cut, color="#dc2626", linestyle="--", label=f"avg student spend {cut:.0f}")
ax.set_title("Top student rolls by spend vs subquery average")
ax.legend()
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
fig.savefig(BASE / "03_top_student_spend.png")
plt.close(fig)
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
by_block = con.execute(
    """SELECT block_code, AVG(qty) FROM campus_snack_orders GROUP BY block_code ORDER BY block_code"""
).fetchall()
ax.bar([b[0] for b in by_block], [b[1] for b in by_block], color="#0d9488")
ax.set_title("Average qty per block (correlated subquery benchmark)")
ax.set_ylabel("avg qty")
plt.tight_layout()
fig.savefig(BASE / "04_avg_qty_by_block.png")
plt.close(fig)
con.close()
print("wrote 4 PNGs")