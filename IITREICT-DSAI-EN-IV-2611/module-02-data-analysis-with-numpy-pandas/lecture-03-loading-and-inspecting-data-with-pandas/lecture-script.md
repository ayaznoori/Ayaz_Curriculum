# <font color='#1d4ed8'>Lecture Script: Loading and Inspecting Data with Pandas</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Load CSV | Load tabular data from a CSV into a DataFrame | 25 |
| 2 | head shape dtypes | Inspect data with head, info, shape, and describe | 25 |
| 3 | describe stats | Read summary statistics from describe: mean, median, standard deviation, and quartiles | 30 |
| 4 | Spot messy cells | Read column types and spot obvious issues<br>Take a first look at a real dataset such as Zomato restaurant data | 30 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on describe and quartiles; Topic 4 names the blank rating and bad cost row.

---
## <font color='blue'>Scenario</font>

**120** invented restaurants near campus live in `data/campus_restaurants.csv` (Zomato-style columns: name, area, cuisine, rating, votes, cost, online order).

> <font color="red">**🎯 Instructor Note**</font> Inspired by food apps near campus; data is invented, not from Zomato.

---

## <font color='blue'>Problem Statement</font>

Analyst Sneha opened a spreadsheet export and sorted by cost. One row showed cost text `unknown` and another had a blank rating. Her slide said median cost was Rs 200 because Excel skipped bad cells silently.

> <font color='purple'>**How do you load the CSV in pandas, read shape and dtypes, trust describe, and flag obvious bad cells?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "After `read_csv`, which check tells you column types fastest? Options: **head**, **dtypes**, **plot**, **import os**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas** `read_csv`, **head**, **shape**, **dtypes**, **describe**; file **`data/campus_restaurants.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | read_csv | Build DataFrame from disk |
| 2 | head, shape, dtypes | First look at size and types |
| 3 | describe, quantile | Mean, spread, quartiles |
| 4 | isna, unique issues | Spot blank rating and text cost |

---
## <font color='blue'>How: Walking Through the Campus Restaurant Table</font>

