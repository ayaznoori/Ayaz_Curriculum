# <font color='#1d4ed8'>Lecture Script: Pandas: Loading and Cleaning Data</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Load SHOP-A listings | Parse a CSV file into a DataFrame using read_csv with a stated separator and index column | 26 |
| 2 | Inspect and filter | Identify a DataFrame's row count, column names and column dtypes<br>Filter rows of a DataFrame using a boolean mask on one column | 32 |
| 3 | Types and drop blanks | Convert a column to a numeric, datetime-free categorical or string dtype<br>Remove rows or columns with missing values, reporting the row loss caused | 32 |
| 4 | Rename for upload | Convert column names to stated new names using a rename mapping | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 contrasts a mask before and after `to_numeric`; Topic 3 reports the **45** rows `dropna` removes.
> Upload `data/seller_a_listings.csv` to Colab; treat **today** in chat as **18 March 2026**.

---

## <font color='blue'>Scenario</font>

Priya sits on a **Myntra-style** seller onboarding desk for **Seller A**. Every evening she receives one comma-separated export for **SHOP-A**: **120** listing rows with `listing_id`, `shop_code`, `title`, `category`, and `price_rupees`.

Friday's file looked fine in a spreadsheet preview, but **45** price cells were empty and several categories mixed kurta, dupatta, top, and jeans. The upload portal rejects rows with blank prices, yet leadership still wants a count of premium kurtas priced at **500** rupees or more before the weekend sale goes live.

The CSV in `data/seller_a_listings.csv` is invented for teaching. Colab cells below read that file after you upload it to the notebook.

> <font color="red">**🎯 Instructor Note**</font> Myntra is only the setting; do not claim it uses this file.

---

## <font color='blue'>Problem Statement</font>

Priya imported Friday's export and filtered `price_rupees >= 500` while prices were still blank in some rows. Her notebook returned **50** rows, but every high-price kurta she checked in the sheet was missing from the result. She then renamed columns manually in Excel, broke the `shop_code` header, and the portal rejected the whole upload while the sale clock was running.

> <font color='purple'>**How do we load, inspect, filter, fix types, drop blank prices, and rename columns so SHOP-A can upload without silent row loss?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which call shows column dtypes fastest: **head**, **dtypes**, **plot**, **len**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **pandas** and uploaded `data/seller_a_listings.csv`. Last session you summed Seller A daily units with NumPy in **NumPy Arrays and Vectorisation**; today the same **SHOP-A** catalogue sits in a table you can load and clean before grouping or merging.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `read_csv`, `shape`, `columns` | Load CSV and see row and column names |
| 2 | `dtypes`, boolean mask, `to_numeric` | Inspect types and filter rows safely |
| 3 | `astype("category")`, `dropna` | Fix dtypes and drop rows with blanks |
| 4 | `rename`, `head` | Standardise names and spot-check |

---

## <font color='blue'>How: Walking Through Priya's Friday Upload</font>

