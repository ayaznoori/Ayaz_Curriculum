# <font color='#1d4ed8'>Lecture Script: Subqueries Contd and CASE WHEN</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Filter with a subquery and query a derived table | Filter rows using a subquery in the WHERE clause<br>Query a derived table defined in the FROM clause | 30 |
| 2 | Label orders with CASE | Write conditional logic into a query using a CASE expression | 24 |
| 3 | Handle blanks: NULL, COALESCE and NULLIF | Predict the result of a comparison involving NULL<br>Apply COALESCE and NULLIF to control how nulls appear in query output | 32 |
| 4 | Answer one business question in one query | Write a single query combining a join, a filter and an aggregate to answer a business question | 24 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: keep CASE brisk in Topic 2; spend the most time on NULL in Topic 3, where learners must predict before every run.
> Topic 4 only joins what learners already know; let them name the clause order out loud.

---

## <font color='blue'>Scenario</font>

| Seller A's three questions | Where the trouble hides |
|:--|:--|
| Which buyers have never ordered? | 4 guest orders have a blank buyer id |
| What is the average discount per order? | 18 discounts are blank and 30 are zero |
| How do March sales split by order size? | Sizes were labelled by hand in a sheet |

A **Nykaa-style** fashion app lets Seller A's **SHOP-A** storefront answer these three questions from one orders table, one catalog and one buyer list. The manager reads the answers on Monday and sets the coupon budget.

> <font color="red">**🎯 Instructor Note**</font> Nykaa is only the setting; do not claim it uses this data. The 120 orders, 30 products and 36 buyers in `data/shop_a_orders_nulls.sql` are invented for teaching.
> Use SQLite 3.39 or later, or MySQL Workbench with MySQL 8.0 or later. Load the file first. Treat **today** in chat as 15 March 2026.

---

## <font color='blue'>Problem Statement</font>

The manager asked, "Which buyers have never ordered?" Seller A's query came back with no rows, so she said every buyer had ordered. Five buyers had not. Her next report gave an average discount of ₹64.95 per order, but 18 orders had a blank discount and 30 had a real discount of zero, so nobody could say what the number meant. The coupon budget was set from both reports.

> <font color='purple'>**How do we filter with a subquery, label rows with CASE and treat blanks correctly, so that one query answers the manager's question?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "A query lists buyers whose id is NOT IN the buyer ids of all orders. The orders hold 4 blank buyer ids. Does it return the 5 buyers, no rows, or an error?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Last session you put a scalar subquery in the SELECT list and saw a join repeat rows. Today a subquery moves into `WHERE` and `FROM`, and you add `CASE` and the rules for blanks. You run every query in **SQLite** or **MySQL Workbench**.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `WHERE … (SELECT …)`, `IN (SELECT …)`, `FROM (SELECT …) AS t` | Use a query's answer as a filter or as a table |
| 2 | `CASE WHEN … THEN … ELSE … END` | Choose a label or a value row by row |
| 3 | `IS NULL`, `COALESCE`, `NULLIF` | Predict blank comparisons and control how blanks show |
| 4 | `JOIN`, `WHERE`, `GROUP BY`, `HAVING` in one query | Combine the pieces to answer a business question |

Load the tables once: open `data/shop_a_orders_nulls.sql` in your tool and run it.

| Table | Rows | Columns |
|:--|:-:|:--|
| `shop_a_orders` | 120 | `order_id`, `shop_code`, `product_id`, `buyer_id`, `qty`, `amount_rupees`, `discount_rupees`, `coupon_code`, `order_date` |
| `shop_a_catalog` | 30 | `product_id`, `title`, `category`, `price_rupees` |
| `shop_a_buyers` | 36 | `buyer_id`, `buyer_name`, `city_code` |

> <font color="red">**🎯 Instructor Note**</font> In `discount_rupees`, 18 blanks (NULL) mean "not recorded" and 30 zeros mean "no discount". In `coupon_code`, 14 are NULL and 22 are empty text.
> MySQL needs a nickname on every table in `FROM (SELECT …)`; this lecture always writes one.

---

## <font color='blue'>How: Walking Through Seller A's Three Questions</font>

