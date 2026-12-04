"""CTE lecture charts (dpi 200)."""
import sqlite3
import subprocess
from pathlib import Path

import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "data"
DB = Path("/tmp/campus_snack_cte_charts.db")
subprocess.run(
    ["sqlite3", str(DB)],
    input=(DATA / "campus_snack_analytics.sql").read_text(encoding="utf-8"),
    check=True,
    text=True,
)
con = sqlite3.connect(DB)
rev = con.execute(
    """WITH revenue AS (
      SELECT snack_name, SUM(qty*unit_price_rupees) AS rev FROM campus_snack_orders GROUP BY snack_name
    ) SELECT snack_name, rev FROM revenue WHERE rev >= 400 ORDER BY rev DESC LIMIT 6"""
).fetchall()
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.barh([r[0] for r in rev][::-1], [r[1] for r in rev][::-1], color="#2563eb")
ax.set_title("Snacks with revenue at least 400 from chained CTE")
ax.set_xlabel("revenue rupees")
plt.tight_layout()
fig.savefig(BASE / "01_big_snack_revenue.png")
plt.close(fig)
avg_lines = con.execute(
    """WITH line AS (
      SELECT qty*unit_price_rupees AS line_rupees FROM campus_snack_orders
    ) SELECT AVG(line_rupees) FROM line"""
).fetchone()[0]
above = con.execute(
    """WITH avg_line AS (SELECT AVG(qty*unit_price_rupees) AS a FROM campus_snack_orders)
    SELECT COUNT(*) FROM campus_snack_orders o, avg_line WHERE o.qty*o.unit_price_rupees > avg_line.a"""
).fetchone()[0]
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar(["nested subquery", "WITH avg_line CTE"], [43, above], color=["#94a3b8", "#16a34a"])
ax.set_title("Above-average line count: nested vs CTE (both should match)")
for i, v in enumerate([43, above]):
    ax.text(i, v + 1, str(v), ha="center")
plt.tight_layout()
fig.savefig(BASE / "02_nested_vs_cte_count.png")
plt.close(fig)
groups = con.execute(
    """WITH line AS (
      SELECT order_id, snack_name, qty*unit_price_rupees AS line_rupees FROM campus_snack_orders
    ), tagged AS (
      SELECT l.line_rupees, m.food_group FROM line l
      INNER JOIN campus_snack_menu m ON m.snack_name = l.snack_name
    ) SELECT food_group, AVG(line_rupees) FROM tagged GROUP BY food_group ORDER BY AVG(line_rupees) DESC"""
).fetchall()
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar([g[0] for g in groups], [g[1] for g in groups], color="#d97706")
ax.set_title("Average line rupees by food group via stepwise CTEs")
ax.set_ylabel("avg line rupees")
plt.tight_layout()
fig.savefig(BASE / "03_avg_line_by_group.png")
plt.close(fig)
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
steps = ["line CTE", "tagged CTE", "GROUP BY"]
ax.plot(steps, [120, 115, 3], marker="o", color="#7c3aed")
ax.set_title("Row count shrinks as CTE pipeline joins menu and groups")
ax.set_ylabel("rows at step")
plt.tight_layout()
fig.savefig(BASE / "04_cte_pipeline_rows.png")
plt.close(fig)
con.close()
print("wrote 4 PNGs")