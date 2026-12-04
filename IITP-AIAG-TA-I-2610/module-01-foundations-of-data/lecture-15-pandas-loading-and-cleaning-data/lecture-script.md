# <font color='#1d4ed8'>Lecture Script: Pandas: Loading and Cleaning Data</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Load SHOP-A listings | Parse a CSV file into a DataFrame using read_csv with a stated separator and index column | 26 |
| 2 | Inspect and filter | Identify a DataFrame's row count, column names and column dtypes<br>Filter rows of a DataFrame using a boolean mask on one column | 32 |
| 3 | Types and drop blanks | Convert a column to a numeric, datetime-free categorical or string dtype<br>Remove rows or columns with missing values, reporting the row loss caused | 32 |
| 4 | Rename for upload | Convert column names to stated new names using a rename mapping | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on `price_rupees` strings; Topic 3 reports how many rows `dropna` removes.

---

## <font color='blue'>Scenario</font>

A **Myntra-style** desk hosts Seller A's **SHOP-A** upload file: **`data/seller_a_listings.csv`** with **120** rows and messy `price_rupees` cells.

> <font color="red">**🎯 Instructor Note**</font> Myntra is only the setting. Run in **Google Colab**; upload `data/seller_a_listings.csv`.

---

## <font color='blue'>Problem Statement</font>

Seller A uploaded a file where seven titles were blank and eleven prices were text. The intern filtered `price_rupees > 500` before converting types and got zero rows. She renamed columns by hand in Excel and broke the shop code column.

> <font color='purple'>**How do we load, inspect, filter, fix types, drop blanks, and rename columns safely in pandas?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which call shows dtypes fastest? **head**, **dtypes**, **plot**, **len**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **pandas** and **`data/seller_a_listings.csv`**. Last session you summed Seller A daily units in **NumPy arrays and vectorisation**; today the same **SHOP-A** catalogue lives in a table you can load and clean.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `read_csv`, `shape`, `dtypes` | Load CSV and inspect |
| 2 | boolean mask, `astype`, `to_numeric` | Filter rows and fix types |
| 3 | `dropna`, `rename` | Remove blanks and standardise names |
| 4 | `head` | Spot-check cleaned rows |

---

## <font color='blue'>How: Walking Through the SHOP-A Upload File</font>

```mermaid
flowchart LR
    A["Topic 1<br>Load and<br>inspect"] --> B["Topic 2<br>Filter and<br>types"]
    B --> C["Topic 3<br>Dropna and<br>rename"]
    C --> D["Topic 4<br>Final<br>check"]
    D --> E["Closing<br>Upload<br>ready"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Load SHOP-A Listings</font> `26 min`

> <font color='purple'>**After NumPy vectors, why load a table with pandas instead of a bare list?**</font>

### <font color='green'>Example: read_csv with index</font>

```python
import pandas as pd
df = pd.read_csv("data/seller_a_listings.csv", sep=",", index_col="listing_id")
print(df.shape[0], list(df.columns))
```

**Output**

```
120 ['shop_code', 'title', 'category', 'price_rupees']
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 2 loads comma-separated rows and uses `listing_id` as the index.
- Line 3 prints row count and column names.

### <font color='purple'>Quiz 1</font>

**Question:** What does `df.shape[0]` return?

**Options:**
- A) Row count
- B) Column names
- C) File path
- D) Memory in bytes

**Correct Answer:** A

**Explanation:**
- **A)** Correct: first element of `shape` is rows.
- **B)** Wrong: use `columns`.
- **C)** Wrong: path is separate.
- **D)** Wrong: not a size call.

---

## <font color='blue'>Topic 2: Inspect and Filter</font> `32 min`

> <font color='purple'>**Which column types break a price filter?**</font>

### <font color='green'>Example: dtypes and kurta mask</font>

```python
print(str(df.dtypes["price_rupees"])[:3])
mask = df["category"] == "kurta"
print(mask.sum())
```

**Output**

```
flo
31
```

### <font color='purple'>Quiz 2</font>

**Question:** Why call `to_numeric` before `>= 500`?

**Options:**
- A) Text prices break numeric comparisons
- B) It deletes the DataFrame
- C) It sorts by title
- D) It removes the index

**Correct Answer:** A

**Explanation:**
- **A)** Correct: mixed text and numbers need conversion.
- **B)** Wrong: DataFrame stays.
- **C)** Wrong: sorting is separate.
- **D)** Wrong: index remains unless reset.

---

## <font color='blue'>Topic 3: Types and Drop Blanks</font> `32 min`

> <font color='purple'>**How many rows vanish when we drop blank titles?**</font>

### <font color='green'>Example: to_numeric and dropna</font>

```python
df["price_rupees"] = pd.to_numeric(df["price_rupees"], errors="coerce")
before = len(df)
df = df.dropna(subset=["title", "price_rupees"])
print(before - len(df), int(df["price_rupees"].max()))
```

**Output**

```
45 799
```

### <font color='purple'>Quiz 3</font>

**Question:** What does `dropna(subset=["title"])` do?

**Options:**
- A) Removes rows where title is missing
- B) Fills title with zero
- C) Renames title column
- D) Sorts by title

**Correct Answer:** A

**Explanation:**
- **A)** Correct: rows with null title go away.
- **B)** Wrong: use `fillna` to fill.
- **C)** Wrong: use `rename`.
- **D)** Wrong: use `sort_values`.

---

## <font color='blue'>Topic 4: Rename for Upload</font> `20 min`

### <font color='green'>Example: rename columns</font>

```python
df = df.rename(columns={"title": "product_title", "category": "cat"})
print(df.columns[:3].tolist())
```

**Output**

```
['shop_code', 'product_title', 'cat']
```

### <font color='purple'>Quiz 4</font>

**Question:** After `rename`, how do you list column names?

**Options:**
- A) `df.columns`
- B) `df.shape[0]`
- C) `df.dtypes[0]`
- D) `df.index.col`

**Correct Answer:** A

**Explanation:**
- **A)** Correct: `columns` holds names.
- **B)** Wrong: that is row count.
- **C)** Wrong: dtypes are types.
- **D)** Wrong: no such attribute.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='green'>**Therefore,**</font> Load with `read_csv`, inspect `dtypes`, convert prices, filter with masks, then `dropna` and `rename` before upload.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **dtypes**.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Parse a CSV file into a DataFrame using read_csv with a stated separator and index column | `read_csv(..., index_col="listing_id")` |
| Identify a DataFrame's row count, column names and column dtypes | `shape`, `columns`, `dtypes` |
| Filter rows of a DataFrame using a boolean mask on one column | `mask` with `&` between conditions |
| Convert a column to a numeric, datetime-free categorical or string dtype | `pd.to_numeric` and `astype` |
| Remove rows or columns with missing values, reporting the row loss caused | `len` before and after `dropna` |
| Convert column names to stated new names using a rename mapping | `rename(columns={...})` |
| **Practical value** | SHOP-A uploads stop breaking on blank titles and text prices |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.