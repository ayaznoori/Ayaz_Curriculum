# <font color='#1d4ed8'>Lecture Script: Self and Cross Joins with Subqueries</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Relate rows inside one table | Join a table to itself to relate rows within one table | 24 |
| 2 | Pair every row, then attach one number | Explain what a CROSS JOIN produces and when it is intended<br>Write a scalar subquery in the SELECT list to attach an aggregate to every row | 34 |
| 3 | Find the inflated total | Diagnose an inflated SUM caused by join fan-out | 28 |
| 4 | Catch the LEFT JOIN that turned inner | Debug a LEFT JOIN silently reduced to an inner join by a WHERE filter | 24 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: keep the self-join syntax brisk in Topic 1; Topic 2 carries two ideas, so move quickly from the CROSS JOIN counts to the subquery.
> Give most time to Topics 3 and 4: both are silent errors, and learners must check row counts before they trust a total.

---

## <font color='blue'>Scenario</font>

**One Friday, three desk moments** at an **Amazon India-style** marketplace, where Seller A's **SHOP-A** storefront keeps its orders in separate tables.

- **10:00** The stock desk wants a count sheet with every category in every size. No table lists those pairs.
- **14:00** The analyst adds parcel details to the revenue report. The total jumps by about ₹28000.
- **17:00** She adds a March date filter to the "all buyers" list. Twelve buyers disappear without any message.

The tables are invented for teaching: 120 orders, 30 products, 36 buyers, 4 sizes and 150 parcel rows.

> <font color="red">**🎯 Instructor Note**</font> Amazon is only the setting; do not claim it uses this data. Use **SQLite** (3.39 or later) or **MySQL Workbench** (MySQL 8.0 or later); load `data/shop_a_selfcross.sql` first.
> Treat **today** in chat as **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

On Friday, Seller A's analyst sent two reports to the owner. The revenue report said ₹152462; the order desk had counted ₹124498. The "all buyers" list showed 24 buyers, but the shop has 36. She had joined more tables and added a filter, and every query ran without an error. Seller A nearly paid March buyer rewards from a list that was missing 12 buyers.

> <font color='purple'>**How do you relate rows in one table, pair rows on purpose, attach one overall number to each row, and stop a join from inflating or shrinking a report?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "The order and product join gives ₹124498. After one more join to the parcel table, will SUM be the same, higher or lower?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

In Joins: Combining Multiple Tables you used **INNER JOIN** and **LEFT JOIN**, and predicted how many rows a join returns. Today you run every query in **SQLite** or **MySQL Workbench**, on six tables.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Self join, two nicknames for one table | Match a table to itself through an id stored in the same table |
| 2 | `CROSS JOIN`, scalar subquery `( SELECT … )` | Pair every row with every row; read one number from a query and show it on every row |
| 3 | Row count before and after a join | Spot a total that grew because a key repeats |
| 4 | `LEFT JOIN`, `ON` and `WHERE` | Decide which clause may filter the optional table |

Load the tables once: open `data/shop_a_selfcross.sql` in your tool and execute it.

| Table | Rows | Columns | Note |
|:--|:-:|:--|:--|
| `shop_a_orders` | 120 | `order_id`, `shop_code`, `product_id`, `buyer_id`, `qty`, `order_date` | Same orders as the Joins session |
| `shop_a_catalog` | 30 | `product_id`, `title`, `category_id`, `price_rupees` | Same as the Joins session |
| `shop_a_categories` | 8 | `category_id`, `category_name` | Same as the Joins session |
| `shop_a_buyers` | 36 | `buyer_id`, `buyer_name`, `city_code`, `referred_by` | New column `referred_by` holds the `buyer_id` of the buyer who invited this one |
| `shop_a_sizes` | 4 | `size_id`, `size_label` | S, M, L, XL |
| `shop_a_parcels` | 150 | `parcel_id`, `order_id`, `parcel_no`, `weight_grams` | One order can ship in 1, 2 or 3 parcels |

> <font color="red">**🎯 Instructor Note**</font> Run `SELECT sqlite_version();` first. MySQL Workbench shows different error codes from SQLite; the notes in Topics 1 and 2 give both.

---

## <font color='blue'>How: Walking Through the Friday Reports</font>

```mermaid
flowchart LR
    A["Topic 1<br>Self join:<br>buyer and referrer"] --> B["Topic 2<br>CROSS JOIN and<br>scalar subquery"]
    B --> C["Topic 3<br>Fan-out:<br>inflated SUM"]
    C --> D["Topic 4<br>LEFT JOIN turned<br>inner by WHERE"]
    D --> E["Closing<br>Reports the owner<br>can trust"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Relate Rows Inside One Table</font> `24 min`

> <font color='purple'>**Seller A pays a bonus to a buyer who invites a friend. The invite is stored in the same table as the buyer. How do you show each buyer next to the buyer who invited them?**</font>

In Joins: Combining Multiple Tables you matched a key in one table to a key in another. Here both keys live in `shop_a_buyers`: the column `referred_by` holds the `buyer_id` of the inviting buyer, and it is blank when nobody invited this buyer.

A **self join** joins a table to itself. You write the table twice with two nicknames. One nickname plays the buyer (`b`) and the other plays the referrer (`r`).

### <font color='green'>Example: show each buyer with the buyer who invited them</font>

> <font color='purple'>**Who referred buyers 1 to 12?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 8 rows, not 12: buyers 1, 4, 7 and 9 have no referrer. Common wrong guess: all 12 rows appear.

```sql
SELECT b.buyer_id, b.buyer_name AS buyer,
  r.buyer_name AS referred_by_name
