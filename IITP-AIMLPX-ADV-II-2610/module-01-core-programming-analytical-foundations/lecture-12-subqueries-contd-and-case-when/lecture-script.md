# <font color='#1d4ed8'>Lecture Script: Subqueries Contd and CASE WHEN</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Use one query's answer inside another | Filter rows using a subquery in the WHERE clause<br>Query a derived table defined in the FROM clause | 30 |
| 2 | Label orders as small, medium or large | Write conditional logic into a query using a CASE expression | 22 |
| 3 | Handle empty discounts and zero placeholders | Predict the result of a comparison involving NULL<br>Apply COALESCE and NULLIF to control how nulls appear in query output | 28 |
| 4 | Build the March kurta report and fix wrong versions | Write a single query combining a join, a filter and an aggregate to answer a business question<br>Debug a SQL query that runs but returns the wrong answer by correcting a column, filter or aggregate | 30 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 holds two objectives, so keep the `IN` example short and let learners spend the time on the derived table.
> In Topic 3 spend the time on the three-way split of a `NULL` comparison, and in Topic 4 on spotting which of the three bugs a wrong total points to.

---

## <font color='blue'>Scenario</font>

A **Tata CLiQ-style fashion marketplace** asks Seller A for a Tuesday report. Seller A's analyst built a first draft by hand, then rebuilt each line with one query.

| First draft (typed or read by eye) | Checked version (one query) |
|:--|:--|
| Average price typed in as ₹762 | A query inside the query works it out |
| Orders sorted into small, medium and large by eye | One expression labels every order |
| "Buyers who never ordered" list is empty | The list shows the 4 buyers who never ordered |
| Net revenue is blank for orders with no coupon | Blank coupons count as ₹0 |
| March kurta report shows 63 orders | It shows the 11 real orders |

The tables are the same three from the Joins session: `seller_a_products` (30 rows), `seller_a_buyers` (36 rows) and `seller_a_orders` (120 rows). Each order now also carries `discount_rs` (coupon rupees, empty when no coupon) and `delivery_days`.

> <font color="red">**🎯 Instructor Note**</font> The marketplace is only the setting; do not claim any company uses this data. It is invented for teaching. Use **MySQL Workbench** with **MySQL 8.0** or later, or **SQLite** 3.39 or later; load `data/seller_a_subqueries.sql` first. Treat **today** in chat as **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Seller A's analyst typed the average price as ₹762 into her filter, so the list went stale the day a price changed. Her "buyers who never ordered" list came back empty, although 4 buyers have never placed an order. Net revenue was blank for the 77 orders that used no coupon, and a delivery average looked fast because nine "0" placeholders were counted as real days. Her final March kurta report ran without any error and showed ₹87,693 from 63 orders. The real figure is ₹19,831 from 11 orders.

> <font color='purple'>**How do we use one query's answer inside another, label rows by a rule, handle empty values, and prove that a query which runs is also right?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Seller A has 120 orders and 26 have a discount over ₹100. How many rows does WHERE NOT (discount_rs > 100) return: 17, 94 or 120?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You joined three tables in Joins: Combining Multiple Tables, grouped rows in Aggregation and GROUP BY, tested empty cells with `IS NULL` in Text and Dates with Calculated Columns, and wrote a query inside a `SELECT` list in Self and Cross Joins with Subqueries. This session moves queries into `WHERE` and `FROM`, and adds `CASE`.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `WHERE ... (SELECT ...)`, `IN (SELECT ...)`, `FROM (SELECT ...) AS t` | Let one query feed a filter or act as a table |
| 2 | `CASE WHEN ... THEN ... ELSE ... END` | Return a different value by rule for each row |
| 3 | `IS NULL`, `NOT IN`, `COALESCE`, `NULLIF` | Predict `NULL` tests and control how empty values show |
| 4 | Join, `WHERE`, `SUM`, `GROUP BY` in one query | Answer a business question, then debug a wrong answer |

Open `data/seller_a_subqueries.sql` in Workbench or SQLite and run it once. It builds the three tables.

---

## <font color='blue'>How: Walking Through the Tuesday Report</font>

```mermaid
flowchart LR
    A["Topic 1<br>Subquery in<br>WHERE and FROM"] --> B["Topic 2<br>CASE WHEN<br>buckets"]
    B --> C["Topic 3<br>NULL, COALESCE<br>and NULLIF"]
    C --> D["Topic 4<br>One query,<br>then debug"]
    D --> E["Closing<br>A report that<br>is right"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Use One Query's Answer Inside Another</font> `30 min`

> <font color='purple'>**The average price must not be typed into the filter. How do we let a query work it out and hand it to the WHERE clause?**</font>

In Self and Cross Joins with Subqueries you put a bracketed `SELECT` in the `SELECT` list. The same bracketed query can also sit in the `WHERE` clause, where it supplies a value or a list for the filter. It runs first, and the outer query uses its answer.

### <font color='green'>Example: kurtas above the average price</font>

> <font color='purple'>**Which kurtas cost more than the average price of all 30 products?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **4** kurtas. The average is about ₹762, so a ₹749 kurta stays out and a ₹799 kurta comes in. A common wrong guess is that all 7 kurtas qualify.

```sql
SELECT product_id, title, price_rupees
FROM seller_a_products
WHERE category = 'kurta'
  AND price_rupees > (SELECT AVG(price_rupees) FROM seller_a_products)
