# <font color='#1d4ed8'>Lecture Script: Subqueries Contd and CASE WHEN</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Filter and build tables with subqueries | Filter rows using a subquery in the WHERE clause<br>Query a derived table defined in the FROM clause | 28 |
| 2 | Label rows with CASE | Write conditional logic into a query using a CASE expression | 24 |
| 3 | Handle blanks safely | Predict the result of a comparison involving NULL<br>Apply COALESCE and NULLIF to control how nulls appear in query output | 28 |
| 4 | Combine, then debug | Write a single query combining a join, a filter and an aggregate to answer a business question<br>Debug a SQL query that runs but returns the wrong answer by correcting a column, filter or aggregate | 30 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topics 1 and 2 are syntax, so keep them brisk. Spend the time on NULL in Topic 3 and on the three bugs in Topic 4.
> In Topic 4, ask learners to name the wrong column, filter or aggregate before you show the fix.

---

## <font color='blue'>Scenario</font>

A **Tata CLiQ-style** fashion app lets Seller A's **SHOP-A** storefront send a Monday report. The analyst's queries all ran without an error. The order desk checked five lines of the report and found these differences:

| Report line | The analyst's query said | The order desk found |
|:--|:-:|:-:|
| February revenue | ₹60918 | ₹90890 |
| Average discount per order | ₹92.5 | ₹46.25 |
| Buyers who never ordered | 0 | 5 |
| Orders with a discount other than ₹50 | 40 | 100 |
| Price band of Cotton Kurta Red (₹499) | Mid | Budget |

> <font color="red">**🎯 Instructor Note**</font> Tata CLiQ is only the setting; do not claim it uses this data. The four tables are invented for teaching (120 orders, 30 products, 36 buyers, 8 categories).
> Use **SQLite** (3.39 or later) or **MySQL Workbench** (MySQL 8.0 or later); load `data/shop_a_subqueries.sql` first. Treat **today** in chat as **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Seller A's analyst wrote every line of the Monday report with a query that ran cleanly. None of the five lines was right. A price band was wrong, blanks were treated like numbers, and February revenue was added up from the wrong column. The owner almost cut a restock order, and almost told the shop that nobody was left to win back, because the "never ordered" list was empty.

> <font color='purple'>**How do you filter with a subquery, label rows with CASE, handle blanks in a column, and check that a query that runs is also right?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "The discount column has 60 blanks (NULL) in 120 orders. How many rows does `WHERE discount_rupees = NULL` return: 60, 0 or 120?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

In Self and Cross Joins with Subqueries you put a scalar subquery in the `SELECT` list and learned to watch the row count of a join. Today the same brackets move to other clauses. You run every query in **SQLite** or **MySQL Workbench**.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Subquery in `WHERE`, subquery in `FROM` with an alias | Let one query feed a filter, or act as a small table |
| 2 | `CASE WHEN … THEN … ELSE … END` | Turn a number or a date into a label |
| 3 | `= NULL` against `IS NULL`, `COALESCE`, `NULLIF` | Predict blank comparisons and choose how blanks show |
| 4 | Join, `WHERE`, `GROUP BY`, `HAVING` in one query; a control total | Answer one business question, then test it |

Load the tables once: open `data/shop_a_subqueries.sql` in your tool and execute it.

| Table | Rows | Columns | Note |
|:--|:-:|:--|:--|
| `shop_a_orders` | 120 | `order_id`, `shop_code`, `product_id`, `buyer_id`, `qty`, `order_date`, `coupon_code`, `discount_rupees` | New: `coupon_code` and `discount_rupees` hold blanks |
| `shop_a_catalog` | 30 | `product_id`, `title`, `category_id`, `price_rupees` | Same as the Joins session |
| `shop_a_buyers` | 36 | `buyer_id`, `buyer_name`, `city_code` | Same as the Joins session |
| `shop_a_categories` | 8 | `category_id`, `category_name` | Same as the Joins session |

> <font color="red">**🎯 Instructor Note**</font> `discount_rupees` is NULL when no coupon was used, and 0 for the free-delivery code FREESHIP. `coupon_code` is a code, an empty string `''` or NULL.

---

## <font color='blue'>How: Walking Through the Monday Report</font>

