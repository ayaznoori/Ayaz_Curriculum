# <font color='#1d4ed8'>Lecture Script: First Look: Nulls and Duplicates plus Histograms</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Name the grain | Describe the grain of a dataset, stating what a single row represents<br>Compute the missingness rate for every column and rank columns by it | 28 |
| 2 | Fill pack minutes | Impute missing numeric values using the column mean or median | 30 |
| 3 | Drop duplicate scans | Remove exact duplicate rows from a dataset | 30 |
| 4 | Histogram pack times | Build a histogram of a continuous variable, choosing a bin width<br>Interpret a histogram to describe a variable's distribution shape and modality | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 states grain aloud; Topic 4 asks learners to name skew before you reveal mean versus median.
> Treat **today** in chat as **22 March 2026**. Upload `data/seller_a_parcel_scans.csv` to **Google Colab**.

---

## <font color='blue'>Scenario</font>

**Evening rush** at a **Dunzo-style** quick-commerce hub for Seller A **SHOP-A**: every parcel scan hits the dispatch board.

| Who | What they hold |
|:--|:--|
| **Meera** (dispatch analyst) | The scan export for tonight's review |
| **Operations lead** | A question about which zone looks slowest |
| **You** | One notebook that must not double-count rows |

**Counts on the export**

- **122** rows in **`data/seller_a_parcel_scans.csv`** before cleaning; **120** unique scans after deduplication
- **One row = one warehouse scan event** for a parcel (`scan_id`, `zone`, `pack_minutes`, optional `note`)
- **3** missing `pack_minutes` values and **3** missing `note` values planned in the file
- **2** exact duplicate rows copied from an earlier paste

> <font color="red">**🎯 Instructor Note**</font> Dunzo is only the setting; the scan file is invented for teaching.

---

## <font color='blue'>Problem Statement</font>

Meera summed `pack_minutes` across the scan file and treated blank cells as zero, so south zone looked faster than it was. She copy-pasted two scan rows twice, so north zone looked busiest. Leadership asked for a histogram of pack minutes, but she plotted the text `note` column instead of the numeric minutes.

> <font color='purple'>**What does each row mean, which columns are missing, how should we fill and dedupe pack minutes, and what shape does the cleaned distribution show?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For a right-skewed pack-minute list, is the mean usually above or below the median? Options: **above**, **below**, **equal**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **pandas** and **seaborn** for the histogram. You charted **SHOP-A** listing lines in **Charts and AI Data Cleaning Prompts**; today you open the parcel scan log that feeds those weekly views and ask what one row means before any sum.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `read_csv`, `isna().mean()` | State grain and rank missing rates |
| 2 | `median`, `fillna` | Impute numeric pack minutes |
| 3 | `duplicated`, `drop_duplicates` | Remove copied scan rows |
| 4 | `histplot`, `bins=` | See shape and skew of pack minutes |

---

## <font color='blue'>How: Walking Through the Scan Log</font>

```mermaid
flowchart LR
    A["Topic 1<br>Grain and<br>missing"] --> B["Topic 2<br>Fill<br>numeric"]
    B --> C["Topic 3<br>Drop<br>dupes"]
    C --> D["Topic 4<br>Histogram<br>shape"]
    D --> E["Closing<br>Trusted<br>board"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Name the Grain</font> `28 min`

> <font color='purple'>**After charts, why state what one row means before you call `.mean()`?**</font>

Dispatch averages go wrong when analysts mix scans, parcels, and days in one mental pile. Saying **one row is one scan** fixes the grain, and **isna().mean()** ranks which columns are blank most often before any fill or drop.

### <font color='green'>Example: grain sentence and missing rank</font>

> <font color='purple'>**How many rows are in the file, and which column has the highest missingness rate?**</font>

`len(df)` counts scan rows; sorting `df.isna().mean()` puts the column with the highest missing share first.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **122** rows and `note` at rate **0.025**.

```python
import pandas as pd
df = pd.read_csv("data/seller_a_parcel_scans.csv")
print("one row is one scan", len(df))
miss = df.isna().mean().sort_values(ascending=False)
print(miss.index[0], round(float(miss.iloc[0]), 3))
```

**Output**

```
one row is one scan 122
note 0.025
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 2 loads the scan export for **SHOP-A**.
- Line 3 states the grain in plain words and prints row count.
- Lines 4–5 compute each column's missing share and sort descending.

> <font color='green'>**Result**</font> The grain is one scan per row; optional notes are missing on **2.5%** of rows, more than any other column.