ORDER BY price_rupees DESC, product_id;
```

**Output**

```
+------------+------------------------+--------------+
| product_id | title                  | price_rupees |
+------------+------------------------+--------------+
| 28         | Orange Anarkali Kurta  | 1799         |
| 6          | Maroon Silk Kurta      | 1499         |
| 5          | Chikankari Kurta White | 1199         |
| 3          | Festival Kurta Green   | 799          |
+------------+------------------------+--------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `category = 'kurta'` keeps kurtas only, as in Relational Databases and SELECT Queries.
- **Line 4** the bracketed `SELECT AVG(price_rupees)` returns one number. `price_rupees >` compares each kurta's price with it.
- **Line 5** `ORDER BY` puts the dearest first, with `product_id` as the tie-breaker.

> <font color='green'>**Result**</font> Four kurtas are above the average: ₹1799, ₹1499, ₹1199 and ₹799. When prices change, the filter changes with them.

<p align="center"><img src="images/01_kurtas_vs_average_price.png" alt="Bars of seven kurta prices with a dashed line at the average product price of 761.7 rupees; four kurtas at 799, 1199, 1499 and 1799 rupees are above the line and shown in green" width="900"></p>

### <font color='green'>Extending it: run the inner query on its own</font>

> <font color='purple'>**What number does the inner query hand to the filter?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect one row with about 761.7 and 30 products. Running the inner part alone is the quickest way to check a subquery.

```sql
SELECT ROUND(AVG(price_rupees), 1) AS avg_price, COUNT(*) AS products
FROM seller_a_products;
```

**Output**

```
+-----------+----------+
| avg_price | products |
+-----------+----------+
| 761.7     | 30       |
+-----------+----------+
```

> <font color='green'>**Result**</font> The inner query gives **761.7** over **30** products. A kurta at ₹749 is below it, and one at ₹799 is above it.

### <font color='green'>Extending it: a subquery that returns a list</font>

> <font color='purple'>**Which Bengaluru buyers have ordered a kurta?**</font>

When the inner query returns a column of ids, `IN` checks whether the outer id is in that list.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **4** of the 5 Bengaluru buyers. Ask learners which kind of buyer would be missing.

```sql
SELECT b.buyer_id, b.buyer_name
FROM seller_a_buyers AS b
WHERE b.city = 'Bengaluru' AND b.buyer_id IN (
  SELECT o.buyer_id FROM seller_a_orders AS o
  INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
  WHERE p.category = 'kurta')
ORDER BY b.buyer_id;
```

**Output**

```
+----------+--------------+
| buyer_id | buyer_name   |
+----------+--------------+
| 2        | Meera Nair   |
| 10       | Kabir Shah   |
| 26       | Vikram Menon |
| 34       | Neha Shah    |
+----------+--------------+
```

> <font color='green'>**Result**</font> Four Bengaluru buyers have a kurta order: Meera Nair, Kabir Shah, Vikram Menon and Neha Shah. The fifth buyer has none.

### <font color='green'>Extending it: an average of counts</font>

> <font color='purple'>**How many orders does a buyer place on average?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect an error. An aggregate cannot sit inside another aggregate in one `SELECT`. Workbench reports Error Code 1111, "Invalid use of group function".

```sql
SELECT AVG(COUNT(*)) AS avg_orders
FROM seller_a_orders
GROUP BY buyer_id;
```

**Output**

```
Error: misuse of aggregate function COUNT()
```

> <font color='green'>**Result**</font> `AVG(COUNT(*))` fails because `COUNT` and `AVG` would have to run in two stages. A **derived table** supplies the second stage.

### <font color='green'>Extending it: a query in the FROM clause</font>

> <font color='purple'>**How do we count orders per buyer first, and then average those counts?**</font>

A derived table is a `SELECT` in the `FROM` clause. It must have its own nickname, here `t`, and the outer query treats it like a small table.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect one row: **32** buyers and about **3.6** orders each. SQLite lets you skip the nickname, but MySQL stops with Error 1248, "Every derived table must have its own alias".

```sql
SELECT COUNT(*) AS buyers_with_orders, ROUND(AVG(t.orders), 1) AS avg_orders
FROM (SELECT buyer_id, COUNT(*) AS orders
      FROM seller_a_orders
      WHERE buyer_id IS NOT NULL
      GROUP BY buyer_id) AS t;
```

