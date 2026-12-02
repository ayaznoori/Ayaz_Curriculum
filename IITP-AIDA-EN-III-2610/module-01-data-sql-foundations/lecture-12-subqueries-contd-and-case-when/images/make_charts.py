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
SQL_FILE = HERE.parent / "data" / "shop_a_subqueries.sql"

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


JOIN = "FROM shop_a_orders o JOIN shop_a_catalog p ON p.product_id = o.product_id "
avg_price = one("SELECT AVG(price_rupees) FROM shop_a_catalog")
control = one("SELECT SUM(o.qty * p.price_rupees) " + JOIN + "WHERE o.order_date >= '2026-02-01' AND o.order_date < '2026-03-01'")
wrong_col = one("SELECT SUM(p.price_rupees) " + JOIN + "WHERE o.order_date >= '2026-02-01' AND o.order_date < '2026-03-01'")
wrong_filter = one("SELECT SUM(o.qty * p.price_rupees) " + JOIN + "WHERE o.order_date >= '2026-02-01' AND o.order_date < '2026-02-28'")
avg_disc_value = one("SELECT AVG(discount_rupees) FROM shop_a_orders")
avg_disc_order = one("SELECT AVG(COALESCE(discount_rupees, 0)) FROM shop_a_orders")
never_wrong = one("SELECT COUNT(*) FROM shop_a_buyers WHERE buyer_id NOT IN (SELECT buyer_id FROM shop_a_orders)")
never_right = one("SELECT COUNT(*) FROM shop_a_buyers WHERE buyer_id NOT IN (SELECT buyer_id FROM shop_a_orders WHERE buyer_id IS NOT NULL)")
not50_wrong = one("SELECT COUNT(*) FROM shop_a_orders WHERE discount_rupees <> 50")
not50_right = one("SELECT COUNT(*) FROM shop_a_orders WHERE discount_rupees <> 50 OR discount_rupees IS NULL")
assert (control, wrong_col, wrong_filter) == (90890, 60918, 87695)
assert (round(avg_disc_value, 2), round(avg_disc_order, 2)) == (92.5, 46.25)
assert (never_wrong, never_right, not50_wrong, not50_right) == (0, 5, 40, 100)

# 1 catalog prices above the shop average
prices = rows("SELECT product_id, price_rupees FROM shop_a_catalog ORDER BY price_rupees DESC, product_id")
above = [p for p in prices if p[1] > avg_price]
assert len(above) == 14
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(range(len(prices)), [p[1] for p in prices],
       color=[GREEN if p[1] > avg_price else GREY for p in prices])
ax.axhline(avg_price, color=RED, linestyle="--", linewidth=2)
ax.text(len(prices) - 0.5, avg_price + 60, f"Shop average {avg_price:.1f}", ha="right", color=RED,
        fontsize=11, fontweight="bold")
ax.set_xticks(range(len(prices)))
ax.set_xticklabels([str(p[0]) for p in prices], fontsize=8)
ax.set_xlabel("Product id, sorted from dearest to cheapest")
ax.set_ylabel("Price in rupees")
ax.text(14, 2000, "14 products above the average (green)", ha="center", color=GREEN, fontsize=11, fontweight="bold")
ax.set_title("Seller A SHOP-A: 14 of 30 products cost more than the shop average")
save(fig, "01_products_above_shop_average.png")

# 2 orders per product (derived table)
per = rows("SELECT product_id, COUNT(*) FROM shop_a_orders GROUP BY product_id ORDER BY COUNT(*) DESC, product_id")
avg_orders = sum(n for _, n in per) / len(per)
assert len(per) == 26 and round(avg_orders, 1) == 4.6
top = per[:12]
titles = dict(rows("SELECT product_id, title FROM shop_a_catalog"))
fig, ax = plt.subplots(figsize=(10, 5.4))
bars = ax.bar(range(len(top)), [n for _, n in top], color=[BLUE if n >= 8 else GREY for _, n in top])
label_bars(ax, bars, dy=0.3)
ax.axhline(avg_orders, color=RED, linestyle="--", linewidth=2)
ax.text(len(top) - 0.5, avg_orders + 0.6, f"Average {avg_orders:.1f} orders per product id", ha="right",
        color=RED, fontsize=11, fontweight="bold")