FROM shop_a_buyers AS b
INNER JOIN shop_a_buyers AS r
  ON r.buyer_id = b.referred_by
WHERE b.buyer_id <= 12
ORDER BY b.buyer_id;
```

**Output**

```
+----------+--------------+------------------+
| buyer_id |    buyer     | referred_by_name |
+----------+--------------+------------------+
| 2        | Lakshmi Khan | Lakshmi Menon    |
| 3        | Sneha Reddy  | Lakshmi Menon    |
| 5        | Nikhil Patel | Lakshmi Khan     |
| 6        | Rohan Shah   | Lakshmi Khan     |
| 8        | Priya Das    | Sneha Reddy      |
| 10       | Nikhil Singh | Sneha Reddy      |
| 11       | Arjun Khan   | Nikhil Patel     |
| 12       | Kavya Singh  | Nikhil Patel     |
+----------+--------------+------------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `shop_a_buyers AS b` is the first copy of the table. Read it as "the buyer".
- **Lines 4–5** `INNER JOIN shop_a_buyers AS r` brings in the second copy. `ON r.buyer_id = b.referred_by` says: the referrer's own id equals the id stored in the buyer's `referred_by`.
- **Lines 1–2** `b.` and `r.` tell the database which copy each column comes from, so `AS referred_by_name` can label the referrer's name.
- **Lines 6–7** `WHERE` and `ORDER BY` work as before, on the joined rows.

> <font color='green'>**Result**</font> Eight of the first twelve buyers have a referrer. Buyer 2, Lakshmi Khan, was invited by buyer 1, Lakshmi Menon.

### <font color='green'>Extending it: keep the buyers nobody invited</font>

> <font color='purple'>**How many of the 36 buyers have a referrer, and how do we keep the rest in the list?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask which join keeps unmatched left rows. Expect LEFT JOIN; the answer is 16 of 36.

```sql
SELECT COUNT(*) AS buyers_listed,
  COUNT(r.buyer_id) AS with_referrer
FROM shop_a_buyers AS b
LEFT JOIN shop_a_buyers AS r
  ON r.buyer_id = b.referred_by;
```

**Output**

```
+---------------+---------------+
| buyers_listed | with_referrer |
+---------------+---------------+
| 36            | 16            |
+---------------+---------------+
```

> <font color='green'>**Result**</font> All 36 buyers stay in the list; `COUNT(r.buyer_id)` skips the NULLs, so 16 have a referrer and 20 do not.

<p align="center"><img src="images/01_buyers_with_and_without_referrer.png" alt="Bar chart of 36 Seller A buyers: 16 with a referrer and 20 without a referrer" width="900"></p>

### <font color='green'>Extending it: who invited the most buyers?</font>

> <font color='purple'>**Which referrers brought in more than one buyer?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners which copy of the table to group by. They group by the referrer, `r`, because each referrer owns the count.

```sql
SELECT r.buyer_name AS referrer, COUNT(*) AS referred_n
FROM shop_a_buyers AS b
INNER JOIN shop_a_buyers AS r
  ON r.buyer_id = b.referred_by
GROUP BY r.buyer_id, r.buyer_name
HAVING COUNT(*) > 1
ORDER BY referred_n DESC, r.buyer_id;
```

**Output**

```
+---------------+------------+
|   referrer    | referred_n |
+---------------+------------+
| Lakshmi Menon | 2          |
| Lakshmi Khan  | 2          |
| Sneha Reddy   | 2          |
| Nikhil Patel  | 2          |
+---------------+------------+
```

> <font color='green'>**Result**</font> Four referrers brought in two buyers each. This is **GROUP BY** and **HAVING** from Aggregation and GROUP BY, now running on a self join.

### <font color='green'>Extending it: pairs of products in the same category</font>

> <font color='purple'>**Which two products of the same category are priced within ₹50 of each other?**</font>

> <font color="red">**🎯 Instructor Note**</font> The test `a.product_id < b.product_id` keeps each pair once. Ask learners what happens without it before the next block.

```sql
SELECT a.title AS product_a, b.title AS product_b,
  ABS(a.price_rupees - b.price_rupees) AS gap_rs
FROM shop_a_catalog AS a
INNER JOIN shop_a_catalog AS b
  ON b.category_id = a.category_id
  AND a.product_id < b.product_id
WHERE ABS(a.price_rupees - b.price_rupees) <= 50
ORDER BY gap_rs, a.product_id, b.product_id;
```

