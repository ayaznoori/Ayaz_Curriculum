# <font color='#1d4ed8'>Lecture Script: Aggregations, GROUP BY and HAVING</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Squash rows into one line of stats | Aggregate data with COUNT, SUM, AVG, MIN, and MAX | 30 |
| 2 | One row per snack or block | Group results by one or more categories<br>Interpret an aggregated summary | 30 |
| 3 | Revenue scoreboard with a floor | Summarise revenue by category for a retailer<br>Refine grouped results with HAVING | 28 |
| 4 | WHERE before GROUP BY, HAVING after | Distinguish WHERE from HAVING and apply each correctly | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on five functions; Topic 3 on **HAVING revenue >= 400**; Topic 4 on row filter before group filter.

---

## <font color='blue'>Scenario</font>

| Hand totals on chat | One SQL scoreboard |
|:--|:--|
| Mentor adds qty × price per snack in a calculator | **SUM(qty * unit_price_rupees)** by **snack_name** |
| Block captains argue whose block spent more | **GROUP BY block_code** revenue bars |
| "Only snacks above ₹400 total" checked by eye | **HAVING** on summed revenue |

The **Haldiram's-style** counter still uses **campus_snack_orders** (**120** rows). Revenue means **qty × unit_price_rupees** per row, summed by snack or block.

> <font color="red">**🎯 Instructor Note**</font> Haldiram's is only the setting. Load `data/campus_snack_orders.sql`. **SQLite** or **MySQL Workbench**; chat date **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Treasurer Anil summed snack money in a notebook and typed **veg sandwich** revenue as **400** rupees when the table shows **1980**. He filtered single rows with qty at least **3** after adding block totals, so captains thought **BLOCK-C** beat **BLOCK-A**. A **HAVING** clause was pasted into **WHERE**, and the query failed in front of the class.

> <font color='purple'>**When the snack scoreboard disagrees, is the aggregate wrong, the group wrong, or the filter in the wrong clause?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which block has highest revenue: A, B, or C?" Give learners 30 seconds to respond in chat. Reveal in Closing.

---

## <font color='blue'>What We Will Use</font>

The counter still uses **campus_snack_orders** for every sale line. Aggregation squashes many rows into one number; **GROUP BY** keeps one summary row per snack or block.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `COUNT`, `SUM`, `AVG`, `MIN`, `MAX` | One row of whole-table stats |
| 2 | `GROUP BY`, `ORDER BY` | Per-snack or per-block summaries |
| 3 | `SUM` revenue, `HAVING` | Drop snack groups below a rupee floor |
| 4 | `WHERE` vs `HAVING` | Row filter before groups; group filter after |

---

## <font color='blue'>How: Walking Through the Snack Revenue Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Aggregate<br>functions"] --> B["Topic 2<br>GROUP BY"]
    B --> C["Topic 3<br>Revenue<br>HAVING"]
    C --> D["Topic 4<br>WHERE vs<br>HAVING"]
    D --> E["Closing<br>Fair<br>board"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Squash Rows into One Line of Stats</font> `30 min`

> <font color='purple'>**What are count, total pieces, average qty, and min/max price on the full log?**</font>

Aggregate functions turn the whole snack log into one line of numbers. **COUNT** counts rows, **SUM** adds pieces, **AVG** finds the mean qty, and **MIN** and **MAX** show the cheapest and priciest single-item price on the slip.

### <font color='green'>Example: five aggregates on the whole table</font>

The query below returns one row with all five stats on every order in the log.

```sql
SELECT COUNT(*) AS orders, SUM(qty) AS pieces,
  ROUND(AVG(qty), 2) AS avg_qty,
  MIN(unit_price_rupees) AS min_price,
  MAX(unit_price_rupees) AS max_price
FROM campus_snack_orders;
```

**Output**

```
orders  pieces  avg_qty  min_price  max_price
------  ------  -------  ---------  ---------
120     362     3.02     12         45       
```

#### <font color='#c2410c'>Code Explanation</font>

- **COUNT(*)** counts all rows.
- **SUM(qty)** adds pieces; **AVG** is mean qty.
- **MIN** and **MAX** show price spread.

### <font color='purple'>Quiz 1</font>

**Question:** Which function adds every **qty** value?

**Options:**
- A) `COUNT(qty)`
- B) `SUM(qty)`
- C) `MAX(qty)`
- D) `LENGTH(qty)`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — counts rows or non-null values.
- **B)** Correct — **SUM** adds quantities.
- **C)** Wrong — picks the largest single qty.
- **D)** Wrong — string length, not aggregation.

