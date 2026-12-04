#!/usr/bin/env python3
"""Offline charts for lecture 14 — Seller A / SHOP-A data from seller_a_cte.sql."""
import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
con = sqlite3.connect(":memory:")
con.executescript((DATA / "seller_a_cte.sql").read_text(encoding="utf-8"))

plt.rcParams.update({"figure.dpi": 200, "font.size": 10})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / name)
    plt.close(fig)


sql1 = """WITH kurta_buyers AS (
  SELECT DISTINCT o.buyer_id FROM seller_a_orders o
  JOIN seller_a_products p ON o.product_id = p.product_id
  WHERE p.category = 'kurta' AND o.buyer_id IS NOT NULL)
SELECT b.city, COUNT(*) AS buyers FROM seller_a_buyers b
JOIN kurta_buyers k ON b.buyer_id = k.buyer_id
GROUP BY b.city ORDER BY buyers DESC, b.city"""
rows = con.execute(sql1).fetchall()
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.barh([r[0] for r in rows][::-1], [r[1] for r in rows][::-1], color="#2563eb")
ax.set_xlabel("Buyers who ordered a kurta")
ax.set_title("Seller A: kurta buyers by city (CTE kurta_buyers)")
save(fig, "01_kurta_buyers_by_city.png")

sql2 = """WITH march AS (
  SELECT o.quantity, p.category, p.price_rupees FROM seller_a_orders o
  JOIN seller_a_products p ON o.product_id = p.product_id
  WHERE o.order_date BETWEEN '2026-03-01' AND '2026-03-31')
SELECT category, SUM(quantity * price_rupees) AS gross FROM march
GROUP BY category ORDER BY gross DESC LIMIT 6"""
rows2 = con.execute(sql2).fetchall()
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar([r[0] for r in rows2], [r[1] for r in rows2], color="#16a34a")
ax.set_ylabel("March gross rupees")
ax.set_title("Seller A: March 2026 gross by category (CTE march)")
save(fig, "02_march_gross_by_category.png")

sql3 = """SELECT COUNT(*) FROM seller_a_orders WHERE order_value_rs >= 1500 FROM (
SELECT quantity * price_rupees AS order_value_rs FROM seller_a_orders o
JOIN seller_a_products p ON o.product_id = p.product_id)"""
big = con.execute("""WITH big AS (
  SELECT o.quantity * p.price_rupees AS v FROM seller_a_orders o
  JOIN seller_a_products p ON o.product_id = p.product_id)
SELECT COUNT(*) FROM big WHERE v >= 1500""").fetchone()[0]
total = con.execute("SELECT COUNT(*) FROM seller_a_orders").fetchone()[0]
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(["All orders", "Orders ≥ ₹1500"], [total, big], color=["#94a3b8", "#d97706"])
ax.set_ylabel("Order count")
ax.set_title("Seller A: large orders counted in CTE big")
save(fig, "03_big_order_count_cte.png")

fig, ax = plt.subplots(figsize=(9, 3))
ax.text(0.05, 0.7, "Filter: order_date BETWEEN dates", fontsize=11, color="#15803d", weight="bold")
ax.text(0.05, 0.55, "SQLite plan: SEARCH USING INDEX idx_orders_date", fontsize=10)
ax.text(0.05, 0.35, "Filter: strftime('%Y', order_date) = '2026'", fontsize=11, color="#b45309", weight="bold")
ax.text(0.05, 0.2, "SQLite plan: SCAN table (function on column)", fontsize=10)
ax.axis("off")
ax.set_title("Seller A: index used on plain column, skipped when wrapped in strftime")
save(fig, "04_index_plain_vs_function.png")

con.execute("""CREATE VIEW v_order_value AS
SELECT o.order_id, b.city, o.quantity * p.price_rupees AS order_value_rs
FROM seller_a_orders o JOIN seller_a_products p ON o.product_id = p.product_id
LEFT JOIN seller_a_buyers b ON o.buyer_id = b.buyer_id""")
rows5 = con.execute(
    "SELECT order_value_rs FROM v_order_value ORDER BY order_value_rs"
).fetchall()
vals = [r[0] for r in rows5]
fig, ax = plt.subplots(figsize=(9, 4))
ax.hist(vals, bins=20, color="#7c3aed", edgecolor="white")
ax.set_xlabel("Order value rupees")
ax.set_title("Seller A: distribution from view v_order_value")
save(fig, "05_view_order_value_hist.png")

print("wrote 5 PNGs in", HERE)