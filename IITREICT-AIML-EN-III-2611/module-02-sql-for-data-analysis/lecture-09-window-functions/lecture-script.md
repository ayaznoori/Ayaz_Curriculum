# <font color='#1d4ed8'>Lecture Script: Window Functions</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Keep every line beside a block total | Explain what a window function does versus a GROUP BY, by intuition | 28 |
| 2 | Rank big trays inside each block | Use ranking functions such as ROW_NUMBER and RANK with PARTITION BY | 30 |
| 3 | Running rupees down the November calendar | Compute running totals and moving aggregates over a window | 30 |
| 4 | Crown one snack per menu food_group | Answer a ranking question such as top products per category | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on **3** grouped rows versus **120** detail lines; Topic 2 on **rn** **3**/**4** versus **rk** **3**/**3** at **180** rupees; Topic 3 on running **5426** by the sixth date; Topic 4 on **mango juice** top **drink** at **1600**.

---

## <font color='blue'>Scenario</font>

Volunteer Priya runs a **Haldiram's-style** campus counter. The desk keeps **campus_snack_orders** (**120** rows) with **campus_snack_menu** and **campus_hostel_blocks** from **campus_snack_joins.sql**—invented for teaching.

**One export risk this week:** she must send the treasurer a fair November scoreboard without hiding lines, without ranking snacks on the wrong grain, and without guessing a running rupee total from a hand-sorted sheet.

> <font color="red">**🎯 Instructor Note**</font> Haldiram's is only the setting. Load `data/campus_snack_joins.sql` in **SQLite** or **MySQL Workbench** (**8.0** window syntax). Chat review date **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Priya pasted **GROUP BY block_code** totals into chat and deleted the **120** order lines behind them. She ranked snacks campus-wide, so **masala chai** looked like a runner-up even though **mango juice** leads the **drink** shelf. She filtered to two tied **BLOCK-A** muffin lines and read **block_rev** as **360** rupees instead of **3314**. On day six of the November calendar she typed running total **6870** while SQL showed **5426**.

> <font color='purple'>**When the snack scoreboard disagrees, is the grain wrong, the rank window wrong, or the running frame wrong?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "After **six** distinct **order_date** values, the running rupee total should be **5426**, **6870**, or **10134**?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

The snack desk already uses joins, grouped block totals, and named query steps on this **120**-row log. A **window function** uses **OVER** to add totals, ranks, and running sums beside each row while every order line stays on screen. **GROUP BY** alone would collapse those lines into a short scoreboard.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | **SUM** `OVER`, **GROUP BY** contrast | One row per group versus one total copied on every line |
| 2 | **ROW_NUMBER**, **RANK**, **PARTITION BY** | Rank inside each **block_code** with a tie-breaker **order_id** |
| 3 | **SUM** / **AVG** `OVER`, frame **ROWS** | Running campus revenue and a three-day moving mean |
| 4 | **INNER JOIN** menu, **ROW_NUMBER**, **WHERE rn = 1** | Top snack revenue per **food_group** category |

---

## <font color='blue'>How: Walking Through the Snack Scoreboard Windows</font>

```mermaid
flowchart LR
    A["Topic 1<br>Rows vs<br>GROUP BY"] --> B["Topic 2<br>Rank per<br>block"]
    B --> C["Topic 3<br>Running<br>calendar"]
    C --> D["Topic 4<br>Top per<br>food_group"]
    D --> E["Closing<br>Fair<br>export"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Keep Every Line Beside a Block Total</font> `28 min`

> <font color='purple'>**How many rows stay on screen after a block revenue **GROUP BY** compared with a window total on the full log?**</font>

**GROUP BY** squashes the log to one row per group, so individual order lines vanish from the result. A window function adds a metric beside each row using **OVER**, so Priya can still export every **order_id**. **PARTITION BY block_code** tells the window which wing a line belongs to without hiding its neighbours.

### <font color='green'>Example: count grouped rows versus detail rows</font>

> <font color='purple'>**How many summary rows does **GROUP BY block_code** return on **120** lines?**</font>

The next query counts how many groups appear after **GROUP BY block_code** on the full order log.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **3** rows (**BLOCK-A**, **B**, **C**), not **120**; **BLOCK-D** has no orders.

```sql
SELECT COUNT(*) AS grouped_rows
FROM (
  SELECT block_code
  FROM campus_snack_orders
  GROUP BY block_code) AS g;