---

## <font color='blue'>Topic 2: One Row per Snack or Block</font> `30 min`

> <font color='purple'>**Which snack names moved the most pieces, and what does each block spend?**</font>

**GROUP BY** splits the log into piles—one pile per snack name or per **block_code**—and runs **COUNT** or **SUM** on each pile. You get one summary row per group instead of **120** separate lines.

### <font color='green'>Example: GROUP BY snack_name</font>

The next query groups by **snack_name**, counts order lines and total pieces per snack, and shows the top six by pieces.

```sql
SELECT snack_name, COUNT(*) AS order_rows,
  SUM(qty) AS total_pieces
FROM campus_snack_orders
GROUP BY snack_name
ORDER BY total_pieces DESC, snack_name
LIMIT 6;
```

**Output**

```
snack_name     order_rows  total_pieces
-------------  ----------  ------------
masala chai    18          55          
namkeen mix    15          46          
kachori        17          45          
veg sandwich   11          44          
mango juice    14          40          
filter coffee  13          38          
```

> <font color='green'>**Result**</font> **masala chai** leads on **55** pieces—read the summary before arguing with the notebook.

<p align="center"><img src="images/03_pieces_by_snack.png" alt="Bar chart of total pieces ordered by snack name from SUM qty GROUP BY snack_name on 120 rows" width="900"></p>

### <font color='green'>Extending it: revenue by block_code</font>

```sql
SELECT block_code, SUM(qty * unit_price_rupees) AS block_revenue
FROM campus_snack_orders
GROUP BY block_code
ORDER BY block_revenue DESC;
```

**Output**

```
block_code  block_revenue
----------  -------------
BLOCK-B     3799         
BLOCK-A     3314         
BLOCK-C     3021         
```

<p align="center"><img src="images/02_block_revenue.png" alt="Bar chart of revenue by block code from SUM qty times unit price on campus snack orders" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** What does **GROUP BY snack_name** do?

**Options:**
- A) Sorts snacks alphabetically only
- B) Creates one summary row per snack name
- C) Deletes duplicate snacks from the table
- D) Renames snack_name

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — sorting needs **ORDER BY**.
- **B)** Correct — each group gets one output row.
- **C)** Wrong — table on disk stays unchanged.
- **D)** Wrong — use **AS** for rename.

---

## <font color='blue'>Topic 3: Revenue Scoreboard with a Floor</font> `28 min`

> <font color='purple'>**Which snacks crossed ₹400 total revenue?**</font>

**HAVING** filters groups after **GROUP BY** has already summed revenue per snack. **WHERE** cannot test “total revenue at least **400**” on a whole group—that is a **HAVING** job once each snack has one revenue number.

### <font color='green'>Example: retailer revenue with HAVING</font>

The query below sums **qty × unit_price_rupees** per snack, then keeps only groups with revenue at least **400** rupees.

```sql
SELECT snack_name, SUM(qty * unit_price_rupees) AS revenue
FROM campus_snack_orders
GROUP BY snack_name
HAVING revenue >= 400
ORDER BY revenue DESC, snack_name;
```

**Output**

```
snack_name     revenue
-------------  -------
veg sandwich   1980   
mango juice    1600   
kachori        1350   
namkeen mix    1288   
masala chai    825    
filter coffee  760    
veg muffin     722    
samosa         700    
vada pav       525    
```

<p align="center"><img src="images/01_snack_revenue_bars.png" alt="Horizontal bar chart of revenue by snack from SUM qty times unit price on 120 campus snack rows" width="900"></p>

<p align="center"><img src="images/04_having_revenue.png" alt="Bar chart of snacks with revenue at least 400 rupees after GROUP BY and HAVING on campus snack orders" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Which clause drops snack groups below ₹400 **after** summing revenue?

