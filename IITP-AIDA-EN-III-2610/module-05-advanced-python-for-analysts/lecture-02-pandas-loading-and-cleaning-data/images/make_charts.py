#!/usr/bin/env python3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "seller_a_listings.csv"
OUT = Path(__file__).resolve().parent


def main():
    df = pd.read_csv(DATA, index_col="listing_id")
    cats = df["category"].value_counts().sort_index()
    plt.figure(figsize=(9, 4), dpi=200)
    plt.bar(cats.index.astype(str), cats.values, color="#2563eb")
    plt.title("SHOP-A listings by category (120 rows, invented for teaching)")
    plt.xlabel("Category")
    plt.ylabel("Listing count")
    plt.tight_layout()
    plt.savefig(OUT / "01_category_counts.png")
    plt.close()

    prices = pd.to_numeric(df["price_rupees"], errors="coerce")
    plt.figure(figsize=(9, 4), dpi=200)
    plt.hist(prices.dropna(), bins=10, color="#16a34a", edgecolor="white")
    plt.title("Price distribution after blanks coerced away from the plot")
    plt.xlabel("Price in rupees")
    plt.ylabel("Listing count")
    plt.tight_layout()
    plt.savefig(OUT / "02_price_histogram.png")
    plt.close()

    before = len(df)
    cleaned = df.dropna(subset=["title", "price_rupees"])
    after = len(cleaned)
    plt.figure(figsize=(6, 4), dpi=200)
    plt.bar(["Before dropna", "After dropna"], [before, after], color=["#dc2626", "#16a34a"])
    plt.title("Row count before and after dropping blank prices")
    plt.ylabel("Rows")
    plt.tight_layout()
    plt.savefig(OUT / "03_row_count_before_after.png")
    plt.close()

    df2 = df.copy()
    df2["price_rupees"] = pd.to_numeric(df2["price_rupees"], errors="coerce")
    kurta_hi = ((df2["category"] == "kurta") & (df2["price_rupees"] >= 500)).sum()
    kurta_all = (df2["category"] == "kurta").sum()
    plt.figure(figsize=(6, 4), dpi=200)
    plt.bar(["All kurtas", "Kurta price >= 500"], [kurta_all, kurta_hi], color="#d97706")
    plt.title("Filter kurtas after numeric prices")
    plt.ylabel("Rows")
    plt.tight_layout()
    plt.savefig(OUT / "04_kurta_price_filter.png")
    plt.close()

    df2 = df2.dropna(subset=["title", "price_rupees"])
    shop = df2["shop_code"].value_counts()
    plt.figure(figsize=(5, 4), dpi=200)
    plt.bar(shop.index.astype(str), shop.values, color="#7c3aed")
    plt.title("Clean rows left per shop code")
    plt.ylabel("Rows")
    plt.tight_layout()
    plt.savefig(OUT / "05_clean_rows_by_shop.png")
    plt.close()
    print("wrote 5 charts to", OUT)


if __name__ == "__main__":
    main()