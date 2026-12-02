# <font color='#1d4ed8'>Lecture Script: Joins: Combining Multiple Tables</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Match orders to product names | Join two tables on a matching key using INNER JOIN | 22 |
| 2 | Compare the four join types | Compare INNER, LEFT, RIGHT and FULL OUTER joins by which unmatched rows survive | 30 |
| 3 | List the rows with no partner | Retrieve rows present in one table but absent from another using LEFT JOIN | 26 |
| 4 | Predict the rows and chain three tables | Predict the row count of a join when the key repeats on one side<br>Write a query joining three tables through a shared key | 32 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: keep the INNER JOIN syntax brisk in Topic 1; spend the most time on the four join types in Topic 2 and on the row-count rule in Topic 4.
> Ask learners to name the rows that must survive before they pick a join.

---

## <font color='blue'>Scenario</font>

A **Tata CLiQ-style** fashion app keeps Seller A's orders, products and buyers in three separate tables. Two desks read the same orders and report different totals.

| | Order desk | Report desk |
|:--|:--|:--|
| Reads | The order table alone | Orders lined up with products and buyers |
| Counts | 120 orders | A shorter list, with no warning |
| Risk | None, it is one table | A join can drop orders without any error |

> <font color="red">**🎯 Instructor Note**</font> Tata CLiQ is only the setting; do not claim it uses this data. The 120 order, 30 product, 36 buyer and 8 category rows in `data/shop_a_joins.sql` are invented for teaching.
> Use SQLite 3.39 or later, or MySQL Workbench with MySQL 8.0 or later. Load the file first. Treat **today** in chat as 15 March 2026.

---

## <font color='blue'>Problem Statement</font>

On Monday, Seller A's analyst lined up the order table with the product list and the buyer list. The order desk counted **120** orders, but her report showed fewer lines and no error. Three orders for retired products and four guest checkouts had quietly vanished. The "never sold" list was typed from memory, and the category called Jacket never appeared at all. Seller A almost cut a restock order from a report that was missing orders.

> <font color='purple'>**How do we combine the order, product and buyer tables so that the rows Seller A needs are never lost?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "The order table has 120 rows. After an INNER JOIN to the product list, will the result have 120 rows, fewer, or more?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Last session you traced the running order of a query and checked AI-written SQL. Today the data sits in four tables, and you run every query in **SQLite** or **MySQL Workbench**.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `INNER JOIN … ON`, table nicknames (`AS o`) | Put two rows side by side when their keys match |
| 2 | `LEFT JOIN`, `RIGHT JOIN`, `FULL OUTER JOIN` | Choose which unmatched rows survive |
| 3 | `LEFT JOIN`, `IS NULL` | List the rows that have no partner |
| 4 | Row-count rule, a second `JOIN … ON` | Predict the rows out, then chain a third table |

Load the tables once: open `data/shop_a_joins.sql` in your tool and run it.

| Table | Rows | Columns | Key it carries |
|:--|:-:|:--|:--|
| `shop_a_orders` | 120 | `order_id`, `shop_code`, `product_id`, `buyer_id`, `qty`, `order_date` | `product_id`, `buyer_id` |
| `shop_a_catalog` | 30 | `product_id`, `title`, `category_id`, `price_rupees` | `product_id`, `category_id` |
| `shop_a_buyers` | 36 | `buyer_id`, `buyer_name`, `city_code` | `buyer_id` |
| `shop_a_categories` | 8 | `category_id`, `category_name` | `category_id` |

> <font color="red">**🎯 Instructor Note**</font> Run `SELECT sqlite_version();` first: RIGHT and FULL OUTER JOIN need SQLite 3.39 or later.
> MySQL Workbench has RIGHT JOIN but no FULL OUTER JOIN; Topic 2 shows the MySQL way in a note.

---

## <font color='blue'>How: Walking Through the Monday Order Report</font>

