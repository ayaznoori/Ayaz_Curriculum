# <font color='#1d4ed8'>Lecture Script: From NumPy to Pandas: Series and DataFrames</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Series from arrays | Explain how a Pandas Series and DataFrame build on arrays | 28 |
| 2 | DataFrame from dict | Create a DataFrame and understand rows, columns, and the index | 32 |
| 3 | Lists to columns | Connect Python list and dictionary knowledge to DataFrame structure | 28 |
| 4 | Inspect rows | Inspect a small DataFrame | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on columns and iloc; Topic 4 uses head and mean on four rooms.

---
## <font color='blue'>Scenario</font>

Hostel wardens score **120** rooms in `data/hostel_room_scores.csv` with room code, block, clean score, and inspected flag.

> <font color="red">**🎯 Instructor Note**</font> Room scores are invented. Small dicts and lists in cells mirror the CSV columns.

---

## <font color='blue'>Problem Statement</font>

Ravi pasted parallel lists into Colab but row 4 paired the wrong block with room H204. The chart listed South block for an East corridor room.

> <font color='purple'>**How do Series and DataFrames line up labels and columns so each room stays on one row?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Does a DataFrame column length have to match every other column? Options: **yes**, **no**, **only for numbers**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **NumPy** backing arrays; upload **`data/hostel_room_scores.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | pd.Series | One labelled column of values |
| 2 | pd.DataFrame, columns | Table with named columns |
| 3 | dict of lists | Align equal-length lists into columns |
| 4 | head, mean | Quick inspect on a tiny table |

---
## <font color='blue'>How: Walking Through the Hostel Room Inspection Sheet</font>

```mermaid
flowchart LR
    A["Topic 1<br>Series from arrays"] --> B["Topic 2<br>DataFrame from dict"]
    B --> C["Topic 3<br>Lists to columns"]
    C --> D["Topic 4<br>Inspect rows"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Series From Arrays</font> `28 min`

> <font color='purple'>**Last session you used NumPy arrays. How does a Series add row labels like room codes?**</font>

### <font color='green'>Example: labelled scores</font>

> <font color='purple'>**What label sits at index position 1?**</font>

```python
import pandas as pd
import numpy as np
scores = np.array([88, 92, 76])
ser = pd.Series(scores, index=["H101", "H102", "H103"])
print(ser.dtype, ser.index[1], ser.iloc[0])
```

**Output**

```
int64 H102 88
```

#### <font color='#c2410c'>Code Explanation</font>

- NumPy array becomes Series.
- Custom index holds room codes.
- iloc[0] is first value.

> <font color='green'>**Result**</font> Series keeps array speed with readable labels.

<p align="center"><img src="images/03_series_index.png" alt="03 series index.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** What does `ser.index` store?

**Options:**
- A) File path
- B) Row labels
- C) Chart colour
- D) HTTP status

**Correct Answer:** B

**Explanation:**
- **A)** Index holds labels.
- **B)** Paths are strings elsewhere.
- **C)** Colours belong in plots.
- **D)** HTTP is unrelated.
## <font color='blue'>Topic 2: DataFrame From Dict</font> `32 min`

> <font color='purple'>**How does a dict of equal lists become a table with named columns?**</font>

### <font color='green'>Example: three-room table</font>

> <font color='purple'>**What room code is on row index 1?**</font>

```python
data = {"room": ["H101", "H102", "H103"], "block": ["North", "North", "South"], "clean_score": [88, 92, 76]}
mini = pd.DataFrame(data)
print(mini.shape)
print(mini.iloc[1, 0], mini.iloc[2, 2])
```

**Output**

```
(3, 3)
H102 76
```

#### <font color='#c2410c'>Code Explanation</font>

- Dict keys become columns.
- shape is (rows, cols).
- iloc picks by position.

> <font color='green'>**Result**</font> Three aligned lists became a 3-by-3 table.

<p align="center"><img src="images/04_df_shape.png" alt="04 df shape.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** How many columns does `mini` have?