<p align="center"><img src="images/03_missing_rate_by_column.png" alt="Bar chart of missingness rate per column in parcel scans" width="900"></p>

### <font color='green'>Extending it: missing pack minutes</font>

> <font color='purple'>**How many pack-minute cells are blank?**</font>

```python
print(int(df["pack_minutes"].isna().sum()), round(float(df["pack_minutes"].isna().mean()), 3))
```

**Output**

```
3 0.025
```

> <font color='green'>**Result**</font> Three blank pack-minute cells must be filled or dropped before zone averages.

### <font color='purple'>Quiz 1</font>

**Question:** What does `isna().mean()` return for each column?

**Options:**
- A) The missingness rate per column
- B) The row index of the file
- C) The column dtype only
- D) The count of unique zones

**Correct Answer:** A

**Explanation:**
- **A)** Correct: fraction of rows where the column is missing.
- **B)** Wrong: indexes are not produced by `mean`.
- **C)** Wrong: dtypes use `dtypes`.
- **D)** Wrong: use `nunique` on `zone` for that.

---

## <font color='blue'>Topic 2: Fill Pack Minutes</font> `30 min`

> <font color='purple'>**Three blank pack-minute cells — median or zero?**</font>

Filling with **zero** would drag zone averages down as if those packs took no time. The **median** of non-null pack minutes is a typical middle value that does not chase a few very slow scans.

### <font color='green'>Example: median fill</font>

> <font color='purple'>**What median replaces the blanks, and how many nulls remain?**</font>

`fillna(med)` writes the same median into every blank **pack_minutes** cell; `.isna().sum()` should print **0** after the fill.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect median **28** and **0** nulls after fill.

```python
med = df["pack_minutes"].median()
df["pack_minutes"] = df["pack_minutes"].fillna(med)
print(int(med), df["pack_minutes"].isna().sum())
```

**Output**

```
28 0
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 computes the median pack time on non-null rows.
- Line 2 writes that value into every blank `pack_minutes` cell.

> <font color='green'>**Result**</font> Dispatch averages can sum pack minutes without treating blanks as zero.

### <font color='green'>Extending it: mean versus median after fill</font>

> <font color='purple'>**After fill, is the mean already above the median?**</font>

```python
print(round(df["pack_minutes"].mean(), 1), round(df["pack_minutes"].median(), 1))
```

**Output**

```
28.8 28.0
```

> <font color='green'>**Result**</font> Mean **28.8** sits above median **28.0**, hinting at right skew once duplicates are gone.

<p align="center"><img src="images/04_mean_vs_median_pack.png" alt="Bar chart comparing mean and median pack minutes after median fill" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Why median fill for skewed pack minutes?

**Options:**
- A) It resists a few very large values better than the mean
- B) It always equals the mode
- C) It deletes outliers automatically
- D) It sorts the entire DataFrame by zone

**Correct Answer:** A

**Explanation:**
- **A)** Correct: median stays stable when a long tail exists.
- **B)** Wrong: mode is the most frequent value, not always the median.
- **C)** Wrong: outliers remain unless you clip or filter.
- **D)** Wrong: sorting is a separate step.

---

## <font color='blue'>Topic 3: Drop Duplicate Scans</font> `30 min`

> <font color='purple'>**How many identical rows hide inside 122 scans?**</font>

A pasted export can copy the same scan twice, so north zone totals look twice as busy as the warehouse. **drop_duplicates** keeps the first copy of each identical row across all columns and reports the slimmer table.

### <font color='green'>Example: drop duplicates</font>

> <font color='purple'>**How many rows drop, and what is the cleaned row count?**</font>

`before - len(df)` is how many duplicate rows vanished; the second printed number is the row count that should drive every later average.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **2** rows removed and **120** rows left.

```python
before = len(df)
df = df.drop_duplicates()
print(before - len(df), len(df))
```

**Output**

```
2 120
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 stores the row count before deduplication.
- Line 2 keeps the first copy of each identical row across all columns.

> <font color='green'>**Result**</font> North zone traffic no longer inherits two pasted duplicate scans.

<p align="center"><img src="images/01_row_count_before_after.png" alt="Bar chart of row counts before and after dropping duplicate parcel scans" width="900"></p>

### <font color='green'>Extending it: confirm duplicate count first</font>

> <font color='purple'>**How many duplicated rows were in the raw export?**</font>

```python
raw = pd.read_csv("data/seller_a_parcel_scans.csv")
print(int(raw.duplicated().sum()))
```

**Output**

```
2
```

