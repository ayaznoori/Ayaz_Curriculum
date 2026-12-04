"""Window function lecture charts (dpi 200)."""
import sqlite3
import subprocess
from pathlib import Path

import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "data"
DB = Path("/tmp/campus_snack_win_charts.db")
subprocess.run(
    ["sqlite3", str(DB)],
    input=(DATA / "campus_snack_analytics.sql").read_text(encoding="utf-8"),
    check=True,
    text=True,
)
con = sqlite3.connect(DB)
gb = dict(
    con.execute(
        """SELECT m.food_group, SUM(o.qty*o.unit_price_rupees) FROM campus_snack_orders o
        INNER JOIN campus_snack_menu m ON m.snack_name=o.snack_name
        WHERE m.food_group IN ('drink','savoury') GROUP BY m.food_group"""
    ).fetchall()
)
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar(list(gb.keys()), list(gb.values()), color=["#2563eb", "#16a34a"])
ax.set_title("GROUP BY gives one bar per food group")
plt.tight_layout()
fig.savefig(BASE / "01_group_by_food_group.png")
plt.close(fig)
counts = con.execute(
    """SELECT m.food_group, COUNT(*) FROM campus_snack_orders o
    INNER JOIN campus_snack_menu m ON m.snack_name=o.snack_name
    WHERE m.food_group IN ('drink','savoury') GROUP BY m.food_group"""
).fetchall()
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar([c[0] for c in counts], [c[1] for c in counts], color="#0d9488")
ax.set_title("Order lines kept under OVER versus collapsed by GROUP BY")
ax.set_ylabel("order lines")
plt.tight_layout()
fig.savefig(BASE / "02_detail_rows_per_group.png")
plt.close(fig)
running = con.execute(
    """SELECT order_date, SUM(qty*unit_price_rupees) OVER (ORDER BY order_date, order_id) AS rt
    FROM campus_snack_orders WHERE student_roll='STU-03' ORDER BY order_date, order_id"""
).fetchall()
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.plot(range(len(running)), [r[1] for r in running], marker="o", color="#dc2626")
ax.set_title("Running total rupees for STU-03")
ax.set_xticks(range(len(running)))
ax.set_xticklabels([r[0][5:] for r in running], rotation=45, ha="right")
ax.set_ylabel("running total")
plt.tight_layout()
fig.savefig(BASE / "03_running_total_stu03.png")
plt.close(fig)
cohort = con.execute(
    """WITH first_month AS (
      SELECT student_roll, MIN(strftime('%Y-%m', order_date)) AS cohort_month
      FROM campus_snack_orders GROUP BY student_roll
    ), tagged AS (
      SELECT o.student_roll, strftime('%Y-%m', o.order_date) AS order_month, f.cohort_month
      FROM campus_snack_orders o JOIN first_month f ON f.student_roll = o.student_roll
    ) SELECT cohort_month, order_month, COUNT(DISTINCT student_roll)
    FROM tagged GROUP BY cohort_month, order_month ORDER BY cohort_month, order_month"""
).fetchall()
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
labels = [f"{c[0]}→{c[1]}" for c in cohort]
ax.bar(labels, [c[2] for c in cohort], color="#7c3aed")
ax.set_title("Active students by cohort month and order month")
ax.set_ylabel("active students")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
fig.savefig(BASE / "04_cohort_activity.png")
plt.close(fig)
con.close()
print("wrote 4 PNGs")