```mermaid
flowchart LR
    A["Topic 1<br>Match with<br>INNER JOIN"] --> B["Topic 2<br>Four join<br>types"]
    B --> C["Topic 3<br>Rows with<br>no partner"]
    C --> D["Topic 4<br>Row count and<br>three tables"]
    D --> E["Closing<br>Report that<br>loses no order"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Match Orders to Product Names</font> `22 min`

> <font color='purple'>**The order table shows product numbers like 3 and 16, not names. How do you bring in the title and price from the product list?**</font>

In Relational Databases and SELECT Queries you read one table at a time with `SELECT`, `WHERE` and `ORDER BY`. Last session you saw that `FROM` runs first, so a join sits inside `FROM`, before `WHERE` filters the rows. Now the facts sit in two tables: `shop_a_orders` has one row per order with only a `product_id`, and `shop_a_catalog` has the title and price for each `product_id`.

A **key** is a column whose value points at a row in another table. Here `product_id` is the matching key. An **INNER JOIN** puts two rows side by side only when their keys match.

### <font color='green'>Example: list orders with product titles</font>

> <font color='purple'>**What do the first five orders look like before and after the join?**</font>

```sql
SELECT order_id, product_id, qty
FROM shop_a_orders
WHERE order_id <= 5
ORDER BY order_id;
```

**Output**

```
+----------+------------+-----+
| order_id | product_id | qty |
+----------+------------+-----+
| 1        | 3          | 1   |
| 2        | 16         | 1   |
| 3        | 20         | 3   |
| 4        | 27         | 1   |
| 5        | 9          | 2   |
+----------+------------+-----+
```

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 5 rows, each with the same product_id as above plus a title and price. Common wrong guess: a title appears with no rule telling SQL which row to take.

```sql
SELECT o.order_id, o.product_id, p.title, p.price_rupees
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p
  ON p.product_id = o.product_id
WHERE o.order_id <= 5
ORDER BY o.order_id;
```

**Output**

```
+----------+------------+-----------------------+--------------+
| order_id | product_id | title                 | price_rupees |
+----------+------------+-----------------------+--------------+
| 1        | 3          | Festival Kurta Green  | 799          |
| 2        | 16         | Running Shoes White   | 1199         |
| 3        | 20         | Festival Kurta Orange | 849          |
| 4        | 27         | Cotton Kurta White    | 479          |
| 5        | 9          | Silk Dupatta Gold     | 450          |
+----------+------------+-----------------------+--------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** `FROM shop_a_orders AS o` starts from the order table. `o` is a short nickname, the same way `AS` named a column in Text, Dates and Calculated Columns.
- **Lines 3–4** `INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id` adds the product table. `ON` states the matching rule: keep a pair of rows when the two `product_id` values are equal.
- **Line 1** `o.` and `p.` say which table each column comes from.
- **Lines 5–6** `WHERE` and `ORDER BY` work as before, on the joined rows.

> <font color='green'>**Result**</font> Each of the five orders picked up the title and price from the one catalog row with the same `product_id`. Order 3 is a Festival Kurta Orange at ₹849.

### <font color='green'>Extending it: do all 120 orders find a match?</font>

> <font color='purple'>**The order desk counted 120 orders. How many rows does the join return?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask for a number in chat first. Many learners say 120; the join returns 117.

```sql
SELECT COUNT(*) AS matched_rows
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p
  ON p.product_id = o.product_id;
```

**Output**

```
+--------------+
| matched_rows |
+--------------+
| 117          |
+--------------+
```

> <font color='green'>**Result**</font> Only 117 of 120 orders found a catalog row. INNER JOIN silently drops a row whose key has no partner on the other side.

<p align="center"><img src="images/01_orders_matched_vs_missing.png" alt="Bar chart showing 120 order rows, 117 matched to a catalog row and 3 with no catalog row" width="900"></p>

### <font color='green'>Extending it: filter and calculate on joined rows</font>

> <font color='purple'>**Which kurta orders of 3 pieces are the biggest by rupee value?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask which table holds `qty` and which holds `price_rupees`. The calculated column needs both, so it needs the join.

```sql
SELECT o.order_id, p.title, o.qty,
  o.qty * p.price_rupees AS line_total_rs
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
WHERE p.category_id = 1 AND o.qty = 3
ORDER BY line_total_rs DESC, o.order_id;
```

**Output**