**Options:**
- A) 1
- B) 2
- C) 3
- D) 120

**Correct Answer:** C

**Explanation:**
- **A)** Three dict keys mean three columns.
- **B)** Not a single column.
- **C)** Two is too few.
- **D)** 120 is full CSV size.
## <font color='blue'>Topic 3: Lists To Columns</font> `28 min`

> <font color='purple'>**Can four parallel lists for East corridor rooms build a safe DataFrame?**</font>

### <font color='green'>Example: four aligned lists</font>

> <font color='purple'>**Which blocks appear?**</font>

```python
rooms = ["H201", "H202", "H203", "H204"]
blocks = ["East", "East", "East", "South"]
scores2 = [81, 90, 95, 70]
df2 = pd.DataFrame({"room": rooms, "block": blocks, "clean_score": scores2})
print(len(df2), df2["block"].unique().tolist())
```

**Output**

```
4 ['East', 'South']
```

#### <font color='#c2410c'>Code Explanation</font>

- Four lists of length four.
- DataFrame constructor aligns by column.
- unique lists blocks present.

> <font color='green'>**Result**</font> Ravi can spot the single South row among East rooms.

<p align="center"><img src="images/05_from_dict_columns.png" alt="05 from dict columns.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** What breaks if `scores2` has five items but `rooms` has four?

**Options:**
- A) pandas raises length error
- B) NumPy deletes a row
- C) Index becomes HTTP
- D) Nothing ever fails

**Correct Answer:** A

**Explanation:**
- **A)** Mismatched lengths error.
- **B)** NumPy does not silently fix.
- **C)** HTTP unrelated.
- **D)** Length mismatch fails.
## <font color='blue'>Topic 4: Inspect Rows</font> `22 min`

> <font color='purple'>**What quick prints show shape and average clean score?**</font>

### <font color='green'>Example: head and mean</font>

> <font color='purple'>**What mean score appears for four rooms?**</font>

```python
print(df2.head(2).to_string(index=False))
print("mean_score", round(df2["clean_score"].mean(), 1))
```

**Output**

```
room block  clean_score
H201  East           81
H202  East           90
mean_score 84.0
```

#### <font color='#c2410c'>Code Explanation</font>

- head shows first rows without index.
- mean aggregates clean_score column.

> <font color='green'>**Result**</font> Inspection caught East corridor average 84.0.

<p align="center"><img src="images/06_inspected_mix.png" alt="06 inspected mix.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Which call shows the first two rows without the index column?

**Options:**
- A) head(2)
- B) shape
- C) dtype
- D) len(df2.columns)

**Correct Answer:** A

**Explanation:**
- **A)** head previews rows.
- **B)** shape returns tuple.
- **C)** dtype is per column.
- **D)** len columns is width only.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Ravi need labelled Series and aligned dict columns?**</font>

Yes. Series indexed rooms; DataFrame dict aligned East rows; head and mean finished inspection.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **yes** matching lengths.

```python
print(df2.shape, round(df2['clean_score'].mean(), 1))
```

**Output**

```
(4, 3) 84.0
```

#### <font color='#c2410c'>Code Explanation</font>

- shape confirms four rows three columns.
- mean matches Topic 4 example.

### <font color='green'>Outcome</font>

| | Loose lists | DataFrame |
|:--|:-:|:-:|
| Row stays aligned | No | Yes |
| Named columns | No | Yes |

> <font color='green'>**Therefore,**</font> Ravi should build from dicts of equal lists, then inspect with head and mean.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain how a Pandas Series and DataFrame build on arrays | Series wraps arrays with an index. |
| Create a DataFrame and understand rows, columns, and the index | DataFrame adds multiple named columns and row index. |
| Connect Python list and dictionary knowledge to DataFrame structure | Dict-of-lists matches list/dict skills from module 1. |
| Inspect a small DataFrame | head and mean give a fast quality check. |
| **Practical value** | Hostel inspection sheets become tables without row mix-ups. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