```mermaid
flowchart LR
    A["Topic 1<br>Subquery in WHERE<br>and in FROM"] --> B["Topic 2<br>CASE WHEN<br>labels"]
    B --> C["Topic 3<br>NULL, COALESCE<br>and NULLIF"]
    C --> D["Topic 4<br>One query,<br>then debug"]
    D --> E["Closing<br>Report that<br>passes the check"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Filter and Build Tables with Subqueries</font> `28 min`

> <font color='purple'>**Last session the shop average sat beside every row. How do you keep only the products priced above that average?**</font>

In Self and Cross Joins with Subqueries a scalar subquery put one number on every row. A subquery can also sit in the **WHERE** clause: the inner query runs first, and its result decides which outer rows pass.

### <font color='green'>Example: products priced above the shop average</font>

> <font color='purple'>**Which catalog products cost more than the average of all 30?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 14 of 30 products. The average is 798.7, so Festival Kurta Green at ₹799 just passes. Common wrong guess: exactly 15, half the catalog.

```sql
SELECT title, price_rupees
FROM shop_a_catalog
WHERE price_rupees >
  (SELECT AVG(price_rupees) FROM shop_a_catalog)
ORDER BY price_rupees DESC, product_id;
```

**Output**

```
+------------------------+--------------+
|         title          | price_rupees |
+------------------------+--------------+
| Silk Saree Green       | 2499         |
| Zari Silk Saree Maroon | 1899         |
| Trail Sneakers Blue    | 1399         |
| Canvas Backpack Navy   | 1299         |
| Running Shoes White    | 1199         |
| Laptop Sling Bag Grey  | 1099         |
| Cotton Saree Blue      | 999          |
| Denim Jeans Grey       | 999          |
| Straight Jeans Black   | 949          |
| Slim Fit Jeans Blue    | 899          |
| Mini Backpack Pink     | 899          |
| Festival Kurta Orange  | 849          |
| Festival Kurta Green   | 799          |
| Casual Sneakers Black  | 799          |
+------------------------+--------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** The brackets hold a complete query that returns one number, 798.7. The database runs it first.
- **Line 3** `price_rupees >` compares each catalog row with that one number.
- **Line 5** `ORDER BY` lists the dearest product first, with `product_id` as a tie-breaker.

> <font color='green'>**Result**</font> 14 products pass, from Silk Saree Green at ₹2499 down to ₹799.

<p align="center"><img src="images/01_products_above_shop_average.png" alt="Bar chart of 30 catalog prices with a line at the shop average of 798.7 rupees; 14 bars above the line are highlighted" width="900"></p>

### <font color='green'>Extending it: a list of ids from a subquery</font>

> <font color='purple'>**Which Pune (PNQ) buyers ordered in March?**</font>

> <font color="red">**🎯 Instructor Note**</font> Here the inner query returns a list of buyer ids, so the outer test is `IN`, not `>`. Expect 4 buyers.

```sql
SELECT buyer_id, buyer_name
FROM shop_a_buyers
WHERE city_code = 'PNQ'
  AND buyer_id IN
  (SELECT buyer_id FROM shop_a_orders
   WHERE order_date >= '2026-03-01')
ORDER BY buyer_id;
```

**Output**

```
+----------+------------+
| buyer_id | buyer_name |
+----------+------------+
| 6        | Rohan Shah |
| 7        | Harsh Shah |
| 8        | Priya Das  |
| 33       | Meera Iyer |
+----------+------------+
```

> <font color='green'>**Result**</font> Four Pune buyers placed a March order. The inner query alone returns 39 order rows; `IN` only asks whether the buyer id is in that list.

### <font color='green'>Extending it: an aggregate cannot sit in WHERE</font>

> <font color='purple'>**What if you write AVG directly in the WHERE clause, with no brackets?**</font>

> <font color="red">**🎯 Instructor Note**</font> SQLite prints the message below; MySQL Workbench shows Error Code 1111, "Invalid use of group function".

```sql
SELECT title, price_rupees
FROM shop_a_catalog
WHERE price_rupees > AVG(price_rupees);
```

**Output**

```
Parse error near line 1: misuse of aggregate function AVG()
  e_rupees FROM shop_a_catalog WHERE price_rupees > AVG(price_rupees);
                                      error here ---^
```

> <font color='#b45309'>**Common mistake**</font> `WHERE` looks at one row at a time, so it cannot call an aggregate on the whole table. Put the aggregate in a subquery, as in the Example.

### <font color='green'>Example: a query used as a table in FROM</font>

> <font color='purple'>**What is the average number of orders per product?**</font>

The count per product is already an aggregate, and you cannot take `AVG` of `COUNT` in one step. A **derived table** is a query in brackets in the `FROM` clause, followed by a nickname, and the outer query reads it like a table.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect one row with an average near 4 to 5 over 26 product ids. Two of the ids are the retired products 41 and 42.

```sql
SELECT ROUND(AVG(orders_n), 1) AS avg_orders_per_product,
  COUNT(*) AS product_ids_ordered
FROM (SELECT product_id, COUNT(*) AS orders_n
      FROM shop_a_orders
      GROUP BY product_id) AS per_product;
```

**Output**