```
+----------+-----------------------+-----+---------------+
| order_id | title                 | qty | line_total_rs |
+----------+-----------------------+-----+---------------+
| 3        | Festival Kurta Orange | 3   | 2547          |
| 26       | Linen Kurta Blue      | 3   | 1950          |
| 17       | Cotton Kurta Red      | 3   | 1497          |
| 21       | Cotton Kurta Red      | 3   | 1497          |
| 30       | Cotton Kurta Red      | 3   | 1497          |
| 39       | Cotton Kurta Red      | 3   | 1497          |
| 81       | Cotton Kurta Red      | 3   | 1497          |
| 88       | Cotton Kurta Red      | 3   | 1497          |
+----------+-----------------------+-----+---------------+
```

> <font color='green'>**Result**</font> Eight kurta orders have 3 pieces. Order 3 leads at ₹2547 because `qty` comes from the order row and `price_rupees` from the matching catalog row.

### <font color='green'>Extending it: a column name that exists in both tables</font>

> <font color='purple'>**What happens if you write product_id without o. or p. in front of it?**</font>

> <font color="red">**🎯 Instructor Note**</font> SQLite prints the message below; MySQL Workbench shows Error Code 1052, "Column 'product_id' in field list is ambiguous".

```sql
SELECT product_id, title
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p
  ON p.product_id = o.product_id;
```

**Output**

```
Error: ambiguous column name: product_id
```

> <font color='#b45309'>**Common mistake**</font> Both tables have a `product_id` column, so the database cannot guess. Write `o.product_id` or `p.product_id`; a column found in only one table, like `title`, can stay bare.

### <font color='purple'>Quiz 1</font>

**Question:** Order 23 has `product_id` 41, but the catalog has no product 41. What does an INNER JOIN on `product_id` do with order 23?

**Options:**
- A) Shows order 23 with a blank title
- B) Stops with an error
- C) Leaves order 23 out of the result
- D) Matches it to the first catalog row

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — a blank title for an unmatched row is what a LEFT JOIN does, not an INNER JOIN.
- **B)** Wrong — an unmatched key is not an error; the row is simply absent.
- **C)** Correct — INNER JOIN keeps only pairs whose keys are equal, so order 23 has no pair.
- **D)** Wrong — the `ON` rule needs equal keys; there is no fallback row.

---

## <font color='blue'>Topic 2: Compare the Four Join Types</font> `30 min`

> <font color='purple'>**Three orders vanished from the join. Which join type keeps them, and which keeps the products nobody ordered?**</font>

Call the table written before `JOIN` the **left** table (orders) and the one after it the **right** table (catalog). A join type decides what happens to a row whose key has no partner. The missing side is filled with NULL, which you met in Text, Dates and Calculated Columns.

| Join type | Left rows with no partner | Right rows with no partner |
|:--|:-:|:-:|
| INNER JOIN | dropped | dropped |
| LEFT JOIN | kept, right columns NULL | dropped |
| RIGHT JOIN | dropped | kept, left columns NULL |
| FULL OUTER JOIN | kept | kept |

### <font color='green'>Example: LEFT JOIN keeps the left row</font>

> <font color='purple'>**What does order 23 look like when we swap INNER for LEFT?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 3 rows; order 23 stays with a NULL title. Common wrong guess: only 2 rows appear, as with INNER JOIN.

```sql
SELECT o.order_id, o.product_id, p.title
FROM shop_a_orders AS o
LEFT JOIN shop_a_catalog AS p ON p.product_id = o.product_id
WHERE o.order_id IN (22, 23, 24)
ORDER BY o.order_id;
```

**Output**

```
+----------+------------+-----------------------+
| order_id | product_id | title                 |
+----------+------------+-----------------------+
| 22       | 15         | Casual Sneakers Black |
| 23       | 41         | NULL                  |
| 24       | 14         | Straight Jeans Black  |
+----------+------------+-----------------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** `LEFT JOIN` keeps every row of the left table (`shop_a_orders`) even when `ON` finds no partner.
- **Line 1** For order 23 the catalog columns have no row to read, so `p.title` shows NULL.
- **Line 4** `IN (22, 23, 24)` picks three orders so the NULL row is easy to see.

> <font color='green'>**Result**</font> Orders 22 and 24 matched; order 23 survived with a NULL title because product 41 is not in the catalog.

### <font color='green'>Extending it: count the rows out of a LEFT JOIN</font>

> <font color='purple'>**How many rows does the LEFT JOIN return for the full order table?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: 117, 120 or 123? Expect 120: every order survives, and the catalog key is never repeated.

```sql
SELECT COUNT(*) AS rows_out
FROM shop_a_orders AS o
LEFT JOIN shop_a_catalog AS p
  ON p.product_id = o.product_id;
