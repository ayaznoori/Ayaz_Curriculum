# <font color='#1d4ed8'>Lecture Script: Subqueries</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | One number from a nested SELECT | Write a subquery to compute an intermediate result | 28 |
| 2 | Filter and decorate rows without extra joins | Use subqueries in WHERE and in the SELECT list | 30 |
| 3 | Table average versus block average | Distinguish a correlated from an uncorrelated subquery, by example | 30 |
| 4 | Lines and blocks above the mean spend | Answer a question such as customers who spend above the average | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on **27.58** and **3378** intermediates; Topic 3 on correlated **block_code**; Topic 4 on **43** lines above **84.45**.

---

## <font color='blue'>Scenario</font>

| Volunteer desk habit | Subquery habit on the same log |
|:--|:--|
| Copy menu **food_group** into every order row by hand | One scalar subquery in the **SELECT** list |
| Highlight pricey snacks with a calculator average | **WHERE** compares each row to one nested **AVG** |
| Call a wing “above average” using the whole-campus mean | A correlated subquery recomputes the mean **per block_code** |
| Count “big spend” lines in a spreadsheet | One **COUNT** with a line-total subquery beats re-pasting the sheet |

The **Haldiram's-style** counter still uses **campus_snack_orders** (**120** rows) with the menu and block tables from **campus_snack_joins.sql**—invented for teaching.

> <font color="red">**🎯 Instructor Note**</font> Haldiram's is only the setting. Load `data/campus_snack_joins.sql` in **SQLite** or **MySQL Workbench**. Chat review date **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Volunteer Meera attached the menu with **INNER JOIN** just to read **food_group** on five export rows. She pasted **27** rupees as the “average price” because she averaged only the five rows on screen, then told captains that **veg sandwich** at **45** was “barely above average.” She also flagged **BLOCK-A** as “above average spend” by comparing block revenue **3314** to the **84.45** mean **line** total, so **BLOCK-B** at **3799** looked “below average” in her slide.

> <font color='purple'>**When the snack desk disagrees, is the nested SELECT wrong, the correlation wrong, or the average computed on the wrong grain?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "How many of the **120** order lines have line total **qty × unit_price_rupees** above the table mean: **43**, **60**, or **77**?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

The desk can line up **campus_snack_orders** with menu and block tables using **INNER JOIN** and **LEFT JOIN** on **snack_name** and **block_code**. On the same **120** rows in one fact table, a nested **SELECT** returns one value or one column for **WHERE** and the **SELECT** list.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Scalar subquery, derived table in **FROM** | Compute one intermediate number before you filter |
| 2 | Subquery in **WHERE**, scalar subquery in **SELECT** | Compare rows to a nested **AVG**; fetch **food_group** without a join |
| 3 | Correlated vs uncorrelated predicate | Outer row drives the inner filter on **block_code** |
| 4 | Line total subquery, **HAVING** with nested **AVG** | “Above average” customers or blocks at the right grain |

---

## <font color='blue'>How: Walking Through the Nested Snack Queries</font>

```mermaid
flowchart LR
    A["Topic 1<br>Intermediate<br>AVG"] --> B["Topic 2<br>WHERE &<br>SELECT"]
    B --> C["Topic 3<br>Correlated<br>qty"]
    C --> D["Topic 4<br>Above avg<br>lines"]
    D --> E["Closing<br>Fair<br>mean"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: One Number from a Nested SELECT</font> `28 min`

> <font color='purple'>**What single rupee figure should every “above average price” filter share?**</font>

A **nested SELECT** is a small query placed inside a bigger one. It can return one number the whole desk shares, such as an average unit price across all order lines. That number is an **intermediate result**: you compute it once, then use it in the next step. You do not need to re-type the average on every clipboard row.

### <font color='green'>Example: table-wide average unit price</font>

> <font color='purple'>**What is AVG(unit_price_rupees) on the full order log?**</font>

The next query asks for the average **unit_price_rupees** on the full **campus_snack_orders** log in a single result row.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect one row, one number near **27**–**28** rupees—not the **45** on sandwich rows alone.

```sql
SELECT ROUND(AVG(unit_price_rupees), 2) AS avg_unit_price
FROM campus_snack_orders;
```

**Output**

```
avg_unit_price
--------------
27.58         
```

#### <font color='#c2410c'>Code Explanation</font>

- The inner idea is “average price across all **120** lines”; here the aggregate sits in the outer **SELECT**, not yet nested.
- **ROUND(..., 2)** keeps two decimals so chat matches the treasurer’s sheet.

> <font color='green'>**Result**</font> The desk’s shared reference price is **27.58** rupees per unit.

<p align="center"><img src="images/03_price_histogram_avg.png" alt="Bar chart of order counts by unit price with a dashed line at the average unit price 27.58" width="900"></p>

### <font color='green'>Extending it: average block revenue as an intermediate</font>

> <font color='purple'>**What is the mean of the three block revenue totals—not the mean line total?**</font>

```sql
SELECT ROUND(AVG(tot), 2) AS avg_block_rev
FROM (
  SELECT SUM(qty * unit_price_rupees) AS tot
  FROM campus_snack_orders
  GROUP BY block_code) AS per_block;