```
+------------------------+---------------------+
| avg_orders_per_product | product_ids_ordered |
+------------------------+---------------------+
| 4.6                    | 26                  |
+------------------------+---------------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3–5** The inner query counts orders per `product_id`, as in Aggregation and GROUP BY. It returns 26 rows.
- **Line 5** `AS per_product` is the nickname; MySQL requires it, and the outer query uses it as a table name.
- **Lines 1–2** The outer query takes `AVG(orders_n)` and `COUNT(*)` over those 26 rows.

> <font color='green'>**Result**</font> 26 product ids were ordered, with an average of 4.6 orders each. Two of the 26 are retired ids with no catalog row.

### <font color='green'>Extending it: join the derived table to the catalog</font>

> <font color='purple'>**Which products have at least 8 orders, with their titles?**</font>

> <font color="red">**🎯 Instructor Note**</font> The derived table gives counts by id; the join brings in the title. Expect 6 products, led by Cotton Kurta Red.

```sql
SELECT p.title, t.orders_n
FROM (SELECT product_id, COUNT(*) AS orders_n
      FROM shop_a_orders GROUP BY product_id) AS t
INNER JOIN shop_a_catalog AS p
  ON p.product_id = t.product_id
WHERE t.orders_n >= 8
ORDER BY t.orders_n DESC, p.product_id;
```

**Output**

```
+-----------------------+----------+
|         title         | orders_n |
+-----------------------+----------+
| Cotton Kurta Red      | 22       |
| Slim Fit Jeans Blue   | 14       |
| Casual Sneakers Black | 13       |
| Festival Kurta Green  | 10       |
| Round Neck Tee White  | 10       |
| Silk Dupatta Gold     | 8        |
+-----------------------+----------+
```

> <font color='green'>**Result**</font> Six products have 8 or more orders. A derived table can be joined and filtered like any other table.

<p align="center"><img src="images/02_orders_per_product_from_derived_table.png" alt="Bar chart of orders per product for the 12 busiest product ids, with Cotton Kurta Red at 22 orders and a line at the average of 4.6" width="900"></p>

> <font color='#b45309'>**Common mistake**</font> Leaving out `AS t`. SQLite accepts it, but MySQL stops with Error 1248, "Every derived table must have its own alias". Always add the nickname.

### <font color='purple'>Quiz 1</font>

**Question:** Which `WHERE` clause keeps only catalog products priced above the shop average?

**Options:**
- A) `WHERE price_rupees > AVG(price_rupees)`
- B) `WHERE price_rupees > SELECT AVG(price_rupees) FROM shop_a_catalog`
- C) `WHERE price_rupees > (SELECT AVG(price_rupees) FROM shop_a_catalog)`
- D) `WHERE price_rupees IN AVG(price_rupees)`

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — an aggregate cannot be called directly in `WHERE`; the database reports an error.
- **B)** Wrong — a subquery must be wrapped in brackets.
- **C)** Correct — the bracketed query returns one number, and each row is compared with it.
- **D)** Wrong — `IN` needs a list or a subquery, and an aggregate cannot sit there either.

---

## <font color='blue'>Topic 2: Label Rows with CASE</font> `24 min`

> <font color='purple'>**The owner wants Budget, Mid and Premium labels instead of raw prices. How does a query choose a label for each row?**</font>

A **CASE** expression reads like an if-else chain from Variables and Condition Logic in Colab, but it lives inside a query. It checks each `WHEN` in order and returns the label of the first one that is true. `ELSE` is the label when none is true, and `END` closes the expression.

### <font color='green'>Example: a price band for each product</font>

> <font color='purple'>**What band does each kurta and shoe fall in: under ₹500 is Budget, under ₹1000 is Mid, the rest Premium?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 11 rows (8 kurtas and 3 shoes). Cotton Kurta Red at ₹499 is Budget, Running Shoes White at ₹1199 is Premium.

```sql
SELECT title, price_rupees,
  CASE WHEN price_rupees < 500 THEN 'Budget'
       WHEN price_rupees < 1000 THEN 'Mid'
       ELSE 'Premium' END AS price_band
FROM shop_a_catalog
WHERE category_id IN (1, 6)
ORDER BY product_id;
```

**Output**

```
+-----------------------+--------------+------------+
|         title         | price_rupees | price_band |
+-----------------------+--------------+------------+
| Cotton Kurta Red      | 499          | Budget     |
| Linen Kurta Blue      | 650          | Mid        |
| Festival Kurta Green  | 799          | Mid        |
| Printed Kurti Yellow  | 549          | Mid        |
| Straight Kurta Black  | 599          | Mid        |
| Casual Sneakers Black | 799          | Mid        |
| Running Shoes White   | 1199         | Premium    |
| Linen Kurta Beige     | 699          | Mid        |
| Festival Kurta Orange | 849          | Mid        |
| Trail Sneakers Blue   | 1399         | Premium    |
| Cotton Kurta White    | 479          | Budget     |
+-----------------------+--------------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** The first test: a price under 500 gets `'Budget'`.
- **Line 3** Only rows that failed the first test reach this one, so `< 1000` really means 500 to 999.
- **Line 4** `ELSE 'Premium'` catches the rest, and `END AS price_band` names the new column.
- **Line 6** `category_id IN (1, 6)` keeps kurtas and shoes, as in Relational Databases and SELECT Queries.

