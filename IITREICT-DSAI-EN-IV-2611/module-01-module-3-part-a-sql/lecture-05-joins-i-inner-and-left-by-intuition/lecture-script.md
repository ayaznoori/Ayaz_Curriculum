# <font color='#1d4ed8'>Lecture Script: Joins I: INNER and LEFT, by Intuition</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Three small tables instead of one paste | Explain, with a visual intuition, why data is split across related tables and why we join them | 28 |
| 2 | Match orders to the printed menu card | Write an INNER JOIN to combine matching rows across two tables | 30 |
| 3 | Keep empty blocks and menu gaps visible | Write a LEFT JOIN and explain how it preserves unmatched rows from the left table | 30 |
| 4 | Scoreboard by food group | Predict how many rows a join will return before running it<br>Combine a join with WHERE and GROUP BY to answer a business question on a sales dataset | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on why the log and menu live apart; Topic 2 on **115** matched rows; Topic 4 on tag fan-out **68** before the revenue **GROUP BY**.

---

## <font color='blue'>Scenario</font>

**Before Monday**, the Haldiram's-style counter mentor pasted one giant sheet: every order line repeated snack spellings and block captain names. **After Monday**, the desk keeps **campus_snack_orders** for what was sold, **campus_snack_menu** for the printed tray card, and **campus_hostel_blocks** for block captains—then lines them up only when a report needs all three facts.

> <font color="red">**🎯 Instructor Note**</font> Haldiram's is only the setting. Load `data/campus_snack_joins.sql` in **SQLite** or **MySQL Workbench**. Chat review date **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Volunteer Kiran copied snack names into the menu card by hand but left **veg muffin** off the printout while five orders still used that name. She ran an inner-style match and told the treasurer the log had only **115** lines—without saying five muffin orders had no menu partner. **BLOCK-D** captain Dev had zero orders in the paste, so his wing vanished from the block tally. Kiran also joined snack tags without counting rows and thought the log had **120** lines when the tag join showed **68** doubled lines for tagged snacks only.

> <font color='purple'>**When three tables disagree, is the join type wrong, the key wrong, or the row count guess wrong?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "The order log has **120** rows. After **INNER JOIN** to the menu card, will you see **115**, **120**, or **125** rows?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

The snack log stays in **campus_snack_orders** with **qty** and prices on each line. A menu card and block captain list sit in their own tables until a join lines up matching snack names and **block_code** values.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Three-table sketch, matching keys | Split facts so each table has one job |
| 2 | `INNER JOIN … ON`, table nicknames | Keep only rows whose keys match on both sides |
| 3 | `LEFT JOIN … ON` | Keep every left-table row; fill gaps with nulls |
| 4 | Row-count before run, `WHERE`, `GROUP BY` | Predict fan-out; sum revenue by menu group |

Load once: run `data/campus_snack_joins.sql`. **120** order rows, **11** menu rows, **4** block rows.

---

## <font color='blue'>How: Walking Through the Three-Table Snack Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Why split<br>tables"] --> B["Topic 2<br>INNER<br>JOIN"]
    B --> C["Topic 3<br>LEFT<br>JOIN"]
    C --> D["Topic 4<br>Predict and<br>GROUP BY"]
    D --> E["Closing<br>Fair<br>report"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Three Small Tables Instead of One Paste</font> `28 min`

> <font color='purple'>**Why keep orders, menu spellings, and captain names in separate tables instead of one wide paste?**</font>

Split tables give each sheet one job: orders repeat every sale, the menu holds one row per printed snack, and blocks list one captain per wing. Shared columns called **keys**—**snack_name** and **block_code**—let a later join snap the sheets together only when a report needs all three facts.

### <font color='green'>Example: row counts in each table</font>

The union query below prints how many rows sit in the orders table, the menu card, and the block list.

```sql
SELECT 'orders' AS tbl, COUNT(*) AS rows FROM campus_snack_orders
UNION ALL SELECT 'menu', COUNT(*) FROM campus_snack_menu
UNION ALL SELECT 'blocks', COUNT(*) FROM campus_hostel_blocks;
```

**Output**

```
tbl     rows
------  ----
orders  120 
menu    11  
blocks  4   
```

#### <font color='#c2410c'>Code Explanation</font>

- The order log holds one line per sale with **qty** and **unit_price_rupees**.
- The menu card holds one line per snack name with **food_group** and shelf label.
- The block list holds one line per **block_code** with a captain name.
- A **key** is the column shared across tables—here **snack_name** and **block_code**.

### <font color='green'>Extending it: same snack name on many order lines</font>

```sql
SELECT snack_name, COUNT(*) AS order_lines
FROM campus_snack_orders
GROUP BY snack_name
ORDER BY order_lines DESC, snack_name
LIMIT 3;
```

**Output**

```
snack_name   order_lines
-----------  -----------
masala chai  18         
kachori      17         
namkeen mix  15         
```

You store **masala chai** once on the menu card but **18** times in the order log only as foreign-looking **snack_name** values—not as repeated menu paragraphs.

### <font color='purple'>Quiz 1</font>

**Question:** Why split orders and menu into two tables?

**Options:**
- A) To make **SELECT *** illegal
- B) So every order line must delete the menu row
- C) One table holds repeated sales; the other holds one fact row per snack name
- D) To remove **WHERE** from SQL

