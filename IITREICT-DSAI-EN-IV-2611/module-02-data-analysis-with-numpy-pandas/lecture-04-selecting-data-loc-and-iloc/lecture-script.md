# <font color='#1d4ed8'>Lecture Script: Selecting Data: loc and iloc</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Labels vs positions | Distinguish label-based from position-based selection, building on Python list indexing | 25 |
| 2 | loc by name | Select rows and columns by label with loc | 30 |
| 3 | iloc by number | Select rows and columns by position with iloc | 30 |
| 4 | Boolean slice | Filter rows with a boolean condition<br>Retrieve a targeted slice from a real dataset | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on setting the index; Topic 4 combines two conditions for Lake View online orders.

---
## <font color='blue'>Scenario</font>

| | Spreadsheet habit | pandas habit |
|:--|:--|:--|
| **Setting** | Swiggy-style campus partner desk | Same **120** rows in `data/campus_restaurants.csv` |
| **Need** | Copy one lane to a slide | loc and iloc without duplicating the file |
| **Risk** | Wrong row after sorting | Mixing label and position |

> <font color="red">**🎯 Instructor Note**</font> Swiggy is only the setting; data is invented for teaching. Upload `data/campus_restaurants.csv` in Colab.

---

## <font color='blue'>Problem Statement</font>

Riya exported the campus restaurant table and emailed rows **5** to **20** by position. After the sheet was sorted by area, those positions pointed at different canteens. A Hostel Lane slide showed Main Gate data.

> <font color='purple'>**How do you pick rows by name with loc, by number with iloc, and filter with a boolean mask—without breaking when the sheet is sorted?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which selector still finds `Canteen A` after you sort by area? Options: **iloc by row number**, **loc by restaurant name**, **head only**, **shape**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas** **loc**, **iloc**, boolean masks; file **`data/campus_restaurants.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | list slices, default index | Names versus positions |
| 2 | loc | Pick by row and column labels |
| 3 | iloc | Pick by integer position |
| 4 | boolean &, loc | Keep rows that match rules |

---
## <font color='blue'>How: Walking Through the Campus Partner Slice</font>

```mermaid
flowchart LR
    A["Topic 1<br>Labels vs positions"] --> B["Topic 2<br>loc by name"]
    B --> C["Topic 3<br>iloc by number"]
    C --> D["Topic 4<br>Boolean slice"]
    D --> E["Closing<br>Right slide"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Labels vs Positions</font> `25 min`

> <font color='purple'>**Last session you loaded 120 rows. How is a DataFrame index like a Python list index?**</font>

### <font color='green'>Example: list slice then table labels</font>

> <font color='purple'>**What do list slices and default row labels share?**</font>

```python
import pandas as pd
df = pd.read_csv("data/campus_restaurants.csv")
names = df["restaurant_name"].tolist()
print(names[0], names[2])
print(names[1:3])
```

**Output**

```
Canteen A Canteen C
['Canteen B', 'Canteen C']
```

#### <font color='#c2410c'>Code Explanation</font>

- tolist reuses list indexing from module 1.
- Position 0 is the first restaurant name.
- Slice 1:3 takes two middle names.

> <font color='green'>**Result**</font> List skills transfer before loc and iloc.

<p align="center"><img src="images/05_first_ten_votes_line.png" alt="First ten rows by position votes column iloc" width="900"></p>

### <font color='green'>Extending it: same cell, label versus position</font>

> <font color='purple'>**Does loc at label 0 match iloc at position 0 before you reindex?**</font>

```python
print(df.loc[0, "restaurant_name"])
print(df.iloc[0, 0])
```

**Output**

```
Canteen A
Canteen A
```

> <font color='green'>**Result**</font> Default index labels are 0..119, so label 0 equals position 0 until you sort or set a new index.

### <font color='purple'>Quiz 1</font>

**Question:** Which habit matches **iloc**?

**Options:**
- A) Pick the song at playlist position 3
- B) Pick the song titled "Rain"
- C) Rename the playlist
- D) Count total songs only

**Correct Answer:** A

**Explanation:**
- **A)** iloc uses integer positions.
- **B)** Titles are labels for loc.
- **C)** Renaming is not selection.
- **D)** Counting is shape, not slicing.

## <font color='blue'>Topic 2: loc by Name</font> `30 min`

> <font color='purple'>**How do you read one area when you know the restaurant name?**</font>

### <font color='green'>Example: set index and read one cell</font>

> <font color='purple'>**What area serves Canteen A?**</font>

```python
df_idx = df.set_index("restaurant_name")
print(df_idx.loc["Canteen A", "area"])
```

**Output**

```
Main Gate
```

#### <font color='#c2410c'>Code Explanation</font>

- set_index moves names to the row labels.
- loc["Canteen A", "area"] picks one labeled cell.

> <font color='green'>**Result**</font> Row labels can be meaningful names instead of numbers.

### <font color='green'>Extending it: row vector and Hostel Lane block</font>

> <font color='purple'>**What cuisine and votes does Canteen C have, and how many Hostel Lane rows exist?**</font>

```python
row = df_idx.loc["Canteen C", ["cuisine", "votes"]]
print(row["cuisine"], int(row["votes"]))
hostel = df_idx.loc[df_idx["area"] == "Hostel Lane", ["area", "rating"]]
print(hostel.shape[0])
```

**Output**

```
Chinese 860
25
```

> <font color='green'>**Result**</font> loc returns labeled columns and can filter by area name.

<p align="center"><img src="images/03_hostel_lane_rating_hist.png" alt="Hostel Lane ratings after loc slice 25 rows" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** After `set_index("restaurant_name")`, which call gets the votes for Canteen C?

