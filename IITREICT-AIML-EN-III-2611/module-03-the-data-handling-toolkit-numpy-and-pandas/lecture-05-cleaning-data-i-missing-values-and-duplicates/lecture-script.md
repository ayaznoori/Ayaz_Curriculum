# <font color='#1d4ed8'>Lecture Script: Cleaning Data I: Missing Values and Duplicates</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Spot blanks | Detect missing values in a DataFrame | 28 |
| 2 | Drop and fill | Handle missing values by dropping or filling, and choose sensibly | 35 |
| 3 | Duplicate rows | Find and remove duplicate rows | 27 |
| 4 | Trust the ranking | Explain why cleaning matters before analysis | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on median fill versus dropping rows missing the inspected flag; Topic 4 ties block means to partner trust.

---
## <font color='blue'>Scenario</font>

| Before upload | After an OYO-style hostel quality audit |
|:--|:--|
| **120** room score rows in `data/hostel_room_scores.csv` | Same thread as the Series session, now with blanks and copy-paste repeats |
| Warden runs `describe` and declares North block wins | Partner reruns after `isna`, `fillna`, and `drop_duplicates` |

> <font color="red">**🎯 Instructor Note**</font> OYO is only the setting; scores are invented. **Google Colab** with `data/hostel_room_scores.csv` uploaded.

---

## <font color='blue'>Problem Statement</font>

Meera filtered East block rows with `loc`, then emailed the North versus East average to the partner. Empty clean scores pulled the mean down, seven inspected flags were blank, and ten rows were exact copies of earlier lines. North block looked stronger than it was, and the partner paused the contract.

> <font color='purple'>**How do you detect missing cells, drop or fill them wisely, remove duplicate rows, and prove the ranking only after cleaning?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For **clean_score**, is median fill safer than dropping every row with a blank score?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas** missing helpers, **dropna**, **fillna**, **duplicated**, **drop_duplicates**, file **`data/hostel_room_scores.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | isna, isna().sum() | Count blanks per column |
| 2 | fillna, dropna | Impute scores or drop incomplete rows |
| 3 | duplicated, drop_duplicates | Find and remove repeated rows |
| 4 | mean on a slice | Show how dirty tables mislead block ranks |

---
## <font color='blue'>How: Walking Through the Rejected Hostel Score Sheet</font>

```mermaid
flowchart LR
    A["Topic 1<br>Detect"] --> B["Topic 2<br>Missing"]
    B --> C["Topic 3<br>Dupes"]
    C --> D["Topic 4<br>Why clean"]
    D --> E["Closing<br>103 rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Spot Blanks</font> `28 min`

> <font color='purple'>**After read_csv and boolean filters last session, what still hides in cells that look fine at a glance?**</font>

### <font color='green'>Example: count missing cells</font>

> <font color='purple'>**How many missing values sit in the whole table?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect twenty total missing cells; thirteen in clean_score. Common wrong guess: zero because head() looked full.

```python
import pandas as pd
df = pd.read_csv("data/hostel_room_scores.csv")
print(int(df.isna().sum().sum()))
print(int(df["clean_score"].isna().sum()))
print(int(df["inspected"].isna().sum()))
```

**Output**

```
20
13
7
```

#### <font color='#c2410c'>Code Explanation</font>

- isna marks NaN cells True.
- sum adds missing counts per column, then again for the whole table.

> <font color='green'>**Result**</font> Twenty missing cells: thirteen clean scores and seven inspected flags.

<p align="center"><img src="images/01_missing_by_column.png" alt="Missing cells per column in hostel room scores" width="900"></p>
<p align="center"><img src="images/02_score_missing_bar.png" alt="Clean score column missing versus present counts" width="900"></p>

### <font color='green'>Extending it: column focus</font>

> <font color='purple'>**Which column should you fix before computing any mean?**</font>

> <font color='green'>**Result**</font> clean_score drives rankings; inspected tells the partner whether a walkthrough happened. Count both before fill or drop.

> <font color='#b45309'>**Common mistake**</font> Skipping isna because dtype shows numbers—pandas still stores blanks as NaN after read_csv.

### <font color='purple'>Quiz 1</font>

**Question:** Which call counts missing values per column?

**Options:**
- A) df.head()
- B) df.sort_values()
- C) df.isna().sum()
- D) df.to_csv()

