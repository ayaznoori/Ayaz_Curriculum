# <font color='#1d4ed8'>Lecture Script: Filtering: WHERE and Operators</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Keep one block on screen | Filter rows with WHERE and comparison operators | 30 |
| 2 | Lists, ranges, patterns, blanks | Use IN, BETWEEN, LIKE, and IS NULL | 32 |
| 3 | AND, OR, and NOT together | Combine conditions with AND, OR, and NOT | 28 |
| 4 | Name the high-value snack segment | Isolate a customer or product segment for analysis | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: keep Topic 1 on **=** and **>=**; spend Topic 2 on **LIKE** and **IS NULL** on **special_note**; Topic 3 on parentheses before Topic 4 segment query.

---

## <font color='blue'>Scenario</font>

| Before filters | After **WHERE** on the snack table |
|:--|:--|
| The captain scrolls all **120** rows to find **BLOCK-A** evening chai | One query lists only **BLOCK-A** rows with the columns she needs |
| Prices between ₹20 and ₹35 are checked by eye | **BETWEEN** keeps the band in the grid |
| Eight orders with no **special_note** hide in the paste | **IS NULL** finds blank notes before the kitchen calls back |

A **Haldiram's-style** snack counter beside a coaching hostel still uses one table named `campus_snack_orders`. This week the table adds an optional **special_note** column: eight rows stay blank for teaching.

> <font color="red">**🎯 Instructor Note**</font> Haldiram's is only the setting; do not claim it uses this data. Load `data/campus_snack_orders.sql` once in **SQLite** or **MySQL Workbench**. Fixed review chat date: **15 March 2026**; **order_date** values stay in **2025**.

---

## <font color='blue'>Problem Statement</font>

Block captain Ravi opened last week's full snack paste again and shipped samosas to **BLOCK-C** while hunting a **BLOCK-A** muffin order. A volunteer counted big trays by scrolling qty cells and missed three lines with qty at least **4**. Eight allergy notes were blank in the sheet, but he never filtered them before calling parents.

> <font color='purple'>**How can the desk keep only the rows that match one block, one price band, or one blank note—without scrolling all 120 lines?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "How many orders have qty at least 4: 40, 48, or 52?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**SELECT** already picks which columns appear on **campus_snack_orders** and can show line totals in the grid. **WHERE** goes further and drops whole rows that fail a rule before they reach the screen.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `WHERE`, `=`, `>=`, `<=` | Keep rows that pass a comparison |
| 2 | `IN`, `BETWEEN`, `LIKE`, `IS NULL` | Match lists, ranges, text patterns, and blank notes |
| 3 | `AND`, `OR`, `NOT`, `( )` | Join tests without changing column meaning |
| 4 | multi-test `WHERE` | One segment query for a block and price story |

Load the table once: open `data/campus_snack_orders.sql` and run it. The file holds **120** rows with seven columns including **special_note**.

---