```

**Output**

```
+----------+
| rows_out |
+----------+
| 120      |
+----------+
```

> <font color='green'>**Result**</font> 120 rows: the 117 matched orders plus the 3 orders with no catalog row.

### <font color='green'>Extending it: RIGHT JOIN keeps the right row</font>

> <font color='purple'>**What if the catalog is the table that must keep all its rows?**</font>

> <font color="red">**🎯 Instructor Note**</font> RIGHT JOIN is a LEFT JOIN with the tables swapped. Expect 123: 117 matched plus the 6 products nobody ordered.

```sql
SELECT COUNT(*) AS rows_out
FROM shop_a_orders AS o
RIGHT JOIN shop_a_catalog AS p
  ON p.product_id = o.product_id;
```

**Output**

```
+----------+
| rows_out |
+----------+
| 123      |
+----------+
```

> <font color='green'>**Result**</font> 123 rows: the 117 matched pairs plus 6 catalog rows that no order points to.

### <font color='green'>Extending it: FULL OUTER JOIN keeps both sides</font>

> <font color='purple'>**What if neither table may lose a row, and how many of the rows are real pairs?**</font>

> <font color="red">**🎯 Instructor Note**</font> MySQL has no FULL OUTER JOIN: write the LEFT JOIN, then `UNION` the RIGHT JOIN rows. The count is still 126.
> Expect 126 rows; ask which column count shows the 3 orders with no product.

```sql
SELECT COUNT(*) AS rows_out,
  COUNT(o.order_id) AS with_order,
  COUNT(p.product_id) AS with_product
FROM shop_a_orders AS o
FULL OUTER JOIN shop_a_catalog AS p
  ON p.product_id = o.product_id;
```

**Output**

```
+----------+------------+--------------+
| rows_out | with_order | with_product |
+----------+------------+--------------+
| 126      | 120        | 123          |
+----------+------------+--------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 5** `FULL OUTER JOIN` keeps the left rows with no partner and the right rows with no partner.
- **Line 1** `COUNT(*)` counts every row, so `rows_out` is 126.
- **Lines 2–3** `COUNT(column)` skips NULL, as in Aggregation and GROUP BY. `with_order` is 120 and `with_product` is 123.

> <font color='green'>**Result**</font> 126 rows = 117 matched + 3 orders with no product ($126 - 123 = 3$) + 6 products with no order ($126 - 120 = 6$). The four join types differ only in which of those two unmatched groups they keep.

<p align="center"><img src="images/02_rows_by_join_type.png" alt="Stacked bar chart of rows returned by INNER, LEFT, RIGHT and FULL OUTER join: 117, 120, 123 and 126" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Seller A's report must keep an order that has no catalog row and also a catalog product that has no order. Which join does that?

**Options:**
- A) INNER JOIN
- B) LEFT JOIN from orders to catalog
- C) RIGHT JOIN from orders to catalog
- D) FULL OUTER JOIN

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — INNER JOIN drops unmatched rows on both sides (117 rows).
- **B)** Wrong — LEFT JOIN from orders keeps the orders with no product but drops the products with no order (120 rows).
- **C)** Wrong — RIGHT JOIN keeps the products with no order but drops the orders with no product (123 rows).
- **D)** Correct — FULL OUTER JOIN keeps unmatched rows from both tables (126 rows).

---

## <font color='blue'>Topic 3: List the Rows With No Partner</font> `26 min`

> <font color='purple'>**A LEFT JOIN fills the missing side with NULL. How do you turn those NULL rows into a list Seller A can act on?**</font>

The rows that found no partner are the ones with NULL in the other table's key. Keep the table that owns the rows on the left, `LEFT JOIN` the other table, and add `WHERE` the other table's key `IS NULL`. You used `IS NULL` in Text, Dates and Calculated Columns to find blank values; here the blanks come from the join.

### <font color='green'>Example: list the orders that have no product</font>

