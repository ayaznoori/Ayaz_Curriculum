# <font color='#1d4ed8'>Lecture Script: Subqueries</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | One number from an inner query | Write a subquery to compute an intermediate result | 28 |
| 2 | Brackets in WHERE and SELECT | Use subqueries in WHERE and in the SELECT list | 30 |
| 3 | Block average vs table average | Distinguish a correlated from an uncorrelated subquery, by example | 30 |
| 4 | Students above mean spend | Answer a question such as customers who spend above the average | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on **27.58** avg unit price; Topic 4 on **STU-03** at **824** rupees vs the student average near **423**.

---

## <font color='blue'>Scenario</font>

| Notebook habit | SQL habit |
|:--|:--|
| Mentor copies the mean qty into every filter cell | One inner `SELECT AVG(qty)` runs once |
| Food group looked up by hand from the menu print | Scalar subquery in the `SELECT` list |
| "Above average for Block-B" guessed from one row | Correlated subquery compares each row to its block mean |

The **Haldiram's-style** counter now tags each line with **student_roll** on **`campus_snack_orders`** (**120** rows), still beside **`campus_snack_menu`**. Load **`data/campus_snack_analytics.sql`**.

> <font color="red">**🎯 Instructor Note**</font> Haldiram's is only the setting. **MySQL 8.0** or **SQLite**; chat date **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Treasurer Anil filtered "price above average" using a mean he typed as **30** when the table mean is **27.58**. He pasted **food_group** from the menu card into every row by hand and missed **veg muffin** lines. For Block-B he compared qty to the whole-table average and cleared trays that were big only for their own block. The alumni spend list kept every student because he forgot a subquery around the per-student totals.

> <font color='purple'>**When the notebook mean and SQL disagree, is the inner query wrong, in the wrong clause, or correlated when it should not be?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "How many order lines beat the average line total **qty × unit_price_rupees**: **36**, **43**, or **50**?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

Last session you joined **`campus_snack_orders`** to **`campus_snack_menu`** with **INNER** and **LEFT JOIN**. A **subquery** is a complete `SELECT` in round brackets that runs inside another query.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Scalar subquery in `SELECT` or `HAVING` | One value from an inner query |
| 2 | Subquery in `WHERE`, subquery in `SELECT` list | Filter or attach one lookup column |
| 3 | Correlated `WHERE` with outer alias | Inner query depends on the current row |
| 4 | Derived table in `FROM` inside `HAVING` | Compare group totals to a table mean |

---

## <font color='blue'>How: Walking Through the Bracket Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Intermediate<br>number"] --> B["Topic 2<br>WHERE and<br>SELECT"]
    B --> C["Topic 3<br>Correlated<br>filter"]
    C --> D["Topic 4<br>Above avg<br>spend"]
    D --> E["Closing<br>Fair<br>list"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: One Number from an Inner Query</font> `28 min`

> <font color='purple'>**What is the true average unit price without typing it into a calculator?**</font>

### <font color='green'>Example: average unit price as an intermediate result</font>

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

- The inner result **27.58** is the benchmark for "expensive" snacks.
- You can nest the same `SELECT` inside brackets wherever one number is needed.

### <font color='green'>Extending it: count lines above the average line total</font>

```sql
SELECT COUNT(*) AS above_avg_lines
FROM campus_snack_orders AS o
WHERE o.qty * o.unit_price_rupees >
  (SELECT AVG(o2.qty * o2.unit_price_rupees) FROM campus_snack_orders AS o2);
```

**Output**

```
above_avg_lines
---------------
43             
```

<p align="center"><img src="images/02_above_avg_line_count.png" alt="Bar chart comparing 120 total order lines to 43 lines above the average line rupees" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** What does a scalar subquery return?

**Options:**
- A) Exactly one row and one column
- B) A new physical table on disk
- C) Only null values
- D) Always more rows than the outer query

**Correct Answer:** A

**Explanation:**
- **A)** Correct — one value, such as an average.
- **B)** Wrong — no table is created unless you use `CREATE`.
- **C)** Wrong — aggregates return numbers unless all inputs are null.
- **D)** Wrong — the inner query can return one row.

---

## <font color='blue'>Topic 2: Brackets in WHERE and SELECT</font> `30 min`

> <font color='purple'>**How do you list pricey snacks and attach food_group without a join in the FROM clause?**</font>

### <font color='green'>Example: WHERE with a subquery average</font>

```sql
SELECT order_id, snack_name, unit_price_rupees
FROM campus_snack_orders
WHERE unit_price_rupees > (SELECT AVG(unit_price_rupees) FROM campus_snack_orders)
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

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect only **45**-rupee lines at the top; muffin lines stay out if their unit price is below the mean.

#### <font color='#c2410c'>Code Explanation</font>

- The inner `SELECT AVG(...)` runs first and yields **27.58**.
- The outer query keeps rows strictly above that benchmark.

### <font color='green'>Extending it: food_group in the SELECT list</font>

```sql
SELECT o.order_id, o.snack_name,
  (SELECT food_group FROM campus_snack_menu AS m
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

### <font color='purple'>Quiz 2</font>

**Question:** Where can a subquery legally sit in this lecture?

**Options:**
- A) Only after `ORDER BY`
- B) In `WHERE` or the `SELECT` list
- C) Only inside `INSERT` values
- D) Only in `DROP TABLE`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — `ORDER BY` is not where filters live.
- **B)** Correct — both placements are taught here.
- **C)** Wrong — not the focus of this session.
- **D)** Wrong — `DROP` does not take a `SELECT` list.

