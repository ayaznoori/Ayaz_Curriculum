# <font color='#1d4ed8'>Lecture Script: Filtering, Sorting, and Deriving Columns</font>

---
## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Multi-condition filter | Filter rows with one or more conditions | 25 |
| 2 | sort_values | Sort a DataFrame by one or more columns | 25 |
| 3 | New columns | Create derived columns from existing ones | 25 |
| 4 | Dates and answer | Answer a business question by combining these operations<br>Parse dates and times and derive date-based columns for time-aware analysis | 35 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 4 chains spring date filter with sort for the top name.

---
## <font color='blue'>Scenario</font>

**Before:** Arjun emailed all **120** campus restaurants to a Dunzo-style partner lead.

**After:** He should send only strong spring reviewers with a sort order the lead can trust.

> <font color="red">**🎯 Instructor Note**</font> Dunzo is only the setting; rows are invented for teaching.

---

## <font color='blue'>Problem Statement</font>

The partner opened the sheet and saw low-rated canteens mixed with crowd favourites. Sorting by name hid the highest votes. A date column stayed as plain text, so March reviews were counted by hand.

> <font color='purple'>**How do you filter, sort, add derived columns, and parse dates in one Colab flow?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which step should usually come first: **filter**, **sort**, or **parse dates**?" Give learners 30 seconds to respond in chat. Reveal in Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas** filters, **sort_values**, new columns, **to_datetime**, file **`data/campus_restaurants.csv`** (includes **last_review_date**).

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | &, loc | Keep rows matching every rule |
| 2 | sort_values | Order by votes then rating |
| 3 | arithmetic cols | cost per vote |
| 4 | to_datetime, dt.month | Spring window and month tag |

---
## <font color='blue'>How: Walking Through the Partner Shortlist</font>

```mermaid
flowchart LR
    A["Topic 1<br>Filter"] --> B["Topic 2<br>Sort"]
    B --> C["Topic 3<br>Derive"]
    C --> D["Topic 4<br>Dates"]
    D --> E["Closing<br>Short list"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Multi-Condition Filter</font> `25 min`

> <font color='purple'>**You used boolean masks with loc last session. How do you require rating and votes together?**</font>

### <font color='green'>Example: rating and vote floor</font>

```python
import pandas as pd
df = pd.read_csv("data/campus_restaurants.csv")
rating = pd.to_numeric(df["rating"], errors="coerce")
good = df.loc[(rating >= 4.0) & (df["votes"] >= 200)]
print(len(good))
```

**Output**

```
31
```

#### <font color='#c2410c'>Code Explanation</font>

- coerce makes ratings numeric before compare.
- & keeps rows where both tests are True.

> <font color='green'>**Result**</font> Thirty-one restaurants pass both rules.

<p align="center"><img src="images/01_filter_kept_bar.png" alt="Rows after rating and vote filters" width="900"></p>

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

## <font color='blue'>Topic 2: sort_values</font> `25 min`

> <font color='purple'>**Which restaurant should appear first when votes break ties by rating?**</font>

### <font color='green'>Example: votes then rating</font>

```python
top = df.sort_values(["votes", "rating"], ascending=[False, False], na_position="last")
print(top["restaurant_name"].iloc[0])
print(int(top["votes"].iloc[0]))
```

**Output**

```
Mess Point 49
872
```

> <font color='green'>**Result**</font> Mess Point 49 leads with 872 votes.

<p align="center"><img src="images/02_top_votes_bar.png" alt="Top 10 restaurants by votes after sort" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** What does `ascending=[False, False]` do?

**Options:**
- A) Sort both columns descending
- B) Sort both ascending
- C) Delete duplicate rows
- D) Parse dates

**Correct Answer:** A

**Explanation:**
- **A)** False means largest first for each key.
- **B)** True would flip order.
- **C)** drop_duplicates is separate.
- **D)** Dates use to_datetime.

## <font color='blue'>Topic 3: New Columns</font> `25 min`

> <font color='purple'>**How costly is each vote in rupees?**</font>

### <font color='green'>Example: cost per vote</font>

```python
cost = pd.to_numeric(df["cost_for_two"], errors="coerce")
df = df.copy()
df["cost_per_vote"] = cost / df["votes"]
print(round(float(df["cost_per_vote"].median()), 2))
```

**Output**

```
1.36
```

> <font color='green'>**Result**</font> Median cost per vote is 1.36 rupees.

<p align="center"><img src="images/03_cost_per_vote_hist.png" alt="Derived cost per vote column" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Why use `df.copy()` before new columns?

**Options:**
- A) Avoid SettingWithCopy warnings on chained slices
- B) Delete the CSV file
- C) Force iloc only
- D) Hide dtypes

**Correct Answer:** A

**Explanation:**
- **A)** copy makes assignment safe.
- **B)** Disk file is unchanged.
- **C)** iloc is unrelated.
- **D)** dtypes still show.

## <font color='blue'>Topic 4: Dates and Answer</font> `35 min`

> <font color='purple'>**Who tops votes among March-onward reviews, and which month appears most?**</font>

### <font color='green'>Example: spring window and leader</font>

```python
dates = pd.to_datetime(df["last_review_date"])
spring = df.loc[dates >= "2025-03-01"]
print(spring.shape[0])
print(spring.sort_values("votes", ascending=False)["restaurant_name"].iloc[0])
```

**Output**

```
53
Canteen C
```

### <font color='green'>Extending it: review month column</font>

```python
df["review_month"] = dates.dt.month
print(int(df["review_month"].mode().iloc[0]))
```

**Output**

```
3
```

> <font color='green'>**Result**</font> Fifty-three spring rows; March is the most common review month.

<p align="center"><img src="images/04_reviews_by_month.png" alt="Review month counts from parsed dates" width="900"></p>
<p align="center"><img src="images/05_spring_window_bar.png" alt="Spring review window business slice" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Which call turns text dates into real datetime values?

**Options:**
- A) pd.to_datetime
- B) df.sort_index only
- C) df.head
- D) print(df)

**Correct Answer:** A

**Explanation:**
- **A)** to_datetime parses strings.
- **B)** sort_index reorders rows.
- **C)** head previews rows.
- **D)** print shows text.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Arjun filters first, sorts for the partner view, derives cost per vote, and parses dates before counting March rows.

> <font color="red">**🎯 Instructor Note**</font> Poll: filter first, then parse dates, then sort for presentation.

```python
hostel = df.loc[df["area"] == "Hostel Lane"]
print(int(hostel.shape[0]))
print(round(float(pd.to_numeric(hostel["rating"], errors="coerce").mean()), 2))
```

**Output**

```
25
3.54
```

### <font color='green'>Outcome</font>

| | Full dump | Filter sort derive |
|:--|:-:|:-:|
| Partner-ready | No | Yes |

> <font color='green'>**Therefore,**</font> Chain masks, sort_values, new columns, and to_datetime before exporting a short list.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Filter rows with one or more conditions | Thirty-one rows pass rating and vote rules. |
| Sort a DataFrame by one or more columns | Mess Point 49 leads by votes. |
| Create derived columns from existing ones | Median cost per vote is 1.36. |
| Answer a business question by combining these operations | Canteen C leads spring reviews by votes. |
| Parse dates and times and derive date-based columns for time-aware analysis | March is month 3 in review_month. |
| **Practical value** | Quick-report desks ship focused tables like a Zomato-style shortlist. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.