> <font color='purple'>**Which exact orders point at a product that is not in the catalog?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 3 rows: orders 23, 58 and 97. Ask which column to test for NULL: the key of the right table, `p.product_id`.

```sql
SELECT o.order_id, o.product_id, o.qty
FROM shop_a_orders AS o
LEFT JOIN shop_a_catalog AS p
  ON p.product_id = o.product_id
WHERE p.product_id IS NULL
ORDER BY o.order_id;
```

**Output**

```
+----------+------------+-----+
| order_id | product_id | qty |
+----------+------------+-----+
| 23       | 41         | 2   |
| 58       | 41         | 1   |
| 97       | 42         | 1   |
+----------+------------+-----+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2–4** The LEFT JOIN keeps all 120 orders and fills `p.product_id` with NULL where there is no partner.
- **Line 5** `WHERE p.product_id IS NULL` keeps only those filled-in rows, which are exactly the unmatched orders.

> <font color='green'>**Result**</font> Orders 23, 58 and 97 point at retired products 41 and 42. Seller A gets a list instead of a vague gap.

### <font color='green'>Extending it: list the products nobody ordered</font>

> <font color='purple'>**Swap the tables: which catalog products have no order at all?**</font>

> <font color="red">**🎯 Instructor Note**</font> The table that must keep its rows goes on the left. Expect 6 rows.

```sql
SELECT p.product_id, p.title, p.price_rupees
FROM shop_a_catalog AS p
LEFT JOIN shop_a_orders AS o
  ON o.product_id = p.product_id
