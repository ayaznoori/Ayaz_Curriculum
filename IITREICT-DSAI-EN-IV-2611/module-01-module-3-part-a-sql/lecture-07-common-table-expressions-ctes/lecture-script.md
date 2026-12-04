# <font color='#1d4ed8'>Lecture Script: Common Table Expressions (CTEs)</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Name the first step with WITH | Use a CTE to structure a complex query into readable steps | 28 |
| 2 | Replace buried brackets | Rewrite a nested subquery as a clearer CTE | 30 |
| 3 | Pipe revenue then filter | Chain multiple CTEs in one query | 30 |
| 4 | Line totals by food group | Build a stepwise analytical query with CTEs | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 proves **43** = **43**; Topic 3 on **veg sandwich** **1980** revenue; Topic 4 on savoury **97.4** avg line rupees.

---

## <font color='blue'>Scenario</font>

Volunteer Kiran inherited a treasurer script with five closing brackets in a row. Every mentor chat thread asked which `SELECT` ran first. The **Haldiram's-style** desk keeps **`campus_snack_analytics.sql`**: **120** order lines with **student_roll**, plus **`campus_snack_menu`**. A **WITH** clause gives each step a readable name before the final `SELECT`.

> <font color="red">**🎯 Instructor Note**</font> Haldiram's is only the setting. Load **`data/campus_snack_analytics.sql`**. Chat date **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Kiran pasted a nested average inside `WHERE` and could not tell whether the filter or the aggregate ran first. She duplicated the same `SUM(qty * unit_price_rupees)` expression in three places to build a snack revenue list, and one copy forgot the muffin lines. When she tried to chain steps, she nested subqueries until MySQL Workbench scrolled off the page.

> <font color='purple'>**When a report needs three clear stages, how do you name each stage without losing the same numbers as nested brackets?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "How many snacks have total revenue at least **400** rupees after a chained CTE: **7**, **9**, or **11**?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

Last session you placed subqueries in `WHERE`, `SELECT`, and `HAVING`. A **CTE** starts with **`WITH name AS (SELECT …)`** and lets the next clause read **`name`** like a temporary table for this query only.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `WITH … AS` | Label the first intermediate result |
| 2 | CTE vs nested `WHERE` | Same count, fewer buried brackets |
| 3 | Chained `WITH` | Pipe revenue, then filter **big** snacks |
| 4 | Multi-step analytics | Line rupees → menu join → group average |

---

## <font color='blue'>How: Walking Through the Named Steps Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>WITH<br>avg_line"] --> B["Topic 2<br>Rewrite<br>nested"]
    B --> C["Topic 3<br>Chain<br>CTEs"]
    C --> D["Topic 4<br>Stepwise<br>report"]
    D --> E["Closing<br>Readable<br>SQL"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Name the First Step with WITH</font> `28 min`

> <font color='purple'>**How do you label the average line total before filtering orders?**</font>

### <font color='green'>Example: avg_line CTE then filter</font>

```sql
WITH avg_line AS (
  SELECT AVG(qty * unit_price_rupees) AS avg_rupees
  FROM campus_snack_orders)
SELECT COUNT(*) AS above_avg
FROM campus_snack_orders AS o, avg_line
WHERE o.qty * o.unit_price_rupees > avg_line.avg_rupees;
```

**Output**

```
above_avg
---------
43       
```

#### <font color='#c2410c'>Code Explanation</font>

- **`WITH avg_line AS (...)`** runs first and returns one row **avg_rupees**.
- The final `SELECT` reads **`avg_line`** like a one-row helper table.

<p align="center"><img src="images/02_nested_vs_cte_count.png" alt="Bar chart showing 43 above-average lines for nested subquery and WITH CTE" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** What keyword opens a CTE list?

**Options:**
- A) `GROUP BY`
- B) `WITH`
- C) `UNION`
- D) `HAVING`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — groups rows, does not name a step.
- **B)** Correct — **`WITH name AS (SELECT …)`** starts the chain.
- **C)** Wrong — stacks queries vertically.
- **D)** Wrong — filters groups after aggregation.

---

## <font color='blue'>Topic 2: Replace Buried Brackets</font> `30 min`

> <font color='purple'>**Does a CTE return the same row count as a nested subquery in WHERE?**</font>

### <font color='green'>Example: nested subquery version</font>

```sql
SELECT COUNT(*) AS above_avg
FROM campus_snack_orders AS o
WHERE o.qty * o.unit_price_rupees >
  (SELECT AVG(qty * unit_price_rupees) FROM campus_snack_orders);
```

**Output**

```
above_avg
---------
43       
```

### <font color='green'>Extending it: rewrite with avg_line</font>

The Topic 1 query is the readable rewrite — same **43** rows.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect identical counts; only readability changes.

### <font color='purple'>Quiz 2</font>

**Question:** Why rewrite nested brackets as a CTE?