> <font color='green'>**Result**</font> Cotton Kurta Red (₹499) and Cotton Kurta White (₹479) are Budget; Running Shoes White and Trail Sneakers Blue are Premium; the other seven are Mid.

### <font color='green'>Extending it: count products in each band</font>

> <font color='purple'>**How many of the 30 products are in each band?**</font>

> <font color="red">**🎯 Instructor Note**</font> A CASE expression can sit in `GROUP BY` through its alias. The `ORDER BY MIN(price_rupees)` puts the bands in price order, not alphabet order.

```sql
SELECT CASE WHEN price_rupees < 500 THEN 'Budget'
            WHEN price_rupees < 1000 THEN 'Mid'
            ELSE 'Premium' END AS price_band,
  COUNT(*) AS products
FROM shop_a_catalog
GROUP BY price_band
ORDER BY MIN(price_rupees);
```

**Output**

```
+------------+----------+
| price_band | products |
+------------+----------+
| Budget     | 11       |
| Mid        | 13       |
| Premium    | 6        |
+------------+----------+
```

> <font color='green'>**Result**</font> 11 Budget, 13 Mid and 6 Premium products, which add up to the 30 in the catalog.

<p align="center"><img src="images/03_products_per_price_band.png" alt="Bar chart of products per price band: 11 Budget, 13 Mid and 6 Premium" width="900"></p>

### <font color='green'>Extending it: CASE inside SUM</font>

> <font color='purple'>**How many units were ordered in February and in March?**</font>

> <font color="red">**🎯 Instructor Note**</font> Each `SUM(CASE …)` adds `qty` only for its month and 0 otherwise. Ask learners what the two numbers should add to.

```sql
SELECT
  SUM(CASE WHEN order_date < '2026-03-01'
           THEN qty ELSE 0 END) AS feb_units,
  SUM(CASE WHEN order_date >= '2026-03-01'
           THEN qty ELSE 0 END) AS mar_units
FROM shop_a_orders;
```

**Output**

```
+-----------+-----------+
| feb_units | mar_units |
+-----------+-----------+
| 121       | 56        |
+-----------+-----------+
```

> <font color='green'>**Result**</font> 121 units in February and 56 in March, 177 in all. One pass over the table gives two columns.

### <font color='green'>Extending it: the analyst's two mistakes</font>

> <font color='purple'>**Why did the report label Cotton Kurta Red (₹499) as Mid?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to find both mistakes before running. One is the order of the `WHEN` lines; the other is the missing `ELSE`.

```sql
SELECT title, price_rupees,
  CASE WHEN price_rupees < 1000 THEN 'Mid'
       WHEN price_rupees < 500 THEN 'Budget'
  END AS price_band
FROM shop_a_catalog
WHERE product_id IN (1, 12, 16)
ORDER BY product_id;
```

**Output**

```
+---------------------+--------------+------------+
|        title        | price_rupees | price_band |
+---------------------+--------------+------------+
| Cotton Kurta Red    | 499          | Mid        |
| Cotton Saree Blue   | 999          | Mid        |
| Running Shoes White | 1199         | NULL       |
+---------------------+--------------+------------+
```

> <font color='#b45309'>**Common mistake**</font> `WHEN` lines run top to bottom and stop at the first true one, so put the narrowest test first. Without `ELSE`, a row that matches no `WHEN` gets NULL, as Running Shoes White did.

### <font color='purple'>Quiz 2</font>

**Question:** A CASE expression has `WHEN qty >= 1 THEN 'Single'` first and `WHEN qty >= 3 THEN 'Bulk'` second. What label does an order with `qty` 3 get?

**Options:**
- A) Single, because the first true `WHEN` wins
- B) Bulk, because 3 is the larger match
- C) NULL, because two `WHEN` lines are true
- D) An error, because the tests overlap

**Correct Answer:** A

**Explanation:**
- **A)** Correct — `qty >= 1` is true for 3, and CASE stops at the first true `WHEN`.
- **B)** Wrong — CASE never looks for the best match; it takes the first.
- **C)** Wrong — overlapping tests are allowed; the first true one is used and the rest are ignored.
- **D)** Wrong — the query runs and gives the wrong label, which is the danger.

---

## <font color='blue'>Topic 3: Handle Blanks Safely</font> `28 min`

> <font color='purple'>**The discount column has blanks. What does SQL do when you compare a blank with a number?**</font>

