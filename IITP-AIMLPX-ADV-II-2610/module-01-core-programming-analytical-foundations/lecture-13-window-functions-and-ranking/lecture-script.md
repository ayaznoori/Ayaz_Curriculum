# <font color='#1d4ed8'>Lecture Script: Window Functions and Ranking</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Keep the rows, add the total | Explain what the OVER clause gives that GROUP BY cannot<br>Compute an aggregate alongside each detail row using a window function | 30 |
| 2 | Rank rows inside a group | Apply ROW_NUMBER, RANK and DENSE_RANK to rank rows within a partition | 24 |
| 3 | Ties and the top sellers | Compare ROW_NUMBER, RANK and DENSE_RANK on tied values<br>Retrieve the top N rows per group using a ranked subquery | 32 |
| 4 | Find the missing PARTITION BY | Debug a window query returning wrong totals because PARTITION BY is missing | 24 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 sets the idea, so let learners compare the GROUP BY result and the OVER result side by side. Topic 3 carries the most new syntax; take time on the tied rows.
> In Topic 4, ask learners to spot the wrong total before you show the fix.

---

## <font color='blue'>Scenario</font>

A **Nykaa-style** fashion app asks Seller A's **SHOP-A** analyst for a "best sellers by category" page. This is the conversation on Wednesday:

> **Owner:** I want each product with its category total, and the top 2 products in every category.
>
> **Analyst:** The report runs. The category total is the same number on every row, and only one product has rank 1.
>
> **Owner:** And Kurta has two products tied for second place. Why is only one of them on the page?

The sales table is invented for teaching: 24 products with units sold and revenue, summed from the 120 orders you already know.

> <font color="red">**🎯 Instructor Note**</font> Nykaa is only the setting; do not claim it uses this data. Use **SQLite** (3.25 or later) or **MySQL Workbench** (MySQL 8.0 or later); load `data/shop_a_windows.sql` first.
> Treat **today** in chat as **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Seller A's analyst built the best-sellers report with queries that ran cleanly. The category total showed 173 on every row, so each share looked tiny: Cotton Kurta Red showed 20.8% instead of 50.7%. All 24 products were ranked in one list, so only one product held rank 1. The "top 2 per category" list kept 12 rows, and a Kurta product tied for second place quietly disappeared. The owner almost cut the stock of a product that is a joint second-best seller.

> <font color='purple'>**How do you show each row next to its group's total, rank rows inside each group, handle tied values, and keep the top rows of every group?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Kurta units sold are 36, 12, 12, 5. Under RANK, what rank does the product with 5 units get: 3, 4 or 5?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

In Aggregation and GROUP BY you collapsed rows into one row per group. In Subqueries Contd and CASE WHEN you put a query in the `FROM` clause as a derived table. Today you run every query in **SQLite** or **MySQL Workbench**.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `OVER ( )`, `PARTITION BY`, `SUM` as a window function | Put a group total next to every detail row |
| 2 | `ROW_NUMBER()`, `RANK()`, `DENSE_RANK()`, `ORDER BY` inside `OVER` | Number the rows of each group from the best to the worst |
| 3 | Tie behaviour, a ranked derived table, `WHERE rank <= N` | Keep the top N rows of every group |
| 4 | `PARTITION BY` check against a `GROUP BY` total | Catch a window total that ignores the groups |

Load the tables once: open `data/shop_a_windows.sql` in your tool and execute it.

| Table | Rows | Columns | Note |
|:--|:-:|:--|:--|
| `shop_a_product_sales` | 24 | `product_id`, `title`, `category_name`, `units_sold`, `revenue_rs` | New: orders, catalog and categories summed per product, saved as one table |
| `shop_a_orders` | 120 | `order_id`, `shop_code`, `product_id`, `buyer_id`, `qty`, `order_date`, `coupon_code`, `discount_rupees` | Source of the units; same as the last session |
| `shop_a_catalog`, `shop_a_categories`, `shop_a_buyers` | 30, 8, 36 | as before | Loaded for reference |

> <font color="red">**🎯 Instructor Note**</font> `shop_a_product_sales` has no never-sold products and no retired product ids, so its 173 units and ₹124498 match the INNER JOIN total from Self and Cross Joins with Subqueries.
> Run `SELECT sqlite_version();` first: window functions need SQLite 3.25 or later.

---

## <font color='blue'>How: Walking Through the Best-Sellers Page</font>

```mermaid
flowchart LR
    A["Topic 1<br>OVER keeps rows,<br>adds the total"] --> B["Topic 2<br>ROW_NUMBER, RANK,<br>DENSE_RANK"]
    B --> C["Topic 3<br>Ties and<br>top N per group"]
    C --> D["Topic 4<br>Missing<br>PARTITION BY"]
    D --> E["Closing<br>Best sellers<br>the owner can use"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Keep the Rows, Add the Total</font> `30 min`

> <font color='purple'>**GROUP BY gave one row per category and hid the products. How do you keep every product row and still show the category total beside it?**</font>

In Aggregation and GROUP BY, `GROUP BY` collapsed many rows into one row per group. A **window function** computes an aggregate over a group of rows, but keeps every row. The `OVER` clause says which rows belong to the window, and `PARTITION BY` splits them into groups.

### <font color='green'>Example: GROUP BY first</font>

> <font color='purple'>**What are the units sold per category?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 7 rows, one per category, and no product names. Tee, Dupatta and Shoes tie at 19 units, so the query needs `category_name` as a tie-breaker.

```sql
SELECT category_name,
  SUM(units_sold) AS category_units
