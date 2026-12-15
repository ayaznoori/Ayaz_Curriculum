# <font color='#1d4ed8'>Lecture Script: Pandas: Grouping and Merging</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Split-apply-combine | Explain the split-apply-combine model behind a groupby operation<br>Aggregate one column by a grouping key using groupby | 30 |
| 2 | Several aggregations | Aggregate several columns with different functions using groupby.agg | 28 |
| 3 | Merge two tables | Join two DataFrames on a shared key using merge<br>Compare inner, left, right and outer joins by which rows survive each | 32 |
| 4 | Pivot summary | Reshape a long table into a two-dimensional summary using pivot_table | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 contrasts Excel double-count with `groupby`; Topic 3 names row counts for four join types even when this file fully matches.
> Upload `data/seller_a_orders_small.csv` and `data/seller_a_products_small.csv` to Colab.

---

## <font color='blue'>Scenario</font>

An **Ajio-style** marketplace desk tracks **Seller A** orders from **SHOP-A**. Analyst Anika maintains two invented files: `data/seller_a_orders_small.csv` with **120** order lines (`order_id`, `city`, `product_id`, `quantity`) and `data/seller_a_products_small.csv` with **30** product rows (`product_id`, `category`, `price_rupees`).

**Before Anika fixed her notebook**, leadership saw this on the Monday slide:

| City | Units shown | What went wrong |
|:--|:-:|:-|
| Mumbai | **184** | She pasted the Mumbai subtotal twice in Excel |
| Pune | 70 | Correct |
| Delhi | 61 | Correct |

**After she used split-apply-combine and a left merge**, the same cities should match the grouped totals and every order row should still appear when product facts attach.

> <font color="red">**🎯 Instructor Note**</font> Ajio is only the setting; do not claim it uses these counts. Treat **today** as **18 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Anika emailed a city leaderboard built from a pivot table that summed the entire `quantity` column twice for Mumbai. She then merged products with `how="inner"` on a different project and lost orders whose `product_id` was missing from the product file, even though this week's SHOP-A export fully matches. Leadership nearly cut Pune inventory because Mumbai looked twice as large as reality.

> <font color='purple'>**How do groupby, merge, and pivot_table answer city and category questions without double counting or dropped orders?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which join keeps every order row when a product row might be missing: **inner**, **left**, **right**, **cross**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **pandas** `groupby`, `merge`, and `pivot_table`. You cleaned `seller_a_listings.csv` in **Pandas: Loading and Cleaning Data**; today you total **SHOP-A** orders by city and attach product categories without Excel paste errors.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `groupby`, `sum`, `sort_values` | One total per city |
| 2 | `.agg` with named outputs | Sum quantity and count orders together |
| 3 | `merge`, `how=` | Join orders to products on `product_id` |
| 4 | `pivot_table`, `fill_value` | City-by-category quantity grid |

---

## <font color='blue'>How: Walking Through Anika's City Leaderboard</font>

```mermaid
flowchart LR
    A["Topic 1<br>groupby sum"] --> B["Topic 2<br>agg metrics"]
    B --> C["Topic 3<br>merge joins"]
    C --> D["Topic 4<br>pivot grid"]
    D --> E["Closing<br>Fixed<br>slide"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Split-Apply-Combine</font> `30 min`

> <font color='purple'>**What does groupby split before it sums `quantity` for each city?**</font>

In SQL you already grouped rows with `GROUP BY` when you built order summaries. Pandas uses the same idea: split rows by a key, apply an aggregation, combine to one row per key.

### <font color='green'>Example: units per city</font>

> <font color='purple'>**Which three cities lead on total quantity?**</font>

`groupby("city")` splits order lines by city key, then `.sum()` adds **quantity** inside each group into one total per city.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect Mumbai **92**, Pune **70**, Delhi **61**.

```python
import pandas as pd
orders = pd.read_csv("data/seller_a_orders_small.csv")
by_city = orders.groupby("city")["quantity"].sum().sort_values(ascending=False)
print(by_city.head(3).to_dict())
```

**Output**

```
{'Mumbai': 92, 'Pune': 70, 'Delhi': 61}
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 2 loads all **120** order lines.
- Line 3 splits rows by `city`, sums `quantity` inside each group, and sorts high to low.
- Line 4 prints the top three city totals as a dictionary.

> <font color='green'>**Result**</font> Mumbai should read **92** on the slide, not Anika's mistaken **184**.

<p align="center"><img src="images/01_city_quantity_totals.png" alt="Bar chart of total quantity sold per city after groupby" width="900"></p>

### <font color='green'>Extending it: how many cities appear?</font>

> <font color='purple'>**How many distinct city keys does the split step create?**</font>

