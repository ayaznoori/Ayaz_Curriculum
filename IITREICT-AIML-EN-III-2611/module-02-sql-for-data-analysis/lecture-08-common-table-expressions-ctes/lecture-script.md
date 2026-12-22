# <font color='#1d4ed8'>Lecture Script: Common Table Expressions (CTEs)</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Name the first intermediate step | Use a CTE to structure a complex query into readable steps | 30 |
| 2 | Replace nested filters with a label | Rewrite a nested subquery as a clearer CTE | 30 |
| 3 | Feed one CTE into the next | Chain multiple CTEs in one query | 28 |
| 4 | Join, filter, aggregate in order | Build a stepwise analytical query with CTEs | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on **line_totals** and **84.45**; Topic 3 on **BLOCK-B** at **3799**; Topic 4 on **60** savoury lines and **2482** block savoury lead.

---

## <font color='blue'>Scenario</font>

Treasurer Anil opens Meera’s export the night before the captain chat. Parentheses for nested **SELECT** blocks run wider than the snack column, so he cannot tell whether she computed a line average or a block average. He asks her to rewrite the same numbers as **named steps**—**line_totals**, **avg_line**, **per_block**—that read downward like tray labels at the **Haldiram's-style** desk. The invented log still lives in **campus_snack_orders** (**120** rows) with **campus_snack_menu** and **campus_hostel_blocks** from **campus_snack_joins.sql**.

> <font color="red">**🎯 Instructor Note**</font> Haldiram's is only the setting. Load `data/campus_snack_joins.sql` in **SQLite** or **MySQL 8.0+**. Chat review date **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Meera emailed one nested query to prove **BLOCK-B** spent “above average,” but the file hid **AVG** inside **HAVING** brackets six levels deep. Anil rejected the export, captains prepped slides from a calculator, and **veg sandwich** revenue on the savoury report was counted twice because another volunteer re-ran only the inner **JOIN** slice by hand.

> <font color='purple'>**When the desk disagrees, is the math wrong—or is the nested SQL too hard to audit line by line?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "How many order lines are **savoury** after **INNER JOIN** to the menu: **60**, **43**, or **120**?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

Nested **SELECT** blocks can filter in **WHERE** and decorate the **SELECT** list on the same **120** rows. Here each intermediate result gets a clear name with **WITH** … **AS** before the final **SELECT**, like tray labels Anil can read top to bottom.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | **WITH** single CTE | Label line totals, then aggregate in the outer query |
| 2 | CTE rewrite of nested filter | Move **AVG** into **avg_line**, compare in plain **WHERE** |
| 3 | Comma-chained CTEs | **per_block** feeds **avg_block** for “above mean block rev” |
| 4 | Analytical pipeline CTEs | **JOIN** menu, filter **food_group**, **GROUP BY** snack or block |

---

## <font color='blue'>How: Walking Through Readable Snack Steps</font>

```mermaid
flowchart LR
    A["Topic 1<br>line_totals<br>CTE"] --> B["Topic 2<br>avg_line<br>rewrite"]
    B --> C["Topic 3<br>per_block<br>chain"]
    C --> D["Topic 4<br>savoury<br>pipeline"]
    D --> E["Closing<br>named<br>steps"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Name the First Intermediate Step</font> `30 min`

> <font color='purple'>**What rupee figure should every “big tray” line share before we filter?**</font>

A **CTE** (common table expression) is a named step you declare with **WITH** … **AS** at the start of one query. Think of **line_totals** as a tray label: it lists each order’s rupees before you average or filter. The desk reads “compute lines, then take the mean” without hunting through nested brackets.

### <font color='green'>Example: average line spend from a named CTE</font>

> <font color='purple'>**What is the mean of qty × unit_price_rupees when line totals live in **line_totals**?**</font>

The next query builds **line_totals**, then returns the rounded average **line_rupees** in the outer **SELECT**.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect one row **84.45**—same mean line total as the subquery session, now with a readable **WITH** block.

```sql
WITH line_totals AS (
  SELECT order_id, qty * unit_price_rupees AS line_rupees
  FROM campus_snack_orders)
