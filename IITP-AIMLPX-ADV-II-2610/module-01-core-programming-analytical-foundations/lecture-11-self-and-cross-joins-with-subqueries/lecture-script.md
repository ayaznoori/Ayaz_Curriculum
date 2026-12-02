# <font color='#1d4ed8'>Lecture Script: Self and Cross Joins with Subqueries</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Match buyers to the buyers who referred them | Join a table to itself to relate rows within one table | 28 |
| 2 | Build every kurta and size pair on purpose | Explain what a CROSS JOIN produces and when it is intended | 22 |
| 3 | Attach a category figure to every product row | Write a scalar subquery in the SELECT list to attach an aggregate to every row | 26 |
| 4 | Catch a join that adds rows and one that drops rows | Diagnose an inflated SUM caused by join fan-out<br>Debug a LEFT JOIN silently reduced to an inner join by a WHERE filter | 34 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: keep the CROSS JOIN in Topic 2 quick, because the row count is just a product of two numbers.
> Spend the time in Topic 4 on the row count and revenue before and after the parcels join, and on moving the date test from **WHERE** to **ON**.

---

## <font color='blue'>Scenario</font>

It is Monday morning at a **Nykaa-style fashion app**, and Seller A's analyst has three small jobs before lunch. She must thank the buyers who brought a friend to the shop. She must print size labels for the kurtas. She must send a revenue and March product report to the app's desk.

Her folder holds the three tables from the last session: `seller_a_products` (30 rows), `seller_a_buyers` (36 rows) and `seller_a_orders` (120 rows). It also holds two new ones: `seller_a_parcels` (138 rows, one per box shipped) and `seller_a_sizes` (4 rows: S, M, L, XL).

> <font color="red">**🎯 Instructor Note**</font> The app is only the setting; do not claim any company uses this data. It is invented for teaching. Use **MySQL Workbench** with **MySQL 8.0** or later, or **SQLite** 3.39 or later; load `data/seller_a_self_cross.sql` first. Treat **today** in chat as **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

The analyst wanted each referred buyer shown next to the buyer who referred them. The table holds only the referrer's number, so she looked up ten names by hand. For the size labels she wrote a join with no matching rule, and the sheet printed 3,600 rows when seven kurtas in four sizes need only 28. Then she added the parcels table to the revenue report to show boxes shipped. Revenue jumped from ₹159,148 to ₹197,454 with no error message. Her March product list had also shrunk from 30 products to 20 after she added a date test.

> <font color='purple'>**How do we relate rows inside one table, build every pairing on purpose, and stop a join from adding or dropping rows by accident?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "A join of 30 products and 120 orders has no matching rule. How many rows come back: 150, 3,600 or 36,000?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You joined two and then three tables in Joins: Combining Multiple Tables, counted rows with `COUNT(*)` and `GROUP BY` in Aggregation and GROUP BY, and tested for empty values with `IS NULL` in Text and Dates with Calculated Columns. This session reuses those tools in new shapes and adds one: a query written inside another query's `SELECT` list.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Table aliases, `INNER JOIN`, `LEFT JOIN` on the same table | Treat one table as two copies to compare its rows |
| 2 | `CROSS JOIN`, `COUNT(*)` | Pair every row of one table with every row of another |
| 3 | `(SELECT ...)` in the `SELECT` list | Attach one aggregate value to every row |
| 4 | `COUNT(DISTINCT ...)`, `SUM`, `ON` versus `WHERE` | Compare row counts and totals before and after a join |

Open `data/seller_a_self_cross.sql` in Workbench or SQLite and run it once. It builds all five tables.

---

## <font color='blue'>How: Walking Through Seller A's Monday Jobs</font>