FROM shop_a_product_sales
GROUP BY category_name
ORDER BY category_units DESC, category_name;
```

**Output**

```
+---------------+----------------+
| category_name | category_units |
+---------------+----------------+
| Kurta         | 71             |
| Jeans         | 30             |
| Dupatta       | 19             |
| Shoes         | 19             |
| Tee           | 19             |
| Bag           | 9              |
| Saree         | 6              |
+---------------+----------------+
```

> <font color='green'>**Result**</font> Seven rows and 173 units in all. The product rows are gone: you cannot see which product sold the 19 Tee units.

### <font color='green'>Example: the same total with OVER</font>

> <font color='purple'>**Can Tee and Jeans products keep their own rows and also show their category total?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 7 rows (4 Tee products and 3 Jeans products). The category total repeats on each row: 19 for Tee and 30 for Jeans.

```sql
SELECT category_name, title, units_sold,
  SUM(units_sold) OVER (PARTITION BY category_name)
    AS category_units
FROM shop_a_product_sales
WHERE category_name IN ('Tee', 'Jeans')
ORDER BY category_name, units_sold DESC, product_id;
```

**Output**

```
+---------------+----------------------+------------+----------------+
| category_name |        title         | units_sold | category_units |
+---------------+----------------------+------------+----------------+
| Jeans         | Slim Fit Jeans Blue  | 21         | 30             |
| Jeans         | Straight Jeans Black | 5          | 30             |
| Jeans         | Denim Jeans Grey     | 4          | 30             |
| Tee           | Round Neck Tee White | 12         | 19             |
| Tee           | Graphic Tee Black    | 3          | 19             |
| Tee           | Polo T-Shirt Green   | 2          | 19             |
| Tee           | Striped Tee Navy     | 2          | 19             |
+---------------+----------------------+------------+----------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `SUM(units_sold)` is the same function as before, but followed by `OVER`, so it does not collapse rows.
- **Line 2** `OVER (PARTITION BY category_name)` splits the rows into one window per category. Each row sees the total of its own window.
- **Lines 5–6** `WHERE` keeps two categories, and `ORDER BY` lists each category's products from best to worst.

> <font color='green'>**Result**</font> All 7 product rows stay, and each carries its category total: 19 for Tee, 30 for Jeans. These match the GROUP BY totals above.

<p align="center"><img src="images/01_group_by_versus_over.png" alt="Two bar charts: GROUP BY gives 7 category totals, while OVER keeps all 8 Kurta product rows and shows the Kurta total of 71 on each" width="900"></p>

### <font color='green'>Extending it: each row as a share of its group</font>

> <font color='purple'>**What share of the Kurta category does each Kurta product hold?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to predict Cotton Kurta Red's share: 36 of 71 is about half. This division is only possible because the detail row and the total sit on one row.

```sql
SELECT title, units_sold,
  SUM(units_sold) OVER (PARTITION BY category_name)
    AS category_units,
  ROUND(100.0 * units_sold /
    SUM(units_sold) OVER (PARTITION BY category_name), 1)
    AS pct_of_category
FROM shop_a_product_sales
WHERE category_name = 'Kurta'
ORDER BY units_sold DESC, product_id;
```

**Output**

```
+-----------------------+------------+----------------+-----------------+
|         title         | units_sold | category_units | pct_of_category |
+-----------------------+------------+----------------+-----------------+
| Cotton Kurta Red      | 36         | 71             | 50.7            |
| Linen Kurta Blue      | 12         | 71             | 16.9            |
| Festival Kurta Green  | 12         | 71             | 16.9            |
| Festival Kurta Orange | 5          | 71             | 7.0             |
| Printed Kurti Yellow  | 2          | 71             | 2.8             |
| Linen Kurta Beige     | 2          | 71             | 2.8             |
| Straight Kurta Black  | 1          | 71             | 1.4             |
| Cotton Kurta White    | 1          | 71             | 1.4             |
+-----------------------+------------+----------------+-----------------+
```

> <font color='green'>**Result**</font> Cotton Kurta Red holds 50.7% of the 71 Kurta units, and the eight shares add up to 100%. With GROUP BY alone you would need a second query and a join to get this.

### <font color='green'>Extending it: an empty OVER treats all rows as one group</font>

> <font color='purple'>**What does the total look like with no PARTITION BY?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners what the total will be. The rows that reach the window are only Tee and Jeans, so the total is 19 + 30 = 49, not 173.

