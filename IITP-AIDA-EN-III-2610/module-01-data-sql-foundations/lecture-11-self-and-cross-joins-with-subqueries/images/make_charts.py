#!/usr/bin/env python3
"""Draw the six lecture charts from the SAME tables the SQL runs on (mentor tool, not for learners).

Run from this folder:  /tmp/lecvenv2/bin/python3 make_charts.py
"""
import sqlite3
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
SQL_FILE = HERE.parent / "data" / "shop_a_selfcross.sql"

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


def label_bars(ax, bars, fmt="{:.0f}", dy=0.0):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + dy, fmt.format(b.get_height()),
                ha="center", va="bottom", fontsize=11, fontweight="bold")


# numbers that every chart uses
n_buyers = one("SELECT COUNT(*) FROM shop_a_buyers")
n_ref = one("SELECT COUNT(referred_by) FROM shop_a_buyers")
grid = one("SELECT COUNT(*) FROM shop_a_categories CROSS JOIN shop_a_sizes")
pairs = one("SELECT COUNT(*) FROM shop_a_orders CROSS JOIN shop_a_catalog")
avg_price = one("SELECT AVG(price_rupees) FROM shop_a_catalog")
BASE = ("FROM shop_a_orders o JOIN shop_a_catalog p ON p.product_id = o.product_id "
        "JOIN shop_a_categories c ON c.category_id = p.category_id ")
true_total = one("SELECT SUM(o.qty * p.price_rupees) " + BASE)
fan_total = one("SELECT SUM(o.qty * p.price_rupees) " + BASE + "JOIN shop_a_parcels pc ON pc.order_id = o.order_id")
where_buyers = one("SELECT COUNT(DISTINCT b.buyer_id) FROM shop_a_buyers b LEFT JOIN shop_a_orders o "
                   "ON o.buyer_id = b.buyer_id WHERE o.order_date >= '2026-03-01'")
on_buyers = one("SELECT COUNT(DISTINCT b.buyer_id) FROM shop_a_buyers b LEFT JOIN shop_a_orders o "
                "ON o.buyer_id = b.buyer_id AND o.order_date >= '2026-03-01'")
assert (n_buyers, n_ref, grid, pairs) == (36, 16, 32, 3600)
assert (true_total, fan_total, where_buyers, on_buyers) == (124498, 152462, 24, 36)

# 1 buyers with and without a referrer
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(["All buyers", "With a referrer\n(self join matches)", "No referrer\n(blank referred_by)"],
              [n_buyers, n_ref, n_buyers - n_ref], color=[BLUE, GREEN, GREY])
label_bars(ax, bars, dy=0.5)
ax.set_ylabel("Buyers")
ax.set_ylim(0, 42)
ax.set_title("Seller A SHOP-A: 16 of 36 buyers have a referrer")
save(fig, "01_buyers_with_and_without_referrer.png")

# 2 cross join rows, intended and accidental
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(["Categories x sizes\n(8 x 4, intended)", "Orders x products\n(120 x 30, accidental)"],
              [grid, pairs], color=[GREEN, RED], width=0.5)
label_bars(ax, bars, dy=40)
ax.set_ylabel("Rows returned by CROSS JOIN")
ax.set_ylim(0, 4000)
ax.set_title("Seller A SHOP-A: rows out of a CROSS JOIN = left rows x right rows")
save(fig, "02_cross_join_rows_intended_vs_accidental.png")

# 3 kurta price vs shop average
kurta = rows("SELECT title, price_rupees FROM shop_a_catalog WHERE category_id = 1 ORDER BY product_id")
fig, ax = plt.subplots(figsize=(9, 5.4))
names = [k[0].replace(" ", "\n", 1) for k in kurta]
vals = [k[1] for k in kurta]
bars = ax.bar(range(len(kurta)), vals, color=[GREEN if v > avg_price else BLUE for v in vals])
label_bars(ax, bars, dy=12)
ax.axhline(avg_price, color=RED, linestyle="--", linewidth=2)
ax.text(-0.4, 930, f"Red line: shop average {avg_price:.1f} (one scalar subquery value)",
        ha="left", color=RED, fontsize=11, fontweight="bold")
ax.set_xticks(range(len(kurta)))
ax.set_xticklabels(names, fontsize=8)
ax.set_ylabel("Price in rupees")
ax.set_ylim(0, 1000)
ax.set_title("Seller A SHOP-A: kurta prices against the shop average of 798.7")
save(fig, "03_kurta_price_vs_shop_average.png")

# 4 revenue by category, true vs inflated
cats = [r[0] for r in rows("SELECT category_name FROM shop_a_categories ORDER BY category_id")]
sel = "SELECT c.category_name, SUM(o.qty * p.price_rupees) " + BASE
true_by = dict(rows(sel + "GROUP BY c.category_name"))
fan_by = dict(rows(sel + "JOIN shop_a_parcels pc ON pc.order_id = o.order_id GROUP BY c.category_name"))
cats = [c for c in cats if c in true_by]
fig, ax = plt.subplots(figsize=(10, 5.4))
x = range(len(cats))
w = 0.38
b1 = ax.bar([i - w / 2 for i in x], [true_by[c] for c in cats], w, color=GREEN, label="True (orders + catalog)")
b2 = ax.bar([i + w / 2 for i in x], [fan_by[c] for c in cats], w, color=RED, label="After parcel join (fan-out)")
for b in list(b1) + list(b2):
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 600, f"{b.get_height():.0f}", ha="center",
            fontsize=8, fontweight="bold")
ax.set_xticks(list(x))
ax.set_xticklabels(cats)
ax.set_ylabel("Revenue in rupees")
ax.set_ylim(0, 66000)
ax.legend(loc="upper right")
ax.set_title("Seller A SHOP-A: revenue by category, true and inflated by the parcel join")
save(fig, "04_revenue_by_category_true_vs_inflated.png")

# 5 buyers listed, WHERE vs ON
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(["Buyers in the table", "Date filter in WHERE\n(LEFT JOIN turned inner)", "Date filter in ON\n(LEFT JOIN kept)"],
              [n_buyers, where_buyers, on_buyers], color=[BLUE, RED, GREEN])
label_bars(ax, bars, dy=0.5)
ax.set_ylabel("Buyers listed")
ax.set_ylim(0, 42)
ax.set_title("Seller A SHOP-A: where the March filter sits decides how many buyers appear")
save(fig, "05_buyers_listed_where_vs_on.png")

# 6 report before and after
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 5))
b = a1.bar(["Wrong report", "Fixed report"], [fan_total, true_total], color=[RED, GREEN], width=0.5)
label_bars(a1, b, dy=2000)
a1.set_ylim(0, 175000)
a1.set_title("Revenue in rupees")
b = a2.bar(["Wrong report", "Fixed report"], [where_buyers, on_buyers], color=[RED, GREEN], width=0.5)
label_bars(a2, b, dy=0.5)
a2.set_ylim(0, 42)
a2.set_title("Buyers listed")
fig.suptitle("Seller A SHOP-A: Friday's reports before and after the fixes", fontsize=13)
save(fig, "06_report_before_and_after.png")
print("charts written")