```mermaid
flowchart LR
    A["Topic 1<br>Self join"] --> B["Topic 2<br>Cross join"]
    B --> C["Topic 3<br>Subquery in<br>SELECT"]
    C --> D["Topic 4<br>Fan-out and<br>lost LEFT rows"]
    D --> E["Closing<br>Reports with the<br>right rows"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Match Buyers to the Buyers Who Referred Them</font> `28 min`

> <font color='purple'>**The buyers table holds the referrer's number, but the name lives in the same table. How do we show both names on one row?**</font>

In Joins: Combining Multiple Tables you matched a key in one table to a key in another. Here both keys sit in `seller_a_buyers`. Column `referred_by_buyer_id` holds the `buyer_id` of the person who told this buyer about the shop, and it is empty for buyers who came alone. A **self join** lists the same table twice under two nicknames, `b` for the buyer and `r` for the referrer, and matches them as usual.

### <font color='green'>Example: each referred buyer next to the referrer</font>

> <font color='purple'>**Which buyer was referred by which buyer?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **10** rows, one per buyer who has a referrer, because INNER JOIN drops buyers whose `referred_by_buyer_id` is empty. A common wrong guess is 36.

```sql
SELECT b.buyer_id, b.buyer_name, r.buyer_name AS referred_by
FROM seller_a_buyers AS b
INNER JOIN seller_a_buyers AS r ON b.referred_by_buyer_id = r.buyer_id
ORDER BY b.buyer_id;
```

**Output**

```
+----------+-------------+--------------+
| buyer_id | buyer_name  | referred_by  |
+----------+-------------+--------------+
| 5        | Dev Das     | Meera Patel  |
| 8        | Ananya Iyer | Meera Patel  |
| 9        | Neha Singh  | Meera Patel  |
| 15       | Isha Khan   | Meera Patel  |
| 16       | Rohan Khan  | Ananya Iyer  |
| 17       | Meera Menon | Ananya Iyer  |
| 20       | Tara Shah   | Rohan Khan   |
| 27       | Pooja Singh | Ananya Menon |
| 30       | Kabir Das   | Sneha Rao    |
| 34       | Neha Shah   | Kabir Das    |
+----------+-------------+--------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2-3** `seller_a_buyers` appears twice. `AS b` is the buyer, and `AS r` is the same table playing the referrer.
- **Line 3** `ON b.referred_by_buyer_id = r.buyer_id` matches the buyer's stored number to the referrer's own `buyer_id`.
- **Line 1** `r.buyer_name AS referred_by` pulls the referrer's name into the buyer's row.

> <font color='green'>**Result**</font> Ten buyers have a referrer, and Meera Patel brought in four of them. A table can be joined to itself once each copy has its own nickname.

<p align="center"><img src="images/01_referrals_per_buyer.png" alt="Horizontal bars of buyers referred by each referrer: Meera Patel 4, Ananya Iyer 2, and Rohan Khan, Ananya Menon, Sneha Rao and Kabir Das 1 each" width="900"></p>

### <font color='green'>Extending it: the same table twice without nicknames</font>

> <font color='purple'>**What happens if we join the table to itself and skip the nicknames?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect an error, because the server cannot tell which copy a column belongs to. Workbench reports Error Code 1066, "Not unique table/alias".

```sql
SELECT buyer_name, referred_by_buyer_id
FROM seller_a_buyers
INNER JOIN seller_a_buyers ON referred_by_buyer_id = buyer_id;
```

**Output**

```
Error: ambiguous column name: buyer_name
```

> <font color='green'>**Result**</font> The server stops because both copies share one name. Give each copy its own nickname with `AS`, and write `b.` or `r.` before every column.

### <font color='green'>Extending it: keep buyers who came alone</font>

> <font color='purple'>**What if the list must show all 36 buyers, even those with no referrer?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **36** rows and **10** with a referrer. Last session's rule still holds: `LEFT` keeps every row of the table written first.

```sql
SELECT COUNT(*) AS buyers_listed, COUNT(r.buyer_id) AS with_referrer
FROM seller_a_buyers AS b
LEFT JOIN seller_a_buyers AS r ON b.referred_by_buyer_id = r.buyer_id;
```

**Output**

```
+---------------+---------------+
| buyers_listed | with_referrer |
+---------------+---------------+
| 36            | 10            |
+---------------+---------------+
```

> <font color='green'>**Result**</font> All **36** buyers stay, and **10** have a referrer name. The other 26 show an empty `referred_by`.

### <font color='green'>Extending it: pairs of buyers in the same city</font>

> <font color='purple'>**Which two buyers live in Pune, so one delivery van can serve both?**</font>

Two copies of the table also let us compare rows with each other. The extra test `a.buyer_id < b.buyer_id` keeps one row per pair, so a buyer is never paired with themselves, and the pair "A with B" is not repeated as "B with A".

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Pune has 5 buyers, so expect $5 \times 4 \div 2 = 10$ pairs. Ask learners to guess the count if `<` were `<>`.

