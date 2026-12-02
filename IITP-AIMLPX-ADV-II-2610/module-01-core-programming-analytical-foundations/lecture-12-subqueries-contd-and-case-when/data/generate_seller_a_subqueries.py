"""Build the Seller A tables for Subqueries Contd and CASE WHEN (invented for teaching).

Reuses the 30 products, 36 buyers and 120 orders from the Joins session, then adds to every order:
  - discount_rs: coupon rupees, empty (NULL) when no coupon was used
  - delivery_days: days to deliver; 0 means "not recorded", empty (NULL) means "not delivered yet"
Run: python3 generate_seller_a_subqueries.py
"""
import csv
import random
from pathlib import Path

import seller_a_base as base

HERE = Path(__file__).parent
rng = random.Random(2612)


def build():
    buyers, orders = base.build()
    price = {p[0]: p[4] for p in base.PRODUCTS}
    by_date = sorted(orders, key=lambda o: (o[4], o[0]))
    newest = {o[0] for o in by_date[-6:]}            # not delivered yet
    zero_slots = set(rng.sample([o[0] for o in orders if o[0] not in newest], 9))
    new_orders = []
    for o in orders:
        oid, buyer, pid, qty, day = o
        value = qty * price.get(pid, 600)
        discount = ""
        if rng.random() < 0.35:
            discount = rng.choice([50, 100, 150, 200, 250])
            if discount >= value:
                discount = 50
        if oid in newest:
            days = ""
        elif oid in zero_slots:
            days = 0
        else:
            days = rng.randint(1, 7)
        new_orders.append((oid, buyer, pid, qty, day, discount, days))
    return buyers, new_orders


def write_csv(name, header, rows):
    with (HERE / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def q(v):
    if v == "":
        return "NULL"
    return str(v) if isinstance(v, int) else "'" + str(v).replace("'", "''") + "'"


def write_sql(buyers, orders):
    out = [
        "DROP TABLE IF EXISTS seller_a_orders;",
        "DROP TABLE IF EXISTS seller_a_products;",
        "DROP TABLE IF EXISTS seller_a_buyers;",
        "CREATE TABLE seller_a_products (\n  product_id INT PRIMARY KEY,\n  product_code VARCHAR(20) NOT NULL,\n"
        "  title VARCHAR(40) NOT NULL,\n  category VARCHAR(10) NOT NULL,\n  price_rupees INT NOT NULL\n);",
        "CREATE TABLE seller_a_buyers (\n  buyer_id INT PRIMARY KEY,\n  buyer_name VARCHAR(40) NOT NULL,\n"
        "  city VARCHAR(20) NOT NULL\n);",
        "CREATE TABLE seller_a_orders (\n  order_id INT PRIMARY KEY,\n  buyer_id INT NULL,\n  product_id INT NOT NULL,\n"
        "  quantity INT NOT NULL,\n  order_date DATE NOT NULL,\n  discount_rs INT NULL,\n  delivery_days INT NULL\n);",
        "",
    ]
    for tbl, rows in (("seller_a_products", base.PRODUCTS), ("seller_a_buyers", buyers), ("seller_a_orders", orders)):
        for r in rows:
            out.append(f"INSERT INTO {tbl} VALUES ({', '.join(q(v) for v in r)});")
        out.append("")
    (HERE / "seller_a_subqueries.sql").write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    buyers, orders = build()
    write_csv("seller_a_products.csv", ["product_id", "product_code", "title", "category", "price_rupees"], base.PRODUCTS)
    write_csv("seller_a_buyers.csv", ["buyer_id", "buyer_name", "city"], buyers)
    write_csv("seller_a_orders.csv", ["order_id", "buyer_id", "product_id", "quantity", "order_date",
                                      "discount_rs", "delivery_days"], orders)
    write_sql(buyers, orders)
    print(len(base.PRODUCTS), len(buyers), len(orders))
