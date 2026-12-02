"""Build the Seller A tables for Self and Cross Joins with Subqueries (invented for teaching).

Reuses the 30 products, 36 buyers and 120 orders from the Joins session, then adds:
  - referred_by_buyer_id on each buyer (who told this buyer about the shop)
  - seller_a_parcels (an order can ship in 1, 2 or 3 parcels; 6 newest orders have none yet)
  - seller_a_sizes (four size labels)
Run: python3 generate_seller_a_self_cross.py
"""
import csv
import random
from pathlib import Path

import seller_a_base as base

HERE = Path(__file__).parent
rng = random.Random(2611)

SIZES = ["S", "M", "L", "XL"]


def build():
    buyers, orders = base.build()
    # Referrals: a referrer always has a smaller buyer_id, so there is no loop.
    referred = {}
    for buyer_id in range(2, 37):
        if rng.random() < 0.42:
            referred[buyer_id] = rng.choice(range(1, buyer_id))
    referred[8] = 3
    referred[9] = 3
    referred[15] = 3          # buyer 3 refers three buyers
    referred[16] = 8          # a chain: 3 -> 8 -> 16
    for k in (1, 2, 4):       # first few buyers start with no referrer
        referred.pop(k, None)
    buyers = [(b[0], b[1], b[2], referred.get(b[0], "")) for b in buyers]

    # Parcels: the six newest orders have no parcel yet; 3 orders ship in 3 parcels, 18 in 2.
    by_date = sorted(orders, key=lambda o: (o[4], o[0]))
    no_parcel = {o[0] for o in by_date[-6:]}
    rest = [o[0] for o in orders if o[0] not in no_parcel]
    three = set(rng.sample(rest, 3))
    two = set(rng.sample([x for x in rest if x not in three], 18))
    parcels, pid = [], 1
    for o in orders:
        oid = o[0]
        if oid in no_parcel:
            continue
        n = 3 if oid in three else 2 if oid in two else 1
        for k in range(1, n + 1):
            parcels.append((pid, oid, k, rng.randint(2, 20) * 50))
            pid += 1
    sizes = [(i + 1, s) for i, s in enumerate(SIZES)]
    return buyers, orders, parcels, sizes


def write_csv(name, header, rows):
    with (HERE / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def q(v):
    if v == "":
        return "NULL"
    return str(v) if isinstance(v, int) else "'" + str(v).replace("'", "''") + "'"


def write_sql(buyers, orders, parcels, sizes):
    out = [
        "DROP TABLE IF EXISTS seller_a_parcels;",
        "DROP TABLE IF EXISTS seller_a_orders;",
        "DROP TABLE IF EXISTS seller_a_products;",
        "DROP TABLE IF EXISTS seller_a_buyers;",
        "DROP TABLE IF EXISTS seller_a_sizes;",
        "CREATE TABLE seller_a_products (\n  product_id INT PRIMARY KEY,\n  product_code VARCHAR(20) NOT NULL,\n"
        "  title VARCHAR(40) NOT NULL,\n  category VARCHAR(10) NOT NULL,\n  price_rupees INT NOT NULL\n);",
        "CREATE TABLE seller_a_buyers (\n  buyer_id INT PRIMARY KEY,\n  buyer_name VARCHAR(40) NOT NULL,\n"
        "  city VARCHAR(20) NOT NULL,\n  referred_by_buyer_id INT NULL\n);",
        "CREATE TABLE seller_a_orders (\n  order_id INT PRIMARY KEY,\n  buyer_id INT NULL,\n  product_id INT NOT NULL,\n"
        "  quantity INT NOT NULL,\n  order_date DATE NOT NULL\n);",
        "CREATE TABLE seller_a_parcels (\n  parcel_id INT PRIMARY KEY,\n  order_id INT NOT NULL,\n"
        "  parcel_no INT NOT NULL,\n  weight_grams INT NOT NULL\n);",
        "CREATE TABLE seller_a_sizes (\n  size_id INT PRIMARY KEY,\n  size_label VARCHAR(3) NOT NULL\n);",
        "",
    ]
    tables = (
        ("seller_a_products", base.PRODUCTS), ("seller_a_buyers", buyers), ("seller_a_orders", orders),
        ("seller_a_parcels", parcels), ("seller_a_sizes", sizes),
    )
    for tbl, rows in tables:
        for r in rows:
            out.append(f"INSERT INTO {tbl} VALUES ({', '.join(q(v) for v in r)});")
        out.append("")
    (HERE / "seller_a_self_cross.sql").write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    buyers, orders, parcels, sizes = build()
    write_csv("seller_a_products.csv", ["product_id", "product_code", "title", "category", "price_rupees"], base.PRODUCTS)
    write_csv("seller_a_buyers.csv", ["buyer_id", "buyer_name", "city", "referred_by_buyer_id"], buyers)
    write_csv("seller_a_orders.csv", ["order_id", "buyer_id", "product_id", "quantity", "order_date"], orders)
    write_csv("seller_a_parcels.csv", ["parcel_id", "order_id", "parcel_no", "weight_grams"], parcels)
    write_csv("seller_a_sizes.csv", ["size_id", "size_label"], sizes)
    write_sql(buyers, orders, parcels, sizes)
    print(len(base.PRODUCTS), len(buyers), len(orders), len(parcels), len(sizes))