```mermaid
flowchart LR
    A["Topic 1<br>Subquery in<br>WHERE and FROM"] --> B["Topic 2<br>CASE WHEN"]
    B --> C["Topic 3<br>NULL, COALESCE,<br>NULLIF"]
    C --> D["Topic 4<br>One query for<br>one question"]
    D --> E["Closing<br>Answers the<br>manager can trust"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Filter With a Subquery and Query a Derived Table</font> `30 min`

> <font color='purple'>**The manager wants the orders that are bigger than the shop's average order. How do you filter by a number you have not typed yet?**</font>

Last session, in Self Joins, Cross Joins and Subqueries, a `SELECT` inside round brackets gave every row one value. Today the same brackets can sit in `WHERE`. The inner query runs first, and the outer query uses its answer as the filter. You met `AVG` in Aggregation and GROUP BY.

### <font color='green'>Example: orders bigger than the average</font>

> <font color='purple'>**What is the shop average, and which five orders are the biggest above it?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect the average first, then 5 rows, each larger than that average. Common wrong guess: `WHERE amount_rupees > AVG(amount_rupees)` works.

```sql
SELECT ROUND(AVG(amount_rupees), 1) AS avg_order_rs
FROM shop_a_orders;

SELECT order_id, amount_rupees
FROM shop_a_orders
WHERE amount_rupees > (SELECT AVG(amount_rupees) FROM shop_a_orders)
ORDER BY amount_rupees DESC, order_id
LIMIT 5;
```

**Output**

```
+--------------+
| avg_order_rs |
+--------------+
| 1123.2       |
+--------------+

+----------+---------------+
| order_id | amount_rupees |
+----------+---------------+
| 35       | 3897          |
| 51       | 3897          |
| 6        | 3798          |
| 54       | 3798          |
| 52       | 2697          |
+----------+---------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** The average of all 120 orders, shown once so we can check the filter.
- **Line 6** The brackets hold the inner query. It runs first, returns one number, and `WHERE` compares every order to it.
- **Lines 7–8** `ORDER BY` puts the biggest first, the id breaks ties, and `LIMIT 5` keeps five rows.

> <font color='green'>**Result**</font> The average order is about ₹1,123.2, and the five biggest orders sit far above it, led by orders 35 and 51 at ₹3,897 each. The filter used a number the database found itself.

### <font color='green'>Extending it: filter with a list from another table</font>

> <font color='purple'>**How many orders are for kurtas, when the category is stored in the catalog and not in the orders?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask which table holds `category`. The inner query returns a list of product ids, so use `IN`. Expect 45 orders.

```sql
SELECT COUNT(*) AS kurta_orders, SUM(amount_rupees) AS kurta_total_rs
FROM shop_a_orders
WHERE product_id IN (SELECT product_id
                     FROM shop_a_catalog
                     WHERE category = 'kurta');
```

**Output**

```
+--------------+----------------+
| kurta_orders | kurta_total_rs |
+--------------+----------------+
| 45           | 39090          |
+--------------+----------------+
```

> <font color='green'>**Result**</font> 45 kurta orders add up to ₹39,090. The inner query returned the 8 kurta product ids, and `IN` kept the orders whose `product_id` is in that list. No join was needed.

### <font color='green'>Extending it: an average of totals needs a derived table</font>

> <font color='purple'>**What is the average of the category totals? Can you write AVG(SUM(…)) in one step?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect an error for the first query. SQLite says "misuse of aggregate function"; MySQL Workbench shows Error Code 1111, "Invalid use of group function".

```sql
SELECT AVG(SUM(amount_rupees))
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
GROUP BY p.category;
```

**Output**

```
Error: misuse of aggregate function SUM()
```

A **derived table** is a `SELECT` in the `FROM` clause, wrapped in brackets and given a nickname. The database builds it first, and the outer query reads it like any table. Group first, then average:

```sql
SELECT ROUND(AVG(total_rs), 2) AS avg_category_total_rs, COUNT(*) AS categories
FROM (SELECT p.category, SUM(o.amount_rupees) AS total_rs
      FROM shop_a_orders AS o
      INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
      GROUP BY p.category) AS t;
```

**Output**