SELECT ROUND(AVG(line_rupees), 2) AS avg_line_rupees
FROM line_totals;
```

**Output**

```
avg_line_rupees
---------------
84.45          
```

#### <font color='#c2410c'>Code Explanation</font>

- **WITH line_totals AS** defines a temporary named result set for this one statement.
- The outer **SELECT** only aggregates; readers see “compute lines, then average” in two beats.

> <font color='green'>**Result**</font> The desk’s shared mean line spend is **84.45** rupees, unchanged from nesting—only clearer.

### <font color='green'>Extending it: filter big trays inside the CTE pipeline</font>

> <font color='purple'>**Which three lines clear ₹200 once **line_rupees** is already named?**</font>

```sql
WITH line_totals AS (
  SELECT order_id, snack_name, qty * unit_price_rupees AS line_rupees
  FROM campus_snack_orders)
SELECT order_id, snack_name, line_rupees FROM line_totals
WHERE line_rupees > 200 ORDER BY line_rupees DESC, order_id LIMIT 3;
```

**Output**

```
order_id  snack_name    line_rupees
--------  ------------  -----------
2         veg muffin    304        
16        veg sandwich  225        
41        veg sandwich  225        
```

> <font color='green'>**Result**</font> The muffin birthday tray (**304**) and two sandwich lines (**225**) surface without recomputing **qty × unit_price_rupees** in the outer **WHERE**.

> <font color='#b45309'>**Common mistake**</font> Putting **WHERE line_rupees > 200** inside the CTE when the next step still needs all lines—filter only when the later step agrees.

### <font color='purple'>Quiz 1</font>

**Question:** In MySQL 8.0 or SQLite, which clause **must** appear immediately before the CTE name?

**Options:**
- A) **GROUP BY**
- B) **WITH**
- C) **HAVING**
- D) **DISTINCT**

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — **GROUP BY** runs inside the CTE body, not as the introducer.
- **B)** Correct — **WITH avg AS (** starts the named step.
- **C)** Wrong — **HAVING** filters groups after aggregation, not the CTE header.
- **D)** Wrong — **DISTINCT** deduplicates columns; it does not name a CTE.

---

## <font color='blue'>Topic 2: Replace Nested Filters with a Label</font> `30 min`

> <font color='purple'>**Can we count above-average lines without four closing parentheses?**</font>

A nested filter in **WHERE** can be correct but hard to audit when **AVG** sits deep inside parentheses. You can move that mean into a CTE named **avg_line** and compare in plain **WHERE**. The matching row count stays the same; only the layout becomes easier for Anil to sign.

### <font color='green'>Example: count above-average lines with nested AVG</font>

> <font color='purple'>**How many lines beat the table mean when **AVG** stays nested?**</font>

The next query counts lines whose line spend beats the mean from one nested **AVG** inside **WHERE**.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **43**—learners should recognize the subquery pattern before the rewrite.

```sql
SELECT COUNT(*) AS above_avg_lines
FROM campus_snack_orders
WHERE qty * unit_price_rupees > (
  SELECT AVG(qty * unit_price_rupees) FROM campus_snack_orders);
```

**Output**

```
above_avg_lines
---------------
43             
```

#### <font color='#c2410c'>Code Explanation</font>

- The inner **SELECT** runs once and returns one mean line value.
- The outer **COUNT** tallies rows above that mean—correct but hard to annotate in chat.

> <font color='green'>**Result**</font> **43** of **120** lines are above-average spenders—the same statistic Meera hid in brackets.

### <font color='green'>Extending it: rewrite as **avg_line** CTE</font>

> <font color='purple'>**Does **avg_line** change the count?**</font>

```sql
WITH avg_line AS (
  SELECT AVG(qty * unit_price_rupees) AS cut FROM campus_snack_orders)