In Text and Dates with Calculated Columns you used `IS NULL` to find missing values. **NULL** means "no value known". A comparison with NULL, such as `discount_rupees = 50` for a NULL discount, is neither true nor false. It is *unknown*, and `WHERE` keeps only the rows where the test is true.

### <font color='green'>Example: equals NULL</font>

> <font color='purple'>**How many orders match `WHERE discount_rupees = NULL`?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Take the poll answers now. The result is 0 rows: nothing is "equal to" an unknown, not even another NULL. Common wrong guess: 60.

```sql
SELECT COUNT(*) AS rows_found
FROM shop_a_orders
WHERE discount_rupees = NULL;
```

**Output**

```
+------------+
| rows_found |
+------------+
| 0          |
+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `= NULL` asks "is the discount equal to an unknown?", which is itself unknown, so no row passes.
- **Line 1** `COUNT(*)` counts the rows that passed, and none did.

> <font color='green'>**Result**</font> 0 rows, even though 60 orders have a NULL discount. The query ran without an error and gave a wrong answer.

### <font color='green'>Extending it: the test that works</font>

> <font color='purple'>**How many orders really have no discount value?**</font>

> <font color="red">**🎯 Instructor Note**</font> The 60 are the 46 orders with an empty-string code and the 14 with a NULL code.

```sql
SELECT COUNT(*) AS rows_found
FROM shop_a_orders
WHERE discount_rupees IS NULL;
```

**Output**

```
+------------+
| rows_found |
+------------+
| 60         |
+------------+
```

> <font color='green'>**Result**</font> 60 rows. Use `IS NULL` or `IS NOT NULL` to test for a blank, never `=` or `<>`.

### <font color='green'>Extending it: not equal drops the blanks too</font>

> <font color='purple'>**How many orders have a discount other than ₹50?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask for a number first. Many learners say 100 (120 minus the 20 FEST50 orders). The query returns 40.

```sql
SELECT COUNT(*) AS not_50
FROM shop_a_orders
WHERE discount_rupees <> 50;
```

**Output**

```
+--------+
| not_50 |
+--------+
| 40     |
+--------+
```

> <font color='green'>**Result**</font> 40, not 100. The 60 NULL rows give "unknown", so `<> 50` drops them with the 20 rows that equal 50. Adding `OR discount_rupees IS NULL` restores them and gives 100.

<p align="center"><img src="images/04_orders_by_discount_value_with_blanks.png" alt="Bar chart of 120 orders by discount value: 60 blank, 6 at 0, 20 at 50, 11 at 100 and 23 at 150 rupees" width="900"></p>

### <font color='green'>Extending it: NOT IN with a blank in the list</font>

> <font color='purple'>**Which buyers have never ordered?**</font>

> <font color="red">**🎯 Instructor Note**</font> The 4 guest orders have a NULL `buyer_id`, so the inner list contains a NULL. Expect 0 from the first query and 5 from the fixed one.

```sql
SELECT COUNT(*) AS never_ordered
FROM shop_a_buyers
WHERE buyer_id NOT IN
  (SELECT buyer_id FROM shop_a_orders);
```

**Output**

```
+---------------+
| never_ordered |
+---------------+
| 0             |
+---------------+
```

> <font color='green'>**Result**</font> 0, which is wrong: with a NULL in the list, `NOT IN` can never be true. This is why the analyst's list was empty.

```sql
SELECT COUNT(*) AS never_ordered
FROM shop_a_buyers
WHERE buyer_id NOT IN
  (SELECT buyer_id FROM shop_a_orders
   WHERE buyer_id IS NOT NULL);
```

**Output**

```
+---------------+
| never_ordered |
+---------------+
| 5             |
+---------------+
```

> <font color='green'>**Result**</font> 5 buyers have never ordered. Removing the NULL from the inner list fixes the answer.

### <font color='green'>Example: COALESCE fills blanks</font>

> <font color='purple'>**What is the average discount per order?**</font>

**COALESCE**(a, b) returns the first value that is not NULL. `AVG` skips NULLs, so it averages only the 60 orders that have a discount. To average over all 120 orders, turn each blank into 0 first.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The first column averages 60 values and the second averages 120. The second is half the first, because 60 of the 120 values are blanks.

```sql
SELECT ROUND(AVG(discount_rupees), 2) AS avg_with_value,
  ROUND(AVG(COALESCE(discount_rupees, 0)), 2) AS avg_per_order,
  COUNT(discount_rupees) AS counted,
  COUNT(*) AS all_rows