**Output**

```
+----------------------+--------------------------+--------+
|      product_a       |        product_b         | gap_rs |
+----------------------+--------------------------+--------+
| Cotton Kurta Red     | Cotton Kurta White       | 20     |
| Striped Tee Navy     | Oversized Tee Cream      | 20     |
| Graphic Tee Black    | Striped Tee Navy         | 30     |
| Linen Kurta Blue     | Linen Kurta Beige        | 49     |
| Cotton Kurta Red     | Printed Kurti Yellow     | 50     |
| Festival Kurta Green | Festival Kurta Orange    | 50     |
| Printed Kurti Yellow | Straight Kurta Black     | 50     |
| Round Neck Tee White | Graphic Tee Black        | 50     |
| Graphic Tee Black    | Oversized Tee Cream      | 50     |
| Polo T-Shirt Green   | Oversized Tee Cream      | 50     |
| Cotton Dupatta Pink  | Printed Dupatta Red      | 50     |
| Slim Fit Jeans Blue  | Straight Jeans Black     | 50     |
| Straight Jeans Black | Denim Jeans Grey         | 50     |
| Printed Dupatta Red  | Block Print Dupatta Blue | 50     |
+----------------------+--------------------------+--------+
```

> <font color='green'>**Result**</font> Fourteen pairs. Cotton Kurta Red and Cotton Kurta White are the closest, only ₹20 apart.

### <font color='green'>Extending it: leave out the nicknames</font>

> <font color='purple'>**What happens if both copies of the table keep the same name and no nickname?**</font>

> <font color="red">**🎯 Instructor Note**</font> SQLite prints the message below; MySQL Workbench shows Error Code 1066, "Not unique table/alias: 'shop_a_buyers'".

```sql
SELECT buyer_name
FROM shop_a_buyers AS b
INNER JOIN shop_a_buyers AS r
  ON r.buyer_id = b.referred_by;
```

**Output**

```
Parse error near line 1: ambiguous column name: buyer_name
  SELECT buyer_name FROM shop_a_buyers AS b INNER JOIN shop_a_buyers AS r   ON r
         ^--- error here
```

> <font color='#b45309'>**Common mistake**</font> Both copies have a `buyer_name` column, so a bare `buyer_name` is ambiguous. Write `b.buyer_name` or `r.buyer_name`. If you also drop the `a.product_id < b.product_id` test from the pair query, every product pairs with itself and every pair appears twice: 58 rows instead of 14.

### <font color='purple'>Quiz 1</font>

**Question:** In a self join of `shop_a_buyers AS b` and `shop_a_buyers AS r`, which `ON` line matches each buyer to the buyer who invited them?

**Options:**
- A) `ON r.buyer_id = b.buyer_id`
- B) `ON r.buyer_id = b.referred_by`
- C) `ON r.referred_by = b.referred_by`
- D) `ON b.buyer_id = b.referred_by`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — every buyer matches the copy of themselves, so `r` is never the referrer.
- **B)** Correct — the referrer's own id must equal the id stored in the buyer's `referred_by`.
- **C)** Wrong — this pairs buyers who share the same inviter, not a buyer with the inviter.
- **D)** Wrong — it compares two columns of the same copy `b`, so `r` is never used.

---

## <font color='blue'>Topic 2: Pair Every Row, Then Attach One Number</font> `34 min`

> <font color='purple'>**The stock desk wants every category in every size, and no table lists those pairs. Which join builds them?**</font>

A **CROSS JOIN** pairs each row of the left table with each row of the right table. It has no `ON`, because there is no matching rule: every pair is wanted. The rows out are the left rows times the right rows.

$$\boxed{\text{rows out} = \text{left rows} \times \text{right rows}}$$

### <font color='green'>Example: every category in every size</font>

> <font color='purple'>**What do the first two categories look like when each is paired with S, M, L and XL?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 8 rows: $2 \times 4 = 8$. Common wrong guess: 4 rows, one per size.

```sql
SELECT c.category_name, s.size_label
FROM shop_a_categories AS c
CROSS JOIN shop_a_sizes AS s
WHERE c.category_id <= 2
ORDER BY c.category_id, s.size_id;
```

**Output**

