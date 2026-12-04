"""Subquery lecture charts (dpi 200)."""
import sqlite3
import subprocess
from pathlib import Path

import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "data"
DB = Path("/tmp/campus_snack_sub_charts.db")
subprocess.run(["sqlite3", str(DB)], input=(DATA / "campus_snack_joins.sql").read_text(encoding="utf-8"), check=True, text=True)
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
ax.set_title("Block revenue vs average (HAVING with subquery)")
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
prices = con.execute(
    """SELECT unit_price_rupees, COUNT(*) FROM campus_snack_orders
    GROUP BY unit_price_rupees ORDER BY unit_price_rupees"""
).fetchall()
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar([str(p) for p, _ in prices], [c for _, c in prices], color="#7c3aed")
ax.axhline(con.execute("SELECT AVG(unit_price_rupees) FROM campus_snack_orders").fetchone()[0], color="#dc2626", linestyle="--")
ax.set_title("Orders by unit price with AVG unit price line")
ax.set_xlabel("unit_price_rupees")
plt.tight_layout()
fig.savefig(BASE / "03_price_histogram_avg.png")
plt.close(fig)
con.close()
print("wrote 3 PNGs")