**Correct Answer:** C

**Explanation:**
- **A)** head previews rows.
- **B)** sort_values reorders rows.
- **C)** isna().sum() totals NaN per column.
- **D)** to_csv writes a file.

## <font color='blue'>Topic 2: Drop and Fill</font> `35 min`

> <font color='purple'>**When is filling a clean score better than losing the whole room row?**</font>

### <font color='green'>Example: median fill on clean_score</font>

> <font color='purple'>**What median replaces blank clean scores?**</font>

```python
score = pd.to_numeric(df["clean_score"], errors="coerce")
med = score.median()
filled = score.fillna(med)
print(round(float(med), 1))
print(int(filled.isna().sum()))
```

**Output**

```
80.0
0
```

#### <font color='#c2410c'>Code Explanation</font>

- to_numeric keeps numbers and turns bad text into NaN.
- fillna(med) imputes the middle score for blanks.

> <font color='green'>**Result**</font> Median clean score is 80.0; no blanks remain in filled.

### <font color='green'>Extending it: drop rows missing inspected</font>

> <font color='purple'>**Which rows must leave when the partner needs a yes-or-no inspection flag?**</font>

```python
work = df.copy()
work["clean_score"] = filled
trim = work.dropna(subset=["inspected"])
print(int(trim.shape[0]))
```

**Output**

```
113
```

> <font color='green'>**Result**</font> One hundred thirteen rows still have an inspected value after filling scores.

### <font color='purple'>Quiz 2</font>

**Question:** Which line removes rows where inspected is missing?

**Options:**
- A) df.fillna(0)
- B) df.dropna(subset=["inspected"])
- C) df.duplicated()
- D) df.describe()

**Correct Answer:** B

**Explanation:**
- **A)** fillna imputes values.
- **B)** dropna with subset targets inspected only.
- **C)** duplicated finds copies.
- **D)** describe summarizes numbers.

## <font color='blue'>Topic 3: Duplicate Rows</font> `27 min`

> <font color='purple'>**How do you catch rows that repeat every column from an earlier line?**</font>

### <font color='green'>Example: exact duplicate count</font>

> <font color='purple'>**How many rows are exact copies of a prior row?**</font>

```python
print(int(df.duplicated().sum()))
deduped = df.drop_duplicates()
print(int(deduped.shape[0]))
```

**Output**

```
10
110
```

#### <font color='#c2410c'>Code Explanation</font>

- duplicated marks later copies True.
- drop_duplicates keeps the first of each unique row.

> <font color='green'>**Result**</font> Ten exact duplicate rows; one hundred ten unique rows remain.

<p align="center"><img src="images/03_duplicate_drop_bar.png" alt="Row count before and after dropping exact duplicates" width="900"></p>

### <font color='green'>Extending it: keep first copy</font>

> <font color='purple'>**Why keep='first' when the warden pasted the same line twice?**</font>

```python
first = df.drop_duplicates(keep="first")
print(int(first.shape[0]))
```

**Output**

```
110
```

> <font color='green'>**Result**</font> keep="first" preserves the earliest paste; the later copy disappears.

### <font color='purple'>Quiz 3</font>

**Question:** How do you remove rows that match on every column?

**Options:**
- A) dropna()
- B) sort_values only
- C) head()
- D) drop_duplicates()

**Correct Answer:** D

**Explanation:**
- **A)** dropna removes missing rows.
- **B)** sorting does not dedupe.
- **C)** head slices rows.
- **D)** drop_duplicates removes full-row copies.