```
+---------------+------------+
| category_name | size_label |
+---------------+------------+
| Kurta         | S          |
| Kurta         | M          |
| Kurta         | L          |
| Kurta         | XL         |
| Tee           | S          |
| Tee           | M          |
| Tee           | L          |
| Tee           | XL         |
+---------------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–3** `CROSS JOIN` pairs every category row with every size row; there is no `ON`.
- **Line 4** `WHERE` keeps only categories 1 and 2 (Kurta and Tee), so the grid fits on screen.
- **Line 5** `ORDER BY` lists each category's four sizes together.

> <font color='green'>**Result**</font> Each of the 2 categories appears once per size, so $2 \times 4 = 8$ rows.

### <font color='green'>Extending it: count the full grid</font>

> <font color='purple'>**How many rows does the stock sheet have for all 8 categories?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask for the number first: $8 \times 4 = 32$.

```sql
SELECT COUNT(*) AS grid_rows
FROM shop_a_categories AS c
CROSS JOIN shop_a_sizes AS s;
```

**Output**

```
+-----------+
| grid_rows |
+-----------+
| 32        |
+-----------+
```

> <font color='green'>**Result**</font> 32 rows, a sheet the stock desk can print and fill in. This is the intended use of a CROSS JOIN: a small grid whose size you can predict.

### <font color='green'>Extending it: the accidental cross join</font>

> <font color='purple'>**What if you pair every order with every product?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: 120, 150 or 3600? The answer is $120 \times 30 = 3600$. Also: in MySQL an `INNER JOIN` with no `ON` behaves the same way.

```sql
SELECT COUNT(*) AS pair_rows
FROM shop_a_orders AS o
CROSS JOIN shop_a_catalog AS p;
```

**Output**

```
+-----------+
| pair_rows |
+-----------+
| 3600      |
+-----------+
```

> <font color='green'>**Result**</font> 3600 rows, and almost all of them are meaningless pairs. A join that returns far more rows than the larger table usually means a missing `ON`.

<p align="center"><img src="images/02_cross_join_rows_intended_vs_accidental.png" alt="Bar chart of rows from a CROSS JOIN: 32 for categories times sizes and 3600 for orders times products" width="900"></p>

### <font color='green'>Example: attach the shop's average price to every row</font>

> <font color='purple'>**A cross join gave every row a partner. What if every row only needs one number, such as the average price of the whole shop?**</font>

A **scalar subquery** is a `SELECT` inside brackets that returns exactly one row and one column. In the `SELECT` list, the database runs it and shows that one value on every output row.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 8 kurta rows, each with the same `shop_avg` of 798.7. Common wrong guess: the average changes from row to row.

```sql
SELECT title, price_rupees,
  (SELECT ROUND(AVG(price_rupees), 1)
   FROM shop_a_catalog) AS shop_avg
FROM shop_a_catalog
WHERE category_id = 1
ORDER BY product_id;
```

**Output**

```
+-----------------------+--------------+----------+
|         title         | price_rupees | shop_avg |
+-----------------------+--------------+----------+
| Cotton Kurta Red      | 499          | 798.7    |
| Linen Kurta Blue      | 650          | 798.7    |
| Festival Kurta Green  | 799          | 798.7    |
| Printed Kurti Yellow  | 549          | 798.7    |
| Straight Kurta Black  | 599          | 798.7    |
| Linen Kurta Beige     | 699          | 798.7    |
| Festival Kurta Orange | 849          | 798.7    |
| Cotton Kurta White    | 479          | 798.7    |
+-----------------------+--------------+----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–3** The brackets hold a full query. `AVG(price_rupees)` collapses all 30 catalog rows into one number, and `ROUND(…, 1)` shows one decimal place, as in Text and Dates with Calculated Columns.
- **Line 3** `AS shop_avg` names the new column, the same way you name a calculated column.
- **Lines 4–6** The outer query reads only the 8 kurta rows. The inner query ignores that `WHERE` and averages the whole catalog.

> <font color='green'>**Result**</font> Every kurta row now carries the shop average, ₹798.7, next to its own price.

<p align="center"><img src="images/03_kurta_price_vs_shop_average.png" alt="Bar chart of 8 kurta prices with a line at the shop average price of 798.7 rupees" width="900"></p>

### <font color='green'>Extending it: price minus the average</font>

> <font color='purple'>**Which kurtas cost more than the shop average, and by how much?**</font>

> <font color="red">**🎯 Instructor Note**</font> The subquery can sit inside arithmetic like any single number. Ask learners to name the two kurtas above average before running.

```sql
SELECT title, price_rupees,
  ROUND(price_rupees -
    (SELECT AVG(price_rupees)
     FROM shop_a_catalog), 1) AS vs_avg
FROM shop_a_catalog
WHERE category_id = 1
ORDER BY product_id;
```

**Output**

```
+-----------------------+--------------+--------+
|         title         | price_rupees | vs_avg |
+-----------------------+--------------+--------+
| Cotton Kurta Red      | 499          | -299.7 |
| Linen Kurta Blue      | 650          | -148.7 |
| Festival Kurta Green  | 799          | 0.3    |
| Printed Kurti Yellow  | 549          | -249.7 |
| Straight Kurta Black  | 599          | -199.7 |
| Linen Kurta Beige     | 699          | -99.7  |
| Festival Kurta Orange | 849          | 50.3   |
| Cotton Kurta White    | 479          | -319.7 |
+-----------------------+--------------+--------+
```

> <font color='green'>**Result**</font> Only Festival Kurta Green (+₹0.3) and Festival Kurta Orange (+₹50.3) are above average; the other six are below.

### <font color='green'>Extending it: share of all units sold</font>

