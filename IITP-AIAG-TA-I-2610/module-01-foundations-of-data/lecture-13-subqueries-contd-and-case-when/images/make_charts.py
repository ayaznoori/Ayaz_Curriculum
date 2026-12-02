#!/usr/bin/env python3
"""Draw the six lecture charts from the same tables the SQL runs on (mentor tool, not for learners)."""
import sqlite3
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
BLUE, GREEN, AMBER, PURPLE, RED, GREY = "#2563eb", "#16a34a", "#d97706", "#7c3aed", "#dc2626", "#94a3b8"
db = sqlite3.connect(":memory:")
db.executescript((HERE.parent / "data" / "shop_a_orders_nulls.sql").read_text(encoding="utf-8"))
rows = lambda s: db.execute(s).fetchall()
one = lambda s: db.execute(s).fetchone()[0]
J = "FROM shop_a_orders o JOIN shop_a_catalog p ON p.product_id = o.product_id"


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / name, dpi=200)
    plt.close(fig)


def label(ax, bars, vals, dy, fmt="{:,}"):
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + dy, fmt.format(v), ha="center", fontsize=11, fontweight="bold")


# 1 category totals vs average of totals
cat = rows(f"SELECT p.category, SUM(o.amount_rupees) {J} GROUP BY p.category ORDER BY 2 DESC, 1")
avg = round(sum(v for _, v in cat) / len(cat), 2)
assert len(cat) == 7 and avg == 19255.29
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar([c for c, _ in cat], [v for _, v in cat], color=[BLUE if v > avg else GREY for _, v in cat])
label(ax, bars, [v for _, v in cat], 700)
ax.axhline(avg, color=RED, linestyle="--")
ax.text(6.4, avg + 900, f"average of totals {avg:,.2f}", color=RED, ha="right", fontsize=11)
ax.set_ylim(0, 45000)
ax.set_ylabel("Total of order amounts (rupees)")
ax.set_title("Seller A SHOP-A: category totals against their average")
save(fig, "01_category_totals_vs_average.png")

# 2 size band counts
band = rows("SELECT CASE WHEN amount_rupees >= 1500 THEN 'Large' WHEN amount_rupees >= 500 THEN 'Medium' ELSE 'Small' END b, COUNT(*) "
            "FROM shop_a_orders GROUP BY b")
d = dict(band)
assert d == {"Large": 27, "Medium": 68, "Small": 25}
fig, ax = plt.subplots(figsize=(9, 5))
names = ["Large\n(1500 or more)", "Medium\n(500 to 1499)", "Small\n(below 500)"]
vals = [d["Large"], d["Medium"], d["Small"]]
bars = ax.bar(names, vals, color=[PURPLE, BLUE, GREEN])
label(ax, bars, vals, 1.2)
ax.set_ylim(0, 80)
ax.set_ylabel("Orders")
ax.set_title("Seller A SHOP-A: 120 orders by size band (CASE WHEN)")
save(fig, "02_size_band_counts.png")

# 3 discount rows by test
z, nz, nl = rows("SELECT SUM(discount_rupees = 0), SUM(discount_rupees <> 0), SUM(discount_rupees IS NULL) FROM shop_a_orders")[0]
assert (z, nz, nl) == (30, 72, 18)
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(["= 0", "<> 0", "IS NULL"], [z, nz, nl], color=[AMBER, BLUE, RED])
label(ax, bars, [z, nz, nl], 1.2)
ax.text(1, 90, "30 + 72 = 102, not 120: the 18 blanks match neither test", ha="center", fontsize=11, color=RED)
ax.set_ylim(0, 100)
ax.set_ylabel("Orders")
ax.set_title("Seller A SHOP-A: how the 120 discount values answer each test")
save(fig, "03_discount_rows_by_test.png")

# 4 three averages
a1, a2, a3 = rows("SELECT ROUND(AVG(discount_rupees),2), ROUND(AVG(COALESCE(discount_rupees,0)),2), ROUND(AVG(NULLIF(discount_rupees,0)),2) FROM shop_a_orders")[0]
assert (a1, a2, a3) == (64.95, 55.21, 92.01)
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(["AVG(discount)\nskips 18 blanks\n(102 orders)", "AVG(COALESCE(...,0))\nblank counts as 0\n(120 orders)", "AVG(NULLIF(...,0))\nreal discounts only\n(72 orders)"],
              [a1, a2, a3], color=[BLUE, AMBER, GREEN])
label(ax, bars, [a1, a2, a3], 2, "{:.2f}")
ax.set_ylim(0, 110)
ax.set_ylabel("Average discount (rupees)")
ax.set_title("Seller A SHOP-A: three honest averages of the same column")
save(fig, "04_three_discount_averages.png")

# 5 March category totals with cutoff
m = rows(f"SELECT p.category, SUM(o.amount_rupees) {J} WHERE o.order_date BETWEEN '2026-03-01' AND '2026-03-15' GROUP BY p.category ORDER BY 2 DESC, 1")
assert [c for c, v in m if v >= 5000] == ["kurta", "shoes", "saree", "jeans"]
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar([c for c, _ in m], [v for _, v in m], color=[BLUE if v >= 5000 else GREY for _, v in m])
label(ax, bars, [v for _, v in m], 350)
ax.axhline(5000, color=RED, linestyle="--")
ax.text(6.4, 5400, "cutoff 5000", color=RED, ha="right", fontsize=11)
ax.set_ylim(0, 21000)
ax.set_ylabel("March total (rupees)")
ax.set_title("Seller A SHOP-A, 1 to 15 March 2026: total per category")
save(fig, "05_march_category_totals.png")

# 6 kurta March size bands
k = rows(f"SELECT CASE WHEN o.amount_rupees >= 1500 THEN 'Large' WHEN o.amount_rupees >= 500 THEN 'Medium' ELSE 'Small' END b, COUNT(*), SUM(o.amount_rupees) {J} "
         "WHERE o.order_date BETWEEN '2026-03-01' AND '2026-03-15' AND p.category = 'kurta' GROUP BY b ORDER BY 3 DESC")
assert k == [("Medium", 16, 14633), ("Small", 4, 1956), ("Large", 1, 1647)]
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar([f"{b}\n({n} orders)" for b, n, _ in k], [t for _, _, t in k], color=[BLUE, GREEN, PURPLE])
label(ax, bars, [t for _, _, t in k], 250)
ax.set_ylim(0, 17000)
ax.set_ylabel("March kurta total (rupees)")
ax.set_title("Seller A SHOP-A, 1 to 15 March 2026: kurta sales by size band")
save(fig, "06_kurta_march_size_bands.png")
print("charts written")
