# <font color='#1d4ed8'>Lecture Script: CTEs and Views with Indexes</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Name kurta buyers with `WITH` | Write a CTE that names an intermediate result with WITH<br>Interpret an unfamiliar SQL query, stating in prose what it returns | 30 |
| 2 | Save a view for order value | Build a view that encapsulates a reusable query | 28 |
| 3 | Speed filters with an index | Explain how an index changes the cost of finding a row<br>Build an index on a column used in a filter or join | 28 |
| 4 | When the engine skips the index | Explain why an index is skipped when its column is wrapped in a function | 24 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on reading `WITH kurta_buyers`; Topic 4 contrasts `EXPLAIN QUERY PLAN` with and without `strftime` on `order_date`.
> Keep index theory to one sentence: an index is a sorted shortcut for equality and range filters on the raw column.

---

## <font color='blue'>Scenario</font>

| Piece | Detail (invented for teaching) |
|:--|:--|
| Setting | A **Tata Cliq-style** fashion desk hosts Seller A's **SHOP-A** stall |
| Tables | `seller_a_products` (30 rows), `seller_a_buyers` (40 rows), `seller_a_orders` (116 rows) |
| Fixed today | Treat **today** in chat as **15 March 2026** |

The analyst reuses the same three tables you joined in Joins and enriched with subqueries last week. Today she names intermediate steps with a **CTE**, saves a **view**, and adds **indexes** before a busy March sale weekend.

> <font color="red">**🎯 Instructor Note**</font> Tata Cliq is only the setting; do not claim it uses this data. Load `data/seller_a_cte.sql` once in **MySQL Workbench** (MySQL 8.0 or later) or **SQLite** 3.39 or later.

---

## <font color='blue'>Problem Statement</font>

Seller A's analyst copied a long nested subquery into three reports. When the kurta buyer list changed, she edited one copy and forgot the other two, so Bengaluru showed **4** kurta buyers in one slide and **5** in another. A teammate saved `quantity * price` in a view but kept rewriting the join in every chart. The database team added an index on `order_date`, yet a `strftime` filter still scanned all **116** orders.

> <font color='purple'>**How do we name one intermediate table with `WITH`, save a trusted view, add indexes on filter columns, and read an unfamiliar query in plain English?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "When `order_date` is wrapped in `strftime('%Y', order_date)`, does SQLite still **SEARCH** the date index or **SCAN** the whole table?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

In Window Functions and Ranking you kept every order row with `OVER`. In Subqueries Contd and CASE WHEN you nested `SELECT` inside `WHERE` and `FROM`. Today you name a subquery once with **`WITH`**, store a **`VIEW`**, and inspect plans with **`EXPLAIN QUERY PLAN`** after **`CREATE INDEX`**.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `WITH … AS (SELECT …)` | Name an intermediate result before the main query |
| 2 | `CREATE VIEW … AS` | Save a query under a table-like name |
| 3 | `CREATE INDEX`, `EXPLAIN QUERY PLAN` | Add a shortcut on a filter column and read the plan |
| 4 | Functions on indexed columns | See when the engine cannot use the index |

Open `data/seller_a_cte.sql` and run it once. It rebuilds the three Seller A tables.

---