**Options:**
- A) `WHERE revenue >= 400`
- B) `HAVING revenue >= 400`
- C) `LIMIT 400`
- D) `ORDER BY 400`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — **WHERE** filters rows before grouping.
- **B)** Correct — **HAVING** filters grouped results.
- **C)** Wrong — **LIMIT** caps row count.
- **D)** Wrong — **ORDER BY** sorts.

---

## <font color='blue'>Topic 4: WHERE Before GROUP BY, HAVING After</font> `22 min`

> <font color='purple'>**If only qty ≥ 3 rows count, which blocks still have at least ten such orders?**</font>

**WHERE** trims single rows before the database forms groups. **HAVING** trims groups after **GROUP BY** based on a count or sum. Row rules first, group rules second—that order keeps block captains from arguing with the wrong filter.

### <font color='green'>Example: WHERE then GROUP BY then HAVING</font>

The next query keeps only orders with **qty** at least **3**, counts rows per **block_code**, and drops blocks with fewer than **10** rows left.

```sql
SELECT block_code, COUNT(*) AS cnt
FROM campus_snack_orders
WHERE qty >= 3
GROUP BY block_code
HAVING cnt >= 10
ORDER BY block_code;
```

**Output**

```
block_code  cnt
----------  ---
BLOCK-A     26 
BLOCK-B     23 
BLOCK-C     21 
```

#### <font color='#c2410c'>Code Explanation</font>

- **WHERE qty >= 3** drops small rows first.
- **GROUP BY block_code** counts per block.
- **HAVING cnt >= 10** keeps only blocks with enough remaining rows.

### <font color='green'>Extending it: WHERE on price before grouping pieces</font>

```sql
SELECT snack_name, SUM(qty) AS pieces
FROM campus_snack_orders
WHERE unit_price_rupees >= 25
GROUP BY snack_name
ORDER BY pieces DESC
LIMIT 5;
```

**Output**

```
snack_name    pieces
------------  ------
namkeen mix   46    
kachori       45    
veg sandwich  44    
mango juice   40    
samosa        28    
```

### <font color='purple'>Quiz 4</font>

**Question:** Where should **qty >= 3** sit when counting per block?

**Options:**
- A) In `HAVING` only
- B) In `WHERE` before `GROUP BY`
- C) In `ORDER BY`
- D) After `LIMIT`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — **HAVING** tests group aggregates, not single-row qty first.
- **B)** Correct — **WHERE** trims rows before grouping.
- **C)** Wrong — **ORDER BY** only sorts.
- **D)** Wrong — **LIMIT** is last.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Anil prints one fair board: whole-table stats, per-snack pieces, per-block revenue, **HAVING** on snack revenue, and **WHERE** before **GROUP BY**.

> <font color='purple'>**Which block earned the most?**</font>

```sql
SELECT block_code, SUM(qty * unit_price_rupees) AS block_revenue
FROM campus_snack_orders
GROUP BY block_code
ORDER BY block_revenue DESC;
```

**Output**

```
block_code  block_revenue
----------  -------------
BLOCK-B     3799         
BLOCK-A     3314         
BLOCK-C     3021         
```

### <font color='green'>Outcome</font>

| | Notebook | SQL aggregate |
|:--|:-:|:-:|
| veg sandwich revenue | ~**400** typed wrong | **1980** from **SUM** |
| Top block | Argued from three rows | **BLOCK-B** at **3799** |
| Big-qty filter timing | After totals | **WHERE** then **GROUP BY** |

> <font color='green'>**Therefore,**</font> the treasurer reads aggregates, groups fairly, and puts row filters in **WHERE** and group filters in **HAVING**.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **BLOCK-B** has highest revenue.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Aggregate data with COUNT, SUM, AVG, MIN, and MAX | One query, five table-wide stats |
| Group results by one or more categories | **GROUP BY** snack or block |
| Interpret an aggregated summary | **masala chai** **55** pieces; **BLOCK-B** leads revenue |
| Summarise revenue by category for a retailer | **SUM(qty * unit_price_rupees)** by snack |
| Refine grouped results with HAVING | Keep snacks with revenue **≥ 400** |
| Distinguish WHERE from HAVING and apply each correctly | Row filter first, group filter second |
| **Practical value** | Hostel and retail desks trust one scoreboard query |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.