# <font color='#1d4ed8'>Lecture Script: Window Functions</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Totals on every order line | Explain what a window function does versus a GROUP BY, by intuition | 28 |
| 2 | Top two lines per food group | Use ranking functions such as ROW_NUMBER and RANK with PARTITION BY<br>Answer a ranking question such as top products per category | 30 |
| 3 | Running spend for one student | Compute running totals and moving aggregates over a window | 30 |
| 4 | First snack month cohort grid | Use window functions to tag each customer's first order month, then track how many return in later months (cohort analysis) | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 contrasts **2** `GROUP BY` bars with **7** `OVER` rows in the sample; Topic 3 on **STU-03** ending at **824** running rupees.

---

## <font color='blue'>Scenario</font>

| GROUP BY habit | OVER habit |
|:--|:--|
| Collapses drink orders into one **3185** total | Keeps each drink line and repeats **3185** beside it |
| Hides which line was the biggest samosa sale | `ROW_NUMBER` marks top lines per **food_group** |
| Running totals pasted in Excel | `SUM(...) OVER (ORDER BY order_date)` in one query |

The **Haldiram's-style** log in **`campus_snack_analytics.sql`** (**120** lines, **student_roll**, dates in **Oct–Dec 2025**) joins to **`campus_snack_menu`** for **food_group**.

> <font color="red">**🎯 Instructor Note**</font> Haldiram's is only the setting. **MySQL 8.0** or **SQLite** with window support. Chat date **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Anil needed each order line beside its food-group total for the mentor chat. He used **`GROUP BY`** and lost individual lines. He ranked big snacks with **`ORDER BY`** alone and thought the rank was global, not per group. His running total for **STU-03** was rebuilt in a spreadsheet after every new order. The alumni return grid counted months by hand and missed students whose first order was in **October** but who bought again in **November**.

> <font color='purple'>**How do you keep every detail row while still showing group totals, ranks, running sums, and cohort months?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "`GROUP BY` on drink and savoury gives **2** rows. How many rows does the Topic 1 `OVER` sample show for **`order_id <= 7`**: **5**, **7**, or **10**?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

Last session you named steps with **`WITH`**. A **window function** adds **`OVER (...)`** so **`SUM`**, **`ROW_NUMBER`**, or **`RANK`** run across a **partition** without collapsing rows.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `SUM(...) OVER (PARTITION BY …)`, `ROW_NUMBER()` | Group math on every detail line |
| 2 | `ROW_NUMBER` in a CTE, `WHERE rn <= 2` | Top **N** per **food_group** |
| 3 | `SUM(...) OVER (ORDER BY …)` | Running total for one **student_roll** |
| 4 | `MIN` cohort month CTE + counts | Who returns after their first month |

---

## <font color='blue'>How: Walking Through the Window Ledger</font>

```mermaid
flowchart LR
    A["Topic 1<br>OVER vs<br>GROUP BY"] --> B["Topic 2<br>Top 2 per<br>group"]
    B --> C["Topic 3<br>Running<br>total"]
    C --> D["Topic 4<br>Cohort<br>grid"]
    D --> E["Closing<br>Fair<br>ranks"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Totals on Every Order Line</font> `28 min`

> <font color='purple'>**Why does GROUP BY drop lines that OVER keeps?**</font>

### <font color='green'>Example: GROUP BY on two food groups</font>

```sql
SELECT m.food_group, SUM(o.qty * o.unit_price_rupees) AS grp_rev
FROM campus_snack_orders AS o
INNER JOIN campus_snack_menu AS m ON m.snack_name = o.snack_name
WHERE m.food_group IN ('drink', 'savoury')
GROUP BY m.food_group
ORDER BY m.food_group;
```

**Output**

```
food_group  grp_rev
----------  -------
drink       3185   
savoury     5843   
```

### <font color='green'>Extending it: same groups with OVER</font>

```sql
SELECT o.order_id, m.food_group,
  o.qty * o.unit_price_rupees AS line_rupees,
  SUM(o.qty * o.unit_price_rupees)
    OVER (PARTITION BY m.food_group) AS grp_total
