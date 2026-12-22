# <font color='#1d4ed8'>Lecture Script: Sorting, Limiting, Aliases, and String and Date Functions</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Sort and cap the grid | Sort results with ORDER BY and limit the rows returned | 28 |
| 2 | Friendlier column names | Rename columns and tables with aliases for readable output | 26 |
| 3 | Tidy snack names in the grid | Apply common string and date functions to transform values | 34 |
| 4 | Count orders in a date window | Answer a time-based question such as orders in the last month | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on two-key **ORDER BY**; Topic 3 on **UPPER** and **LENGTH**; Topic 4 uses **order_date** through **2025-11-23** as the desk's latest evening.

---

## <font color='blue'>Scenario</font>

**The risk:** The Haldiram's-style counter must print a **top-eight** tray list and a **last-week** order slice for the mentor chat. If names stay lowercase or dates are counted by hand, the wrong block gets the extra samosa batch.

| Desk ask | SQL tool |
|:--|:--|
| "Show biggest qty first" | **ORDER BY qty DESC**, tie-break **order_id** |
| "Call the price column rupees" | column **alias** with **AS** |
| "Make names shout on the slip" | **UPPER**, **LENGTH**, **SUBSTR** |
| "How many orders since 10 Nov?" | **WHERE order_date >= '2025-11-10'** |

> <font color="red">**🎯 Instructor Note**</font> Haldiram's is only the setting. Load `data/campus_snack_orders.sql` in **MySQL Workbench** or **SQLite**. Chat review date **15 March 2026**; snack **order_date** values stay in **November 2025**.

---

## <font color='blue'>Problem Statement</font>

Volunteer Meera sorted qty in a spreadsheet but forgot tie rows, so two eight-piece muffin lines did not sit together. She renamed columns only in the header row, and the export still said **unit_price_rupees**. For the Sunday summary she counted November dates manually and reported **55** orders when the table had **70** since **2025-11-10**.

> <font color='purple'>**How do you sort, cap, rename, clean text, and slice dates in one SQL report—without retyping 120 rows?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Since 2025-11-10, how many orders: 60, 70, or 80?" Give learners 30 seconds to respond in chat. Reveal in the Closing.

---

## <font color='blue'>What We Will Use</font>

The counter still works on **campus_snack_orders**, the same log volunteers filtered with **WHERE**. This desk pass adds **ORDER BY**, aliases, string helpers, and date filters.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `ORDER BY`, `LIMIT`, tie column | Sort ascending or descending, then cap rows |
| 2 | `AS`, table alias | Rename output columns and shorten table names |
| 3 | `UPPER`, `LENGTH`, `SUBSTR` / `strftime` | Shape text; read year and month from **order_date** |
| 4 | `WHERE order_date …` | Answer "how many in this window?" |

Load `data/campus_snack_orders.sql` once (**120** rows).

---

## <font color='blue'>How: Walking Through the Snack Sort Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>ORDER BY<br>LIMIT"] --> B["Topic 2<br>Aliases"]
    B --> C["Topic 3<br>String<br>functions"]
    C --> D["Topic 4<br>Date<br>window"]
    D --> E["Closing<br>Sunday<br>count"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Sort and Cap the Grid</font> `28 min`

> <font color='purple'>**Which eight orders have the highest qty, with a stable tie-break?**</font>

**ORDER BY** tells the database how to line up rows—here, largest tray counts first. **DESC** means high to low. **LIMIT** caps how many rows come back, so the slip shows eight lines, not all **120**. When two orders share the same qty, a second sort key on **order_id** keeps ties in a fixed order every time Meera runs the report.

### <font color='green'>Example: top eight qty values</font>

**Predict before running: What will happen?**

The next query sorts every order by **qty** descending, uses **order_id** as a tie-break, and keeps only the top eight rows.

> <font color="red">**🎯 Instructor Note**</font> Expect **veg muffin** order **2** first with qty **8**.

```sql
SELECT order_id, snack_name, qty
FROM campus_snack_orders
ORDER BY qty DESC, order_id
LIMIT 8;
```

**Output**

```
order_id  snack_name     qty
--------  -------------  ---
2         veg muffin     8  
7         masala chai    5  
16        veg sandwich   5  
26        mango juice    5  
27        samosa         5  
28        butter cookie  5  
34        masala chai    5  
41        veg sandwich   5  
```

#### <font color='#c2410c'>Code Explanation</font>

- **ORDER BY qty DESC** puts large trays first.
- **order_id** breaks ties when qty matches.
- **LIMIT 8** caps the grid.

<p align="center"><img src="images/01_top_qty_limit8.png" alt="Horizontal bar chart of top eight qty values from campus snack orders after ORDER BY qty DESC LIMIT 8" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Which clause keeps only the first eight sorted rows?

**Options:**
- A) `WHERE qty <= 8`
- B) `LIMIT 8`
- C) `DISTINCT 8`
- D) `COUNT(8)`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — filters qty, not row count.
- **B)** Correct — **LIMIT** caps output rows.
- **C)** Wrong — **DISTINCT** drops duplicate values.
- **D)** Wrong — **COUNT** aggregates.