SELECT COUNT(*) AS above_avg_lines FROM campus_snack_orders
WHERE qty * unit_price_rupees > (SELECT cut FROM avg_line);
```

**Output**

```
above_avg_lines
---------------
43             
```

#### <font color='#c2410c'>Code Explanation</font>

- **avg_line** holds the intermediate mean; mentors read the label before the filter.
- **(SELECT cut FROM avg_line)** is still a scalar pick, but the heavy **AVG** logic is no longer nested in **WHERE**.

> <font color='green'>**Result**</font> The readable rewrite returns **43**—proof that CTEs reorganize, not replace, correct math.

<p align="center"><img src="images/01_above_avg_cte_count.png" alt="Bar chart comparing 120 total order lines to 43 lines above average line rupees after CTE rewrite" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Meera rewrites a nested **WHERE** filter as **WITH avg_line AS (...)**. The row count should—

**Options:**
- A) Drop to zero always
- B) Double every time
- C) Stay the same when logic matches
- D) Become **120** always

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — a label does not delete matching rows by itself.
- **B)** Wrong — CTEs are not a join; they do not duplicate facts.
- **C)** Correct — same predicate grain, same **43** lines here.
- **D)** Wrong — only every row matches if the filter is always true.

---

## <font color='blue'>Topic 3: Feed One CTE into the Next</font> `28 min`

> <font color='purple'>**Which block clears mean block revenue when the mean is its own named step?**</font>

You can **chain** CTEs in one statement by placing a comma after each **WITH** step. **per_block** holds each wing’s revenue total; **avg_block** averages those three totals. The final **SELECT** filters block rows above that named mean without retyping the **SUM**.

### <font color='green'>Example: **per_block** then **avg_block**</font>

> <font color='purple'>**Who beats the average of the three block totals?**</font>

The next query names block totals in **per_block**, averages them in **avg_block**, then lists blocks whose revenue is above that mean.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect one row **BLOCK-B** at **3799**; mean near **3378**.

```sql
WITH per_block AS (
  SELECT block_code, SUM(qty * unit_price_rupees) AS block_rev
  FROM campus_snack_orders GROUP BY block_code),
avg_block AS (SELECT AVG(block_rev) AS mean_rev FROM per_block)
SELECT block_code, block_rev FROM per_block
WHERE block_rev > (SELECT mean_rev FROM avg_block)
ORDER BY block_rev DESC, block_code;
```

**Output**

```
block_code  block_rev
----------  ---------
BLOCK-B     3799     
```

#### <font color='#c2410c'>Code Explanation</font>

- **per_block** materializes the three revenue totals Anil cares about.
- **avg_block** reads only **per_block**—the second CTE depends on the first via the comma chain.
- The outer query filters block rows above **mean_rev** without retyping the **SUM**.

> <font color='green'>**Result**</font> Only **BLOCK-B** clears the block-level mean—fair wording for captain slides.

<p align="center"><img src="images/02_block_rev_chain_cte.png" alt="Bar chart of block revenue with dashed mean line highlighting BLOCK-B above average" width="900"></p>

### <font color='green'>Extending it: add **mean_block_rev** to the SELECT list</font>

> <font color='purple'>**What mean block revenue should print beside **BLOCK-B**?**</font>

```sql
WITH per_block AS (
  SELECT block_code, SUM(qty * unit_price_rupees) AS block_rev
  FROM campus_snack_orders GROUP BY block_code),
