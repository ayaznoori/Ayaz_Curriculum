# <font color='#1d4ed8'>Lecture Script: Cleaning Data I: Missing Values, Duplicates and Outliers</font>

---
## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Spot blanks | Detect missing values in a DataFrame<br>Explain why cleaning matters before analysis | 25 |
| 2 | Drop and fill | Handle missing values by dropping or filling, and choose sensibly | 30 |
| 3 | Duplicate keys | Find and remove duplicate rows | 25 |
| 4 | IQR fences | Detect outliers with the IQR rule and decide whether to keep, cap, or remove them | 30 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 spends time choosing median fill versus drop for votes.

---
## <font color='blue'>Scenario</font>

| View | Campus food sheet for a Blinkit-style express desk |
|:--|:--|
| Raw upload | **126** rows with blanks, copies, and wild costs |
| Partner rule | No duplicate venues; ratings must be numeric before averages |

> <font color="red">**🎯 Instructor Note**</font> Blinkit is only the setting; rows extend the campus_restaurants thread from last session.

---

## <font color='blue'>Problem Statement</font>

Arjun sent the filtered shortlist, but the partner rejected it. Empty ratings broke the mean. Two canteens appeared twice. One cost looked like a typo at six thousand rupees, so every average cost looked wrong.

> <font color='purple'>**How do you find missing cells, drop or fill them wisely, remove duplicates, and tame outliers before you filter again?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For **rating**, is median fill safer than dropping the whole row?" Give learners 30 seconds to respond in chat. Reveal in Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas** missing checks, **dropna**, **fillna**, **duplicated**, **quantile** for IQR, file **`data/campus_restaurants.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | isna, isna().sum() | Count blanks per column |
| 2 | fillna, dropna | Impute or drop rows |
| 3 | duplicated, drop_duplicates | Find repeated rows |
| 4 | quantile, clip | Flag or cap extreme costs |

---
## <font color='blue'>How: Walking Through the Rejected Upload</font>

