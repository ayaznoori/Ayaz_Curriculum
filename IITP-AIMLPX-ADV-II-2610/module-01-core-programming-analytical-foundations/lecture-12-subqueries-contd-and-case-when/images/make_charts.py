"""Draw the lecture charts from the same SQLite queries used in lecture-script.md.

Run (needs matplotlib): python3 make_charts.py
"""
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


def chart_kurtas_vs_average(name):
    kurtas = con.execute(
        "SELECT title, price_rupees FROM seller_a_products WHERE category = 'kurta' ORDER BY price_rupees DESC, product_id"
    ).fetchall()
    avg = rows("t1_avg_check")[0][0]
    above = {r[1] for r in rows("t1_above_avg")}  # titles
    fig, ax = plt.subplots(figsize=(10, 5))
    labels = [k[0].replace(" Kurta", "\nKurta", 1).replace("Festival ", "Festival\n") if " " in k[0] else k[0] for k in kurtas]
    ax.bar(range(len(kurtas)), [k[1] for k in kurtas], color=[GREEN if k[0] in above else GREY for k in kurtas])
    ax.axhline(avg, color=RED, linestyle="--", linewidth=2)
    ax.text(len(kurtas) - 0.5, avg + 30, f"average of all 30 products: ₹{avg}", ha="right", color=RED, fontweight="bold")
    for i, k in enumerate(kurtas):
        ax.text(i, k[1] + 25, f"₹{k[1]}", ha="center", fontsize=9)
    ax.set_xticks(range(len(kurtas)))
    ax.set_xticklabels([k[0].replace(" ", "\n", 1) for k in kurtas], fontsize=8)
    ax.set_ylim(0, 2000)
    ax.set_ylabel("price in rupees")
    ax.set_title(f"{len(above)} of 7 kurtas (green) cost more than the average product price")
    save(fig, name)


def chart_buckets(name):
    data = rows("t2_case_counts")
    colors = {"small": GREEN, "medium": AMBER, "large": RED}
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar([d[0] for d in data], [d[1] for d in data], color=[colors[d[0]] for d in data])
    for i, d in enumerate(data):
        ax.text(i, d[1] + 1, str(d[1]), ha="center", fontweight="bold")
    ax.set_ylim(0, 65)
    ax.set_ylabel("orders")
    ax.set_title(f"CASE WHEN buckets for {sum(d[1] for d in data)} listed orders (small < 1000, medium < 3000, large 3000 or more)")
    ax.title.set_fontsize(10)
    save(fig, name)


def chart_null_and_nullif(name):
    t = rows("t3_null_split")[0]
    n = rows("t3_nullif")[0]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 5))
    labels = ["over ₹100", "₹100 or less", "no coupon\n(NULL)"]
    vals = [t[1], t[2], t[3]]
    a1.bar(labels, vals, color=[BLUE, GREEN, GREY])
    for i, v in enumerate(vals):
        a1.text(i, v + 1, str(v), ha="center", fontweight="bold")
    a1.set_ylim(0, 90)
    a1.set_title(f"Discount_rs on {t[0]} orders: {t[1]} + {t[2]} + {t[3]}", fontsize=10)
    a1.set_ylabel("orders")
    a2.bar(["with 0 kept", "0 turned to NULL\n(NULLIF)"], [n[0], n[1]], color=[RED, GREEN])
    for i, v in enumerate([n[0], n[1]]):
        a2.text(i, v + 0.08, str(v), ha="center", fontweight="bold")
    a2.set_ylim(0, 5)
    a2.set_ylabel("average delivery days")
    a2.set_title(f"Average delivery days (counted: {n[2]} rows vs {n[3]} rows)", fontsize=10)
    save(fig, name)


def chart_march_by_city(name):
    data = rows("t4_combined")
    total = rows("t4_total_right")[0]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar([d[0] for d in data], [d[2] for d in data], color=BLUE)
    for i, d in enumerate(data):
        ax.text(i, d[2] + 80, f"₹{d[2]:,}\n({d[1]} orders)", ha="center", fontsize=9)
    ax.set_ylim(0, 6200)
    ax.set_ylabel("net rupees after coupons")
    ax.set_title(f"March 2026 kurta net revenue by city: {total[0]} orders, ₹{total[1]:,}")
    save(fig, name)


def chart_bug_totals(name):
    right = rows("t4_total_right")[0]
    bugs = [("right query", right[1], GREEN), ("OR instead of AND", rows("t4_bug_filter")[0][1], RED),
            ("price without quantity", rows("t4_bug_column")[0][1], RED), ("MAX instead of SUM", rows("t4_bug_aggregate")[0][1], RED)]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar([b[0] for b in bugs], [b[1] for b in bugs], color=[b[2] for b in bugs])
    for i, b in enumerate(bugs):
        ax.text(i, b[1] + 1500, f"₹{b[1]:,}", ha="center", fontweight="bold")
    ax.set_ylim(0, 100000)
    ax.set_ylabel("net_rs shown by the query")
    ax.set_title("Four queries that all run: only the first answers the March kurta question")
    save(fig, name)


def chart_close(name):
    data = rows("close_report")
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar([d[0] for d in data], [d[3] for d in data], color=PURPLE)
    for i, d in enumerate(data):
        ax.text(i, d[3] + 400, f"₹{d[3]:,}", ha="center", fontsize=9, fontweight="bold")
        ax.text(i, d[3] / 2, f"{d[1]} orders\n{d[2]} with\ncoupon", ha="center", va="center", color="white", fontsize=8)
    ax.set_ylim(0, 30000)
    ax.set_ylabel("net rupees after coupons")
    ax.set_title(f"Orders worth at least the average product price: {sum(d[1] for d in data)} orders, ₹{sum(d[3] for d in data):,} net")
    ax.title.set_fontsize(11)
    save(fig, name)


if __name__ == "__main__":
    chart_kurtas_vs_average("01_kurtas_vs_average_price.png")
    chart_buckets("02_order_size_buckets.png")
    chart_null_and_nullif("03_discount_nulls_and_delivery_average.png")
    chart_march_by_city("04_march_kurta_net_by_city.png")
    chart_bug_totals("05_four_queries_that_run.png")
    chart_close("06_big_orders_net_by_city.png")