> <font color='purple'>**What share of all 120 orders' units does each of the first five products hold?**</font>

> <font color="red">**🎯 Instructor Note**</font> The grouped query and the subquery use different row sets: the outer query groups products 1 to 5, the inner one sums every order.

```sql
SELECT product_id, SUM(qty) AS units,
  ROUND(100.0 * SUM(qty) /
    (SELECT SUM(qty) FROM shop_a_orders), 1) AS pct_of_all
FROM shop_a_orders
WHERE product_id <= 5
GROUP BY product_id
ORDER BY product_id;
```

**Output**

```
+------------+-------+------------+
| product_id | units | pct_of_all |
+------------+-------+------------+
| 1          | 36    | 20.3       |
| 2          | 12    | 6.8        |
| 3          | 12    | 6.8        |
| 4          | 2     | 1.1        |
| 5          | 1     | 0.6        |
+------------+-------+------------+
```

> <font color='green'>**Result**</font> Product 1, Cotton Kurta Red, holds 20.3% of all units. The same single number from the subquery divides every group's total.

### <font color='green'>Extending it: one count per order, from another table</font>

> <font color='purple'>**How many parcels does each order ship, without adding rows to the report?**</font>

> <font color="red">**🎯 Instructor Note**</font> The inner query reads `o.order_id` from the outer row, so it runs once per order. Orders 7 and 71 ship in 2 and 3 parcels. In MySQL a subquery that returns more than one row stops with Error 1242; SQLite quietly uses the first row.

```sql
SELECT o.order_id,
  o.qty * p.price_rupees AS line_total_rs,
  (SELECT COUNT(*) FROM shop_a_parcels AS pc
   WHERE pc.order_id = o.order_id) AS parcels
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
WHERE o.order_id IN (1, 7, 71)
ORDER BY o.order_id;
```

**Output**

```
+----------+---------------+---------+
| order_id | line_total_rs | parcels |
+----------+---------------+---------+
| 1        | 799           | 1       |
| 7        | 599           | 2       |
| 71       | 449           | 3       |
+----------+---------------+---------+
```

> <font color='green'>**Result**</font> There are 3 rows for 3 orders. The parcel count sits beside each order, and the order is not repeated once per parcel.

### <font color='purple'>Quiz 2</font>

**Question:** Which description fits a scalar subquery written in the SELECT list?

**Options:**
- A) It returns several rows, one per matching order
- B) It returns one column, but any number of rows
- C) It returns a whole table that you can join to
- D) It returns exactly one row and one column

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — a subquery that returns several rows cannot be used as a single value; MySQL stops with an error.
- **B)** Wrong — one column is not enough; the result must also be a single row.
- **C)** Wrong — a table-shaped result belongs in the `FROM` clause, not in the `SELECT` list.
- **D)** Correct — one row and one column is a single value, so it can sit on every output row.

---

## <font color='blue'>Topic 3: Find the Inflated Total</font> `28 min`

> <font color='purple'>**The analyst joined the parcel table to show parcels per order, and revenue jumped. Where did the extra money come from?**</font>

In Joins: Combining Multiple Tables you learned the row-count rule: when a key repeats on one side, each left row is copied once per match. **Fan-out** means a join copies a row because its key repeats on the other side. Any `SUM` over a copied row adds it more than once.

### <font color='green'>Example: the total we trust</font>

> <font color='purple'>**What is Seller A's revenue from orders that match a catalog product?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 117 rows and ₹124498. The 3 orders for retired products have no catalog row and drop out of an INNER JOIN.

```sql
SELECT SUM(o.qty * p.price_rupees) AS revenue_rs,
  COUNT(*) AS rows_in_join
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p
  ON p.product_id = o.product_id;
```

**Output**

