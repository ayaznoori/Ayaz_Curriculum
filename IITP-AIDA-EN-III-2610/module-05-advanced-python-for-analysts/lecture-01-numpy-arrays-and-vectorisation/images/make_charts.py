#!/usr/bin/env python3
import csv
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "shop_a_daily_units.csv"
OUT = Path(__file__).resolve().parent


def load():
    rows = list(csv.DictReader(DATA.open(encoding="utf-8")))
    units = [int(r["units_sold"]) for r in rows]
    zones = [r["city_zone"] for r in rows]
    return units, zones


def chart1(units):
    plt.figure(figsize=(9, 4), dpi=200)
    plt.bar(range(1, 11), units[:10], color="#2563eb")
    plt.title("Seller A: first ten daily unit counts (Dunzo-style desk)")
    plt.xlabel("Day id")
    plt.ylabel("Units sold")
    plt.tight_layout()
    plt.savefig(OUT / "01_first_ten_unit_bars.png")
    plt.close()


def chart2(units):
    plt.figure(figsize=(9, 4), dpi=200)
    plt.plot(range(1, 31), units[:30], marker="o", linewidth=1.5, color="#16a34a")
    plt.title("Thirty-day unit trend for SHOP-A")
    plt.xlabel("Day id")
    plt.ylabel("Units sold")
    plt.tight_layout()
    plt.savefig(OUT / "02_thirty_day_unit_line.png")
    plt.close()


def chart3(zones):
    counts = Counter(zones)
    labels = sorted(counts)
    vals = [counts[k] for k in labels]
    plt.figure(figsize=(9, 4), dpi=200)
    plt.bar(labels, vals, color="#d97706")
    plt.title("Rows per city zone in 120-day sample")
    plt.xlabel("City zone code")
    plt.ylabel("Day count")
    plt.tight_layout()
    plt.savefig(OUT / "03_zone_row_counts.png")
    plt.close()


def chart4(units):
    plt.figure(figsize=(9, 4), dpi=200)
    plt.hist(units, bins=12, color="#7c3aed", edgecolor="white")
    plt.title("Histogram of daily units (120 days)")
    plt.xlabel("Units sold")
    plt.ylabel("Day count")
    plt.tight_layout()
    plt.savefig(OUT / "04_units_histogram.png")
    plt.close()


def main():
    units, zones = load()
    assert len(units) == 120
    chart1(units)
    chart2(units)
    chart3(zones)
    chart4(units)
    print("wrote 4 charts to", OUT)


if __name__ == "__main__":
    main()