```sql
SELECT category_name, title, units_sold,
  SUM(units_sold) OVER () AS shown_units
FROM shop_a_product_sales
WHERE category_name IN ('Tee', 'Jeans')
ORDER BY category_name, units_sold DESC, product_id;
```

**Output**

```
+---------------+----------------------+------------+-------------+
| category_name |        title         | units_sold | shown_units |
+---------------+----------------------+------------+-------------+
| Jeans         | Slim Fit Jeans Blue  | 21         | 49          |
| Jeans         | Straight Jeans Black | 5          | 49          |
| Jeans         | Denim Jeans Grey     | 4          | 49          |
| Tee           | Round Neck Tee White | 12         | 49          |
| Tee           | Graphic Tee Black    | 3          | 49          |
| Tee           | Polo T-Shirt Green   | 2          | 49          |
| Tee           | Striped Tee Navy     | 2          | 49          |
+---------------+----------------------+------------+-------------+
```

> <font color='green'>**Result**</font> `OVER ()` makes every row that survives `WHERE` one big window, so each row shows 49. Window functions run after `WHERE`, so the filtered-out categories are not counted.

### <font color='green'>Extending it: a window function cannot sit in WHERE</font>

> <font color='purple'>**Can you keep only the products above their category average by writing the window function in WHERE?**</font>

> <font color="red">**🎯 Instructor Note**</font> SQLite prints the message below; MySQL Workbench shows Error Code 3593, "You cannot use the window function 'avg' in this context."

```sql
SELECT title, units_sold
FROM shop_a_product_sales
WHERE units_sold >
  AVG(units_sold) OVER (PARTITION BY category_name);
```

**Output**

```
Parse error near line 1: misuse of window function AVG()
  ld FROM shop_a_product_sales WHERE units_sold >   AVG(units_sold) OVER (PARTIT
                                      error here ---^
```

> <font color='#b45309'>**Common mistake**</font> `WHERE` runs before the window is computed, so it cannot use a window result. To filter on a window column, compute it first in a bracketed query, then filter in the outer query.

### <font color='purple'>Quiz 1</font>

**Question:** What does `SUM(units_sold) OVER (PARTITION BY category_name)` give that `GROUP BY category_name` cannot?

**Options:**
- A) A total that ignores the category
- B) One row per category instead of one row per product
- C) A faster query, because the rows are sorted first
- D) The category total on every product row, with the product rows kept

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — `PARTITION BY category_name` makes the total depend on the category.
- **B)** Wrong — that is what `GROUP BY` does; the window function keeps every row.
- **C)** Wrong — a window function does not change speed; it changes the shape of the result.
- **D)** Correct — each product row stays, and the group total is repeated beside it.

---

## <font color='blue'>Topic 2: Rank Rows Inside a Group</font> `24 min`

> <font color='purple'>**The owner wants the best product in every category, not one list for the whole shop. How do you number the rows of each category from best to worst?**</font>

Ranking functions are window functions. `OVER (PARTITION BY … ORDER BY …)` gives each row a position inside its group. `ROW_NUMBER()` counts 1, 2, 3 without gaps. `RANK()` and `DENSE_RANK()` also give 1, 2, 3, and they differ from `ROW_NUMBER()` only when two rows tie.

### <font color='green'>Example: three ranking functions on revenue</font>

> <font color='purple'>**How are the Tee and Jeans products ranked by revenue inside their own category?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> No two products in a category share a revenue figure, so the three columns agree. Common wrong guess: they already differ.

```sql
SELECT category_name, title, revenue_rs,
  ROW_NUMBER() OVER (PARTITION BY category_name ORDER BY revenue_rs DESC) AS row_no,
  RANK() OVER (PARTITION BY category_name ORDER BY revenue_rs DESC) AS rank_no,
  DENSE_RANK() OVER (PARTITION BY category_name ORDER BY revenue_rs DESC) AS dense_no
FROM shop_a_product_sales
WHERE category_name IN ('Tee', 'Jeans')
ORDER BY category_name, row_no;
```

**Output**

```
+---------------+----------------------+------------+--------+---------+----------+
| category_name |        title         | revenue_rs | row_no | rank_no | dense_no |
+---------------+----------------------+------------+--------+---------+----------+
| Jeans         | Slim Fit Jeans Blue  | 18879      | 1      | 1       | 1        |
| Jeans         | Straight Jeans Black | 4745       | 2      | 2       | 2        |
| Jeans         | Denim Jeans Grey     | 3996       | 3      | 3       | 3        |
| Tee           | Round Neck Tee White | 3588       | 1      | 1       | 1        |
| Tee           | Graphic Tee Black    | 1047       | 2      | 2       | 2        |
| Tee           | Polo T-Shirt Green   | 898        | 3      | 3       | 3        |
| Tee           | Striped Tee Navy     | 758        | 4      | 4       | 4        |
+---------------+----------------------+------------+--------+---------+----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–4** The three functions take no argument; the brackets stay empty. All three use the same window.
- **Lines 2–4** `PARTITION BY category_name` restarts the numbering in each category.
- **Lines 2–4** `ORDER BY revenue_rs DESC` inside `OVER` decides who is first: the highest revenue.
- **Line 7** The final `ORDER BY` only sorts the printed rows; it does not change the ranks.

> <font color='green'>**Result**</font> Slim Fit Jeans Blue (₹18879) is first in Jeans and Round Neck Tee White (₹3588) is first in Tee. With no ties, all three functions give the same number.

### <font color='green'>Extending it: with and without PARTITION BY</font>

> <font color='purple'>**What changes if the rank covers all 7 rows together?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask who gets rank 1 in each version. In the second column only one product holds rank 1, which is the analyst's mistake.

```sql
SELECT category_name, title, revenue_rs,
  RANK() OVER (PARTITION BY category_name
               ORDER BY revenue_rs DESC) AS rank_in_category,
  RANK() OVER (ORDER BY revenue_rs DESC) AS rank_in_result