**Correct Answer:** C

**Explanation:**
- **A)** Wrong — **SELECT *** still works per table.
- **B)** Wrong — deletes are separate commands.
- **C)** Correct — sales repeat; menu facts stay single.
- **D)** Wrong — **WHERE** still filters after joins.

---

## <font color='blue'>Topic 2: Match Orders to the Printed Menu Card</font> `30 min`

> <font color='purple'>**How do you attach **food_group** to each order line without retyping snack names?**</font>

An **INNER JOIN** lines up two tables where a key matches on both sides—here **snack_name** on the order log and on the menu card. Only pairs with the same name stay in the result; order lines with no menu partner drop out quietly.

### <font color='green'>Example: first five order ids after inner match</font>

The next query inner-joins orders to the menu for **order_id** up to **5** and shows **food_group** and **shelf_label** on each matched line.

```sql
SELECT o.order_id, o.snack_name, m.food_group, m.shelf_label
FROM campus_snack_orders AS o
INNER JOIN campus_snack_menu AS m
  ON m.snack_name = o.snack_name
WHERE o.order_id <= 5
ORDER BY o.order_id;
```

**Output**

```
order_id  snack_name     food_group  shelf_label
--------  -------------  ----------  -----------
1         samosa         savoury     B2         
3         samosa         savoury     B2         
4         filter coffee  drink       D2         
5         masala chai    drink       D3         
```

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **4** rows, not **5**: order **2** is **veg muffin**, which is not on the printed menu card.

#### <font color='#c2410c'>Code Explanation</font>

- **FROM … AS o** names the order table **o**.
- **INNER JOIN … ON m.snack_name = o.snack_name** keeps pairs only when names match.
- Unmatched muffin orders are dropped with no error message.

### <font color='green'>Extending it: count rows after inner join on all orders</font>

```sql
SELECT COUNT(*) AS matched_rows
FROM campus_snack_orders AS o
INNER JOIN campus_snack_menu AS m
  ON m.snack_name = o.snack_name;
```

**Output**

```
matched_rows
------------
115         
```

<p align="center"><img src="images/01_inner_orders_vs_matched.png" alt="Bar chart comparing 120 order rows to 115 inner join rows to the menu card" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Which clause keeps only matching key pairs?

**Options:**
- A) `INNER JOIN … ON`
- B) `ORDER BY`
- C) `GROUP BY` alone with no join
- D) `LIMIT` before `FROM`

**Correct Answer:** A

**Explanation:**
- **A)** Correct — **INNER JOIN** needs an **ON** match rule.
- **B)** Wrong — **ORDER BY** only sorts.
- **C)** Wrong — grouping does not attach menu columns.
- **D)** Wrong — **LIMIT** caps rows after the join is built.

---

## <font color='blue'>Topic 3: Keep Empty Blocks and Menu Gaps Visible</font> `30 min`

> <font color='purple'>**Which menu snacks and which blocks had zero orders this month?**</font>

A **LEFT JOIN** keeps every row from the left table—the menu card or the block list—even when nothing on the right matches. Missing orders show up as empty counts instead of disappearing from the treasurer chat.

### <font color='green'>Example: every menu row with order count</font>

The query below starts from the menu card, left-joins orders on **snack_name**, and counts how many order lines hit each printed snack.

```sql
SELECT m.snack_name, m.food_group, COUNT(o.order_id) AS order_rows
FROM campus_snack_menu AS m
LEFT JOIN campus_snack_orders AS o
  ON o.snack_name = m.snack_name
GROUP BY m.snack_name, m.food_group
ORDER BY order_rows, m.snack_name;
```

**Output**

```
snack_name     food_group  order_rows
-------------  ----------  ----------
gulab jamun    sweet       0         
lassi          drink       0         
vada pav       savoury     6         
butter cookie  bakery      10        
samosa         savoury     11        
veg sandwich   savoury     11        
filter coffee  drink       13        
mango juice    drink       14        
namkeen mix    savoury     15        
kachori        savoury     17        
masala chai    drink       18        
```

#### <font color='#c2410c'>Code Explanation</font>

- **LEFT JOIN** keeps every **m** row from the menu card.
- **COUNT(o.order_id)** is **0** when no order matched—**gulab jamun** and **lassi** sit on the card with no sales yet.

### <font color='green'>Extending it: blocks including Dev's empty wing</font>

```sql
SELECT b.block_code, b.captain_name, COUNT(o.order_id) AS order_rows
FROM campus_hostel_blocks AS b
LEFT JOIN campus_snack_orders AS o
  ON o.block_code = b.block_code
GROUP BY b.block_code, b.captain_name
ORDER BY b.block_code;
```

**Output**

```
block_code  captain_name  order_rows
----------  ------------  ----------
BLOCK-A     Riya Mehta    42        
BLOCK-B     Arjun Patel   40        
BLOCK-C     Sana Khan     38        
BLOCK-D     Dev Joshi     0         
```