```

**Output**

```
avg_block_rev
-------------
3378.0       
```

#### <font color='#c2410c'>Code Explanation</font>

- The inner **SELECT** emits one revenue total per **block_code**; the outer **AVG** treats those totals as intermediate rows.
- This **3378** figure is the fair bar for “which **block** beat the mean,” not **84.45** per line.

> <font color='green'>**Result**</font> Mean block revenue is **3378** rupees across **BLOCK-A**, **B**, and **C**.

### <font color='purple'>Quiz 1</font>

**Question:** A subquery in **FROM** `(SELECT … GROUP BY block_code) AS per_block` mainly helps you—

**Options:**
- A) Delete unmatched menu rows
- B) Build an intermediate grouped result before a second aggregate
- C) Sort rows without **ORDER BY**
- D) Replace every **WHERE** filter

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — that is a join concern, not a derived table.
- **B)** Correct — inner query groups; outer query averages those group totals.
- **C)** Wrong — sorting needs **ORDER BY** on the outer query.
- **D)** Wrong — **WHERE** filters rows; **FROM** subqueries supply rows.

---

## <font color='blue'>Topic 2: Filter and Decorate Rows Without Extra Joins</font> `30 min`

> <font color='purple'>**Which order lines cost more than the table mean unit price, and what food_group sits on the first four ids?**</font>

You can tuck a nested **SELECT** inside **WHERE** so each row compares to one table-wide average. You can also put a nested **SELECT** in the **SELECT** list to fetch **food_group** for that row’s **snack_name** only. That decorates the export without adding extra join columns across the whole sheet.

### <font color='green'>Example: pricey lines via WHERE subquery</font>

The next query lists order lines whose **unit_price_rupees** is greater than the average unit price from one nested **AVG**.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **veg sandwich** rows at **45**; not **samosa** at **25**.

```sql
SELECT order_id, snack_name, unit_price_rupees
FROM campus_snack_orders
WHERE unit_price_rupees > (
  SELECT AVG(unit_price_rupees) FROM campus_snack_orders)
ORDER BY unit_price_rupees DESC, order_id
LIMIT 5;
```

**Output**

```
order_id  snack_name    unit_price_rupees
--------  ------------  -----------------
10        veg sandwich  45               
16        veg sandwich  45               
23        veg sandwich  45               
41        veg sandwich  45               
46        veg sandwich  45               
```

#### <font color='#c2410c'>Code Explanation</font>

- The nested **SELECT** runs once and returns **27.58**; each outer row compares **unit_price_rupees** to that scalar.
- **ORDER BY … order_id** breaks ties when several sandwiches share **45**.

> <font color='green'>**Result**</font> The top priced lines are **veg sandwich** at **45**, well above **27.58**.

### <font color='green'>Extending it: food_group in the SELECT list</font>

> <font color='purple'>**Can we show menu group without an INNER JOIN on the full log?**</font>

```sql
SELECT o.order_id, o.snack_name,
  (SELECT food_group FROM campus_snack_menu m
   WHERE m.snack_name = o.snack_name) AS food_group