```
+-----------------------+------------+
| avg_category_total_rs | categories |
+-----------------------+------------+
| 19255.29              | 7          |
+-----------------------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–5** The inner query makes a small table `t`: one row per category with its total.
- **Line 5** `AS t` gives the derived table a nickname; MySQL requires it.
- **Line 1** The outer query averages the 7 category totals, which a single query could not do.

> <font color='green'>**Result**</font> The 7 category totals average ₹19,255.29. The first query failed because an aggregate cannot sit inside another aggregate; the derived table made the first aggregate a table, and the second aggregate read it.

<p align="center"><img src="images/01_category_totals_vs_average.png" alt="Bar chart of the 7 category totals with a dashed line at the average of 19255.29 rupees; kurta, saree and bag are above it" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Seller A wants the orders whose amount is above the shop average. Which `WHERE` line is right?

**Options:**
- A) `WHERE amount_rupees > AVG(amount_rupees)`
- B) `WHERE amount_rupees > (SELECT AVG(amount_rupees) FROM shop_a_orders)`
- C) `WHERE amount_rupees > SELECT AVG(amount_rupees) FROM shop_a_orders`
- D) `WHERE amount_rupees IN (SELECT AVG(amount_rupees) FROM shop_a_orders)`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — an aggregate cannot sit directly in `WHERE`, because `WHERE` runs before any group or average exists.
- **B)** Correct — the brackets run the inner query first and give `WHERE` one number to compare with.
- **C)** Wrong — a subquery must be wrapped in round brackets, so this is a syntax error.
- **D)** Wrong — `IN` keeps only orders exactly equal to the average, which is almost none.

---

## <font color='blue'>Topic 2: Label Orders With CASE</font> `24 min`

> <font color='purple'>**Seller A labels each order Small, Medium or Large by hand in a sheet. Can the query write the label itself?**</font>

A **CASE** expression picks a value row by row: it tests each `WHEN` in order, and the first true one decides. `ELSE` covers every row where no `WHEN` is true; without `ELSE` such rows get NULL. Seller A's rule: Large is ₹1,500 or more, Medium is ₹500 or more, and anything below is Small.

### <font color='green'>Example: a size label for each order</font>

> <font color='purple'>**What label does each of the first six orders get?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 6 rows with a new column `size_band`. Ask learners to guess the label of order 1 (₹2,198) before the run.

```sql
SELECT order_id, amount_rupees,
  CASE WHEN amount_rupees >= 1500 THEN 'Large'
       WHEN amount_rupees >= 500 THEN 'Medium'
       ELSE 'Small' END AS size_band
FROM shop_a_orders
WHERE order_id <= 6
ORDER BY order_id;
```

**Output**

```
+----------+---------------+-----------+
| order_id | amount_rupees | size_band |
+----------+---------------+-----------+
| 1        | 2198          | Large     |
| 2        | 450           | Small     |
| 3        | 479           | Small     |
| 4        | 799           | Medium    |
| 5        | 1437          | Medium    |
| 6        | 3798          | Large     |
+----------+---------------+-----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The first `WHEN` tests the biggest band. A row that passes stops here.
- **Line 3** A row that failed the first test is checked for Medium.
- **Line 4** `ELSE 'Small'` catches everything else, and `END AS size_band` closes the CASE and names the column.

> <font color='green'>**Result**</font> Order 1 (₹2,198) and order 6 (₹3,798) are Large, order 4 (₹799) is Medium and order 2 (₹450) is Small. Each row got exactly one label, from the first `WHEN` that was true.

### <font color='green'>Extending it: count orders in each band</font>

> <font color='purple'>**How many of the 120 orders fall in each band?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: which band is biggest? Expect Medium with 68. `GROUP BY` can use the name given in `SELECT`.

```sql
SELECT CASE WHEN amount_rupees >= 1500 THEN 'Large'
            WHEN amount_rupees >= 500 THEN 'Medium'
            ELSE 'Small' END AS size_band,
  COUNT(*) AS orders_n, SUM(amount_rupees) AS total_rs
FROM shop_a_orders
GROUP BY size_band
ORDER BY total_rs DESC;
```

**Output**

```
+-----------+----------+----------+
| size_band | orders_n | total_rs |
+-----------+----------+----------+
| Large     | 27       | 62598    |
| Medium    | 68       | 61427    |
| Small     | 25       | 10762    |
+-----------+----------+----------+
```

> <font color='green'>**Result**</font> 27 Large, 68 Medium and 25 Small orders add up to 120. The 27 Large orders bring in the most rupees even though Medium has more orders.

<p align="center"><img src="images/02_size_band_counts.png" alt="Bar chart of orders per size band: 27 Large, 68 Medium and 25 Small, adding up to 120" width="900"></p>

### <font color='green'>Extending it: the order of the WHEN lines matters</font>