FROM shop_a_product_sales
WHERE category_name IN ('Tee', 'Jeans')
ORDER BY category_name, rank_in_category;
```

**Output**

```
+---------------+----------------------+------------+------------------+----------------+
| category_name |        title         | revenue_rs | rank_in_category | rank_in_result |
+---------------+----------------------+------------+------------------+----------------+
| Jeans         | Slim Fit Jeans Blue  | 18879      | 1                | 1              |
| Jeans         | Straight Jeans Black | 4745       | 2                | 2              |
| Jeans         | Denim Jeans Grey     | 3996       | 3                | 3              |
| Tee           | Round Neck Tee White | 3588       | 1                | 4              |
| Tee           | Graphic Tee Black    | 1047       | 2                | 5              |
| Tee           | Polo T-Shirt Green   | 898        | 3                | 6              |
| Tee           | Striped Tee Navy     | 758        | 4                | 7              |
+---------------+----------------------+------------+------------------+----------------+
```

> <font color='green'>**Result**</font> `rank_in_category` restarts at 1 for Tee and for Jeans. `rank_in_result` runs 1 to 7 across both, so Round Neck Tee White drops to 4.

<p align="center"><img src="images/02_rank_in_category_versus_result.png" alt="Horizontal bar chart of revenue for 7 Tee and Jeans products with rank in category and rank in result written beside each bar" width="900"></p>

### <font color='green'>Extending it: the direction of ORDER BY</font>

> <font color='purple'>**Which product earns the least in each category?**</font>

> <font color="red">**🎯 Instructor Note**</font> `ORDER BY revenue_rs` without `DESC` sorts low to high, so rank 1 is the smallest. Ask learners which two products they expect first.

```sql
SELECT category_name, title, revenue_rs,
  ROW_NUMBER() OVER (PARTITION BY category_name
                     ORDER BY revenue_rs) AS weakest_first
FROM shop_a_product_sales
WHERE category_name IN ('Tee', 'Jeans')
ORDER BY category_name, weakest_first;
```

**Output**

```
+---------------+----------------------+------------+---------------+
| category_name |        title         | revenue_rs | weakest_first |
+---------------+----------------------+------------+---------------+
| Jeans         | Denim Jeans Grey     | 3996       | 1             |
| Jeans         | Straight Jeans Black | 4745       | 2             |
| Jeans         | Slim Fit Jeans Blue  | 18879      | 3             |
| Tee           | Striped Tee Navy     | 758        | 1             |
| Tee           | Polo T-Shirt Green   | 898        | 2             |
| Tee           | Graphic Tee Black    | 1047       | 3             |
| Tee           | Round Neck Tee White | 3588       | 4             |
+---------------+----------------------+------------+---------------+
```

> <font color='green'>**Result**</font> Striped Tee Navy (₹758) is the weakest Tee and Denim Jeans Grey (₹3996) the weakest Jeans. The direction inside `OVER` decides who is number 1.

### <font color='purple'>Quiz 2</font>

**Question:** Which `OVER` clause numbers the products of each category from highest to lowest `revenue_rs`, restarting at 1 in every category?

**Options:**
- A) `OVER (ORDER BY revenue_rs DESC)`
- B) `OVER (PARTITION BY category_name)`
- C) `OVER (PARTITION BY category_name ORDER BY revenue_rs DESC)`
- D) `OVER (PARTITION BY revenue_rs ORDER BY category_name)`

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — with no `PARTITION BY` there is one window, so the numbering never restarts.
- **B)** Wrong — it has groups but no order, so nothing says who is first.
- **C)** Correct — `PARTITION BY` restarts the count per category, and `ORDER BY … DESC` puts the highest revenue first.
- **D)** Wrong — it partitions by revenue and orders by name, which is the reverse of what is needed.

---

## <font color='blue'>Topic 3: Ties and the Top Sellers</font> `32 min`

> <font color='purple'>**Two Kurta products sold exactly 12 units. What rank does each get, and what rank comes next?**</font>

Revenue had no ties, so the three functions agreed. Units sold do have ties. The three functions treat tied rows differently:

| Function | Tied rows | The row after the tie |
|:--|:--|:--|
| `ROW_NUMBER()` | Different numbers; the order inside the tie is arbitrary unless you add a tie-breaker | Next number, no gap |
| `RANK()` | Same number | Skips: 1, 2, 2, 4 |
| `DENSE_RANK()` | Same number | No skip: 1, 2, 2, 3 |

### <font color='green'>Example: the three functions on tied units</font>

> <font color='purple'>**How do the Kurta products rank by units sold?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Linen Kurta Blue and Festival Kurta Green both sold 12. Ask for the rank of the 5-unit product under each function. Poll answer: RANK gives 4, DENSE_RANK gives 3.

```sql
SELECT title, units_sold,
  ROW_NUMBER() OVER (PARTITION BY category_name
                     ORDER BY units_sold DESC, product_id) AS row_no,
  RANK() OVER (PARTITION BY category_name
               ORDER BY units_sold DESC) AS rank_no,
  DENSE_RANK() OVER (PARTITION BY category_name
                     ORDER BY units_sold DESC) AS dense_no