## <font color='blue'>Topic 4: Trust the Ranking</font> `20 min`

> <font color='purple'>**Why must the partner see cleaning before trusting a block average?**</font>

### <font color='green'>Example: North block mean shifts after dedupe</font>

> <font color='purple'>**Does North block average change when duplicate rows vanish?**</font>

```python
score = pd.to_numeric(df["clean_score"], errors="coerce")
df2 = df.assign(clean_score=score)
raw_n = round(float(df2[df2["block"] == "North"]["clean_score"].mean()), 2)
ded = df2.drop_duplicates()
fix_n = round(float(ded[ded["block"] == "North"]["clean_score"].mean()), 2)
print(raw_n)
print(fix_n)
```

**Output**

```
78.75
78.08
```

#### <font color='#c2410c'>Code Explanation</font>

- Boolean filter on block keeps North rows only.
- mean on dirty data double-counts pasted duplicates.

> <font color='green'>**Result**</font> North average drops from 78.75 to 78.08 after dedupe—rankings must use the clean table.

<p align="center"><img src="images/04_north_mean_bar.png" alt="North block mean clean score raw upload versus after dedupe" width="900"></p>

### <font color='green'>Extending it: analysis order</font>

> <font color='purple'>**What runs before loc filters or group means on this sheet?**</font>

> <font color='green'>**Result**</font> Detect missing values, choose fill or drop per column, then dedupe—only then block averages match partner rules.

<p align="center"><img src="images/05_pipeline_rows_bar.png" alt="Row count raw upload versus clean pipeline ready for ranking" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Why can duplicated rows inflate a block mean?

**Options:**
- A) They count the same room more than once in the average
- B) They turn numbers into text
- C) They remove the index column
- D) They always set clean_score to NaN

**Correct Answer:** A

**Explanation:**
- **A)** Repeated rows add the same score again to the mean.
- **B)** Duplicates do not change dtype by themselves.
- **C)** Index is unrelated to copy-paste rows.
- **D)** Duplicates can repeat non-missing scores.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Meera dedupes exact rows, drops lines without inspected flags, and median-fills clean scores before she reuses last session’s block filters.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: median fill is reasonable when inspected and room labels still matter.

> <font color='purple'>**1. How many missing cells did we find in Topic 1?**</font>

Twenty missing cells—thirteen in clean_score and seven in inspected.

> <font color='purple'>**2. What does the full cleaning pipeline leave for the partner?**</font>

```python
pipe = df.drop_duplicates(keep="first")
pipe = pipe.dropna(subset=["inspected"]).copy()
s = pd.to_numeric(pipe["clean_score"], errors="coerce")
pipe["clean_score"] = s.fillna(s.median())
print(int(pipe.shape[0]), round(float(pipe["clean_score"].mean()), 2))
```

**Output**

```
103 79.59
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** Topic 3 removes exact duplicate rows.
- **Line 2** Topic 2 drops rows missing inspected.
- **Lines 3–4** Topic 2 median-fills remaining blank scores.

### <font color='green'>Outcome</font>

| | Raw upload | Clean pipeline |
|:--|:-:|:-:|
| Partner-ready | No (**120** rows, blanks, dupes) | Yes (**103** rows, mean **79.59**) |

> <font color='green'>**Therefore,**</font> Detect missing values, choose fill or drop per column, remove duplicate rows, then compute block averages so the OYO-style partner can trust the ranking.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Detect missing values in a DataFrame | Twenty missing cells; thirteen blank clean scores. |
| Handle missing values by dropping or filling, and choose sensibly | Median 80.0 fill; drop seven rows missing inspected → 113 rows. |
| Find and remove duplicate rows | Ten exact dupes; 110 unique full rows. |
| Explain why cleaning matters before analysis | North mean moves from 78.75 to 78.08 after dedupe. |
| **Practical value** | Hostel partners reject score sheets until this pipeline passes. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.