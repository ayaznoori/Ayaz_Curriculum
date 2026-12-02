# <font color='#1d4ed8'>Lecture Script: Window Functions and Ranking</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Keep every order and show the city total beside it | Explain what the OVER clause gives that GROUP BY cannot<br>Compute an aggregate alongside each detail row using a window function | 28 |
| 2 | Number orders within each category | Apply ROW_NUMBER, RANK and DENSE_RANK to rank rows within a partition | 26 |
| 3 | Handle ties and pick the top 2 orders per category | Compare ROW_NUMBER, RANK and DENSE_RANK on tied values<br>Retrieve the top N rows per group using a ranked subquery | 30 |
| 4 | Fix totals that are wrong on every row | Debug a window query returning wrong totals because PARTITION BY is missing | 26 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: spend the time in Topic 3 on the bag orders, where three functions give three different columns for the same values.
> Keep the plain `ROW_NUMBER` example in Topic 2 brisk, because the numbers restart for each category in a way learners see at once.

---

## <font color='blue'>Scenario</font>

A **Snapdeal-style marketplace** gives Seller A one flat order export, `seller_a_sales`, with 111 rows: one row per order that has a listed product and a known buyer. Each row holds the city, the category, the product title and `order_value_rs`, which is quantity times price. The 111 rows add up to ₹151,505.

**The one risk:** a window total with a missing `PARTITION BY` still runs, and the same wrong number appears on every row, so the report looks tidy while every figure is wrong.

> <font color="red">**🎯 Instructor Note**</font> The marketplace is only the setting; do not claim any company uses this data. It is invented for teaching, and `data/seller_a_sales.sql` is the Joins session's order, product and buyer tables joined once. Use **MySQL Workbench** with **MySQL 8.0** or later, or **SQLite** 3.39 or later. Treat **today** in chat as **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Seller A's analyst needed each order next to its city total. She used `GROUP BY`, and the 111 order rows collapsed into 8 city rows. She then ranked bag orders with `ROW_NUMBER`, and two orders of ₹2,097 got different positions, 2 and 3, so one of them looked worse for no reason. For the top 2 orders per category she put the rank in `WHERE`, and the query stopped with an error. When she swapped to `RANK` she got 20 rows instead of 12. Her last "category total" column showed ₹151,505 on every row, even for a category worth ₹14,382.

> <font color='purple'>**How do we keep every order row and still show a group total or a rank, and pick the top 2 per category without errors or surprises?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Two bag orders tie for second place at ₹2,097. Under RANK, what rank does the next bag order, ₹1,497, get: 3, 4 or 5?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You grouped rows in Aggregation and GROUP BY, put a `SELECT` in the `FROM` clause in Subqueries Contd and CASE WHEN, and put a query in the `SELECT` list in Self and Cross Joins with Subqueries. This session adds the `OVER` clause, which lets an aggregate or a rank sit beside every row.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `SUM(...) OVER (PARTITION BY ...)`, `COUNT`, `MAX` | Put a group figure next to each order row |
| 2 | `ROW_NUMBER()`, `RANK()`, `DENSE_RANK()`, `ORDER BY` inside `OVER` | Number rows, restarting for each group |
| 3 | Tie-breaker in `ORDER BY`, ranked subquery in `FROM`, `WHERE rn <= N` | Compare tie handling and keep the top rows per group |
| 4 | `GROUP BY` as a cross-check | Spot a missing `PARTITION BY` by comparing totals |

Open `data/seller_a_sales.sql` in Workbench or SQLite and run it once. It builds one table with 111 rows.

---

## <font color='blue'>How: Walking Through Seller A's Order Export</font>

```mermaid
flowchart LR
    A["Topic 1<br>OVER keeps<br>every row"] --> B["Topic 2<br>Rank within<br>a category"]
    B --> C["Topic 3<br>Ties and<br>top 2 per group"]
    C --> D["Topic 4<br>Missing<br>PARTITION BY"]
    D --> E["Closing<br>Top 2 with<br>category share"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Keep Every Order and Show the City Total Beside It</font> `28 min`

> <font color='purple'>**GROUP BY gave one row per city and lost the orders. How do we keep every order and still show its city total?**</font>

In Aggregation and GROUP BY, `SUM` with `GROUP BY` squashed many rows into one per group. A **window function** writes the same `SUM`, but adds `OVER (...)`, and the rows stay. `PARTITION BY city` inside `OVER` splits the rows into city groups for the calculation, as `GROUP BY city` would, without collapsing them.

### <font color='green'>Example: GROUP BY against OVER for two cities</font>

> <font color='purple'>**What do Ahmedabad and Chennai look like with GROUP BY, and then with OVER?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **2** rows from `GROUP BY` and **18** rows from `OVER`: 8 Ahmedabad orders and 10 Chennai orders. A common wrong guess is that both return 2 rows.

```sql
SELECT city, COUNT(*) AS orders, SUM(order_value_rs) AS city_total
FROM seller_a_sales
WHERE city IN ('Ahmedabad', 'Chennai')
GROUP BY city
ORDER BY city;
```

**Output**

```
+-----------+--------+------------+
| city      | orders | city_total |
+-----------+--------+------------+
| Ahmedabad | 8      | 7840       |
| Chennai   | 10     | 16881      |
+-----------+--------+------------+
```

```sql
SELECT order_id, city, order_value_rs,
  SUM(order_value_rs) OVER (PARTITION BY city) AS city_total