```mermaid
flowchart LR
    A["Topic 1<br>Load and<br>inspect"] --> B["Topic 2<br>Mask and<br>dtypes"]
    B --> C["Topic 3<br>Numeric and<br>dropna"]
    C --> D["Topic 4<br>Rename and<br>check"]
    D --> E["Closing<br>Portal<br>ready"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Load SHOP-A Listings</font> `26 min`

> <font color='purple'>**After NumPy vectors on daily units, why load a catalogue with pandas instead of a bare Python list?**</font>

Last session you wrapped unit counts in `np.array` and ran math without hand loops. A product file has named columns and **120** rows, so pandas keeps column labels attached while you clean.

### <font color='green'>Example: read_csv with index</font>

> <font color='purple'>**How many rows load, and what are the column names?**</font>

`read_csv` opens the comma-separated catalogue file and returns a **DataFrame**; `index_col` lifts `listing_id` off the columns so each product keeps one labelled row.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and four column names after the index is set.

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

- Line 2 reads comma-separated text, uses `listing_id` as the row index, and keeps seller columns in the body.
- Line 3 prints the row count first, then the list of column names.

> <font color='green'>**Result**</font> Priya sees one row per listing and the exact headers the portal expects.

<p align="center"><img src="images/01_category_counts.png" alt="Bar chart of listing counts per category for 120 SHOP-A rows" width="900"></p>

### <font color='green'>Extending it: shop code and first titles</font>

> <font color='purple'>**Does every row still belong to SHOP-A?**</font>

```python
print(df["shop_code"].unique()[0], df["title"].iloc[0][:6])
```

**Output**

```
SHOP-A Item 1
```

> <font color='green'>**Result**</font> The shop code is uniform and titles are present on the first row, so the file grain is one listing per row.

### <font color='purple'>Quiz 1</font>

**Question:** Which argument makes `listing_id` the row index instead of a normal column?

**Options:**
- A) `header=None`
- B) `sep=";"`
- C) `index_col="listing_id"`
- D) `dtype=str`

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: `header=None` would invent generic column names.
- **B)** Wrong: the file uses commas, not semicolons.
- **C)** Correct: `index_col` lifts `listing_id` into the index.
- **D)** Wrong: `dtype` forces types; it does not choose the index.

---

## <font color='blue'>Topic 2: Inspect and Filter</font> `32 min`

> <font color='purple'>**Which dtype does `price_rupees` show before cleaning, and how many kurta rows exist?**</font>

Priya inspects the table before she trusts any filter. **dtypes** tell her whether prices are already numbers, and a **boolean mask** marks rows where `category` equals kurta so she can count them without opening Excel.

### <font color='green'>Example: dtypes and kurta mask</font>

> <font color='purple'>**What three-letter prefix appears for `price_rupees`, and how many rows match kurta?**</font>

`df.dtypes["price_rupees"]` names the storage type, and `(df["category"] == "kurta")` builds a True/False column whose `.sum()` counts matching rows.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `flo` and **31** kurta rows.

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

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 prints the first three characters of the dtype name for `price_rupees`.
- Line 2 builds a boolean Series that is True wherever `category` equals kurta.
- Line 3 counts True values with `.sum()`.

> <font color='green'>**Result**</font> Priya knows the price column is already float-typed in the raw read, but blanks will still fail later filters until she coerces them.

<p align="center"><img src="images/02_price_histogram.png" alt="Histogram of numeric listing prices after empty cells are ignored" width="900"></p>

### <font color='green'>Extending it: filter after to_numeric</font>

> <font color='purple'>**How many kurtas cost at least 500 rupees once blanks become NaN?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **15** rows: only priced kurtas survive the numeric comparison.

```python
prices = pd.to_numeric(df["price_rupees"], errors="coerce")
hi_kurta = (df["category"] == "kurta") & (prices >= 500)
print(int(hi_kurta.sum()))
```

**Output**

```
15
```

> <font color='green'>**Result**</font> Coercing first avoids the silent mismatch Priya saw when she filtered before fixing blanks.

> <font color='#b45309'>**Common mistake**</font> Filtering on `price_rupees` while empty cells are still unreadable gives a misleading row count; coerce or drop blanks before numeric comparisons.

<p align="center"><img src="images/04_kurta_price_filter.png" alt="Bar chart comparing all kurta rows versus kurtas priced at 500 rupees or more" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Why call `pd.to_numeric(..., errors="coerce")` before `>= 500`?

**Options:**
- A) Empty prices become NaN instead of breaking the comparison pipeline
- B) It deletes the DataFrame index
- C) It sorts rows by title alphabetically
- D) It converts categories to integers only

**Correct Answer:** A

**Explanation:**
- **A)** Correct: invalid or blank cells turn into NaN safely.
- **B)** Wrong: the index stays unless you reset it.
- **C)** Wrong: sorting needs `sort_values`.
- **D)** Wrong: `to_numeric` targets the price column, not categories.

---

## <font color='blue'>Topic 3: Types and Drop Blanks</font> `32 min`

> <font color='purple'>**How many rows vanish when blank prices are dropped, and what is the top price left?**</font>

Blank cells in the price column cannot ride along to the marketplace upload. **Coerce** turns unreadable prices into **NaN**, and **dropna** removes any row where title or price is still missing so only complete listings remain.

### <font color='green'>Example: to_numeric and dropna</font>

> <font color='purple'>**What row loss number should Priya report to her manager?**</font>

The printed first number is `before - len(df)` after dropna; the second is the highest surviving **price_rupees** value.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **45** rows removed and max price **799**.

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

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 writes coerced numeric prices back into the column.
- Line 2 stores the row count before dropping blanks.
- Line 3 removes any row with a missing title or price.
- Line 4 prints how many rows disappeared and the maximum surviving price.

> <font color='green'>**Result**</font> **75** listings remain, each with a readable title and price for upload.

<p align="center"><img src="images/03_row_count_before_after.png" alt="Bar chart of row counts before and after dropna on title and price" width="900"></p>

### <font color='green'>Extending it: category as categorical</font>

> <font color='purple'>**What dtype label appears when `category` becomes a categorical column?**</font>

```python
df["category"] = df["category"].astype("category")
print(str(df["category"].dtype)[:4])
```

**Output**

```
cate
```

> <font color='green'>**Result**</font> Categories store distinct labels efficiently without date parsing.

### <font color='purple'>Quiz 3</font>

**Question:** What does `dropna(subset=["title", "price_rupees"])` remove?

**Options:**
- A) Only the index
- B) Rows where either listed column is missing
- C) Rows where both listed columns are present
- D) The shop_code column entirely

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: the index remains on surviving rows.
- **B)** Correct: any row with a null in title or price is dropped.
- **C)** Wrong: that would keep only complete rows, not delete them.
- **D)** Wrong: `subset` names row columns to check, not columns to delete.

---

## <font color='blue'>Topic 4: Rename for Upload</font> `20 min`

> <font color='purple'>**Which new names does the portal expect on title and category?**</font>

The upload spec spells out header strings that do not match Priya's export. **rename** swaps column labels in place while the row values stay the same, so she fixes names once in Colab instead of hand-editing Excel.

### <font color='green'>Example: rename columns</font>

> <font color='purple'>**What are the first three column names after rename?**</font>

The `columns={...}` map rewrites keys only; `df.columns[:3]` lists the first three headers left to right.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `shop_code`, `product_title`, `cat` in that order.

```python
df = df.rename(columns={"title": "product_title", "category": "cat"})
print(df.columns[:3].tolist())
```

**Output**

```
['shop_code', 'product_title', 'cat']
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 maps old header strings to the portal's names without touching row values.
- Line 2 lists the first three headers for a quick eye check.

