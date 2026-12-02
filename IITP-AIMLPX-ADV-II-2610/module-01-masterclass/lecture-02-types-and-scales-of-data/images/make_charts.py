"""Draw the lecture charts from data/seller_a_listings.csv (same numbers as the notebook cells).

Run (needs matplotlib): python3 make_charts.py
"""
import csv
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = Path(__file__).parent
with (HERE.parent / "data" / "seller_a_listings.csv").open(newline="", encoding="utf-8") as f:
    ROWS = list(csv.DictReader(f))

BLUE, GREEN, AMBER, RED, PURPLE, GREY = "#2563eb", "#16a34a", "#d97706", "#dc2626", "#7c3aed", "#94a3b8"
DPI = 200


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / name, dpi=DPI)
    plt.close(fig)
    print("saved", name)


def chart_scale_matrix(name):
    # (column, can order, equal gaps, true zero, scale)
    spec = [
        ("category", "no", "no", "no", "nominal"),
        ("colour", "no", "no", "no", "nominal"),
        ("warehouse_pincode", "no", "no", "no", "nominal"),
        ("quality_grade", "yes", "no", "no", "ordinal"),
        ("star_rating", "yes", "no", "no", "ordinal"),
        ("storage_temp_c", "yes", "yes", "no", "interval"),
        ("listed_year", "yes", "yes", "no", "interval"),
        ("price_rupees", "yes", "yes", "yes", "ratio"),
        ("stock_units", "yes", "yes", "yes", "ratio"),
    ]
    scale_col = {"nominal": BLUE, "ordinal": GREEN, "interval": AMBER, "ratio": PURPLE}
    heads = ["Can you order\nthe values?", "Are the gaps\nequal?", "Is zero a real\n'none'?", "Scale"]
    fig, ax = plt.subplots(figsize=(10, 5.6))
    for j, h in enumerate(heads):
        ax.text(j + 0.5, len(spec) + 0.45, h, ha="center", va="center", fontsize=9, fontweight="bold")
    for i, (col, a, b, c, s) in enumerate(spec):
        y = len(spec) - 1 - i
        ax.text(-0.1, y + 0.5, col, ha="right", va="center", fontsize=10, fontweight="bold")
        for j, v in enumerate([a, b, c]):
            ax.add_patch(Rectangle((j + 0.04, y + 0.06), 0.92, 0.88, color="#bbf7d0" if v == "yes" else "#fecaca"))
            ax.text(j + 0.5, y + 0.5, v, ha="center", va="center", fontsize=10)
        ax.add_patch(Rectangle((3.04, y + 0.06), 0.92, 0.88, color=scale_col[s]))
        ax.text(3.5, y + 0.5, s, ha="center", va="center", fontsize=10, color="white", fontweight="bold")
    ax.set_xlim(-2.2, 4)
    ax.set_ylim(-0.1, len(spec) + 0.9)
    ax.axis("off")
    ax.set_title("Nine columns of the listing sheet and the three questions that give their scale", fontsize=11)
    save(fig, name)


def chart_unique_counts(name):
    cols = list(ROWS[0])
    uniq = {c: len({r[c] for r in ROWS}) for c in cols}
    order = sorted(cols, key=lambda c: uniq[c])

    def bucket(c):
        share = uniq[c] / len(ROWS)
        return GREY if share >= 0.9 else (BLUE if uniq[c] <= 10 else AMBER)

    fig, ax = plt.subplots(figsize=(9, 5.4))
    ax.barh(order, [uniq[c] for c in order], color=[bucket(c) for c in order])
    for i, c in enumerate(order):
        ax.text(uniq[c] + 1.5, i, str(uniq[c]), va="center", fontweight="bold", fontsize=9)
    ax.axvline(len(ROWS), color=RED, linestyle="--")
    ax.text(len(ROWS) - 1.5, 0.2, "120 rows", color=RED, ha="right", fontsize=9)
    ax.set_xlim(0, 135)
    ax.set_xlabel("unique values in the column")
    ax.set_title("Unique values per column: grey = identifier or text, blue = few labels, amber = measured numbers", fontsize=10)
    save(fig, name)