**Output**

```
+--------------------+------------+
| buyers_with_orders | avg_orders |
+--------------------+------------+
| 32                 | 3.6        |
+--------------------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2-5** the bracketed query counts orders for each buyer. `WHERE buyer_id IS NOT NULL` leaves out guest orders, which have no buyer.
- **Line 5** `AS t` names the derived table.
- **Line 1** the outer query counts the rows of `t` and averages its `orders` column.

> <font color='green'>**Result**</font> **32** buyers have placed orders, and the average is **3.6** orders per buyer. The other 4 buyers never ordered.

### <font color='green'>Extending it: join a derived table to buyers</font>

> <font color='purple'>**Which buyers placed six or more orders, by name?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **5** buyers. Isha Das should lead. The tie-breaker is `buyer_id`.

```sql
SELECT b.buyer_name, t.orders
FROM (SELECT buyer_id, COUNT(*) AS orders
      FROM seller_a_orders GROUP BY buyer_id) AS t
INNER JOIN seller_a_buyers AS b ON b.buyer_id = t.buyer_id
WHERE t.orders >= 6
ORDER BY t.orders DESC, b.buyer_id;
```

**Output**

```
+-------------+--------+
| buyer_name  | orders |
+-------------+--------+
| Isha Das    | 8      |
| Meera Das   | 7      |
| Neha Shah   | 7      |
| Meera Patel | 6      |
| Sneha Rao   | 6      |
+-------------+--------+
```

> <font color='green'>**Result**</font> Five buyers placed six or more orders, and Isha Das leads with **8**. A derived table can be joined like any other table.

### <font color='purple'>Quiz 1</font>

**Question:** Which `WHERE` clause lists the kurtas priced above the average price of all products, without typing the average?

**Options:**
- A) `WHERE price_rupees > AVG(price_rupees)`
- B) `WHERE price_rupees > 762`
- C) `WHERE price_rupees > (SELECT AVG(price_rupees) FROM seller_a_products)`
- D) `WHERE price_rupees IN (SELECT AVG(price_rupees) FROM seller_a_products)`

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: an aggregate cannot be used directly in `WHERE`, and the server returns an error.
- **B)** Wrong: it works today, but the typed number goes stale when a price changes.
- **C)** Correct: the bracketed query returns 761.7, and the filter keeps prices above it.
- **D)** Wrong: `IN` needs an equal match, and no product costs exactly 761.7, so no row returns.

---

## <font color='blue'>Topic 2: Label Orders as Small, Medium or Large</font> `22 min`

> <font color='purple'>**Each order needs a size label by rule, not by eye. How do we put an if-else rule inside a query?**</font>

A **CASE** expression works like if, elif and else in Python from Variables and Condition Logic in Colab. SQL checks each `WHEN` from top to bottom and returns the `THEN` value of the first one that is true. If none is true, it returns the `ELSE` value.

### <font color='green'>Example: three size labels</font>

> <font color='purple'>**Which size label does each of orders 1001 to 1008 get?**</font>

An order is **large** at ₹3,000 or more, **medium** from ₹1,000 up to ₹3,000, and **small** below ₹1,000.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect orders 1003 and 1005 to be large, 1001 and 1007 medium, and the other four small. Ask learners to predict order 1004 at ₹999.

```sql
SELECT o.order_id, o.quantity * p.price_rupees AS order_value_rs,
  CASE WHEN o.quantity * p.price_rupees >= 3000 THEN 'large'
       WHEN o.quantity * p.price_rupees >= 1000 THEN 'medium'
       ELSE 'small' END AS size_bucket
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
WHERE o.order_id BETWEEN 1001 AND 1008
ORDER BY o.order_id;
```

**Output**

```
+----------+----------------+-------------+
| order_id | order_value_rs | size_bucket |
+----------+----------------+-------------+
| 1001     | 1199           | medium      |
| 1002     | 598            | small       |
| 1003     | 3897           | large       |
| 1004     | 999            | small       |
| 1005     | 3598           | large       |
| 1006     | 649            | small       |
| 1007     | 1498           | medium      |
| 1008     | 897            | small       |
+----------+----------------+-------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `o.quantity * p.price_rupees` is the order value, as in Text and Dates with Calculated Columns.
- **Lines 2-4** `CASE` tests the highest bucket first, then the next, and `ELSE 'small'` catches everything else.
- **Line 4** `END AS size_bucket` closes the expression and names the new column.

> <font color='green'>**Result**</font> Orders 1003 (₹3,897) and 1005 (₹3,598) are large, orders 1001 and 1007 are medium, and the rest are small. An order of ₹999 stays small.

### <font color='green'>Extending it: count orders in each bucket</font>