FROM campus_snack_orders AS o
WHERE o.order_id <= 4
ORDER BY o.order_id;
```

**Output**

```
order_id  snack_name     food_group
--------  -------------  ----------
1         samosa         savoury   
2         veg muffin               
3         samosa         savoury   
4         filter coffee  drink     
```

#### <font color='#c2410c'>Code Explanation</font>

- Each outer row runs the scalar subquery with its own **snack_name**.
- **veg muffin** has no menu row, so **food_group** is empty—the same blank you would see if the muffin were missing from the menu card on a join.

> <font color='green'>**Result**</font> Four early lines show **food_group**; the muffin row stays blank without a menu partner.

> <font color='#b45309'>**Common mistake**</font> Using **SELECT food_group** without **WHERE m.snack_name = o.snack_name** returns unrelated groups or errors when multiple menu rows match.

### <font color='purple'>Quiz 2</font>

**Question:** `WHERE unit_price_rupees > (SELECT AVG(unit_price_rupees) FROM campus_snack_orders)` is uncorrelated because—

**Options:**
- A) It references **order_id** from the outer query
- B) **AVG** cannot appear inside parentheses
- C) The inner query does not depend on the current outer row
- D) **WHERE** always ignores subqueries

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — no outer column appears inside the inner **FROM**.
- **B)** Wrong — scalar aggregates in subqueries are allowed.
- **C)** Correct — one **AVG** runs for the whole table, then each row compares.
- **D)** Wrong — **WHERE** often hosts nested **SELECT** filters.

---

## <font color='blue'>Topic 3: Table Average Versus Block Average</font> `30 min`

> <font color='purple'>**Which orders beat the average qty inside their own block only?**</font>

An **uncorrelated** nested **SELECT** runs once and returns the same value for every outer row. A **correlated** nested **SELECT** looks at the outer row—here **block_code**—and recomputes the average for that wing only. “Above average qty” then means above the mean inside **BLOCK-A**, **BLOCK-B**, or **BLOCK-C**, not one campus-wide number.

### <font color='green'>Example: correlated filter on qty</font>

The next query keeps lines whose **qty** is above the average **qty** among orders in the same **block_code** as that line.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect large **qty** rows like **8** muffins and **5** chai pieces—not every line above the campus-wide **3.02** avg qty.

```sql
SELECT o.order_id, o.block_code, o.qty
FROM campus_snack_orders AS o
WHERE o.qty > (
  SELECT AVG(o2.qty) FROM campus_snack_orders AS o2
  WHERE o2.block_code = o.block_code)
ORDER BY o.order_id
LIMIT 6;
```

**Output**

```
order_id  block_code  qty
--------  ----------  ---
2         BLOCK-B     8  
4         BLOCK-C     4  
7         BLOCK-A     5  
8         BLOCK-A     4  
9         BLOCK-B     4  
10        BLOCK-C     4  
```

#### <font color='#c2410c'>Code Explanation</font>

- **o.block_code = o.block_code** ties the inner average to the outer row’s wing.
- MySQL and SQLite recompute the inner **AVG** per outer row—correlation in the **WHERE** clause.

> <font color='green'>**Result**</font> Six early “big trays” beat their **block** mean qty, not the whole-table mean.

<p align="center"><img src="images/01_block_revenue_vs_avg.png" alt="Bar chart of block revenue with BLOCK-B highlighted above the dashed average block revenue 3378" width="900"></p>

### <font color='green'>Extending it: which block clears the mean block revenue</font>

> <font color='purple'>**Which block totals beat the **3378** intermediate from Topic 1?**</font>

```sql
SELECT block_code, SUM(qty * unit_price_rupees) AS block_revenue
FROM campus_snack_orders
GROUP BY block_code
HAVING block_revenue > (
  SELECT AVG(tot) FROM (
    SELECT SUM(qty * unit_price_rupees) AS tot
    FROM campus_snack_orders GROUP BY block_code))
ORDER BY block_revenue DESC;
```

**Output**

```
block_code  block_revenue
----------  -------------
BLOCK-B     3799         
```

#### <font color='#c2410c'>Logic Explanation</font>

- **HAVING** compares grouped **block_revenue** to the nested average of block totals—uncorrelated inner **AVG**.
- Only **BLOCK-B** at **3799** clears **3378**; **BLOCK-A** (**3314**) and **BLOCK-C** (**3021**) fall below.

> <font color='green'>**Result**</font> One block stands above the mean block revenue bar.

### <font color='purple'>Quiz 3</font>

**Question:** In Topic 3’s qty filter, what makes the subquery correlated?

**Options:**
- A) `o2.block_code = o.block_code` inside the inner **WHERE**
- B) **ORDER BY order_id** on the outer query
- C) **LIMIT 6** on the outer query
- D) Using **ROUND** on a price column

**Correct Answer:** A

**Explanation:**
- **A)** Correct — the inner query uses the outer row’s **block_code**.
- **B)** Wrong — sorting does not couple inner and outer scopes.
- **C)** Wrong — **LIMIT** only caps rows after filtering.
- **D)** Wrong — **ROUND** is unrelated to correlation.

---

## <font color='blue'>Topic 4: Lines and Blocks Above the Mean Spend</font> `22 min`

> <font color='purple'>**How many customers—here, order lines—spend above the average line total?**</font>

To find “big spend” lines, compare each row’s rupees—**qty** times **unit_price_rupees**—to one mean line total from a nested **AVG**. The inner query finds that mean; the outer query **COUNT**s how many lines beat it. The grain stays one order line per customer basket on this log.

### <font color='green'>Example: mean line rupees then count above it</font>

The next query first computes the mean line total in rupees on all **120** rows, then counts lines strictly above that mean.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Mean line total near **84**; above-average count is **43**, not **60**.

```sql
SELECT ROUND(AVG(qty * unit_price_rupees), 2) AS avg_line_rupees
FROM campus_snack_orders;
```

**Output**

```
avg_line_rupees
---------------
84.45          
```

```sql
SELECT COUNT(*) AS above_avg_lines
FROM campus_snack_orders AS o
WHERE o.qty * o.unit_price_rupees > (
  SELECT AVG(o2.qty * o2.unit_price_rupees)
  FROM campus_snack_orders AS o2);
