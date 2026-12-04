# <font color='#1d4ed8'>Lecture Script: Pandas: Grouping and Merging</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Split-apply-combine | Explain the split-apply-combine model behind a groupby operation<br>Aggregate one column by a grouping key using groupby | 30 |
| 2 | Several aggregations | Aggregate several columns with different functions using groupby.agg | 28 |
| 3 | Merge two tables | Join two DataFrames on a shared key using merge<br>Compare inner, left, right and outer joins by which rows survive each | 32 |
| 4 | Pivot summary | Reshape a long table into a two-dimensional summary using pivot_table | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on left versus inner join row counts.

---

## <font color='blue'>Scenario</font>

Seller A's **SHOP-A** desk has **`data/seller_a_orders_small.csv`** (**120** rows) and **`data/seller_a_products_small.csv`** (**30** rows).

> <font color="red">**🎯 Instructor Note**</font> **Google Colab** with uploaded `data/`.

---

## <font color='blue'>Problem Statement</font>

The analyst summed all orders in Excel and double-counted Mumbai. She merged products with `how='inner'` and lost orders whose `product_id` was missing from the product file.

> <font color='purple'>**How do groupby, merge, and pivot_table answer city and category questions without double counting?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which join keeps all orders even without a product match: **inner**, **left**, **right**, **cross**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas** `groupby`, `merge`, `pivot_table`. You cleaned **`seller_a_listings.csv`** in **Pandas: Loading and Cleaning Data**; today you attach orders to products without double counting cities.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `groupby`, `sum` | One number per city |
| 2 | `.agg` | Several metrics at once |
| 3 | `merge`, `how=` | Attach product facts to orders |
| 4 | `pivot_table` | Grid of category by city |

---

## <font color='blue'>How: Walking Through SHOP-A Orders</font>

```mermaid
flowchart LR
    A["Topic 1<br>groupby sum"] --> B["Topic 2<br>agg"]
    B --> C["Topic 3<br>merge"]
    C --> D["Topic 4<br>pivot"]
    D --> E["Closing"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Split-Apply-Combine</font> `30 min`

> <font color='purple'>**What does groupby split before it sums?**</font>

### <font color='green'>Example: units per city</font>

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

- Line 3 groups rows by `city` and sums `quantity` in each group.

### <font color='purple'>Quiz 1</font>

**Question:** In split-apply-combine, what is the split step?

**Options:**
- A) Dividing rows by a key column
- B) Saving a PNG
- C) Importing NumPy only
- D) Dropping the index

**Correct Answer:** A

**Explanation:**
- **A)** Correct: `groupby` creates one group per key.
- **B)** Wrong: plots are separate.
- **C)** Wrong: pandas groups tables.
- **D)** Wrong: index may stay.

---

## <font color='blue'>Topic 2: Several Aggregations</font> `28 min`

### <font color='green'>Example: agg quantity and order count</font>

```python
agg = orders.groupby("city").agg(total_qty=("quantity", "sum"), orders=("order_id", "count"))
print(agg.loc["Mumbai", "total_qty"], agg["orders"].max())
```

**Output**

```
92 46
```

### <font color='purple'>Quiz 2</font>

**Question:** What does `.agg(total_qty=("quantity", "sum"))` build?

**Options:**
- A) A named column from one aggregation
- B) A matplotlib chart
- C) A SQL view
- D) A JSON file

**Correct Answer:** A

**Explanation:**
- **A)** Correct: named output column from `sum`.
- **B)** Wrong: still a DataFrame.
- **C)** Wrong: pandas only here.
- **D)** Wrong: not serialised.

---

## <font color='blue'>Topic 3: Merge Two Tables</font> `32 min`

### <font color='green'>Example: inner vs left row count</font>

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

### <font color='purple'>Quiz 3</font>

**Question:** Which join keeps every order row when products might be missing?

**Options:**
- A) inner
- B) left with orders on the left
- C) cross
- D) none

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: inner drops unmatched orders.
- **B)** Correct: left keeps all left rows.
- **C)** Wrong: cross fans out rows.
- **D)** Wrong: left join exists.

---

## <font color='blue'>Topic 4: Pivot Summary</font> `20 min`

### <font color='green'>Example: quantity by city and category</font>

```python
wide = left.pivot_table(index="city", columns="category", values="quantity", aggfunc="sum", fill_value=0)
print(wide.shape, int(wide.loc["Delhi", "kurta"]))
```

**Output**

```
(3, 3) 27
```

### <font color='purple'>Quiz 4</font>

**Question:** `pivot_table` with `fill_value=0` does what?

**Options:**
- A) Puts zero where no combination existed
- B) Deletes all NaN columns
- C) Sorts by city name only
- D) Converts to CSV

**Correct Answer:** A

**Explanation:**
- **A)** Correct: empty cells become 0.
- **B)** Wrong: columns stay.
- **C)** Wrong: sorting is optional.
- **D)** Wrong: still a DataFrame.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='green'>**Therefore,**</font> Group with `groupby`, attach product columns with `merge(how='left')`, and reshape with `pivot_table`.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain the split-apply-combine model behind a groupby operation | Split by key, apply agg, combine to one row per key |
| Aggregate one column by a grouping key using groupby | `groupby("city")["quantity"].sum()` |
| Aggregate several columns with different functions using groupby.agg | Named tuples in `.agg(...)` |
| Join two DataFrames on a shared key using merge | `merge(..., on="product_id")` |
| Compare inner, left, right and outer joins by which rows survive each | Left keeps all left rows |
| Reshape a long table into a two-dimensional summary using pivot_table | `index`, `columns`, `values`, `aggfunc` |
| **Practical value** | City dashboards match order totals without Excel double counts |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