FROM seller_a_sales
WHERE city IN ('Ahmedabad', 'Chennai')
ORDER BY city, order_id;
```

**Output**

```
+----------+-----------+----------------+------------+
| order_id | city      | order_value_rs | city_total |
+----------+-----------+----------------+------------+
| 1010     | Ahmedabad | 249            | 7840       |
| 1044     | Ahmedabad | 899            | 7840       |
| 1074     | Ahmedabad | 1950           | 7840       |
| 1083     | Ahmedabad | 897            | 7840       |
| 1093     | Ahmedabad | 2397           | 7840       |
| 1102     | Ahmedabad | 450            | 7840       |
| 1115     | Ahmedabad | 499            | 7840       |
| 1120     | Ahmedabad | 499            | 7840       |
| 1007     | Chennai   | 1498           | 16881      |
| 1019     | Chennai   | 1299           | 16881      |
| 1020     | Chennai   | 1199           | 16881      |
| 1022     | Chennai   | 3597           | 16881      |
| 1041     | Chennai   | 1598           | 16881      |
| 1071     | Chennai   | 2398           | 16881      |
| 1073     | Chennai   | 1047           | 16881      |
| 1086     | Chennai   | 598            | 16881      |
| 1098     | Chennai   | 650            | 16881      |
| 1112     | Chennai   | 2997           | 16881      |
+----------+-----------+----------------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2 (second query)** `SUM(order_value_rs) OVER (PARTITION BY city)` adds the order values of each city and writes the total on every row of that city.
- **Line 4** `WHERE` keeps the two cities. It runs first, so the window sees only these rows.
- **Line 5** `ORDER BY city, order_id` fixes the output order.

> <font color='green'>**Result**</font> `GROUP BY` returns **2** rows, and `OVER` returns **18**. Every Ahmedabad order shows ₹7,840 and every Chennai order shows ₹16,881. **OVER keeps the detail rows and adds the group figure; GROUP BY cannot do both.**

<p align="center"><img src="images/01_group_by_vs_over.png" alt="Left panel: GROUP BY gives 2 bars, Ahmedabad 7,840 and Chennai 16,881 rupees. Right panel: OVER gives 18 order bars, 8 for Ahmedabad and 10 for Chennai, each labelled with its city total" width="900"></p>

> <font color='#b45309'>**Common mistake**</font> `WHERE` runs before the window, so a filter that removes some of a city's orders also shrinks `city_total`. Filter on whole groups, or filter after the window as in Topic 3.

### <font color='green'>Extending it: each order's share of its city</font>

> <font color='purple'>**What percentage of Ahmedabad's total does each order make up?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 8 rows with the same 7,840 beside each and percentages that add up to about 100. The biggest share should be order 1093.

```sql
SELECT order_id, order_value_rs,
  SUM(order_value_rs) OVER (PARTITION BY city) AS city_total,
  ROUND(100.0 * order_value_rs / SUM(order_value_rs) OVER (PARTITION BY city), 1) AS pct_of_city
FROM seller_a_sales
WHERE city = 'Ahmedabad'
ORDER BY order_id;
```

**Output**

```
+----------+----------------+------------+-------------+
| order_id | order_value_rs | city_total | pct_of_city |
+----------+----------------+------------+-------------+
| 1010     | 249            | 7840       | 3.2         |
| 1044     | 899            | 7840       | 11.5        |
| 1074     | 1950           | 7840       | 24.9        |
| 1083     | 897            | 7840       | 11.4        |
| 1093     | 2397           | 7840       | 30.6        |
| 1102     | 450            | 7840       | 5.7         |
| 1115     | 499            | 7840       | 6.4         |
| 1120     | 499            | 7840       | 6.4         |
+----------+----------------+------------+-------------+
```

> <font color='green'>**Result**</font> Order 1093 is **30.6%** of Ahmedabad's ₹7,840, and order 1010 is **3.2%**. The window total sits in the same row as the order, so one division gives the share.

<p align="center"><img src="images/02_share_of_ahmedabad_total.png" alt="Bars of each Ahmedabad order's share of the city total of 7,840 rupees: order 1093 at 30.6 percent, 1074 at 24.9, 1044 at 11.5, 1083 at 11.4, 1115 and 1120 at 6.4, 1102 at 5.7 and 1010 at 3.2" width="900"></p>