## <font color='blue'>How: Walking Through Seller A's March Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>WITH names<br>kurta buyers"] --> B["Topic 2<br>VIEW saves<br>order value"]
    B --> C["Topic 3<br>INDEX on<br>date and city"]
    C --> D["Topic 4<br>Function<br>skips index"]
    D --> E["Closing<br>Trusted<br>kurta list"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Name Kurta Buyers with `WITH`</font> `30 min`

> <font color='purple'>**A nested subquery in three reports is easy to mistype. How does `WITH` name the kurta buyer list once?**</font>

A **common table expression (CTE)** starts with `WITH nickname AS (` and a `SELECT` that ends with `)`. The main query can use `nickname` like a temporary table. It runs in the same order as a subquery in `FROM`, but the name makes the report easier to read.

### <font color='green'>Example: kurta buyers per city</font>

> <font color='purple'>**How many buyers in each city ordered at least one kurta?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **8** cities. Bengaluru tops with **4** buyers.

```sql
WITH kurta_buyers AS (
  SELECT DISTINCT o.buyer_id FROM seller_a_orders AS o
  JOIN seller_a_products AS p ON o.product_id = p.product_id
  WHERE p.category = 'kurta' AND o.buyer_id IS NOT NULL)
SELECT b.city, COUNT(*) AS buyers FROM seller_a_buyers AS b
JOIN kurta_buyers AS k ON b.buyer_id = k.buyer_id
GROUP BY b.city ORDER BY buyers DESC, b.city;
```

**Output**

```
+-----------+--------+
| city      | buyers |
+-----------+--------+
| Bengaluru | 4      |
| Ahmedabad | 3      |
| Delhi     | 3      |
| Hyderabad | 3      |
| Mumbai    | 3      |
| Chennai   | 2      |
| Kolkata   | 1      |
| Pune      | 1      |
+-----------+--------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1-6** `kurta_buyers` lists each `buyer_id` that bought a kurta at least once.
- **Line 9** joins that list to `seller_a_buyers` to read each buyer's city.
- **Line 11** `ORDER BY buyers DESC, b.city` breaks ties on city name.

> <font color='green'>**Result**</font> Bengaluru has **4** kurta buyers; Pune and Kolkata have **1** each.

<p align="center"><img src="images/01_kurta_buyers_by_city.png" alt="Horizontal bars: Seller A kurta buyers by city; Bengaluru 4, Ahmedabad 3, Delhi 3, Hyderabad 3, Mumbai 3, Chennai 2, Kolkata 1, Pune 1" width="900"></p>

### <font color='green'>Extending it: count large orders in a second CTE</font>

> <font color='purple'>**How many orders are worth at least ₹1,500?**</font>

```sql
WITH big AS (
  SELECT o.order_id, o.quantity * p.price_rupees AS order_value_rs
  FROM seller_a_orders AS o
  INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
)
SELECT COUNT(*) AS big_orders
FROM big
WHERE order_value_rs >= 1500;
```

**Output**

```
+------------+
| big_orders |
+------------+
| 32         |
+------------+
```

> <font color='green'>**Result**</font> **32** of **116** orders clear ₹1,500.

<p align="center"><img src="images/03_big_order_count_cte.png" alt="Bar chart: 116 total Seller A orders and 32 orders at least 1500 rupees from CTE big" width="900"></p>

### <font color='green'>Extending it: say the March kurta query in prose</font>

> <font color='purple'>**In plain words, what does the closing `WITH march` query return?**</font>

```sql
WITH march AS (
  SELECT o.quantity, p.category, p.price_rupees FROM seller_a_orders AS o
  JOIN seller_a_products AS p ON o.product_id = p.product_id
  WHERE o.order_date BETWEEN '2026-03-01' AND '2026-03-31')
SELECT category, COUNT(*) AS orders, SUM(quantity * price_rupees) AS gross_rs
FROM march WHERE category IN ('kurta', 'jeans')
GROUP BY category ORDER BY gross_rs DESC;
```

**Output**

```
+----------+--------+----------+
| category | orders | gross_rs |
+----------+--------+----------+
| kurta    | 11     | 20431    |
| jeans    | 4      | 11790    |
+----------+--------+----------+
```

#### <font color='#c2410c'>Logic Explanation</font>

- The CTE keeps only March 2026 order lines with category and price.
- The outer query keeps kurtas and jeans, counts orders, and sums `quantity * price_rupees`.
- It returns **two rows**: March kurta lines (**11** orders, **₹20,431** gross) and March jeans lines (**4** orders, **₹11,790** gross).

### <font color='purple'>Quiz 1</font>

**Question:** What does `WITH kurta_buyers AS (SELECT DISTINCT buyer_id …)` let you do?

**Options:**
- A) Store rows permanently on disk like a new table file
- B) Name an intermediate result you can join in the same query
- C) Replace every `GROUP BY` with a faster plan
- D) Skip `JOIN` because `WITH` auto-links tables

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: a CTE lives for one statement unless you save it as a view.
- **B)** Correct: the nickname works like a readable subquery in `FROM`.
- **C)** Wrong: you still need `GROUP BY` when you want one row per group.
- **D)** Wrong: you still write explicit `JOIN` keys.

---

## <font color='blue'>Topic 2: Save a View for Order Value</font> `28 min`

> <font color='purple'>**Charts keep repeating the same join. How do we save it once as a view?**</font>

A **view** is a saved `SELECT` under a name. `CREATE VIEW v_order_value AS` stores the join logic; later queries can `SELECT` from `v_order_value` like a table.

### <font color='green'>Example: create the view and read the top four orders</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Run the `CREATE VIEW` once per session, then reuse it. Expect four cities at **₹3,897**.

```sql
CREATE VIEW v_order_value AS
SELECT o.order_id, o.order_date, b.city,
  o.quantity * p.price_rupees AS order_value_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
LEFT JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id;
SELECT order_id, city, order_value_rs
FROM v_order_value
ORDER BY order_value_rs DESC, order_id
LIMIT 4;
```

**Output**

```
+----------+-----------+----------------+
| order_id | city      | order_value_rs |
+----------+-----------+----------------+
| 1003     | Pune      | 3897           |
| 1068     | Bengaluru | 3897           |
| 1101     | Kolkata   | 3897           |
| 1110     | Hyderabad | 3897           |
+----------+-----------+----------------+
```

> <font color='green'>**Result**</font> The view holds **116** rows; the largest tied orders are **₹3,897**.

### <font color='green'>Extending it: cities with many ₹1,000+ orders</font>

```sql
SELECT city, COUNT(*) AS orders
FROM v_order_value
WHERE order_value_rs >= 1000
GROUP BY city
ORDER BY orders DESC, city
LIMIT 5;
```

**Output**

```
+-----------+--------+
| city      | orders |
+-----------+--------+
| Bengaluru | 10     |
| Delhi     | 9      |
| Chennai   | 8      |
| Hyderabad | 8      |
| Pune      | 8      |
+-----------+--------+
```

<p align="center"><img src="images/05_view_order_value_hist.png" alt="Histogram of order value rupees from Seller A view v_order_value across 116 orders" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** After `CREATE VIEW v_order_value AS SELECT …`, what is true?

**Options:**
- A) The view copies all rows into a new physical table file you must refresh nightly
- B) The view stores the query text; `SELECT` from the view reruns that query
- C) Views cannot be used in `WHERE` or `GROUP BY`
- D) You must drop the base tables once the view exists

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: a standard view is not a separate stored copy of rows.
- **B)** Correct: it encapsulates the reusable query.
- **C)** Wrong: you filter and group on view columns like any table.
- **D)** Wrong: base tables stay; the view reads them.

---

## <font color='blue'>Topic 3: Speed Filters with an Index</font> `28 min`

> <font color='purple'>**Why add an index on `order_date` when the table has only 116 rows?**</font>

An **index** is a sorted lookup on a column. For a filter or join on that column, the engine can **search** the index instead of reading every row. On small class tables the time saved is tiny, but the **plan** shows the idea you will see on larger Seller A exports.

### <font color='green'>Example: index on order_date</font>

```sql
CREATE INDEX idx_orders_date ON seller_a_orders(order_date);
EXPLAIN QUERY PLAN
SELECT COUNT(*) AS march_orders
FROM seller_a_orders
WHERE order_date BETWEEN '2026-03-01' AND '2026-03-31';
```

**Output**

```
+----+--------+---------+---------------------------------------------------------------------------------------------+
| id | parent | notused | detail                                                                                      |
+----+--------+---------+---------------------------------------------------------------------------------------------+
| 3  | 0      | 150     | SEARCH seller_a_orders USING COVERING INDEX idx_orders_date (order_date>? AND order_date<?) |
+----+--------+---------+---------------------------------------------------------------------------------------------+
```

> <font color='green'>**Result**</font> SQLite **SEARCH**es the date index for the March range.

### <font color='green'>Extending it: index on buyer city</font>

```sql
CREATE INDEX idx_buyers_city ON seller_a_buyers(city);
EXPLAIN QUERY PLAN
SELECT buyer_id, buyer_name
FROM seller_a_buyers
WHERE city = 'Mumbai'
ORDER BY buyer_id;
```

**Output**

```
+----+--------+---------+-------------------------------------------------------------+
| id | parent | notused | detail                                                      |
+----+--------+---------+-------------------------------------------------------------+
| 4  | 0      | 62      | SEARCH seller_a_buyers USING INDEX idx_buyers_city (city=?) |
| 14 | 0      | 0       | USE TEMP B-TREE FOR ORDER BY                                |
+----+--------+---------+-------------------------------------------------------------+
```

### <font color='purple'>Quiz 3</font>

**Question:** When is an index on `city` most helpful?

**Options:**
- A) When you filter or join on `city = 'Mumbai'` without wrapping `city` in a function
- B) When you select every column with `SELECT *` and never use `WHERE`
- C) When you rename the column in the `SELECT` list only
- D) When you insert rows one at a time without filters

**Correct Answer:** A

**Explanation:**
- **A)** Correct: indexes support lookups on the stored column value.
- **B)** Wrong: full scans still read all rows.
- **C)** Wrong: aliases in `SELECT` do not create index entries.
- **D)** Wrong: inserts do not replace filter paths.

---

## <font color='blue'>Topic 4: When the Engine Skips the Index</font> `24 min`

> <font color='purple'>**We indexed `order_date`, so why is the yearly filter slow?**</font>

If you wrap an indexed column in a **function**, the engine often cannot use the index on the raw column. Compare a plain range on `order_date` with `strftime('%Y', order_date)`.

### <font color='green'>Example: function on order_date</font>

```sql
EXPLAIN QUERY PLAN
SELECT COUNT(*) AS orders_in_2026
FROM seller_a_orders
WHERE strftime('%Y', order_date) = '2026';
```

**Output**

```
+----+--------+---------+-----------------------------------------------------------+
| id | parent | notused | detail                                                    |
+----+--------+---------+-----------------------------------------------------------+
| 3  | 0      | 210     | SCAN seller_a_orders USING COVERING INDEX idx_orders_date |
+----+--------+---------+-----------------------------------------------------------+
```

### <font color='green'>Extending it: plain range on the same column</font>

```sql
EXPLAIN QUERY PLAN
SELECT COUNT(*) AS orders_in_march
FROM seller_a_orders
WHERE order_date >= '2026-03-01' AND order_date < '2026-04-01';
```

**Output**

```
+----+--------+---------+---------------------------------------------------------------------------------------------+
| id | parent | notused | detail                                                                                      |
+----+--------+---------+---------------------------------------------------------------------------------------------+
| 3  | 0      | 150     | SEARCH seller_a_orders USING COVERING INDEX idx_orders_date (order_date>? AND order_date<?) |
+----+--------+---------+---------------------------------------------------------------------------------------------+
```

<p align="center"><img src="images/04_index_plain_vs_function.png" alt="Diagram: Seller A order_date filter with BETWEEN uses SEARCH on idx_orders_date; strftime on order_date leads to SCAN" width="900"></p>

<p align="center"><img src="images/02_march_gross_by_category.png" alt="Bars of March 2026 gross rupees by top Seller A categories from CTE march" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Why does `WHERE strftime('%Y', order_date) = '2026'` skip the index on `order_date`?

**Options:**
- A) `strftime` changes the storage engine to read-only mode
- B) The index stores raw `order_date` values, not the result of `strftime` on each row
- C) Indexes work only on text columns, not dates
- D) `EXPLAIN` always prints SCAN even when an index is used

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: the database stays writable.
- **B)** Correct: the lookup must match how values are stored in the index.
- **C)** Wrong: date columns can be indexed.
- **D)** Wrong: `SEARCH USING INDEX` appears when the index is used.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The analyst's mismatched kurta lists came from copying nested subqueries. A view now holds order value, indexes sit on `order_date` and `city`, and she reads plans before blaming "the database is slow."

> <font color='purple'>**What is the trusted kurta buyer count for the top four cities?**</font>

```sql
SELECT b.city, COUNT(*) AS buyers_with_kurta
FROM seller_a_buyers AS b
WHERE b.buyer_id IN (
  SELECT o.buyer_id FROM seller_a_orders AS o
  INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
  WHERE p.category = 'kurta' AND o.buyer_id IS NOT NULL)
GROUP BY b.city
ORDER BY buyers_with_kurta DESC, b.city
LIMIT 4;
```

**Output**

```
+-----------+-------------------+
| city      | buyers_with_kurta |
+-----------+-------------------+
| Bengaluru | 4                 |
| Ahmedabad | 3                 |
| Delhi     | 3                 |
| Hyderabad | 3                 |
+-----------+-------------------+
```

### <font color='green'>Outcome</font>

| | Before | After |
|:--|:-:|:-:|
| Kurta buyer logic | Copied nested subqueries | One `WITH kurta_buyers` CTE |
| Order value join | Rewritten in every chart | `v_order_value` view |
| March date filter plan | Unchecked | `SEARCH` on `idx_orders_date` |
| Year filter on `order_date` | Assumed index helps | `SCAN` when `strftime` wraps the column |

> <font color='green'>**Therefore,**</font> Name intermediate steps with `WITH`, save trusted joins as views, index columns you filter on, and write filters on the raw column when you want the index. Read unfamiliar queries by following CTEs from the inside out.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **SCAN** (full table scan on rows) because `strftime` hides the raw `order_date` from the index.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Write a CTE that names an intermediate result with WITH | `WITH name AS (SELECT …)` then use `name` in the main query |
| Build a view that encapsulates a reusable query | `CREATE VIEW … AS` stores the SELECT for later use |
| Explain how an index changes the cost of finding a row | A sorted index allows SEARCH instead of reading every row |
| Build an index on a column used in a filter or join | `CREATE INDEX … ON table(column)` before filtering on that column |
| Explain why an index is skipped when its column is wrapped in a function | The index holds raw values, not transformed expressions |
| Interpret an unfamiliar SQL query, stating in prose what it returns | Read each CTE, then the outer `SELECT`, `WHERE`, and `GROUP BY` |
| **Practical value** | Seller A reports stay aligned when one named step and one view feed every dashboard |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.