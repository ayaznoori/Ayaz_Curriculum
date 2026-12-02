# <font color='#1d4ed8'>Lecture Script: Self Joins, Cross Joins and Subqueries</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Put exchange orders beside the originals | Join a table to itself to relate rows within one table | 28 |
| 2 | Build the listing grid | Explain what a CROSS JOIN produces and when it is intended | 24 |
| 3 | Show the shop average on every row | Write a scalar subquery in the SELECT list to attach an aggregate to every row | 30 |
| 4 | Find out why the total grew | Diagnose an inflated SUM caused by join fan-out | 28 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: spend the most time on the scalar subquery in Topic 3 and on the diagnosis in Topic 4.
> The self join and the cross join each rest on one idea; let learners predict the row count before every run.

---

## <font color='blue'>Scenario</font>

It is Friday evening at the packing desk of a **Snapdeal-style** marketplace. Seller A has sent out 120 orders this month, and some buyers swapped their item for another one. Each swap is a new order that points back at the order it replaced. Seller A also ships some orders in two or three parcels. On Saturday morning she must send one weekly summary to her manager.

> <font color="red">**🎯 Instructor Note**</font> Snapdeal is only the setting; do not claim it uses this data. The 120 orders, 150 parcels, 30 products and 4 sizes in `data/shop_a_orders_parcels.sql` are invented for teaching.
> Use SQLite 3.39 or later, or MySQL Workbench with MySQL 8.0 or later. Load the file first. Treat **today** in chat as 15 March 2026.

---

## <font color='blue'>Problem Statement</font>

Seller A wanted the parcel count beside each order, so she joined the order table to the parcel table and then added up the order amounts. The summary said the month's sales were **₹157,396**. The order table alone adds up to **₹127,850**. The summary was ₹29,546 too high, and the packing budget for next month was set from it. Nobody saw an error, because the query ran fine.

> <font color='purple'>**How do we relate rows inside one table, pair rows on purpose, attach one overall number to every row, and stop a join from inflating a total?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "After the order table is joined to the parcel table, will SUM of the order amounts be the same, lower or higher?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Last session you joined two tables on a matching key. Today the joins get stranger: one table joined to itself, two tables joined with no key, and a join that repeats rows. You run every query in **SQLite** or **MySQL Workbench**.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `INNER JOIN` on one table twice, two nicknames | Put an exchange order beside the order it replaced |
| 2 | `CROSS JOIN`, `LIMIT` | Pair every row of one table with every row of another |
| 3 | `(SELECT … )` in the SELECT list, `ROUND` | Attach one overall value to every row |
| 4 | `INNER JOIN`, `COUNT`, `SUM`, `GROUP BY`, `HAVING` | Find the rows that repeat and why the total grows |

Load the tables once: open `data/shop_a_orders_parcels.sql` in your tool and run it.

| Table | Rows | Columns |
|:--|:-:|:--|
| `shop_a_orders` | 120 | `order_id`, `shop_code`, `product_id`, `buyer_id`, `qty`, `amount_rupees`, `order_date`, `replaces_order_id` |
| `shop_a_catalog` | 30 | `product_id`, `title`, `category`, `price_rupees` |
| `shop_a_sizes` | 4 | `size_id`, `size_code`, `size_name` |
| `shop_a_parcels` | 150 | `parcel_id`, `order_id`, `parcel_no`, `weight_grams` |

> <font color="red">**🎯 Instructor Note**</font> `replaces_order_id` is blank (NULL) for a normal order and holds the older order's id for an exchange. 10 orders are exchanges.
> Run `SELECT sqlite_version();` first if learners use SQLite.

---

## <font color='blue'>How: Walking Through the Weekly Summary</font>