> <font color='green'>**Result**</font> Two copied rows matched an earlier scan line exactly.

### <font color='purple'>Quiz 3</font>

**Question:** What does `drop_duplicates()` keep by default?

**Options:**
- A) The first copy of each unique row
- B) The last copy only
- C) Only rows that still have nulls
- D) The row with the highest pack minutes

**Correct Answer:** A

**Explanation:**
- **A)** Correct: default `keep='first'`.
- **B)** Wrong: that needs `keep='last'`.
- **C)** Wrong: null handling is separate.
- **D)** Wrong: not a sort or max rule.

---

## <font color='blue'>Topic 4: Histogram Pack Times</font> `22 min`

> <font color='purple'>**One hump or two — and does the tail pull the mean up?**</font>

A **histogram** bins pack minutes so you can see one main hump or a long slow tail. When the mean sits above the median, the tail usually pulls the average upward—**right skew**—before you pick a bin count for the slide.

### <font color='green'>Example: skew check without plotting twice</font>

> <font color='purple'>**Are mean and median ordered for right skew, and is skew positive?**</font>

Compare **mean** and **median** on the cleaned column; `.skew() > 0` flags right-skew when the mean is the larger number.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect mean **28.8**, median **28.0**, and `True` for positive skew.

```python
import seaborn as sns
print(round(df["pack_minutes"].mean(), 1), round(df["pack_minutes"].median(), 1))
print(df["pack_minutes"].skew() > 0)
```

**Output**

```
28.8 28.0
True
```

#### <font color='#c2410c'>Code Explanation</font>

- Compares mean and median on the deduplicated, filled column.
- Positive skew flag matches a right tail on the histogram.

> <font color='green'>**Result**</font> Most scans cluster near typical minutes with a few slow packs stretching the tail.

<p align="center"><img src="images/02_pack_minutes_histogram.png" alt="Histogram of pack minutes with right skew after cleaning" width="900"></p>

### <font color='green'>Extending it: choose a bin count</font>

> <font color='purple'>**Does a twelve-bin histogram still show more than one hundred rows?**</font>

```python
import numpy as np
counts, edges = np.histogram(df["pack_minutes"], bins=12)
print(int(counts.sum()), len(edges) - 1)
```

**Output**

```
120 12
```

> <font color='green'>**Result**</font> Twelve bins cover all **120** cleaned scans; bin width trades detail against noise.

### <font color='purple'>Quiz 4</font>

**Question:** If mean is greater than median on a unimodal numeric column, skew is usually?

**Options:**
- A) Right-skewed
- B) Left-skewed
- C) Perfectly symmetric
- D) Bimodal always

**Correct Answer:** A

**Explanation:**
- **A)** Correct: a high tail pulls the mean above the median.
- **B)** Wrong: left skew pulls the mean below the median.
- **C)** Wrong: symmetry would keep mean and median close.
- **D)** Wrong: bimodal needs two humps, not guaranteed by mean > median.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Can Meera post zone averages without double-counting scans?**</font>

Yes. One row is one scan, missing columns are ranked, pack minutes are median-filled, duplicates drop to **120** rows, and the histogram shows right skew with mean above median.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **above** — right skew lifts the mean above the median.

### <font color='green'>Outcome</font>

| | Meera's first board | After grain, fill, dedupe, histogram |
|:--|:-:|:-:|
| Zone totals | Double-counted north | **120** unique scans |
| Pack-minute centre | Blanks as zero | Median **28** fill |
| Shape story | Notes column plotted | Right-skewed minutes |

> <font color='green'>**Therefore,**</font> Seller A should state the scan grain, rank missingness, median-fill pack minutes, drop **2** duplicate rows, and read the histogram tail before comparing zones on the Dunzo-style board.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Describe the grain of a dataset, stating what a single row represents | One row is one warehouse scan in **122** raw rows. |
| Compute the missingness rate for every column and rank columns by it | `isna().mean()` sorted; `note` and `pack_minutes` at **2.5%** missing. |
| Impute missing numeric values using the column mean or median | `fillna(median)` uses **28** for three pack-minute blanks. |
| Remove exact duplicate rows from a dataset | `drop_duplicates` removes **2** rows to reach **120**. |
| Build a histogram of a continuous variable, choosing a bin width | Twelve bins span cleaned pack minutes. |
| Interpret a histogram to describe a variable's distribution shape and modality | Right skew: mean **28.8** above median **28.0**. |
| **Practical value** | Dispatch boards stop double-counting zones before the evening rush slides go out. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.