WHERE o.order_id IS NULL
ORDER BY p.product_id;
```

**Output**

```
+------------+-----------------------+--------------+
| product_id | title                 | price_rupees |
+------------+-----------------------+--------------+
| 12         | Cotton Saree Blue     | 999          |
| 18         | Laptop Sling Bag Grey | 1099         |
| 23         | Silk Saree Green      | 2499         |
| 26         | Mini Backpack Pink    | 899          |
| 28         | Oversized Tee Cream   | 399          |
| 30         | Tote Bag Beige        | 599          |
+------------+-----------------------+--------------+
```

> <font color='green'>**Result**</font> Six products, from Cotton Saree Blue to Tote Bag Beige, have never been ordered. The same pattern with the tables swapped answers the opposite question.

### <font color='green'>Extending it: buyers who never ordered</font>

> <font color='purple'>**Which buyers have not placed an order?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to name the table that must survive (buyers). Expect 5 rows.

```sql
SELECT b.buyer_id, b.buyer_name, b.city_code
FROM shop_a_buyers AS b
LEFT JOIN shop_a_orders AS o ON o.buyer_id = b.buyer_id
WHERE o.order_id IS NULL
ORDER BY b.buyer_id;
```

**Output**

```
+----------+-------------+-----------+
| buyer_id | buyer_name  | city_code |
+----------+-------------+-----------+
| 9        | Lakshmi Das | PNQ       |
| 17       | Ananya Shah | DEL       |
| 24       | Priya Nair  | DEL       |
| 31       | Sneha Patel | PNQ       |
| 35       | Suresh Iyer | DEL       |
+----------+-------------+-----------+
```

> <font color='green'>**Result**</font> Five of the 36 buyers have no order. It is the same LEFT JOIN plus `IS NULL` pattern on a different pair of tables.

### <font color='green'>Extending it: guest orders with no buyer</font>

> <font color='purple'>**Which orders have no buyer id that matches the buyer list?**</font>

> <font color="red">**🎯 Instructor Note**</font> Now the orders are the table that must survive, so they go back on the left. Expect 4 rows, the guest checkouts.

```sql
SELECT o.order_id, o.buyer_id, o.qty
FROM shop_a_orders AS o
LEFT JOIN shop_a_buyers AS b ON b.buyer_id = o.buyer_id
WHERE b.buyer_id IS NULL
ORDER BY o.order_id;
```

**Output**

```
+----------+----------+-----+
| order_id | buyer_id | qty |
+----------+----------+-----+
| 12       | NULL     | 1   |
| 44       | NULL     | 1   |
| 71       | NULL     | 1   |
| 109      | NULL     | 2   |
+----------+----------+-----+
```

> <font color='green'>**Result**</font> Orders 12, 44, 71 and 109 are guest checkouts with a blank `buyer_id`. Which table goes on the left depends on whose rows you want to list.

> <font color='#b45309'>**Common mistake**</font> Test for NULL with `IS NULL`, as you learned in Text, Dates and Calculated Columns, and test the key of the table that may be missing. Testing a left-table column that is never NULL, such as `o.order_id` when orders are on the left, returns no rows.

<p align="center"><img src="images/03_unmatched_rows_by_side.png" alt="Bar chart of unmatched rows: 3 orders with no product, 6 products with no order, 4 guest orders with no buyer, 5 buyers with no order" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Seller A wants the buyers who never placed an order. Which query is right?

**Options:**
- A) `FROM shop_a_buyers AS b INNER JOIN shop_a_orders AS o ON o.buyer_id = b.buyer_id WHERE o.order_id IS NULL`
- B) `FROM shop_a_buyers AS b LEFT JOIN shop_a_orders AS o ON o.buyer_id = b.buyer_id WHERE o.order_id IS NULL`
- C) `FROM shop_a_orders AS o LEFT JOIN shop_a_buyers AS b ON b.buyer_id = o.buyer_id WHERE b.buyer_id IS NULL`
- D) `FROM shop_a_buyers AS b LEFT JOIN shop_a_orders AS o ON o.buyer_id = b.buyer_id WHERE o.order_id IS NOT NULL`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — INNER JOIN drops unmatched rows, so no row can have a NULL `order_id`; it returns nothing.
- **B)** Correct — buyers stay on the left and survive; `o.order_id IS NULL` keeps the buyers with no order.
- **C)** Wrong — orders are on the left, so this lists orders with no buyer (the 4 guests), not buyers with no order.
- **D)** Wrong — `IS NOT NULL` keeps the buyers who did order, the opposite of the question.

---

## <font color='blue'>Topic 4: Predict the Rows and Chain Three Tables</font> `32 min`

> <font color='purple'>**The catalog has 30 rows and the order table 120. How many rows will a join return, and how do you add the category name as a third table?**</font>

When a key repeats, every left row with that key pairs with every right row with that key. For one key value, let $L$ be the left rows and $R$ the right rows that carry it:

$$\boxed{\text{rows for one key value} = L \times R}$$

The catalog has one row per product, so $L = 1$ and the rows for a product equal its orders. With LEFT JOIN, a key with $R = 0$ still gives 1 row, filled with NULL.

### <font color='green'>Example: one product, many rows</font>

> <font color='purple'>**How many rows does each of products 1, 12 and 28 produce in a LEFT JOIN from the catalog to the orders?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Product 1 has 22 orders, so $1 \times 22 = 22$ rows. Products 12 and 28 have no orders, so each gives 1 row.

```sql
SELECT p.product_id, p.title, COUNT(*) AS rows_out,
  COUNT(o.order_id) AS orders_found
FROM shop_a_catalog AS p
LEFT JOIN shop_a_orders AS o ON o.product_id = p.product_id
WHERE p.product_id IN (1, 12, 28)
GROUP BY p.product_id, p.title
ORDER BY p.product_id;
```

**Output**

```
+------------+---------------------+----------+--------------+
| product_id | title               | rows_out | orders_found |
+------------+---------------------+----------+--------------+
| 1          | Cotton Kurta Red    | 22       | 22           |
| 12         | Cotton Saree Blue   | 1        | 0            |
| 28         | Oversized Tee Cream | 1        | 0            |
+------------+---------------------+----------+--------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** `COUNT(*)` counts every joined row, including the NULL-filled one.
- **Line 2** `COUNT(o.order_id)` counts only real orders, because `COUNT(column)` skips NULL.
- **Line 6** `GROUP BY` gives one result row per product so the counts are easy to read.

> <font color='green'>**Result**</font> Product 1 repeats its key 22 times, so one catalog row becomes 22 joined rows. Products 12 and 28 show `rows_out` 1 but `orders_found` 0: the single row is the NULL-filled placeholder.

### <font color='green'>Extending it: predict the whole catalog join</font>

