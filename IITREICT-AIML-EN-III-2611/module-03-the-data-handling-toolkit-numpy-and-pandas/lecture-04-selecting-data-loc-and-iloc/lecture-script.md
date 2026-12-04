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

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on block and room filters; Topic 4 combines block and inspected for the east slide.

---
## <font color='blue'>Scenario</font>

| | Spreadsheet habit | pandas habit |
|:--|:--|:--|
| **Setting** | Hostel warden desk before parents weekend | Same **120** rows in `data/hostel_room_scores.csv` |
| **Need** | Copy one block to a slide | loc and iloc without duplicating the file |
| **Risk** | Wrong row after sorting | Mixing label and position |

> <font color="red">**🎯 Instructor Note**</font> Scores are invented for teaching. Upload `data/hostel_room_scores.csv` in Colab.

---

## <font color='blue'>Problem Statement</font>

Meera exported the hostel score table and emailed rows **5** to **20** by position. After the sheet was sorted by block, those positions pointed at different rooms. An East block slide showed South corridor data.

> <font color='purple'>**How do you pick rows by label with loc, by number with iloc, and filter with a boolean mask—without breaking when the sheet is sorted?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which selector still finds North block rows after you sort by block? Options: **iloc by row number**, **loc with block name filter**, **head only**, **shape**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas** **loc**, **iloc**, boolean masks; file **`data/hostel_room_scores.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | list slices, default index | Names versus positions |
| 2 | loc | Pick by row and column labels |
| 3 | iloc | Pick by integer position |
| 4 | boolean &, loc | Keep rows that match rules |

---
## <font color='blue'>How: Walking Through the Hostel Inspection Slice</font>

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

> <font color='purple'>**Last session you loaded 120 rows with read_csv. How is a DataFrame index like a Python list index?**</font>

### <font color='green'>Example: list slice then table labels</font>

> <font color='purple'>**What do list slices and the first block values share?**</font>

```python
import pandas as pd
df = pd.read_csv("data/hostel_room_scores.csv")
blocks = df["block"].tolist()
print(blocks[0], blocks[2])
print(blocks[1:3])
```

**Output**

```
East North
['East', 'North']
```

#### <font color='#c2410c'>Code Explanation</font>

- tolist reuses list indexing from module 1.
- Position 0 is the first block name.
- Slice 1:3 takes two middle blocks.

> <font color='green'>**Result**</font> List skills transfer before loc and iloc.

<p align="center"><img src="images/05_first_ten_scores_line.png" alt="First ten rows by position clean score column iloc" width="900"></p>

### <font color='green'>Extending it: same cell, label versus position</font>

> <font color='purple'>**Does loc at label 0 match iloc at position 0 before you resort?**</font>

```python
print(df.loc[0, "room"])
print(df.iloc[0, 0])
```

**Output**

```
H003
H003
```

> <font color='green'>**Result**</font> Default index labels are 0..119, so label 0 equals position 0 until you sort or reset the index.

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

> <font color='purple'>**How do you read one block when you know the row label?**</font>

### <font color='green'>Example: read one labeled cell</font>

> <font color='purple'>**Which block sits on row label 5?**</font>

```python
print(df.loc[5, "block"])
```

**Output**

```
North
```

#### <font color='#c2410c'>Code Explanation</font>

- loc[5, "block"] uses the default row label 5.
- Column name picks one field, not the whole row.

> <font color='green'>**Result**</font> Row labels can point to a stable row until order changes.

### <font color='green'>Extending it: room filter and North block table</font>

> <font color='purple'>**What block and score does room H005 show first, and how many North rows exist?**</font>

```python
row = df.loc[df["room"] == "H005"].iloc[0]
print(row["block"], int(row["clean_score"]))
north = df.loc[df["block"] == "North", ["block", "clean_score"]]
print(north.shape[0])
```

**Output**

```
South 93
46
```

> <font color='green'>**Result**</font> loc filters by column values and returns labeled slices.

<p align="center"><img src="images/03_north_score_hist.png" alt="North block clean scores after loc slice 46 rows" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** What does `df.loc[df["block"] == "North"]` return?

**Options:**
- A) A single integer count only
- B) A sub-table of every North block row
- C) The CSV file path
- D) A chart image file

**Correct Answer:** B

**Explanation:**
- **B)** loc with a boolean row mask keeps all matching rows.
- **A)** count needs `.shape[0]` or `.sum()` on a mask.
- **C)** loc never returns a path.
- **D)** Plots are separate from loc.

## <font color='blue'>Topic 3: iloc by Number</font> `30 min`

> <font color='purple'>**When only the row number is trusted, how do you read a cell block?**</font>

### <font color='green'>Example: cell and sub-table by position</font>

> <font color='purple'>**What clean score sits at row 2, column 2, and what shape is the top-left block?**</font>

```python
print(df.iloc[2, 2])
print(df.iloc[0:2, 0:3].shape)
```

**Output**

```
68
(2, 3)
```

#### <font color='#c2410c'>Code Explanation</font>

- iloc[2, 2] is third row, third column (zero-based).
- iloc[0:2, 0:3] is two rows by three columns.

> <font color='green'>**Result**</font> iloc ignores column names and uses positions only.

### <font color='green'>Extending it: last row room code</font>

> <font color='purple'>**Which room code is on the last row?**</font>

```python
print(df.iloc[-1, 0])
```

**Output**

```
H005
```

> <font color='green'>**Result**</font> Negative iloc counts from the bottom.

<p align="center"><img src="images/01_count_by_block_bar.png" alt="Inspection row count by block label 120 rows" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Why can iloc give wrong rooms after you sort by block?

**Options:**
- A) iloc always uses room names
- B) CSV files delete columns on sort
- C) Positions move when row order changes
- D) Colab blocks iloc after read_csv

**Correct Answer:** C

**Explanation:**
- **C)** Position 5 may point to a new room after sorting.
- **A)** iloc never uses names.
- **B)** Files do not lose columns from sorting.
- **D)** Colab does not block iloc.

## <font color='blue'>Topic 4: Boolean Slice</font> `25 min`

> <font color='purple'>**How do you list high-score rooms and inspected East rows for the slide?**</font>

### <font color='green'>Example: score filter</font>

> <font color='purple'>**How many rows have clean score at least 90, and what is the first room code?**</font>

```python
hi = df.loc[df["clean_score"] >= 90, "room"]
print(hi.shape[0])
print(hi.iloc[0])
```

**Output**

```
33
H004
```

#### <font color='#c2410c'>Code Explanation</font>

- `df["clean_score"] >= 90` builds a boolean mask.
- loc keeps rows where the mask is True.

> <font color='green'>**Result**</font> Thirty-three high-score room codes without manual scrolling.

<p align="center"><img src="images/02_score_filter_buckets.png" alt="Rows picked by boolean clean score filters" width="900"></p>

### <font color='green'>Extending it: targeted warden slice</font>

> <font color='purple'>**How many East rooms passed inspection, and which room code appears first?**</font>

```python
east_ok = df.loc[
    (df["block"] == "East") & (df["inspected"] == True),
    ["room", "clean_score"],
]
print(east_ok.shape[0], east_ok["room"].iloc[0])
```

**Output**

```
21 H003
```

> <font color='green'>**Result**</font> Twenty-one rows answer the warden question in one step.

<p align="center"><img src="images/04_east_inspected_bar.png" alt="East block inspected flag counts after boolean slice" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Which line correctly combines East block and inspected filters?

**Options:**
- A) `df.loc[df["block"] == "East" and df["inspected"] == True]`
- B) `df.iloc["East"]`
- C) `df.loc[block = East]`
- D) `df.loc[(df["block"] == "East") & (df["inspected"] == True)]`

**Correct Answer:** D

**Explanation:**
- **D)** & joins two boolean Series inside loc.
- **A)** Python `and` does not work element-wise on columns.
- **B)** iloc needs integers.
- **C)** That is not valid pandas syntax.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Meera need labels, positions, and boolean filters?**</font>

Yes. loc with block names survives sorting; iloc serves fixed positions only before reorder; boolean loc built the inspected East table.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **loc with block name filter**.

```python
east = df.loc[df["block"] == "East", "clean_score"]
print(round(float(east.mean()), 2))
```

**Output**

```
81.79
```

#### <font color='#c2410c'>Code Explanation</font>

- loc narrows to East clean scores.
- mean supports the warden summary line.

### <font color='green'>Outcome</font>

| | Sort then email positions | loc + boolean filters |
|:--|:-:|:-:|
| Stable block names | No | Yes with block filter |
| Fast warden slice | Manual copy | One loc call |

> <font color='green'>**Therefore,**</font> Meera should filter by block and room labels, use iloc only when order is fixed, and build masks for score and inspection rules.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Distinguish label-based from position-based selection, building on Python list indexing | List slices mirror iloc; labels stay stable after sort when you filter by block. |
| Select rows and columns by label with loc | `df.loc[5, "block"]` reads North on row label 5. |
| Select rows and columns by position with iloc | `df.iloc[0:2, 0:3]` returns a 2-by-3 block. |
| Filter rows with a boolean condition | `df["clean_score"] >= 90` keeps thirty-three rows. |
| Retrieve a targeted slice from a real dataset | Twenty-one inspected East rows come from one loc call. |
| **Practical value** | Warden desks can ship exact slides without wrong rows after sorting. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.