```mermaid
flowchart LR
    A["Topic 1<br>Self join"] --> B["Topic 2<br>Cross join"]
    B --> C["Topic 3<br>Scalar<br>subquery"]
    C --> D["Topic 4<br>Join fan-out"]
    D --> E["Closing<br>A total<br>we can trust"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Put Exchange Orders Beside the Originals</font> `28 min`

> <font color='purple'>**Order 85 says it replaces order 15, and both are rows of the same table. How do you read the two rows side by side?**</font>

In Joins: Combining Multiple Tables you matched `shop_a_orders` to `shop_a_catalog` with `ON`. A **self join** uses the same idea on one table: you list the table twice with two different nicknames, so SQL can treat it as two copies. One copy plays the exchange order (`e`), the other plays the order it replaced (`o`).

The column that links the two copies is `replaces_order_id` of the exchange, which equals `order_id` of the original.

### <font color='green'>Example: list every exchange next to its original</font>

> <font color='purple'>**What did each of the 10 exchange orders replace, and what did the buyer pay before and after?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 10 rows, one per exchange. Common wrong guess: 120 rows, because the table has 120 orders.

```sql
SELECT e.order_id AS exchange_order, o.order_id AS original_order,
  o.amount_rupees AS old_rs, e.amount_rupees AS new_rs
FROM shop_a_orders AS e
INNER JOIN shop_a_orders AS o
  ON o.order_id = e.replaces_order_id
ORDER BY e.order_id;
```

**Output**

```
+----------------+----------------+--------+--------+
| exchange_order | original_order | old_rs | new_rs |
+----------------+----------------+--------+--------+
| 85             | 15             | 1399   | 799    |
| 87             | 24             | 1198   | 1698   |
| 88             | 31             | 450    | 275    |
| 89             | 33             | 650    | 479    |
| 90             | 35             | 998    | 1398   |
| 99             | 36             | 1300   | 1698   |
| 109            | 49             | 799    | 1399   |
| 110            | 50             | 2397   | 1437   |
| 118            | 59             | 1300   | 1098   |
| 120            | 66             | 999    | 899    |
+----------------+----------------+--------+--------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `shop_a_orders AS e` is the first copy: the exchange order.
- **Lines 4–5** `shop_a_orders AS o` is the second copy: the original. `ON o.order_id = e.replaces_order_id` matches each exchange to the order it replaced.
- **Lines 1–2** `e.` and `o.` say which copy each column comes from, and `AS` renames the columns so the result is readable.
- **Line 6** `ORDER BY e.order_id` lists the exchanges in order.

> <font color='green'>**Result**</font> Ten exchanges come back. Orders with a blank `replaces_order_id` found no partner, so INNER JOIN left them out. Order 85, for example, replaced order 15 and cut the amount from ₹1,399 to ₹799.

### <font color='green'>Extending it: exchanges where the buyer paid more</font>

> <font color='purple'>**Which exchanges moved the buyer to a more expensive item, and by how much?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to guess how many of the 10 cost more. Expect 4: orders 87, 90, 99 and 109.

```sql
SELECT e.order_id AS exchange_order, o.order_id AS original_order,
  e.amount_rupees - o.amount_rupees AS extra_rs
FROM shop_a_orders AS e
INNER JOIN shop_a_orders AS o ON o.order_id = e.replaces_order_id
WHERE e.amount_rupees > o.amount_rupees
ORDER BY e.order_id;
```

**Output**

```
+----------------+----------------+----------+
| exchange_order | original_order | extra_rs |
+----------------+----------------+----------+
| 87             | 24             | 500      |
| 90             | 35             | 400      |
| 99             | 36             | 398      |
| 109            | 49             | 600      |
+----------------+----------------+----------+
```

> <font color='green'>**Result**</font> Four exchanges cost more. The calculated column works because both amounts now sit in the same row, one from each copy.

<p align="center"><img src="images/01_exchange_amount_change.png" alt="Bar chart of the change in rupees for each of the 10 exchange orders: four positive bars (87, 90, 99, 109) and six negative bars" width="900"></p>

### <font color='green'>Extending it: pairs of kurtas priced close together</font>