```python
print(orders["city"].nunique(), int(by_city.sum()))
```

**Output**

```
3 223
```

> <font color='green'>**Result**</font> Three groups combine to **223** total units, the same sum as the raw column but reached through split-apply-combine.

<p align="center"><img src="images/05_before_after_mumbai.png" alt="Grouped bar chart comparing wrong Mumbai double count to correct groupby total" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** In split-apply-combine, what does the apply step do?

**Options:**
- A) Renames columns for upload
- B) Runs a function such as sum inside each group
- C) Saves a matplotlib PNG to disk
- D) Parses JSON from an API string

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: rename is separate from groupby.
- **B)** Correct: apply runs `sum`, `mean`, or similar per group.
- **C)** Wrong: plots are optional visuals.
- **D)** Wrong: JSON parsing is unrelated here.

---

## <font color='blue'>Topic 2: Several Aggregations</font> `28 min`

> <font color='purple'>**Can one groupby return both total units and order count per city?**</font>

Anika's slide needs volume and ticket count on the same table. **agg** lets one `groupby` run several named summaries—here a sum on **quantity** and a count on **order_id**—so she does not rebuild the city split twice.

### <font color='green'>Example: agg quantity and order count</font>

> <font color='purple'>**What are Mumbai's total units and the largest order count across cities?**</font>

Each tuple inside **agg** names an output column and picks the function; `.loc["Mumbai", "total_qty"]` reads one city cell from the combined table.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **92** for Mumbai and **46** as the max order count.

```python
agg = orders.groupby("city").agg(total_qty=("quantity", "sum"), orders=("order_id", "count"))
print(agg.loc["Mumbai", "total_qty"], agg["orders"].max())
```

**Output**

```
92 46
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 names two output columns: `total_qty` from summing `quantity`, `orders` from counting `order_id`.
- Line 2 reads Mumbai's sum and the maximum order count among cities.

> <font color='green'>**Result**</font> Anika can show both volume and ticket count on one table without a second pivot.

<p align="center"><img src="images/02_city_agg_metrics.png" alt="Dual-axis chart of total quantity and order count per city" width="900"></p>

### <font color='green'>Extending it: mean quantity per city</font>

> <font color='purple'>**What is the overall mean quantity per order line?**</font>

```python
print(round(orders["quantity"].mean(), 2))
```

**Output**

```
1.86
```

> <font color='green'>**Result**</font> A light check against future outliers: typical lines carry fewer than two units.

### <font color='purple'>Quiz 2</font>

**Question:** What does `.agg(total_qty=("quantity", "sum"))` create?

**Options:**
- A) A SQL connection object
- B) A matplotlib figure handle only
- C) A named result column from one aggregation
- D) A JSON file on disk

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: pandas stays in memory here.
- **B)** Wrong: agg returns a DataFrame column.
- **C)** Correct: the tuple names the output and picks `sum`.
- **D)** Wrong: nothing is written to disk automatically.

---

## <font color='blue'>Topic 3: Merge Two Tables</font> `32 min`

> <font color='purple'>**Which join keeps all **120** order rows when attaching product categories?**</font>

Orders and products share **product_id**, but the join **how** rule decides whether unmatched rows survive. A **left** merge keeps every order line from the left table; an **inner** merge keeps only rows that find a match in products.

### <font color='green'>Example: inner vs left row count</font>

> <font color='purple'>**Do inner and left merges both return **120** rows on this matched file?**</font>

`merge(..., on="product_id", how=...)` stacks product columns beside orders; printing `len(inner)` and `len(left)` shows when keys are missing on messier exports.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `120 120` — every `product_id` in orders exists in products today.

```python
products = pd.read_csv("data/seller_a_products_small.csv")
inner = orders.merge(products, on="product_id", how="inner")
left = orders.merge(products, on="product_id", how="left")
print(len(inner), len(left))
```

**Output**

```
120 120
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 2 loads the **30**-row product table.
- Lines 3-4 attach product columns on `product_id` with inner and left join rules.
- Line 5 prints row counts so learners see when joins drop rows on other files.

> <font color='green'>**Result**</font> Left join keeps every order row even when a product match is missing; inner would drop unmatched orders on messier data.

<p align="center"><img src="images/03_merge_row_counts.png" alt="Bar chart comparing row counts after inner and left merge" width="900"></p>

### <font color='green'>Extending it: four join types</font>

> <font color='purple'>**What row counts appear for right and outer joins on this export?**</font>

```python
right = orders.merge(products, on="product_id", how="right")
outer = orders.merge(products, on="product_id", how="outer")
print(len(right), len(outer))
```

**Output**

```
120 120
```