> <font color='purple'>**How many listed orders fall in each bucket?**</font>

To count by label, the label must be a column. Wrap the `CASE` query as a derived table and group by its `size_bucket`.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect three rows adding to **116** listed orders. Small should be the largest group and large the smallest.

```sql
SELECT size_bucket, COUNT(*) AS orders
FROM (SELECT CASE WHEN o.quantity * p.price_rupees >= 3000 THEN 'large'
             WHEN o.quantity * p.price_rupees >= 1000 THEN 'medium'
             ELSE 'small' END AS size_bucket
      FROM seller_a_orders AS o
      INNER JOIN seller_a_products AS p ON o.product_id = p.product_id) AS t
GROUP BY size_bucket
ORDER BY orders DESC;
```

**Output**

```
+-------------+--------+
| size_bucket | orders |
+-------------+--------+
| small       | 56     |
| medium      | 50     |
| large       | 10     |
+-------------+--------+
```

> <font color='green'>**Result**</font> There are 56 small, 50 medium and 10 large orders, which add up to 116.

<p align="center"><img src="images/02_order_size_buckets.png" alt="Bars of order counts by size bucket: small 56, medium 50 and large 10" width="900"></p>

### <font color='green'>Extending it: the order of the WHEN lines</font>

> <font color='purple'>**What label does order 1005 (₹3,598) get if the medium test is written first?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. Expect **medium**: 3,598 is at least 1,000, so the first `WHEN` wins and the large test is never reached.

```sql
SELECT o.order_id, o.quantity * p.price_rupees AS order_value_rs,
  CASE WHEN o.quantity * p.price_rupees >= 1000 THEN 'medium'
       WHEN o.quantity * p.price_rupees >= 3000 THEN 'large'
       ELSE 'small' END AS size_bucket
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
WHERE o.order_id = 1005;
```

**Output**

```
+----------+----------------+-------------+
| order_id | order_value_rs | size_bucket |
+----------+----------------+-------------+
| 1005     | 3598           | medium      |
+----------+----------------+-------------+
```

> <font color='green'>**Result**</font> The order is labelled **medium**, although it is large. Write the tightest rule first.

> <font color='#b45309'>**Common mistake**</font> `CASE` stops at the first true `WHEN`. List the highest bucket first when the tests overlap.

### <font color='green'>Extending it: a CASE without ELSE</font>

> <font color='purple'>**What does a row show if no WHEN is true and there is no ELSE?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `NULL` for the three orders under ₹3,000 and `large` for orders 1003 and 1005.

```sql
SELECT o.order_id, o.quantity * p.price_rupees AS order_value_rs,
  CASE WHEN o.quantity * p.price_rupees >= 3000 THEN 'large' END AS size_bucket
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
WHERE o.order_id BETWEEN 1001 AND 1005
ORDER BY o.order_id;
```

**Output**

```
+----------+----------------+-------------+
| order_id | order_value_rs | size_bucket |
+----------+----------------+-------------+
| 1001     | 1199           | NULL        |
| 1002     | 598            | NULL        |
| 1003     | 3897           | large       |
| 1004     | 999            | NULL        |
| 1005     | 3598           | large       |
+----------+----------------+-------------+
```

> <font color='green'>**Result**</font> Rows with no matching `WHEN` get `NULL`. Add an `ELSE` so every row has a label.

### <font color='purple'>Quiz 2</font>

**Question:** A `CASE` lists `WHEN value >= 1000 THEN 'medium'` before `WHEN value >= 3000 THEN 'large'`, with `ELSE 'small'`. What label does an order of ₹3,598 get?

**Options:**
- A) large
- B) medium
- C) small
- D) NULL

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: the large test sits second, and it is never reached once the first `WHEN` is true.
- **B)** Correct: 3,598 is at least 1,000, so the first `WHEN` is true and returns medium.
- **C)** Wrong: `ELSE` runs only when no `WHEN` is true, and the first one is true.
- **D)** Wrong: an `ELSE` exists, and a `WHEN` is true anyway, so the result is not empty.

---

## <font color='blue'>Topic 3: Handle Empty Discounts and Zero Placeholders</font> `28 min`

> <font color='purple'>**The discount column is empty for 77 orders. What does a comparison like "over ₹100" do with an empty cell?**</font>

An empty cell is `NULL`, which means "unknown". You met `= NULL` in Joins: Combining Multiple Tables, where it never matched. The same holds for `>`, `<=` and `<>`: a test on an unknown value is neither true nor false, and `WHERE` keeps only rows where the test is true.

### <font color='green'>Example: three groups, not two</font>

> <font color='purple'>**How many orders have a discount over ₹100, ₹100 or less, or no coupon at all?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect the three counts to add up to **120**. Ask learners to guess how many orders are "not over 100".