> <font color='purple'>**What if the Medium test is written before the Large test?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect no Large band at all: every order of ₹1,500 or more already passed the Medium test. Expect Medium 95 and Small 25.

```sql
SELECT CASE WHEN amount_rupees >= 500 THEN 'Medium'
            WHEN amount_rupees >= 1500 THEN 'Large'
            ELSE 'Small' END AS size_band,
  COUNT(*) AS orders_n
FROM shop_a_orders
GROUP BY size_band
ORDER BY size_band;
```

**Output**

```
+-----------+----------+
| size_band | orders_n |
+-----------+----------+
| Medium    | 95       |
| Small     | 25       |
+-----------+----------+
```

> <font color='green'>**Result**</font> The Large band vanished: 95 Medium (68 + 27) and 25 Small. The first true `WHEN` wins, so list the strictest test first.

> <font color='#b45309'>**Common mistake**</font> A CASE that runs with no error can still label rows wrongly. Check that the bands add up to 120 and that every band you expect appears.

### <font color='green'>Extending it: a label for the discount column</font>

> <font color='purple'>**How many orders have an unknown, no, or a real discount?**</font>

> <font color="red">**🎯 Instructor Note**</font> `IS NULL` came from Text, Dates and Calculated Columns. Test it first, because a blank matches no other test. Expect 18, 30 and 72.

```sql
SELECT CASE WHEN discount_rupees IS NULL THEN 'unknown'
            WHEN discount_rupees = 0 THEN 'none'
            ELSE 'discounted' END AS discount_label,
  COUNT(*) AS orders_n
FROM shop_a_orders
GROUP BY discount_label
ORDER BY orders_n DESC;
```

**Output**

```
+----------------+----------+
| discount_label | orders_n |
+----------------+----------+
| discounted     | 72       |
| none           | 30       |
| unknown        | 18       |
+----------------+----------+
```

> <font color='green'>**Result**</font> 72 discounted, 30 with no discount and 18 unknown add up to 120. A blank discount is different from a zero discount, and the CASE keeps them apart.

### <font color='purple'>Quiz 2</font>

**Question:** A CASE lists `WHEN amount_rupees >= 500 THEN 'Medium'` first and `WHEN amount_rupees >= 1500 THEN 'Large'` second. What label does an order of ₹2,000 get?

**Options:**
- A) Large
- B) Small
- C) NULL
- D) Medium

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — the Large test is never reached, because the first test is already true.
- **B)** Wrong — ₹2,000 is above 500, so it does not fall to `ELSE`.
- **C)** Wrong — there is an `ELSE`, and a `WHEN` matched anyway, so NULL cannot appear.
- **D)** Correct — the first true `WHEN` decides, and ₹2,000 is at least 500.

---

## <font color='blue'>Topic 3: Handle Blanks With NULL, COALESCE and NULLIF</font> `32 min`

> <font color='purple'>**18 discounts are blank. If you ask for every order with a discount that is not zero, do the blank ones come back?**</font>

A blank is NULL, which means "no value". A comparison with NULL is neither true nor false but unknown, and `WHERE` keeps only the rows where the test is true. So `discount_rupees = 0` and `discount_rupees <> 0` both leave out the blank rows. Only `IS NULL` finds them, as you learned in Text, Dates and Calculated Columns.

### <font color='green'>Example: where do the blank rows go?</font>

> <font color='purple'>**How many of the 120 orders are equal to zero, not equal to zero, and blank?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Poll: will "equal to zero" plus "not equal to zero" add up to 120? Expect 30, 72 and 18; the first two add up to 102.

```sql
SELECT COUNT(*) AS all_rows,
  SUM(CASE WHEN discount_rupees = 0 THEN 1 ELSE 0 END) AS equals_zero,
  SUM(CASE WHEN discount_rupees <> 0 THEN 1 ELSE 0 END) AS not_zero,
  SUM(CASE WHEN discount_rupees IS NULL THEN 1 ELSE 0 END) AS is_null
FROM shop_a_orders;
```

**Output**