## <font color='blue'>How: Walking Through the Snack Filter Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>WHERE<br>comparisons"] --> B["Topic 2<br>IN LIKE<br>NULL"]
    B --> C["Topic 3<br>AND OR<br>NOT"]
    C --> D["Topic 4<br>Segment<br>report"]
    D --> E["Closing<br>Calm<br>grid"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Keep One Block on Screen</font> `30 min`

> <font color='purple'>**The captain needs only BLOCK-A lines on her screen. How does SQL hide every other block?**</font>

**WHERE** sits after **FROM** and tests each row before you see it. You write a rule such as **block_code = 'BLOCK-A'**. Rows from **BLOCK-B** or **BLOCK-C** fail that test and never appear in the **result set**. The table on disk still holds all **120** orders.

### <font color='green'>Example: BLOCK-A rows with key columns</font>

> <font color='purple'>**What do the first six BLOCK-A orders show?**</font>

The query selects four columns, keeps only **BLOCK-A** rows, sorts by **order_id**, and shows six of them.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect six **BLOCK-A** rows sorted by **order_id**. Wrong guess: every block mixed together.

```sql
SELECT order_id, snack_name, qty, block_code
FROM campus_snack_orders
WHERE block_code = 'BLOCK-A'
ORDER BY order_id
LIMIT 6;
```

**Output**

```
order_id  snack_name     qty  block_code
--------  -------------  ---  ----------
5         masala chai    1    BLOCK-A   
6         mango juice    3    BLOCK-A   
7         masala chai    5    BLOCK-A   
8         kachori        4    BLOCK-A   
11        namkeen mix    4    BLOCK-A   
13        filter coffee  2    BLOCK-A   
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1–2** **SELECT** lists the desk fields.
- **Line 3** **FROM** names the snack table.
- **Line 4** **WHERE** keeps rows with **block_code** equal to **BLOCK-A**.
- **Lines 5–6** **ORDER BY** and **LIMIT** show a readable slice.

> <font color='green'>**Result**</font> The captain sees **BLOCK-A** only, not the full paste.

<p align="center"><img src="images/02_big_orders_by_block.png" alt="Big-quantity orders with qty at least 4 counted by block code on 120 campus snack rows" width="900"></p>

### <font color='green'>Extending it: count big orders with qty at least 4</font>

> <font color='purple'>**How many orders have qty ≥ 4?**</font>

```sql
SELECT COUNT(*) AS big_orders
FROM campus_snack_orders
WHERE qty >= 4;
```

**Output**

```
big_orders
----------
48        
```

> <font color='green'>**Result**</font> **48** big trays need a filter, not a manual scroll.

<p align="center"><img src="images/01_qty_filter_counts.png" alt="Bar chart comparing orders under qty 4 versus qty at least 4 across 120 campus snack rows" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Which clause removes rows before they appear in the grid?

**Options:**
- A) `FROM`
- B) `WHERE`
- C) `SELECT`
- D) `LIMIT`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — **FROM** names the table, it does not filter.
- **B)** Correct — **WHERE** tests each row and drops failures.
- **C)** Wrong — **SELECT** picks columns.
- **D)** Wrong — **LIMIT** caps how many rows display after filtering.

---

## <font color='blue'>Topic 2: Lists, Ranges, Patterns, Blanks</font> `32 min`

> <font color='purple'>**The desk asks for two snack names, a price band, chai names, and blank notes. Can one toolkit cover all four?**</font>

One comparison is not always enough. **IN** checks whether a value is in a short list of snack names. **BETWEEN** keeps unit prices inside a low-to-high band. **LIKE** matches part of a name when you only know a word such as chai. **IS NULL** finds **special_note** cells that were left blank when nothing was typed.

### <font color='green'>Example: IN, BETWEEN, LIKE, IS NULL</font>

> <font color='purple'>**Show samosa or veg muffin rows, prices from 20 to 35, names containing chai, and null notes.**</font>

The first query keeps rows whose snack is samosa or veg muffin; a later count finds how many notes are blank.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Run four short queries on the board; learners predict row counts before each.

```sql
SELECT order_id, snack_name, qty
FROM campus_snack_orders
WHERE snack_name IN ('samosa', 'veg muffin')
ORDER BY order_id
LIMIT 6;
```

**Output**

```
order_id  snack_name  qty
--------  ----------  ---
1         samosa      1  
2         veg muffin  8  
3         samosa      2  
15        samosa      1  
22        samosa      2  
27        samosa      5  
```

```sql
SELECT COUNT(*) AS rows_without_note
FROM campus_snack_orders
WHERE special_note IS NULL;
```

**Output**

```
rows_without_note
-----------------
8                
```

#### <font color='#c2410c'>Code Explanation</font>

- **IN** keeps rows whose snack name is in the list.
- **BETWEEN** (see Extending it) includes both ends of a price band.
- **LIKE '%chai%'** matches text inside a name.
- **IS NULL** finds blank **special_note** cells.

### <font color='green'>Extending it: BETWEEN and LIKE on the same table</font>

```sql
SELECT order_id, snack_name, unit_price_rupees
FROM campus_snack_orders
WHERE unit_price_rupees BETWEEN 20 AND 35
ORDER BY order_id, order_id
LIMIT 6;
```

**Output**

```
order_id  snack_name     unit_price_rupees
--------  -------------  -----------------
1         samosa         25               
3         samosa         25               
4         filter coffee  20               
8         kachori        30               
9         namkeen mix    28               
11        namkeen mix    28               
```

```sql
SELECT order_id, snack_name
FROM campus_snack_orders
WHERE snack_name LIKE '%chai%'
ORDER BY order_id
LIMIT 5;
```

**Output**

```
order_id  snack_name 
--------  -----------
5         masala chai
7         masala chai
12        masala chai
17        masala chai
21        masala chai
```

<p align="center"><img src="images/03_between_price_hist.png" alt="Histogram of unit prices between 20 and 35 rupees after a WHERE BETWEEN filter on campus snack orders" width="900"></p>

<p align="center"><img src="images/04_null_note_counts.png" alt="Bar chart of rows with special_note filled versus eight rows where special_note IS NULL" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** How do you keep rows where **special_note** is blank?

**Options:**
- A) `WHERE special_note = ''`
- B) `WHERE special_note IS NULL`
- C) `WHERE special_note LIKE NULL`
- D) `WHERE special_note = 0`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — empty text is not the same as SQL **NULL** in this table.
- **B)** Correct — **IS NULL** tests a missing note.
- **C)** Wrong — **LIKE** needs a pattern string.
- **D)** Wrong — **special_note** is text, not a number.

---

## <font color='blue'>Topic 3: AND, OR, and NOT Together</font> `28 min`

> <font color='purple'>**BLOCK-A chai orders with qty at least 2 must not include BLOCK-C. How do we join the tests?**</font>

When every test must pass on the same row, chain them with **AND**. **OR** keeps a row if at least one test passes. **NOT** flips one comparison so the opposite rows stay—for example every block except **BLOCK-C**.

### <font color='green'>Example: AND chain on block, name pattern, and qty</font>

This count query keeps only **BLOCK-A** rows whose snack name contains chai and whose **qty** is at least **2**.

```sql
SELECT COUNT(*) AS evening_chai
FROM campus_snack_orders
WHERE block_code = 'BLOCK-A'
  AND snack_name LIKE '%chai%'
  AND qty >= 2;
```

**Output**

```
evening_chai
------------
7           
```

#### <font color='#c2410c'>Code Explanation</font>

- Each **AND** must pass on the same row.
- **LIKE** sits between **AND** like any other test.

### <font color='green'>Extending it: NOT and OR</font>

```sql
SELECT order_id, block_code, snack_name
FROM campus_snack_orders
WHERE NOT block_code = 'BLOCK-C'
ORDER BY order_id
LIMIT 5;
```

**Output**

```
order_id  block_code  snack_name 
--------  ----------  -----------
2         BLOCK-B     veg muffin 
5         BLOCK-A     masala chai
6         BLOCK-A     mango juice
7         BLOCK-A     masala chai
8         BLOCK-A     kachori    
```

> <font color='green'>**Result**</font> **NOT** flips one comparison. Use **OR** when either test alone is enough.

### <font color='purple'>Quiz 3</font>

**Question:** Which query counts **BLOCK-A** chai rows with qty at least **2**?

**Options:**
- A) `WHERE block_code = 'BLOCK-A' OR snack_name LIKE '%chai%'`
- B) `WHERE block_code = 'BLOCK-A' AND snack_name LIKE '%chai%' AND qty >= 2`
- C) `WHERE qty >= 2 AND block_code = 'BLOCK-C'`
- D) `WHERE NOT qty >= 2`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — **OR** keeps rows that fail the block test.
- **B)** Correct — all three tests must pass together.
- **C)** Wrong — wrong block.
- **D)** Wrong — flips qty meaning.

---

## <font color='blue'>Topic 4: Name the High-Value Snack Segment</font> `20 min`

> <font color='purple'>**Which BLOCK-A or BLOCK-B orders have unit price at least 30 and qty at least 3, sorted by line total?**</font>

A **segment** is a slice of orders the desk cares about together—here blocks A or B, prices at least **30** rupees, and trays with qty at least **3**. You stack those tests in one **WHERE** clause, then sort by line total so the biggest lines rise to the top of the grid.

### <font color='green'>Example: segment for the kitchen preview</font>

The query below applies that segment filter and lists six rows with the highest line totals first.

```sql
SELECT order_id, snack_name, qty,
       qty * unit_price_rupees AS line_total
FROM campus_snack_orders
WHERE block_code IN ('BLOCK-A', 'BLOCK-B')
  AND unit_price_rupees >= 30
  AND qty >= 3
ORDER BY line_total DESC, order_id
LIMIT 6;
```

**Output**

```
order_id  snack_name    qty  line_total
--------  ------------  ---  ----------
2         veg muffin    8    304       
16        veg sandwich  5    225       
41        veg sandwich  5    225       
92        veg sandwich  5    225       
26        mango juice   5    200       
61        mango juice   5    200       
```

> <font color='green'>**Result**</font> Row **2** is the eight-piece muffin line the captain almost missed in chat.

### <font color='purple'>Quiz 4</font>

**Question:** Which filter defines the Topic 4 segment?

**Options:**
- A) `WHERE qty = 1`
- B) `WHERE block_code IN ('BLOCK-A','BLOCK-B') AND unit_price_rupees >= 30 AND qty >= 3`
- C) `WHERE special_note IS NOT NULL`
- D) `WHERE order_id > 500`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — smallest orders only.
- **B)** Correct — block list plus price and qty floors.
- **C)** Wrong — note filter, not segment logic.
- **D)** Wrong — no order_id that large exists.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Ravi now filters **campus_snack_orders** instead of scrolling the paste. **WHERE** keeps **BLOCK-A** rows, **IN** and **BETWEEN** shrink lists and price bands, **LIKE** finds chai names, **IS NULL** lists eight blank notes, and **AND** / **NOT** guard the block captain's segment query.

> <font color='purple'>**1. How many big orders (qty ≥ 4) sit in the table?**</font>

```sql
SELECT COUNT(*) AS big_orders FROM campus_snack_orders WHERE qty >= 4;
```

**Output**

```
big_orders
----------
48        
```

> <font color='purple'>**2. Which BLOCK-A veg muffin row still matters for the desk?**</font>

```sql
SELECT order_id, snack_name, qty, block_code
FROM campus_snack_orders
WHERE block_code = 'BLOCK-A' AND snack_name = 'veg muffin'
ORDER BY order_id;
```

**Output**

```
order_id  snack_name  qty  block_code
--------  ----------  ---  ----------
31        veg muffin  2    BLOCK-A   
```

### <font color='green'>Outcome</font>

| | Full paste in chat | Filtered SQL grid |
|:--|:-:|:-:|
| BLOCK mix visible | Easy to mis-read | **WHERE block_code** shows one block |
| Blank allergy notes | Hidden in scroll | **8** rows with **IS NULL** on **special_note** |
| Big tray count | Manual qty scan | **48** rows with **qty >= 4** |
| High-value segment | Lost in noise | **304** rupee muffin line rises to the top |

> <font color='green'>**Therefore,**</font> the snack desk keeps one Haldiram's-style table, trims rows with **WHERE**, and ships one calm grid to the kitchen.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **48** orders have qty at least **4**. Row **2** remains the **304**-rupee muffin tray.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Filter rows with WHERE and comparison operators | **=** and **>=** drop rows before the grid |
| Use IN, BETWEEN, LIKE, and IS NULL | Lists, bands, patterns, and blank **special_note** |
| Combine conditions with AND, OR, and NOT | Every test must pass unless **OR** or **NOT** says otherwise |
| Isolate a customer or product segment for analysis | One multi-test **WHERE** spots high-value block orders |
| **Practical value** | Hostel snack desks filter orders like analysts filter event logs |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.