> <font color='green'>**Result**</font> When keys align perfectly, counts match, but the rule still matters: left keeps all orders, right keeps all products, inner keeps only matches.

### <font color='purple'>Quiz 3</font>

**Question:** Which `how` value keeps every row from the orders DataFrame when products might be missing?

**Options:**
- A) `left` with orders as the left table
- B) `inner`
- C) `cross`
- D) `right` with products as the right table only

**Correct Answer:** A

**Explanation:**
- **A)** Correct: left preserves all left-side rows.
- **B)** Wrong: inner drops non-matching orders.
- **C)** Wrong: cross multiplies rows combinatorially.
- **D)** Wrong: right prioritises product rows, not orders.

---

## <font color='blue'>Topic 4: Pivot Summary</font> `20 min`

> <font color='purple'>**How do you place cities on rows and categories on columns for quantity totals?**</font>

Leadership wants a spreadsheet-style grid instead of a long order list. **pivot_table** puts **city** on rows, **category** on columns, and sums **quantity** where each pair meets, with **fill_value** dropping a zero into empty cells.

### <font color='green'>Example: quantity by city and category</font>

> <font color='purple'>**What grid shape appears, and how many kurta units sold in Delhi?**</font>

`wide.shape` reports rows by columns; `wide.loc["Delhi", "kurta"]` reads one summed cell from the pivot.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect shape `(3, 3)` and Delhi kurta **27**.

```python
wide = left.pivot_table(index="city", columns="category", values="quantity", aggfunc="sum", fill_value=0)
print(wide.shape, int(wide.loc["Delhi", "kurta"]))
```

**Output**

```
(3, 3) 27
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 sums `quantity` for each city-and-category pair and fills empty cells with zero.
- Line 2 prints the table shape and one cell Anika can cite on the slide.

> <font color='green'>**Result**</font> Leadership sees a readable grid instead of a second Excel paste.

<p align="center"><img src="images/04_pivot_heatmap.png" alt="Heatmap of pivot_table quantities by city and category" width="900"></p>

### <font color='green'>Extending it: top category in Mumbai</font>

> <font color='purple'>**Which category column has the highest Mumbai total?**</font>

```python
print(wide.loc["Mumbai"].idxmax(), int(wide.loc["Mumbai"].max()))
```

**Output**

```
top 45
```

> <font color='green'>**Result**</font> Mumbai's peak category is top at **45** units, a detail the double-counted slide hid.

### <font color='purple'>Quiz 4</font>

**Question:** What does `fill_value=0` do inside `pivot_table`?

**Options:**
- A) Deletes the city index
- B) Converts prices to strings
- C) Replaces missing combination cells with zero
- D) Forces a matplotlib bar chart

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: the index stays.
- **B)** Wrong: pivot works on numeric `values`.
- **C)** Correct: empty city-category pairs show 0 instead of NaN.
- **D)** Wrong: plotting is a separate step.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**1. What Mumbai number should Anika publish after groupby?**</font>

**92** units, not **184** from the double-pasted Excel block.

> <font color='purple'>**2. Which join answers the opening poll when orders must survive missing products?**</font>

```python
print(left.merge(products, on="product_id", how="left").shape[0])
```

**Output**

```
120
```

#### <font color='#c2410c'>Code Explanation</font>

- Re-running left merge confirms all **120** order lines remain attachable for the dashboard.

### <font color='green'>Outcome</font>

| | Before fix | After pandas |
|:--|:-:|:-:|
| Mumbai on slide | **184** (double count) | **92** from `groupby` |
| Orders after product attach | Risk of inner drop on other files | **120** rows with `left` |
| City vs category view | Manual pivot paste | `pivot_table` grid **3×3** |

> <font color='green'>**Therefore,**</font> Anika should total cities with `groupby`, attach products with `merge(how="left")`, and reshape with `pivot_table` before she sends the leaderboard.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **left**.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain the split-apply-combine model behind a groupby operation | Split by `city`, apply `sum`, combine to one row per key. |
| Aggregate one column by a grouping key using groupby | `groupby("city")["quantity"].sum()` fixes Mumbai at **92**. |
| Aggregate several columns with different functions using groupby.agg | Named metrics such as `total_qty` and `orders` share one call. |
| Join two DataFrames on a shared key using merge | `merge(..., on="product_id")` lines up orders and products. |
| Compare inner, left, right and outer joins by which rows survive each | Left keeps all orders; inner would drop gaps on other exports. |
| Reshape a long table into a two-dimensional summary using pivot_table | `index`, `columns`, `values`, and `fill_value=0` build the grid. |
| **Practical value** | City dashboards match warehouse totals without Excel double counts. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