FROM campus_snack_orders AS o
INNER JOIN campus_snack_menu AS m ON m.snack_name = o.snack_name
WHERE m.food_group IN ('drink', 'savoury') AND o.order_id <= 7
ORDER BY m.food_group, o.order_id;
```

**Output**

```
order_id  food_group  line_rupees  grp_total
--------  ----------  -----------  ---------
4         drink       80           290      
5         drink       15           290      
6         drink       120          290      
7         drink       75           290      
1         savoury     25           75       
3         savoury     50           75       
```

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> **`grp_total` 290** and **75** are sums only within the first seven order ids — not the full-month **3185** / **5843**.

#### <font color='#c2410c'>Code Explanation</font>

- **`OVER (PARTITION BY m.food_group)`** resets the sum per group but keeps each order row.
- **`WHERE order_id <= 7`** runs first, so the window sees only those lines.

<p align="center"><img src="images/01_group_by_food_group.png" alt="Bar chart of drink and savoury revenue from GROUP BY" width="900"></p>

<p align="center"><img src="images/02_detail_rows_per_group.png" alt="Bar chart of order line counts per food group kept under window functions" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** What does **`OVER (PARTITION BY food_group)`** change compared to **`GROUP BY food_group`**?

**Options:**
- A) It deletes drink rows
- B) It keeps detail rows and adds a group total column
- C) It sorts snacks alphabetically
- D) It replaces the join to the menu

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — rows stay unless filtered.
- **B)** Correct — partition math without collapse.
- **C)** Wrong — sort needs **`ORDER BY`** inside **`OVER`**.
- **D)** Wrong — join still supplies **food_group**.

---

## <font color='blue'>Topic 2: Top Two Lines per Food Group</font> `30 min`

> <font color='purple'>**Which two order lines lead each food_group by rupees?**</font>

### <font color='green'>Example: ROW_NUMBER in a CTE</font>

```sql
WITH ranked AS (
  SELECT m.food_group, o.snack_name,
    o.qty * o.unit_price_rupees AS line_rupees,
    ROW_NUMBER() OVER (PARTITION BY m.food_group
      ORDER BY o.qty * o.unit_price_rupees DESC, o.order_id) AS rn
  FROM campus_snack_orders AS o
  INNER JOIN campus_snack_menu AS m ON m.snack_name = o.snack_name)
SELECT food_group, snack_name, line_rupees, rn FROM ranked
WHERE rn <= 2 ORDER BY food_group, rn;
```

**Output**

```
food_group  snack_name     line_rupees  rn
----------  -------------  -----------  --
bakery      butter cookie  60           1 
bakery      butter cookie  60           2 
drink       mango juice    200          1 
drink       mango juice    200          2 
savoury     veg sandwich   225          1 
savoury     veg sandwich   225          2 
```

#### <font color='#c2410c'>Code Explanation</font>

- **`PARTITION BY m.food_group`** restarts numbering per group.
- **`ORDER BY … DESC, o.order_id`** breaks ties deterministically; **`RANK`** would give tied lines the same rank.

### <font color='purple'>Quiz 2</font>

**Question:** Why filter **`rn <= 2`** outside the CTE instead of in `WHERE` on the window call?

**Options:**
- A) SQLite forbids **`OVER`** entirely
- B) Window aliases are not allowed directly in `WHERE` on the same level
- C) It removes the need for **`PARTITION BY`**
- D) It forces a **LEFT JOIN**

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — windows are supported here.
- **B)** Correct — wrap in a CTE, then filter **rn**.
- **C)** Wrong — partition still defines groups.
- **D)** Wrong — join choice is separate.

---

## <font color='blue'>Topic 3: Running Spend for One Student</font> `30 min`

> <font color='purple'>**How did STU-03 reach **824** rupees across the month?**</font>

### <font color='green'>Example: running total by order date</font>

```sql
SELECT order_id, order_date,
  qty * unit_price_rupees AS line_rupees,
  SUM(qty * unit_price_rupees)
    OVER (ORDER BY order_date, order_id) AS running_total