```
+------------+--------------+
| revenue_rs | rows_in_join |
+------------+--------------+
| 124498     | 117          |
+------------+--------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `SUM(o.qty * p.price_rupees)` multiplies each order's quantity by its price, then adds the 117 results.
- **Line 2** `COUNT(*)` counts the rows in the join, so we can compare it with the join that follows.
- **Lines 3–5** The same INNER JOIN as Joins: Combining Multiple Tables.

> <font color='green'>**Result**</font> ₹124498 from 117 rows. This is the baseline for the next join.

### <font color='green'>Extending it: add the parcel table</font>

> <font color='purple'>**What happens to the total when we also join the parcels?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to predict the row count first. A common wrong guess is that nothing changes, because "every order has a parcel". It returns 147 rows and ₹152462.

```sql
SELECT SUM(o.qty * p.price_rupees) AS revenue_rs,
  COUNT(*) AS rows_in_join
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
INNER JOIN shop_a_parcels AS pc ON pc.order_id = o.order_id;
```

**Output**

```
+------------+--------------+
| revenue_rs | rows_in_join |
+------------+--------------+
| 152462     | 147          |
+------------+--------------+
```

> <font color='green'>**Result**</font> The same orders now give ₹152462 over 147 rows, ₹27964 more than before. No order was sold again; some were counted again.

### <font color='green'>Extending it: see the copied rows</font>

> <font color='purple'>**Which rows were copied?**</font>

> <font color="red">**🎯 Instructor Note**</font> Order 7 ships in 2 parcels and order 71 in 3. Ask how many times each line total is added.

```sql
SELECT o.order_id, pc.parcel_no,
  o.qty * p.price_rupees AS line_total_rs
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
INNER JOIN shop_a_parcels AS pc ON pc.order_id = o.order_id
WHERE o.order_id IN (1, 7, 71)
ORDER BY o.order_id, pc.parcel_no;
```

**Output**

```
+----------+-----------+---------------+
| order_id | parcel_no | line_total_rs |
+----------+-----------+---------------+
| 1        | 1         | 799           |
| 7        | 1         | 599           |
| 7        | 2         | 599           |
| 71       | 1         | 449           |
| 71       | 2         | 449           |
| 71       | 3         | 449           |
+----------+-----------+---------------+
```

> <font color='green'>**Result**</font> Order 1 appears once, order 7 twice and order 71 three times, each time with the full line total. The 3 orders add up to ₹1847, but the join counts ₹3344.

### <font color='green'>Extending it: the two-number check</font>

> <font color='purple'>**How do you catch fan-out before you trust a total?**</font>

> <font color="red">**🎯 Instructor Note**</font> The check: compare `COUNT(*)` with `COUNT(DISTINCT o.order_id)`. If they differ, a key repeated.

```sql
SELECT COUNT(*) AS rows_in_join,
  COUNT(DISTINCT o.order_id) AS distinct_orders
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
INNER JOIN shop_a_parcels AS pc ON pc.order_id = o.order_id;
```

**Output**

```
+--------------+-----------------+
| rows_in_join | distinct_orders |
+--------------+-----------------+
| 147          | 117             |
+--------------+-----------------+
```

> <font color='green'>**Result**</font> 147 rows but only 117 distinct orders. The 30 extra rows are the extra parcels: 24 orders with 2 parcels add 24, and 3 orders with 3 parcels add 6.

### <font color='green'>Extending it: a wrong fix and a right fix</font>

> <font color='purple'>**Can SUM(DISTINCT …) repair the total?**</font>

> <font color="red">**🎯 Instructor Note**</font> `DISTINCT` removes repeated values, not repeated orders. Two different orders with the same line total collapse into one.

```sql
SELECT SUM(DISTINCT o.qty * p.price_rupees) AS wrong_fix_rs
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
INNER JOIN shop_a_parcels AS pc ON pc.order_id = o.order_id;
```

**Output**

```
+--------------+
| wrong_fix_rs |
+--------------+
| 51189        |
+--------------+
```

> <font color='#b45309'>**Common mistake**</font> ₹51189 is wrong again, in the other direction: many orders share the same line total (₹1497 appears often), and `DISTINCT` throws the repeats away. The right fix is not to join the repeating table at all. Use the scalar subquery from Topic 2: the report keeps one row per order, and the parcel count sits beside it.

<p align="center"><img src="images/04_revenue_by_category_true_vs_inflated.png" alt="Grouped bar chart of revenue by category, true versus after the parcel join; Kurta is 43171 true and 57001 inflated" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Order 71 ships in 3 parcels. After joining `shop_a_parcels` to the order and catalog rows, how many times is its line total added into `SUM`?

**Options:**
- A) 3 times, once per parcel row
- B) Once, because it is one order
- C) Zero times, because it joins to more than one row
- D) Twice, because the first parcel is not counted

**Correct Answer:** A

**Explanation:**
- **A)** Correct — the join copies the order row once for each of its 3 parcel rows, and `SUM` adds every copy.
- **B)** Wrong — that is true before the parcel join, not after it.
- **C)** Wrong — a repeating key makes more rows, never fewer.
- **D)** Wrong — no parcel row is skipped; all 3 are copies.

---

## <font color='blue'>Topic 4: Catch the LEFT JOIN That Turned Inner</font> `24 min`

> <font color='purple'>**The analyst wanted every buyer with their March orders. She used LEFT JOIN, but buyers vanished. What did the date filter do?**</font>

In Aggregation and GROUP BY you traced the order a query runs in: **FROM** and the joins build the rows first, then **WHERE** filters them. A LEFT JOIN fills the right side with NULL when a buyer has no order, and a date test on a NULL date is never true. So the **WHERE** removes exactly the rows that the LEFT JOIN was meant to keep.

### <font color='green'>Example: the same filter in WHERE and in ON</font>

> <font color='purple'>**What do buyers 1, 2, 3, 4 and 9 show when the March filter sits in WHERE, and when it sits in ON?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect buyers 3 and 9 to disappear from the WHERE version and stay, with NULL, in the ON version. Common wrong guess: both versions look the same.

```sql
SELECT b.buyer_id, b.buyer_name, o.order_id, o.order_date
FROM shop_a_buyers AS b
LEFT JOIN shop_a_orders AS o ON o.buyer_id = b.buyer_id
WHERE o.order_date >= '2026-03-01'
  AND b.buyer_id IN (1, 2, 3, 4, 9)