```sql
SELECT a.buyer_name AS buyer_one, b.buyer_name AS buyer_two
FROM seller_a_buyers AS a
INNER JOIN seller_a_buyers AS b ON a.city = b.city AND a.buyer_id < b.buyer_id
WHERE a.city = 'Pune'
ORDER BY a.buyer_id, b.buyer_id;
```

**Output**

```
+-------------+--------------+
| buyer_one   | buyer_two    |
+-------------+--------------+
| Tara Nair   | Neha Singh   |
| Tara Nair   | Meera Menon  |
| Tara Nair   | Tara Das     |
| Tara Nair   | Aditya Menon |
| Neha Singh  | Meera Menon  |
| Neha Singh  | Tara Das     |
| Neha Singh  | Aditya Menon |
| Meera Menon | Tara Das     |
| Meera Menon | Aditya Menon |
| Tara Das    | Aditya Menon |
+-------------+--------------+
```

> <font color='green'>**Result**</font> Ten Pune pairs, each listed once. Using `<` keeps the count at 64 pairs across all eight cities, while `<>` would return 128 because every pair would appear twice.

> <font color='#b45309'>**Common mistake**</font> Writing only `a.city = b.city` pairs each buyer with themselves too. Add `a.buyer_id < b.buyer_id` to remove those rows and the mirror copies.

### <font color='purple'>Quiz 1</font>

**Question:** Seller A has 5 buyers in Pune. Which `ON` condition lists each pair of Pune buyers exactly once?

**Options:**
- A) `a.city = b.city`
- B) `a.city = b.city AND a.buyer_id < b.buyer_id`
- C) `a.city = b.city AND a.buyer_id <> b.buyer_id`
- D) `a.buyer_id = b.buyer_id`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: it also pairs each buyer with themselves and repeats every pair, giving 25 rows.
- **B)** Correct: `<` removes self-pairs and keeps only one order of each pair, giving 10 rows.
- **C)** Wrong: `<>` removes self-pairs but keeps both orders of each pair, giving 20 rows.
- **D)** Wrong: matching on the same id pairs each buyer only with themselves, giving 5 rows.

---

## <font color='blue'>Topic 2: Build Every Kurta and Size Pair on Purpose</font> `22 min`

> <font color='purple'>**Each kurta comes in four sizes, and no column links a kurta to a size. How do we list every combination?**</font>

An **INNER JOIN** needs a matching rule, but `seller_a_sizes` shares no column with the products. A **CROSS JOIN** pairs every row of one table with every row of the other. It has no `ON` clause.

$$\boxed{\text{CROSS JOIN rows} = \text{rows in table A} \times \text{rows in table B}}$$

### <font color='green'>Example: kurta and size labels</font>

> <font color='purple'>**What do the label rows look like for the first two kurtas?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect $2 \times 4 = 8$ rows: S, M, L and XL for each kurta. A common wrong guess is 2 rows.

```sql
SELECT p.title, s.size_label
FROM seller_a_products AS p
CROSS JOIN seller_a_sizes AS s
WHERE p.product_id BETWEEN 1 AND 2
ORDER BY p.product_id, s.size_id;
```

**Output**

