#!/usr/bin/env python3
"""Mentor tool, fixed seed 261011. Builds the Seller A tables for Self and Cross Joins with Subqueries.

Reads the three lecture-10 CSVs that are copied into this folder unchanged
(shop_a_categories.csv, shop_a_catalog.csv, shop_a_orders.csv) and adds:
  * shop_a_buyers.csv  - the lecture-10 buyers plus a referred_by column (self join)
  * shop_a_sizes.csv   - 4 size labels (cross join)
  * shop_a_parcels.csv - 150 parcel rows for the 120 orders (join fan-out)
Writes shop_a_selfcross.sql with all six tables.

Edge cases planned on purpose:
  * 16 buyers were referred by another buyer; 20 buyers have a blank referred_by
  * a referral chain 1 -> 2 -> 5 -> 11
  * 150 parcel rows: 93 orders ship 1 parcel, 24 ship 2 and 3 ship 3
  * 3 retired-product orders and 4 guest orders stay in shop_a_orders
"""
import csv
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
random.seed(261011)

REFERRED_BY = {2: 1, 3: 1, 5: 2, 6: 2, 8: 3, 10: 3, 11: 5, 12: 5,
               14: 6, 15: 8, 18: 10, 20: 11, 22: 14, 26: 15, 29: 20, 33: 26}


def read(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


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


# source tables (unchanged from lecture 10)
categories = [(int(a), b) for a, b in read("shop_a_categories.csv")[1:]]
catalog = [(int(a), b, int(c), int(d)) for a, b, c, d in read("shop_a_catalog.csv")[1:]]
orders = [(int(a), b, int(c), int(d) if d else None, int(e), f)
          for a, b, c, d, e, f in read("shop_a_orders.csv")[1:]]
old_buyers = [(int(a), b, c) for a, b, c in read("shop_a_buyers_lecture10.csv")[1:]]

buyers = [(i, n, c, REFERRED_BY.get(i)) for i, n, c in old_buyers]
sizes = [(1, "S"), (2, "M"), (3, "L"), (4, "XL")]

# parcels: every order ships at least one parcel; some ship two or three
order_ids = [o[0] for o in orders]
two = set(random.sample(order_ids, 24))
three = set(random.sample([o for o in order_ids if o not in two], 3))
parcels = []
pid = 1
for oid in order_ids:
    n = 3 if oid in three else 2 if oid in two else 1
    for k in range(1, n + 1):
        parcels.append((pid, oid, k, random.randrange(150, 2600, 50)))
        pid += 1

write_csv("shop_a_buyers.csv", ["buyer_id", "buyer_name", "city_code", "referred_by"], buyers)
write_csv("shop_a_sizes.csv", ["size_id", "size_label"], sizes)
write_csv("shop_a_parcels.csv", ["parcel_id", "order_id", "parcel_no", "weight_grams"], parcels)

ddl = {
    "shop_a_categories": "CREATE TABLE shop_a_categories (\n  category_id INT PRIMARY KEY,\n  category_name VARCHAR(20) NOT NULL\n);",
    "shop_a_catalog": "CREATE TABLE shop_a_catalog (\n  product_id INT PRIMARY KEY,\n  title VARCHAR(40) NOT NULL,\n  category_id INT NOT NULL,\n  price_rupees INT NOT NULL\n);",
    "shop_a_buyers": "CREATE TABLE shop_a_buyers (\n  buyer_id INT PRIMARY KEY,\n  buyer_name VARCHAR(40) NOT NULL,\n  city_code CHAR(3) NOT NULL,\n  referred_by INT NULL\n);",
    "shop_a_orders": "CREATE TABLE shop_a_orders (\n  order_id INT PRIMARY KEY,\n  shop_code VARCHAR(10) NOT NULL,\n  product_id INT NOT NULL,\n  buyer_id INT NULL,\n  qty INT NOT NULL,\n  order_date DATE NOT NULL\n);",
    "shop_a_sizes": "CREATE TABLE shop_a_sizes (\n  size_id INT PRIMARY KEY,\n  size_label VARCHAR(3) NOT NULL\n);",
    "shop_a_parcels": "CREATE TABLE shop_a_parcels (\n  parcel_id INT PRIMARY KEY,\n  order_id INT NOT NULL,\n  parcel_no INT NOT NULL,\n  weight_grams INT NOT NULL\n);",
}
data = {"shop_a_categories": categories, "shop_a_catalog": catalog, "shop_a_buyers": buyers,
        "shop_a_orders": orders, "shop_a_sizes": sizes, "shop_a_parcels": parcels}
parts = ["-- Seller A tables for self joins, cross joins and subqueries, invented for teaching (SQLite or MySQL 8.0)."]
for t in ddl:
    parts.append(f"DROP TABLE IF EXISTS {t};")
    parts.append(ddl[t])
    for r in data[t]:
        parts.append(f"INSERT INTO {t} VALUES ({', '.join(lit(v) for v in r)});")
    parts.append("")
(HERE / "shop_a_selfcross.sql").write_text("\n".join(parts), encoding="utf-8")
print({k: len(v) for k, v in data.items()})
print("parcels per order:", {n: sum(1 for oid in order_ids if (3 if oid in three else 2 if oid in two else 1) == n) for n in (1, 2, 3)})
