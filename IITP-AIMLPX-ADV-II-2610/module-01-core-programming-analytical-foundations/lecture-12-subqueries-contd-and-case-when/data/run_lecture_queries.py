"""Run every lecture query in SQLite and print the exact table output used in lecture-script.md.

Run: python3 run_lecture_queries.py            (all queries)
     python3 run_lecture_queries.py t1_above_avg   (one query by name)
Needs SQLite 3.39 or later. The same queries run in MySQL 8.0 or later.
"""
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).parent

QUERIES = {
    "t1_above_avg": """SELECT product_id, title, price_rupees
FROM seller_a_products
WHERE category = 'kurta'
  AND price_rupees > (SELECT AVG(price_rupees) FROM seller_a_products)
ORDER BY price_rupees DESC, product_id;""",
    "t1_avg_check": """SELECT ROUND(AVG(price_rupees), 1) AS avg_price, COUNT(*) AS products
FROM seller_a_products;""",
    "t1_in_subquery": """SELECT b.buyer_id, b.buyer_name
FROM seller_a_buyers AS b
WHERE b.city = 'Bengaluru' AND b.buyer_id IN (
  SELECT o.buyer_id FROM seller_a_orders AS o
  INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
  WHERE p.category = 'kurta')
ORDER BY b.buyer_id;""",
    "t1_nested_agg": """SELECT AVG(COUNT(*)) AS avg_orders
FROM seller_a_orders
GROUP BY buyer_id;""",
    "t1_derived_avg": """SELECT COUNT(*) AS buyers_with_orders, ROUND(AVG(t.orders), 1) AS avg_orders
FROM (SELECT buyer_id, COUNT(*) AS orders
      FROM seller_a_orders
      WHERE buyer_id IS NOT NULL
      GROUP BY buyer_id) AS t;""",
    "t1_derived_join": """SELECT b.buyer_name, t.orders
FROM (SELECT buyer_id, COUNT(*) AS orders
      FROM seller_a_orders GROUP BY buyer_id) AS t
INNER JOIN seller_a_buyers AS b ON b.buyer_id = t.buyer_id
WHERE t.orders >= 6
ORDER BY t.orders DESC, b.buyer_id;""",
    "t2_case_basic": """SELECT o.order_id, o.quantity * p.price_rupees AS order_value_rs,
  CASE WHEN o.quantity * p.price_rupees >= 3000 THEN 'large'
       WHEN o.quantity * p.price_rupees >= 1000 THEN 'medium'
       ELSE 'small' END AS size_bucket
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
WHERE o.order_id BETWEEN 1001 AND 1008
ORDER BY o.order_id;""",
    "t2_case_counts": """SELECT size_bucket, COUNT(*) AS orders
FROM (SELECT CASE WHEN o.quantity * p.price_rupees >= 3000 THEN 'large'
             WHEN o.quantity * p.price_rupees >= 1000 THEN 'medium'
             ELSE 'small' END AS size_bucket
      FROM seller_a_orders AS o
      INNER JOIN seller_a_products AS p ON o.product_id = p.product_id) AS t
GROUP BY size_bucket
ORDER BY orders DESC;""",
    "t2_case_order": """SELECT o.order_id, o.quantity * p.price_rupees AS order_value_rs,
  CASE WHEN o.quantity * p.price_rupees >= 1000 THEN 'medium'
       WHEN o.quantity * p.price_rupees >= 3000 THEN 'large'
       ELSE 'small' END AS size_bucket
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
WHERE o.order_id = 1005;""",
    "t2_case_no_else": """SELECT o.order_id, o.quantity * p.price_rupees AS order_value_rs,
  CASE WHEN o.quantity * p.price_rupees >= 3000 THEN 'large' END AS size_bucket
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
WHERE o.order_id BETWEEN 1001 AND 1005
ORDER BY o.order_id;""",
    "t3_null_split": """SELECT COUNT(*) AS all_orders,
  SUM(CASE WHEN discount_rs > 100 THEN 1 ELSE 0 END) AS over_100,
  SUM(CASE WHEN discount_rs <= 100 THEN 1 ELSE 0 END) AS up_to_100,
  SUM(CASE WHEN discount_rs IS NULL THEN 1 ELSE 0 END) AS no_coupon
FROM seller_a_orders;""",
    "t3_not_gt": """SELECT COUNT(*) AS orders_not_over_100
FROM seller_a_orders
WHERE NOT (discount_rs > 100);""",
    "t3_not_in_trap": """SELECT COUNT(*) AS buyers_never_ordered
FROM seller_a_buyers
WHERE buyer_id NOT IN (SELECT buyer_id FROM seller_a_orders);""",
    "t3_not_in_fix": """SELECT buyer_id, buyer_name
FROM seller_a_buyers
WHERE buyer_id NOT IN (SELECT buyer_id FROM seller_a_orders
                       WHERE buyer_id IS NOT NULL)
ORDER BY buyer_id;""",
    "t3_coalesce": """SELECT o.order_id, o.quantity * p.price_rupees AS gross_rs, o.discount_rs,
  o.quantity * p.price_rupees - o.discount_rs AS net_blank,
  o.quantity * p.price_rupees - COALESCE(o.discount_rs, 0) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
WHERE o.order_id BETWEEN 1001 AND 1006
ORDER BY o.order_id;""",
    "t3_nullif": """SELECT ROUND(AVG(delivery_days), 1) AS avg_with_zeros,
  ROUND(AVG(NULLIF(delivery_days, 0)), 1) AS avg_recorded,
  COUNT(delivery_days) AS counted_before, COUNT(NULLIF(delivery_days, 0)) AS counted_after
FROM seller_a_orders;""",
    "t4_combined": """SELECT b.city, COUNT(*) AS orders,
  SUM(o.quantity * p.price_rupees - COALESCE(o.discount_rs, 0)) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
INNER JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id
WHERE p.category = 'kurta' AND o.order_date BETWEEN '2026-03-01' AND '2026-03-31'
GROUP BY b.city
ORDER BY net_rs DESC, b.city;""",
    "t4_total_right": """SELECT COUNT(*) AS orders,
  SUM(o.quantity * p.price_rupees - COALESCE(o.discount_rs, 0)) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
INNER JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id
WHERE p.category = 'kurta' AND o.order_date BETWEEN '2026-03-01' AND '2026-03-31';""",
    "t4_bug_filter": """SELECT COUNT(*) AS orders,
  SUM(o.quantity * p.price_rupees - COALESCE(o.discount_rs, 0)) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
INNER JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id
WHERE p.category = 'kurta' OR o.order_date BETWEEN '2026-03-01' AND '2026-03-31';""",
    "t4_bug_column": """SELECT COUNT(*) AS orders,
  SUM(p.price_rupees - COALESCE(o.discount_rs, 0)) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
INNER JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id
WHERE p.category = 'kurta' AND o.order_date BETWEEN '2026-03-01' AND '2026-03-31';""",
    "t4_bug_aggregate": """SELECT COUNT(*) AS orders,
  MAX(o.quantity * p.price_rupees - COALESCE(o.discount_rs, 0)) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
INNER JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id
WHERE p.category = 'kurta' AND o.order_date BETWEEN '2026-03-01' AND '2026-03-31';""",
    "close_report": """SELECT b.city, COUNT(*) AS big_orders,
  SUM(CASE WHEN o.discount_rs IS NULL THEN 0 ELSE 1 END) AS coupon_orders,
  SUM(o.quantity * p.price_rupees - COALESCE(o.discount_rs, 0)) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
INNER JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id
WHERE o.quantity * p.price_rupees >= (SELECT AVG(price_rupees) FROM seller_a_products)
GROUP BY b.city
ORDER BY net_rs DESC, b.city;""",
}


def connect():
    con = sqlite3.connect(":memory:")
    con.executescript((HERE / "seller_a_subqueries.sql").read_text(encoding="utf-8"))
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