```
+------------------+------------+
| title            | size_label |
+------------------+------------+
| Cotton Kurta Red | S          |
| Cotton Kurta Red | M          |
| Cotton Kurta Red | L          |
| Cotton Kurta Red | XL         |
| Linen Kurta Blue | S          |
| Linen Kurta Blue | M          |
| Linen Kurta Blue | L          |
| Linen Kurta Blue | XL         |
+------------------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `CROSS JOIN` pairs each product row with each size row.
- **Line 4** `WHERE` keeps products 1 and 2 only, as in Relational Databases and SELECT Queries.
- **Line 5** `ORDER BY` fixes the order: product first, then size.

> <font color='green'>**Result**</font> Each kurta appears four times, once per size. Nothing links the two tables, and that is the point.

### <font color='green'>Extending it: count the whole label sheet</font>

> <font color='purple'>**How many label rows does Seller A need for all kurtas?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect $7 \times 4 = 28$. Seller A has 7 kurtas and 4 sizes.

```sql
SELECT COUNT(*) AS label_rows
FROM seller_a_products AS p
CROSS JOIN seller_a_sizes AS s
WHERE p.category = 'kurta';
```

**Output**

```
+------------+
| label_rows |
+------------+
| 28         |
+------------+
```

> <font color='green'>**Result**</font> The sheet needs **28** rows, which is $7 \times 4$.

<p align="center"><img src="images/02_kurta_size_label_grid.png" alt="Grid of 7 kurtas by 4 sizes S, M, L and XL, 28 green cells in all" width="900"></p>

### <font color='green'>Extending it: filter before counting</font>

> <font color='purple'>**How many labels do the kurtas under ₹800 need?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect $4 \times 4 = 16$: the kurtas priced 499, 650, 799 and 749 are under ₹800.

```sql
SELECT COUNT(*) AS label_rows
FROM seller_a_products AS p
CROSS JOIN seller_a_sizes AS s
WHERE p.category = 'kurta' AND p.price_rupees < 800;
```

**Output**

```
+------------+
| label_rows |
+------------+
| 16         |
+------------+
```

> <font color='green'>**Result**</font> Four kurtas by four sizes gives **16** rows. A `WHERE` on one table shrinks that table before the pairing.

### <font color='green'>Extending it: a join with no matching rule by accident</font>

> <font color='purple'>**What if we write a plain JOIN between products and orders and forget the ON clause?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. Expect $30 \times 120 = 3600$ rows with no error; both MySQL and SQLite treat a join with no `ON` as a CROSS JOIN.

```sql
SELECT COUNT(*) AS rows_returned
FROM seller_a_products AS p
JOIN seller_a_orders AS o;
```

**Output**

```
+---------------+
| rows_returned |
+---------------+
| 3600          |
+---------------+
```

> <font color='green'>**Result**</font> The server returns **3,600** rows and no warning. A CROSS JOIN is right for the label sheet and a bug in a sales report, so write the word `CROSS` when you mean it.

> <font color='#b45309'>**Common mistake**</font> Forgetting `ON` after `JOIN` pairs every row with every row. Check the row count against $\text{rows in A} \times \text{rows in B}$ before you trust the report.

### <font color='purple'>Quiz 2</font>

**Question:** Seller A lists 4 kurtas under ₹800 and has 4 sizes. How many rows does a CROSS JOIN of those kurtas and the sizes return?

**Options:**
- A) 8
- B) 12
- C) 20
- D) 16

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: 8 adds the two row counts, and a CROSS JOIN multiplies them.
- **B)** Wrong: 12 would come from 4 kurtas and 3 sizes, but there are 4 sizes.
- **C)** Wrong: 20 adds one extra row per kurta to the 16 pairs, and no such rows exist.
- **D)** Correct: $4 \times 4 = 16$ pairs, one per kurta and size.

---

## <font color='blue'>Topic 3: Attach a Category Figure to Every Product Row</font> `26 min`

> <font color='purple'>**Each product row needs the highest price in its own category beside it. How do we add one aggregate to every row without GROUP BY collapsing them?**</font>

In Aggregation and GROUP BY, `MAX` and `AVG` squashed many rows into one. A **scalar subquery** is a complete `SELECT` inside brackets that returns exactly one value. Placed in the `SELECT` list, it runs for each row and adds that one value as a new column. The rows are not squashed.

### <font color='green'>Example: every product beside the overall average price</font>

> <font color='purple'>**How does each of the first four products compare with the average price of all 30 products?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect four rows with the same `avg_price` in each, because the inner query does not depend on the outer row. A common wrong guess is that GROUP BY is needed.

```sql
SELECT title, price_rupees,
  (SELECT ROUND(AVG(price_rupees), 1) FROM seller_a_products) AS avg_price
FROM seller_a_products
WHERE product_id BETWEEN 1 AND 4
ORDER BY product_id;
```

**Output**

```
+-----------------------+--------------+-----------+
| title                 | price_rupees | avg_price |
+-----------------------+--------------+-----------+
| Cotton Kurta Red      | 499          | 761.7     |
| Linen Kurta Blue      | 650          | 761.7     |
| Festival Kurta Green  | 799          | 761.7     |
| Festival Kurta Yellow | 749          | 761.7     |
+-----------------------+--------------+-----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** the bracketed `SELECT` is a scalar subquery. It computes `AVG(price_rupees)` over all 30 products, and `AS avg_price` names the new column.
- **Lines 4-5** `WHERE` and `ORDER BY` act on the outer query only.