> <font color='purple'>**A self join can also pair rows that are not linked by an id. Which pairs of kurtas differ in price by no more than ₹50?**</font>

> <font color="red">**🎯 Instructor Note**</font> The catalog has 8 kurtas, so there are 28 pairs. Expect 5 close pairs, listed once each.

```sql
SELECT a.title AS kurta_a, b.title AS kurta_b,
  b.price_rupees - a.price_rupees AS gap_rs
FROM shop_a_catalog AS a
INNER JOIN shop_a_catalog AS b ON a.product_id < b.product_id
WHERE a.category = 'kurta' AND b.category = 'kurta'
  AND b.price_rupees - a.price_rupees BETWEEN -50 AND 50
ORDER BY a.product_id, b.product_id;
```

**Output**

```
+----------------------+-----------------------+--------+
| kurta_a              | kurta_b               | gap_rs |
+----------------------+-----------------------+--------+
| Cotton Kurta Red     | Printed Kurti Yellow  | 50     |
| Cotton Kurta Red     | Cotton Kurta White    | -20    |
| Linen Kurta Blue     | Linen Kurta Beige     | 49     |
| Festival Kurta Green | Festival Kurta Orange | 50     |
| Printed Kurti Yellow | Straight Kurta Black  | 50     |
+----------------------+-----------------------+--------+
```

> <font color='green'>**Result**</font> Five pairs of kurtas sit within ₹50 of each other, for example Cotton Kurta Red (₹499) and Cotton Kurta White (₹479). `a.product_id < b.product_id` lists each pair once.

### <font color='green'>Extending it: what if we use not-equal instead of less-than?</font>

> <font color='purple'>**How many kurta pairs come back with `<` and how many with `<>`?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: 28, 56 or 64? `<>` lists each pair twice (A with B, then B with A), so 56.

```sql
SELECT COUNT(*) AS pairs_less_than
FROM shop_a_catalog AS a
INNER JOIN shop_a_catalog AS b ON a.product_id < b.product_id
WHERE a.category = 'kurta' AND b.category = 'kurta';

SELECT COUNT(*) AS pairs_not_equal
FROM shop_a_catalog AS a
INNER JOIN shop_a_catalog AS b ON a.product_id <> b.product_id
WHERE a.category = 'kurta' AND b.category = 'kurta';
```

**Output**

```
+-----------------+
| pairs_less_than |
+-----------------+
| 28              |
+-----------------+

+-----------------+
| pairs_not_equal |
+-----------------+
| 56              |
+-----------------+
```

> <font color='green'>**Result**</font> `<` gives 28 pairs and `<>` gives 56, every pair twice. With 8 kurtas, the pairs are $\frac{8 \times 7}{2} = 28$.

> <font color='#b45309'>**Common mistake**</font> Using `<>` or no rule at all repeats every pair. Use `<` on the id to keep one row per pair.

### <font color='purple'>Quiz 1</font>

**Question:** What must you write to join `shop_a_orders` to itself so that SQL can tell the two copies apart?

**Options:**
- A) Nothing, SQL knows which copy is which
- B) A different nickname for each copy, such as `e` and `o`
- C) A different table name for each copy
- D) A `GROUP BY` on `order_id`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — with two copies of the same name, a column like `order_id` is ambiguous and the query fails.
- **B)** Correct — a nickname per copy lets `ON` and `SELECT` say which copy each column comes from.
- **C)** Wrong — there is only one table; its name cannot change.
- **D)** Wrong — `GROUP BY` collapses rows; it does not create a second copy.

---

## <font color='blue'>Topic 2: Build the Listing Grid</font> `24 min`

> <font color='purple'>**Seller A wants a listing line for every kurta in every size. No column links sizes to kurtas. How does SQL pair every row with every row?**</font>

A **CROSS JOIN** pairs every row of the left table with every row of the right table, with no `ON` rule. For $A$ rows on the left and $B$ rows on the right:

$$\boxed{\text{rows} = A \times B}$$