> <font color='purple'>**How many rows does the catalog LEFT JOIN orders return in total?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask for a number first. Rule: 117 matched order rows plus 1 row for each of the 6 unordered products gives 123.

```sql
SELECT COUNT(*) AS rows_out
FROM shop_a_catalog AS p
LEFT JOIN shop_a_orders AS o
  ON o.product_id = p.product_id;
```

**Output**

```
+----------+
| rows_out |
+----------+
| 123      |
+----------+
```

> <font color='green'>**Result**</font> 123 rows, not 30: the key repeats on the order side, so the output follows the orders, not the catalog. Starting from orders, each order meets at most one catalog row, so a LEFT JOIN stays at 120.

<p align="center"><img src="images/04_orders_per_product.png" alt="Bar chart of order counts for the eight busiest catalog products, with product 1 at 22 orders" width="900"></p>

### <font color='green'>Example: chain a third table through a shared key</font>

> <font color='purple'>**How do you show the category name beside each order when the category lives in a third table?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 5 rows. The catalog carries `category_id`, so the catalog is the bridge between orders and categories.

```sql
SELECT o.order_id, c.category_name, p.title, o.qty
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
INNER JOIN shop_a_categories AS c ON c.category_id = p.category_id
WHERE o.order_id <= 5
ORDER BY o.order_id;
```

**Output**

```
+----------+---------------+-----------------------+-----+
| order_id | category_name | title                 | qty |
+----------+---------------+-----------------------+-----+
| 1        | Kurta         | Festival Kurta Green  | 1   |
| 2        | Shoes         | Running Shoes White   | 1   |
| 3        | Kurta         | Festival Kurta Orange | 3   |
| 4        | Kurta         | Cotton Kurta White    | 1   |
| 5        | Dupatta       | Silk Dupatta Gold     | 2   |
+----------+---------------+-----------------------+-----+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 3** The first join links orders to the catalog through `product_id`, as in Topic 1.
- **Line 4** The second join links the catalog to categories through `category_id`. The `ON` names a column of a table already in the query (`p`).
- **Line 1** Columns can now come from all three tables, each with its nickname.

> <font color='green'>**Result**</font> Every order now carries a product title and a category name. Order 2 is Running Shoes White in the Shoes category.

### <font color='green'>Extending it: three tables with buyers and a total per city</font>

> <font color='purple'>**Which buyer city brings in the most rupees, using orders, catalog and buyers?**</font>

> <font color="red">**🎯 Instructor Note**</font> Each new table needs one `ON` line to a table already present. Ask learners to guess how many of the 120 orders reach the report.

```sql
SELECT b.city_code, COUNT(*) AS orders_n,
  SUM(o.qty * p.price_rupees) AS sales_rs
FROM shop_a_orders AS o
INNER JOIN shop_a_catalog AS p ON p.product_id = o.product_id
INNER JOIN shop_a_buyers AS b ON b.buyer_id = o.buyer_id
GROUP BY b.city_code
ORDER BY sales_rs DESC, b.city_code;
```

**Output**

```
+-----------+----------+----------+
| city_code | orders_n | sales_rs |
+-----------+----------+----------+
| BLR       | 51       | 56396    |
| MUM       | 28       | 26900    |
| PNQ       | 15       | 19480    |
| DEL       | 13       | 12635    |
| HYD       | 6        | 6866     |
+-----------+----------+----------+
```

> <font color='green'>**Result**</font> The city orders add up to $51 + 28 + 15 + 13 + 6 = 113$, so 7 of the 120 orders are missing: the 3 with no product and the 4 guest checkouts with no buyer id. Bengaluru (BLR) leads with ₹56396.

### <font color='purple'>Quiz 4</font>

**Question:** One product has 1 catalog row and 4 order rows. Another product has 1 catalog row and no orders. How many rows do the two products give in `shop_a_catalog LEFT JOIN shop_a_orders`?

**Options:**
- A) 5
- B) 4
- C) 6
- D) 2

**Correct Answer:** A

**Explanation:**
- **A)** Correct — the first product gives $1 \times 4 = 4$ rows and the second gives 1 NULL-filled row, so $4 + 1 = 5$.
- **B)** Wrong — 4 counts only the matched rows and forgets the NULL-filled row of the unordered product.
- **C)** Wrong — 6 adds an extra row; a key with no partner gives exactly one row.
- **D)** Wrong — 2 counts one row per product, but a repeated key gives one row per order.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Back to the Monday report: the order desk counted 120 orders and the report showed fewer. Each topic explains part of the gap.

> <font color='purple'>**1. How many orders survive when the three tables are matched with INNER JOIN?**</font>

An INNER JOIN of orders, catalog and buyers (Topics 1 and 4) keeps only orders that find a partner in both tables. The city report in Topic 4 added up to 113.

> <font color='purple'>**2. Which join keeps all 120 orders, and what does it show for the rows without a partner?**</font>

```sql
SELECT COUNT(*) AS rows_out,
  COUNT(p.product_id) AS with_product,
  COUNT(b.buyer_id) AS with_buyer