> <font color='green'>**Result**</font> Each row keeps its own price and gains the same average, ₹761.7. Four rows went in and four rows came out.

### <font color='green'>Extending it: the highest price in each product's own category</font>

> <font color='purple'>**What if each row must show the top price of its own category, not of the whole catalog?**</font>

The inner query now mentions `p.category` from the outer row. For every outer row it runs again, keeping only the products of that row's category.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **1799** for all three kurtas, **1299** for the jeans and the bag, and **1199** for the shoes. Ask which rows are themselves the category maximum.

```sql
SELECT p.title, p.category, p.price_rupees,
  (SELECT MAX(p2.price_rupees) FROM seller_a_products AS p2
   WHERE p2.category = p.category) AS category_max
FROM seller_a_products AS p
WHERE p.product_id IN (1, 5, 6, 16, 19, 24)
ORDER BY p.product_id;
```

**Output**

```
+------------------------+----------+--------------+--------------+
| title                  | category | price_rupees | category_max |
+------------------------+----------+--------------+--------------+
| Cotton Kurta Red       | kurta    | 499          | 1799         |
| Chikankari Kurta White | kurta    | 1199         | 1799         |
| Maroon Silk Kurta      | kurta    | 1499         | 1799         |
| Slim Fit Jeans Black   | jeans    | 1299         | 1299         |
| Canvas Backpack        | bag      | 1299         | 1299         |
| Running Shoes White    | shoes    | 1199         | 1199         |
+------------------------+----------+--------------+--------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `p2` is a second nickname for the products table inside the subquery.
- **Line 3** `p2.category = p.category` ties the inner query to the outer row, so each row sees its own category.

> <font color='green'>**Result**</font> The kurtas show 1799, the jeans and the backpack each show 1299, and the running shoes show 1199. Slim Fit Jeans Black, Canvas Backpack and Running Shoes White are their category's top price.

<p align="center"><img src="images/03_price_vs_category_max.png" alt="Bars of price for six products with a red marker at the highest price of each product's category: 1799 for three kurtas, 1299 for jeans and bag, 1199 for shoes" width="900"></p>

### <font color='green'>Extending it: count the parcels for each order</font>

> <font color='purple'>**How many parcels does each of orders 1001 to 1008 have, with one row per order?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect eight rows, one per order. Order 1001 shows **0** because it has no parcel yet, and a few orders show 2 or 3.

```sql
SELECT o.order_id,
  (SELECT COUNT(*) FROM seller_a_parcels AS pc WHERE pc.order_id = o.order_id) AS parcels
FROM seller_a_orders AS o
WHERE o.order_id BETWEEN 1001 AND 1008
ORDER BY o.order_id;
```

**Output**

```
+----------+---------+
| order_id | parcels |
+----------+---------+
| 1001     | 0       |
| 1002     | 1       |
| 1003     | 1       |
| 1004     | 1       |
| 1005     | 3       |
| 1006     | 1       |
| 1007     | 1       |
| 1008     | 2       |
+----------+---------+
```

> <font color='green'>**Result**</font> Eight orders went in and eight rows came out. Order 1005 has 3 parcels and order 1001 has none.

> <font color='#b45309'>**Common mistake**</font> A scalar subquery must return one value. If the inner query can return several rows, MySQL stops with Error 1242, "Subquery returns more than 1 row". Use an aggregate like `COUNT` or `MAX` inside.

### <font color='purple'>Quiz 3</font>

**Question:** Which `SELECT` list item adds, to every product row, the highest price in that row's own category?

**Options:**
- A) `(SELECT MAX(p2.price_rupees) FROM seller_a_products AS p2 WHERE p2.category = p.category)`
- B) `(SELECT MAX(price_rupees) FROM seller_a_products)`
- C) `MAX(price_rupees)` with no `GROUP BY`
- D) `(SELECT p2.price_rupees FROM seller_a_products AS p2 WHERE p2.category = p.category)`

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the inner `WHERE` ties each row to its own category, and `MAX` returns one value.
- **B)** Wrong: it returns 1799 for every row, the highest price in the whole catalog.
- **C)** Wrong: a bare `MAX` collapses the rows or triggers the GROUP BY error you fixed in Aggregation and GROUP BY.
- **D)** Wrong: it returns every price in the category, and a scalar subquery must return one value.

---

## <font color='blue'>Topic 4: Catch a Join That Adds Rows and One That Drops Rows</font> `34 min`

> <font color='purple'>**Revenue jumped by ₹38,306 after one extra join, and 10 products vanished after one date test. How do we find out what each join did to the rows?**</font>

You counted rows before and after each join in Joins: Combining Multiple Tables. Do it again here with two questions: do the rows now repeat, and did any rows disappear?

### <font color='green'>Example: revenue before and after joining parcels</font>

> <font color='purple'>**What is Seller A's revenue from orders with a listed product, and what does it become after joining parcels?**</font>

First the plain total, with one row per order. Then the same total with `seller_a_parcels` added through a `LEFT JOIN`, so no order is dropped.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **116** rows and ₹159,148 first. After the parcels join expect more rows and a larger total. Ask learners why an order with 3 parcels is counted 3 times.

```sql
SELECT COUNT(*) AS rows_returned, COUNT(DISTINCT o.order_id) AS real_orders,
  SUM(o.quantity * p.price_rupees) AS revenue_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id;