```

**Output**

```
grouped_rows
------------
3           
```

#### <font color='#c2410c'>Code Explanation</font>

- The inner query collapses the log to one row per **block_code**; the outer **COUNT** reports how many groups survived.
- **GROUP BY** is the right tool when you only need a scoreboard row per block.

> <font color='green'>**Result**</font> Block totals need **3** rows; the underlying log still has **120** order lines.

<p align="center"><img src="images/01_group_vs_detail_rows.png" alt="Bar chart comparing 3 grouped block rows to 120 detail order lines" width="900"></p>

### <font color='green'>Extending it: block revenue on every line with **OVER**</font>

> <font color='purple'>**Can each order line show **block_rev** without dropping sibling lines?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **4** sample rows still, with **block_rev** **3021**, **3799**, or **3314** repeating within a block.

```sql
SELECT order_id, block_code,
  SUM(qty * unit_price_rupees)
    OVER (PARTITION BY block_code) AS block_rev
FROM campus_snack_orders
ORDER BY order_id
LIMIT 4;
```

**Output**

```
order_id  block_code  block_rev
--------  ----------  ---------
1         BLOCK-C     3021     
2         BLOCK-B     3799     
3         BLOCK-C     3021     
4         BLOCK-C     3021     
```

#### <font color='#c2410c'>Code Explanation</font>

- **SUM … OVER (PARTITION BY block_code)** adds every line total inside the block on each row.
- **ORDER BY order_id** only sorts the preview; it does not change the partition total.

> <font color='green'>**Result**</font> The window copies **3021** on every **BLOCK-C** line while all **120** ids remain queryable.

### <font color='green'>Extending it: share of block on one wing</font>

```sql
SELECT order_id, block_code,
  qty * unit_price_rupees AS line_rupees,
  ROUND(100.0 * qty * unit_price_rupees
    / SUM(qty * unit_price_rupees)
      OVER (PARTITION BY block_code), 1) AS pct_of_block
FROM campus_snack_orders
WHERE block_code = 'BLOCK-A'
ORDER BY order_id
LIMIT 4;
```

**Output**

```
order_id  block_code  line_rupees  pct_of_block
--------  ----------  -----------  ------------
5         BLOCK-A     15           0.5         
6         BLOCK-A     120          3.6         
7         BLOCK-A     75           2.3         
8         BLOCK-A     120          3.6         
```

> <font color='green'>**Result**</font> Each **BLOCK-A** line shows its slice of the shared **3314** block total.

> <font color='#b45309'>**Common mistake**</font> A **WHERE** filter before **OVER** shrinks the partition—two **180**-rupee lines can show **block_rev** **360** instead of **3314**. Compute the window in an inner query, then filter.

<p align="center"><img src="images/02_block_revenue_bars.png" alt="Bar chart of revenue by block_code for PARTITION BY block_code totals" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** You need all **120** order lines exported and each line’s **block_rev** beside it. The best first tool is—

**Options:**
- A) **GROUP BY block_code** only
- B) **DISTINCT block_code**
- C) **SUM** with **OVER (PARTITION BY block_code)**
- D) **COUNT(\*)** without **GROUP BY**

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — **GROUP BY** collapses to **3** rows.
- **B)** Wrong — labels only; no line totals.
- **C)** Correct — window keeps detail rows and repeats the partition sum.
- **D)** Wrong — returns one scalar count, not per-line revenue.

---

## <font color='blue'>Topic 2: Rank Big Trays Inside Each Block</font> `30 min`

> <font color='purple'>**Inside **BLOCK-A** only, which order lines are the biggest trays—and how do ties behave?**</font>

**ROW_NUMBER** and **RANK** order rows inside a window. **PARTITION BY block_code** restarts the race inside each wing so **BLOCK-A** trays are not mixed with **BLOCK-B**. **ROW_NUMBER** gives every line a unique place when you add a tie-breaker like **order_id**; **RANK** lets tied line totals share the same rank.

### <font color='green'>Example: **ROW_NUMBER** versus **RANK** on **BLOCK-A**</font>

The next query shows **ROW_NUMBER** and **RANK** for **BLOCK-A** lines, ordered by line rupees with **order_id** as the tie-breaker.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Orders **77** and **89** tie at **180**; expect **rn** **3** and **4** but **rk** **3** twice.

```sql
SELECT order_id, qty * unit_price_rupees AS line_rupees,
  ROW_NUMBER() OVER (PARTITION BY block_code ORDER BY qty * unit_price_rupees DESC, order_id) AS rn,
  RANK() OVER (PARTITION BY block_code ORDER BY qty * unit_price_rupees DESC, order_id) AS rk