### <font color='green'>Extending it: other aggregates in a window</font>

> <font color='purple'>**How many orders does Ahmedabad have, and what is its biggest order, shown on every row?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 8 and 2397 on every row. `COUNT`, `MAX`, `MIN` and `AVG` all work with `OVER`.

```sql
SELECT order_id, order_value_rs,
  COUNT(*) OVER (PARTITION BY city) AS orders_in_city,
  MAX(order_value_rs) OVER (PARTITION BY city) AS city_best
FROM seller_a_sales
WHERE city = 'Ahmedabad'
ORDER BY order_id;
```

**Output**

```
+----------+----------------+----------------+-----------+
| order_id | order_value_rs | orders_in_city | city_best |
+----------+----------------+----------------+-----------+
| 1010     | 249            | 8              | 2397      |
| 1044     | 899            | 8              | 2397      |
| 1074     | 1950           | 8              | 2397      |
| 1083     | 897            | 8              | 2397      |
| 1093     | 2397           | 8              | 2397      |
| 1102     | 450            | 8              | 2397      |
| 1115     | 499            | 8              | 2397      |
| 1120     | 499            | 8              | 2397      |
+----------+----------------+----------------+-----------+
```

> <font color='green'>**Result**</font> Every row shows **8** orders and a best order of **₹2,397**. The same `OVER (PARTITION BY city)` can carry any aggregate.

### <font color='purple'>Quiz 1</font>

**Question:** Which `SELECT` list item returns one row per order, with the order's city total beside it?

**Options:**
- A) `SUM(order_value_rs) OVER (PARTITION BY city)`
- B) `SUM(order_value_rs)` with `GROUP BY city`
- C) `SUM(order_value_rs)` with no `GROUP BY` and no `OVER`
- D) `COUNT(*) OVER (PARTITION BY city)`

**Correct Answer:** A

**Explanation:**
- **A)** Correct: `OVER` keeps every order row, and `PARTITION BY city` makes the sum restart for each city.
- **B)** Wrong: `GROUP BY city` collapses the orders into one row per city.
- **C)** Wrong: a bare `SUM` collapses the table to one row, or triggers the GROUP BY error from Aggregation and GROUP BY.
- **D)** Wrong: it keeps every row, but it shows how many orders the city has, not the city's total.

---

## <font color='blue'>Topic 2: Number Orders Within Each Category</font> `26 min`

> <font color='purple'>**Each city total sits beside its orders. How do we number the orders from biggest to smallest inside each category?**</font>

`ROW_NUMBER()` gives 1, 2, 3 and so on down the rows. Inside `OVER`, `ORDER BY order_value_rs DESC` sets which order comes first, and `PARTITION BY category` restarts the numbering for each category.

### <font color='green'>Example: ROW_NUMBER inside each category</font>

> <font color='purple'>**How do orders 1001 to 1012 rank by value within their own category?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect numbers to restart at 1 for each category: dupatta, jeans, kurta, shoes and top. Orders sorted by category then rank.

```sql
SELECT order_id, category, order_value_rs,
  ROW_NUMBER() OVER (PARTITION BY category ORDER BY order_value_rs DESC) AS rn
FROM seller_a_sales
WHERE order_id BETWEEN 1001 AND 1012
ORDER BY category, rn;
```

**Output**

```
+----------+----------+----------------+----+
| order_id | category | order_value_rs | rn |
+----------+----------+----------------+----+
| 1002     | dupatta  | 598            | 1  |
| 1010     | dupatta  | 249            | 2  |
| 1003     | jeans    | 3897           | 1  |
| 1004     | jeans    | 999            | 2  |
| 1005     | kurta    | 3598           | 1  |
| 1007     | kurta    | 1498           | 2  |
| 1011     | kurta    | 1300           | 3  |
| 1012     | shoes    | 2397           | 1  |
| 1001     | shoes    | 1199           | 2  |
| 1006     | shoes    | 649            | 3  |
| 1008     | top      | 897            | 1  |
+----------+----------+----------------+----+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `ROW_NUMBER() OVER (...)` numbers the rows. `PARTITION BY category` starts a new count in each category.
- **Line 2** `ORDER BY order_value_rs DESC` inside `OVER` puts the biggest order at number 1.
- **Line 4** `WHERE` limits the export to orders 1001 to 1012, so the ranks are among these 11 orders.
- **Line 5** the outer `ORDER BY category, rn` reads the result by category and rank.

> <font color='green'>**Result**</font> The ranks restart at 1 in every category. Order 1003 is number 1 in jeans, and order 1012 is number 1 in shoes.

### <font color='green'>Extending it: RANK and DENSE_RANK beside ROW_NUMBER</font>

> <font color='purple'>**Do RANK and DENSE_RANK number these orders any differently?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. Expect all three columns to match, because no two orders in a category have the same value here.

```sql
SELECT order_id, category, order_value_rs,
  ROW_NUMBER() OVER (PARTITION BY category ORDER BY order_value_rs DESC) AS rn,
  RANK() OVER (PARTITION BY category ORDER BY order_value_rs DESC) AS rk,
  DENSE_RANK() OVER (PARTITION BY category ORDER BY order_value_rs DESC) AS dr