```

**Output**

```
+---------------+-------------+------------+
| rows_returned | real_orders | revenue_rs |
+---------------+-------------+------------+
| 116           | 116         | 159148     |
+---------------+-------------+------------+
```

```sql
SELECT COUNT(*) AS rows_returned, COUNT(DISTINCT o.order_id) AS real_orders,
  SUM(o.quantity * p.price_rupees) AS revenue_rs
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
LEFT JOIN seller_a_parcels AS pc ON o.order_id = pc.order_id;
```

**Output**

```
+---------------+-------------+------------+
| rows_returned | real_orders | revenue_rs |
+---------------+-------------+------------+
| 138           | 116         | 197454     |
+---------------+-------------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1 (both)** `COUNT(*)` counts joined rows, and `COUNT(DISTINCT o.order_id)` counts real orders.
- **Line 2 (both)** `SUM` adds the rupee value of every joined row.
- **Line 5 (second)** the `LEFT JOIN` gives each order one result row per parcel, so its rupee value repeats on every one and the total grows.

> <font color='green'>**Result**</font> Real orders stay at **116**, but rows grow from 116 to **138**. Revenue becomes ₹197,454, which is ₹38,306 too high. This is **join fan-out**: one row on the left matches many rows on the right.

<p align="center"><img src="images/04_fan_out_rows_and_revenue.png" alt="Two bar panels: rows returned 116 before and 138 after the parcels join, and revenue 159,148 rupees before and 197,454 rupees after" width="900"></p>

### <font color='green'>Extending it: find the orders that repeat</font>

> <font color='purple'>**Which orders ship in three parcels and so appear three times?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect two rows, orders 1005 and 1049, each with 3 joined rows. Order 1119 has 3 parcels too, but its product is delisted, so the products join already dropped it.

```sql
SELECT o.order_id, COUNT(*) AS joined_rows
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
LEFT JOIN seller_a_parcels AS pc ON o.order_id = pc.order_id
GROUP BY o.order_id
HAVING COUNT(*) = 3
ORDER BY o.order_id;
```

**Output**

```
+----------+-------------+
| order_id | joined_rows |
+----------+-------------+
| 1005     | 3           |
| 1049     | 3           |
+----------+-------------+
```

> <font color='green'>**Result**</font> Orders 1005 and 1049 appear 3 times each. `COUNT(*)` per order above 1 is the sign of fan-out.

### <font color='green'>Extending it: keep one row per order with a subquery</font>

> <font color='purple'>**Can we still show each order's parcel count without repeating the order?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect four rows for orders 1001, 1002, 1005 and 1049. Parcel counts are 0, 1, 3 and 3.

```sql
SELECT o.order_id, o.quantity * p.price_rupees AS order_value_rs,
  (SELECT COUNT(*) FROM seller_a_parcels AS pc WHERE pc.order_id = o.order_id) AS parcels
FROM seller_a_orders AS o
INNER JOIN seller_a_products AS p ON o.product_id = p.product_id
WHERE o.order_id IN (1001, 1002, 1005, 1049)
ORDER BY o.order_id;
```