```
+----------+-------------+----------+---------+
| all_rows | equals_zero | not_zero | is_null |
+----------+-------------+----------+---------+
| 120      | 30          | 72       | 18      |
+----------+-------------+----------+---------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `COUNT(*)` counts all 120 rows.
- **Lines 2–3** For a blank, both tests are unknown, so the `WHEN` is not true and `ELSE 0` is used.
- **Line 4** `IS NULL` is true only for the blank rows, so it finds the 18.

> <font color='green'>**Result**</font> $30 + 72 = 102$, not 120. The other 18 rows are blank, and they match neither `= 0` nor `<> 0`.

<p align="center"><img src="images/03_discount_rows_by_test.png" alt="Bar chart of 120 orders by discount test: 30 equal to zero, 72 not equal to zero and 18 blank" width="900"></p>

### <font color='green'>Extending it: NULL against NULL</font>

> <font color='purple'>**What do `NULL = NULL`, `5 > NULL` and `NULL IS NULL` give?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expect NULL, NULL and 1 (true). Common wrong guess: `NULL = NULL` is true.

```sql
SELECT NULL = NULL AS null_equals_null,
  5 > NULL AS five_more_than_null,
  NULL IS NULL AS null_is_null;
```

**Output**

```
+------------------+---------------------+--------------+
| null_equals_null | five_more_than_null | null_is_null |
+------------------+---------------------+--------------+
| NULL             | NULL                | 1            |
+------------------+---------------------+--------------+
```

> <font color='green'>**Result**</font> Two comparisons give NULL, which means unknown, and only `IS NULL` gives true (shown as 1). Any comparison with NULL is unknown, even NULL against NULL.

### <font color='green'>Extending it: NOT IN meets a NULL</font>

> <font color='purple'>**How many buyers have never ordered, using NOT IN on the buyer ids found in the orders?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: 5, 0 or an error? Expect 0: the orders hold 4 blank buyer ids, so `NOT IN` can never be true.

```sql
SELECT COUNT(*) AS never_ordered
FROM shop_a_buyers
WHERE buyer_id NOT IN (SELECT buyer_id FROM shop_a_orders);

SELECT COUNT(*) AS never_ordered_fixed
FROM shop_a_buyers
WHERE buyer_id NOT IN (SELECT buyer_id FROM shop_a_orders
                       WHERE buyer_id IS NOT NULL);
```

**Output**

```
+---------------+
| never_ordered |
+---------------+
| 0             |
+---------------+

+---------------------+
| never_ordered_fixed |
+---------------------+
| 5                   |
+---------------------+
```

> <font color='green'>**Result**</font> The first query says 0, which is Seller A's mistake. `x NOT IN (…, NULL)` can never be true, since each test against the blank is unknown. Removing the blank ids with `IS NOT NULL` gives the true 5.

> <font color='#b45309'>**Common mistake**</font> An inner query used with `NOT IN` must not return NULL. Add `WHERE … IS NOT NULL` inside it.

### <font color='green'>Extending it: show a blank as a zero with COALESCE</font>

> <font color='purple'>**How do the blank discounts look when we want a number on the screen?**</font>

> <font color="red">**🎯 Instructor Note**</font> `COALESCE` returns its first value that is not NULL. Expect 0 where the discount is blank. Orders 1, 9, 11, 28 and 33 are the first blank ones.

```sql
SELECT order_id, discount_rupees,
  COALESCE(discount_rupees, 0) AS discount_shown
FROM shop_a_orders
WHERE discount_rupees IS NULL
ORDER BY order_id
LIMIT 5;
```

**Output**

```
+----------+-----------------+----------------+
| order_id | discount_rupees | discount_shown |
+----------+-----------------+----------------+
| 1        | NULL            | 0              |
| 9        | NULL            | 0              |
| 11       | NULL            | 0              |
| 28       | NULL            | 0              |
| 33       | NULL            | 0              |
+----------+-----------------+----------------+
```

> <font color='green'>**Result**</font> The same five rows show NULL in one column and 0 in the other. `COALESCE` changes only how the value appears; the stored data stays blank.

### <font color='green'>Extending it: turn an empty text into NULL with NULLIF</font>

> <font color='purple'>**14 coupon codes are NULL and 22 are empty text. How do we report both as "no coupon"?**</font>

> <font color="red">**🎯 Instructor Note**</font> `NULLIF(a, b)` gives NULL when `a` equals `b`, and `a` otherwise. Expect "no coupon" 36, since $14 + 22 = 36$.

```sql
SELECT COALESCE(NULLIF(coupon_code, ''), 'no coupon') AS coupon_label,
  COUNT(*) AS orders_n