FROM seller_a_sales
WHERE order_id BETWEEN 1001 AND 1012
ORDER BY category, rn;
```

**Output**

```
+----------+----------+----------------+----+----+----+
| order_id | category | order_value_rs | rn | rk | dr |
+----------+----------+----------------+----+----+----+
| 1002     | dupatta  | 598            | 1  | 1  | 1  |
| 1010     | dupatta  | 249            | 2  | 2  | 2  |
| 1003     | jeans    | 3897           | 1  | 1  | 1  |
| 1004     | jeans    | 999            | 2  | 2  | 2  |
| 1005     | kurta    | 3598           | 1  | 1  | 1  |
| 1007     | kurta    | 1498           | 2  | 2  | 2  |
| 1011     | kurta    | 1300           | 3  | 3  | 3  |
| 1012     | shoes    | 2397           | 1  | 1  | 1  |
| 1001     | shoes    | 1199           | 2  | 2  | 2  |
| 1006     | shoes    | 649            | 3  | 3  | 3  |
| 1008     | top      | 897            | 1  | 1  | 1  |
+----------+----------+----------------+----+----+----+
```

> <font color='green'>**Result**</font> The three columns are identical in all 11 rows. The functions differ only when values tie, and these orders have no ties.

### <font color='green'>Extending it: ranking without PARTITION BY</font>

> <font color='purple'>**What if we drop PARTITION BY from ROW_NUMBER?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect one list numbered 1 to 11, with no restart at category changes.

```sql
SELECT order_id, category, order_value_rs,
  ROW_NUMBER() OVER (ORDER BY order_value_rs DESC) AS rn
FROM seller_a_sales
WHERE order_id BETWEEN 1001 AND 1012
ORDER BY rn;
```

**Output**

```
+----------+----------+----------------+----+
| order_id | category | order_value_rs | rn |
+----------+----------+----------------+----+
| 1003     | jeans    | 3897           | 1  |
| 1005     | kurta    | 3598           | 2  |
| 1012     | shoes    | 2397           | 3  |
| 1007     | kurta    | 1498           | 4  |
| 1011     | kurta    | 1300           | 5  |
| 1001     | shoes    | 1199           | 6  |
| 1004     | jeans    | 999            | 7  |
| 1008     | top      | 897            | 8  |
| 1006     | shoes    | 649            | 9  |
| 1002     | dupatta  | 598            | 10 |
| 1010     | dupatta  | 249            | 11 |
+----------+----------+----------------+----+
```

> <font color='green'>**Result**</font> One list numbered **1 to 11**. Without `PARTITION BY`, the whole result is a single group.

### <font color='green'>Extending it: rank the groups themselves</font>

> <font color='purple'>**Which city is first, second and last by total order value?**</font>

A window function can also rank the output of `GROUP BY`, because the window runs after the grouping.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect Bengaluru first with ₹28,829 and Ahmedabad eighth with ₹7,840. No two city totals match, so there are no ties.

```sql
SELECT city, SUM(order_value_rs) AS city_total,
  RANK() OVER (ORDER BY SUM(order_value_rs) DESC) AS city_rank
