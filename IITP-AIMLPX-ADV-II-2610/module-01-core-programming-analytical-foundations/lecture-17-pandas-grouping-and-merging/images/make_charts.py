#!/usr/bin/env python3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
ORD = ROOT / "data" / "seller_a_orders_small.csv"
PROD = ROOT / "data" / "seller_a_products_small.csv"
OUT = Path(__file__).resolve().parent


def main():
    orders = pd.read_csv(ORD)
    by_city = orders.groupby("city")["quantity"].sum().sort_values(ascending=False)
    plt.figure(figsize=(9, 4), dpi=200)
    plt.bar(by_city.index.astype(str), by_city.values, color="#2563eb")
    plt.title("Quantity sold by city after groupby (SHOP-A orders)")
    plt.xlabel("City")
    plt.ylabel("Total quantity")
    plt.tight_layout()
    plt.savefig(OUT / "01_city_quantity_totals.png")
    plt.close()

    agg = orders.groupby("city").agg(total_qty=("quantity", "sum"), orders=("order_id", "count"))
    fig, ax = plt.subplots(figsize=(9, 4), dpi=200)
    ax.bar(agg.index.astype(str), agg["total_qty"], label="total_qty", color="#16a34a")
    ax.set_ylabel("Total quantity")
    ax.set_xlabel("City")
    ax2 = ax.twinx()
    ax2.plot(agg.index.astype(str), agg["orders"], color="#dc2626", marker="o", label="orders")
    ax2.set_ylabel("Order count")
    plt.title("Sum and count per city from groupby.agg")
    fig.tight_layout()
    plt.savefig(OUT / "02_city_agg_metrics.png")
    plt.close()

    products = pd.read_csv(PROD)
    inner = orders.merge(products, on="product_id", how="inner")
    left = orders.merge(products, on="product_id", how="left")
    plt.figure(figsize=(6, 4), dpi=200)
    plt.bar(["inner merge", "left merge"], [len(inner), len(left)], color=["#d97706", "#2563eb"])
    plt.title("Row counts after attaching products to orders")
    plt.ylabel("Rows")
    plt.tight_layout()
    plt.savefig(OUT / "03_merge_row_counts.png")
    plt.close()

    wide = left.pivot_table(
        index="city", columns="category", values="quantity", aggfunc="sum", fill_value=0
    )
    plt.figure(figsize=(9, 4), dpi=200)
    im = plt.imshow(wide.values, aspect="auto", cmap="Blues")
    plt.xticks(range(len(wide.columns)), wide.columns.astype(str))
    plt.yticks(range(len(wide.index)), wide.index.astype(str))
    plt.colorbar(im, label="Quantity sum")
    plt.title("pivot_table: quantity by city and category")
    plt.tight_layout()
    plt.savefig(OUT / "04_pivot_heatmap.png")
    plt.close()

    before_wrong = {"Mumbai": 184, "Pune": 70, "Delhi": 61}
    after_ok = by_city.to_dict()
    cities = list(after_ok.keys())
    x = range(len(cities))
    w = 0.35
    plt.figure(figsize=(9, 4), dpi=200)
    plt.bar([i - w / 2 for i in x], [before_wrong[c] for c in cities], width=w, label="Before fix", color="#dc2626")
    plt.bar([i + w / 2 for i in x], [after_ok[c] for c in cities], width=w, label="After groupby", color="#16a34a")
    plt.xticks(list(x), cities)
    plt.ylabel("Units on slide")
    plt.title("Before/after: Mumbai was double-counted in Excel")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / "05_before_after_mumbai.png")
    plt.close()
    print("wrote 5 charts to", OUT)


if __name__ == "__main__":
    main()