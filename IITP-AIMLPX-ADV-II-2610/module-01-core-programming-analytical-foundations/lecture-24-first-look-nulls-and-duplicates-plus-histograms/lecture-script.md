# <font color='#1d4ed8'>Lecture Script: First Look: Nulls and Duplicates plus Histograms</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Name the grain | Describe the grain of a dataset, stating what a single row represents<br>Compute the missingness rate for every column and rank columns by it | 28 |
| 2 | Fill pack minutes | Impute missing numeric values using the column mean or median | 30 |
| 3 | Drop duplicate scans | Remove exact duplicate rows from a dataset | 30 |
| 4 | Histogram pack times | Build a histogram of a continuous variable, choosing a bin width<br>Interpret a histogram to describe a variable's distribution shape and modality | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 states grain aloud; Topic 4 asks learners to name skew before you reveal the tail.

---

## <font color='blue'>Scenario</font>

| Layer | Seller A **SHOP-A** quick-commerce dispatch board |
|:--|:--|
| Grain | One row = one warehouse scan of a parcel |
| File | **`data/seller_a_parcel_scans.csv`** (**122** rows with two duplicate scans) |
| Setting | **Dunzo-style** evening rush (framing only) |

> <font color="red">**🎯 Instructor Note**</font> Dunzo is only the setting. **Google Colab**; upload `data/`. Treat **today** as **22 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Meera summed pack minutes across the scan file and included blank notes twice. Two scan rows were copy-pasted, so north zone looked busiest. Leadership asked for a histogram of pack minutes, but she plotted notes instead of numbers.

> <font color='purple'>**What does each row mean, which columns are missing, how do we fill and dedupe, and what shape do pack minutes show?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For a right-skewed pack-minute list, is the mean usually above or below the median? Options: **above**, **below**, **equal**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **seaborn** for the histogram. You already loaded and cleaned **`seller_a_listings.csv`** in **Pandas: Loading and Cleaning Data**; this file is the next **SHOP-A** scan log after your charts session.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `read_csv`, `isna().mean()` | Grain and missing rates |
| 2 | `fillna`, `median` | Impute pack minutes |
| 3 | `duplicated`, `drop_duplicates` | Remove copied scans |
| 4 | `sns.histplot`, `bins=` | See shape of pack minutes |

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

> <font color='purple'>**After charts, why state what one row means before any mean?**</font>

### <font color='green'>Example: grain sentence and missing rank</font>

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

- Line 2 loads the scan file into a DataFrame.
- Line 3 states the grain in plain words plus row count.
- Lines 4–5 rank columns by missing share.

### <font color='purple'>Quiz 1</font>

**Question:** What does `isna().mean()` return per column?

**Options:**
- A) Missingness rate
- B) Row index
- C) Column dtype
- D) Unique count

**Correct Answer:** A

**Explanation:**
- **A)** Correct: fraction of rows missing in that column.
- **B)** Wrong: that is not an index call.
- **C)** Wrong: dtypes use `dtypes`.
- **D)** Wrong: use `nunique`.

---

## <font color='blue'>Topic 2: Fill Pack Minutes</font> `30 min`

> <font color='purple'>**Three blank pack-minute cells — median or zero?**</font>

### <font color='green'>Example: median fill</font>

```python
med = df["pack_minutes"].median()
df["pack_minutes"] = df["pack_minutes"].fillna(med)
print(int(med), df["pack_minutes"].isna().sum())
```

**Output**

```
28 0
```

### <font color='purple'>Quiz 2</font>

**Question:** Why median fill for skewed pack minutes?

**Options:**
- A) It resists a few very large values
- B) It always equals the mode
- C) It deletes outliers
- D) It sorts the DataFrame

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: large values affect mean more than median, not equally.
- **B)** Correct: median is steadier than mean when a tail exists.
- **C)** Wrong: outliers remain unless clipped.
- **D)** Wrong: sorting is separate.

---

## <font color='blue'>Topic 3: Drop Duplicate Scans</font> `30 min`

> <font color='purple'>**How many identical rows hide in 122 scans?**</font>

### <font color='green'>Example: drop duplicates</font>

```python
before = len(df)
df = df.drop_duplicates()
print(before - len(df), len(df))
```

**Output**

```
2 120
```

<p align="center"><img src="images/01_row_count_before_after.png" alt="Bar chart of row counts before and after dropping duplicate parcel scans" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** What does `drop_duplicates()` keep by default?

**Options:**
- A) First copy of each unique row
- B) Last copy only
- C) Rows with nulls
- D) Highest pack minutes

**Correct Answer:** A

**Explanation:**
- **A)** Correct: default `keep='first'`.
- **B)** Wrong: that needs `keep='last'`.
- **C)** Wrong: null handling is separate.
- **D)** Wrong: not a sort rule.

---

## <font color='blue'>Topic 4: Histogram Pack Times</font> `22 min`

> <font color='purple'>**One hump or two in pack minutes?**</font>

### <font color='green'>Example: histplot with bins</font>

```python
import seaborn as sns
print(round(df["pack_minutes"].mean(), 1), round(df["pack_minutes"].median(), 1))
print(df["pack_minutes"].skew() > 0)
```

**Output**

```
29.2 28.5
True
```

<p align="center"><img src="images/02_pack_minutes_histogram.png" alt="Histogram of pack minutes with right skew after cleaning" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** If mean > median, skew is usually?

**Options:**
- A) Right-skewed
- B) Left-skewed
- C) Perfectly symmetric
- D) Bimodal always

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: left skew would pull mean below median.
- **B)** Wrong: that pattern fits left skew.
- **C)** Correct: a high tail pulls the mean above the median.
- **D)** Wrong: bimodal needs two humps, not guaranteed.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='green'>**Therefore,**</font> name the grain, rank missing columns, median-fill pack minutes, drop duplicate scans, then read the histogram tail.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **above** (mean above median for right skew).

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Describe the grain of a dataset, stating what a single row represents | One scan row per parcel event |
| Compute the missingness rate for every column and rank columns by it | `isna().mean()` sorted |
| Impute missing numeric values using the column mean or median | `fillna(median)` on pack minutes |
| Remove exact duplicate rows from a dataset | `drop_duplicates` back to 120 rows |
| Build a histogram of a continuous variable, choosing a bin width | `histplot` with chosen `bins` |
| Interpret a histogram to describe a variable's distribution shape and modality | Right skew: mean above median |
| **Practical value** | Dispatch boards stop double-counting zones |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
