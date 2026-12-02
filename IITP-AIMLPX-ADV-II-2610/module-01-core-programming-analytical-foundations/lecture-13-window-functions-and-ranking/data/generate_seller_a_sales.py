"""Build seller_a_sales for Window Functions and Ranking (invented for teaching).

One row per Seller A order that has a listed product and a known buyer, taken from the Joins session
tables (30 products, 36 buyers, 120 orders). Columns: order_id, order_date, city, category, title,
quantity, order_value_rs (quantity times price). Guest orders and delisted products are left out.
Run: python3 generate_seller_a_sales.py
"""
import csv
from pathlib import Path

import seller_a_base as base

HERE = Path(__file__).parent


def build():
    buyers, orders = base.build()
    city = {b[0]: b[2] for b in buyers}
    prod = {p[0]: p for p in base.PRODUCTS}
    rows = []
    for oid, buyer, pid, qty, day in sorted(orders):
        if buyer == "" or pid not in prod:
            continue
        p = prod[pid]
        rows.append((oid, day, city[buyer], p[3], p[2], qty, qty * p[4]))
    return rows


def q(v):
    return str(v) if isinstance(v, int) else "'" + str(v).replace("'", "''") + "'"


if __name__ == "__main__":
    rows = build()
    header = ["order_id", "order_date", "city", "category", "title", "quantity", "order_value_rs"]
    with (HERE / "seller_a_sales.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    out = [
        "DROP TABLE IF EXISTS seller_a_sales;",
        "CREATE TABLE seller_a_sales (\n  order_id INT PRIMARY KEY,\n  order_date DATE NOT NULL,\n"
        "  city VARCHAR(20) NOT NULL,\n  category VARCHAR(10) NOT NULL,\n  title VARCHAR(40) NOT NULL,\n"
        "  quantity INT NOT NULL,\n  order_value_rs INT NOT NULL\n);",
        "",
    ]
    out += [f"INSERT INTO seller_a_sales VALUES ({', '.join(q(v) for v in r)});" for r in rows]
    (HERE / "seller_a_sales.sql").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(len(rows))