```sql
SELECT COUNT(*) AS all_orders,
  SUM(CASE WHEN discount_rs > 100 THEN 1 ELSE 0 END) AS over_100,
  SUM(CASE WHEN discount_rs <= 100 THEN 1 ELSE 0 END) AS up_to_100,
  SUM(CASE WHEN discount_rs IS NULL THEN 1 ELSE 0 END) AS no_coupon
FROM seller_a_orders;
```

**Output**

```
+------------+----------+-----------+-----------+
| all_orders | over_100 | up_to_100 | no_coupon |
+------------+----------+-----------+-----------+
| 120        | 26       | 17        | 77        |
+------------+----------+-----------+-----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2-3** `CASE` gives 1 to a row that passes the test and 0 to the rest, and `SUM` adds the ones. A `NULL` row fails both `>` and `<=`, so it is counted by neither.
- **Line 4** `IS NULL` is the test that does recognise the empty cell.

> <font color='green'>**Result**</font> There are 26 + 17 + 77 = **120** orders. Every order lands in exactly one group, and the 77 empty ones are in neither of the first two.

### <font color='green'>Extending it: NOT does not rescue a NULL</font>

> <font color='purple'>**If 26 orders are over ₹100, does NOT (discount_rs > 100) return the other 94?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. Expect **17**, not 94: `NOT` of an unknown value is still unknown.

```sql
SELECT COUNT(*) AS orders_not_over_100
FROM seller_a_orders
WHERE NOT (discount_rs > 100);
```

**Output**

```
+---------------------+
| orders_not_over_100 |
+---------------------+
| 17                  |
+---------------------+
```

> <font color='green'>**Result**</font> The query returns **17** rows. The 77 orders with no coupon are dropped by `> 100` and again by `NOT (> 100)`.

<p align="center"><img src="images/03_discount_nulls_and_delivery_average.png" alt="Left panel: discount_rs on 120 orders split into 26 over 100 rupees, 17 up to 100 rupees and 77 with no coupon. Right panel: average delivery days 3.8 with zeros kept and 4.1 after NULLIF turns zeros into NULL" width="900"></p>

### <font color='green'>Extending it: the NOT IN trap</font>

> <font color='purple'>**Which buyers have never ordered, using NOT IN on the orders table?**</font>

Five orders are guest checkouts, so `buyer_id` in orders holds `NULL` for them. `buyer_id NOT IN (1, 2, NULL)` can never be true, because the test against `NULL` is unknown.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. Expect **0**, even though 4 buyers have never ordered.

```sql
SELECT COUNT(*) AS buyers_never_ordered
FROM seller_a_buyers
WHERE buyer_id NOT IN (SELECT buyer_id FROM seller_a_orders);
```

**Output**

```
+----------------------+
| buyers_never_ordered |
+----------------------+
| 0                    |
+----------------------+
```

```sql
SELECT buyer_id, buyer_name
FROM seller_a_buyers
WHERE buyer_id NOT IN (SELECT buyer_id FROM seller_a_orders
                       WHERE buyer_id IS NOT NULL)
ORDER BY buyer_id;
```

**Output**

```
+----------+--------------+
| buyer_id | buyer_name   |
+----------+--------------+
| 5        | Dev Das      |
| 12       | Priya Iyer   |
| 20       | Tara Shah    |
| 33       | Aditya Menon |
+----------+--------------+
```

> <font color='green'>**Result**</font> The first query returns **0** and the second returns the **4** buyers who never ordered. Add `WHERE buyer_id IS NOT NULL` inside the list.

### <font color='green'>Extending it: COALESCE fills an empty value</font>

> <font color='purple'>**How do we get net revenue for every order, with ₹0 off when there is no coupon?**</font>

`COALESCE(a, b)` returns `a` unless it is `NULL`, and then returns `b`.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `net_blank` to be `NULL` for orders 1002, 1004 and 1006, and `net_rs` to equal the gross value there.

```sql
SELECT o.order_id, o.quantity * p.price_rupees AS gross_rs, o.discount_rs,
  o.quantity * p.price_rupees - o.discount_rs AS net_blank,
  o.quantity * p.price_rupees - COALESCE(o.discount_rs, 0) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
WHERE o.order_id BETWEEN 1001 AND 1006
ORDER BY o.order_id;
```

**Output**

```
+----------+----------+-------------+-----------+--------+
| order_id | gross_rs | discount_rs | net_blank | net_rs |
+----------+----------+-------------+-----------+--------+
| 1001     | 1199     | 250         | 949       | 949    |
| 1002     | 598      | NULL        | NULL      | 598    |
| 1003     | 3897     | 150         | 3747      | 3747   |
| 1004     | 999      | NULL        | NULL      | 999    |
| 1005     | 3598     | 100         | 3498      | 3498   |
| 1006     | 649      | NULL        | NULL      | 649    |
+----------+----------+-------------+-----------+--------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `value - discount_rs` is `NULL` whenever `discount_rs` is `NULL`, because arithmetic with an unknown value gives an unknown value.
- **Line 3** `COALESCE(o.discount_rs, 0)` swaps the empty cell for 0, so the subtraction works for every order.