FROM campus_snack_orders
WHERE block_code = 'BLOCK-A'
ORDER BY rn, order_id
LIMIT 6;
```

**Output**

```
order_id  line_rupees  rn  rk
--------  -----------  --  --
16        225          1   1 
61        200          2   2 
77        180          3   3 
89        180          4   4 
62        160          5   5 
6         120          6   6 
```

#### <font color='#c2410c'>Code Explanation</font>

- **PARTITION BY block_code** restarts ranks inside each wing; campus-wide **ORDER BY** would mix blocks.
- **ORDER BY … order_id** breaks ties for **ROW_NUMBER**; **RANK** leaves tied **rk** equal.

> <font color='green'>**Result**</font> The top **BLOCK-A** line is order **16** at **225** rupees; tied **180** lines differ in **rn** but share **rk**.

<p align="center"><img src="images/06_block_a_top_lines.png" alt="Horizontal bar chart of the top six BLOCK-A line totals in rupees" width="900"></p>

### <font color='green'>Extending it: pick the top line per block with **WHERE rn = 1**</font>

```sql
SELECT block_code, order_id, line_rupees FROM (
  SELECT block_code, order_id, qty * unit_price_rupees AS line_rupees,
    ROW_NUMBER() OVER (PARTITION BY block_code ORDER BY qty * unit_price_rupees DESC, order_id) AS rn
  FROM campus_snack_orders) AS ranked
WHERE rn = 1
ORDER BY block_code;
```

**Output**

```
block_code  order_id  line_rupees
----------  --------  -----------
BLOCK-A     16        225        
BLOCK-B     2         304        
BLOCK-C     10        180        
```

#### <font color='#c2410c'>Code Explanation</font>

- The inner query labels every line; the outer filter keeps one champion row per **block_code**.
- **BLOCK-B**’s top line is the **veg muffin** birthday tray at **304** rupees (order **2**).

> <font color='green'>**Result**</font> Each block gets a single “biggest tray” row without a manual spreadsheet sort.

### <font color='purple'>Quiz 2</font>

**Question:** Two **BLOCK-A** lines both total **180** rupees. Which pair is possible?

**Options:**
- A) **ROW_NUMBER** both **3**; **RANK** both **3**
- B) **ROW_NUMBER** both **3**; **RANK** **3** and **4**
- C) **ROW_NUMBER** **3** and **4**; **RANK** both **3**
- D) **ROW_NUMBER** **3** and **4**; **RANK** **3** and **4**

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — **ROW_NUMBER** cannot tie.
- **B)** Wrong — **RANK** would not jump to **4** on the second tied row.
- **C)** Correct — **ROW_NUMBER** breaks ties; **RANK** keeps ties equal.
- **D)** Wrong — **RANK** would not assign **4** to the second tied row.

---

## <font color='blue'>Topic 3: Running Rupees Down the November Calendar</font> `30 min`

> <font color='purple'>**What rupee total has the campus sold through each **order_date** when days are sorted?**</font>

A **running total** adds each day’s sales to everything sold on earlier days in date order. You use **SUM** … **OVER** with **ORDER BY order_date** so the window walks down the November calendar. That is how Priya checks “campus sales so far” without a hand-built column in the sheet.

### <font color='green'>Example: running total through the first six dates</font>

The next query rolls revenue by **order_date**, then builds a running sum through the first six distinct dates.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Poll answer **5426** appears on the sixth row below—not **6870** (eight dates) or **10134** (full month).

```sql
SELECT order_date, day_rev,
  SUM(day_rev) OVER (
    ORDER BY order_date
    ROWS UNBOUNDED PRECEDING) AS run_rev
FROM (
  SELECT order_date, SUM(qty * unit_price_rupees) AS day_rev
  FROM campus_snack_orders
  GROUP BY order_date) AS d