avg_block AS (SELECT ROUND(AVG(block_rev), 2) AS mean_block_rev FROM per_block)
SELECT p.block_code, p.block_rev, a.mean_block_rev
FROM per_block p, avg_block a
WHERE p.block_rev > a.mean_block_rev ORDER BY p.block_rev DESC;
```

**Output**

```
block_code  block_rev  mean_block_rev
----------  ---------  --------------
BLOCK-B     3799       3378.0        
```

> <font color='green'>**Result**</font> Captains see both the winner and the cutoff (**3378**) in one grid.

> <font color='#b45309'>**Common mistake**</font> Forgetting the comma between CTE names—only the last CTE may sit directly before the main **SELECT**.

### <font color='purple'>Quiz 3</font>

**Question:** Once **WITH per_block AS (...)** is written, the next CTE **avg_block** must be separated by—

**Options:**
- A) A comma after the closing parenthesis of **per_block**
- B) A second semicolon mid-query
- C) **ORDER BY** between definitions
- D) **DROP TABLE per_block**

**Correct Answer:** A

**Explanation:**
- **A)** Correct — comma chains CTEs in one statement.
- **B)** Wrong — one statement ends at the final semicolon.
- **C)** Wrong — **ORDER BY** belongs after the outer **SELECT**, not between CTEs.
- **D)** Wrong — CTEs are not physical tables to drop.

---

## <font color='blue'>Topic 4: Join, Filter, Aggregate in Order</font> `22 min`

> <font color='purple'>**Which savoury snack and block should Anil quote after three readable steps?**</font>

A stepwise report uses one CTE per move: join orders to the menu, keep **savoury**, then **GROUP BY** snack or **block_code**. Each name is a checkpoint Anil can scroll through before the captain slide. Join, filter, and aggregate stay in order instead of one tangled bracket.

### <font color='green'>Example: count savoury lines after **joined** CTE</font>

> <font color='purple'>**How many lines are **savoury** on the menu card join?**</font>

The next query builds **joined** from orders and the menu, then counts rows where **food_group** is **savoury**.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **60**—orders for **veg muffin** miss the menu and drop out of **INNER JOIN**.

```sql
WITH joined AS (
  SELECT o.order_id, m.food_group FROM campus_snack_orders o
  INNER JOIN campus_snack_menu m ON m.snack_name = o.snack_name)
SELECT COUNT(*) AS savoury_line_count FROM joined WHERE food_group = 'savoury';
```

**Output**

```
savoury_line_count
------------------
60                
```

#### <font color='#c2410c'>Code Explanation</font>

- **joined** is the audit slice Anil wanted visible before any filter.
- The outer **COUNT** answers the poll grain: menu-labelled savoury lines only.

> <font color='green'>**Result**</font> **60** savoury lines—not **43** (above-average spend) and not **120** (includes drinks and unlisted muffins).

### <font color='green'>Extending it: top savoury snacks, then blocks</font>

> <font color='purple'>**Who leads savoury revenue by snack and by block?**</font>

```sql
WITH joined AS (
  SELECT o.snack_name, m.food_group, o.qty * o.unit_price_rupees AS line_rupees
  FROM campus_snack_orders o INNER JOIN campus_snack_menu m ON m.snack_name = o.snack_name),
savoury AS (SELECT snack_name, line_rupees FROM joined WHERE food_group = 'savoury'),
by_snack AS (SELECT snack_name, SUM(line_rupees) AS snack_rev FROM savoury GROUP BY snack_name)
SELECT snack_name, snack_rev FROM by_snack ORDER BY snack_rev DESC, snack_name LIMIT 5;
```

**Output**

```
snack_name    snack_rev
------------  ---------
veg sandwich  1980     
kachori       1350     
namkeen mix   1288     
samosa        700      
vada pav      525      
```

```sql
WITH j AS (
  SELECT o.block_code, o.qty * o.unit_price_rupees AS lr, m.food_group
  FROM campus_snack_orders o JOIN campus_snack_menu m USING (snack_name)),
