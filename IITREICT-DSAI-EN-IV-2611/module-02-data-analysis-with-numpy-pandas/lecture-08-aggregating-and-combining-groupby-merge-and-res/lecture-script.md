# <font color='#1d4ed8'>Lecture Script: Aggregating and Combining: groupby, merge, and reshape</font>

---
## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | groupby sum | Group and aggregate data with groupby | 30 |
| 2 | merge notes | Combine DataFrames with merge, a pattern you will meet again as joins in the SQL module ahead | 30 |
| 3 | pivot_table | Reshape data with pivot_table or melt | 25 |
| 4 | melt report | Summarise a dataset by category for reporting | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 stresses on= area as the shared key before SQL joins next module.

---
## <font color='blue'>Scenario</font>

| Report slice | Zepto-style campus insights desk |
|:--|:--|
| Before | **114** clean restaurants only |
| After | Area vote totals, parking notes, cuisine grid for one slide |

> <font color="red">**🎯 Instructor Note**</font> Zepto is only the setting; data continues the campus_restaurants thread after cleaning.

---

## <font color='blue'>Problem Statement</font>

Leadership asked which campus zone drives the most votes and which cuisine rows rate highest there. The restaurant file lacks parking notes. A wide cuisine grid is hard to chart until you reshape it.

> <font color='purple'>**How do you group votes by area, merge area notes, pivot mean ratings, and melt back for a category report?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which key column should match in merge: **area** or **restaurant_name**?" Give learners 30 seconds to respond in chat. Reveal in Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **groupby**, **merge**, **pivot_table**, **melt**, files **`data/campus_restaurants.csv`** and **`data/campus_area_notes.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | groupby().sum() | Total votes per area |
| 2 | merge on area | Attach footfall notes |
| 3 | pivot_table | Area by cuisine mean rating |
| 4 | melt | Long table for charts |

---
## <font color='blue'>How: Walking Through the Campus Report</font>