**Output**

```
+----------+----------------+---------+
| order_id | order_value_rs | parcels |
+----------+----------------+---------+
| 1001     | 1199           | 0       |
| 1002     | 598            | 1       |
| 1005     | 3598           | 3       |
| 1049     | 1799           | 3       |
+----------+----------------+---------+
```

> <font color='green'>**Result**</font> Each order appears once, with its value and parcel count side by side. Use the scalar subquery from Topic 3 when you need a detail count and the money must not repeat.

### <font color='green'>Extending it: a March product list that lost products</font>

> <font color='purple'>**Why does the March report show 20 products when Seller A lists 30?**</font>

A `LEFT JOIN` keeps every product, even those with no order. Adding `WHERE o.order_date >= '2026-03-01'` tests a column from the right-hand table. A product with no March order has an empty `order_date`, and an empty value never passes a test, as you saw with `= NULL` in Joins: Combining Multiple Tables. The row is dropped.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **20** products and **39** March orders. A common wrong guess is 30, because the join says LEFT.

```sql
SELECT COUNT(DISTINCT p.product_id) AS products_listed, COUNT(o.order_id) AS march_orders
FROM seller_a_products AS p
LEFT JOIN seller_a_orders AS o ON p.product_id = o.product_id
WHERE o.order_date >= '2026-03-01';
```

**Output**

```
+-----------------+--------------+
| products_listed | march_orders |
+-----------------+--------------+
| 20              | 39           |
+-----------------+--------------+
```

> <font color='green'>**Result**</font> Only **20** products remain, although the join says LEFT. The `WHERE` on a right-hand column acted like an INNER JOIN.

### <font color='green'>Extending it: move the date test into ON</font>

> <font color='purple'>**What if the date test is part of the match rule, so unmatched products stay?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **30** products and still **39** March orders. Only the place of the date test changed.

```sql
SELECT COUNT(DISTINCT p.product_id) AS products_listed, COUNT(o.order_id) AS march_orders
FROM seller_a_products AS p
LEFT JOIN seller_a_orders AS o ON p.product_id = o.product_id
  AND o.order_date >= '2026-03-01';
```

**Output**

```
+-----------------+--------------+
| products_listed | march_orders |
+-----------------+--------------+
| 30              | 39           |
+-----------------+--------------+
```

```sql
SELECT p.product_id, p.title
FROM seller_a_products AS p
LEFT JOIN seller_a_orders AS o ON p.product_id = o.product_id
  AND o.order_date >= '2026-03-01'
WHERE o.order_id IS NULL
ORDER BY p.product_id;
```

**Output**

```
+------------+-----------------------+
| product_id | title                 |
+------------+-----------------------+
| 4          | Festival Kurta Yellow |
| 6          | Maroon Silk Kurta     |
| 12         | Cotton Top Black      |
| 14         | Linen Top Green       |
| 17         | Slim Fit Jeans Grey   |
| 18         | Wide Leg Jeans        |
| 21         | Sling Bag Black       |
| 25         | Leather Sandals Brown |
| 27         | Gold Juttis           |
| 30         | Lavender Crop Top     |
+------------+-----------------------+
```

> <font color='green'>**Result**</font> All **30** products stay and the March order count is unchanged at **39**. Ten products had no March order, and they are listed above with `IS NULL`.

<p align="center"><img src="images/05_march_products_where_vs_on.png" alt="Bars of products in the March report: 20 when the date test is in WHERE and 30 when it is in ON, with a dashed line at 30 listed products" width="900"></p>

> <font color='#b45309'>**Common mistake**</font> Putting a test on the right-hand table in `WHERE` after a `LEFT JOIN` removes the unmatched rows. Put it in `ON` to keep them.

### <font color='purple'>Quiz 4</font>

**Question:** After joining orders to parcels, a revenue total is higher than the orders table alone gives. Which check confirms join fan-out?