---

## <font color='blue'>Topic 3: Block Average vs Table Average</font> `30 min`

> <font color='purple'>**When should qty be compared to the whole table instead of to its own block?**</font>

### <font color='green'>Example: uncorrelated table average qty</font>

```sql
SELECT AVG(qty) AS table_avg_qty
FROM campus_snack_orders;
```

**Output**

```
table_avg_qty
-------------
3.02         
```

#### <font color='#c2410c'>Logic Explanation</font>

- This inner query ignores the outer row — it is **uncorrelated**.
- The same **3.02** would filter every block the same way if you used it in `WHERE o.qty > (…)`.

### <font color='green'>Extending it: correlated qty above block mean</font>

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

<p align="center"><img src="images/04_avg_qty_by_block.png" alt="Bar chart of average qty per hostel block used as correlated subquery benchmarks" width="900"></p>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> The inner query mentions **`o.block_code`**, so the average restarts for each block — that is the correlated pattern.

### <font color='purple'>Quiz 3</font>

**Question:** What makes the qty filter correlated?

**Options:**
- A) It uses `ORDER BY` on snack_name
- B) The inner query references `o.block_code` from the outer row
- C) It returns more than one column
- D) It runs only on **veg muffin** rows

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — sort order does not define correlation.
- **B)** Correct — the inner average is per block of the current row.
- **C)** Wrong — column count does not matter.
- **D)** Wrong — all snacks are eligible.

---

## <font color='blue'>Topic 4: Students Above Mean Spend</font> `22 min`

> <font color='purple'>**Which student rolls spent more than the typical student this month?**</font>

### <font color='green'>Example: HAVING with a subquery on student totals</font>

```sql
SELECT student_roll, SUM(qty * unit_price_rupees) AS spend
FROM campus_snack_orders
GROUP BY student_roll
HAVING spend > (
  SELECT AVG(t) FROM (
    SELECT SUM(qty * unit_price_rupees) AS t
    FROM campus_snack_orders
    GROUP BY student_roll))
ORDER BY spend DESC, student_roll
LIMIT 6;
```

**Output**

```
student_roll  spend
------------  -----
STU-03        824  
STU-18        770  
STU-10        539  
STU-17        517  
STU-21        493  
STU-23        480  
```

#### <font color='#c2410c'>Code Explanation</font>

- The inner derived table lists one spend total per **student_roll**.
- `AVG(t)` is the fair "typical student" benchmark; **HAVING** keeps rolls above it.

<p align="center"><img src="images/03_top_student_spend.png" alt="Bar chart of top student spends with a dashed line at the average student spend from a subquery" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Why nest `SELECT SUM … GROUP BY student_roll` inside `AVG`?

**Options:**
- A) To sort students alphabetically
- B) To delete muffin orders
- C) To average one total per student, not one row per line
- D) To replace **GROUP BY** on the outer query

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — sort is from `ORDER BY`.
- **B)** Wrong — no rows are deleted.
- **C)** Correct — each student contributes one spend value to the mean.
- **D)** Wrong — the outer query still groups by **student_roll**.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Anil runs one script: inner averages for benchmarks, **WHERE** and **SELECT** subqueries for filters and lookups, correlated filters for block-fair qty cuts, and a student **HAVING** list tied to a true mean spend.

> <font color='purple'>**How many lines beat the average line total?**</font>

```sql
SELECT COUNT(*) AS above_avg_lines
FROM campus_snack_orders AS o
WHERE o.qty * o.unit_price_rupees >
  (SELECT AVG(qty * unit_price_rupees) FROM campus_snack_orders);
```

**Output**

```
above_avg_lines
---------------
43             
```

### <font color='green'>Outcome</font>

| | Notebook | Subquery SQL |
|:--|:-:|:-:|
| Mean unit price | **30** typed | **27.58** from one query |
| Food group on order **2** | Guessed savoury | Blank — muffin missing on menu |
| Big qty for Block-B only | Compared to table | Correlated block **AVG** |
| Alumni spend list | Everyone kept | **6** rolls above mean in the sample |

> <font color='green'>**Therefore,**</font> the desk lets SQL compute intermediate numbers once, places brackets on purpose, and separates correlated block logic from table-wide averages.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **43** lines above the average line total.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Write a subquery to compute an intermediate result | **AVG(unit_price_rupees)** yields **27.58** without hand entry |
| Use subqueries in WHERE and in the SELECT list | Price filter and per-row **food_group** lookup |
| Distinguish a correlated from an uncorrelated subquery, by example | **`o.block_code`** inside the inner `WHERE` restarts the mean |
| Answer a question such as customers who spend above the average | **STU-03** at **824** rupees clears the student **HAVING** bar |
| **Practical value** | Hostel treasurers stop fair-share mistakes on block and student lists |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.