It is intended when you want every combination, such as every product in every size.

### <font color='green'>Example: kurtas in every size</font>

> <font color='purple'>**What do the first 8 lines of the kurta and size grid look like?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect each of the first two kurtas to appear 4 times, once per size. Common wrong guess: one row per kurta.

```sql
SELECT p.product_id, p.title, s.size_code
FROM shop_a_catalog AS p
CROSS JOIN shop_a_sizes AS s
WHERE p.category = 'kurta'
ORDER BY p.product_id, s.size_id
LIMIT 8;
```

**Output**

```
+------------+------------------+-----------+
| product_id | title            | size_code |
+------------+------------------+-----------+
| 1          | Cotton Kurta Red | S         |
| 1          | Cotton Kurta Red | M         |
| 1          | Cotton Kurta Red | L         |
| 1          | Cotton Kurta Red | XL        |
| 2          | Linen Kurta Blue | S         |
| 2          | Linen Kurta Blue | M         |
| 2          | Linen Kurta Blue | L         |
| 2          | Linen Kurta Blue | XL        |
+------------+------------------+-----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `CROSS JOIN shop_a_sizes AS s` pairs each kurta with all 4 sizes. There is no `ON`, because no rule is needed.
- **Line 4** `WHERE` keeps only the kurtas before pairing.
- **Lines 5–6** `ORDER BY` sorts by product, then size, and `LIMIT 8` shows the first 8 rows of the grid.

> <font color='green'>**Result**</font> Cotton Kurta Red appears in S, M, L and XL, then Linen Kurta Blue in the same four sizes. Each kurta is repeated once per size.

### <font color='green'>Extending it: count the grid</font>

> <font color='purple'>**How many lines does the whole grid have, and do the counts match $A \times B$?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask for a number first. Expect 32, since $8 \times 4 = 32$.

```sql
SELECT COUNT(*) AS grid_rows,
  COUNT(DISTINCT p.product_id) AS kurtas,
  COUNT(DISTINCT s.size_code) AS sizes
FROM shop_a_catalog AS p
CROSS JOIN shop_a_sizes AS s
WHERE p.category = 'kurta';
```

**Output**

```
+-----------+--------+-------+
| grid_rows | kurtas | sizes |
+-----------+--------+-------+
| 32        | 8      | 4     |
+-----------+--------+-------+
```

> <font color='green'>**Result**</font> 32 grid rows from 8 kurtas and 4 sizes, which matches $8 \times 4 = 32$. If a fifth size is added, the grid grows to $8 \times 5 = 40$ rows.

<p align="center"><img src="images/02_listing_grid.png" alt="Grid of dots with 8 kurtas down the side and 4 sizes across, 32 dots in total" width="900"></p>

### <font color='green'>Extending it: a cross join nobody meant to write</font>

> <font color='purple'>**What happens if you write the order and catalog join and forget the ON rule?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: 120, 150 or 3,600? Expect 3,600, since $120 \times 30 = 3600$. In MySQL Workbench the same query also runs without an error.

```sql
SELECT COUNT(*) AS rows_out
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p;
```

**Output**

```
+----------+
| rows_out |
+----------+
| 3600     |
+----------+
```

> <font color='green'>**Result**</font> 3,600 rows, which is $120 \times 30$: every order paired with every product, and no error. A missing `ON` turns a join into a cross join.

> <font color='#b45309'>**Common mistake**</font> A huge row count with no error is the sign of a missing `ON`. A cross join is right only when you want every combination.

### <font color='purple'>Quiz 2</font>

**Question:** Seller A adds a fifth size, XXL, to the size table. How many lines does the kurta grid have now, with 8 kurtas and a `CROSS JOIN`?

**Options:**
- A) 13
- B) 32
- C) 40
- D) 8

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — 13 adds the two counts ($8 + 5$), but a cross join multiplies them.
- **B)** Wrong — 32 is the grid with 4 sizes, before XXL was added.
- **C)** Correct — a cross join gives $8 \times 5 = 40$ rows.
- **D)** Wrong — 8 is the number of kurtas; each one is repeated once per size.

---

## <font color='blue'>Topic 3: Show the Shop Average on Every Row</font> `30 min`

> <font color='purple'>**The manager wants every order to show the shop's average order next to it. An average is one number for all rows, so how do you attach it?**</font>

A **scalar subquery** is a `SELECT` inside round brackets that returns exactly one value: one row and one column. Written in the SELECT list, it gives every output row that same value. You used `AVG` and `SUM` in Aggregation and GROUP BY; here an aggregate sits inside the brackets and the outer query keeps its rows. `ROUND(…, 2)` keeps two decimals, as in Text, Dates and Calculated Columns.

### <font color='green'>Example: the average beside each order</font>

> <font color='purple'>**What do the first five orders look like with the shop average next to each?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 5 rows with the same average on every row. Common wrong guess: one row, as with a plain `AVG`.

```sql
SELECT order_id, amount_rupees,
  (SELECT ROUND(AVG(amount_rupees), 2)
   FROM shop_a_orders) AS avg_order_rs
