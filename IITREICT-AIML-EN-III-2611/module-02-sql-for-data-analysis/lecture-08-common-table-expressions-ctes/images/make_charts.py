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
    input=(DATA / "campus_snack_joins.sql").read_text(encoding="utf-8"),
    check=True,
    text=True,
)
con = sqlite3.connect(DB)
above = con.execute(
    """SELECT COUNT(*) FROM campus_snack_orders
    WHERE qty * unit_price_rupees > (SELECT AVG(qty*unit_price_rupees) FROM campus_snack_orders)"""
).fetchone()[0]
total = con.execute("SELECT COUNT(*) FROM campus_snack_orders").fetchone()[0]
plt.rcParams.update({"font.size": 10})
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.bar(["all lines", "above avg line rupees"], [total, above], color=["#2563eb", "#d97706"])
ax.set_title("Line spend vs table mean (CTE rewrite keeps 43 above average)")
for i, v in enumerate([total, above]):
    ax.text(i, v + 1, str(v), ha="center")
plt.tight_layout()
fig.savefig(BASE / "01_above_avg_cte_count.png")
plt.close(fig)
blocks = con.execute(
    """SELECT block_code, SUM(qty * unit_price_rupees) FROM campus_snack_orders
    GROUP BY block_code ORDER BY block_code"""
).fetchall()
avg = sum(b[1] for b in blocks) / len(blocks)
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
colors = ["#16a34a" if b[1] > avg else "#94a3b8" for b in blocks]
ax.bar([b[0] for b in blocks], [b[1] for b in blocks], color=colors)
ax.axhline(avg, color="#dc2626", linestyle="--", label=f"mean block rev {avg:.0f}")
ax.set_title("Block revenue vs mean (chained CTE picks BLOCK-B)")
ax.legend()
plt.tight_layout()
fig.savefig(BASE / "02_block_rev_chain_cte.png")
plt.close(fig)
top = con.execute(
    """WITH j AS (
      SELECT o.snack_name, m.food_group, o.qty*o.unit_price_rupees lr
      FROM campus_snack_orders o JOIN campus_snack_menu m USING (snack_name)),
    s AS (SELECT snack_name, lr FROM j WHERE food_group='savoury'),
    b AS (SELECT snack_name, SUM(lr) rev FROM s GROUP BY snack_name)
    SELECT snack_name, rev FROM b ORDER BY rev DESC LIMIT 5"""
).fetchall()
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
ax.barh([t[0] for t in top][::-1], [t[1] for t in top][::-1], color="#7c3aed")
ax.set_title("Top savoury snacks by revenue (stepwise CTE pipeline)")
plt.tight_layout()
fig.savefig(BASE / "03_top_savoury_snack_rev.png")
plt.close(fig)
sav_blocks = con.execute(
    """WITH j AS (
      SELECT o.block_code, o.qty*o.unit_price_rupees lr, m.food_group
      FROM campus_snack_orders o JOIN campus_snack_menu m USING (snack_name)),
    s AS (SELECT block_code, lr FROM j WHERE food_group='savoury'),
    b AS (SELECT block_code, SUM(lr) savoury_rev FROM s GROUP BY block_code)
    SELECT block_code, savoury_rev FROM b ORDER BY savoury_rev DESC"""
).fetchall()
mean_s = sum(x[1] for x in sav_blocks) / len(sav_blocks)
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=200)
cols = ["#dc2626" if x[1] > mean_s else "#94a3b8" for x in sav_blocks]
ax.bar([x[0] for x in sav_blocks], [x[1] for x in sav_blocks], color=cols)
ax.axhline(mean_s, color="#2563eb", linestyle="--", label=f"mean savoury rev {mean_s:.0f}")
ax.set_title("Savoury revenue by block (BLOCK-B leads at 2482)")
ax.legend()
plt.tight_layout()
fig.savefig(BASE / "04_savoury_rev_by_block.png")
plt.close(fig)
con.close()
print("wrote 4 PNGs")