FROM shop_a_product_sales
WHERE category_name = 'Kurta'
ORDER BY row_no;
```

**Output**

```
+-----------------------+------------+--------+---------+----------+
|         title         | units_sold | row_no | rank_no | dense_no |
+-----------------------+------------+--------+---------+----------+
| Cotton Kurta Red      | 36         | 1      | 1       | 1        |
| Linen Kurta Blue      | 12         | 2      | 2       | 2        |
| Festival Kurta Green  | 12         | 3      | 2       | 2        |
| Festival Kurta Orange | 5          | 4      | 4       | 3        |
| Printed Kurti Yellow  | 2          | 5      | 5       | 4        |
| Linen Kurta Beige     | 2          | 6      | 5       | 4        |
| Straight Kurta Black  | 1          | 7      | 7       | 5        |
| Cotton Kurta White    | 1          | 8      | 7       | 5        |
+-----------------------+------------+--------+---------+----------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–3** `ROW_NUMBER` has `product_id` after `units_sold`, so a tie is broken the same way every run.
- **Lines 4–5** `RANK` orders by `units_sold` only, so tied rows share a number.
- **Lines 6–7** `DENSE_RANK` does the same and does not skip a number after the tie.
- **Line 10** The final `ORDER BY row_no` prints the rows in the same order every time.

> <font color='green'>**Result**</font> The two 12-unit products get rows 2 and 3, but both are rank 2. The 5-unit product is rank 4 under `RANK` and rank 3 under `DENSE_RANK`. Units 2 and 2, and 1 and 1, tie again further down.

<p align="center"><img src="images/03_kurta_ties_three_rank_functions.png" alt="Bar chart of 8 Kurta products by units sold with ROW_NUMBER, RANK and DENSE_RANK values written under each bar; the 12-unit tie has rank 2 twice" width="900"></p>

### <font color='green'>Extending it: top 2 per category with ROW_NUMBER</font>

> <font color='purple'>**How do you keep only the best 2 products of every category?**</font>

> <font color="red">**🎯 Instructor Note**</font> Remind learners of Topic 1: `WHERE` cannot use a window column. The window runs inside a derived table, and the outer `WHERE` filters it. Expect 12 rows.

```sql
SELECT category_name, title, units_sold, rn
FROM (SELECT category_name, title, units_sold,
        ROW_NUMBER() OVER (PARTITION BY category_name
          ORDER BY units_sold DESC, product_id) AS rn
      FROM shop_a_product_sales) AS ranked
WHERE rn <= 2
ORDER BY category_name, rn;
```

**Output**

```
+---------------+------------------------+------------+----+
| category_name |         title          | units_sold | rn |
+---------------+------------------------+------------+----+
| Bag           | Canvas Backpack Navy   | 9          | 1  |
| Dupatta       | Silk Dupatta Gold      | 13         | 1  |
| Dupatta       | Cotton Dupatta Pink    | 3          | 2  |
| Jeans         | Slim Fit Jeans Blue    | 21         | 1  |
| Jeans         | Straight Jeans Black   | 5          | 2  |
| Kurta         | Cotton Kurta Red       | 36         | 1  |
| Kurta         | Linen Kurta Blue       | 12         | 2  |
| Saree         | Zari Silk Saree Maroon | 6          | 1  |
| Shoes         | Casual Sneakers Black  | 16         | 1  |
| Shoes         | Running Shoes White    | 2          | 2  |
| Tee           | Round Neck Tee White   | 12         | 1  |
| Tee           | Graphic Tee Black      | 3          | 2  |
+---------------+------------------------+------------+----+
```

> <font color='green'>**Result**</font> 12 rows: two per category, and one each for Saree and Bag, which have only one product. Festival Kurta Green, tied with Linen Kurta Blue at 12 units, is missing.

### <font color='green'>Extending it: the same top 2 with RANK</font>

> <font color='purple'>**What changes if the rank is RANK instead of ROW_NUMBER?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to guess the row count. Expect 13: the tied Kurta product returns.

