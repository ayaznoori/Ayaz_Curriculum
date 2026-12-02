#!/usr/bin/env python3
"""Draw the five lecture charts from the same tables the SQL runs on (mentor tool, not for learners)."""
import sqlite3
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
BLUE, GREEN, AMBER, PURPLE, RED, GREY = "#2563eb", "#16a34a", "#d97706", "#7c3aed", "#dc2626", "#94a3b8"
db = sqlite3.connect(":memory:")
db.executescript((HERE.parent / "data" / "shop_a_orders_parcels.sql").read_text(encoding="utf-8"))
rows = lambda s: db.execute(s).fetchall()
one = lambda s: db.execute(s).fetchone()[0]


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / name, dpi=200)
    plt.close(fig)


# 1 exchange amount change
ex = rows("SELECT e.order_id, e.amount_rupees - o.amount_rupees FROM shop_a_orders e "
          "JOIN shop_a_orders o ON o.order_id = e.replaces_order_id ORDER BY e.order_id")
assert len(ex) == 10 and sum(1 for _, d in ex if d > 0) == 4
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar([f"#{i}" for i, _ in ex], [d for _, d in ex], color=[GREEN if d > 0 else RED for _, d in ex])
for b, (_, d) in zip(bars, ex):
    ax.text(b.get_x() + b.get_width() / 2, d + (40 if d > 0 else -40), f"{d:+,}", ha="center",
            va="bottom" if d > 0 else "top", fontsize=10, fontweight="bold")
ax.axhline(0, color="black", linewidth=0.8)
ax.set_ylim(-1200, 800)
ax.set_xlabel("Exchange order id")
ax.set_ylabel("New amount minus old amount (rupees)")
ax.set_title("Seller A SHOP-A: change in amount for the 10 exchange orders")
save(fig, "01_exchange_amount_change.png")

# 2 listing grid 8 kurtas x 4 sizes
kurtas = [r[0] for r in rows("SELECT title FROM shop_a_catalog WHERE category='kurta' ORDER BY product_id")]
sizes = [r[0] for r in rows("SELECT size_code FROM shop_a_sizes ORDER BY size_id")]
assert (len(kurtas), len(sizes)) == (8, 4)
fig, ax = plt.subplots(figsize=(9, 5.2))
for i, _ in enumerate(kurtas):
    for j, _ in enumerate(sizes):
        ax.scatter(j, i, s=330, color=BLUE)
ax.set_xticks(range(4), sizes)
ax.set_yticks(range(8), kurtas)
ax.invert_yaxis()
ax.set_xlim(-0.6, 3.6)
ax.set_xlabel("Size (4 sizes)")
ax.set_title("CROSS JOIN: 8 kurtas x 4 sizes = 32 listing lines")
save(fig, "02_listing_grid.png")

# 3 first ten orders vs average
avg = round(one("SELECT AVG(amount_rupees) FROM shop_a_orders"), 2)
first = rows("SELECT order_id, amount_rupees FROM shop_a_orders WHERE order_id <= 10 ORDER BY order_id")
assert avg == 1065.42
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar([str(i) for i, _ in first], [a for _, a in first], color=BLUE)
for b, (_, a) in zip(bars, first):
    ax.text(b.get_x() + b.get_width() / 2, a + 60, f"{a:,}", ha="center", fontsize=10)
ax.axhline(avg, color=RED, linestyle="--")
ax.text(9.45, avg + 90, f"shop average {avg:,.2f}", color=RED, ha="right", fontsize=11)
ax.set_ylim(0, 5600)
ax.set_xlabel("Order id")
ax.set_ylabel("Order amount (rupees)")
ax.set_title("Seller A SHOP-A: the first ten orders against the average of all 120")
save(fig, "03_orders_vs_average.png")

# 4 orders by parcel count
by = rows("SELECT n, COUNT(*) FROM (SELECT COUNT(*) AS n FROM shop_a_parcels GROUP BY order_id) GROUP BY n ORDER BY n")
assert by == [(1, 94), (2, 22), (3, 4)]
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(["1 parcel", "2 parcels", "3 parcels"], [c for _, c in by], color=[GREEN, AMBER, RED])
for b, (n, c) in zip(bars, by):
    ax.text(b.get_x() + b.get_width() / 2, c + 2, f"{c} orders\n= {n * c} rows", ha="center", fontsize=11, fontweight="bold")
ax.set_ylim(0, 115)
ax.set_ylabel("Orders")
ax.set_title("Fan-out: 120 orders become 94 + 44 + 12 = 150 rows after the join")
save(fig, "04_rows_by_parcels.png")

# 5 totals
true_t = one("SELECT SUM(amount_rupees) FROM shop_a_orders")
join_t = one("SELECT SUM(o.amount_rupees) FROM shop_a_orders o JOIN shop_a_parcels p ON p.order_id = o.order_id")
dist_t = one("SELECT SUM(DISTINCT o.amount_rupees) FROM shop_a_orders o JOIN shop_a_parcels p ON p.order_id = o.order_id")
assert (true_t, join_t, dist_t) == (127850, 157396, 52923)
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(["Order table alone\n(true total)", "Joined to parcels,\nthen SUM", "Joined, then\nSUM(DISTINCT)"],
              [true_t, join_t, dist_t], color=[GREEN, RED, AMBER])
for b, v in zip(bars, [true_t, join_t, dist_t]):
    ax.text(b.get_x() + b.get_width() / 2, v + 3000, f"₹{v:,}", ha="center", fontsize=12, fontweight="bold")
ax.set_ylim(0, 185000)
ax.set_ylabel("Total of order amounts (rupees)")
ax.set_title("Seller A SHOP-A: three ways to add up the same 120 orders")
save(fig, "05_total_comparison.png")
print("charts written")