ORDER BY b.buyer_id, o.order_id;
```

**Output**

```
+----------+---------------+----------+------------+
| buyer_id |  buyer_name   | order_id | order_date |
+----------+---------------+----------+------------+
| 1        | Lakshmi Menon | 97       | 2026-03-05 |
| 2        | Lakshmi Khan  | 105      | 2026-03-08 |
| 4        | Suresh Shah   | 100      | 2026-03-07 |
| 4        | Suresh Shah   | 108      | 2026-03-10 |
| 4        | Suresh Shah   | 112      | 2026-03-11 |
+----------+---------------+----------+------------+
```

> <font color='green'>**Result**</font> Buyers 3 and 9 are gone: their `order_date` is NULL, so the test fails and `WHERE` drops them. The query says LEFT JOIN, but behaves like an INNER JOIN.

```sql
SELECT b.buyer_id, b.buyer_name, o.order_id, o.order_date
FROM shop_a_buyers AS b
LEFT JOIN shop_a_orders AS o
  ON o.buyer_id = b.buyer_id
  AND o.order_date >= '2026-03-01'
WHERE b.buyer_id IN (1, 2, 3, 4, 9)
ORDER BY b.buyer_id, o.order_id;
```

**Output**

```
+----------+---------------+----------+------------+
| buyer_id |  buyer_name   | order_id | order_date |
+----------+---------------+----------+------------+
| 1        | Lakshmi Menon | 97       | 2026-03-05 |
| 2        | Lakshmi Khan  | 105      | 2026-03-08 |
| 3        | Sneha Reddy   | NULL     | NULL       |
| 4        | Suresh Shah   | 100      | 2026-03-07 |
| 4        | Suresh Shah   | 108      | 2026-03-10 |
| 4        | Suresh Shah   | 112      | 2026-03-11 |
| 9        | Lakshmi Das   | NULL     | NULL       |
+----------+---------------+----------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5 (second query)** The date test moves into `ON`, so it decides which orders match a buyer. A buyer with no March order is still kept, with NULL on the right.
- **Line 6 (second query)** The `WHERE` filters only the buyer column of the left table, which cannot be NULL here, so no buyer is lost.
- **Rule** A filter on the table that must survive goes in `WHERE`. A filter on the optional table goes in `ON`.

> <font color='green'>**Result**</font> Now buyers 3 and 9 appear with NULL orders. Buyer 4 shows three March orders.

### <font color='green'>Extending it: count the buyers shown</font>

> <font color='purple'>**How many of the 36 buyers does each version list?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask for a number first. The WHERE version lists 24 buyers; the ON version lists all 36.

```sql
SELECT COUNT(DISTINCT b.buyer_id) AS buyers_shown
FROM shop_a_buyers AS b
LEFT JOIN shop_a_orders AS o
  ON o.buyer_id = b.buyer_id
WHERE o.order_date >= '2026-03-01';
```

**Output**

```
+--------------+
| buyers_shown |
+--------------+
| 24           |
+--------------+
```

> <font color='green'>**Result**</font> 24 buyers, not 36. Changing `WHERE o.order_date >= …` to `AND o.order_date >= …` inside `ON` brings the count back to 36.

<p align="center"><img src="images/05_buyers_listed_where_vs_on.png" alt="Bar chart of buyers listed: 36 buyers in the table, 24 with the date filter in WHERE and 36 with it in ON" width="900"></p>

### <font color='green'>Extending it: who had no March order?</font>

> <font color='purple'>**With the filter in ON, how do you list the buyers who placed no March order?**</font>

> <font color="red">**🎯 Instructor Note**</font> This is the LEFT JOIN plus `IS NULL` pattern from Joins: Combining Multiple Tables. Expect 12 buyers.

```sql
SELECT COUNT(*) AS no_march_order
FROM shop_a_buyers AS b
LEFT JOIN shop_a_orders AS o
  ON o.buyer_id = b.buyer_id
  AND o.order_date >= '2026-03-01'
WHERE o.order_id IS NULL;
```

**Output**

```
+----------------+
| no_march_order |
+----------------+
| 12             |
+----------------+
```

> <font color='green'>**Result**</font> 12 buyers placed no March order, and $24 + 12 = 36$. Here `IS NULL` belongs in `WHERE`, because it is testing which rows found no partner.

### <font color='purple'>Quiz 4</font>

**Question:** A LEFT JOIN from buyers to orders returns only 24 of 36 buyers after you add `WHERE o.order_date >= '2026-03-01'`. Why?

