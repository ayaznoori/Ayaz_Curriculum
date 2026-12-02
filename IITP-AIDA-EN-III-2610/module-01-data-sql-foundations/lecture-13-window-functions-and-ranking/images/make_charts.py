#!/usr/bin/env python3
"""Draw the six lecture charts from the SAME tables the SQL runs on (mentor tool, not for learners).

Run from this folder:  /tmp/lecvenv2/bin/python3 make_charts.py
Needs SQLite 3.25 or later inside Python (window functions).
"""
import sqlite3
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
SQL_FILE = HERE.parent / "data" / "shop_a_windows.sql"

BLUE, GREEN, AMBER, PURPLE, RED, GREY = "#2563eb", "#16a34a", "#d97706", "#7c3aed", "#dc2626", "#94a3b8"

db = sqlite3.connect(":memory:")
db.executescript(SQL_FILE.read_text(encoding="utf-8"))


def one(sql):
    return db.execute(sql).fetchone()[0]


def rows(sql):
    return db.execute(sql).fetchall()


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / name, dpi=200)
    plt.close(fig)


def label_bars(ax, bars, fmt="{:.0f}", dy=0.0, size=11):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + dy, fmt.format(b.get_height()),
                ha="center", va="bottom", fontsize=size, fontweight="bold")


# 1 GROUP BY versus OVER
cat = rows("SELECT category_name, SUM(units_sold) FROM shop_a_product_sales GROUP BY 1 ORDER BY 2 DESC, 1")
kurta = rows("SELECT title, units_sold FROM shop_a_product_sales WHERE category_name = 'Kurta' ORDER BY units_sold DESC, product_id")
kurta_total = one("SELECT SUM(units_sold) FROM shop_a_product_sales WHERE category_name = 'Kurta'")
assert len(cat) == 7 and sum(n for _, n in cat) == 173 and kurta_total == 71 and len(kurta) == 8
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5), gridspec_kw={"width_ratios": [1, 1.2]})
b = a1.bar([c for c, _ in cat], [n for _, n in cat], color=BLUE)
label_bars(a1, b, dy=1)
a1.set_title("GROUP BY: 7 rows, one per category", fontsize=11)
a1.set_ylabel("Units sold")
a1.set_ylim(0, 82)
a1.tick_params(axis="x", labelrotation=30)
b = a2.bar(range(8), [n for _, n in kurta], color=GREEN)
label_bars(a2, b, dy=0.6)
a2.set_xticks(range(8))
a2.set_xticklabels([t.replace(" ", "\n", 1) for t, _ in kurta], fontsize=6.5)
a2.set_ylim(0, 44)
a2.text(7.4, 41, "category_units = 71 on every row", ha="right", fontsize=11, color=RED, fontweight="bold")
a2.set_title("OVER (PARTITION BY category_name): 8 Kurta rows kept", fontsize=11)
fig.suptitle("Seller A SHOP-A: GROUP BY collapses the rows, OVER keeps them", fontsize=13)
save(fig, "01_group_by_versus_over.png")

# 2 rank in category versus rank in result (Tee and Jeans)
r = rows("""SELECT title, revenue_rs,
  RANK() OVER (PARTITION BY category_name ORDER BY revenue_rs DESC),
  RANK() OVER (ORDER BY revenue_rs DESC), category_name
  FROM shop_a_product_sales WHERE category_name IN ('Tee', 'Jeans') ORDER BY revenue_rs DESC""")
assert len(r) == 7
fig, ax = plt.subplots(figsize=(10, 5.2))
ys = list(range(len(r)))[::-1]
bars = ax.barh(ys, [x[1] for x in r], color=[BLUE if x[4] == "Jeans" else AMBER for x in r])
for y, x in zip(ys, r):
    ax.text(x[1] + 250, y, f"rank in category {x[2]}  |  rank in result {x[3]}", va="center", fontsize=9.5)
ax.set_yticks(ys)
ax.set_yticklabels([x[0] for x in r], fontsize=9)
ax.set_xlim(0, 30000)
ax.set_xlabel("Revenue in rupees (blue = Jeans, amber = Tee)")
ax.set_title("Seller A SHOP-A: the same 7 products ranked with and without PARTITION BY")
save(fig, "02_rank_in_category_versus_result.png")

# 3 Kurta ties and the three rank functions
k = rows("""SELECT title, units_sold,
  ROW_NUMBER() OVER (PARTITION BY category_name ORDER BY units_sold DESC, product_id),
  RANK() OVER (PARTITION BY category_name ORDER BY units_sold DESC),
  DENSE_RANK() OVER (PARTITION BY category_name ORDER BY units_sold DESC)
  FROM shop_a_product_sales WHERE category_name = 'Kurta' ORDER BY 3""")
assert [x[3] for x in k] == [1, 2, 2, 4, 5, 5, 7, 7] and [x[4] for x in k] == [1, 2, 2, 3, 4, 4, 5, 5]
fig, ax = plt.subplots(figsize=(11, 6))
ax.bar(range(8), [x[1] for x in k], color=[GREEN if sum(1 for y in k if y[1] == x[1]) > 1 else BLUE for x in k], width=0.6)
for i, x in enumerate(k):
    ax.text(i, x[1] + 0.6, str(x[1]), ha="center", fontsize=11, fontweight="bold")