```

**Output**

```
above_avg_lines
---------------
43             
```

#### <font color='#c2410c'>Code Explanation</font>

- Line spend is **qty * unit_price_rupees** per row—the same grain as “customer basket” questions.
- The nested **AVG** is uncorrelated; **COUNT** tallies lines strictly above **84.45**.

> <font color='green'>**Result**</font> **43** of **120** lines are above-average spenders on this log.

<p align="center"><img src="images/02_above_avg_line_count.png" alt="Bar chart comparing 120 total order lines to 43 lines above the average line total" width="900"></p>

### <font color='green'>Extending it: name one above-average line</font>

> <font color='purple'>**Show one tray that clears the mean line total.**</font>

```sql
SELECT order_id, snack_name, qty * unit_price_rupees AS line_rupees
FROM campus_snack_orders
WHERE qty * unit_price_rupees > (
  SELECT AVG(qty * unit_price_rupees) FROM campus_snack_orders)
ORDER BY line_rupees DESC, order_id
LIMIT 3;
```

**Output**

```
order_id  snack_name  line_rupees
--------  ----------  -----------
2         veg muffin  304        
16        veg sandwich  225      
41        veg sandwich  225      
```

> <font color='green'>**Result**</font> The **8**-piece muffin line at **304** rupees is far above the **84.45** mean line.

### <font color='purple'>Quiz 4</font>

**Question:** Meera compared **BLOCK-B** revenue **3799** to **84.45**. The fair block check should use—

**Options:**
- A) **MAX(unit_price_rupees)** in **WHERE**
- B) **COUNT(*)** without a subquery
- C) Mean line total from every order row
- D) Mean of block revenue totals near **3378**

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — **MAX** price ignores qty and block grouping.
- **B)** Wrong — counting rows does not compare block totals to a mean.
- **C)** Wrong — that is line grain, not block grain—Meera’s mistake.
- **D)** Correct — **HAVING** against **3378** matches block-level spend.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Meera’s errors were grain mistakes: she averaged the wrong slice, compared block money to a line mean, and joined when a scalar subquery in **SELECT** was enough for five rows. Nested **SELECT** blocks keep the **120**-row log intact while returning one reference number, a per-row decoration, or a correlated block average.

> <font color='purple'>**1. What reference unit price should “expensive snack” use?**</font>

**27.58** rupees from the full table, not a five-row clipboard average.

> <font color='purple'>**2. How many lines spend above the mean line total?**</font>

```sql
SELECT COUNT(*) AS above_avg_lines
FROM campus_snack_orders AS o
WHERE o.qty * o.unit_price_rupees > (
  SELECT AVG(qty * unit_price_rupees) FROM campus_snack_orders);
```

**Output**

```
above_avg_lines
---------------
43             
```

#### <font color='#c2410c'>Code Explanation</font>

- **Topic 4** pattern: uncorrelated average line spend, then **COUNT** of lines above it—answers the opening poll.

> <font color='purple'>**3. Which block beat mean block revenue without using the wrong mean?**</font>

Only **BLOCK-B** (**3799**) clears **3378**; comparing blocks to **84.45** was the slide bug.

### <font color='green'>Outcome</font>

| | Line-grain “above average” | Block-grain “above average” |
|:--|:-:|:-:|
| Reference mean | **84.45** rupees per line | **3378** rupees per block total |
| Rows or groups above mean | **43** lines | **1** block (**BLOCK-B**) |
| Meera’s wrong shortcut | Compared blocks to **84.45** | Used a five-row price average |

> <font color='green'>**Therefore,**</font> match the subquery’s average to the same grain as the row you judge—line, block, or unit price—before you tell captains who spent “above average.”

> <font color="red">**🎯 Instructor Note**</font> Reveal poll answer **43** lines; **60** and **77** count the wrong slice or double-count.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Write a subquery to compute an intermediate result | Nest **SELECT** in **FROM** or parentheses to store one **AVG** before the outer query runs |
| Use subqueries in WHERE and in the SELECT list | Filter against a scalar **AVG**; fetch **food_group** per row without widening the join |
| Distinguish a correlated from an uncorrelated subquery, by example | **block_code** inside the inner **WHERE** recomputes per row; table **AVG** runs once |
| Answer a question such as customers who spend above the average | Compare **qty * unit_price_rupees** to one nested mean; **COUNT** or **ORDER BY** lists the winners |
| **Practical value** | Treasurers trust your SQL when “above average” uses one clear number at the right level |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.