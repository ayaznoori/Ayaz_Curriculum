"""Run every lecture query in SQLite and print the exact table output used in lecture-script.md.

Run: python3 run_lecture_queries.py            (all queries)
     python3 run_lecture_queries.py t1_self_join   (one query by name)
Needs SQLite 3.39 or later. The same queries run in MySQL 8.0 or later.
"""
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).parent

QUERIES = {
    "t1_self_join": """SELECT b.buyer_id, b.buyer_name, r.buyer_name AS referred_by
FROM seller_a_buyers AS b
INNER JOIN seller_a_buyers AS r ON b.referred_by_buyer_id = r.buyer_id
ORDER BY b.buyer_id;""",
    "t1_no_alias": """SELECT buyer_name, referred_by_buyer_id
FROM seller_a_buyers
INNER JOIN seller_a_buyers ON referred_by_buyer_id = buyer_id;""",
    "t1_left_counts": """SELECT COUNT(*) AS buyers_listed, COUNT(r.buyer_id) AS with_referrer
FROM seller_a_buyers AS b
LEFT JOIN seller_a_buyers AS r ON b.referred_by_buyer_id = r.buyer_id;""",
    "t1_pairs_pune": """SELECT a.buyer_name AS buyer_one, b.buyer_name AS buyer_two
FROM seller_a_buyers AS a
INNER JOIN seller_a_buyers AS b ON a.city = b.city AND a.buyer_id < b.buyer_id
WHERE a.city = 'Pune'
ORDER BY a.buyer_id, b.buyer_id;""",
    "t1_pairs_count": """SELECT COUNT(*) AS pairs_all_cities
FROM seller_a_buyers AS a
INNER JOIN seller_a_buyers AS b ON a.city = b.city AND a.buyer_id < b.buyer_id;""",
    "t1_pairs_not_equal": """SELECT COUNT(*) AS pairs_with_not_equal
FROM seller_a_buyers AS a
INNER JOIN seller_a_buyers AS b ON a.city = b.city AND a.buyer_id <> b.buyer_id;""",
    "t2_cross_sample": """SELECT p.title, s.size_label
FROM seller_a_products AS p
CROSS JOIN seller_a_sizes AS s
WHERE p.product_id BETWEEN 1 AND 2
ORDER BY p.product_id, s.size_id;""",
    "t2_cross_count": """SELECT COUNT(*) AS label_rows
FROM seller_a_products AS p
CROSS JOIN seller_a_sizes AS s
WHERE p.category = 'kurta';""",
    "t2_no_on": """SELECT COUNT(*) AS rows_returned
FROM seller_a_products AS p
JOIN seller_a_orders AS o;""",
    "t2_cross_cheap": """SELECT COUNT(*) AS label_rows
FROM seller_a_products AS p
CROSS JOIN seller_a_sizes AS s
WHERE p.category = 'kurta' AND p.price_rupees < 800;""",
    "t3_overall_avg": """SELECT title, price_rupees,
  (SELECT ROUND(AVG(price_rupees), 1) FROM seller_a_products) AS avg_price
FROM seller_a_products
WHERE product_id BETWEEN 1 AND 4
ORDER BY product_id;""",
    "t3_category_max": """SELECT p.title, p.category, p.price_rupees,
  (SELECT MAX(p2.price_rupees) FROM seller_a_products AS p2
   WHERE p2.category = p.category) AS category_max
FROM seller_a_products AS p
WHERE p.product_id IN (1, 5, 6, 16, 19, 24)
ORDER BY p.product_id;""",
    "t3_parcel_count": """SELECT o.order_id,
  (SELECT COUNT(*) FROM seller_a_parcels AS pc WHERE pc.order_id = o.order_id) AS parcels
FROM seller_a_orders AS o
WHERE o.order_id BETWEEN 1001 AND 1008
ORDER BY o.order_id;""",
    "t4_base_total": """SELECT COUNT(*) AS rows_returned, COUNT(DISTINCT o.order_id) AS real_orders,
  SUM(o.quantity * p.price_rupees) AS revenue_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id;""",
    "t4_fanout_total": """SELECT COUNT(*) AS rows_returned, COUNT(DISTINCT o.order_id) AS real_orders,
  SUM(o.quantity * p.price_rupees) AS revenue_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
LEFT JOIN seller_a_parcels AS pc ON o.order_id = pc.order_id;""",
    "t4_fanout_who": """SELECT o.order_id, COUNT(*) AS joined_rows
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
LEFT JOIN seller_a_parcels AS pc ON o.order_id = pc.order_id
GROUP BY o.order_id
HAVING COUNT(*) = 3
ORDER BY o.order_id;""",
    "t4_fanout_fix": """SELECT o.order_id, o.quantity * p.price_rupees AS order_value_rs,
  (SELECT COUNT(*) FROM seller_a_parcels AS pc WHERE pc.order_id = o.order_id) AS parcels
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
WHERE o.order_id IN (1001, 1002, 1005, 1049)
ORDER BY o.order_id;""",
    "t4_left_wrong": """SELECT COUNT(DISTINCT p.product_id) AS products_listed, COUNT(o.order_id) AS march_orders
FROM seller_a_products AS p
LEFT JOIN seller_a_orders AS o ON p.product_id = o.product_id
WHERE o.order_date >= '2026-03-01';""",
    "t4_left_right": """SELECT COUNT(DISTINCT p.product_id) AS products_listed, COUNT(o.order_id) AS march_orders
FROM seller_a_products AS p
LEFT JOIN seller_a_orders AS o ON p.product_id = o.product_id
  AND o.order_date >= '2026-03-01';""",
    "t4_left_zero": """SELECT p.product_id, p.title
FROM seller_a_products AS p
LEFT JOIN seller_a_orders AS o ON p.product_id = o.product_id
  AND o.order_date >= '2026-03-01'
WHERE o.order_id IS NULL
ORDER BY p.product_id;""",
    "close_report": """SELECT b.buyer_name, r.buyer_name AS referred_by,
  (SELECT COUNT(*) FROM seller_a_orders AS o WHERE o.buyer_id = b.buyer_id) AS orders
FROM seller_a_buyers AS b
LEFT JOIN seller_a_buyers AS r ON b.referred_by_buyer_id = r.buyer_id
WHERE b.city = 'Ahmedabad'
ORDER BY b.buyer_id;""",
}


def connect():
    con = sqlite3.connect(":memory:")
    con.executescript((HERE / "seller_a_self_cross.sql").read_text(encoding="utf-8"))
    return con


def cell(v):
    return "NULL" if v is None else str(v)


def table(headers, rows):
    cells = [[cell(v) for v in r] for r in rows]
    widths = [max([len(h)] + [len(r[i]) for r in cells]) for i, h in enumerate(headers)]
    rule = "+" + "+".join("-" * (w + 2) for w in widths) + "+"

    def line(vals):
        return "| " + " | ".join(v.ljust(w) for v, w in zip(vals, widths)) + " |"

    return "\n".join([rule, line(headers), rule, *(line(r) for r in cells), rule])


def run(con, sql):
    try:
        cur = con.execute(sql)
    except sqlite3.Error as e:
        return f"Error: {e}"
    return table([d[0] for d in cur.description], cur.fetchall())


if __name__ == "__main__":
    con = connect()
    names = sys.argv[1:] or list(QUERIES)
    for n in names:
        print(f"-- {n}")
        print(run(con, QUERIES[n]))
        print()