```mermaid
flowchart LR
    A["Topic 1<br>groupby"] --> B["Topic 2<br>merge"]
    B --> C["Topic 3<br>pivot"]
    C --> D["Topic 4<br>melt"]
    D --> E["Closing<br>Hostel Lane"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: groupby sum</font> `30 min`

> <font color='purple'>**You tidied types last session. How do you roll vote counts up to each campus area?**</font>

### <font color='green'>Example: total votes by area</font>

```python
import pandas as pd
r = pd.read_csv("data/campus_restaurants.csv")
by_area = r.groupby("area")["votes"].sum().sort_values(ascending=False)
print(by_area.index[0])
print(int(by_area.iloc[0]))
```

**Output**

```
Hostel Lane
21908
```

#### <font color='#c2410c'>Code Explanation</font>

- groupby splits rows by area label.
- sum adds votes inside each group.

> <font color='green'>**Result**</font> Hostel Lane leads with twenty-one thousand nine hundred eight total votes.

<p align="center"><img src="images/01_votes_by_area.png" alt="Total votes by campus area after groupby" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** What does groupby("area")["votes"].sum() return?

**Options:**
- A) One number for the whole table
- B) Total votes per area group
- C) Only the first row
- D) A sorted restaurant name list

**Correct Answer:** B

**Explanation:**
- **A)** That would be r["votes"].sum().
- **B)** sum aggregates within each area.
- **C)** groupby keeps all groups.
- **D)** Names are not the metric here.

## <font color='blue'>Topic 2: merge notes</font> `30 min`

> <font color='purple'>**Which table shares the area column so rows line up?**</font>

### <font color='green'>Example: left merge on area</font>

```python
n = pd.read_csv("data/campus_area_notes.csv")
merged = r.merge(n, on="area", how="left")
print(int(merged.shape[0]))
print(merged.loc[merged["area"] == "Hostel Lane", "footfall_note"].iloc[0])
```

**Output**

```
114
High at lunch
```

> <font color='green'>**Result**</font> Every restaurant row keeps its area note; Hostel Lane shows High at lunch.

<p align="center"><img src="images/02_parking_by_area.png" alt="Parking slots per area after merge" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** merge(..., on="area", how="left") keeps which rows?

**Options:**
- A) Only rows from the right table
- B) Rows with no area column
- C) All left rows; match right columns when keys agree
- D) Deletes duplicate areas

**Correct Answer:** C

**Explanation:**
- **A)** left keeps all left rows.
- **B)** on requires area on both sides.
- **C)** left join preserves every restaurant row.
- **D)** merge does not dedupe by default.

## <font color='blue'>Topic 3: pivot_table</font> `25 min`

> <font color='purple'>**How do you put mean rating at each area–cuisine crossing in one grid?**</font>

### <font color='green'>Example: mean rating grid</font>

```python
pivot = pd.pivot_table(r, values="rating", index="area", columns="cuisine", aggfunc="mean")
print(int(pivot.shape[0]))
print(round(float(pivot.loc["Hostel Lane", "Cafe"]), 2))
```

**Output**

```
5
3.56
```

> <font color='green'>**Result**</font> Five area rows; Hostel Lane Cafe mean rating is 3.56.

<p align="center"><img src="images/03_rating_pivot_heat.png" alt="Mean rating pivot area by cuisine" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** pivot_table with index area and columns cuisine produces what shape?

**Options:**
- A) Wide table: one row per area, columns per cuisine
- B) Only one column of ratings
- C) A JSON string
- D) Deletes missing cuisines

**Correct Answer:** A

**Explanation:**
- **A)** index and columns cross to form a grid.
- **B)** Multiple cuisine columns appear.
- **C)** Output stays tabular.
- **D)** NaN may appear; cuisines remain.

## <font color='blue'>Topic 4: melt report</font> `25 min`

> <font color='purple'>**How do you turn the grid into one row per area–cuisine for a chart?**</font>

### <font color='green'>Example: melt the pivot</font>

```python
long = pivot.reset_index().melt(id_vars="area", var_name="cuisine", value_name="mean_rating")
print(int(long.shape[0]))
print(int(long.dropna().shape[0]))
```

**Output**

```
25
24
```

> <font color='green'>**Result**</font> Twenty-five melted rows; twenty-four have a mean rating value.

<p align="center"><img src="images/04_melt_rating_hist.png" alt="Distribution of mean ratings after melt from pivot" width="900"></p>
<p align="center"><img src="images/05_cuisine_counts.png" alt="Venue count by cuisine for campus report" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** melt with id_vars="area" does what?

**Options:**
- A) Drops the area column
- B) Sorts by votes only
- C) Renames restaurant_name
- D) Keeps area fixed while cuisine labels become rows

**Correct Answer:** D

**Explanation:**
- **A)** id_vars keeps area.
- **B)** melt does not sort votes.
- **C)** rename is separate.
- **D)** cuisine columns unpivot into rows.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The desk sends Hostel Lane totals with notes, a pivot for leadership, and a long table for charts—same pattern SQL joins will reuse.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: merge on **area** because both tables list zones.

```python
hostel = r.loc[r["area"] == "Hostel Lane"]
print(round(float(hostel["rating"].mean()), 2))
print(int(hostel["votes"].sum()))
```

**Output**

```
3.51
21908
```

### <font color='green'>Outcome</font>

| | Restaurant file alone | Group, merge, reshape |
|:--|:-:|:-:|
| Slide-ready | No | Yes |

> <font color='green'>**Therefore,**</font> Aggregate with groupby, enrich with merge on a shared key, then pivot or melt for the view your chart needs.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Group and aggregate data with groupby | Hostel Lane vote sum is 21908. |
| Combine DataFrames with merge, a pattern you will meet again as joins in the SQL module ahead | Left merge on area adds footfall notes to 114 rows. |
| Reshape data with pivot_table or melt | Five-by-cuisine pivot; melt yields 25 rows. |
| Summarise a dataset by category for reporting | Hostel Lane mean rating 3.51 backs the zone story. |
| **Practical value** | Insight decks combine rollups, keyed merges, and reshape in one Colab notebook. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.