```sql
SELECT category_name, title, units_sold, rnk
FROM (SELECT category_name, title, units_sold,
        RANK() OVER (PARTITION BY category_name
          ORDER BY units_sold DESC) AS rnk
      FROM shop_a_product_sales) AS ranked
WHERE rnk <= 2
ORDER BY category_name, rnk, title;
```

**Output**

```
+---------------+------------------------+------------+-----+
| category_name |         title          | units_sold | rnk |
+---------------+------------------------+------------+-----+
| Bag           | Canvas Backpack Navy   | 9          | 1   |
| Dupatta       | Silk Dupatta Gold      | 13         | 1   |
| Dupatta       | Cotton Dupatta Pink    | 3          | 2   |
| Jeans         | Slim Fit Jeans Blue    | 21         | 1   |
| Jeans         | Straight Jeans Black   | 5          | 2   |
| Kurta         | Cotton Kurta Red       | 36         | 1   |
| Kurta         | Festival Kurta Green   | 12         | 2   |
| Kurta         | Linen Kurta Blue       | 12         | 2   |
| Saree         | Zari Silk Saree Maroon | 6          | 1   |
| Shoes         | Casual Sneakers Black  | 16         | 1   |
| Shoes         | Running Shoes White    | 2          | 2   |
| Tee           | Round Neck Tee White   | 12         | 1   |
| Tee           | Graphic Tee Black      | 3          | 2   |
+---------------+------------------------+------------+-----+
```

> <font color='green'>**Result**</font> 13 rows. Both 12-unit Kurta products have rank 2, so both stay. `ROW_NUMBER` cuts at exactly N rows; `RANK` keeps every row tied at or above the cut.

### <font color='green'>Extending it: how many rows for the top 3?</font>

> <font color='purple'>**How many rows does each function keep for the top 3 of every category?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: 17, 18 or 19? The answer is all three, one for each function.

```sql
SELECT SUM(rn <= 3) AS by_row_number,
  SUM(rk <= 3) AS by_rank,
  SUM(dr <= 3) AS by_dense_rank
FROM (SELECT
  ROW_NUMBER() OVER (PARTITION BY category_name ORDER BY units_sold DESC, product_id) AS rn,
  RANK() OVER (PARTITION BY category_name ORDER BY units_sold DESC) AS rk,
  DENSE_RANK() OVER (PARTITION BY category_name ORDER BY units_sold DESC) AS dr
  FROM shop_a_product_sales) AS ranked;
```

**Output**

```
+---------------+---------+---------------+
| by_row_number | by_rank | by_dense_rank |
+---------------+---------+---------------+
| 17            | 18      | 19            |
+---------------+---------+---------------+
```

> <font color='green'>**Result**</font> 17, 18 and 19 rows. `ROW_NUMBER` gives exactly 3 per category (Saree and Bag have fewer products). `RANK` also keeps the 4th Tee product tied for third. `DENSE_RANK` adds the 4th Kurta product too, because ranks 1, 2, 2 and 3 are all at or under 3.

<p align="center"><img src="images/04_top_3_rows_by_function.png" alt="Bar chart of rows kept for the top 3 of every category: 17 with ROW_NUMBER, 18 with RANK and 19 with DENSE_RANK" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Four products sold 36, 12, 12 and 5 units. Which function gives the 5-unit product the rank 3 and keeps the two 12-unit products at rank 2?

**Options:**
- A) `ROW_NUMBER()`
- B) `DENSE_RANK()`
- C) `RANK()`
- D) None; the tied products always get different ranks

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — `ROW_NUMBER` would number the four rows 1, 2, 3, 4, so the tied products are not both rank 2.
- **B)** Correct — `DENSE_RANK` gives 1, 2, 2, 3, with no skipped number after the tie.
- **C)** Wrong — `RANK` gives 1, 2, 2, 4; it skips 3.
- **D)** Wrong — `RANK` and `DENSE_RANK` give tied rows the same rank; only `ROW_NUMBER` separates them.

---

## <font color='blue'>Topic 4: Find the Missing PARTITION BY</font> `24 min`

> <font color='purple'>**The analyst's category total was the same on every row. What did her window function forget to say?**</font>

You have met a `GROUP BY` total as a control. A window total with the right `PARTITION BY` must match it: 19 for Tee and 30 for Jeans. When the window has no `PARTITION BY`, or the wrong one, the query still runs and gives wrong totals.

### <font color='green'>Example: the analyst's query</font>

> <font color='purple'>**What does the category total show when PARTITION BY is missing?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Ask learners to compare with 19 and 30. Expect 49 on every row and shares near 24.5% for Round Neck Tee White (12 of 49).

```sql
SELECT category_name, title, units_sold,
  SUM(units_sold) OVER () AS category_units,
  ROUND(100.0 * units_sold / SUM(units_sold) OVER (), 1)
    AS pct_of_category
FROM shop_a_product_sales
WHERE category_name IN ('Tee', 'Jeans')
ORDER BY category_name, units_sold DESC, product_id;
```

**Output**