```mermaid
flowchart LR
    A["Topic 1<br>Detect"] --> B["Topic 2<br>Missing"]
    B --> C["Topic 3<br>Dupes"]
    C --> D["Topic 4<br>IQR"]
    D --> E["Closing<br>114 rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Spot Blanks</font> `25 min`

> <font color='purple'>**After filters and sorts last week, what still hides in cells that look fine at a glance?**</font>

### <font color='green'>Example: count missing cells</font>

```python
import pandas as pd
df = pd.read_csv("data/campus_restaurants.csv")
print(int(df.isna().sum().sum()))
print(int(df["rating"].isna().sum()))
```

**Output**

```
25
10
```

#### <font color='#c2410c'>Code Explanation</font>

- isna marks NaN cells True.
- sum adds missing counts column-wise, then again for the whole table.

> <font color='green'>**Result**</font> Twenty-five missing cells; ten ratings are blank.

<p align="center"><img src="images/01_missing_by_column.png" alt="Missing cells per column" width="900"></p>
<p align="center"><img src="images/02_rating_missing_bar.png" alt="Rating column missing versus present" width="900"></p>

### <font color='green'>Extending it: why clean before analysis</font>

Averages and sorts treat missing values differently than you expect, so partners reject sheets that skip this check.

> <font color='green'>**Result**</font> Cleaning is not extra work; it is the guardrail before filters from session 7.1.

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

## <font color='blue'>Topic 2: Drop and Fill</font> `30 min`

> <font color='purple'>**When is filling a rating better than losing the whole restaurant row?**</font>

### <font color='green'>Example: median fill on rating</font>

```python
rating = pd.to_numeric(df["rating"], errors="coerce")
med = rating.median()
filled = rating.fillna(med)
print(round(float(med), 2))
print(int(filled.isna().sum()))
```

**Output**

```
3.45
0
```

### <font color='green'>Extending it: drop rows missing votes</font>

```python
work = df.copy()
work["rating"] = filled
trim = work.dropna(subset=["votes"])
print(int(trim.shape[0]))
```

**Output**

```
120
```

#### <font color='#c2410c'>Code Explanation</font>

- Median fill keeps rows when only rating was blank.
- dropna on votes removes rows the partner cannot rank.

> <font color='green'>**Result**</font> Median rating is 3.45; one hundred twenty rows still have vote counts.

### <font color='purple'>Quiz 2</font>

**Question:** Which line removes rows where votes is missing?

**Options:**
- A) df.fillna(0)
- B) df.dropna(subset=["votes"])
- C) df.duplicated()
- D) df.describe()

**Correct Answer:** B

**Explanation:**
- **A)** fillna imputes values.
- **B)** dropna with subset targets votes only.
- **C)** duplicated finds copies.
- **D)** describe summarizes numbers.

## <font color='blue'>Topic 3: Duplicate Keys</font> `25 min`

> <font color='purple'>**How do you catch rows that repeat when names and areas match?**</font>

### <font color='green'>Example: exact duplicate count</font>

```python
print(int(df.duplicated().sum()))
deduped = df.drop_duplicates()
print(int(deduped.shape[0]))
```

**Output**

```
5
121
```

### <font color='green'>Extending it: subset on name and area</font>

```python
keyed = df.drop_duplicates(subset=["restaurant_name", "area"], keep="first")
print(int(keyed.shape[0]))
```

**Output**

```
120
```

> <font color='green'>**Result**</font> Five exact copies drop to one hundred twenty-one rows; keyed dedup leaves one hundred twenty venues.

<p align="center"><img src="images/03_duplicate_drop_bar.png" alt="Rows before and after duplicate drop on name and area" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** How do you keep the first row per restaurant and area pair?

**Options:**
- A) dropna()
- B) sort_values only
- C) head()
- D) drop_duplicates(subset=["restaurant_name", "area"], keep="first")

**Correct Answer:** D

**Explanation:**
- **A)** dropna removes missing rows.
- **B)** sorting does not dedupe.
- **C)** head slices rows.
- **D)** subset dedup keeps first key match.

## <font color='blue'>Topic 4: IQR Fences</font> `30 min`

> <font color='purple'>**Which costs are far outside the middle half of the column?**</font>

### <font color='green'>Example: quartiles and outlier count</font>

```python
cost = pd.to_numeric(df["cost_for_two"], errors="coerce")
q1, q3 = cost.quantile([0.25, 0.75])
hi = q3 + 1.5 * (q3 - q1)
out_n = int(((cost < q1 - 1.5 * (q3 - q1)) | (cost > hi)).sum())
print(round(float(q1), 1), round(float(q3), 1))
print(out_n)
print(round(float(hi), 1))
```

**Output**

```
430.0 967.0
3
1772.5
```

### <font color='green'>Extending it: cap high costs</font>

```python
print(round(float(cost.clip(upper=hi).max()), 1))
```

**Output**

```
1772.5
```

> <font color='green'>**Result**</font> Three costs sit above the upper fence; capping pulls the max down to 1772.5.

<p align="center"><img src="images/04_cost_iqr_hist.png" alt="Cost for two with IQR upper fence" width="900"></p>
<p align="center"><img src="images/05_pipeline_rows_bar.png" alt="Partner-ready row count after cleaning pipeline" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** In the IQR rule, the upper fence is Q3 plus what?

**Options:**
- A) 1.5 times the IQR
- B) The mean rating
- C) Row count
- D) Two times the median

**Correct Answer:** A

**Explanation:**
- **A)** Standard fence uses 1.5×IQR above Q3.
- **B)** Mean is unrelated to fences.
- **C)** Row count is not a fence formula.
- **D)** Median is not the IQR multiplier.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Arjun dedupes on name and area, drops voteless rows, fills rating with the median, and caps wild costs before reusing last week’s filters.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: median fill for rating is reasonable when votes and name still matter.

```python
pipe = df.drop_duplicates(subset=["restaurant_name", "area"], keep="first")
pipe = pipe.dropna(subset=["votes"]).copy()
r = pd.to_numeric(pipe["rating"], errors="coerce")
pipe["rating"] = r.fillna(r.median())
c2 = pd.to_numeric(pipe["cost_for_two"], errors="coerce")
q1, q3 = c2.quantile([0.25, 0.75])
pipe["cost_for_two"] = c2.clip(upper=q3 + 1.5 * (q3 - q1))
print(int(pipe.shape[0]), round(float(pipe["rating"].mean()), 2))
```

**Output**

```
114 3.52
```

### <font color='green'>Outcome</font>

| | Raw upload | Clean pipeline |
|:--|:-:|:-:|
| Partner-ready | No | Yes (**114** rows) |

> <font color='green'>**Therefore,**</font> Detect missing values, choose fill or drop per column, dedupe on keys, then cap outliers before any report.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Detect missing values in a DataFrame | Twenty-five missing cells; ten blank ratings. |
| Handle missing values by dropping or filling, and choose sensibly | Median 3.45 fill; drop rows missing votes → 120 rows. |
| Find and remove duplicate rows | Five exact dupes; 120 unique name–area pairs. |
| Explain why cleaning matters before analysis | Filters from last session need trustworthy numbers first. |
| Detect outliers with the IQR rule and decide whether to keep, cap, or remove them | Three high costs; cap at fence 1772.5. |
| **Practical value** | Express food desks reject uploads until this pipeline passes. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.