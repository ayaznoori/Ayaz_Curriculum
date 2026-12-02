#!/usr/bin/env python3
"""One-off generator, fixed seed 262012. Writes four Seller A tables (CSV files + one SQL file).

Edge cases planned on purpose:
  * 120 order rows with amount_rupees = qty x price
  * 10 exchange orders: replaces_order_id points at an earlier order of the same buyer
  * 8 kurta products x 4 sizes for the CROSS JOIN listing grid
  * 150 parcel rows: 22 orders ship in 2 parcels and 4 orders in 3 parcels (join fan-out)
  * Pairs of products in one category priced close together (self join on the catalog)
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(262012)
HERE = Path(__file__).resolve().parent

catalog = [
    (1, "Cotton Kurta Red", "kurta", 499), (2, "Linen Kurta Blue", "kurta", 650),
    (3, "Festival Kurta Green", "kurta", 799), (4, "Printed Kurti Yellow", "kurta", 549),
    (5, "Straight Kurta Black", "kurta", 599), (6, "Round Neck Tee White", "tee", 299),
    (7, "Graphic Tee Black", "tee", 349), (8, "Polo T-Shirt Green", "tee", 449),
    (9, "Silk Dupatta Gold", "dupatta", 450), (10, "Cotton Dupatta Pink", "dupatta", 275),
    (11, "Zari Silk Saree Maroon", "saree", 1899), (12, "Cotton Saree Blue", "saree", 999),
    (13, "Slim Fit Jeans Blue", "jeans", 899), (14, "Straight Jeans Black", "jeans", 949),
    (15, "Casual Sneakers Black", "shoes", 799), (16, "Running Shoes White", "shoes", 1199),
    (17, "Canvas Backpack Navy", "bag", 1299), (18, "Laptop Sling Bag Grey", "bag", 1099),
    (19, "Linen Kurta Beige", "kurta", 699), (20, "Festival Kurta Orange", "kurta", 849),
    (21, "Striped Tee Navy", "tee", 379), (22, "Printed Dupatta Red", "dupatta", 325),
    (23, "Silk Saree Green", "saree", 2499), (24, "Denim Jeans Grey", "jeans", 999),
    (25, "Trail Sneakers Blue", "shoes", 1399), (26, "Mini Backpack Pink", "bag", 899),
    (27, "Cotton Kurta White", "kurta", 479), (28, "Oversized Tee Cream", "tee", 399),
    (29, "Block Print Dupatta Blue", "dupatta", 375), (30, "Tote Bag Beige", "bag", 599),
]
price = {p[0]: p[3] for p in catalog}
cat_of = {p[0]: p[2] for p in catalog}
sizes = [(1, "S", "Small"), (2, "M", "Medium"), (3, "L", "Large"), (4, "XL", "Extra large")]

weights = {pid: 1 for pid in price}
for pid, w in {1: 8, 2: 6, 6: 5, 3: 5, 15: 4, 13: 4, 9: 3, 17: 3, 27: 3}.items():
    weights[pid] = w
pids = list(price)

orders = []  # order_id, shop_code, product_id, buyer_id, qty, amount, date, replaces
start = date(2026, 2, 1)
for oid in range(1, 121):
    pid = random.choices(pids, weights=[weights[p] for p in pids])[0]
    buyer = random.randint(1, 36)
    qty = random.choices([1, 2, 3], weights=[6, 3, 1])[0]
    d = start + timedelta(days=(oid * 40) // 120 + random.randint(0, 1))
    orders.append([oid, "SHOP-A", pid, buyer, qty, qty * price[pid], d.isoformat(), None])

# 10 exchange orders: a later order replaces an earlier one (same buyer and qty, other product)
originals = random.sample(range(5, 80), 10)
exch_ids = sorted(random.sample(range(85, 121), 10))
for oid, orig in zip(exch_ids, sorted(originals)):
    o = orders[orig - 1]
    new_pid = random.choice([p for p in pids if p != o[2] and cat_of[p] == cat_of[o[2]]] or [p for p in pids if p != o[2]])
    row = orders[oid - 1]
    row[2], row[3], row[4], row[5], row[7] = new_pid, o[3], o[4], o[4] * price[new_pid], orig

# parcels: 120 orders -> 150 parcels
two = set(random.sample(range(1, 121), 22))
rest = [i for i in range(1, 121) if i not in two]
three = set(random.sample(rest, 4))
parcels = []
pcl = 1
for oid in range(1, 121):
    n = 3 if oid in three else 2 if oid in two else 1
    for k in range(1, n + 1):
        parcels.append((pcl, oid, k, random.choice([250, 400, 500, 650, 800, 1200])))
        pcl += 1


def write_csv(name, header, rows):
    with open(HERE / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(["" if v is None else v for v in r])


write_csv("shop_a_catalog.csv", ["product_id", "title", "category", "price_rupees"], catalog)
write_csv("shop_a_sizes.csv", ["size_id", "size_code", "size_name"], sizes)
write_csv("shop_a_orders.csv", ["order_id", "shop_code", "product_id", "buyer_id", "qty",
                                "amount_rupees", "order_date", "replaces_order_id"], orders)
write_csv("shop_a_parcels.csv", ["parcel_id", "order_id", "parcel_no", "weight_grams"], parcels)


def lit(v):
    if v is None:
        return "NULL"
    if isinstance(v, int):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


ddl = {
    "shop_a_catalog": "CREATE TABLE shop_a_catalog (\n  product_id INT PRIMARY KEY,\n  title VARCHAR(40) NOT NULL,\n  category VARCHAR(20) NOT NULL,\n  price_rupees INT NOT NULL\n);",
    "shop_a_sizes": "CREATE TABLE shop_a_sizes (\n  size_id INT PRIMARY KEY,\n  size_code VARCHAR(3) NOT NULL,\n  size_name VARCHAR(20) NOT NULL\n);",
    "shop_a_orders": "CREATE TABLE shop_a_orders (\n  order_id INT PRIMARY KEY,\n  shop_code VARCHAR(10) NOT NULL,\n  product_id INT NOT NULL,\n  buyer_id INT NOT NULL,\n  qty INT NOT NULL,\n  amount_rupees INT NOT NULL,\n  order_date DATE NOT NULL,\n  replaces_order_id INT NULL\n);",
    "shop_a_parcels": "CREATE TABLE shop_a_parcels (\n  parcel_id INT PRIMARY KEY,\n  order_id INT NOT NULL,\n  parcel_no INT NOT NULL,\n  weight_grams INT NOT NULL\n);",
}
data = {"shop_a_catalog": catalog, "shop_a_sizes": sizes, "shop_a_orders": orders, "shop_a_parcels": parcels}
parts = ["-- Seller A tables for self joins, cross joins, subqueries and fan-out, invented for teaching (SQLite or MySQL 8.0)."]
for t in ["shop_a_catalog", "shop_a_sizes", "shop_a_orders", "shop_a_parcels"]:
    parts.append(f"DROP TABLE IF EXISTS {t};")
    parts.append(ddl[t])
    for r in data[t]:
        parts.append(f"INSERT INTO {t} VALUES ({', '.join(lit(v) for v in r)});")
    parts.append("")
(HERE / "shop_a_orders_parcels.sql").write_text("\n".join(parts), encoding="utf-8")
print("orders", len(orders), "parcels", len(parcels), "catalog", len(catalog), "sizes", len(sizes))
