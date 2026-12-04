# <font color='#1d4ed8'>Lecture Script: Filtering, Sorting, and Deriving Columns</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Multi-condition filters | Filter rows with one or more conditions | 25 |
| 2 | sort_values keys | Sort a DataFrame by one or more columns | 25 |
| 3 | Derived rupee columns | Create derived columns from existing ones | 25 |
| 4 | Dates and shortlist | Derive date-based columns such as month and weekday for time-aware analysis<br>Answer a business question by combining these operations | 35 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on `&` with rating and votes; Topic 4 chains March filters with weekday tags before the partner shortlist.

---
## <font color='blue'>Scenario</font>

| | Mess desk export | Swiggy-style partner inbox |
|:--|:--|:--|
| **Before** | Meera forwards all **120** rows from **`data/campus_eats_listings.csv`** | The lead sees low-rated stalls beside exam-week favourites |
| **After** | Same hostel-area outlets you inspected in **`campus_eats_listings.csv`** | A filtered, sorted table with rupee-per-vote and March review dates |

> <font color="red">**🎯 Instructor Note**</font> Swiggy is only the setting; listings are invented for teaching. Upload **`data/campus_eats_listings.csv`** in Colab. Fixed run date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

Meera sorted outlets by name and emailed the sheet to a campus eats partner. High-vote mess stalls slid to the middle. **`last_review_date`** stayed plain text, so March reviews were counted by hand and a Night Chai row was missed.

> <font color='purple'>**How do you filter, sort, add derived columns, and build date-based columns so the partner gets a short March shortlist?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which step should usually come first: **parse review dates**, **filter rows**, or **sort for display**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **pandas** on uploaded **`data/campus_eats_listings.csv`**. You already load this file with **`read_csv`**, filter with boolean masks on **`loc`**, and coerce types after the tidying sessions.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | &, loc, to_numeric | Keep rows that pass every rule |
| 2 | sort_values | Order by votes then rating |
| 3 | copy, arithmetic columns | Rupees per vote and per star |
| 4 | to_datetime, dt.month, dt.day_name | Month and weekday tags, then combined filter |

---
## <font color='blue'>How: Walking Through the Campus Eats Shortlist</font>