> <font color='green'>**Result**</font> Orders with no coupon show a blank in `net_blank` and the full value in `net_rs`. Use `COALESCE` before doing arithmetic on a column with empty cells.

### <font color='green'>Extending it: NULLIF turns a placeholder into NULL</font>

> <font color='purple'>**Nine orders have 0 in delivery_days to mean "not recorded". How does that change the average?**</font>

`NULLIF(a, b)` returns `NULL` when `a` equals `b`, and returns `a` otherwise. `AVG` and `COUNT(column)` skip `NULL`.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect the average to rise from about 3.8 to about 4.1, and the counted rows to fall from 114 to 105. Six undelivered orders are already `NULL` and are counted by neither.

```sql
SELECT ROUND(AVG(delivery_days), 1) AS avg_with_zeros,
  ROUND(AVG(NULLIF(delivery_days, 0)), 1) AS avg_recorded,
  COUNT(delivery_days) AS counted_before, COUNT(NULLIF(delivery_days, 0)) AS counted_after
FROM seller_a_orders;
```

**Output**

```
+----------------+--------------+----------------+---------------+
| avg_with_zeros | avg_recorded | counted_before | counted_after |
+----------------+--------------+----------------+---------------+
| 3.8            | 4.1          | 114            | 105           |
+----------------+--------------+----------------+---------------+
```

> <font color='green'>**Result**</font> With the zeros kept, the average is **3.8** over 114 rows. After `NULLIF`, it is **4.1** over 105 rows. The nine zeros were pulling the average down.

### <font color='purple'>Quiz 3</font>

**Question:** `quantity * price_rupees - discount_rs` is empty for orders with no coupon. What is the reason and the fix?

**Options:**
- A) Arithmetic with a missing value gives 0, so use `NULLIF(discount_rs, 0)`
- B) The column is text, so use `CAST(discount_rs AS INT)`
- C) The subtraction needs `IS NULL`, so write `discount_rs IS NULL` in the formula
- D) A missing value makes the whole result missing, so use `COALESCE(discount_rs, 0)`

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: arithmetic with `NULL` gives `NULL`, not 0, and `NULLIF` would create more `NULL` values.
- **B)** Wrong: `discount_rs` is a whole number. Missing values, not text, cause the blanks.
- **C)** Wrong: `IS NULL` is a test that returns true or false, and it cannot stand in for a number in a subtraction.
- **D)** Correct: `NULL` in arithmetic makes the result `NULL`, and `COALESCE` replaces it with 0 first.

---

## <font color='blue'>Topic 4: Build the March Kurta Report and Fix Wrong Versions</font> `30 min`

> <font color='purple'>**The app desk wants March kurta revenue by city, net of coupons. How do we combine a join, a filter and an aggregate in one query?**</font>

Every tool in the report is already known. The new work is putting a join, a `WHERE`, a `SUM` and a `GROUP BY` in the right order, and then checking the answer.

### <font color='green'>Example: March kurta net revenue by city</font>

> <font color='purple'>**How many kurta orders and how many net rupees did each city bring in during March 2026?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect six cities, one row each. Kolkata should lead on net rupees. Ask learners which tables the query needs.

```sql
SELECT b.city, COUNT(*) AS orders,
  SUM(o.quantity * p.price_rupees - COALESCE(o.discount_rs, 0)) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
INNER JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id
WHERE p.category = 'kurta' AND o.order_date BETWEEN '2026-03-01' AND '2026-03-31'
GROUP BY b.city
ORDER BY net_rs DESC, b.city;
```

**Output**

```
+-----------+--------+--------+
| city      | orders | net_rs |
+-----------+--------+--------+
| Kolkata   | 2      | 4995   |
| Ahmedabad | 3      | 4796   |
| Chennai   | 2      | 3947   |
| Hyderabad | 1      | 3597   |
| Delhi     | 2      | 1846   |
| Bengaluru | 1      | 650    |
+-----------+--------+--------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3-5** the join reaches price from products and the city from buyers.
- **Line 6** `WHERE` keeps March kurta orders before any grouping, as in Aggregation and GROUP BY.
- **Line 2** `SUM(... - COALESCE(o.discount_rs, 0))` adds each order's net rupees (Topic 3).
- **Lines 7-8** `GROUP BY b.city` gives one line per city, and `ORDER BY` fixes the order.

> <font color='green'>**Result**</font> Six cities placed 11 orders in total. Kolkata leads with **₹4,995**, and Bengaluru brings in **₹650**.

<p align="center"><img src="images/04_march_kurta_net_by_city.png" alt="Bars of March 2026 kurta net revenue by city: Kolkata 4,995, Ahmedabad 4,796, Chennai 3,947, Hyderabad 3,597, Delhi 1,846 and Bengaluru 650 rupees, 11 orders and 19,831 rupees in total" width="900"></p>

### <font color='green'>Extending it: one trusted total to compare against</font>

> <font color='purple'>**What is the single total, so we can test every other version against it?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **11** orders and **₹19,831**, the sum of the six city rows (4995 + 4796 + 3947 + 3597 + 1846 + 650).

```sql
SELECT COUNT(*) AS orders,
  SUM(o.quantity * p.price_rupees - COALESCE(o.discount_rs, 0)) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