FROM seller_a_sales
GROUP BY city
ORDER BY city_rank;
```

**Output**

```
+-----------+------------+-----------+
| city      | city_total | city_rank |
+-----------+------------+-----------+
| Bengaluru | 28829      | 1         |
| Delhi     | 25262      | 2         |
| Pune      | 20275      | 3         |
| Kolkata   | 19664      | 4         |
| Hyderabad | 17278      | 5         |
| Chennai   | 16881      | 6         |
| Mumbai    | 15476      | 7         |
| Ahmedabad | 7840       | 8         |
+-----------+------------+-----------+
```

> <font color='green'>**Result**</font> Bengaluru is **1** and Ahmedabad is **8**. `RANK() OVER (ORDER BY SUM(order_value_rs) DESC)` ranks each city by its grouped total.

### <font color='purple'>Quiz 2</font>

**Question:** What does `PARTITION BY category` do inside `ROW_NUMBER() OVER (...)`?

**Options:**
- A) It numbers all rows from 1 to the end of the table
- B) It removes repeated categories from the result
- C) It restarts the numbering at 1 for each category
- D) It sorts the rows by category and nothing else

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: that is what `ROW_NUMBER` does with no `PARTITION BY`, as in the 1 to 11 list.
- **B)** Wrong: every order row stays in the result.
- **C)** Correct: each category is its own group, and the count starts again at 1 in each.
- **D)** Wrong: sorting inside a group is done by `ORDER BY` inside `OVER`, and the output order needs the outer `ORDER BY`.

---

## <font color='blue'>Topic 3: Handle Ties and Pick the Top 2 Orders per Category</font> `30 min`

> <font color='purple'>**Bag orders of the same value must not be ranked unfairly. How do the three functions treat a tie, and how do we keep the top 2 per category?**</font>

Two orders tie when their `order_value_rs` is equal. `ROW_NUMBER` still gives different numbers, so the tie needs a tie-breaker such as `order_id`. `RANK` gives tied rows the same number and then skips. `DENSE_RANK` gives tied rows the same number and does not skip.

### <font color='green'>Example: three functions on the same bag orders</font>

> <font color='purple'>**How do ROW_NUMBER, RANK and DENSE_RANK rank the 9 bag orders?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. Expect `rn` to run 1 to 9, `rk` to repeat and skip, and `dr` to repeat without skipping.

```sql
SELECT order_id, order_value_rs,
  ROW_NUMBER() OVER (ORDER BY order_value_rs DESC, order_id) AS rn,
  RANK() OVER (ORDER BY order_value_rs DESC) AS rk,
  DENSE_RANK() OVER (ORDER BY order_value_rs DESC) AS dr
FROM seller_a_sales
WHERE category = 'bag'
ORDER BY rn;
```

**Output**

```
+----------+----------------+----+----+----+
| order_id | order_value_rs | rn | rk | dr |
+----------+----------------+----+----+----+
| 1107     | 2598           | 1  | 1  | 1  |
| 1036     | 2097           | 2  | 2  | 2  |
| 1088     | 2097           | 3  | 2  | 2  |
| 1065     | 1497           | 4  | 4  | 3  |
| 1026     | 1398           | 5  | 5  | 4  |
| 1082     | 1398           | 6  | 5  | 4  |
| 1076     | 1299           | 7  | 7  | 5  |
| 1079     | 1299           | 8  | 7  | 5  |
| 1051     | 699            | 9  | 9  | 6  |
+----------+----------------+----+----+----+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `ROW_NUMBER` uses `order_id` as a tie-breaker, so tied orders get different numbers, 2 and 3.
- **Line 3** `RANK` gives both ₹2,097 orders rank 2 and skips rank 3, so the next order is 4.
- **Line 4** `DENSE_RANK` gives both rank 2 and goes on to 3.

> <font color='green'>**Result**</font> The ₹2,097 orders are 2 and 3 under `ROW_NUMBER`, 2 and 2 under `RANK`, and 2 and 2 under `DENSE_RANK`. The ₹1,497 order is **4** under `RANK` and **3** under `DENSE_RANK`.

<p align="center"><img src="images/03_bag_rank_functions.png" alt="Table-style chart of nine bag orders by value with ROW_NUMBER 1 to 9, RANK 1, 2, 2, 4, 5, 5, 7, 7, 9 and DENSE_RANK 1, 2, 2, 3, 4, 4, 5, 5, 6" width="900"></p>

| Function | Tied values | Next value after a tie |
|:--|:--|:--|
| `ROW_NUMBER` | Different numbers, ordered by the tie-breaker | Next number, no gap |
| `RANK` | Same number | Skips ahead by the number of tied rows |
| `DENSE_RANK` | Same number | Next number, no gap |

### <font color='green'>Extending it: the top 2 orders per category</font>

> <font color='purple'>**Which two orders are biggest in each category?**</font>

The rank is made in an inner query. The outer query then keeps rows with `rn <= 2`. This is the same derived table you wrote in Subqueries Contd and CASE WHEN.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **12** rows, two for each of the 6 categories. In jeans, orders 1003 and 1068 tie at ₹3,897, and the tie-breaker keeps both.

```sql
SELECT category, order_id, order_value_rs, rn
FROM (SELECT category, order_id, order_value_rs,
        ROW_NUMBER() OVER (PARTITION BY category ORDER BY order_value_rs DESC, order_id) AS rn
      FROM seller_a_sales) AS ranked
WHERE rn <= 2
ORDER BY category, rn;
```

**Output**

```
+----------+----------+----------------+----+
| category | order_id | order_value_rs | rn |
+----------+----------+----------------+----+
| bag      | 1107     | 2598           | 1  |
| bag      | 1036     | 2097           | 2  |
| dupatta  | 1111     | 1350           | 1  |
| dupatta  | 1042     | 1197           | 2  |
| jeans    | 1003     | 3897           | 1  |
| jeans    | 1068     | 3897           | 2  |
| kurta    | 1005     | 3598           | 1  |
| kurta    | 1016     | 3597           | 2  |
| shoes    | 1071     | 2398           | 1  |
| shoes    | 1012     | 2397           | 2  |
| top      | 1050     | 1647           | 1  |
| top      | 1027     | 1098           | 2  |
+----------+----------+----------------+----+
```

