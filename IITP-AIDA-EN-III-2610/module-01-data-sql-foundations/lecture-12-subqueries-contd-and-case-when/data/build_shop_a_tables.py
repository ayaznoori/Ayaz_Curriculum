#!/usr/bin/env python3
"""Mentor tool, fixed seed 261012. Builds the Seller A tables for Subqueries Contd and CASE WHEN.

Reads the lecture-10 CSVs copied into this folder (categories, catalog, buyers, and orders as
shop_a_orders_lecture10.csv) and writes shop_a_orders.csv with two new columns:
  coupon_code      - a code, an empty string '' (typed blank) or NULL (not recorded)
  discount_rupees  - NULL when no coupon was used, 0 for a free-delivery code, otherwise 50 / 100 / 150
Also writes shop_a_subqueries.sql with four tables.

Edge cases planned on purpose:
  * 60 orders with a real coupon code (6 of them FREESHIP with discount 0)
  * 46 orders with coupon_code = '' and discount_rupees NULL
  * 14 orders with coupon_code NULL and discount_rupees NULL
  * 4 guest orders keep buyer_id NULL, so NOT IN (SELECT buyer_id ...) is a trap
  * 3 orders for retired products 41 and 42 (no catalog row), as in lecture 10
"""
import csv
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
random.seed(261012)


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


categories = [(int(a), b) for a, b in read("shop_a_categories.csv")]
catalog = [(int(a), b, int(c), int(d)) for a, b, c, d in read("shop_a_catalog.csv")]
buyers = [(int(a), b, c) for a, b, c in read("shop_a_buyers.csv")]
old = [(int(a), b, int(c), int(d) if d else None, int(e), f) for a, b, c, d, e, f in read("shop_a_orders_lecture10.csv")]

ids = [o[0] for o in old]
random.shuffle(ids)
with_code = set(ids[:60])
null_code = set(ids[60:74])
freeship = set(sorted(with_code)[::10][:6])
orders = []
for o in old:
    oid = o[0]
    if oid in with_code:
        if oid in freeship:
            code, disc = "FREESHIP", 0
        else:
            code, disc = random.choice([("FEST50", 50), ("WELCOME100", 100), ("BIG150", 150)])
    elif oid in null_code:
        code, disc = None, None
    else:
        code, disc = "", None
    orders.append(o + (code, disc))

write_csv("shop_a_orders.csv",
          ["order_id", "shop_code", "product_id", "buyer_id", "qty", "order_date", "coupon_code", "discount_rupees"],
          orders)

ddl = {
    "shop_a_categories": "CREATE TABLE shop_a_categories (\n  category_id INT PRIMARY KEY,\n  category_name VARCHAR(20) NOT NULL\n);",
    "shop_a_catalog": "CREATE TABLE shop_a_catalog (\n  product_id INT PRIMARY KEY,\n  title VARCHAR(40) NOT NULL,\n  category_id INT NOT NULL,\n  price_rupees INT NOT NULL\n);",
    "shop_a_buyers": "CREATE TABLE shop_a_buyers (\n  buyer_id INT PRIMARY KEY,\n  buyer_name VARCHAR(40) NOT NULL,\n  city_code CHAR(3) NOT NULL\n);",
    "shop_a_orders": "CREATE TABLE shop_a_orders (\n  order_id INT PRIMARY KEY,\n  shop_code VARCHAR(10) NOT NULL,\n  product_id INT NOT NULL,\n  buyer_id INT NULL,\n  qty INT NOT NULL,\n  order_date DATE NOT NULL,\n  coupon_code VARCHAR(12) NULL,\n  discount_rupees INT NULL\n);",
}
data = {"shop_a_categories": categories, "shop_a_catalog": catalog, "shop_a_buyers": buyers, "shop_a_orders": orders}
parts = ["-- Seller A tables for subqueries, CASE WHEN and NULL handling, invented for teaching (SQLite or MySQL 8.0)."]
for t in ddl:
    parts.append(f"DROP TABLE IF EXISTS {t};")
    parts.append(ddl[t])
    for r in data[t]:
        parts.append(f"INSERT INTO {t} VALUES ({', '.join(lit(v) for v in r)});")
    parts.append("")
(HERE / "shop_a_subqueries.sql").write_text("\n".join(parts), encoding="utf-8")
print({k: len(v) for k, v in data.items()})