---

## <font color='blue'>Topic 2: Friendlier Column Names</font> `26 min`

> <font color='purple'>**Can the grid say item, pieces, and rupees without renaming the table on disk?**</font>

An **alias** is a friendlier label on the report only—the real column names on the table stay the same. You write **AS** after a column to rename what prints, and you can give the table a short nickname in **FROM** so **WHERE** and **ORDER BY** are easier to read.

### <font color='green'>Example: column aliases and table alias</font>

The query below renames three output columns and calls the orders table **o** for the first four **order_id** values.

```sql
SELECT snack_name AS item, qty AS pieces,
       unit_price_rupees AS rupees
FROM campus_snack_orders AS o
WHERE o.order_id <= 4
ORDER BY o.order_id;
```

**Output**

```
item           pieces  rupees
-------------  ------  ------
samosa         1       25    
veg muffin     8       38    
samosa         2       25    
filter coffee  4       20    
```

### <font color='purple'>Quiz 2</font>

**Question:** Which keyword renames a column in the result only?

**Options:**
- A) `RENAME`
- B) `AS`
- C) `ALIAS ONLY`
- D) `SET`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — not the SQL keyword here.
- **B)** Correct — **AS** labels the output column.
- **C)** Wrong — invented phrase.
- **D)** Wrong — **SET** is for updates, not taught here.

---

## <font color='blue'>Topic 3: Tidy Snack Names in the Grid</font> `34 min`

> <font color='purple'>**How long is each snack name, and what three-letter tag fits on a narrow slip?**</font>

String functions shape text inside the grid without retyping every snack name. **UPPER** shouts names on the slip, **LENGTH** counts characters for narrow labels, and **SUBSTR** grabs the first few letters when space is tight.

### <font color='green'>Example: UPPER, LENGTH, SUBSTR</font>

First, the desk prints five order ids with each snack name in all capitals.

```sql
SELECT order_id, UPPER(snack_name) AS snack_upper
FROM campus_snack_orders
ORDER BY order_id
LIMIT 5;
```

**Output**

```
order_id  snack_upper  
--------  -------------
1         SAMOSA       
2         VEG MUFFIN   
3         SAMOSA       
4         FILTER COFFEE
5         MASALA CHAI  
```

```sql
SELECT snack_name, LENGTH(snack_name) AS name_len
FROM campus_snack_orders
WHERE order_id IN (4, 5, 8)
ORDER BY order_id;
```

**Output**

```
snack_name     name_len
-------------  --------
filter coffee  13      
masala chai    11      
kachori        7       
```

<p align="center"><img src="images/02_name_length_hist.png" alt="Histogram of snack name character lengths across 120 campus snack order rows" width="900"></p>

### <font color='green'>Extending it: year and month from order_date (SQLite)</font>

```sql
SELECT order_id, order_date,
       strftime('%Y', order_date) AS yr,
       strftime('%m', order_date) AS mo
FROM campus_snack_orders
WHERE order_id IN (1, 60, 120)
ORDER BY order_id;
```

**Output**

```
order_id  order_date  yr    mo
--------  ----------  ----  --
1         2025-11-03  2025  11
60        2025-11-01  2025  11
120       2025-11-01  2025  11
```

> <font color="red">**🎯 Instructor Note**</font> MySQL Workbench users may use **YEAR(order_date)** and **MONTH(order_date)** for the same parts.

### <font color='purple'>Quiz 3</font>