FROM shop_a_orders
WHERE order_id <= 5
ORDER BY order_id;
```

**Output**

```
+----------+---------------+--------------+
| order_id | amount_rupees | avg_order_rs |
+----------+---------------+--------------+
| 1        | 4998          | 1065.42      |
| 2        | 375           | 1065.42      |
| 3        | 900           | 1065.42      |
| 4        | 650           | 1065.42      |
| 5        | 899           | 1065.42      |
+----------+---------------+--------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–3** The brackets hold a full query that returns one value: the average of all 120 order amounts. `AS avg_order_rs` names the new column.
- **Lines 4–6** The outer query keeps its 5 rows. The inner query ignores the outer `WHERE`, so it averages all 120 orders.

> <font color='green'>**Result**</font> Five rows come back and each shows ₹1065.42, the average of all 120 orders, not of the 5 rows.

### <font color='green'>Extending it: how far is each order from the average?</font>

> <font color='purple'>**How much above or below the shop average is each of the largest orders?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask which order is largest. Expect order 1 (₹4,998) first. Subtracting the subquery from `amount_rupees` works like any other number.

```sql
SELECT order_id, amount_rupees,
  amount_rupees - (SELECT ROUND(AVG(amount_rupees), 2)
                   FROM shop_a_orders) AS gap_rs
FROM shop_a_orders
ORDER BY amount_rupees DESC, order_id
LIMIT 5;
```

**Output**

```
+----------+---------------+---------+
| order_id | amount_rupees | gap_rs  |
+----------+---------------+---------+
| 1        | 4998          | 3932.58 |
| 57       | 2847          | 1781.58 |
| 11       | 2798          | 1732.58 |
| 25       | 2798          | 1732.58 |
| 40       | 2798          | 1732.58 |
+----------+---------------+---------+
```

> <font color='green'>**Result**</font> The five largest orders sit between ₹1,732.58 and ₹3,932.58 above the average. The subquery is a single number, so it can be used in arithmetic.

### <font color='green'>Extending it: each order as a share of the total</font>

> <font color='purple'>**What percent of the month's sales is each of the five largest orders?**</font>

> <font color="red">**🎯 Instructor Note**</font> The total is ₹127,850, so a ₹4,998 order is about 3.91 percent. `100.0 *` forces a decimal answer.

```sql
SELECT order_id, amount_rupees,
  ROUND(100.0 * amount_rupees /
    (SELECT SUM(amount_rupees) FROM shop_a_orders), 2) AS pct_of_total
FROM shop_a_orders
ORDER BY amount_rupees DESC, order_id
LIMIT 5;
```

**Output**