FROM shop_a_orders
GROUP BY coupon_label
ORDER BY orders_n DESC, coupon_label;
```

**Output**

```
+--------------+----------+
| coupon_label | orders_n |
+--------------+----------+
| FEST10       | 44       |
| no coupon    | 36       |
| SALE5        | 24       |
| NEWUSER      | 16       |
+--------------+----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `NULLIF(coupon_code, '')` turns an empty text into NULL. `COALESCE` then replaces every NULL with `'no coupon'`.
- **Lines 4–5** `GROUP BY` and `ORDER BY` count each label and put the biggest first.

> <font color='green'>**Result**</font> 36 orders have no coupon: the 14 NULLs and the 22 empty texts now fall in one group. FEST10 leads the real coupons with 44.

### <font color='green'>Extending it: three ways to average the discount</font>

> <font color='purple'>**Which average discount do we report: skip the blanks, count blanks as zero, or use only real discounts?**</font>

> <font color="red">**🎯 Instructor Note**</font> `AVG` skips NULL. The three answers are 64.95, 55.21 and 92.01. Ask which one the manager's question needs; there is no single right one.

```sql
SELECT ROUND(AVG(discount_rupees), 2) AS avg_skip_blank,
  ROUND(AVG(COALESCE(discount_rupees, 0)), 2) AS avg_blank_as_zero,
  ROUND(AVG(NULLIF(discount_rupees, 0)), 2) AS avg_real_discounts
FROM shop_a_orders;
```

**Output**

```
+----------------+-------------------+--------------------+
| avg_skip_blank | avg_blank_as_zero | avg_real_discounts |
+----------------+-------------------+--------------------+
| 64.95          | 55.21             | 92.01              |
+----------------+-------------------+--------------------+
```

> <font color='green'>**Result**</font> The three averages are ₹64.95 over 102 orders, ₹55.21 over all 120, and ₹92.01 over the 72 real discounts. `COALESCE` and `NULLIF` decide which rows `AVG` sees, so say which average you mean.

<p align="center"><img src="images/04_three_discount_averages.png" alt="Bar chart of three average discounts: 64.95 rupees skipping blanks, 55.21 rupees with blanks as zero and 92.01 rupees for real discounts only" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** In a `WHERE` clause, what does the test `discount_rupees = NULL` do?

**Options:**
- A) It keeps the rows with a blank discount
- B) It keeps the rows with a zero discount
- C) It is never true, so no row is kept
- D) It stops with an error

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — finding blanks needs `IS NULL`; a comparison with NULL is never true.
- **B)** Wrong — zero is a real value, and `= NULL` is not a test for zero.
- **C)** Correct — the test gives unknown for every row, and `WHERE` keeps only true rows.
- **D)** Wrong — the query runs with no error and returns nothing, which is why the mistake is easy to miss.

---

## <font color='blue'>Topic 4: Answer One Business Question in One Query</font> `24 min`

> <font color='purple'>**The manager asks: "Since 1 March, which categories brought in at least ₹5,000, and with how many orders and what average discount?" Can one query answer that?**</font>

The question needs a **join** (category lives in the catalog), a **filter** (since 1 March) and an **aggregate** (total per category). Last time you traced the order the clauses run in. Each piece goes in its place: `FROM … JOIN` first, `WHERE` before the groups, `GROUP BY`, then `HAVING` on the group totals.

### <font color='green'>Example: join, filter and aggregate together</font>

> <font color='purple'>**Which categories have at least ₹5,000 of orders from 1 to 15 March, and what is each one's average discount with blanks counted as zero?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 4 rows: kurta, shoes, saree and jeans. Ask which clause drops bag, dupatta and tee: `HAVING`.
> MySQL shows 45.00 where SQLite shows 45.0; the values match.

```sql
SELECT p.category, COUNT(*) AS orders_n, SUM(o.amount_rupees) AS total_rs,
  ROUND(AVG(COALESCE(o.discount_rupees, 0)), 2) AS avg_discount_rs
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
WHERE o.order_date BETWEEN '2026-03-01' AND '2026-03-15'
GROUP BY p.category
HAVING SUM(o.amount_rupees) >= 5000
ORDER BY total_rs DESC, p.category;
```

**Output**