> <font color='green'>**Result**</font> **12** rows, two per category. `ROW_NUMBER` always keeps exactly N rows per group.

### <font color='green'>Extending it: the rank in WHERE directly</font>

> <font color='purple'>**Why can't we write WHERE ROW_NUMBER() ... <= 2 in the same query?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect an error. `WHERE` runs before window functions, so the rank does not exist yet. Workbench says the window function cannot be used in this context.

```sql
SELECT category, order_id, order_value_rs
FROM seller_a_sales
WHERE ROW_NUMBER() OVER (PARTITION BY category ORDER BY order_value_rs DESC) <= 2;
```

**Output**

```
Error: misuse of window function ROW_NUMBER()
```

> <font color='green'>**Result**</font> The server refuses. Make the rank in an inner `SELECT`, then filter it in the outer `WHERE`.

### <font color='green'>Extending it: top 2 with RANK keeps ties</font>

> <font color='purple'>**How many rows does each category keep if we use RANK <= 2 instead of ROW_NUMBER <= 2?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect more than 12 rows in total. Ask learners which category would keep the most, given four orders tie in kurta at ₹3,597.

```sql
SELECT category, COUNT(*) AS rows_kept
FROM (SELECT category,
        RANK() OVER (PARTITION BY category ORDER BY order_value_rs DESC) AS rk
      FROM seller_a_sales) AS ranked
WHERE rk <= 2
GROUP BY category
ORDER BY category;
```

**Output**

```
+----------+-----------+
| category | rows_kept |
+----------+-----------+
| bag      | 3         |
| dupatta  | 3         |
| jeans    | 4         |
| kurta    | 5         |
| shoes    | 2         |
| top      | 3         |
+----------+-----------+
```

> <font color='green'>**Result**</font> Rows kept: bag 3, dupatta 3, jeans 4, kurta 5, shoes 2 and top 3, which adds up to **20**. `RANK` keeps every tied row, so a "top 2" can return more than 2 rows.

<p align="center"><img src="images/04_top2_row_number_vs_rank.png" alt="Grouped bars of rows kept per category for the top 2 with ROW_NUMBER (2 each, 12 in all) and with RANK (bag 3, dupatta 3, jeans 4, kurta 5, shoes 2, top 3, 20 in all)" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Four bag orders have values 2598, 2097, 2097 and 1497. Which column shows the result of `DENSE_RANK() OVER (ORDER BY value DESC)`?

**Options:**
- A) 1, 2, 3, 4
- B) 1, 2, 2, 3
- C) 1, 2, 2, 4
- D) 1, 1, 2, 3

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: that is `ROW_NUMBER`, which gives tied orders different numbers.
- **B)** Correct: the tied orders share rank 2, and the next order gets 3 with no gap.
- **C)** Wrong: that is `RANK`, which leaves a gap and gives the next order 4.
- **D)** Wrong: it makes the first two orders tie, but 2598 is the largest by itself.

---

## <font color='blue'>Topic 4: Fix Totals That Are Wrong on Every Row</font> `26 min`

> <font color='purple'>**A category total shows ₹151,505 on every row. How do we find what is missing and prove the fix is right?**</font>

A missing `PARTITION BY` does not cause an error. The whole result becomes one group, so every row gets the same total. The check is to compare the window column with a `GROUP BY` total for one category.

### <font color='green'>Example: the same total on every row</font>

> <font color='purple'>**What does category_total show for orders 1001 to 1005 when OVER is empty?**</font>

The window runs in the inner query on all 111 rows. The outer query then picks five orders, so `WHERE` cannot shrink the totals.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. Expect **151505** on all five rows, the total of the whole table.

```sql
SELECT order_id, category, order_value_rs, category_total
FROM (SELECT order_id, category, order_value_rs,
        SUM(order_value_rs) OVER () AS category_total
      FROM seller_a_sales) AS t
WHERE order_id BETWEEN 1001 AND 1005
ORDER BY order_id;
```

**Output**