def chart_summary_fit(name):
    cats = Counter(r["category"] for r in ROWS).most_common()
    pins = [int(r["warehouse_pincode"]) for r in ROWS]
    mean_pin = sum(pins) / len(pins)
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1.1, 1.2, 1]})
    a1.bar([c for c, _ in cats], [n for _, n in cats], color=[BLUE] + [GREY] * 5)
    for i, (c, n) in enumerate(cats):
        a1.text(i, n + 0.6, str(n), ha="center", fontweight="bold", fontsize=9)
    a1.set_ylim(0, 36)
    a1.set_title("Nominal: most common is valid\n(kurta, 30 listings)", fontsize=10)
    a1.tick_params(axis="x", labelrotation=45)
    codes = sorted(set(pins))
    a2.scatter(codes, [0] * len(codes), color=BLUE, s=60, zorder=3)
    a2.axvline(mean_pin, color=RED, linewidth=2)
    a2.text(mean_pin, 0.3, f"average\n{mean_pin:,.1f}", color=RED, ha="center", fontweight="bold", fontsize=9)
    a2.set_ylim(-0.6, 1.0)
    a2.set_yticks([])
    a2.set_xlim(90000, 720000)
    a2.set_title("Nominal: the average pincode\nis not one of the 8 pincodes", fontsize=10)
    a2.tick_params(axis="x", labelsize=8)
    labels = ["15 °C", "30 °C", "59 °F", "86 °F"]
    vals = [15, 30, 59, 86]
    a3.bar(labels, vals, color=[AMBER, AMBER, PURPLE, PURPLE])
    for i, v in enumerate(vals):
        a3.text(i, v + 2, str(v), ha="center", fontweight="bold", fontsize=9)
    a3.set_ylim(0, 105)
    a3.set_title("Interval: 30 vs 15 is 2.00 in °C\nbut 86 vs 59 is 1.46 in °F", fontsize=10)
    save(fig, name)


def chart_line_orders(name):
    counts = Counter(r["category"] for r in ROWS)
    alpha = sorted(counts)
    by_count = [c for c, _ in counts.most_common()]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.6), sharey=True)
    for ax, order, title in ((a1, alpha, "Categories in alphabetical order"), (a2, by_count, "Categories from most to fewest")):
        ys = [counts[c] for c in order]
        ax.plot(order, ys, marker="o", color=RED, linewidth=2)
        for i, y in enumerate(ys):
            ax.text(i, y + 1.2, str(y), ha="center", fontsize=9, fontweight="bold")
        ax.set_ylim(0, 36)
        ax.set_title(title, fontsize=10)
        ax.tick_params(axis="x", labelrotation=30)
    a1.set_ylabel("listings")
    fig.suptitle("The same six counts joined by a line tell two different stories", fontsize=11)
    save(fig, name)


def chart_pincode_axis(name):
    counts = Counter(int(r["warehouse_pincode"]) for r in ROWS)
    codes = sorted(counts)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 6.2))
    a1.bar(codes, [counts[c] for c in codes], width=9000, color=RED)
    a1.set_title("Pincode used as a number axis: bars sit at the pincode values", fontsize=10)
    a1.set_xlim(80000, 730000)
    a1.set_ylabel("listings")
    a1.tick_params(axis="x", labelsize=8)
    a2.bar([str(c) for c in codes], [counts[c] for c in codes], color=BLUE)
    for i, c in enumerate(codes):
        a2.text(i, counts[c] + 0.4, str(counts[c]), ha="center", fontweight="bold", fontsize=9)
    a2.set_title("Pincode used as a label: equal spacing, no distance implied", fontsize=10)
    a2.set_ylabel("listings")
    a2.set_ylim(0, max(counts.values()) + 4)
    a2.tick_params(axis="x", labelsize=8)
    save(fig, name)


def chart_column_kinds(name):
    groups = [
        ("Identifier", ["listing_id"], GREY),
        ("Free text", ["seller_note"], "#475569"),
        ("Nominal", ["category", "colour", "warehouse_pincode"], BLUE),
        ("Ordinal", ["quality_grade", "star_rating"], GREEN),
        ("Interval", ["storage_temp_c", "listed_year"], AMBER),
        ("Ratio", ["price_rupees", "stock_units"], PURPLE),
    ]
    fig, ax = plt.subplots(figsize=(10, 4.8))
    x = 0
    for title, cols, color in groups:
        ax.add_patch(Rectangle((x, 3.2), 1.6, 0.7, color=color))
        ax.text(x + 0.8, 3.55, title, ha="center", va="center", color="white", fontweight="bold", fontsize=10)
        for k, c in enumerate(cols):
            ax.add_patch(Rectangle((x, 2.4 - k * 0.8), 1.6, 0.7, facecolor="white", edgecolor=color, linewidth=2))
            ax.text(x + 0.8, 2.75 - k * 0.8, c, ha="center", va="center", fontsize=8)
        x += 1.75
    ax.set_xlim(-0.1, x)
    ax.set_ylim(0.6, 4.2)
    ax.axis("off")
    ax.set_title("The 11 columns of Seller A's listing sheet, sorted by what they really are", fontsize=11)
    save(fig, name)


if __name__ == "__main__":
    chart_scale_matrix("01_three_questions_scale_matrix.png")
    chart_unique_counts("02_unique_values_per_column.png")
    chart_summary_fit("03_summary_fits_the_scale.png")
    chart_line_orders("04_line_through_categories.png")
    chart_pincode_axis("05_pincode_as_axis_or_label.png")
    chart_column_kinds("06_columns_by_kind.png")