<p align="center"><img src="images/02_orders_per_block_left.png" alt="Bar chart of order counts per block including BLOCK-D with zero orders" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** In `FROM menu AS m LEFT JOIN orders AS o`, which rows always appear?

**Options:**
- A) Only rows with matching orders
- B) Only rows with **order_id** null
- C) Only the right-table rows
- D) Every menu row, matched or not

**Correct Answer:** D

**Explanation:**
- **A)** Wrong — that describes **INNER JOIN**.
- **B)** Wrong — unmatched left rows also appear with null order fields.
- **C)** Wrong — the left table is preserved, not the right alone.
- **D)** Correct — **LEFT JOIN** keeps the full left side.

---

## <font color='blue'>Topic 4: Scoreboard by Food Group</font> `22 min`

> <font color='purple'>**If one snack has two tag rows, how many joined lines do its order rows become?**</font>

Before you sign a report, count how many rows a join will return—one order line can fan out to several rows when a snack has more than one tag. After the row count is clear, you can add **WHERE** and **GROUP BY** to build a food-group scoreboard.

### <font color='green'>Example: tag join row count</font>

The first query counts all rows after an inner join from orders to snack tags on matching **snack_name**.

```sql
SELECT COUNT(*) AS joined_rows
FROM campus_snack_orders AS o
INNER JOIN campus_snack_tags AS t
  ON t.snack_name = o.snack_name;
```

**Output**

```
joined_rows
-----------
68         
```

#### <font color='#c2410c'>Logic Explanation</font>

- **samosa** carries **two** tags, so each of its **11** order lines becomes **two** joined rows when you attach tags.
- Snacks with no tag rows drop out of this inner join, so the full tag join shows **68** rows—not **120**—unless you plan the keys first.

<p align="center"><img src="images/04_tag_join_fanout.png" alt="Bar chart showing 120 order rows versus 68 rows after inner join to snack tags" width="900"></p>

### <font color='green'>Extending it: revenue by food group since 10 Nov</font>

```sql
SELECT m.food_group, SUM(o.qty * o.unit_price_rupees) AS revenue
FROM campus_snack_orders AS o
INNER JOIN campus_snack_menu AS m
  ON m.snack_name = o.snack_name
WHERE o.order_date >= '2025-11-10'
GROUP BY m.food_group
ORDER BY revenue DESC;
```

**Output**

```
food_group  revenue
----------  -------
savoury     3806   
drink       1585   
bakery      204    
```

<p align="center"><img src="images/03_revenue_by_food_group.png" alt="Horizontal bar chart of revenue by food group savoury drink and bakery since 2025-11-10" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Where should `order_date >= '2025-11-10'` sit in the food-group revenue query?

**Options:**
- A) After `ORDER BY`
- B) In `WHERE` before `GROUP BY`
- C) Inside the join `ON` clause only, never in `WHERE`
- D) In place of `GROUP BY`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — filters must come before sort.
- **B)** Correct — row date filter before grouping.
- **C)** Wrong — date lives on orders; **WHERE** on **o** is normal.
- **D)** Wrong — still need **GROUP BY** for per-group sums.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Kiran prints a fair desk report: split tables for clarity, **INNER JOIN** for matched menu facts, **LEFT JOIN** for empty blocks and card-only snacks, and a revenue **GROUP BY** after a row filter.

> <font color='purple'>**How many rows does **INNER JOIN** to the menu return from **120** orders?**</font>

```sql
SELECT COUNT(*) AS rows_after_inner
FROM campus_snack_orders AS o
INNER JOIN campus_snack_menu AS m
  ON m.snack_name = o.snack_name;
```

**Output**

```
rows_after_inner
----------------
115             
```

### <font color='green'>Outcome</font>

| | Kiran's chat | Join-aware SQL |
|:--|:-:|:-:|
| Muffin orders on menu card | Assumed all matched | **5** lines have no menu partner |
| Inner join row count | Said **120** | **115** |
| **BLOCK-D** | Missing | **LEFT JOIN** shows **0** orders |
| Savoury revenue since 10 Nov | Hand sum | **3806** rupees from one query |

> <font color='green'>**Therefore,**</font> the counter splits facts across tables, joins on shared keys, picks **INNER** or **LEFT** on purpose, and predicts row counts before signing a treasurer report.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **115** rows after inner join to the menu.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain why data is split across related tables and why we join them | Orders repeat; menu and blocks stay one row per key |
| Write an INNER JOIN to combine matching rows across two tables | `ON m.snack_name = o.snack_name` adds **food_group** |
| Write a LEFT JOIN and explain how it preserves unmatched rows from the left table | **gulab jamun** and **BLOCK-D** stay visible with zero counts |
| Predict how many rows a join will return before running it | Muffin gap → **115**; tag join → **68** on tagged snacks |
| Combine a join with WHERE and GROUP BY to answer a business question on a sales dataset | Savoury leads **3806** since **2025-11-10** |
| **Practical value** | Hostel treasurers stop losing blocks and off-menu sales quietly |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.