FROM shop_a_orders;
```

**Output**

```
+----------------+---------------+---------+----------+
| avg_with_value | avg_per_order | counted | all_rows |
+----------------+---------------+---------+----------+
| 92.5           | 46.25         | 60      | 120      |
+----------------+---------------+---------+----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `AVG(discount_rupees)` ignores the 60 NULLs.
- **Line 2** `COALESCE(discount_rupees, 0)` returns 0 for a NULL, so all 120 rows are averaged.
- **Lines 3–4** `COUNT(column)` counts non-NULL values (60) and `COUNT(*)` counts rows (120), as in Aggregation and GROUP BY.

> <font color='green'>**Result**</font> ₹92.5 per discounted order but ₹46.25 per order. The question "per order" needs the second.

### <font color='green'>Extending it: NULLIF turns an empty string into NULL</font>

> <font color='purple'>**Some orders have an empty coupon code, not a NULL. How do both show as NO CODE?**</font>

> <font color="red">**🎯 Instructor Note**</font> `COALESCE` alone leaves `''` as a blank cell. `NULLIF(coupon_code, '')` returns NULL when the two values are equal, and `COALESCE` then fills it.

```sql
SELECT order_id, coupon_code,
  COALESCE(coupon_code, 'NO CODE') AS coalesce_only,
  COALESCE(NULLIF(coupon_code, ''), 'NO CODE') AS both
FROM shop_a_orders
WHERE order_id IN (2, 5, 10, 12)
ORDER BY order_id;
```

**Output**

```
+----------+-------------+---------------+---------+
| order_id | coupon_code | coalesce_only |  both   |
+----------+-------------+---------------+---------+
| 2        | FEST50      | FEST50        | FEST50  |
| 5        | NULL        | NO CODE       | NO CODE |
| 10       |             |               | NO CODE |
| 12       | NULL        | NO CODE       | NO CODE |
+----------+-------------+---------------+---------+
```

> <font color='green'>**Result**</font> Order 10 has an empty string: `COALESCE` alone shows a blank, while `NULLIF` then `COALESCE` shows NO CODE. Order 5 and 12 are real NULLs, and both columns agree.

```sql
SELECT COALESCE(NULLIF(coupon_code, ''), 'NO CODE') AS coupon,
  COUNT(*) AS orders_n
FROM shop_a_orders
GROUP BY coupon
ORDER BY orders_n DESC, coupon;
```

**Output**

```
+------------+----------+
|   coupon   | orders_n |
+------------+----------+
| NO CODE    | 60       |
| BIG150     | 23       |
| FEST50     | 20       |
| WELCOME100 | 11       |
| FREESHIP   | 6        |
+------------+----------+
```

> <font color='green'>**Result**</font> 60 orders have no code (46 empty plus 14 NULL), which matches the 60 blank discounts. Without `NULLIF` the report would show two separate blank groups.

### <font color='purple'>Quiz 3</font>

**Question:** An order has `discount_rupees` NULL. What does `WHERE discount_rupees <> 50` do with that order?

**Options:**
- A) Keeps it, because NULL is different from 50
- B) Keeps it, because NULL counts as 0
- C) Stops with an error
- D) Leaves it out, because the comparison is unknown

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — "different from 50" needs a known value to compare; NULL is not a known value.
- **B)** Wrong — NULL is not converted to 0 unless you write `COALESCE(discount_rupees, 0)`.
- **C)** Wrong — comparing with NULL is allowed; it simply gives "unknown".
- **D)** Correct — `NULL <> 50` is unknown, and `WHERE` keeps only true rows.

---

## <font color='blue'>Topic 4: Combine, Then Debug</font> `30 min`

> <font color='purple'>**The owner asks for one number: February revenue by category, for categories above ₹10000. Can one query join, filter and aggregate, and how do you know the number is right?**</font>

You have used joins, `WHERE` and aggregates one at a time. One query uses them in the order the database runs them: **FROM** and joins build the rows, **WHERE** filters them, **GROUP BY** groups them, **HAVING** filters groups, and **SELECT** and **ORDER BY** finish.

### <font color='green'>Example: join, filter and aggregate in one query</font>

> <font color='purple'>**Which categories earned at least ₹10000 from February orders?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 4 categories: Kurta, Jeans, Shoes and Bag. Tee, Dupatta and Saree stay below ₹10000.

```sql
SELECT c.category_name,
  SUM(o.qty * p.price_rupees) AS revenue_rs
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
INNER JOIN shop_a_categories AS c ON c.category_id = p.category_id
WHERE o.order_date < '2026-03-01'
GROUP BY c.category_name
HAVING SUM(o.qty * p.price_rupees) >= 10000
ORDER BY revenue_rs DESC, c.category_name;
```

**Output**