```
+---------------+----------------------+------------+----------------+-----------------+
| category_name |        title         | units_sold | category_units | pct_of_category |
+---------------+----------------------+------------+----------------+-----------------+
| Jeans         | Slim Fit Jeans Blue  | 21         | 49             | 42.9            |
| Jeans         | Straight Jeans Black | 5          | 49             | 10.2            |
| Jeans         | Denim Jeans Grey     | 4          | 49             | 8.2             |
| Tee           | Round Neck Tee White | 12         | 49             | 24.5            |
| Tee           | Graphic Tee Black    | 3          | 49             | 6.1             |
| Tee           | Polo T-Shirt Green   | 2          | 49             | 4.1             |
| Tee           | Striped Tee Navy     | 2          | 49             | 4.1             |
+---------------+----------------------+------------+----------------+-----------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `SUM(units_sold) OVER ()` has no `PARTITION BY`, so all 7 rows form one window.
- **Lines 3–4** The share divides each row by 49, so it measures the share of Tee and Jeans together, not of its own category.
- **Line 6** The `WHERE` leaves two categories. With all 24 products the same query would show 173 on every row.

> <font color='green'>**Result**</font> Every row shows 49, not 19 or 30. Round Neck Tee White shows 24.5%, but its true share of Tee is 63.2% ($12 \div 19$). The query ran without an error.

### <font color='green'>Extending it: the fix</font>

> <font color='purple'>**What does the same query give with PARTITION BY category_name?**</font>

> <font color="red">**🎯 Instructor Note**</font> Only the two `OVER` clauses change. Check the new column against the GROUP BY totals from Topic 1.

```sql
SELECT category_name, title, units_sold,
  SUM(units_sold) OVER (PARTITION BY category_name)
    AS category_units,
  ROUND(100.0 * units_sold / SUM(units_sold)
    OVER (PARTITION BY category_name), 1) AS pct_of_category
FROM shop_a_product_sales
WHERE category_name IN ('Tee', 'Jeans')
ORDER BY category_name, units_sold DESC, product_id;
```

**Output**

```
+---------------+----------------------+------------+----------------+-----------------+
| category_name |        title         | units_sold | category_units | pct_of_category |
+---------------+----------------------+------------+----------------+-----------------+
| Jeans         | Slim Fit Jeans Blue  | 21         | 30             | 70.0            |
| Jeans         | Straight Jeans Black | 5          | 30             | 16.7            |
| Jeans         | Denim Jeans Grey     | 4          | 30             | 13.3            |
| Tee           | Round Neck Tee White | 12         | 19             | 63.2            |
| Tee           | Graphic Tee Black    | 3          | 19             | 15.8            |
| Tee           | Polo T-Shirt Green   | 2          | 19             | 10.5            |
| Tee           | Striped Tee Navy     | 2          | 19             | 10.5            |
+---------------+----------------------+------------+----------------+-----------------+
```

> <font color='green'>**Result**</font> 19 for Tee, 30 for Jeans, and the shares inside each category add up to 100%. These match the GROUP BY totals, which is the control.

<p align="center"><img src="images/05_category_total_missing_vs_present_partition.png" alt="Bar chart of category totals for Tee and Jeans: 49 on every row without PARTITION BY, against 19 for Tee and 30 for Jeans with it" width="900"></p>

### <font color='green'>Extending it: the wrong PARTITION BY column</font>

> <font color='purple'>**What if the window is partitioned by title instead of category_name?**</font>

> <font color="red">**🎯 Instructor Note**</font> Each title is its own group of one row. Ask learners what the share must be.

```sql
SELECT category_name, title, units_sold,
  SUM(units_sold) OVER (PARTITION BY title) AS category_units,
  ROUND(100.0 * units_sold /
    SUM(units_sold) OVER (PARTITION BY title), 1) AS pct_of_category
FROM shop_a_product_sales
WHERE category_name = 'Tee'
ORDER BY units_sold DESC, product_id;
```

**Output**

```
+---------------+----------------------+------------+----------------+-----------------+
| category_name |        title         | units_sold | category_units | pct_of_category |
+---------------+----------------------+------------+----------------+-----------------+
| Tee           | Round Neck Tee White | 12         | 12             | 100.0           |
| Tee           | Graphic Tee Black    | 3          | 3              | 100.0           |
| Tee           | Polo T-Shirt Green   | 2          | 2              | 100.0           |
| Tee           | Striped Tee Navy     | 2          | 2              | 100.0           |
+---------------+----------------------+------------+----------------+-----------------+
```

> <font color='#b45309'>**Common mistake**</font> Every product is 100% of itself, and each "category total" equals its own units. `PARTITION BY` must name the column that defines the group you want to compare against. Check one group's total against a GROUP BY total before you trust the report.

### <font color='purple'>Quiz 4</font>

**Question:** A report shows `SUM(units_sold) OVER ()` as the "category total", and every row shows 173. What is the fix?

**Options:**
- A) Add `PARTITION BY category_name` inside the `OVER` brackets
- B) Change `SUM` to `COUNT`
- C) Add `WHERE category_name = 'Tee'` and keep `OVER ()`
- D) Add `DISTINCT` before `units_sold`

**Correct Answer:** A

**Explanation:**
- **A)** Correct — `PARTITION BY category_name` makes one window per category, so each row sees its own category's total.
- **B)** Wrong — `COUNT` returns the number of rows, not units.
- **C)** Wrong — that shows one category's total only for the filtered rows and loses the other categories.
- **D)** Wrong — `DISTINCT` removes repeated values and still leaves one window for all rows.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Back to Wednesday: the owner wanted each product beside its category total and the top 2 of every category. Each topic fixes part of the page.

> <font color='purple'>**1. How do you keep the product rows and show the category total?**</font>

`SUM(units_sold) OVER (PARTITION BY category_name)` keeps every product row and repeats the category total beside it (Topic 1).

> <font color='purple'>**2. How do you rank inside each category, and what happens on ties?**</font>

`PARTITION BY` restarts the rank per category (Topic 2). With ties, `RANK` keeps both Kurta products at rank 2, so the top-2 list has 13 rows, while `ROW_NUMBER` has 12 (Topic 3).

> <font color='purple'>**3. What does the final page look like?**</font>

One ranked subquery shows the best seller of every category, with its category total and its share (Topics 1 to 3). The `PARTITION BY` is in both windows, so the totals pass the check from Topic 4:

```sql
SELECT category_name, title, units_sold, category_units,
  ROUND(100.0 * units_sold / category_units, 1) AS pct_of_category