```
+----------+----------+----------+-----------------+
| category | orders_n | total_rs | avg_discount_rs |
+----------+----------+----------+-----------------+
| kurta    | 21       | 18236    | 53.57           |
| shoes    | 9        | 10388    | 19.44           |
| saree    | 5        | 7395     | 45.0            |
| jeans    | 4        | 5794     | 37.5            |
+----------+----------+----------+-----------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3–4** `FROM … INNER JOIN` brings the category next to each order (the join).
- **Line 5** `WHERE` keeps only orders from 1 to 15 March, before any group exists (the filter).
- **Lines 6–7** `GROUP BY` makes one group per category, and `HAVING` drops groups under ₹5,000.
- **Lines 1–2** `COUNT`, `SUM` and `AVG` build the numbers; `COALESCE` counts a blank discount as 0 (the aggregate).

> <font color='green'>**Result**</font> Four categories pass: kurta (₹18,236 from 21 orders), shoes (₹10,388), saree (₹7,395) and jeans (₹5,794). Bag, dupatta and tee were below ₹5,000 and were dropped by `HAVING`.

<p align="center"><img src="images/05_march_category_totals.png" alt="Bar chart of March category totals with a dashed cutoff line at 5000 rupees; kurta, shoes, saree and jeans are above it, bag, dupatta and tee below" width="900"></p>

### <font color='green'>Extending it: add a size band with CASE</font>

> <font color='purple'>**For the same four categories, how many Large orders (₹1,500 or more) does each have?**</font>

> <font color="red">**🎯 Instructor Note**</font> A `CASE` inside `SUM` counts the rows that pass a test. Ask learners to guess which category has the most Large orders.

```sql
SELECT p.category, COUNT(*) AS orders_n,
  SUM(CASE WHEN o.amount_rupees >= 1500 THEN 1 ELSE 0 END) AS large_orders
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
WHERE o.order_date BETWEEN '2026-03-01' AND '2026-03-15'
GROUP BY p.category
HAVING SUM(o.amount_rupees) >= 5000
ORDER BY large_orders DESC, p.category;
```

**Output**

```
+----------+----------+--------------+
| category | orders_n | large_orders |
+----------+----------+--------------+
| shoes    | 9        | 3            |
| jeans    | 4        | 2            |
| saree    | 5        | 2            |
| kurta    | 21       | 1            |
+----------+----------+--------------+
```

> <font color='green'>**Result**</font> `CASE` inside `SUM` counts the Large orders per group in the same query. The join, the filter, the aggregate and the CASE all fit in one statement.

### <font color='green'>Extending it: keep only orders above the average</font>

> <font color='purple'>**What if only orders above the shop average count, for the same March window?**</font>

> <font color="red">**🎯 Instructor Note**</font> Add the Topic 1 subquery to `WHERE`. Expect fewer orders per category and a few categories to drop out at `HAVING`.

```sql
SELECT p.category, COUNT(*) AS big_orders, SUM(o.amount_rupees) AS total_rs
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
WHERE o.order_date BETWEEN '2026-03-01' AND '2026-03-15'
  AND o.amount_rupees > (SELECT AVG(amount_rupees) FROM shop_a_orders)
GROUP BY p.category
HAVING SUM(o.amount_rupees) >= 5000
ORDER BY total_rs DESC, p.category;
```

**Output**

```
+----------+------------+----------+
| category | big_orders | total_rs |
+----------+------------+----------+
| kurta    | 5          | 7241     |
| shoes    | 3          | 5594     |
+----------+------------+----------+
```

> <font color='green'>**Result**</font> Kurta (5 big orders, ₹7,241) and shoes (3 big orders, ₹5,594) remain; saree and jeans drop out at `HAVING`. A subquery in `WHERE` works alongside a join and a `GROUP BY`.

### <font color='purple'>Quiz 4</font>

**Question:** In the combined query, which clause removes the categories whose March total is under ₹5,000?

**Options:**
- A) `HAVING`
- B) `WHERE`
- C) `ON`
- D) `ORDER BY`

**Correct Answer:** A

**Explanation:**
- **A)** Correct — `HAVING` runs after `GROUP BY`, when the category totals exist.
- **B)** Wrong — `WHERE` runs before the groups are made, so it can only test single rows such as the date.
- **C)** Wrong — `ON` states how the two tables match; it does not test totals.
- **D)** Wrong — `ORDER BY` sorts the rows that are left; it never removes any.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Back to Seller A's three questions. Each topic fixes part of the answer.

> <font color='purple'>**1. Which buyers have never ordered?**</font>

```sql
SELECT buyer_id, buyer_name
FROM shop_a_buyers
WHERE buyer_id NOT IN (SELECT buyer_id FROM shop_a_orders
                       WHERE buyer_id IS NOT NULL)