ax.set_xticks(range(8))
ax.set_xticklabels([x[0].replace(" ", "\n", 1) for x in k], fontsize=8)
ax.set_ylim(-14, 42)
ax.set_ylabel("Units sold")
for j, (name, idx) in enumerate([("ROW_NUMBER", 2), ("RANK", 3), ("DENSE_RANK", 4)]):
    y = -4.5 - 3.2 * j
    ax.text(-0.75, y, name, ha="right", va="center", fontsize=9, fontweight="bold")
    for i, x in enumerate(k):
        ax.text(i, y, str(x[idx]), ha="center", va="center", fontsize=11,
                color=RED if sum(1 for y in k if y[1] == x[1]) > 1 else "black", fontweight="bold")
ax.axhline(0, color="black", linewidth=1)
ax.set_xlim(-1.9, 7.6)
ax.set_title("Seller A SHOP-A: Kurta ties at 12, 2 and 1 units get the same RANK and DENSE_RANK")
save(fig, "03_kurta_ties_three_rank_functions.png")

# 4 rows kept for top 3
q = one("""SELECT SUM(rn <= 3) FROM (SELECT ROW_NUMBER() OVER (PARTITION BY category_name ORDER BY units_sold DESC, product_id) AS rn FROM shop_a_product_sales)""")
q2 = one("""SELECT SUM(rk <= 3) FROM (SELECT RANK() OVER (PARTITION BY category_name ORDER BY units_sold DESC) AS rk FROM shop_a_product_sales)""")
q3 = one("""SELECT SUM(dr <= 3) FROM (SELECT DENSE_RANK() OVER (PARTITION BY category_name ORDER BY units_sold DESC) AS dr FROM shop_a_product_sales)""")
assert (q, q2, q3) == (17, 18, 19)
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(["ROW_NUMBER\n<= 3", "RANK\n<= 3", "DENSE_RANK\n<= 3"], [q, q2, q3], color=[BLUE, GREEN, AMBER], width=0.55)
label_bars(ax, bars, dy=0.2, size=12)
ax.set_ylim(0, 22)
ax.set_ylabel("Rows kept (24 products, 7 categories)")
ax.set_title("Seller A SHOP-A: the top 3 of every category keeps 17, 18 or 19 rows")
save(fig, "04_top_3_rows_by_function.png")

# 5 category totals with and without PARTITION BY (Tee and Jeans)
r5 = rows("""SELECT title, category_name, SUM(units_sold) OVER (), SUM(units_sold) OVER (PARTITION BY category_name)
  FROM shop_a_product_sales WHERE category_name IN ('Tee', 'Jeans') ORDER BY category_name, units_sold DESC, product_id""")
assert {x[2] for x in r5} == {49} and {x[3] for x in r5} == {19, 30}
fig, ax = plt.subplots(figsize=(11, 5.4))
x = range(len(r5))
w = 0.38
b1 = ax.bar([i - w / 2 for i in x], [t[2] for t in r5], w, color=RED, label="OVER () : missing PARTITION BY")
b2 = ax.bar([i + w / 2 for i in x], [t[3] for t in r5], w, color=GREEN, label="OVER (PARTITION BY category_name)")
label_bars(ax, b1, dy=0.6, size=10)
label_bars(ax, b2, dy=0.6, size=10)
ax.set_xticks(list(x))
ax.set_xticklabels([t[0].replace(" ", "\n", 1) for t in r5], fontsize=7.5)
ax.set_ylim(0, 62)
ax.set_ylabel("category_units shown on the row")
ax.legend(loc="upper right")
ax.set_title("Seller A SHOP-A: Tee and Jeans rows show 49 without PARTITION BY, 19 and 30 with it")
save(fig, "05_category_total_missing_vs_present_partition.png")

# 6 best seller share by category
best = rows("""SELECT category_name, title, units_sold, category_units, ROUND(100.0 * units_sold / category_units, 1)
  FROM (SELECT category_name, title, units_sold,
          SUM(units_sold) OVER (PARTITION BY category_name) AS category_units,
          ROW_NUMBER() OVER (PARTITION BY category_name ORDER BY units_sold DESC, product_id) AS rn
        FROM shop_a_product_sales) WHERE rn = 1 ORDER BY category_name""")
assert len(best) == 7
shares = {b[0]: b[4] for b in best}
assert shares == {"Bag": 100.0, "Dupatta": 68.4, "Jeans": 70.0, "Kurta": 50.7, "Saree": 100.0, "Shoes": 84.2, "Tee": 63.2}
order = ["Kurta", "Tee", "Dupatta", "Saree", "Jeans", "Shoes", "Bag"]
fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.bar(order, [shares[c] for c in order], color=BLUE)
label_bars(ax, bars, fmt="{:.1f}", dy=1, size=11)
ax.set_ylim(0, 118)
ax.set_ylabel("Best seller's share of its category units (%)")
ax.set_title("Seller A SHOP-A: the best seller of every category and its share of the category")
save(fig, "06_best_seller_share_by_category.png")
print("charts written")