```mermaid
flowchart LR
    A["Topic 1<br>Load CSV"] --> B["Topic 2<br>head shape dtypes"]
    B --> C["Topic 3<br>describe stats"]
    C --> D["Topic 4<br>Spot messy cells"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Load CSV</font> `25 min`

> <font color='purple'>**You wrote CSV rows in module 1. How does pandas load all 120 restaurants in one call?**</font>

### <font color='green'>Example: shape after load</font>

> <font color='purple'>**How many rows and columns appear?**</font>

```python
import pandas as pd
df = pd.read_csv("data/campus_restaurants.csv")
print(df.shape[0], df.shape[1])
```

**Output**

```
120 7
```

#### <font color='#c2410c'>Code Explanation</font>

- read_csv reads seven columns.
- shape reports 120 rows.

> <font color='green'>**Result**</font> Full table is in memory for inspection.

<p align="center"><img src="images/01_rating_hist.png" alt="01 rating hist.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Which object does `read_csv` return?

**Options:**
- A) list
- B) DataFrame
- C) HTTPS response
- D) NumPy scalar

**Correct Answer:** B

**Explanation:**
- **A)** pandas returns DataFrame.
- **B)** Lists are not returned.
- **C)** HTTP is requests.
- **D)** Scalars are single values.
## <font color='blue'>Topic 2: Head Shape Dtypes</font> `25 min`

> <font color='purple'>**What quick calls show names, size, and which columns store text?**</font>

### <font color='green'>Example: head and dtypes</font>

> <font color='purple'>**What are the first two names and how many object columns?**</font>

```python
print(df.head(2)["restaurant_name"].tolist())
text_cols = len(df.columns) - df.select_dtypes(include="number").shape[1]
print(text_cols)
print(df.shape)
```

**Output**

```
['Canteen A', 'Canteen B']
5
(120, 7)
```

#### <font color='#c2410c'>Code Explanation</font>

- head shows top rows.
- Non-numeric columns count is five.
- shape repeats full size.

> <font color='green'>**Result**</font> Five text columns and two numeric columns match the schema.

<p align="center"><img src="images/04_dtypes_bar.png" alt="04 dtypes bar.png" width="900"></p>

### <font color='green'>Extending it: missing rating count</font>

> <font color='purple'>**How many ratings are missing?**</font>

```python
print(int(df["rating"].isna().sum()))
```

**Output**

```
1
```

> <font color='green'>**Result**</font> One blank rating row exists for later cleaning.

<p align="center"><img src="images/02_mean_rating_by_area.png" alt="02 mean rating by area.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Which pair shows row and column count?

**Options:**
- A) df.shape
- B) df.mean()
- C) df.columns[0]
- D) df.dtypes only

**Correct Answer:** A

**Explanation:**
- **A)** shape is (rows, cols).
- **B)** mean is aggregate.
- **C)** First column name is not size.
- **D)** dtypes alone omit row count.
## <font color='blue'>Topic 3: Describe Stats</font> `30 min`

> <font color='purple'>**What do mean, median, std, and quartiles say about cost and votes?**</font>

### <font color='green'>Example: numeric summaries</font>

> <font color='purple'>**What are rating mean and cost median?**</font>

```python
import pandas as pd
rating = pd.to_numeric(df["rating"], errors="coerce")
cost = pd.to_numeric(df["cost_for_two"], errors="coerce")
print("rating_mean", round(float(rating.mean()), 2))
print("cost_median", float(cost.median()))
print("votes_std", round(float(df["votes"].std()), 1))
```

**Output**

```
rating_mean 3.53
cost_median 669.0
votes_std 243.8
```

#### <font color='#c2410c'>Code Explanation</font>

- coerce turns bad cost text to NaN for stats.
- mean and median summarise centre.
- std shows vote spread.

> <font color='green'>**Result**</font> Centre and spread numbers match describe intent.

<p align="center"><img src="images/03_cost_describe.png" alt="03 cost describe.png" width="900"></p>

### <font color='green'>Extending it: quartiles on cost</font>

> <font color='purple'>**What are Q1 and Q3 for cost?**</font>

```python
print("q25", cost.quantile(0.25), "q75", cost.quantile(0.75))
```

**Output**

```
q25 429.0 q75 954.0
```

> <font color='green'>**Result**</font> Quartiles bracket the middle half of prices.

<p align="center"><img src="images/06_cost_quartiles.png" alt="06 cost quartiles.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Which statistic is least affected by one very high cost outlier?

**Options:**
- A) mean
- B) median
- C) sum
- D) max

**Correct Answer:** B

**Explanation:**
- **A)** Median resists outliers.
- **B)** Mean moves with extremes.
- **C)** Sum also moves.
- **D)** max is the outlier.
## <font color='blue'>Topic 4: Spot Messy Cells</font> `30 min`

> <font color='purple'>**Which restaurant rows show text cost or blank rating?**</font>

### <font color='green'>Example: name the bad rows</font>

> <font color='purple'>**Which names need cleaning?**</font>

```python
bad_cost = df.loc[df["cost_for_two"] == "unknown", "restaurant_name"].iloc[0]
blank = df.loc[df["rating"].isna(), "restaurant_name"].iloc[0]
print(bad_cost)
print(blank)
```

**Output**

```
Mess Point 13
Canteen D
```

#### <font color='#c2410c'>Code Explanation</font>

- Filter cost text unknown.
- isna finds missing rating.
- Print names for the mentor log.

> <font color='green'>**Result**</font> Two obvious issues are flagged before charts.

<p align="center"><img src="images/05_online_order.png" alt="05 online order.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Before trusting `describe` on cost, what should you do with `unknown`?

**Options:**
- A) Ignore file
- B) Coerce to numeric with errors='coerce'
- C) Delete CSV
- D) Sort by name only

**Correct Answer:** B

**Explanation:**
- **A)** coerce makes stats honest.
- **B)** Ignoring loses data.
- **C)** Deleting file is extreme.
- **D)** Sorting does not fix types.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Sneha need load, inspect, describe, and issue flags?**</font>

Yes. shape and dtypes sized the table; describe after coerce gave 3.53 mean rating; two bad rows were named.

> <font color="red">**🎯 Instructor Note**</font> Poll: dtypes.

```python
by_area = df.groupby("area")["restaurant_name"].count().sort_values(ascending=False)
print(by_area.index[0], int(by_area.iloc[0]))
```

**Output**

```
Lake View 26
```

#### <font color='#c2410c'>Code Explanation</font>

- groupby counts restaurants per area.
- prints top area and count.

### <font color='green'>Outcome</font>

| | Sort in Excel | pandas inspect |
|:--|:-:|:-:|
| Sees dtype issues | Easy to miss | Yes |
| Quartiles on messy cost | Skewed | After coerce |

> <font color='green'>**Therefore,**</font> Sneha should read_csv, check dtypes, coerce messy numerics, then describe and flag bad rows.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Load tabular data from a CSV into a DataFrame | read_csv loads 120-by-7 campus restaurants. |
| Inspect data with head, info, shape, and describe | head, shape, and dtypes give a first look. |
| Read summary statistics from describe: mean, median, standard deviation, and quartiles | mean, median, std, and quartiles summarise numeric columns. |
| Read column types and spot obvious issues | object columns and `unknown` cost show type issues. |
| Take a first look at a real dataset such as Zomato restaurant data | Counts by area mimic a Zomato-style first look. |
| **Practical value** | Food and hostel analysts can open real CSV exports safely before cleaning. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