INNER JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id
WHERE p.category = 'kurta' AND o.order_date BETWEEN '2026-03-01' AND '2026-03-31';
```

**Output**

```
+--------+--------+
| orders | net_rs |
+--------+--------+
| 11     | 19831  |
+--------+--------+
```

> <font color='green'>**Result**</font> The trusted answer is **11** orders and **₹19,831**. A wrong query that still runs will show a different pair.

### <font color='green'>Extending it: a wrong filter</font>

> <font color='purple'>**The analyst wrote OR where AND belongs. What does the report show?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. Expect far more orders, because `OR` keeps every kurta order and every March order.

```sql
SELECT COUNT(*) AS orders,
  SUM(o.quantity * p.price_rupees - COALESCE(o.discount_rs, 0)) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
INNER JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id
WHERE p.category = 'kurta' OR o.order_date BETWEEN '2026-03-01' AND '2026-03-31';
```

**Output**

```
+--------+--------+
| orders | net_rs |
+--------+--------+
| 63     | 87693  |
+--------+--------+
```

> <font color='green'>**Result**</font> The query shows **63** orders and **₹87,693**. The order count is the clue, so replace `OR` with `AND`.

### <font color='green'>Extending it: a wrong column</font>

> <font color='purple'>**The analyst summed the price and forgot the quantity. Which number gives it away?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect the order count to stay at 11, and the rupees to drop below ₹19,831. The count is right, so the fault is inside `SUM`.

```sql
SELECT COUNT(*) AS orders,
  SUM(p.price_rupees - COALESCE(o.discount_rs, 0)) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
INNER JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id
WHERE p.category = 'kurta' AND o.order_date BETWEEN '2026-03-01' AND '2026-03-31';
```

**Output**

```
+--------+--------+
| orders | net_rs |
+--------+--------+
| 11     | 8342   |
+--------+--------+
```

> <font color='green'>**Result**</font> The count is **11**, but the total is **₹8,342** instead of ₹19,831. Put `o.quantity *` back in front of the price.

### <font color='green'>Extending it: a wrong aggregate</font>

> <font color='purple'>**The analyst wrote MAX where SUM belongs. What does the report show?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 11 orders again, and a single order's value instead of the total.

```sql
SELECT COUNT(*) AS orders,
  MAX(o.quantity * p.price_rupees - COALESCE(o.discount_rs, 0)) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
INNER JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id
WHERE p.category = 'kurta' AND o.order_date BETWEEN '2026-03-01' AND '2026-03-31';
```

**Output**

```
+--------+--------+
| orders | net_rs |
+--------+--------+
| 11     | 3597   |
+--------+--------+
```

> <font color='green'>**Result**</font> The count is **11**, but `net_rs` is **₹3,597**, the largest single order. Replace `MAX` with `SUM`.

<p align="center"><img src="images/05_four_queries_that_run.png" alt="Bars of the net rupees shown by four queries that all run: the right query 19,831, OR instead of AND 87,693, price without quantity 8,342 and MAX instead of SUM 3,597" width="900"></p>

> <font color='#b45309'>**Common mistake**</font> A query that runs is not a query that is right. Compare the order count and the total with a small trusted query before you send the report.

### <font color='purple'>Quiz 4</font>

**Question:** The March kurta report shows 63 orders and ₹87,693, but the trusted answer is 11 orders and ₹19,831. Which fix is right?

**Options:**
- A) Replace `OR` with `AND` between the category test and the date test
- B) Replace `SUM` with `MAX`
- C) Replace `o.quantity * p.price_rupees` with `p.price_rupees`
- D) Replace `BETWEEN '2026-03-01' AND '2026-03-31'` with `> '2026-03-01'`

**Correct Answer:** A

**Explanation:**
- **A)** Correct: `OR` keeps every kurta order and every March order, so the count jumps to 63, and `AND` keeps only the 11 that are both.
- **B)** Wrong: `MAX` would show one order's value and leave the order count at 63.
- **C)** Wrong: dropping the quantity lowers the total but leaves the order count at 63.
- **D)** Wrong: `>` only removes orders placed on 1 March, and it leaves the `OR` problem in place.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The analyst's report failed because she typed a number that a query could find, left empty cells to break comparisons and arithmetic, and sent a query that ran without checking it.

> <font color='purple'>**1. How do we pick the orders and label them without typing numbers or sorting by eye?**</font>

A subquery in `WHERE` (Topic 1) hands the average price to the filter, so the report keeps working when prices change. `CASE` (Topic 2) puts each order in a small, medium or large bucket by rule. `NOT (discount_rs > 100)` returns 17 rows, not 94, because `NULL` tests are unknown (Topic 3).

> <font color='purple'>**2. What is net revenue by city for orders worth at least the average product price?**</font>

```sql
SELECT b.city, COUNT(*) AS big_orders,
  SUM(CASE WHEN o.discount_rs IS NULL THEN 0 ELSE 1 END) AS coupon_orders,
  SUM(o.quantity * p.price_rupees - COALESCE(o.discount_rs, 0)) AS net_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