ax.set_xticks(range(len(top)))
ax.set_xticklabels([titles[i].replace(" ", "\n", 1) if i in titles else f"id {i}" for i, _ in top], fontsize=7)
ax.set_ylabel("Orders")
ax.set_ylim(0, 25)
ax.set_title("Seller A SHOP-A: orders per product, the derived table (blue = 8 or more orders)")
save(fig, "02_orders_per_product_from_derived_table.png")

# 3 products per price band
bands = rows("""SELECT CASE WHEN price_rupees < 500 THEN 'Budget' WHEN price_rupees < 1000 THEN 'Mid' ELSE 'Premium' END,
                COUNT(*) FROM shop_a_catalog GROUP BY 1 ORDER BY MIN(price_rupees)""")
assert [n for _, n in bands] == [11, 13, 6]
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar([f"{b}\n" + t for (b, _), t in zip(bands, ["under 500", "500 to 999", "1000 and above"])],
              [n for _, n in bands], color=[GREEN, BLUE, PURPLE], width=0.55)
label_bars(ax, bars, dy=0.2, size=12)
ax.set_ylabel("Products")
ax.set_ylim(0, 16)
ax.set_title("Seller A SHOP-A: 30 products in three CASE WHEN price bands")
save(fig, "03_products_per_price_band.png")

# 4 orders by discount value with blanks
disc = rows("SELECT discount_rupees, COUNT(*) FROM shop_a_orders GROUP BY discount_rupees")
d = {k: v for k, v in disc}
order = [None, 0, 50, 100, 150]
labels = ["Blank\n(NULL)", "0\n(FREESHIP)", "50", "100", "150"]
vals = [d[k] for k in order]
assert vals == [60, 6, 20, 11, 23]
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(labels, vals, color=[RED, GREY, BLUE, BLUE, BLUE], width=0.6)
label_bars(ax, bars, dy=0.8, size=12)
ax.set_xlabel("discount_rupees")
ax.set_ylabel("Orders")
ax.set_ylim(0, 72)
ax.set_title("Seller A SHOP-A: 60 of 120 orders have a blank discount, and = NULL finds none of them")
save(fig, "04_orders_by_discount_value_with_blanks.png")

# 5 February revenue, wrong versions against the control total
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(["Control total\n(qty x price, < 1 March)", "Wrong column\n(price only)", "Wrong filter\n(< 28 February)"],
              [control, wrong_col, wrong_filter], color=[GREEN, RED, AMBER], width=0.55)
label_bars(ax, bars, dy=1200, size=12)
ax.set_ylabel("February revenue in rupees")
ax.set_ylim(0, 105000)
ax.set_title("Seller A SHOP-A: two buggy queries that run, against the control total")
save(fig, "05_february_revenue_wrong_vs_control.png")

# 6 five report lines, wrong and right
fig, axes = plt.subplots(1, 5, figsize=(13, 4.6))
panels = [("February revenue\n(rupees)", wrong_col, control),
          ("Average discount\nper order (rupees)", avg_disc_value, avg_disc_order),
          ("Buyers who\nnever ordered", never_wrong, never_right),
          ("Orders with a\ndiscount other than 50", not50_wrong, not50_right)]
for ax, (name, w, r) in zip(axes[:4], panels):
    bars = ax.bar(["Wrong", "Right"], [w, r], color=[RED, GREEN], width=0.6)
    top_v = max(w, r)
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + top_v * 0.02,
                f"{b.get_height():g}", ha="center", va="bottom", fontsize=10, fontweight="bold")
    ax.set_ylim(0, top_v * 1.18)
    ax.set_title(name, fontsize=10)
ax = axes[4]
ax.axis("off")
ax.text(0.5, 0.78, "Price band of\nCotton Kurta Red (499)", ha="center", fontsize=10)
ax.text(0.5, 0.52, "Wrong: Mid", ha="center", color=RED, fontsize=14, fontweight="bold")
ax.text(0.5, 0.32, "Right: Budget", ha="center", color=GREEN, fontsize=14, fontweight="bold")
fig.suptitle("Seller A SHOP-A: the five Monday report lines before and after the fixes", fontsize=13)
save(fig, "06_wrong_vs_right_monday_report.png")
print("charts written")