s AS (SELECT block_code, lr FROM j WHERE food_group = 'savoury'),
b AS (SELECT block_code, SUM(lr) AS savoury_rev FROM s GROUP BY block_code)
SELECT block_code, savoury_rev FROM b ORDER BY savoury_rev DESC, block_code;
```

**Output**

```
block_code  savoury_rev
----------  -----------
BLOCK-B     2482       
BLOCK-A     1706       
BLOCK-C     1655       
```

#### <font color='#c2410c'>Code Explanation</font>

- Each CTE adds one analytical move: join → keep savoury → aggregate.
- **veg sandwich** at **1980** and **BLOCK-B** at **2482** become slide-ready facts.

> <font color='green'>**Result**</font> East-wing **BLOCK-B** leads savoury spend; captains can trace every step by CTE name.

<p align="center"><img src="images/03_top_savoury_snack_rev.png" alt="Horizontal bar chart of top five savoury snacks by revenue led by veg sandwich at 1980" width="900"></p>

<p align="center"><img src="images/04_savoury_rev_by_block.png" alt="Bar chart of savoury revenue by block with BLOCK-B highest at 2482 above mean line" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** After the three-step savoury pipeline, which block should Anil highlight for highest savoury revenue?

**Options:**
- A) **BLOCK-A** at **1706**
- B) **BLOCK-C** only
- C) **BLOCK-B** at **2482**
- D) **BLOCK-D**

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — **BLOCK-A** is second, not first.
- **B)** Wrong — **BLOCK-C** is lowest of the three ordering blocks.
- **C)** Correct — **2482** rupees savoury total on the joined log.
- **D)** Wrong — **BLOCK-D** has no orders in this teaching set.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Meera’s bug was readability: captains could not audit nested **AVG** brackets, so they re-counted joins by hand and doubled sandwich money. **WITH** keeps the same **84.45** line mean, **43** above-average lines, and **BLOCK-B** block win—each in a labeled step Anil can scroll through.

> <font color='purple'>**1. Did nested math change when we renamed steps?**</font>

No. **avg_line** still yields **43** above-average lines; **per_block** still leaves only **BLOCK-B** above **3378**.

> <font color='purple'>**2. How many savoury lines answer the opening poll?**</font>

```sql
WITH joined AS (
  SELECT m.food_group FROM campus_snack_orders o
  INNER JOIN campus_snack_menu m ON m.snack_name = o.snack_name)
SELECT COUNT(*) AS savoury_line_count FROM joined WHERE food_group = 'savoury';
```

**Output**

```
savoury_line_count
------------------
60                
```

#### <font color='#c2410c'>Code Explanation</font>

- Topic 4’s first CTE pattern answers **60** savoury menu lines—not **43** spend outliers.

> <font color='purple'>**3. Which named pipeline should go on the captain slide?**</font>

**joined → savoury → by_snack** for **veg sandwich** **1980**; **j → s → b** for **BLOCK-B** **2482** savoury revenue.

### <font color='green'>Outcome</font>

| | Nested habit | CTE habit |
|:--|:--|:--|
| Above-average line count | **43** hidden in **WHERE** | **43** with **avg_line** visible |
| Block above mean revenue | One bracket soup | **per_block**, **avg_block**, one filter row |
| Savoury audit | Hand-copied join slice | **joined** CTE with **60** countable lines |
| Captain trust | Slides from calculators | Slides from step labels |

> <font color='green'>**Therefore,**</font> when treasurers must sign the export, name every intermediate table so each average and filter can be read top to bottom without counting parentheses.

> <font color="red">**🎯 Instructor Note**</font> Reveal poll answer **60** savoury lines; **43** is above-average spend; **120** ignores the menu join.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Use a CTE to structure a complex query into readable steps | **WITH line_totals AS** separates “compute line_rupees” from the final **AVG** or **WHERE** |
| Rewrite a nested subquery as a clearer CTE | **avg_line** holds the mean; **COUNT** stays **43** when logic matches |
| Chain multiple CTEs in one query | Comma-link **per_block** to **avg_block** to flag **BLOCK-B** **3799** |
| Build a stepwise analytical query with CTEs | **JOIN**, savoury filter, then **GROUP BY** snack or block for slide-ready **1980** and **2482** |
| **Practical value** | Mentors approve exports they can audit line by line before the Haldiram's-style desk opens |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.