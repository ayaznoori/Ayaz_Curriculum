#!/usr/bin/env python3
"""Mentor tool. Builds shop_a_product_sales and the SQL file for Window Functions and Ranking.

The four CSVs copied here are the Subqueries Contd and CASE WHEN tables, unchanged
(shop_a_categories, shop_a_catalog, shop_a_buyers, shop_a_orders).
New table shop_a_product_sales has one row per product that was ordered and has a catalog row:
  product_id, title, category_name, units_sold (sum of qty), revenue_rs (sum of qty x price)
It is the result of joining orders, catalog and categories and grouping by product, saved as a table
so that every window query in the lecture stays short. 24 rows; the 6 never-sold products and the
2 retired product ids (no catalog row) are not in it. The 173 units add up to the INNER JOIN total.

Ties on purpose (units_sold): Kurta 12 and 12, 2 and 2, 1 and 1; Tee 2 and 2; Saree has 1 product, Bag has 1.
Revenue_rs has no ties inside a category.
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.reader(f))[1:]


def write_csv(name, header, rows):
    with open(HERE / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(["" if v is None else v for v in r])


def lit(v):
    if v is None:
        return "NULL"
    if isinstance(v, int):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def num(v, none=False):
    return None if v == "" else int(v)


categories = [(int(a), b) for a, b in read("shop_a_categories.csv")]
catalog = [(int(a), b, int(c), int(d)) for a, b, c, d in read("shop_a_catalog.csv")]
buyers = [(int(a), b, c) for a, b, c in read("shop_a_buyers.csv")]
# orders come from the lecture-12 SQL file, so that NULL and '' in coupon_code stay exactly as they were
sql12 = (HERE.parent.parent / "lecture-12-subqueries-contd-and-case-when" / "data" / "shop_a_subqueries.sql").read_text(encoding="utf-8")
order_lines = [ln for ln in sql12.splitlines() if ln.startswith("INSERT INTO shop_a_orders ")]
assert len(order_lines) == 120
orders = [(int(a), b, int(c), num(d), int(e), f) for a, b, c, d, e, f, _g, _h in read("shop_a_orders.csv")]

cat_name = dict(categories)
sales = {}
price = {p[0]: p for p in catalog}
for o in orders:
    pid, qty = o[2], o[4]
    if pid not in price:
        continue
    t = sales.setdefault(pid, [pid, price[pid][1], cat_name[price[pid][2]], 0, 0])
    t[3] += qty
    t[4] += qty * price[pid][3]
product_sales = sorted(sales.values(), key=lambda r: r[0])
write_csv("shop_a_product_sales.csv", ["product_id", "title", "category_name", "units_sold", "revenue_rs"], product_sales)

ddl = {
    "shop_a_categories": "CREATE TABLE shop_a_categories (\n  category_id INT PRIMARY KEY,\n  category_name VARCHAR(20) NOT NULL\n);",
    "shop_a_catalog": "CREATE TABLE shop_a_catalog (\n  product_id INT PRIMARY KEY,\n  title VARCHAR(40) NOT NULL,\n  category_id INT NOT NULL,\n  price_rupees INT NOT NULL\n);",
    "shop_a_buyers": "CREATE TABLE shop_a_buyers (\n  buyer_id INT PRIMARY KEY,\n  buyer_name VARCHAR(40) NOT NULL,\n  city_code CHAR(3) NOT NULL\n);",
    "shop_a_orders": "CREATE TABLE shop_a_orders (\n  order_id INT PRIMARY KEY,\n  shop_code VARCHAR(10) NOT NULL,\n  product_id INT NOT NULL,\n  buyer_id INT NULL,\n  qty INT NOT NULL,\n  order_date DATE NOT NULL,\n  coupon_code VARCHAR(12) NULL,\n  discount_rupees INT NULL\n);",
    "shop_a_product_sales": "CREATE TABLE shop_a_product_sales (\n  product_id INT PRIMARY KEY,\n  title VARCHAR(40) NOT NULL,\n  category_name VARCHAR(20) NOT NULL,\n  units_sold INT NOT NULL,\n  revenue_rs INT NOT NULL\n);",
}
rows_by_table = {
    "shop_a_categories": [f"({', '.join(lit(v) for v in r)})" for r in categories],
    "shop_a_catalog": [f"({', '.join(lit(v) for v in r)})" for r in catalog],
    "shop_a_buyers": [f"({', '.join(lit(v) for v in r)})" for r in buyers],
    "shop_a_orders": [ln.split(" VALUES ", 1)[1].rstrip(";") for ln in order_lines],
    "shop_a_product_sales": [f"({', '.join(lit(v) for v in r)})" for r in product_sales],
}
parts = ["-- Seller A tables for window functions and ranking, invented for teaching (SQLite 3.25+ or MySQL 8.0)."]
for t in ddl:
    parts.append(f"DROP TABLE IF EXISTS {t};")
    parts.append(ddl[t])
    for r in rows_by_table[t]:
        parts.append(f"INSERT INTO {t} VALUES {r};")
    parts.append("")
(HERE / "shop_a_windows.sql").write_text("\n".join(parts), encoding="utf-8")
print({k: len(v) for k, v in rows_by_table.items()}, "units", sum(r[3] for r in product_sales))