INNER JOIN seller_a_buyers AS b ON o.buyer_id = b.buyer_id
WHERE o.quantity * p.price_rupees >= (SELECT AVG(price_rupees) FROM seller_a_products)
GROUP BY b.city
ORDER BY net_rs DESC, b.city;
```

**Output**

```
+-----------+------------+---------------+--------+
| city      | big_orders | coupon_orders | net_rs |
+-----------+------------+---------------+--------+
| Bengaluru | 15         | 8             | 24623  |
| Delhi     | 16         | 3             | 22816  |
| Pune      | 9          | 5             | 18429  |
| Kolkata   | 10         | 3             | 17070  |
| Hyderabad | 8          | 2             | 15482  |
| Chennai   | 8          | 3             | 15233  |
| Mumbai    | 8          | 3             | 11237  |
| Ahmedabad | 4          | 1             | 6093   |
+-----------+------------+---------------+--------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `COALESCE` makes blank coupons count as ₹0 (Topic 3).
- **Line 2** `CASE` with `IS NULL` counts the orders that used a coupon (Topics 2 and 3).
- **Lines 5-6** one join reaches products and another reaches buyers, and **Line 8** `GROUP BY` gives one line per city (Topic 4).
- **Line 7** the bracketed `SELECT AVG(...)` supplies the cut-off to `WHERE` (Topic 1).

<p align="center"><img src="images/06_big_orders_net_by_city.png" alt="Bars of net rupees by city for 78 orders worth at least the average product price: Bengaluru 24,623, Delhi 22,816, Pune 18,429, Kolkata 17,070, Hyderabad 15,482, Chennai 15,233, Mumbai 11,237 and Ahmedabad 6,093 rupees" width="900"></p>

### <font color='green'>Outcome</font>

| | First draft | Checked query |
|:--|:-:|:-:|
| Price cut-off in the filter | ₹762 typed by hand | Worked out by a subquery |
| Buyers who never ordered | 0 (`NOT IN` with a `NULL`) | 4 |
| Orders with a blank net revenue | 77 | 0 |
| Average delivery days | 3.8 (zeros counted) | 4.1 (zeros turned to `NULL`) |
| March kurta orders and net revenue | 63 orders, ₹87,693 | 11 orders, ₹19,831 |

> <font color='green'>**Therefore,**</font> Let a subquery supply the number or the table instead of typing it, label rows with `CASE` in the order that avoids overlap, and treat `NULL` as unknown. Use `COALESCE` and `NULLIF` to control how empty values and placeholders appear. Check any query that runs against a small trusted total before you trust it.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **17** rows, because `NULL` tests are unknown and `NOT` does not change that. Give learners 30 seconds to respond in chat.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Filter rows using a subquery in the WHERE clause | A bracketed `SELECT` hands a value or a list to `WHERE`, and `IN` checks a list |
| Query a derived table defined in the FROM clause | A `SELECT` in `FROM` with its own nickname works as a table, so you can aggregate an aggregate |
| Write conditional logic into a query using a CASE expression | The first true `WHEN` wins, so put the tightest rule first and add an `ELSE` |
| Predict the result of a comparison involving NULL | A test on `NULL` is unknown, so `>`, `NOT` and `NOT IN` all drop those rows |
| Apply COALESCE and NULLIF to control how nulls appear in query output | `COALESCE` fills an empty value, and `NULLIF` turns a placeholder such as 0 into `NULL` |
| Write a single query combining a join, a filter and an aggregate to answer a business question | Join the tables, filter with `WHERE`, then `SUM` and `GROUP BY` in that order |
| Debug a SQL query that runs but returns the wrong answer by correcting a column, filter or aggregate | Compare the count and total with a trusted query to see whether the filter, the column or the aggregate is wrong |
| **Practical value** | Reports for a shop, a canteen or a delivery desk stay right when numbers are computed, empty cells are handled on purpose and every total is checked |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