```
+---------------+------------+
| category_name | revenue_rs |
+---------------+------------+
| Kurta         | 30089      |
| Jeans         | 19429      |
| Shoes         | 12985      |
| Bag           | 11691      |
+---------------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3–5** `FROM` and two `INNER JOIN`s bring quantity, price and category name onto one row (Joins: Combining Multiple Tables).
- **Line 6** `WHERE` keeps orders before 1 March, so only February rows reach the grouping.
- **Lines 7–8** `GROUP BY` makes one group per category, and `HAVING` keeps groups of at least ₹10000.
- **Lines 1–2** `qty * price_rupees` is the line total; `SUM` adds it per category.

> <font color='green'>**Result**</font> Kurta ₹30089, Jeans ₹19429, Shoes ₹12985 and Bag ₹11691 qualify. One query holds the join, the filter and the aggregate.

### <font color='green'>Extending it: a control total to test against</font>

> <font color='purple'>**What is February revenue in total, without grouping?**</font>

> <font color="red">**🎯 Instructor Note**</font> This simpler query is the control. The analyst reported ₹60918 for the same question.

```sql
SELECT SUM(o.qty * p.price_rupees) AS feb_revenue
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p
  ON p.product_id = o.product_id
WHERE o.order_date >= '2026-02-01'
  AND o.order_date < '2026-03-01';
```

**Output**

```
+-------------+
| feb_revenue |
+-------------+
| 90890       |
+-------------+
```

> <font color='green'>**Result**</font> ₹90890. Any other query for February revenue must land on this number. A query that runs is not proof that it is right; a control total is.

### <font color='green'>Extending it: wrong column</font>

> <font color='purple'>**The report said ₹60918. Which column is wrong?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to compare the `SUM` expression with the Example. The analyst forgot `qty`.

```sql
SELECT SUM(p.price_rupees) AS feb_revenue
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p
  ON p.product_id = o.product_id
WHERE o.order_date >= '2026-02-01'
  AND o.order_date < '2026-03-01';
```

**Output**

```
+-------------+
| feb_revenue |
+-------------+
| 60918       |
+-------------+
```

> <font color='green'>**Result**</font> ₹60918, ₹29972 short. `SUM(p.price_rupees)` counts every order as one piece. The fix is `SUM(o.qty * p.price_rupees)`, which gives ₹90890.

### <font color='green'>Extending it: wrong filter</font>

> <font color='purple'>**The date test says `< '2026-02-28'`. What does it miss?**</font>

> <font color="red">**🎯 Instructor Note**</font> The control total has 79 orders in February. Ask which day the filter leaves out.

```sql
SELECT SUM(o.qty * p.price_rupees) AS feb_revenue
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p
  ON p.product_id = o.product_id
WHERE o.order_date >= '2026-02-01'
  AND o.order_date < '2026-02-28';
```

**Output**

```
+-------------+
| feb_revenue |
+-------------+
| 87695       |
+-------------+
```

> <font color='green'>**Result**</font> ₹87695, ₹3195 short. `< '2026-02-28'` leaves out 28 February itself. Changing it to `< '2026-03-01'` brings back ₹90890.

<p align="center"><img src="images/05_february_revenue_wrong_vs_control.png" alt="Bar chart of February revenue: 90890 control total, 60918 with the wrong column and 87695 with the wrong date filter" width="900"></p>

### <font color='green'>Extending it: wrong aggregate</font>

> <font color='purple'>**What if the query uses AVG instead of SUM?**</font>

> <font color="red">**🎯 Instructor Note**</font> A plausible-looking number is the dangerous kind. Ask learners which question `AVG` answers.

```sql
SELECT ROUND(AVG(o.qty * p.price_rupees), 1) AS feb_revenue
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p
  ON p.product_id = o.product_id
WHERE o.order_date >= '2026-02-01'
  AND o.order_date < '2026-03-01';