FROM shop_a_orders AS o
LEFT JOIN shop_a_catalog AS p ON p.product_id = o.product_id
LEFT JOIN shop_a_buyers AS b ON b.buyer_id = o.buyer_id;
```

**Output**

```
+----------+--------------+------------+
| rows_out | with_product | with_buyer |
+----------+--------------+------------+
| 120      | 117          | 116        |
+----------+--------------+------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 5–6** Starting from orders with LEFT JOIN keeps every order (Topic 2), through both tables (Topic 4).
- **Line 1** `COUNT(*)` counts all 120 rows.
- **Lines 2–3** `COUNT(column)` skips NULL, so `with_product` is 117 and `with_buyer` is 116. The gaps are the 3 retired products and 4 guest checkouts.

> <font color='purple'>**3. Which orders still have no product or no buyer?**</font>

```sql
SELECT o.order_id, p.product_id AS product_found, b.buyer_id AS buyer_found
FROM shop_a_orders AS o
LEFT JOIN shop_a_catalog AS p ON p.product_id = o.product_id
LEFT JOIN shop_a_buyers AS b ON b.buyer_id = o.buyer_id
WHERE p.product_id IS NULL OR b.buyer_id IS NULL
ORDER BY o.order_id;
```

**Output**

```
+----------+---------------+-------------+
| order_id | product_found | buyer_found |
+----------+---------------+-------------+
| 12       | 13            | NULL        |
| 23       | NULL          | 14          |
| 44       | 10            | NULL        |
| 58       | NULL          | 36          |
| 71       | 8             | NULL        |
| 97       | NULL          | 1           |
| 109      | 6             | NULL        |
+----------+---------------+-------------+
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 3–4** Two LEFT JOINs keep all 120 orders (Topics 2 and 4).
- **Line 5** `IS NULL` on each partner key lists the orders with no partner (Topic 3).

<p align="center"><img src="images/05_inner_vs_left_report_rows.png" alt="Bar chart comparing 113 report rows from INNER JOINs with 120 rows from LEFT JOINs against the 120 orders counted by the order desk" width="900"></p>

### <font color='green'>Outcome</font>

| | Three-table INNER JOIN | Three-table LEFT JOIN from orders |
|:--|:-:|:-:|
| Rows in the report | 113 | 120 |
| Orders lost | 7 | 0 |
| Orders with no product title | hidden | 3, shown with NULL |
| Guest checkouts | hidden | 4, shown with NULL city |

> <font color='green'>**Therefore,**</font> To avoid losing orders, start from the table whose rows must survive and LEFT JOIN the others, then use `IS NULL` to list what has no partner. Use INNER JOIN only when a row without a partner should not appear.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: an INNER JOIN of orders and the catalog returns fewer rows, 117 of 120.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| INNER JOIN on a matching key | `ON` states the key rule; only pairs with equal keys appear, so 117 of 120 orders |
| Compare INNER, LEFT, RIGHT and FULL OUTER | The join type decides which unmatched side survives: 117, 120, 123 or 126 rows |
| Rows in one table but not another | `LEFT JOIN … WHERE right_key IS NULL` lists rows with no partner |
| Row count when the key repeats | Rows for one key = left rows × right rows; the catalog join returned 123, not 30 |
| Join three tables | Each new table needs one `ON` line to a table already in the query |
| **Practical value** | Reports no longer lose orders silently, and "never sold" or "never ordered" lists come from a query, not memory |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