ORDER BY buyer_id;
```

**Output**

```
+----------+-------------+
| buyer_id | buyer_name  |
+----------+-------------+
| 9        | Priya Patel |
| 17       | Vikram Rao  |
| 24       | Rohan Patel |
| 31       | Rohan Nair  |
| 35       | Kavya Rao   |
+----------+-------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** The subquery in `WHERE` gives the list of buyer ids that did order (Topic 1).
- **Line 4** `IS NOT NULL` removes the blank ids, so `NOT IN` can work (Topic 3).

> <font color='green'>**Result**</font> Five buyers, with ids 9, 17, 24, 31 and 35, have never ordered. The same `NOT IN` query returned 0 until the blank ids were removed.

> <font color='purple'>**2. How do March kurta sales split by order size, with blank discounts counted as zero?**</font>

```sql
SELECT CASE WHEN o.amount_rupees >= 1500 THEN 'Large'
            WHEN o.amount_rupees >= 500 THEN 'Medium'
            ELSE 'Small' END AS size_band,
  COUNT(*) AS orders_n, SUM(o.amount_rupees) AS total_rs,
  ROUND(AVG(COALESCE(o.discount_rupees, 0)), 2) AS avg_discount_rs
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
WHERE o.order_date BETWEEN '2026-03-01' AND '2026-03-15' AND p.category = 'kurta'
GROUP BY size_band
ORDER BY total_rs DESC;
```

**Output**

```
+-----------+----------+----------+-----------------+
| size_band | orders_n | total_rs | avg_discount_rs |
+-----------+----------+----------+-----------------+
| Medium    | 16       | 14633    | 35.94           |
| Small     | 4        | 1956     | 112.5           |
| Large     | 1        | 1647     | 100.0           |
+-----------+----------+----------+-----------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–3** `CASE` writes the size label, strictest test first (Topic 2).
- **Line 5** `COALESCE` counts a blank discount as 0 (Topic 3).
- **Lines 6–9** The join, the filter and the aggregate run in one query (Topic 4).

> <font color='green'>**Result**</font> The 21 March kurta orders split into 16 Medium (₹14,633), 4 Small (₹1,956) and 1 Large (₹1,647). Every row is counted once and blanks count as a 0 discount.

<p align="center"><img src="images/06_kurta_march_size_bands.png" alt="Bar chart of March kurta sales by size band: Medium 14633 rupees from 16 orders, Small 1956 rupees from 4 orders, Large 1647 rupees from 1 order" width="900"></p>

### <font color='green'>Outcome</font>

| | First reports | Checked queries |
|:--|:-:|:-:|
| Buyers who never ordered | 0 (wrong) | 5 |
| Why | `NOT IN` met 4 blank buyer ids | `IS NOT NULL` inside the subquery |
| Average discount | ₹64.95, meaning unclear | ₹64.95, ₹55.21 or ₹92.01, each with its rule stated |
| Order size labels | typed by hand | one `CASE`, 27 Large, 68 Medium, 25 Small |

> <font color='green'>**Therefore,**</font> Seller A can answer the manager with one query each: a subquery that leaves out blank ids, a `CASE` for the labels, and `COALESCE` or `NULLIF` so the average says which rows it counted. The manager gets answers that can be explained.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no rows. The blank buyer ids made `NOT IN` never true, so the query returned 0 instead of the 5 buyers.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Subquery in WHERE | The inner query runs first and gives `WHERE` a number or a list: 41 orders above the average |
| Derived table in FROM | A bracketed `SELECT` with a nickname becomes a table; it averages the 7 category totals to ₹19,255.29 |
| CASE expression | The first true `WHEN` decides, so list the strictest test first; `ELSE` catches the rest |
| Comparison with NULL | Any comparison with NULL is unknown and `WHERE` drops the row; use `IS NULL` |
| COALESCE and NULLIF | `COALESCE` shows a value for a blank; `NULLIF` turns a value, such as empty text, into a blank |
| Join, filter and aggregate in one query | `JOIN`, then `WHERE`, `GROUP BY` and `HAVING`, each in its running order |
| **Practical value** | You can answer a business question in one checked query, and blanks no longer cause silent wrong totals |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