```
+----------+----------+----------------+----------------+
| order_id | category | order_value_rs | category_total |
+----------+----------+----------------+----------------+
| 1001     | shoes    | 1199           | 151505         |
| 1002     | dupatta  | 598            | 151505         |
| 1003     | jeans    | 3897           | 151505         |
| 1004     | jeans    | 999            | 151505         |
| 1005     | kurta    | 3598           | 151505         |
+----------+----------+----------------+----------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `SUM(order_value_rs) OVER ()` has no `PARTITION BY`, so it adds all 111 orders and writes ₹151,505 on every row.
- **Line 4** `AS t` names the derived table, so the outer `WHERE` can pick five orders without changing the totals.

> <font color='green'>**Result**</font> Every row shows **₹151,505**, whatever the category. The query ran with no error, which is why the total must be checked.

### <font color='green'>Extending it: add PARTITION BY and check</font>

> <font color='purple'>**What does the column show once the window is split by category, and does it match GROUP BY?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect shoes 17,829, dupatta 14,417, jeans 39,466 on both jeans rows and kurta 53,644. Then run the `GROUP BY` check for the same figures.

```sql
SELECT order_id, category, order_value_rs, category_total
FROM (SELECT order_id, category, order_value_rs,
        SUM(order_value_rs) OVER (PARTITION BY category) AS category_total
      FROM seller_a_sales) AS t
WHERE order_id BETWEEN 1001 AND 1005
ORDER BY order_id;
```

**Output**

```
+----------+----------+----------------+----------------+
| order_id | category | order_value_rs | category_total |
+----------+----------+----------------+----------------+
| 1001     | shoes    | 1199           | 17829          |
| 1002     | dupatta  | 598            | 14417          |
| 1003     | jeans    | 3897           | 39466          |
| 1004     | jeans    | 999            | 39466          |
| 1005     | kurta    | 3598           | 53644          |
+----------+----------+----------------+----------------+
```

```sql
SELECT category, SUM(order_value_rs) AS category_total
FROM seller_a_sales
GROUP BY category
ORDER BY category;
```

**Output**

```
+----------+----------------+
| category | category_total |
+----------+----------------+
| bag      | 14382          |
| dupatta  | 14417          |
| jeans    | 39466          |
| kurta    | 53644          |
| shoes    | 17829          |
| top      | 11767          |
+----------+----------------+
```

> <font color='green'>**Result**</font> The fixed column shows 17,829, 14,417, 39,466 and 53,644, which match the `GROUP BY` totals row by row. The six category totals add up to ₹151,505.

<p align="center"><img src="images/05_wrong_vs_right_category_total.png" alt="Grouped bars for orders 1001 to 1005: the missing PARTITION BY total is 151,505 rupees for every order, and the fixed category total is 17,829 for shoes, 14,417 for dupatta, 39,466 for the two jeans orders and 53,644 for kurta" width="900"></p>

### <font color='green'>Extending it: ranking without PARTITION BY</font>

> <font color='purple'>**How many rows does "top 2 per category" return if PARTITION BY is missing from ROW_NUMBER?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **2** rows, because the whole table is one group, against **12** with `PARTITION BY category`.

```sql
SELECT COUNT(*) AS rows_kept
FROM (SELECT ROW_NUMBER() OVER (ORDER BY order_value_rs DESC, order_id) AS rn
      FROM seller_a_sales) AS ranked
WHERE rn <= 2;
```

**Output**

```
+-----------+
| rows_kept |
+-----------+
| 2         |
+-----------+
```

```sql
SELECT COUNT(*) AS rows_kept
FROM (SELECT ROW_NUMBER() OVER (PARTITION BY category
                                ORDER BY order_value_rs DESC, order_id) AS rn
      FROM seller_a_sales) AS ranked
WHERE rn <= 2;
```

**Output**

```
+-----------+
| rows_kept |
+-----------+
| 12        |
+-----------+
```

> <font color='green'>**Result**</font> Without `PARTITION BY`, the report keeps **2** rows for the whole table. With it, the report keeps **12**, two per category.

> <font color='#b45309'>**Common mistake**</font> A window total or rank that looks plausible can still be wrong. Pick one group, add it up with `GROUP BY`, and compare it with the window column.

### <font color='purple'>Quiz 4</font>

**Question:** A query shows `category_total` as 151505 on every row, but the `GROUP BY` totals differ by category. What is missing?

**Options:**
- A) `GROUP BY category` after the `FROM` clause
- B) `WHERE category = 'bag'` in the inner query
- C) `DISTINCT` before `SUM`
- D) `PARTITION BY category` inside `OVER (...)`

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: `GROUP BY` would collapse the order rows, and the window column is the one that needs splitting.
- **B)** Wrong: it would hide the other categories, and the number would only look right for bags.
- **C)** Wrong: `DISTINCT` would drop repeated values, which changes the sum in a new way.
- **D)** Correct: an empty `OVER ()` treats all rows as one group, and `PARTITION BY category` splits them.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The analyst's report went wrong in four places: `GROUP BY` collapsed the orders, `ROW_NUMBER` split tied orders, the rank was filtered in the wrong place, and a missing `PARTITION BY` copied one total to every row.

> <font color='purple'>**1. How do we show the group figure and the rank without losing orders, and what do ties do?**</font>

`OVER (PARTITION BY ...)` (Topic 1) keeps all 111 rows and writes the group figure beside each. `ROW_NUMBER`, `RANK` and `DENSE_RANK` (Topic 2) number rows inside each category. On the two tied ₹2,097 bag orders, the next bag order of ₹1,497 gets rank **4** under `RANK` and **3** under `DENSE_RANK` (Topic 3).

> <font color='purple'>**2. What are the top 2 orders per category, with each one's share of its category?**</font>

```sql
SELECT category, order_id, order_value_rs, rn,
  ROUND(100.0 * order_value_rs / category_total, 1) AS pct_of_category