```

**Output**

```
+-------------+
| feb_revenue |
+-------------+
| 1150.5      |
+-------------+
```

> <font color='#b45309'>**Common mistake**</font> ₹1150.5 is a real number, but it is the average order value, not revenue. Match the aggregate to the question: `SUM` for a total, `AVG` for a typical order, `COUNT` for how many.

### <font color='purple'>Quiz 4</font>

**Question:** A query for February revenue returns ₹60918 and the control total is ₹90890. The query uses `SUM(p.price_rupees)`. Which change fixes it?

**Options:**
- A) Change `SUM` to `COUNT`
- B) Change `p.price_rupees` to `o.qty * p.price_rupees`
- C) Change `INNER JOIN` to `LEFT JOIN`
- D) Add `DISTINCT` inside `SUM`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — `COUNT` returns a number of rows (79), not rupees.
- **B)** Correct — the revenue of an order is quantity times price, and the query ignored `qty`.
- **C)** Wrong — a LEFT JOIN would add the unmatched orders, but their line total is NULL, so nothing is added.
- **D)** Wrong — `DISTINCT` throws away repeated prices and makes the total smaller still.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Back to the Monday report: five lines ran cleanly and five were wrong. Each topic explains part of the gap.

> <font color='purple'>**1. How do you keep products above the shop average, and how do you average a count?**</font>

A bracketed subquery in `WHERE` gave 14 products above ₹798.7, and a derived table averaged 26 product counts to 4.6 (Topic 1).

> <font color='purple'>**2. How do you label a price, and why did Cotton Kurta Red show Mid?**</font>

`CASE WHEN` checks tests top to bottom, so `< 500` has to come first, and an `ELSE` catches the rest (Topic 2).

> <font color='purple'>**3. How do blanks and the owner's other questions show up in one report?**</font>

One query uses a subquery in `WHERE` (Topic 1), a `CASE` band (Topic 2), and `NULLIF` with `COALESCE` for the coupon label (Topic 3), over a join, a filter and an aggregate (Topic 4):

```sql
SELECT CASE WHEN p.price_rupees >= 1000 THEN 'Premium' ELSE 'Regular' END AS band,
  COALESCE(NULLIF(o.coupon_code, ''), 'NO CODE') AS coupon,
  SUM(o.qty * p.price_rupees) AS revenue_rs
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
WHERE o.order_date < '2026-03-01'
  AND p.price_rupees > (SELECT AVG(price_rupees) FROM shop_a_catalog)
GROUP BY band, coupon
ORDER BY band, revenue_rs DESC, coupon;
```

**Output**

```
+---------+------------+------------+
|  band   |   coupon   | revenue_rs |
+---------+------------+------------+
| Premium | BIG150     | 11592      |
| Premium | NO CODE    | 6396       |
| Premium | FEST50     | 5796       |
| Regular | NO CODE    | 24372      |
| Regular | BIG150     | 8490       |
| Regular | FEST50     | 3396       |
| Regular | FREESHIP   | 2497       |
| Regular | WELCOME100 | 899        |
+---------+------------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 7** The subquery in `WHERE` keeps only products above the shop average (Topic 1).
- **Line 1** `CASE` splits those products into Premium and Regular (Topic 2).
- **Line 2** `NULLIF` then `COALESCE` gives the 60 blank codes one label, NO CODE (Topic 3).
- **Lines 3–6 and 8** The joined rows are filtered to February and summed per group (Topic 4).

> <font color='purple'>**4. How do we know this report is right?**</font>

Add the revenue column: $23784 + 39654 = 63438$. A separate control query with the same joins and the same two filters, but no `CASE` or `GROUP BY`, also returns ₹63438.

<p align="center"><img src="images/06_wrong_vs_right_monday_report.png" alt="Bar charts of five Monday report lines, the wrong value against the right value for February revenue, discount, never-ordered buyers and discount rows" width="900"></p>

### <font color='green'>Outcome</font>

| Report line | Analyst's query | Fixed query | What fixed it |
|:--|:-:|:-:|:--|
| February revenue | ₹60918 | ₹90890 | `SUM(o.qty * p.price_rupees)` and `< '2026-03-01'` |
| Average discount per order | ₹92.5 | ₹46.25 | `COALESCE(discount_rupees, 0)` |
| Buyers who never ordered | 0 | 5 | `IS NOT NULL` inside the `NOT IN` list |
| Orders with a discount other than ₹50 | 40 | 100 | `OR discount_rupees IS NULL` |
| Price band of Cotton Kurta Red | Mid | Budget | Narrowest `WHEN` first, plus `ELSE` |

> <font color='green'>**Therefore,**</font> Filter with a bracketed subquery, label with CASE, test blanks with `IS NULL` and fill them with `COALESCE` and `NULLIF`. Join, filter and aggregate in one query, and check the answer against a control total, because a query that runs can still be wrong.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: `WHERE discount_rupees = NULL` returns 0 rows, not 60 or 120.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Subquery in WHERE | A bracketed query returns a value or a list, and the outer `WHERE` compares with it: `price_rupees > (SELECT AVG(price_rupees) …)` |
| Derived table in FROM | A bracketed query with a nickname acts as a table; use it to take an aggregate of an aggregate |
| CASE expression | `WHEN` tests run top to bottom and the first true one wins; add `ELSE` so no row is NULL by accident |
| Comparison with NULL | `= NULL`, `<> 50` and `NOT IN` with a NULL give unknown, so rows disappear; use `IS NULL` |
| COALESCE and NULLIF | `COALESCE` replaces NULL with a value; `NULLIF(x, '')` turns an empty string into NULL |
| Join, filter and aggregate | One query: join to bring columns, `WHERE` for rows, `GROUP BY` and `HAVING` for groups |
| Debug a wrong answer | Compare with a control total, then check the column, the filter and the aggregate in turn |
| **Practical value** | Reports that run are also right: blanks are counted on purpose and every total is checked before it is sent |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