FROM (SELECT category_name, title, units_sold,
        SUM(units_sold) OVER (PARTITION BY category_name) AS category_units,
        ROW_NUMBER() OVER (PARTITION BY category_name
          ORDER BY units_sold DESC, product_id) AS rn
      FROM shop_a_product_sales) AS ranked
WHERE rn = 1
ORDER BY category_name;
```

**Output**

```
+---------------+------------------------+------------+----------------+-----------------+
| category_name |         title          | units_sold | category_units | pct_of_category |
+---------------+------------------------+------------+----------------+-----------------+
| Bag           | Canvas Backpack Navy   | 9          | 9              | 100.0           |
| Dupatta       | Silk Dupatta Gold      | 13         | 19             | 68.4            |
| Jeans         | Slim Fit Jeans Blue    | 21         | 30             | 70.0            |
| Kurta         | Cotton Kurta Red       | 36         | 71             | 50.7            |
| Saree         | Zari Silk Saree Maroon | 6          | 6              | 100.0           |
| Shoes         | Casual Sneakers Black  | 16         | 19             | 84.2            |
| Tee           | Round Neck Tee White   | 12         | 19             | 63.2            |
+---------------+------------------------+------------+----------------+-----------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 4** `SUM … OVER (PARTITION BY category_name)` is the window total (Topics 1 and 4).
- **Lines 5–6** `ROW_NUMBER` ranks products inside each category (Topic 2).
- **Line 8** `WHERE rn = 1` in the outer query keeps the first row of each group, a ranked subquery (Topic 3).
- **Line 2** The share divides the product's units by the category total on the same row (Topic 1).

<p align="center"><img src="images/06_best_seller_share_by_category.png" alt="Bar chart of the best seller's share of its category units: Kurta 50.7, Tee 63.2, Dupatta 68.4, Saree 100, Jeans 70, Shoes 84.2 and Bag 100 percent" width="900"></p>

### <font color='green'>Outcome</font>

| | Analyst's page | Fixed page |
|:--|:-:|:-:|
| Category total on every row | 173 | its own category's total (for example 71 for Kurta) |
| Cotton Kurta Red share | 20.8% | 50.7% |
| Products with rank 1 | 1 | 7, one per category |
| Rows in the top 2 per category | 12 (a tied Kurta product lost) | 13 with `RANK` |

> <font color='green'>**Therefore,**</font> Use `OVER (PARTITION BY …)` to put a group's total beside each row, rank with `PARTITION BY … ORDER BY …`, choose `ROW_NUMBER`, `RANK` or `DENSE_RANK` by how ties should behave, filter a ranked subquery for the top N, and check each window total against a `GROUP BY` total.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: under RANK, the product with 5 units is rank 4. DENSE_RANK would give it 3.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| OVER versus GROUP BY | `GROUP BY` collapses rows to one per group; `OVER` keeps every row and repeats the group result beside it |
| Window aggregate | `SUM(x) OVER (PARTITION BY g)` gives a group total on each detail row, so shares are one division away |
| ROW_NUMBER, RANK, DENSE_RANK | `PARTITION BY` restarts the rank per group and `ORDER BY` inside `OVER` decides who is first |
| Ties | `ROW_NUMBER` always separates ties, `RANK` repeats and skips (1, 2, 2, 4), `DENSE_RANK` repeats without skipping (1, 2, 2, 3) |
| Top N per group | Rank in a derived table, then filter `rank <= N` outside; `RANK` can return more than N rows when ties sit at the cut |
| Missing PARTITION BY | The query runs but every row shows the whole-result total; compare with a `GROUP BY` total |
| **Practical value** | "Best seller per category" pages, group shares and top-N lists come from one query with correct totals and honest ties |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
