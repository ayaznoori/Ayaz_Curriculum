# <font color='#1d4ed8'>Lecture Script: Aggregating and Combining: groupby, merge, and reshape</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Roll up units | Group and aggregate data with groupby | 30 |
| 2 | Attach block notes | Combine DataFrames with merge, mirroring SQL joins | 30 |
| 3 | Rating grid | Reshape data with pivot_table or melt | 25 |
| 4 | Category report | Summarise a dataset by category for reporting | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 links merge keys to SQL **LEFT JOIN**; Topic 3 spends time reading the pivot grid before melt.

---
## <font color='blue'>Scenario</font>

Operations lead Ravi runs a **Swiggy Instamart-style** campus quick-grocery desk. After you filtered and sorted order exports last session, he still holds **120** invented lines in `campus_quick_orders.csv` plus five block rows in `campus_block_notes.csv`. Leadership wants one deck: unit totals per block, rush notes beside the winner, and mean ratings by product category—not a wall of raw lines.

> <font color="red">**🎯 Instructor Note**</font> Swiggy Instamart is only the setting; do not claim it uses this data. Upload both files from **`data/`** in Colab. Fixed run date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

Ravi summed units in a spreadsheet filter and got a different block winner than his teammate. He pasted rush notes by hand and mismatched **Library Wing** with **Hostel Quad**. The chart tool refused his wide sheet until every block–category pair sat in one column.

> <font color='purple'>**How do you group units by block, merge block notes like a SQL join, pivot mean ratings, and melt back for a category report?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which column should **merge** use: **block_name** or **order_line_id**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **groupby**, **merge**, **pivot_table**, **melt**, and **`data/campus_quick_orders.csv`** with **`data/campus_block_notes.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | groupby().sum() | Total units per block |
| 2 | merge(how="left") | Attach rush notes on block_name |
| 3 | pivot_table | Block by category mean rating grid |
| 4 | melt, groupby | Long table and revenue by category |

---
## <font color='blue'>How: Walking Through the Campus Quick Orders</font>

```mermaid
flowchart LR
    A["Topic 1<br>groupby"] --> B["Topic 2<br>merge"]
    B --> C["Topic 3<br>pivot"]
    C --> D["Topic 4<br>melt"]
    D --> E["Closing<br>Hostel Quad"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Roll up units</font> `30 min`

> <font color='purple'>**You used SQL GROUP BY on snack revenue—how do you roll units up to each block in pandas?**</font>

### <font color='green'>Example: total units by block</font>

> <font color='purple'>**Which block sold the most units in the order file?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect two printed lines: a block name then an integer total. A common wrong guess is printing the whole Series object.

```python
import pandas as pd
o = pd.read_csv("data/campus_quick_orders.csv")
by_block = o.groupby("block_name")["units"].sum().sort_values(ascending=False)
print(by_block.index[0])
print(int(by_block.iloc[0]))
```

**Output**

```
Hostel Quad
419
```

#### <font color='#c2410c'>Code Explanation</font>

- **groupby("block_name")** splits rows into one group per block label.
- **["units"].sum()** adds units inside each group; sort puts the leader first.

> <font color='green'>**Result**</font> Hostel Quad leads with four hundred nineteen total units.

<p align="center"><img src="images/01_units_by_block.png" alt="Total units sold by campus block after groupby" width="900"></p>

### <font color='green'>Extending it: average units per product category</font>

```python
cat_mean = o.groupby("product_category")["units"].mean().round(1)
print(cat_mean.idxmax())
print(float(cat_mean.max()))
```

**Output**

```
Staples
16.1
```

> <font color='green'>**Result**</font> Staples lines average sixteen point one units per row—the highest category mean.

### <font color='purple'>Quiz 1</font>

**Question:** What does `o.groupby("block_name")["units"].sum()` return?

**Options:**
- A) One number for the entire table
- B) Total units for each block group
- C) Only the first row of each block
- D) A list of order line ids

**Correct Answer:** B

**Explanation:**
- **A)** That would be `o["units"].sum()` without groupby.
- **B)** sum aggregates within each block group.
- **C)** groupby keeps every group, not one row.
- **D)** order_line_id is not the grouped metric here.

## <font color='blue'>Topic 2: Attach block notes</font> `30 min`

> <font color='purple'>**Which file shares block_name so every order line can pick up a rush note—like SQL LEFT JOIN?**</font>

### <font color='green'>Example: left merge on block_name</font>

> <font color='purple'>**How many rows stay after you attach notes without dropping orders?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect row count **120** and rush note **Late-night peak** for Hostel Quad.

```python
n = pd.read_csv("data/campus_block_notes.csv")
merged = o.merge(n, on="block_name", how="left")
print(int(merged.shape[0]))
print(merged.loc[merged["block_name"] == "Hostel Quad", "rush_note"].iloc[0])
```

**Output**

```
120
Late-night peak
```

#### <font color='#c2410c'>Code Explanation</font>

- **merge(..., on="block_name")** lines up rows where the block label matches on both sides.
- **how="left"** keeps every order line, like **LEFT JOIN** in SQL.

> <font color='green'>**Result**</font> All one hundred twenty order lines remain; Hostel Quad shows **Late-night peak**.

<p align="center"><img src="images/02_lockers_by_block.png" alt="Locker count per block after merge" width="900"></p>

### <font color='green'>Extending it: inner merge row count</font>

```python
inner = o.merge(n, on="block_name", how="inner")
print(int(inner.shape[0]))
```

**Output**

```
120
```

> <font color='green'>**Result**</font> Every order block matches a notes row, so inner and left both keep one hundred twenty lines here.

### <font color='purple'>Quiz 2</font>

**Question:** `merge(o, n, on="block_name", how="left")` keeps which rows?