```
+----------+---------------+--------------+
| order_id | amount_rupees | pct_of_total |
+----------+---------------+--------------+
| 1        | 4998          | 3.91         |
| 57       | 2847          | 2.23         |
| 11       | 2798          | 2.19         |
| 25       | 2798          | 2.19         |
| 40       | 2798          | 2.19         |
+----------+---------------+--------------+
```

> <font color='green'>**Result**</font> Each of the top orders is under 4 percent of the ₹127,850 total. The inner query gives the total once and every row divides by it.

### <font color='green'>Extending it: two values in one subquery</font>

> <font color='purple'>**What if the brackets return two columns, the smallest and the largest amount?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect an error. SQLite says "sub-select returns 2 columns"; MySQL Workbench shows Error Code 1241, "Operand should contain 1 column(s)".

```sql
SELECT order_id,
  (SELECT MIN(amount_rupees), MAX(amount_rupees)
   FROM shop_a_orders) AS spread
FROM shop_a_orders
WHERE order_id = 1;
```

**Output**

```
Error: sub-select returns 2 columns - expected 1
```

> <font color='#b45309'>**Common mistake**</font> A scalar subquery gives back one value. For the smallest and the largest, write two subqueries, each with its own name.

<p align="center"><img src="images/03_orders_vs_average.png" alt="Bar chart of the first ten order amounts with a dashed line at the shop average of 1065.42 rupees" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** `SELECT order_id, (SELECT AVG(amount_rupees) FROM shop_a_orders) AS avg_rs FROM shop_a_orders` runs on 120 orders. What does the `avg_rs` column show?

**Options:**
- A) The same average on all 120 rows
- B) A different average on each row, taken from that row only
- C) A single row with one average
- D) An error, because an aggregate needs `GROUP BY`

**Correct Answer:** A

**Explanation:**
- **A)** Correct — the subquery returns one value, so every output row shows that same value.
- **B)** Wrong — the inner query does not look at the outer row; it averages the whole table.
- **C)** Wrong — the outer query has no aggregate, so it keeps all 120 rows.
- **D)** Wrong — the aggregate lives inside the brackets, where it is a complete query on its own.

---

## <font color='blue'>Topic 4: Find Out Why the Total Grew</font> `28 min`

> <font color='purple'>**The summary said ₹157,396 and the order table says ₹127,850. Where did the extra ₹29,546 come from?**</font>

A join pairs each left row with every right row that has the same key. An order that ships in 2 parcels has 2 parcel rows, so the join prints that order twice. This is **join fan-out**. A `SUM` over the order amount then adds the same amount again for every extra parcel. For one order with amount $x$ and $n$ parcels:

$$\boxed{\text{amount added to SUM} = n \times x}$$

### <font color='green'>Example: the same total, two ways</font>

> <font color='purple'>**What is the order total from the order table alone, and what is it after the join to parcels?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect ₹127,850 alone and ₹157,396 joined, over 150 rows. Common wrong guess: the same total, because no order was added.

```sql
SELECT SUM(amount_rupees) AS orders_total_rs
FROM shop_a_orders;

SELECT SUM(o.amount_rupees) AS joined_total_rs, COUNT(*) AS joined_rows
FROM shop_a_orders AS o
INNER JOIN shop_a_parcels AS p ON p.order_id = o.order_id;
```

**Output**