**Question:** Which expression builds a three-character tag from the start of **snack_name** in SQLite?

**Options:**
- A) `LEFT(snack_name, 3)`
- B) `SUBSTR(snack_name, 1, 3)`
- C) `TRIM(3, snack_name)`
- D) `LENGTH(snack_name, 3)`

**Correct Answer:** B

**Explanation:**
- **A)** Wrong — **LEFT** is MySQL-style; SQLite uses **SUBSTR**.
- **B)** Correct — **SUBSTR** with start **1** and length **3**.
- **C)** Wrong — **TRIM** removes spaces.
- **D)** Wrong — **LENGTH** returns a count.

---

## <font color='blue'>Topic 4: Count Orders in a Date Window</font> `22 min`

> <font color='purple'>**How many orders landed on or after 10 November 2025, and what does the last week of the log show?**</font>

Date filters on **order_date** answer “how many since …” without counting rows by hand. **WHERE order_date >= '2025-11-10'** keeps every order on or after that evening. **BETWEEN** picks a start and end date when the mentor wants the last week of the log on one screen.

### <font color='green'>Example: recent window count</font>

The first query counts how many order rows have **order_date** on or after **2025-11-10**.

```sql
SELECT COUNT(*) AS orders_since_nov_10
FROM campus_snack_orders
WHERE order_date >= '2025-11-10';
```

**Output**

```
orders_since_nov_10
-------------------
70                 
```

```sql
SELECT order_id, snack_name, order_date
FROM campus_snack_orders
WHERE order_date BETWEEN '2025-11-17' AND '2025-11-23'
ORDER BY order_date DESC, order_id
LIMIT 8;
```

**Output**

```
order_id  snack_name     order_date
--------  -------------  ----------
11        namkeen mix    2025-11-23
23        veg sandwich   2025-11-23
35        butter cookie  2025-11-23
47        masala chai    2025-11-23
59        kachori        2025-11-23
71        kachori        2025-11-23
83        namkeen mix    2025-11-23
95        masala chai    2025-11-23
```

<p align="center"><img src="images/03_date_window_counts.png" alt="Bar chart comparing 70 orders since 2025-11-10 versus rows in the 17–23 November date window" width="900"></p>

<p align="center"><img src="images/04_orders_by_date.png" alt="Line chart of order row counts per order_date across the November 2025 snack log" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Which filter answers "orders since 2025-11-10"?

**Options:**
- A) `WHERE order_date >= '2025-11-10'`
- B) `WHERE qty >= 10`
- C) `WHERE order_id = '2025-11-10'`
- D) `WHERE snack_name LIKE 'November'`

**Correct Answer:** A

**Explanation:**
- **A)** Correct — date comparison on **order_date**.
- **B)** Wrong — qty filter.
- **C)** Wrong — **order_id** is numeric.
- **D)** Wrong — names do not hold month words.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Meera runs one Workbench report: sorted top trays, aliased headers, tidied names, and a date count that matches the table.

> <font color='purple'>**How many orders since 2025-11-10?**</font>

```sql
SELECT COUNT(*) AS orders_since_nov_10
FROM campus_snack_orders
WHERE order_date >= '2025-11-10';
```

**Output**

```
orders_since_nov_10
-------------------
70                 
```

### <font color='green'>Outcome</font>

| | Spreadsheet sort | SQL report |
|:--|:-:|:-:|
| Top qty tray visible | Sometimes buried | **ORDER BY qty DESC** brings order **2** first |
| Readable headers | Manual rename | **AS item**, **AS pieces** |
| Date window | Hand count **55** | **70** rows since **2025-11-10** |

> <font color='green'>**Therefore,**</font> the desk sorts, limits, aliases, cleans text, and slices **order_date** in one pass on **campus_snack_orders**.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **70** orders since **2025-11-10**.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Sort results with ORDER BY and limit the rows returned | **DESC** plus tie column; **LIMIT** caps rows |
| Rename columns and tables with aliases for readable output | **AS** labels; table alias shortens **FROM** |
| Apply common string and date functions to transform values | **UPPER**, **LENGTH**, **SUBSTR**; read **order_date** parts |
| Answer a time-based question such as orders in the last month | **WHERE order_date** windows answer "how many since…" |
| **Practical value** | Snack and retail desks ship readable, sorted slices |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.