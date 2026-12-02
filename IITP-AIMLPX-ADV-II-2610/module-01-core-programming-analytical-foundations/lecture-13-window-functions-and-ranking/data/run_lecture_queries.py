"""Run every lecture query in SQLite and print the exact table output used in lecture-script.md.

Run: python3 run_lecture_queries.py            (all queries)
     python3 run_lecture_queries.py t1_group_two   (one query by name)
Needs SQLite 3.39 or later. The same queries run in MySQL 8.0 or later.
"""
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).parent

QUERIES = {
    "t1_group_two": """SELECT city, COUNT(*) AS orders, SUM(order_value_rs) AS city_total
FROM seller_a_sales
WHERE city IN ('Ahmedabad', 'Chennai')
GROUP BY city
ORDER BY city;""",
    "t1_over_two": """SELECT order_id, city, order_value_rs,
  SUM(order_value_rs) OVER (PARTITION BY city) AS city_total
FROM seller_a_sales
WHERE city IN ('Ahmedabad', 'Chennai')
ORDER BY city, order_id;""",
    "t1_share": """SELECT order_id, order_value_rs,
  SUM(order_value_rs) OVER (PARTITION BY city) AS city_total,
  ROUND(100.0 * order_value_rs / SUM(order_value_rs) OVER (PARTITION BY city), 1) AS pct_of_city
FROM seller_a_sales
WHERE city = 'Ahmedabad'
ORDER BY order_id;""",
    "t1_count_max": """SELECT order_id, order_value_rs,
  COUNT(*) OVER (PARTITION BY city) AS orders_in_city,
  MAX(order_value_rs) OVER (PARTITION BY city) AS city_best
FROM seller_a_sales
WHERE city = 'Ahmedabad'
ORDER BY order_id;""",
    "t2_row_number": """SELECT order_id, category, order_value_rs,
  ROW_NUMBER() OVER (PARTITION BY category ORDER BY order_value_rs DESC) AS rn
FROM seller_a_sales
WHERE order_id BETWEEN 1001 AND 1012
ORDER BY category, rn;""",
    "t2_three_functions": """SELECT order_id, category, order_value_rs,
  ROW_NUMBER() OVER (PARTITION BY category ORDER BY order_value_rs DESC) AS rn,
  RANK() OVER (PARTITION BY category ORDER BY order_value_rs DESC) AS rk,
  DENSE_RANK() OVER (PARTITION BY category ORDER BY order_value_rs DESC) AS dr
FROM seller_a_sales
WHERE order_id BETWEEN 1001 AND 1012
ORDER BY category, rn;""",
    "t2_no_partition": """SELECT order_id, category, order_value_rs,
  ROW_NUMBER() OVER (ORDER BY order_value_rs DESC) AS rn
FROM seller_a_sales
WHERE order_id BETWEEN 1001 AND 1012
ORDER BY rn;""",
    "t2_rank_cities": """SELECT city, SUM(order_value_rs) AS city_total,
  RANK() OVER (ORDER BY SUM(order_value_rs) DESC) AS city_rank
FROM seller_a_sales
GROUP BY city
ORDER BY city_rank;""",
    "t3_ties_bag": """SELECT order_id, order_value_rs,
  ROW_NUMBER() OVER (ORDER BY order_value_rs DESC, order_id) AS rn,
  RANK() OVER (ORDER BY order_value_rs DESC) AS rk,
  DENSE_RANK() OVER (ORDER BY order_value_rs DESC) AS dr
FROM seller_a_sales
WHERE category = 'bag'
ORDER BY rn;""",
    "t3_top2_row_number": """SELECT category, order_id, order_value_rs, rn
FROM (SELECT category, order_id, order_value_rs,
        ROW_NUMBER() OVER (PARTITION BY category ORDER BY order_value_rs DESC, order_id) AS rn
      FROM seller_a_sales) AS ranked
WHERE rn <= 2
ORDER BY category, rn;""",
    "t3_where_error": """SELECT category, order_id, order_value_rs
FROM seller_a_sales
WHERE ROW_NUMBER() OVER (PARTITION BY category ORDER BY order_value_rs DESC) <= 2;""",
    "t3_top2_rank_counts": """SELECT category, COUNT(*) AS rows_kept
FROM (SELECT category,
        RANK() OVER (PARTITION BY category ORDER BY order_value_rs DESC) AS rk
      FROM seller_a_sales) AS ranked
WHERE rk <= 2
GROUP BY category
ORDER BY category;""",
    "t4_wrong_total": """SELECT order_id, category, order_value_rs, category_total
FROM (SELECT order_id, category, order_value_rs,
        SUM(order_value_rs) OVER () AS category_total
      FROM seller_a_sales) AS t
WHERE order_id BETWEEN 1001 AND 1005
ORDER BY order_id;""",
    "t4_fixed_total": """SELECT order_id, category, order_value_rs, category_total
FROM (SELECT order_id, category, order_value_rs,
        SUM(order_value_rs) OVER (PARTITION BY category) AS category_total
      FROM seller_a_sales) AS t
WHERE order_id BETWEEN 1001 AND 1005
ORDER BY order_id;""",
    "t4_group_check": """SELECT category, SUM(order_value_rs) AS category_total
FROM seller_a_sales
GROUP BY category
ORDER BY category;""",
    "t4_rank_no_partition": """SELECT COUNT(*) AS rows_kept
FROM (SELECT ROW_NUMBER() OVER (ORDER BY order_value_rs DESC, order_id) AS rn
      FROM seller_a_sales) AS ranked
WHERE rn <= 2;""",
    "t4_rank_with_partition": """SELECT COUNT(*) AS rows_kept
FROM (SELECT ROW_NUMBER() OVER (PARTITION BY category
                                ORDER BY order_value_rs DESC, order_id) AS rn
      FROM seller_a_sales) AS ranked
WHERE rn <= 2;""",
    "close_report": """SELECT category, order_id, order_value_rs, rn,
  ROUND(100.0 * order_value_rs / category_total, 1) AS pct_of_category
FROM (SELECT category, order_id, order_value_rs,
        ROW_NUMBER() OVER (PARTITION BY category ORDER BY order_value_rs DESC, order_id) AS rn,
        SUM(order_value_rs) OVER (PARTITION BY category) AS category_total
      FROM seller_a_sales) AS ranked
WHERE rn <= 2
ORDER BY category, rn;""",
}


def connect():
    con = sqlite3.connect(":memory:")
    con.executescript((HERE / "seller_a_sales.sql").read_text(encoding="utf-8"))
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