```
+-----------------+
| orders_total_rs |
+-----------------+
| 127850          |
+-----------------+

+-----------------+-------------+
| joined_total_rs | joined_rows |
+-----------------+-------------+
| 157396          | 150         |
+-----------------+-------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** `SUM` over the order table alone counts each of the 120 orders once.
- **Lines 4–6** After the join, there is one row per parcel, so `COUNT(*)` is 150, not 120.
- **Line 4** `SUM(o.amount_rupees)` now adds an order's amount once for every parcel row it sits on.

> <font color='green'>**Result**</font> The joined total is ₹157,396 against ₹127,850: ₹29,546 too high ($157396 - 127850 = 29546$). The rows grew from 120 to 150, and the total grew with them.

### <font color='green'>Extending it: find the orders that repeat</font>

> <font color='purple'>**Which orders appear more than once in the joined rows?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect orders 40, 111, 112 and 118 with 3 rows each. Together 26 orders repeat: 22 twice and 4 three times.

```sql
SELECT o.order_id, o.amount_rupees, COUNT(*) AS rows_after_join
FROM shop_a_orders AS o
INNER JOIN shop_a_parcels AS p ON p.order_id = o.order_id
GROUP BY o.order_id, o.amount_rupees
HAVING COUNT(*) > 1
ORDER BY rows_after_join DESC, o.order_id
LIMIT 5;
```

**Output**

```
+----------+---------------+-----------------+
| order_id | amount_rupees | rows_after_join |
+----------+---------------+-----------------+
| 40       | 2798          | 3               |
| 111      | 799           | 3               |
| 112      | 299           | 3               |
| 118      | 1098          | 3               |
| 2        | 375           | 2               |
+----------+---------------+-----------------+
```

> <font color='green'>**Result**</font> Orders 40, 111, 112 and 118 each sit on 3 rows after the join, so each adds 3 times its amount. `GROUP BY` and `HAVING` from Aggregation and GROUP BY reveal the repeats.

### <font color='green'>Extending it: does DISTINCT fix the sum?</font>

> <font color='purple'>**COUNT(DISTINCT) fixes the order count. Does SUM(DISTINCT) fix the total?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: 127,850 or something else? `SUM(DISTINCT x)` adds each different amount once, so orders with equal amounts collapse into one.
> Expect 150 rows, 120 orders and a far smaller sum.

```sql
SELECT COUNT(*) AS joined_rows,
  COUNT(DISTINCT o.order_id) AS orders_n,
  SUM(DISTINCT o.amount_rupees) AS distinct_sum_rs
FROM shop_a_orders AS o
INNER JOIN shop_a_parcels AS p ON p.order_id = o.order_id;
```

**Output**

```
+-------------+----------+-----------------+
| joined_rows | orders_n | distinct_sum_rs |
+-------------+----------+-----------------+
| 150         | 120      | 52923           |
+-------------+----------+-----------------+
```

> <font color='green'>**Result**</font> `COUNT(DISTINCT o.order_id)` gives the true 120 orders. `SUM(DISTINCT o.amount_rupees)` gives ₹52,923, far below ₹127,850, because two orders with the same amount count once.

> <font color='#b45309'>**Common mistake**</font> Do not use `SUM(DISTINCT …)` to undo fan-out. It removes real orders that share an amount.

### <font color='green'>Extending it: take the total from the order table alone</font>

> <font color='purple'>**How do you show the correct total and the parcel count in one result without repeating any order?**</font>

> <font color="red">**🎯 Instructor Note**</font> Each scalar subquery reads one table, so no order is repeated. Expect ₹127,850 and 150.

```sql
SELECT
  (SELECT SUM(amount_rupees) FROM shop_a_orders) AS orders_total_rs,
  (SELECT COUNT(*) FROM shop_a_parcels) AS parcels_n;
```

**Output**

```
+-----------------+-----------+
| orders_total_rs | parcels_n |
+-----------------+-----------+
| 127850          | 150       |
+-----------------+-----------+
```

> <font color='green'>**Result**</font> The result shows ₹127,850 and 150 parcels, each calculated from one table. Join the parcel table only when a parcel column is needed, and do not sum an order column after that join.

<p align="center"><img src="images/04_rows_by_parcels.png" alt="Bar chart of orders by parcel count: 94 orders with 1 parcel, 22 with 2 parcels and 4 with 3 parcels, giving 150 rows after the join" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** An order of ₹800 ships in 3 parcels. After the order table is joined to the parcel table, how much does this order add to `SUM(o.amount_rupees)`?

**Options:**
- A) ₹800
- B) ₹1,600
- C) ₹3,200
- D) ₹2,400

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — ₹800 is the amount counted once, which is right only with one parcel.
- **B)** Wrong — ₹1,600 is the extra over the true amount ($2 \times 800$), not the total added.
- **C)** Wrong — ₹3,200 would need 4 rows, but the order has 3 parcels.
- **D)** Correct — the order sits on 3 rows, so it adds $3 \times 800 = 2400$.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Back to the weekly summary: the joined query said ₹157,396 and the true month was ₹127,850. Each topic now plays its part.

> <font color='purple'>**1. Which exchanges cost the buyer more, and how far is each from the shop average?**</font>

```sql
SELECT e.order_id AS exchange_order, o.order_id AS original_order,
  ROUND(e.amount_rupees - (SELECT AVG(amount_rupees)
                           FROM shop_a_orders), 2) AS vs_avg_rs
