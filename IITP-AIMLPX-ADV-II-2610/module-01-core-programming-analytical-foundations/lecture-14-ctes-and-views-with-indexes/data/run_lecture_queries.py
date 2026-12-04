"""Run every lecture query in SQLite; paste output into lecture-script.md."""
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).parent

QUERIES = {
    "t1_cte_cities": """WITH kurta_buyers AS (
  SELECT DISTINCT o.buyer_id
  FROM seller_a_orders AS o
  INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
  WHERE p.category = 'kurta' AND o.buyer_id IS NOT NULL
)
SELECT b.city, COUNT(*) AS buyers
FROM seller_a_buyers AS b
INNER JOIN kurta_buyers AS k ON b.buyer_id = k.buyer_id
GROUP BY b.city
ORDER BY buyers DESC, b.city;""",
    "t1_cte_orders": """WITH big AS (
  SELECT o.order_id, o.quantity * p.price_rupees AS order_value_rs
  FROM seller_a_orders AS o
  INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
)
SELECT COUNT(*) AS big_orders
FROM big
WHERE order_value_rs >= 1500;""",
    "t2_view_top": """CREATE VIEW IF NOT EXISTS v_order_value AS
SELECT o.order_id, o.order_date, b.city,
  o.quantity * p.price_rupees AS order_value_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
LEFT JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id;
SELECT order_id, city, order_value_rs
FROM v_order_value
ORDER BY order_value_rs DESC, order_id
LIMIT 4;""",
    "t2_view_filter": """SELECT city, COUNT(*) AS orders
FROM v_order_value
WHERE order_value_rs >= 1000
GROUP BY city
ORDER BY orders DESC, city
LIMIT 5;""",
    "t3_explain_index": """CREATE INDEX IF NOT EXISTS idx_orders_date ON seller_a_orders(order_date);
EXPLAIN QUERY PLAN
SELECT COUNT(*) AS march_orders
FROM seller_a_orders
WHERE order_date BETWEEN '2026-03-01' AND '2026-03-31';""",
    "t3_explain_city": """CREATE INDEX IF NOT EXISTS idx_buyers_city ON seller_a_buyers(city);
EXPLAIN QUERY PLAN
SELECT buyer_id, buyer_name
FROM seller_a_buyers
WHERE city = 'Mumbai'
ORDER BY buyer_id;""",
    "t4_explain_func": """EXPLAIN QUERY PLAN
SELECT COUNT(*) AS orders_in_2026
FROM seller_a_orders
WHERE strftime('%Y', order_date) = '2026';""",
    "t4_explain_plain": """EXPLAIN QUERY PLAN
SELECT COUNT(*) AS orders_in_march
FROM seller_a_orders
WHERE order_date >= '2026-03-01' AND order_date < '2026-04-01';""",
    "t4_interp": """WITH march AS (
  SELECT o.order_id, o.quantity, p.category, p.price_rupees
  FROM seller_a_orders AS o
  INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
  WHERE o.order_date BETWEEN '2026-03-01' AND '2026-03-31'
)
SELECT category, COUNT(*) AS orders, SUM(quantity * price_rupees) AS gross_rs
FROM march
WHERE category IN ('kurta', 'jeans')
GROUP BY category
ORDER BY gross_rs DESC;""",
    "close_report": """SELECT b.city, COUNT(*) AS buyers_with_kurta
FROM seller_a_buyers AS b
WHERE b.buyer_id IN (
  SELECT o.buyer_id FROM seller_a_orders AS o
  INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
  WHERE p.category = 'kurta' AND o.buyer_id IS NOT NULL)
GROUP BY b.city
ORDER BY buyers_with_kurta DESC, b.city
LIMIT 4;""",
}


def connect():
    con = sqlite3.connect(":memory:")
    con.executescript((HERE / "seller_a_cte.sql").read_text(encoding="utf-8"))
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
    parts = [p.strip() for p in sql.split(";") if p.strip()]
    out = []
    cur = con.cursor()
    for part in parts:
        try:
            cur.execute(part)
        except sqlite3.Error as e:
            return f"Error: {e}"
        if cur.description:
            out.append(table([d[0] for d in cur.description], cur.fetchall()))
    return "\n\n".join(out)


if __name__ == "__main__":
    con = connect()
    names = sys.argv[1:] or list(QUERIES)
    for n in names:
        print(f"-- {n}")
        print(run(con, QUERIES[n]))
        print()