**Options:**
- A) `df_idx.loc["Canteen C", "votes"]`
- B) `df_idx.iloc["votes"]`
- C) `df.shape`
- D) `df_idx.head()`

**Correct Answer:** A

**Explanation:**
- **A)** loc uses the name label.
- **B)** iloc needs integers, not a column name alone.
- **C)** shape does not return votes.
- **D)** head is preview, not one cell.

## <font color='blue'>Topic 3: iloc by Number</font> `30 min`

> <font color='purple'>**When only the row number is trusted, how do you read a cell block?**</font>

### <font color='green'>Example: cell and sub-table by position</font>

> <font color='purple'>**What cuisine sits at row 2, column 2, and what shape is the top-left block?**</font>

```python
print(df.iloc[2, 2])
print(df.iloc[0:2, 0:3].shape)
```

**Output**

```
Chinese
(2, 3)
```

#### <font color='#c2410c'>Code Explanation</font>

- iloc[2, 2] is third row, third column (zero-based).
- iloc[0:2, 0:3] is two rows by three columns.

> <font color='green'>**Result**</font> iloc ignores column names and uses positions only.

### <font color='green'>Extending it: last row name</font>

> <font color='purple'>**Which restaurant name is on the last row?**</font>

```python
print(df.iloc[-1, 0])
```

**Output**

```
Mess Point 115
```

> <font color='green'>**Result**</font> Negative iloc counts from the bottom.

<p align="center"><img src="images/01_count_by_area_bar.png" alt="Restaurant count by area label 120 rows" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Why can iloc give wrong names after you sort by area?

**Options:**
- A) Positions move when row order changes
- B) iloc always uses alphabetic names
- C) CSV files delete columns on sort
- D) Colab blocks iloc after read_csv

**Correct Answer:** A

**Explanation:**
- **A)** Position 5 may point to a new restaurant after sorting.
- **B)** iloc never uses names.
- **C)** Files do not lose columns from sorting.
- **D)** Colab does not block iloc.

## <font color='blue'>Topic 4: Boolean Slice</font> `25 min`

> <font color='purple'>**How do you list only high-vote places and Lake View online rows for the slide?**</font>

### <font color='green'>Example: vote filter</font>

> <font color='purple'>**How many restaurants have votes at least 800, and what is the first name?**</font>

```python
votes_hi = df.loc[df["votes"] >= 800, "restaurant_name"]
print(votes_hi.shape[0])
print(votes_hi.iloc[0])
```

**Output**

```
10
Canteen C
```

#### <font color='#c2410c'>Code Explanation</font>

- `df["votes"] >= 800` builds a boolean mask.
- loc keeps rows where the mask is True.

> <font color='green'>**Result**</font> Ten high-vote names without manual scrolling.

<p align="center"><img src="images/02_vote_filter_buckets.png" alt="Rows picked by boolean vote filters" width="900"></p>

### <font color='green'>Extending it: targeted business slice</font>

> <font color='purple'>**How many Lake View restaurants accept online orders, and which name appears first?**</font>

```python
slice_df = df.loc[
    (df["area"] == "Lake View") & (df["online_order"] == "Yes"),
    ["restaurant_name", "cost_for_two"],
]
print(slice_df.shape[0], slice_df["restaurant_name"].iloc[0])
```

**Output**

```
14 Mess Point 2
```

> <font color='green'>**Result**</font> Fourteen rows answer the partner question in one step.

<p align="center"><img src="images/04_lake_view_online_bar.png" alt="Lake View online order counts after boolean slice" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Which line correctly combines area and online order filters?

**Options:**
- A) `df.loc[(df["area"] == "Lake View") & (df["online_order"] == "Yes")]`
- B) `df.loc[df["area"] == "Lake View" and df["online_order"] == "Yes"]`
- C) `df.iloc["Lake View"]`
- D) `df.loc[area = Lake View]`

**Correct Answer:** A

**Explanation:**
- **A)** & joins two boolean Series inside loc.
- **B)** Python `and` does not work element-wise on columns.
- **C)** iloc needs integers.
- **D)** That is not valid pandas syntax.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Riya need labels, positions, and boolean filters?**</font>

Yes. loc by restaurant name survives sorting; iloc serves fixed positions only before reorder; boolean loc built the Lake View online table.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **loc by restaurant name**.

```python
lv = df.loc[df["area"] == "Lake View", "rating"]
rating = pd.to_numeric(lv, errors="coerce")
print(round(float(rating.mean()), 2))
```

**Output**

```
3.43
```

#### <font color='#c2410c'>Code Explanation</font>

- loc narrows to Lake View ratings.
- coerce handles the blank rating row.
- mean supports the partner summary line.

### <font color='green'>Outcome</font>

| | Sort then email positions | loc + boolean filters |
|:--|:-:|:-:|
| Stable names | No | Yes with name index |
| Fast partner slice | Manual copy | One loc call |

> <font color='green'>**Therefore,**</font> Riya should set meaningful row labels, use iloc only when order is fixed, and build masks for area and vote rules.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Distinguish label-based from position-based selection, building on Python list indexing | List slices mirror iloc; labels stay stable after sort when you set them. |
| Select rows and columns by label with loc | `df_idx.loc["Canteen A", "area"]` reads Main Gate. |
| Select rows and columns by position with iloc | `df.iloc[0:2, 0:3]` returns a 2-by-3 block. |
| Filter rows with a boolean condition | `df["votes"] >= 800` keeps ten restaurants. |
| Retrieve a targeted slice from a real dataset | Fourteen Lake View online rows come from one loc call. |
| **Practical value** | Partner desks can ship exact slides without wrong rows after sorting. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.