**Options:**
- A) LEFT JOIN cannot be combined with a date filter
- B) The dates are stored as text, so the filter fails
- C) Buyers with no matching order have a NULL date, the test is not true for them, and `WHERE` removes them
- D) `WHERE` runs before the join and removes the buyers first

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — LEFT JOIN works with any filter; the filter just has to be in the right clause.
- **B)** Wrong — the same text dates work correctly when the filter sits in `ON`.
- **C)** Correct — the unmatched rows have NULL on the right, `NULL >= '2026-03-01'` is not true, so `WHERE` drops them.
- **D)** Wrong — `WHERE` runs after the join has built its rows, as you saw in Aggregation and GROUP BY.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Back to Friday: the owner saw ₹152462 and 24 buyers, but the true numbers were ₹124498 and 36 buyers. Each topic explains part of the gap.

> <font color='purple'>**1. How do you show a buyer next to the buyer who invited them?**</font>

A self join with two nicknames and `ON r.buyer_id = b.referred_by` (Topic 1). A LEFT JOIN keeps the 20 buyers nobody invited.

> <font color='purple'>**2. What did the pair grid and the shop average add?**</font>

A CROSS JOIN built the 32-row size grid on purpose, while the same join on orders and products would have made 3600 rows (Topic 2). A scalar subquery put one overall number on each row without joining anything.

> <font color='purple'>**3. Why was revenue ₹152462, and what is the fix?**</font>

The parcel join copied 30 order rows, so `SUM` counted them twice or three times (Topic 3). The fix keeps one row per order and reads the parcel count with a scalar subquery.

> <font color='purple'>**4. Why did the buyer list shrink, and what is the fix?**</font>

The March filter in `WHERE` removed buyers whose order columns were NULL (Topic 4). The fix moves it into `ON`. One query shows the pieces together:

```sql
SELECT b.buyer_name, r.buyer_name AS referred_by_name,
  COUNT(o.order_id) AS march_orders,
  (SELECT COUNT(*) FROM shop_a_orders WHERE order_date >= '2026-03-01') AS shop_march
FROM shop_a_buyers AS b
LEFT JOIN shop_a_buyers AS r ON r.buyer_id = b.referred_by
LEFT JOIN shop_a_orders AS o ON o.buyer_id = b.buyer_id
  AND o.order_date >= '2026-03-01'
WHERE b.buyer_id <= 6
GROUP BY b.buyer_id, b.buyer_name, r.buyer_name
ORDER BY b.buyer_id;
```

**Output**

```
+---------------+------------------+--------------+------------+
|  buyer_name   | referred_by_name | march_orders | shop_march |
+---------------+------------------+--------------+------------+
| Lakshmi Menon | NULL             | 1            | 39         |
| Lakshmi Khan  | Lakshmi Menon    | 1            | 39         |
| Sneha Reddy   | Lakshmi Menon    | 0            | 39         |
| Suresh Shah   | NULL             | 3            | 39         |
| Nikhil Patel  | Lakshmi Khan     | 0            | 39         |
| Rohan Shah    | Lakshmi Khan     | 1            | 39         |
+---------------+------------------+--------------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** A self join through `LEFT JOIN` keeps buyers with no referrer, such as Lakshmi Menon and Suresh Shah (Topic 1).
- **Line 3** The scalar subquery shows the shop's 39 March orders on every row (Topic 2).
- **Lines 6–7** The date filter sits in `ON`, so buyers with 0 March orders, such as Sneha Reddy, stay in the list (Topic 4).
- **Line 2** `COUNT(o.order_id)` counts one order row per order; no one-to-many table is joined, so no row is copied (Topic 3).

<p align="center"><img src="images/06_report_before_and_after.png" alt="Bar charts comparing the wrong report with 152462 rupees and 24 buyers against the fixed report with 124498 rupees and 36 buyers" width="900"></p>

### <font color='green'>Outcome</font>

| | Wrong report | Fixed report |
|:--|:-:|:-:|
| Revenue | ₹152462 | ₹124498 |
| Rows in the revenue join | 147 | 117 |
| Buyers listed | 24 | 36 |
| Error shown by the database | none | none |

> <font color='green'>**Therefore,**</font> Relate rows with a self join, pair rows on purpose with a CROSS JOIN, and show one overall number with a scalar subquery. Compare `COUNT(*)` before and after every join to catch fan-out, and put a filter on the optional table in `ON`, not in `WHERE`.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: after joining the parcel table the SUM was higher, ₹152462 against ₹124498.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Self join | Write one table twice with two nicknames and match a column to an id in the same table: `ON r.buyer_id = b.referred_by` |
| CROSS JOIN | Every left row meets every right row; rows out = left × right, so use it for small grids such as 8 × 4 = 32, never by accident |
| Scalar subquery in SELECT | A query in brackets that returns one row and one column puts an overall number on every row |
| Join fan-out | A repeating key copies rows; compare `COUNT(*)` with `COUNT(DISTINCT key)` before trusting a `SUM` |
| LEFT JOIN turned inner by WHERE | A `WHERE` test on the optional table drops the NULL rows; move that test into `ON` |
| **Practical value** | The owner gets totals and buyer lists that match the order desk, and a silent error shows up as a row-count mismatch |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