FROM shop_a_orders AS e
INNER JOIN shop_a_orders AS o ON o.order_id = e.replaces_order_id
WHERE e.amount_rupees > o.amount_rupees
ORDER BY e.order_id;
```

**Output**

```
+----------------+----------------+-----------+
| exchange_order | original_order | vs_avg_rs |
+----------------+----------------+-----------+
| 87             | 24             | 632.58    |
| 90             | 35             | 332.58    |
| 99             | 36             | 632.58    |
| 109            | 49             | 333.58    |
+----------------+----------------+-----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 4–5** The self join pairs each exchange with its original (Topic 1).
- **Lines 2–3** The scalar subquery attaches the shop average to every row (Topic 3).
- **Line 6** `WHERE` keeps the exchanges that cost more than the original.

> <font color='purple'>**2. How many listing lines does the kurta grid need, and what is the true total and parcel count?**</font>

```sql
SELECT
  (SELECT COUNT(*) FROM shop_a_catalog AS p
   CROSS JOIN shop_a_sizes AS s WHERE p.category = 'kurta') AS grid_rows,
  (SELECT SUM(amount_rupees) FROM shop_a_orders) AS orders_total_rs,
  (SELECT COUNT(*) FROM shop_a_parcels) AS parcels_n;
```

**Output**

```
+-----------+-----------------+-----------+
| grid_rows | orders_total_rs | parcels_n |
+-----------+-----------------+-----------+
| 32        | 127850          | 150       |
+-----------+-----------------+-----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–3** A cross join counts $8 \times 4$ grid rows on purpose (Topic 2).
- **Line 4** The total comes from the order table alone, so no parcel repeats an order (Topic 4).
- **Line 5** The parcel count comes from the parcel table alone (Topics 3 and 4).

<p align="center"><img src="images/05_total_comparison.png" alt="Bar chart comparing the true total of 127850 rupees, the joined total of 157396 rupees and the SUM DISTINCT total of 52923 rupees" width="900"></p>

### <font color='green'>Outcome</font>

| | Joined to parcels, then SUM | Order table alone |
|:--|:-:|:-:|
| Rows read | 150 | 120 |
| Total of order amounts | ₹157,396 | ₹127,850 |
| Error in the total | ₹29,546 too high | none |
| Orders on more than one row | 26 | 0 |

> <font color='green'>**Therefore,**</font> The summary was ₹29,546 too high because an order that ships in several parcels was added once per parcel. Take a total from the table that holds the amount, and join the parcel table only when a parcel column is needed.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: after the join, SUM is higher, ₹157,396 against ₹127,850.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Self join | List the table twice with two nicknames; `ON` links `replaces_order_id` to `order_id`, giving 10 exchange pairs |
| CROSS JOIN | Every row meets every row with no `ON`: $8 \times 4 = 32$ grid lines; a missing `ON` gives 3,600 |
| Scalar subquery in the SELECT list | One value in brackets sits on every row, like the ₹1065.42 shop average |
| Join fan-out | An order repeats once per parcel, so SUM rose from ₹127,850 to ₹157,396 |
| **Practical value** | You can link rows within a table, build every combination on purpose, and catch a total that is too high before it reaches a report |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
