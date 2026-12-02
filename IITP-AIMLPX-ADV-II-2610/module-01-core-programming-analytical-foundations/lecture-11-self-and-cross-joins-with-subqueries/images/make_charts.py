"""Draw the lecture charts from the same SQLite queries used in lecture-script.md.

Run (needs matplotlib): python3 make_charts.py
"""
import sqlite3
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
DATA = HERE.parent / "data"
sys.path.insert(0, str(DATA))
from run_lecture_queries import QUERIES, connect  # noqa: E402

BLUE, GREEN, AMBER, RED, PURPLE, GREY = "#2563eb", "#16a34a", "#d97706", "#dc2626", "#7c3aed", "#94a3b8"
DPI = 200
con = connect()


def rows(name):
    return con.execute(QUERIES[name]).fetchall()


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / name, dpi=DPI)
    plt.close(fig)
    print("saved", name)


def chart_referrals(name):
    data = con.execute(
        "SELECT r.buyer_name, COUNT(*) AS referred FROM seller_a_buyers AS b "
        "INNER JOIN seller_a_buyers AS r ON b.referred_by_buyer_id = r.buyer_id "
        "GROUP BY r.buyer_id, r.buyer_name ORDER BY referred DESC, r.buyer_id"
    ).fetchall()
    total = sum(d[1] for d in data)
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.barh([d[0] for d in data][::-1], [d[1] for d in data][::-1], color=BLUE)
    for i, d in enumerate(data[::-1]):
        ax.text(d[1] + 0.05, i, str(d[1]), va="center", fontweight="bold")
    ax.set_xlabel("buyers they referred")
    ax.set_xlim(0, 5)
    ax.set_title(f"Self join: {total} of 36 buyers have a referrer, and {len(data)} buyers did the referring")
    save(fig, name)


def chart_label_grid(name):
    kurtas = [r[0] for r in con.execute(
        "SELECT title FROM seller_a_products WHERE category = 'kurta' ORDER BY product_id").fetchall()]
    sizes = [r[0] for r in con.execute("SELECT size_label FROM seller_a_sizes ORDER BY size_id").fetchall()]
    n = rows("t2_cross_count")[0][0]
    fig, ax = plt.subplots(figsize=(9, 5.2))
    for i, k in enumerate(kurtas):
        for j, s in enumerate(sizes):
            ax.add_patch(plt.Rectangle((j, len(kurtas) - 1 - i), 0.92, 0.82, color=GREEN))
            ax.text(j + 0.46, len(kurtas) - 1 - i + 0.41, s, ha="center", va="center", color="white", fontweight="bold")
    ax.set_yticks([len(kurtas) - 1 - i + 0.41 for i in range(len(kurtas))])
    ax.set_yticklabels(kurtas)
    ax.set_xticks([])
    ax.set_xlim(-0.05, len(sizes))
    ax.set_ylim(-0.1, len(kurtas))
    ax.set_title(f"CROSS JOIN: {len(kurtas)} kurtas x {len(sizes)} sizes = {n} label rows")
    for sp in ax.spines.values():
        sp.set_visible(False)
    save(fig, name)


def chart_category_max(name):
    data = rows("t3_category_max")
    labels = [d[0].replace(" ", "\n", 1) for d in data]
    fig, ax = plt.subplots(figsize=(10, 5))
    x = range(len(data))
    ax.bar(x, [d[2] for d in data], color=BLUE, label="price_rupees")
    ax.scatter(x, [d[3] for d in data], color=RED, marker="_", s=2200, linewidths=3)
    for i, d in enumerate(data):
        ax.text(i, d[2] / 2, f"₹{d[2]}", ha="center", color="white", fontweight="bold")
        ax.text(i, d[3] + 40, f"₹{d[3]}", ha="center", color=RED, fontsize=9)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylim(0, 2100)
    ax.set_ylabel("rupees")
    ax.set_title("Each product row carries the highest price in its own category")
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=BLUE, label="price_rupees"),
                       Line2D([0], [0], color=RED, lw=3, label="category_max (scalar subquery)")],
              loc="upper right", fontsize=9)
    save(fig, name)


def chart_fanout(name):
    base = rows("t4_base_total")[0]
    fan = rows("t4_fanout_total")[0]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 5))
    a1.bar(["orders + products", "+ parcels join"], [base[0], fan[0]], color=[GREEN, RED])
    for i, v in enumerate([base[0], fan[0]]):
        a1.text(i, v + 2, str(v), ha="center", fontweight="bold")
    a1.set_ylim(0, 165)
    a1.set_title(f"Rows returned (real orders: {base[1]})")
    a2.bar(["orders + products", "+ parcels join"], [base[2], fan[2]], color=[GREEN, RED])
    for i, v in enumerate([base[2], fan[2]]):
        a2.text(i, v + 3000, f"₹{v:,}", ha="center", fontweight="bold")
    a2.set_ylim(0, 230000)
    a2.set_title("Revenue (SUM of quantity x price)")
    save(fig, name)


def chart_march(name):
    wrong = rows("t4_left_wrong")[0]
    right = rows("t4_left_right")[0]
    zero = rows("t4_left_zero")
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(["Filter in WHERE", "Filter in ON"], [wrong[0], right[0]], color=[RED, GREEN])
    for i, v in enumerate([wrong[0], right[0]]):
        ax.text(i, v + 0.5, str(v), ha="center", fontweight="bold")
    ax.axhline(30, color=GREY, linestyle="--")
    ax.text(1.45, 30.5, "30 listed products", ha="right", color=GREY)
    ax.set_ylim(0, 36)
    ax.set_ylabel("products in the March report")
    ax.set_title(f"A LEFT JOIN turned inner loses {right[0] - wrong[0]} products; {wrong[1]} March orders stay the same")
    save(fig, name)


def chart_outcome(name):
    labels = rows("t2_no_on")[0][0], rows("t2_cross_count")[0][0]
    base = rows("t4_base_total")[0]
    fan = rows("t4_fanout_total")[0]
    wrong = rows("t4_left_wrong")[0][0]
    right = rows("t4_left_right")[0][0]
    fig, axes = plt.subplots(1, 3, figsize=(11, 4.6))
    panels = [
        ("Rows returned", ["products JOIN orders\nno ON (30 x 120)", "CROSS JOIN\nkurtas x sizes (7 x 4)"], list(labels), 4200, lambda v: f"{v:,}"),
        ("Revenue (₹)", ["parcels joined", "one row\nper order"], [fan[2], base[2]], 235000, lambda v: f"{v:,}"),
        ("Products in March report", ["filter in WHERE", "filter in ON"], [wrong, right], 36, str),
    ]
    for ax, (title, names, vals, top, fmt) in zip(axes, panels):
        ax.bar(names, vals, color=[RED, GREEN])
        for i, v in enumerate(vals):
            ax.text(i, v + top * 0.015, fmt(v), ha="center", fontweight="bold")
        ax.set_ylim(0, top)
        ax.set_title(title, fontsize=10)
        ax.tick_params(axis="x", labelsize=8)
    save(fig, name)


if __name__ == "__main__":
    chart_referrals("01_referrals_per_buyer.png")
    chart_label_grid("02_kurta_size_label_grid.png")
    chart_category_max("03_price_vs_category_max.png")
    chart_fanout("04_fan_out_rows_and_revenue.png")
    chart_march("05_march_products_where_vs_on.png")
    chart_outcome("06_wrong_vs_right_reports.png")