ORDER BY order_date
LIMIT 6;
```

**Output**

```
order_date  day_rev  run_rev
----------  -------  -------
2025-11-01  687      687    
2025-11-03  686      1373   
2025-11-05  1295     2668   
2025-11-07  746      3414   
2025-11-09  783      4197   
2025-11-11  1229     5426   
```

#### <font color='#c2410c'>Code Explanation</font>

- The inner query rolls the **120** lines into one **day_rev** per **order_date**; the window walks the sorted calendar.
- **ROWS UNBOUNDED PRECEDING** adds every earlier day in the ordered frame.

> <font color='green'>**Result**</font> Through **2025-11-11** the running campus total is **5426** rupees.

<p align="center"><img src="images/03_running_total_line.png" alt="Line chart of running campus revenue by order_date" width="900"></p>

### <font color='green'>Extending it: three-day moving average of **day_rev**</font>

```sql
SELECT order_date, day_rev,
  ROUND(AVG(day_rev) OVER (
    ORDER BY order_date
    ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS mov3
FROM (
  SELECT order_date, SUM(qty * unit_price_rupees) AS day_rev
  FROM campus_snack_orders
  GROUP BY order_date) AS d
ORDER BY order_date
LIMIT 6;
```

**Output**

```
order_date  day_rev  mov3  
----------  -------  ------
2025-11-01  687      687.0 
2025-11-03  686      686.5 
2025-11-05  1295     889.33
2025-11-07  746      909.0 
2025-11-09  783      941.33
2025-11-11  1229     919.33
```

#### <font color='#c2410c'>Code Explanation</font>

- **AVG … OVER** with **ROWS BETWEEN 2 PRECEDING AND CURRENT ROW** is a moving aggregate on at most three days.
- Early dates average fewer than three days until the frame fills.

> <font color='green'>**Result**</font> The spike on **2025-11-05** lifts **mov3** to **889.33** before later days smooth it.

<p align="center"><img src="images/04_mov3_line.png" alt="Line chart of daily revenue and three-day moving average by order_date" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Which **OVER** clause builds a running sum of **day_rev** down sorted dates?

**Options:**
- A) `ORDER BY order_date ROWS UNBOUNDED PRECEDING`
- B) `PARTITION BY order_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`
- C) `ORDER BY order_id ROWS UNBOUNDED FOLLOWING`
- D) `PARTITION BY block_code` with no **ORDER BY**

**Correct Answer:** A

**Explanation:**
- **A)** Correct — ordered frame accumulates earlier days into **run_rev**.
- **B)** Wrong — that frame suits a three-day **AVG**, not a full running sum.
- **C)** Wrong — following rows are not how this desk defines “so far this month.”
- **D)** Wrong — without **ORDER BY** on dates the running path is undefined for the calendar story.

---

## <font color='blue'>Topic 4: Crown One Snack per Menu food_group</font> `22 min`

> <font color='purple'>**Which snack name wins revenue inside each menu **food_group** after an **INNER JOIN**?**</font>

To crown one snack per menu category, sum revenue per snack and **food_group**, then apply **ROW_NUMBER** … **PARTITION BY food_group**. Keeping **WHERE rn = 1** leaves the top snack in each group—drinks compared to drinks, not one campus-wide list. That fixes ranking snacks on the wrong grain.

### <font color='green'>Example: top snack per category with **ROW_NUMBER**</font>

> <font color='purple'>**Who leads **bakery**, **drink**, and **savoury** on matched menu lines?**</font>

The next query joins to the menu, sums revenue per snack and **food_group**, ranks inside each group, and keeps rows where **rn = 1**.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> **veg muffin** orders are absent from the inner join; winners use **115** matched lines only.

```sql
WITH s AS (
  SELECT m.food_group, o.snack_name, SUM(o.qty * o.unit_price_rupees) AS rev
  FROM campus_snack_orders o
  INNER JOIN campus_snack_menu m ON o.snack_name = m.snack_name
  GROUP BY 1, 2)
SELECT food_group, snack_name, rev FROM (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY food_group ORDER BY rev DESC, snack_name) AS rn
  FROM s) WHERE rn = 1 ORDER BY 1;
```

**Output**

```
food_group  snack_name     rev 
----------  -------------  ----
bakery      butter cookie  384 
drink       mango juice    1600
savoury     veg sandwich   1980
```

#### <font color='#c2410c'>Code Explanation</font>

- **WITH s** groups revenue per snack and **food_group**; the window ranks inside each category.
- **WHERE rn = 1** answers “top product per category” without losing other groups.

> <font color='green'>**Result**</font> **mango juice** tops **drink** at **1600**; **veg sandwich** tops **savoury** at **1980**.

<p align="center"><img src="images/05_top_snack_per_group.png" alt="Bar chart of top snack revenue within bakery drink and savoury food_group" width="900"></p>

### <font color='green'>Extending it: runners-up with **RANK** ≤ 2</font>

```sql
SELECT food_group, snack_name, rev, rk FROM (
  SELECT m.food_group, o.snack_name, SUM(o.qty * o.unit_price_rupees) AS rev,
    RANK() OVER (PARTITION BY m.food_group ORDER BY SUM(o.qty * o.unit_price_rupees) DESC) AS rk
  FROM campus_snack_orders o
  INNER JOIN campus_snack_menu m ON o.snack_name = m.snack_name
  GROUP BY 1, 2) WHERE rk <= 2 ORDER BY 1, 4, 2;
```

**Output**

```
food_group  snack_name     rev   rk
----------  -------------  ----  --
bakery      butter cookie  384   1 
drink       mango juice    1600  1 
drink       masala chai    825   2 
savoury     veg sandwich   1980  1 
savoury     kachori        1350  2 
```

> <font color='green'>**Result**</font> **masala chai** is the **drink** runner-up at **825**, under **mango juice**—a campus-wide sort would have hidden that.

### <font color='purple'>Quiz 4</font>

**Question:** Top snack per **food_group** needs which **PARTITION BY** list?

**Options:**
- A) **PARTITION BY order_id**
- B) **PARTITION BY food_group**
- C) **PARTITION BY block_code**
- D) No partition—rank the whole campus in one list

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — one row per order line is not a category leaderboard.
- **B)** Correct — each menu **food_group** gets its own rank sequence.
- **C)** Wrong — that ranks inside hostel blocks, not menu categories.
- **D)** Wrong — that repeats Priya’s campus-wide mistake.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Priya’s grain mix-up is really three separate fixes: keep lines with windows, rank inside partitions, and order running sums by date. Each topic supplies one fix.

> <font color='purple'>**1. Should she collapse to **GROUP BY** when the treasurer still needs line-level export?**</font>

No—**GROUP BY** returns **3** block rows; **SUM … OVER (PARTITION BY block_code)** keeps **120** lines with **block_rev** on each.

> <font color='purple'>**2. What running total through **2025-11-11** matches the nested daily subquery?**</font>

```sql
SELECT run_rev FROM (
  SELECT order_date, SUM(day_rev) OVER (
    ORDER BY order_date ROWS UNBOUNDED PRECEDING) AS run_rev
  FROM (SELECT order_date, SUM(qty * unit_price_rupees) AS day_rev
        FROM campus_snack_orders GROUP BY order_date) AS d)
WHERE order_date = '2025-11-11';
```

**Output**

```
run_rev
-------
5426   
```

#### <font color='#c2410c'>Code Explanation</font>

- Topic 3’s inner **GROUP BY order_date** sets the daily grain; the window sums ordered dates—matching the poll **5426**.

> <font color='purple'>**3. Who tops **drink** revenue on matched menu rows?**</font>

**mango juice** at **1600** rupees with **rn = 1** inside **food_group** **drink**—not a campus-wide runner-up list.

### <font color='green'>Outcome</font>

| | Priya’s grouped paste | Window scoreboard |
|:--|:-:|:-:|
| Rows in export | **3** block totals | **120** order lines |
| Running total through six November dates | **6870** (wrong notebook) | **5426** in SQL |
| Top **drink** snack on joined rows | looked like **masala chai** campus-wide | **mango juice** **1600** per **food_group** |

> <font color='green'>**Therefore,**</font> keep the log at line grain, **PARTITION BY** the category or block you rank, and walk running sums down sorted dates—the poll answer is **5426**, not **6870**.

> <font color="red">**🎯 Instructor Note**</font> Reveal poll **5426** beside the Outcome table; ask who had **6870** from adding eight days by hand.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain what a window function does versus a GROUP BY, by intuition | **GROUP BY** collapses; **OVER** repeats a metric on each row. |
| Use ranking functions such as ROW_NUMBER and RANK with PARTITION BY | **ROW_NUMBER** breaks ties; **RANK** keeps ties; partition by block or **food_group**. |
| Compute running totals and moving aggregates over a window | Order by **order_date**; use preceding rows for run sums and short **AVG** frames. |
| Answer a ranking question such as top products per category | Join menu, aggregate per snack, **ROW_NUMBER** per **food_group**, keep **rn = 1**. |
| **Practical value** | Exports stay audit-ready: captains see rank and share without re-pasting hidden rows. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.