FROM campus_snack_orders
WHERE student_roll = 'STU-03'
ORDER BY order_date, order_id;
```

**Output**

```
order_id  order_date  line_rupees  running_total
--------  ----------  -----------  -------------
50        2025-10-05  120          120          
2         2025-11-05  304          424          
26        2025-11-05  200          624          
74        2025-11-05  60           684          
98        2025-11-05  140          824          
```

#### <font color='#c2410c'>Code Explanation</font>

- **`OVER (ORDER BY order_date, order_id)`** builds a running sum with no **`GROUP BY`**.
- The window grows down the sorted list.

<p align="center"><img src="images/03_running_total_stu03.png" alt="Line chart of running total rupees for student roll STU-03 across order dates" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** What does **`ORDER BY` inside `OVER`** control for the running total?

**Options:**
- A) The sequence in which lines accumulate
- B) Which snacks appear on the menu card
- C) The number of hostel blocks
- D) Only the final row returned

**Correct Answer:** A

**Explanation:**
- **A)** Correct — running math follows that sort.
- **B)** Wrong — menu is a separate table.
- **C)** Wrong — blocks are unrelated here.
- **D)** Wrong — all **STU-03** lines still return.

---

## <font color='blue'>Topic 4: First Snack Month Cohort Grid</font> `22 min`

> <font color='purple'>**How many students from each first-order month bought again in later months?**</font>

### <font color='green'>Example: cohort_month versus order_month</font>

```sql
WITH first_month AS (
  SELECT student_roll, MIN(strftime('%Y-%m', order_date)) AS cohort_month
  FROM campus_snack_orders GROUP BY student_roll),
tagged AS (
  SELECT o.student_roll, strftime('%Y-%m', o.order_date) AS order_month, f.cohort_month
  FROM campus_snack_orders AS o JOIN first_month AS f ON f.student_roll = o.student_roll)
SELECT cohort_month, order_month, COUNT(DISTINCT student_roll) AS active_students
FROM tagged GROUP BY cohort_month, order_month ORDER BY cohort_month, order_month;
```

**Output**

```
cohort_month  order_month  active_students
------------  -----------  ---------------
2025-10       2025-10      12             
2025-10       2025-11      12             
2025-11       2025-11      12             
2025-11       2025-12      12             
```

#### <font color='#c2410c'>Logic Explanation</font>

- **`first_month`** tags each **student_roll** with their earliest **`YYYY-MM`**.
- Counting distinct rolls by **`order_month`** shows returns after the first snack month.

<p align="center"><img src="images/04_cohort_activity.png" alt="Bar chart of active students by cohort month and order month pairs" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Which clause tags each student's first order month before the cohort grid?

**Options:**
- A) `DROP TABLE`
- B) `MIN(strftime('%Y-%m', order_date))` in **`first_month`**
- C) `LIMIT 1` on the outer query only
- D) `HAVING qty > 3` alone

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — no tables are dropped.
- **B)** Correct — earliest month per **student_roll**.
- **C)** Wrong — limit would hide cohort rows.
- **D)** Wrong — qty filter does not define cohorts.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Anil ships one ledger: **`OVER`** for side-by-side group totals, ranked top-two lines per **food_group**, a running **`STU-03`** total ending at **824**, and a cohort grid tying first month to later activity.

> <font color='purple'>**How many rows in the Topic 1 `OVER` sample with `order_id <= 7`?**</font>

> <font color='green'>**Therefore,**</font> window functions keep detail rows, restart logic with **`PARTITION BY`**, accumulate with **`ORDER BY` inside `OVER`**, and pair with CTEs for cohort tags.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **7** detail rows in that sample.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain what a window function does versus a GROUP BY, by intuition | **2** group rows vs **7** lines with **`grp_total`** beside each |
| Use ranking functions such as ROW_NUMBER and RANK with PARTITION BY | Top **2** lines per **food_group** via **`rn <= 2`** |
| Compute running totals and moving aggregates over a window | **STU-03** running total **824** |
| Answer a ranking question such as top products per category | **veg sandwich** tops savoury at **225** rupees |
| Use window functions to tag each customer's first order month, then track how many return in later months (cohort analysis) | **12** active students per cohort-month pair in the grid |
| **Practical value** | Treasurers retire spreadsheet rank and running-total columns |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.