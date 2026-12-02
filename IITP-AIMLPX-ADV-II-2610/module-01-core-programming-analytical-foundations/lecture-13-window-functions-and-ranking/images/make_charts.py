"""Draw the lecture charts from the same SQLite queries used in lecture-script.md.

Run (needs matplotlib): python3 make_charts.py
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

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


def chart_group_vs_over(name):
    g = rows("t1_group_two")
    o = rows("t1_over_two")
    colors = {"Ahmedabad": BLUE, "Chennai": GREEN}
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 5), gridspec_kw={"width_ratios": [1, 2.4]})
    a1.bar([r[0] for r in g], [r[2] for r in g], color=[colors[r[0]] for r in g])
    for i, r in enumerate(g):
        a1.text(i, r[2] + 300, f"₹{r[2]:,}", ha="center", fontweight="bold")
    a1.set_ylim(0, 21000)
    a1.set_title(f"GROUP BY: {len(g)} rows", fontsize=11)
    a1.set_ylabel("rupees")
    a2.bar(range(len(o)), [r[2] for r in o], color=[colors[r[1]] for r in o])
    a2.set_xticks(range(len(o)))
    a2.set_xticklabels([str(r[0]) for r in o], rotation=90, fontsize=8)
    a2.set_ylim(0, 5000)
    a2.set_ylabel("order_value_rs")
    a2.set_title(f"OVER: {len(o)} rows, each carrying its city total", fontsize=11)
    for city, c in colors.items():
        idx = [i for i, r in enumerate(o) if r[1] == city]
        total = [r[3] for r in o if r[1] == city][0]
        a2.text((idx[0] + idx[-1]) / 2, 4300, f"{city}\ncity_total ₹{total:,}", ha="center", color=c, fontweight="bold", fontsize=9)
    save(fig, name)


def chart_share(name):
    data = sorted(rows("t1_share"), key=lambda r: -r[3])
    total = data[0][2]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar([str(r[0]) for r in data], [r[3] for r in data], color=BLUE)
    for i, r in enumerate(data):
        ax.text(i, r[3] + 0.6, f"{r[3]}%", ha="center", fontweight="bold")
    ax.set_xlabel("order_id (Ahmedabad)")
    ax.set_ylabel("percent of city total")
    ax.set_ylim(0, 36)
    ax.set_title(f"Each Ahmedabad order as a share of the city total of ₹{total:,}")
    save(fig, name)


def chart_bag_ranks(name):
    data = rows("t3_ties_bag")
    n = len(data)
    fig, ax = plt.subplots(figsize=(11, 4.6))
    labels = ["order_value_rs", "ROW_NUMBER", "RANK", "DENSE_RANK"]
    ties = {r[1] for r in data if sum(1 for x in data if x[1] == r[1]) > 1}
    for j, r in enumerate(data):
        ax.text(j + 0.5, 4.35, f"order {r[0]}", ha="center", va="center", fontsize=8, fontweight="bold")
        for i, v in enumerate([r[1], r[2], r[3], r[4]]):
            tied = r[1] in ties
            color = AMBER if tied else "#e2e8f0"
            ax.add_patch(Rectangle((j, 3 - i), 0.94, 0.9, color=color))
            ax.text(j + 0.47, 3 - i + 0.45, str(v), ha="center", va="center", fontsize=11, fontweight="bold")
    for i, lab in enumerate(labels):
        ax.text(-0.15, 3 - i + 0.45, lab, ha="right", va="center", fontsize=10, fontweight="bold")
    ax.set_xlim(-0.2, n)
    ax.set_ylim(-0.1, 4.7)
    ax.axis("off")
    ax.set_title("Nine bag orders: amber cells are tied values, and each function numbers them differently", fontsize=11)
    save(fig, name)


def chart_top2(name):
    rn = {r[0]: r[1] for r in rows("t3_top2_rank_counts")}
    cats = list(rn)
    fig, ax = plt.subplots(figsize=(9, 5))
    x = range(len(cats))
    w = 0.38
    ax.bar([i - w / 2 for i in x], [2] * len(cats), w, color=BLUE, label=f"ROW_NUMBER <= 2 ({2 * len(cats)} rows)")
    ax.bar([i + w / 2 for i in x], [rn[c] for c in cats], w, color=AMBER, label=f"RANK <= 2 ({sum(rn.values())} rows)")
    for i, c in enumerate(cats):
        ax.text(i - w / 2, 2.08, "2", ha="center", fontweight="bold")
        ax.text(i + w / 2, rn[c] + 0.08, str(rn[c]), ha="center", fontweight="bold")
    ax.set_xticks(list(x))
    ax.set_xticklabels(cats)
    ax.set_ylim(0, 6.2)
    ax.set_ylabel("rows kept")
    ax.set_title("Top 2 per category: RANK keeps every tied row")
    ax.legend(loc="upper left", fontsize=9)
    save(fig, name)


def chart_wrong_right(name):
    wrong = rows("t4_wrong_total")
    right = rows("t4_fixed_total")
    ids = [str(r[0]) + "\n" + r[1] for r in wrong]
    fig, ax = plt.subplots(figsize=(10, 5))
    x = range(len(wrong))
    w = 0.38
    ax.bar([i - w / 2 for i in x], [r[3] for r in wrong], w, color=RED, label="OVER () : no PARTITION BY")
    ax.bar([i + w / 2 for i in x], [r[3] for r in right], w, color=GREEN, label="OVER (PARTITION BY category)")
    for i in x:
        ax.text(i - w / 2, wrong[i][3] + 2500, f"{wrong[i][3]:,}", ha="center", fontsize=8, fontweight="bold")
        ax.text(i + w / 2, right[i][3] + 2500, f"{right[i][3]:,}", ha="center", fontsize=8, fontweight="bold")
    ax.set_xticks(list(x))
    ax.set_xticklabels(ids)
    ax.set_ylim(0, 175000)
    ax.set_ylabel("category_total (rupees)")
    ax.set_title("Orders 1001 to 1005: the same total on every row against the real category total")
    ax.legend(loc="upper right", fontsize=9)
    save(fig, name)


def chart_close(name):
    data = rows("close_report")
    colors = {"bag": BLUE, "dupatta": GREEN, "jeans": AMBER, "kurta": PURPLE, "shoes": RED, "top": GREY}
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.bar(range(len(data)), [r[2] for r in data], color=[colors[r[0]] for r in data])
    for i, r in enumerate(data):
        ax.text(i, r[2] + 60, f"₹{r[2]:,}\n{r[4]}%", ha="center", fontsize=8, fontweight="bold")
    ax.set_xticks(range(len(data)))
    ax.set_xticklabels([f"{r[0]}\n#{r[3]} ({r[1]})" for r in data], fontsize=8)
    ax.set_ylim(0, 4800)
    ax.set_ylabel("order_value_rs")
    ax.set_title("Top 2 orders in each category, with each order's share of its category total")
    save(fig, name)


if __name__ == "__main__":
    chart_group_vs_over("01_group_by_vs_over.png")
    chart_share("02_share_of_ahmedabad_total.png")
    chart_bag_ranks("03_bag_rank_functions.png")
    chart_top2("04_top2_row_number_vs_rank.png")
    chart_wrong_right("05_wrong_vs_right_category_total.png")
    chart_close("06_top2_share_by_category.png")