**Options:**
- A) Only rows from the notes table
- B) Rows whose order_line_id matches
- C) All order rows; fill note columns when block_name matches
- D) Deletes duplicate block names automatically

**Correct Answer:** C

**Explanation:**
- **A)** left keeps all left (order) rows.
- **B)** merge uses block_name, not order_line_id.
- **C)** left join preserves every order row.
- **D)** merge does not dedupe groups by default.

## <font color='blue'>Topic 3: Rating grid</font> `25 min`

> <font color='purple'>**How do you place mean unit_rating at each block–category crossing in one grid?**</font>

### <font color='green'>Example: mean rating pivot</font>

> <font color='purple'>**What is the Hostel Quad mean rating for Snacks in the grid?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect five block rows in the pivot and Snacks at Hostel Quad near **3.87**.

```python
pivot = pd.pivot_table(
    o, values="unit_rating", index="block_name", columns="product_category", aggfunc="mean"
)
print(int(pivot.shape[0]))
print(round(float(pivot.loc["Hostel Quad", "Snacks"]), 2))
```

**Output**

```
5
3.87
```

#### <font color='#c2410c'>Code Explanation</font>

- **index="block_name"** puts each block on its own row.
- **columns="product_category"** spreads categories across columns with **mean** ratings.

> <font color='green'>**Result**</font> Five block rows; Hostel Quad Snacks mean rating is three point eight seven.

<p align="center"><img src="images/03_rating_pivot_heat.png" alt="Mean unit rating pivot block by product category" width="900"></p>

### <font color='green'>Extending it: count lines in each pivot cell</font>

```python
pc = pd.pivot_table(
    o, values="order_line_id", index="block_name", columns="product_category", aggfunc="count"
)
print(int(pc.loc["Hostel Quad", "Snacks"]))
```

**Output**

```
7
```

> <font color='green'>**Result**</font> Seven Snacks order lines sit under Hostel Quad in the file.

### <font color='purple'>Quiz 3</font>

**Question:** `pivot_table` with `index="block_name"` and `columns="product_category"` produces what shape?

**Options:**
- A) Wide table: one row per block, one column per category
- B) Only one column of ratings
- C) A single integer total
- D) Deletes categories with no ratings

**Correct Answer:** A

**Explanation:**
- **A)** index and columns cross to form a grid.
- **B)** Multiple category columns appear.
- **C)** pivot returns a table, not one integer.
- **D)** Missing pairs may show blank cells; categories stay.

## <font color='blue'>Topic 4: Category report</font> `25 min`

> <font color='purple'>**How do you unfold the grid for charts and sum revenue by category for leadership?**</font>

### <font color='green'>Example: melt the pivot</font>

> <font color='purple'>**How many melted rows have a mean rating value?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **25** rows total and **25** non-null mean ratings—all block–category pairs filled here.

```python
long = pivot.reset_index().melt(
    id_vars="block_name", var_name="product_category", value_name="mean_rating"
)
print(int(long.shape[0]))
print(int(long.dropna().shape[0]))
```

**Output**

```
25
25
```

#### <font color='#c2410c'>Code Explanation</font>

- **melt** turns wide category columns into rows while **block_name** stays fixed.
- **dropna()** counts rows that still hold a computed mean.

> <font color='green'>**Result**</font> Twenty-five melted rows; every pair has a mean rating in this dataset.

<p align="center"><img src="images/04_melt_rating_hist.png" alt="Distribution of mean ratings after melt from pivot" width="900"></p>

### <font color='green'>Extending it: summarise revenue by category</font>

```python
rev = o.groupby("product_category")["line_total_rupees"].sum().sort_values(ascending=False)
print(rev.index[0])
print(int(rev.iloc[0]))
```

**Output**

```
Snacks
34120
```

> <font color='green'>**Result**</font> Snacks category line totals sum to thirty-four thousand one hundred twenty rupees—the top category for the report slide.

<p align="center"><img src="images/05_category_counts.png" alt="Order line count by product category" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** `melt(id_vars="block_name")` on a pivot does what?

**Options:**
- A) Drops the block_name column
- B) Sorts only by units sold
- C) Renames order_line_id for every row
- D) Keeps block_name fixed while category labels become rows

**Correct Answer:** D

**Explanation:**
- **A)** id_vars keeps block_name.
- **B)** melt does not sort units.
- **C)** rename is a separate step.
- **D)** category columns unpivot into long rows.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Ravi sends Hostel Quad unit totals with **Late-night peak**, a pivot for leadership, melted rows for charts, and Snacks revenue on the cover slide—the same keyed combine you practised with SQL joins.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: merge on **block_name** because both tables list campus blocks, not individual order lines.

```python
hq = o.loc[o["block_name"] == "Hostel Quad"]
print(round(float(hq["unit_rating"].mean()), 2))
print(int(hq["units"].sum()))
```

**Output**

```
4.02
419
```

### <font color='green'>Outcome</font>

| | Order file alone | Group, merge, reshape |
|:--|:-:|:-:|
| Slide-ready | No | Yes |

> <font color='green'>**Therefore,**</font> Aggregate with groupby, enrich with merge on a shared key like SQL joins, then pivot or melt for the view your chart needs.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Group and aggregate data with groupby | Hostel Quad unit sum is 419. |
| Combine DataFrames with merge, mirroring SQL joins | Left merge on block_name keeps 120 rows with rush notes. |
| Reshape data with pivot_table or melt | Five-by-category pivot; melt yields 25 rows. |
| Summarise a dataset by category for reporting | Snacks revenue totals 34120 rupees; Hostel Quad mean rating 4.02. |
| **Practical value** | Campus ops decks combine rollups, keyed merges, and reshape in one Colab notebook. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.