**Options:**
- A) `COUNT(*)` is smaller than the number of orders
- B) `COUNT(o.order_id)` is 0
- C) `COUNT(*)` is larger than `COUNT(DISTINCT o.order_id)`
- D) The query used `LEFT JOIN` instead of `INNER JOIN`

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: fewer rows than orders means rows were dropped, which lowers a total instead of raising it.
- **B)** Wrong: a count of 0 would mean no order matched at all, and then no revenue would be added.
- **C)** Correct: more rows than distinct orders means some orders repeat, and `SUM` adds them each time.
- **D)** Wrong: `LEFT` only decides whether unmatched rows stay. It does not repeat matched rows.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The analyst's three jobs failed for four reasons: the same table was not joined to itself, a CROSS JOIN was written by accident, a second table repeated rows, and a date test hid products.

> <font color='purple'>**1. How do the names and the labels come out right without typing or printing thousands of rows?**</font>

A self join (Topic 1) puts each buyer next to the referrer's name in one query, and `LEFT` keeps the 26 buyers who came alone. A CROSS JOIN (Topic 2) is written on purpose for the 28 kurta and size labels. The same join with no matching rule between products and orders returns 3,600 rows.

> <font color='purple'>**2. What does one clean report line per buyer look like for Ahmedabad?**</font>

```sql
SELECT b.buyer_name, r.buyer_name AS referred_by,
  (SELECT COUNT(*) FROM seller_a_orders AS o WHERE o.buyer_id = b.buyer_id) AS orders
FROM seller_a_buyers AS b
LEFT JOIN seller_a_buyers AS r ON b.referred_by_buyer_id = r.buyer_id
WHERE b.city = 'Ahmedabad'
ORDER BY b.buyer_id;
```

**Output**

```
+-------------+-------------+--------+
| buyer_name  | referred_by | orders |
+-------------+-------------+--------+
| Ananya Iyer | Meera Patel | 2      |
| Rohan Khan  | Ananya Iyer | 3      |
| Nisha Das   | NULL        | 1      |
| Meera Khan  | NULL        | 2      |
+-------------+-------------+--------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** the second column is the referrer's name from the self join (Topic 1).
- **Line 2** the bracketed `SELECT` counts each buyer's orders without repeating the buyer (Topic 3).
- **Line 4** `LEFT JOIN` keeps the buyers with no referrer, shown as `NULL` (Topic 1).
- **Lines 1-6** four buyers went in and four rows came out, so nothing was added or dropped (Topic 4).

<p align="center"><img src="images/06_wrong_vs_right_reports.png" alt="Three panels comparing wrong and right reports: 3,600 rows without an ON clause against 28 for the CROSS JOIN, revenue 197,454 against 159,148 rupees, and 20 against 30 products in the March report" width="900"></p>

### <font color='green'>Outcome</font>

| | Careless version | Careful version |
|:--|:-:|:-:|
| Rows for the kurta label sheet | 3,600 (no matching rule) | 28 (CROSS JOIN, 7 × 4) |
| Revenue from listed products | ₹197,454 (parcels joined) | ₹159,148 (one row per order) |
| Products in the March report | 20 (date test in WHERE) | 30 (date test in ON) |
| Referrer names | 10 looked up by hand | 36 buyers in one self join with LEFT |

> <font color='green'>**Therefore,**</font> Join a table to itself with two nicknames when the answer sits in the same table, and write a CROSS JOIN only when you want every pairing. Compare rows before and after each join, because a join can repeat rows or drop them without any error. Use a scalar subquery to add a figure to each row, and put right-hand tests in `ON` after a `LEFT JOIN`.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **3,600** rows ($30 \times 120$). Give learners 30 seconds to respond in chat.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Join a table to itself to relate rows within one table | Give each copy its own nickname and match one column to another; `LEFT` keeps rows with no partner |
| Explain what a CROSS JOIN produces and when it is intended | It pairs every row with every row, so rows = A × B; use it for a planned grid like kurta by size |
| Write a scalar subquery in the SELECT list to attach an aggregate to every row | A bracketed `SELECT` that returns one value adds a column and keeps every row |
| Diagnose an inflated SUM caused by join fan-out | `COUNT(*)` above `COUNT(DISTINCT id)` shows repeats, and `SUM` then adds them again |
| Debug a LEFT JOIN silently reduced to an inner join by a WHERE filter | A `WHERE` test on the right-hand table drops unmatched rows; move it into `ON` |
| **Practical value** | Reports for a shop, a canteen or a delivery desk keep the right rows when you check row counts before trusting a total |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