FROM (SELECT category, order_id, order_value_rs,
        ROW_NUMBER() OVER (PARTITION BY category ORDER BY order_value_rs DESC, order_id) AS rn,
        SUM(order_value_rs) OVER (PARTITION BY category) AS category_total
      FROM seller_a_sales) AS ranked
WHERE rn <= 2
ORDER BY category, rn;
```

**Output**

```
+----------+----------+----------------+----+-----------------+
| category | order_id | order_value_rs | rn | pct_of_category |
+----------+----------+----------------+----+-----------------+
| bag      | 1107     | 2598           | 1  | 18.1            |
| bag      | 1036     | 2097           | 2  | 14.6            |
| dupatta  | 1111     | 1350           | 1  | 9.4             |
| dupatta  | 1042     | 1197           | 2  | 8.3             |
| jeans    | 1003     | 3897           | 1  | 9.9             |
| jeans    | 1068     | 3897           | 2  | 9.9             |
| kurta    | 1005     | 3598           | 1  | 6.7             |
| kurta    | 1016     | 3597           | 2  | 6.7             |
| shoes    | 1071     | 2398           | 1  | 13.4            |
| shoes    | 1012     | 2397           | 2  | 13.4            |
| top      | 1050     | 1647           | 1  | 14.0            |
| top      | 1027     | 1098           | 2  | 9.3             |
+----------+----------+----------------+----+-----------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `ROW_NUMBER() OVER (PARTITION BY category ...)` numbers each category's orders, with `order_id` as the tie-breaker (Topics 2 and 3).
- **Line 5** `SUM(...) OVER (PARTITION BY category)` is the category total, with `PARTITION BY` present (Topics 1 and 4).
- **Line 6** `AS ranked` names the derived table, and **Line 7** `WHERE rn <= 2` keeps the top 2 (Topic 3).
- **Line 2** the share divides each order by its category total, as in Topic 1.

<p align="center"><img src="images/06_top2_share_by_category.png" alt="Bars of the top 2 orders in each of 6 categories with their share of the category total, for example bag 18.1 and 14.6 percent, jeans 9.9 and 9.9, kurta 6.7 and 6.7" width="900"></p>

### <font color='green'>Outcome</font>

| | Careless version | Careful version |
|:--|:-:|:-:|
| Rows after adding a city total | 8 (`GROUP BY` collapsed the orders) | 111 (`OVER` keeps them) |
| Rank of the ₹1,497 bag order after two ties | 3 or 4, depending on the function | 4 under `RANK`, 3 under `DENSE_RANK` |
| Top 2 per category | Error, or 20 rows with `RANK` | 12 rows with `ROW_NUMBER` in a ranked subquery |
| `category_total` on a bag order | ₹151,505 (missing `PARTITION BY`) | ₹14,382 |

> <font color='green'>**Therefore,**</font> Use `OVER` when every detail row must stay beside a group figure, and `PARTITION BY` to name the group. Pick `ROW_NUMBER` for exactly N rows, `RANK` when ties share a place and leave a gap, and `DENSE_RANK` when ties share a place with no gap. Rank in an inner query, filter in the outer query, and check one group's total against `GROUP BY`.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **4**, because two orders share rank 2 and `RANK` skips rank 3. Give learners 30 seconds to respond in chat.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain what the OVER clause gives that GROUP BY cannot | `OVER` keeps every detail row and adds the group figure; `GROUP BY` collapses the rows |
| Compute an aggregate alongside each detail row using a window function | Write `SUM`, `COUNT` or `MAX` with `OVER (PARTITION BY ...)` and divide for a share |
| Apply ROW_NUMBER, RANK and DENSE_RANK to rank rows within a partition | `ORDER BY` inside `OVER` sets the order, and `PARTITION BY` restarts the numbers for each group |
| Compare ROW_NUMBER, RANK and DENSE_RANK on tied values | `ROW_NUMBER` splits ties, `RANK` shares a place then skips, `DENSE_RANK` shares a place with no skip |
| Retrieve the top N rows per group using a ranked subquery | Rank in an inner query, then `WHERE rn <= N` in the outer query |
| Debug a window query returning wrong totals because PARTITION BY is missing | An empty `OVER ()` makes one group; add `PARTITION BY` and check one group against `GROUP BY` |
| **Practical value** | Reports for a shop, a canteen or a delivery desk can rank and compare rows within a group without losing any detail |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