> <font color='green'>**Result**</font> Headers now match the upload spec instead of Priya's manual Excel edits.

<p align="center"><img src="images/05_clean_rows_by_shop.png" alt="Bar chart of cleaned row counts by shop code" width="900"></p>

### <font color='green'>Extending it: head after cleaning</font>

> <font color='purple'>**How many rows are left for SHOP-A right before export?**</font>

```python
print(len(df), df["cat"].iloc[0])
```

**Output**

```
75 jeans
```

> <font color='green'>**Result**</font> Seventy-five labelled rows are ready to save or upload.

### <font color='purple'>Quiz 4</font>

**Question:** After `rename(columns={...})`, how do you read the new column names?

**Options:**
- A) `df.memory_usage()`
- B) `df.plot()`
- C) `df.columns`
- D) `df.index.dtype`

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: memory usage does not list names.
- **B)** Wrong: plots do not return header strings.
- **C)** Correct: `columns` holds the renamed labels.
- **D)** Wrong: `index.dtype` describes the index, not columns.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**1. Can Priya report how many rows she dropped and how many premium kurtas remain?**</font>

Yes. She dropped **45** blank-price rows, kept **75** priced listings, and counted **15** kurtas at **500** rupees or more after `to_numeric`.

> <font color='purple'>**2. Which dtypes call answers the opening poll?**</font>

```python
print(df.dtypes["price_rupees"].kind, df.dtypes["cat"].name)
```

**Output**

```
f category
```

#### <font color='#c2410c'>Code Explanation</font>

- `dtypes` on the cleaned frame shows price as a float kind and category as categorical — the fast inspection Priya skipped on Friday.

### <font color='green'>Outcome</font>

| | Friday mistake | After pandas clean |
|:--|:-:|:-:|
| Price filter before coerce | Misleading **50** rows | **15** true premium kurtas |
| Rows ready to upload | Rejected file | **75** complete rows |
| Header names | Broken in Excel | `product_title` and `cat` via `rename` |

> <font color='green'>**Therefore,**</font> Priya should load with `read_csv`, inspect `dtypes`, coerce prices, filter with masks, `dropna` with a reported row loss, and `rename` before she clicks upload.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **dtypes**.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Parse a CSV file into a DataFrame using read_csv with a stated separator and index column | `read_csv(..., sep=",", index_col="listing_id")` loads **120** rows. |
| Identify a DataFrame's row count, column names and column dtypes | `shape`, `columns`, and `dtypes` answer what is in the table. |
| Filter rows of a DataFrame using a boolean mask on one column | `(df["category"] == "kurta")` builds a mask; combine with numeric tests after coerce. |
| Convert a column to a numeric, datetime-free categorical or string dtype | `to_numeric` fixes prices; `astype("category")` stores labels. |
| Remove rows or columns with missing values, reporting the row loss caused | `len` before and after `dropna` reported **45** rows lost. |
| Convert column names to stated new names using a rename mapping | `rename(columns={...})` maps title and category to portal names. |
| **Practical value** | Seller A uploads stop failing on blank prices and hand-edited headers. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