**Options:**
- A) To force fewer rows than the nested version
- B) To skip the join to the menu card
- C) To name the intermediate result for readers
- D) To delete the WHERE clause

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — logic stays the same.
- **B)** Wrong — joins are independent.
- **C)** Correct — **`avg_line`** documents the step.
- **D)** Wrong — the filter still belongs in `WHERE`.

---

## <font color='blue'>Topic 3: Pipe Revenue Then Filter</font> `30 min`

> <font color='purple'>**Which snacks clear a ₹400 revenue floor after one grouped step?**</font>

### <font color='green'>Example: revenue then big CTEs</font>

```sql
WITH revenue AS (
  SELECT snack_name, SUM(qty * unit_price_rupees) AS rev
  FROM campus_snack_orders
  GROUP BY snack_name),
big AS (
  SELECT snack_name, rev FROM revenue WHERE rev >= 400)
SELECT snack_name, rev
FROM big
ORDER BY rev DESC, snack_name
LIMIT 5;
```

**Output**

```
snack_name    rev 
------------  ----
veg sandwich  1980
mango juice   1600
kachori       1350
namkeen mix   1288
masala chai   825 
```

#### <font color='#c2410c'>Code Explanation</font>

- **`revenue`** holds one row per snack.
- **`big`** applies the floor without repeating the **`SUM`**.

<p align="center"><img src="images/01_big_snack_revenue.png" alt="Horizontal bar chart of top snacks with revenue at least 400 rupees from chained CTE" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** How do you chain a second CTE after the first?

**Options:**
- A) `WITH revenue AS (...), big AS (...)` in one header
- B) Two separate database files
- C) `DROP TABLE` between steps
- D) `ORDER BY` before `WITH`

**Correct Answer:** A

**Explanation:**
- **A)** Correct — comma-separated names in one **`WITH`** list.
- **B)** Wrong — one query, one script run.
- **C)** Wrong — CTEs are not physical tables.
- **D)** Wrong — **`WITH`** must lead the statement.

---

## <font color='blue'>Topic 4: Line Totals by Food Group</font> `22 min`

> <font color='purple'>**What is the average line rupees per food_group after joining the menu?**</font>

### <font color='green'>Example: line, tagged, then average</font>

```sql
WITH line AS (
  SELECT snack_name, qty * unit_price_rupees AS line_rupees
  FROM campus_snack_orders),
tagged AS (
  SELECT l.line_rupees, m.food_group
  FROM line AS l INNER JOIN campus_snack_menu AS m
    ON m.snack_name = l.snack_name)
SELECT food_group, ROUND(AVG(line_rupees), 1) AS avg_line
FROM tagged GROUP BY food_group ORDER BY avg_line DESC;
```

**Output**

```
food_group  avg_line
----------  --------
savoury     97.4    
drink       70.8    
bakery      38.4    
```

<p align="center"><img src="images/03_avg_line_by_group.png" alt="Bar chart of average line rupees by food group from stepwise CTE pipeline" width="900"></p>

<p align="center"><img src="images/04_cte_pipeline_rows.png" alt="Line chart showing 120 lines then 115 tagged lines then 3 food groups in CTE pipeline" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Why compute **`line_rupees`** in the first CTE?

**Options:**
- A) To remove **student_roll** from the table
- B) To define the metric once before grouping by **food_group**
- C) To replace **INNER JOIN** with **LEFT JOIN**
- D) To sort snacks alphabetically only

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — **`student_roll`** remains in the base table.
- **B)** Correct — one expression reused in later steps.
- **C)** Wrong — join type is unchanged.
- **D)** Wrong — sort is optional, not the reason.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Kiran's script reads top to bottom: **`avg_line`**, **`revenue`**, **`big`**, then **`line` → `tagged`**. Treasurers see the same **43** high lines and **9** snacks above **400** without bracket hunting.

```sql
WITH revenue AS (
  SELECT snack_name, SUM(qty * unit_price_rupees) AS rev
  FROM campus_snack_orders GROUP BY snack_name)
SELECT COUNT(*) AS big_snacks FROM revenue WHERE rev >= 400;
```

**Output**

```
big_snacks
----------
9         
```

> <font color='green'>**Therefore,**</font> **`WITH`** names each analytical step, rewrites nested filters cleanly, chains snack revenue cuts, and documents menu joins before **`GROUP BY`**.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **9** snacks at or above **400** rupees.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Use a CTE to structure a complex query into readable steps | **`avg_line`** holds the mean before the filter |
| Rewrite a nested subquery as a clearer CTE | **43** above-average lines in both styles |
| Chain multiple CTEs in one query | **`revenue`** then **`big`** lists top snacks |
| Build a stepwise analytical query with CTEs | Savoury avg line **97.4** after **`tagged`** |
| **Practical value** | Mentors debug treasurer SQL without redacting brackets |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.