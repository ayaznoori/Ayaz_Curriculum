#!/usr/bin/env python3
"""One-off generator, fixed seed 271013. Writes three Seller A tables (CSV files + one SQL file).

Edge cases planned on purpose:
  * 120 order rows, 4 guest orders with a blank buyer_id and 5 buyers who never ordered
  * discount_rupees: 18 blank (NULL), 30 equal to 0, the rest a real discount
  * coupon_code: 14 blank (NULL), 22 empty text (''), the rest a coupon name
  * amount_rupees = qty x price, so order sizes spread from small to large
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(271013)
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
cities = ["PNQ", "BLR", "MUM", "DEL", "HYD"]
first = ["Ananya", "Priya", "Karthik", "Meera", "Rohan", "Sneha", "Vikram", "Divya", "Arjun",
         "Kavya", "Imran", "Neha", "Suresh", "Pooja", "Farah", "Nikhil", "Lakshmi", "Harsh"]
last = ["Rao", "Das", "Menon", "Iyer", "Shah", "Nair", "Patel", "Khan", "Reddy", "Joshi", "Singh", "Gupta"]
buyers, used = [], set()
while len(buyers) < 36:
    nm = f"{random.choice(first)} {random.choice(last)}"
    if nm not in used:
        used.add(nm)
        buyers.append((len(buyers) + 1, nm, random.choice(cities)))
NO_ORDER = {9, 17, 24, 31, 35}
active = [b[0] for b in buyers if b[0] not in NO_ORDER]
GUEST = {12, 44, 71, 109}
weights = {pid: 1 for pid in price}
for pid, w in {1: 8, 2: 6, 6: 5, 3: 5, 15: 4, 13: 4, 9: 3, 17: 3, 27: 3, 23: 2, 11: 2}.items():
    weights[pid] = w
pids = list(price)

orders = []
start = date(2026, 2, 10)
for oid in range(1, 121):
    pid = random.choices(pids, weights=[weights[p] for p in pids])[0]
    buyer = None if oid in GUEST else random.choice(active)
    qty = random.choices([1, 2, 3], weights=[6, 3, 1])[0]
    d = start + timedelta(days=(oid * 32) // 120 + random.randint(0, 1))
    orders.append([oid, "SHOP-A", pid, buyer, qty, qty * price[pid], None, None, d.isoformat()])

# every active buyer orders at least once, so exactly 5 buyers never order
from collections import Counter
for b in [x for x in active if x not in {o[3] for o in orders}]:
    cnt = Counter(o[3] for o in orders if o[3] is not None)
    slot = next(o for o in orders if o[3] is not None and cnt[o[3]] >= 4 and o[0] not in GUEST)
    slot[3] = b

ids = list(range(1, 121))
random.shuffle(ids)
null_disc, zero_disc = set(ids[:18]), set(ids[18:48])
for o in orders:
    o[6] = None if o[0] in null_disc else 0 if o[0] in zero_disc else random.choice([25, 50, 50, 75, 100, 100, 150, 200])
random.shuffle(ids)
null_cp, empty_cp = set(ids[:14]), set(ids[14:36])
for o in orders:
    o[7] = None if o[0] in null_cp else "" if o[0] in empty_cp else random.choice(["FEST10", "FEST10", "NEWUSER", "SALE5"])


def write_csv(name, header, rows):
    with open(HERE / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(["" if v is None else v for v in r])


write_csv("shop_a_catalog.csv", ["product_id", "title", "category", "price_rupees"], catalog)
write_csv("shop_a_buyers.csv", ["buyer_id", "buyer_name", "city_code"], buyers)
write_csv("shop_a_orders.csv", ["order_id", "shop_code", "product_id", "buyer_id", "qty", "amount_rupees",
                                "discount_rupees", "coupon_code", "order_date"], orders)


def lit(v):
    if v is None:
        return "NULL"
    if isinstance(v, int):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


ddl = {
    "shop_a_catalog": "CREATE TABLE shop_a_catalog (\n  product_id INT PRIMARY KEY,\n  title VARCHAR(40) NOT NULL,\n  category VARCHAR(20) NOT NULL,\n  price_rupees INT NOT NULL\n);",
    "shop_a_buyers": "CREATE TABLE shop_a_buyers (\n  buyer_id INT PRIMARY KEY,\n  buyer_name VARCHAR(40) NOT NULL,\n  city_code CHAR(3) NOT NULL\n);",
    "shop_a_orders": "CREATE TABLE shop_a_orders (\n  order_id INT PRIMARY KEY,\n  shop_code VARCHAR(10) NOT NULL,\n  product_id INT NOT NULL,\n  buyer_id INT NULL,\n  qty INT NOT NULL,\n  amount_rupees INT NOT NULL,\n  discount_rupees INT NULL,\n  coupon_code VARCHAR(12) NULL,\n  order_date DATE NOT NULL\n);",
}
data = {"shop_a_catalog": catalog, "shop_a_buyers": buyers, "shop_a_orders": orders}
parts = ["-- Seller A tables for subqueries, CASE and NULL handling, invented for teaching (SQLite or MySQL 8.0)."]
for t in ["shop_a_catalog", "shop_a_buyers", "shop_a_orders"]:
    parts.append(f"DROP TABLE IF EXISTS {t};")
    parts.append(ddl[t])
    for r in data[t]:
        parts.append(f"INSERT INTO {t} VALUES ({', '.join(lit(v) for v in r)});")
    parts.append("")
(HERE / "shop_a_orders_nulls.sql").write_text("\n".join(parts), encoding="utf-8")
print("orders", len(orders), "catalog", len(catalog), "buyers", len(buyers))