```mermaid
flowchart LR
    A["Topic 1<br>Filter"] --> B["Topic 2<br>Sort"]
    B --> C["Topic 3<br>Derive"]
    C --> D["Topic 4<br>Dates"]
    D --> E["Closing<br>Partner list"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Multi-Condition Filters</font> `25 min`

> <font color='purple'>**Last session you filtered one column with a boolean mask on loc. How do you require rating and votes together on the eats sheet?**</font>

### <font color='green'>Example: rating and vote floor</font>

> <font color='purple'>**Predict before running: What will happen?**</font>

```python
import pandas as pd
df = pd.read_csv("data/campus_eats_listings.csv")
rating = pd.to_numeric(df["rating"], errors="coerce")
good = df.loc[(rating >= 4.0) & (df["votes"] >= 200)]
print(len(good))
```

**Output**

```
38
```

#### <font color='#c2410c'>Code Explanation</font>

- `to_numeric` with `errors="coerce"` turns blanks into missing numbers before compare.
- `&` keeps rows where both tests are True.
- `loc` returns only the passing rows.

> <font color="red">**🎯 Instructor Note**</font> Expected count **38**; three blank ratings fail the rating test.

> <font color='green'>**Result**</font> Thirty-eight outlets pass both rules.

<p align="center"><img src="images/01_filter_kept_bar.png" alt="Outlets after rating and vote filters" width="900"></p>

### <font color='green'>Extending it: Library Lane quality slice</font>

```python
library = df.loc[(df["area_block"] == "Library Lane") & (rating >= 4.0)]
print(len(library))
```

**Output**

```
8
```

> <font color='green'>**Result**</font> Eight Library Lane outlets stay at rating 4.0 or above.

### <font color='purple'>Quiz 1</font>

**Question:** How do you join two column tests in pandas?

**Options:**
- A) Use `and` between Series
- B) Use `&` between conditions
- C) Use `+` only
- D) Use `sort_values`

**Correct Answer:** B

**Explanation:**
- **A)** `and` fails on Series.
- **B)** `&` is element-wise AND.
- **C)** Plus is not logical AND.
- **D)** Sorting is separate.

## <font color='blue'>Topic 2: sort_values Keys</font> `25 min`

> <font color='purple'>**Which outlet should appear first when votes break ties by rating?**</font>

### <font color='green'>Example: votes then rating</font>

```python
top = df.sort_values(["votes", "rating"], ascending=[False, False], na_position="last")
print(top["outlet_name"].iloc[0])
print(int(top["votes"].iloc[0]))
```

**Output**

```
Filter Coffee 6
978
```

> <font color='green'>**Result**</font> Filter Coffee 6 leads with 978 votes.

<p align="center"><img src="images/02_top_votes_bar.png" alt="Top 10 outlets by votes after sort" width="900"></p>

### <font color='green'>Extending it: top star rating</font>

```python
by_star = df.sort_values("rating", ascending=False, na_position="last")
print(by_star["outlet_name"].iloc[0])
```

**Output**

```
Juice Point 17
```

> <font color='green'>**Result**</font> Juice Point 17 tops the rating sort.

### <font color='purple'>Quiz 2</font>

**Question:** What does `na_position="last"` do during a sort?

**Options:**
- A) Drops missing values from the frame
- B) Fills missing values with zero
- C) Pushes missing values to the end of the sort order
- D) Parses date columns

**Correct Answer:** C

**Explanation:**
- **A)** `dropna` removes rows; sort keeps them.
- **B)** Sort does not fill values.
- **C)** Missing ratings trail the sorted rows.
- **D)** Dates use `to_datetime`.

## <font color='blue'>Topic 3: Derived Rupee Columns</font> `25 min`

> <font color='purple'>**How many rupees does each vote cost at the mess counter?**</font>

### <font color='green'>Example: cost per vote</font>

```python
cost = pd.to_numeric(df["cost_for_two"], errors="coerce")
df = df.copy()
df["cost_per_vote"] = cost / df["votes"]
print(round(float(df["cost_per_vote"].median()), 2))
```

**Output**

```
0.66
```

> <font color='green'>**Result**</font> Median cost per vote is 0.66 rupees.

<p align="center"><img src="images/03_cost_per_vote_hist.png" alt="Derived cost per vote column" width="900"></p>

### <font color='green'>Extending it: rupees per star</font>

```python
df["rupees_per_star"] = cost / pd.to_numeric(df["rating"], errors="coerce")
print(round(float(df["rupees_per_star"].median()), 1))
```

**Output**

```
74.8
```

> <font color='green'>**Result**</font> Median rupees per star is 74.8.

### <font color='purple'>Quiz 3</font>

**Question:** Why use `df.copy()` before new columns?

**Options:**
- A) Avoid SettingWithCopy warnings on chained slices
- B) Delete the CSV file from disk
- C) Force iloc-only selection
- D) Hide dtypes in info()

**Correct Answer:** A

**Explanation:**
- **A)** `copy` makes assignment safe.
- **B)** The uploaded file stays unchanged.
- **C)** `iloc` is unrelated.
- **D)** `dtypes` still show.

## <font color='blue'>Topic 4: Dates and Shortlist</font> `35 min`

> <font color='purple'>**Who tops votes among March-onward reviews, and which weekday shows up most often?**</font>

### <font color='green'>Example: March window and leader</font>

```python
dates = pd.to_datetime(df["last_review_date"])
spring = df.loc[dates >= "2025-03-01"]
print(spring.shape[0])
print(spring.sort_values("votes", ascending=False)["outlet_name"].iloc[0])
```

**Output**

```
57
Juice Point 16
```

### <font color='green'>Extending it: review month and weekday</font>

```python
df["review_month"] = dates.dt.month
df["review_weekday"] = dates.dt.day_name()
print(int(df["review_month"].mode().iloc[0]))
print(df["review_weekday"].value_counts().index[0])
```

**Output**

```
1
Monday
```

### <font color='green'>Extending it: partner shortlist answer</font>

```python
rating = pd.to_numeric(df["rating"], errors="coerce")
short = df.loc[(rating >= 4.5) & (df["votes"] >= 400) & (dates >= "2025-03-01")]
short = short.sort_values(["votes", "rating"], ascending=[False, False])
print(len(short))
print(short["outlet_name"].iloc[0])
```

**Output**

```
7
Night Chai 4
```

> <font color='green'>**Result**</font> Fifty-seven March-onward rows; Night Chai 4 leads the seven-row partner shortlist.

<p align="center"><img src="images/04_reviews_by_month.png" alt="Review month counts from parsed dates" width="900"></p>
<p align="center"><img src="images/05_spring_window_bar.png" alt="March-onward review window slice" width="900"></p>
<p align="center"><img src="images/06_weekday_counts.png" alt="Review weekday counts after dt.day_name" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Which accessor adds a weekday name column after parsing dates?

**Options:**
- A) `df.sort_index`
- B) `df.head`
- C) `dates.dt.day_name`
- D) `print(df)`

**Correct Answer:** C

**Explanation:**
- **A)** `sort_index` reorders rows.
- **B)** `head` previews rows.
- **C)** `.dt.day_name` derives weekday labels.
- **D)** `print` only displays text.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Meera parses **`last_review_date`**, filters, sorts, and derives rupee columns before sending seven March-ready outlets led by Night Chai 4.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **parse review dates** first, then **filter**, then **sort** for the partner view.

```python
wing = df.loc[df["area_block"] == "East Wing"]
print(int(wing.shape[0]))
print(round(float(pd.to_numeric(wing["rating"], errors="coerce").mean()), 2))
```

**Output**

```
33
3.89
```

### <font color='green'>Outcome</font>

| | Full 120-row dump | Filter, sort, derive |
|:--|:-:|:-:|
| Partner-ready | No | Yes |

> <font color='green'>**Therefore,**</font> Chain `to_datetime`, boolean filters, `sort_values`, and new columns before exporting a short campus eats list.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Filter rows with one or more conditions | Thirty-eight outlets pass rating and vote rules. |
| Sort a DataFrame by one or more columns | Filter Coffee 6 leads by votes. |
| Create derived columns from existing ones | Median cost per vote is 0.66 rupees. |
| Derive date-based columns such as month and weekday for time-aware analysis | January is month 1 in `review_month`; Monday is the busiest review weekday. |
| Answer a business question by combining these operations | Night Chai 4 tops the seven-row March shortlist. |
| **Practical value** | Hostel-facing eats desks ship focused tables a Swiggy-style partner can act on. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.