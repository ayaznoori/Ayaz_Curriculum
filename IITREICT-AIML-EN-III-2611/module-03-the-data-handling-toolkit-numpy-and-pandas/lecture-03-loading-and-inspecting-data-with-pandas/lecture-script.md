# <font color='#1d4ed8'>Lecture Script: Loading and Inspecting Data with Pandas</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Load the hostel CSV | Load tabular data from a CSV into a DataFrame | 28 |
| 2 | head, info, shape, describe | Inspect data with head, info, shape, and describe | 32 |
| 3 | dtypes and red flags | Read column types and spot obvious issues | 28 |
| 4 | Campus eats export | Take a first look at a real dataset such as Zomato restaurant data | 22 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on **info** and **describe**; Topic 4 reuses the same inspect moves on **campus_eats_listings.csv**.

---
## <font color='blue'>Scenario</font>

| Desk habit before export | Desk habit after **read_csv** |
|:--|:--|
| Priya retypes **120** hostel rows from a phone photo | She uploads **`data/hostel_room_scores.csv`** into **Google Colab** |
| A **Zomato-style** campus eats review desk guesses votes from memory | She opens **`data/campus_eats_listings.csv`** with the same inspect calls |

Both tables are invented for teaching; the company names are only familiar settings.

> <font color="red">**🎯 Instructor Note**</font> Zomato is only the setting. Upload both CSV files from **`data/`** beside the notebook. Fixed run date **4 December 2026**.

---
## <font color='blue'>Problem Statement</font>

Priya rebuilt last week’s room sheet from parallel lists and mis-paired block **South** with room **H204**. The warden almost scheduled a re-clean on the wrong corridor because she never opened the saved export.

> <font color='purple'>**How do we load the full hostel CSV and inspect it before trusting any averages?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which call shows column types the fastest? **head**, **info**, **shape**, **describe**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---
## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **`data/hostel_room_scores.csv`**, and **`data/campus_eats_listings.csv`** for a Zomato-style listing shape.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `read_csv` | Pull rows from a comma-separated file into a DataFrame |
| 2 | `head`, `shape`, `info`, `describe` | Row preview, size, types, and numeric summary |
| 3 | `dtypes`, `nunique`, filters | Read types and spot odd counts or ranges |
| 4 | second `read_csv` | Same inspect habit on an outlet listing table |

---
## <font color='blue'>How: Walking Through the Hostel and Campus Eats Exports</font>

```mermaid
flowchart LR
    A["Topic 1<br>Load CSV"] --> B["Topic 2<br>head info shape describe"]
    B --> C["Topic 3<br>Types and issues"]
    C --> D["Topic 4<br>Zomato-style listings"]
    D --> E["Closing<br>Safe first look"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---
## <font color='blue'>Topic 1: Load the Hostel CSV</font> `28 min`

> <font color='purple'>**Last session you built tiny tables from dicts—why load from a saved file instead?**</font>

### <font color='green'>Example: read_csv on the warden export</font>

> <font color='purple'>**How many rows and columns arrive from disk?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows, **4** columns; first column name **room**.

```python
import pandas as pd
rooms = pd.read_csv("data/hostel_room_scores.csv")
print(rooms.shape[0], rooms.shape[1], rooms.columns[0])
```

**Output**

```
120 4 room
```

#### <font color='#c2410c'>Code Explanation</font>

- **read_csv** reads the comma-separated hostel file.
- **shape[0]** is row count; **shape[1]** is column count.
- **columns[0]** prints the first column label.

> <font color='green'>**Result**</font> The full **120**-row sheet is in memory as **rooms**.

<p align="center"><img src="images/01_block_mean_clean_score.png" alt="Mean clean score by hostel block from 120 loaded rows" width="900"></p>

### <font color='green'>Extending it: first row values</font>

```python
print(rooms.iloc[0]["room"], int(rooms.iloc[0]["clean_score"]))
```

**Output**

```
H003 84
```

#### <font color='#c2410c'>Code Explanation</font>

- **iloc[0]** picks the first data row by position.
- **clean_score** is already numeric after load.

> <font color='green'>**Result**</font> File order starts with room **H003** at score **84**.

### <font color='purple'>Quiz 1</font>

**Question:** What does `pd.read_csv("data/hostel_room_scores.csv")` return?

**Options:**
- A) A plain Python list of strings
- B) A NumPy matrix only
- C) A SQL connection
- D) A pandas DataFrame

**Correct Answer:** D

**Explanation:**
- **A)** Lists do not keep column names.
- **B)** A matrix alone lacks labelled columns.
- **C)** SQL tools are separate from this call.
- **D)** **read_csv** builds a DataFrame from the file.

---
## <font color='blue'>Topic 2: head, info, shape, describe</font> `32 min`

> <font color='purple'>**After load, which four calls give a fast health check?**</font>

### <font color='green'>Example: head and shape</font>

> <font color='purple'>**Do the first three room labels match what you expect from the export?**</font>

```python
print(rooms.head(3)["room"].tolist())
print(rooms.shape)
```

**Output**

```
['H003', 'H003', 'H003']
(120, 4)
```

#### <font color='#c2410c'>Code Explanation</font>

- **head(3)** previews the first three rows.
- **shape** returns `(rows, columns)` as a tuple.

> <font color='green'>**Result**</font> The file keeps **120** rows; the preview shows repeated **H003** labels in sort order.

<p align="center"><img src="images/03_head_eight_scores.png" alt="Bar chart of clean_score for first eight rows in file order" width="900"></p>

### <font color='green'>Extending it: info lines</font>

```python
import io
buf = io.StringIO()
rooms.info(buf=buf)
for line in buf.getvalue().splitlines():
    if "entries" in line or "clean_score" in line:
        print(line.strip())
```

**Output**

```
RangeIndex: 120 entries, 0 to 119
2   clean_score  120 non-null    int64
```

#### <font color='#c2410c'>Code Explanation</font>

- **info** lists each column with non-null counts and dtypes.
- Capturing to **StringIO** lets you print only the lines you need in Colab.

> <font color='green'>**Result**</font> Every row has a **clean_score**; the column is **int64**.

### <font color='green'>Extending it: describe on scores</font>

```python
d = rooms.describe()
print(int(d.loc["count", "clean_score"]), round(d.loc["mean", "clean_score"], 1))
```

**Output**

```
120 79.1
```

#### <font color='#c2410c'>Code Explanation</font>

- **describe** summarises numeric columns.
- **count** confirms no missing scores; **mean** is the corridor average.

> <font color='green'>**Result**</font> Mean clean score across all loaded rows is **79.1**.

<p align="center"><img src="images/02_clean_score_hist.png" alt="Histogram of clean_score values across 120 hostel rows" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Which call best shows each column’s dtype and non-null count?

**Options:**
- A) head only
- B) len(rooms)
- C) info
- D) A pie chart title

**Correct Answer:** C

**Explanation:**
- **A)** head shows values, not full dtype table.
- **B)** len gives row count only.
- **C)** info lists dtypes and non-null counts.
- **D)** Chart titles are unrelated.

---
## <font color='blue'>Topic 3: dtypes and red flags</font> `28 min`

> <font color='purple'>**Which type or count would warn you before grouping by block?**</font>

### <font color='green'>Example: dtypes and blocks</font>

> <font color='purple'>**Is inspected stored as text or a true/false flag?**</font>

```python
print(str(rooms.dtypes["inspected"]), rooms["block"].nunique())
multi = rooms.groupby("room")["block"].nunique().max()
print(int(multi), int(rooms["clean_score"].min()))
```

**Output**

```
bool 3
3 55
```

#### <font color='#c2410c'>Code Explanation</font>

- **dtypes** reports **inspected** as **bool**, not free text.
- **nunique** counts distinct blocks; **groupby** finds rooms listed under multiple blocks.

> <font color='green'>**Result**</font> Three blocks appear; some room codes show up in up to **three** blocks—worth a warden check.

<p align="center"><img src="images/04_inspected_counts.png" alt="Bar chart of inspected True vs False row counts" width="900"></p>

### <font color='green'>Extending it: low scores</font>

```python
low = rooms.loc[rooms["clean_score"] < 60, "inspected"].sum()
print(int(low))
```

**Output**

```
5
```

#### <font color='#c2410c'>Code Explanation</font>

- A boolean filter keeps scores below **60**.
- **sum** on True values counts flagged rows.

> <font color='green'>**Result**</font> Five sub-sixty rows still carry an **inspected** flag—follow up before publishing.

### <font color='purple'>Quiz 3</font>

**Question:** `rooms.groupby("room")["block"].nunique().max()` returning **3** suggests what?

**Options:**
- A) Every room has exactly three beds
- B) At least one room code appears in three blocks
- C) The CSV has only three rows
- D) clean_score max is three

**Correct Answer:** B

**Explanation:**
- **A)** Bed count is not measured here.
- **B)** The max of per-room block counts hits three.
- **C)** Row count is **120**, not three.
- **D)** Scores are on a 55–100 scale.

---
## <font color='blue'>Topic 4: Campus eats export</font> `22 min`

> <font color='purple'>**Would the same inspect steps work on a Zomato-style outlet listing file?**</font>

### <font color='green'>Example: load campus_eats_listings.csv</font>

> <font color='purple'>**How many outlets load, and what is the mean rating?**</font>

```python
eats = pd.read_csv("data/campus_eats_listings.csv")
print(eats.shape[0], eats.columns[2], round(eats["rating"].mean(), 2))
```

**Output**

```
120 rating 3.8
```

#### <font color='#c2410c'>Code Explanation</font>

- Second **read_csv** loads the listing table.
- Column index **2** is **rating**; mean summarises outlet scores.

> <font color='green'>**Result**</font> **120** invented outlets average **3.8** stars—same inspect habit as the hostel sheet.

<p align="center"><img src="images/05_eats_rating_by_area.png" alt="Mean rating by area_block on campus eats listings" width="900"></p>

### <font color='green'>Extending it: head on names and ratings</font>

```python
print(eats.head(2)[["outlet_name", "rating"]].to_string(index=False))
```

**Output**

```
 outlet_name  rating
Mini Thali 1     2.1
Mess Plate 2     2.2
```

#### <font color='#c2410c'>Code Explanation</font>

- **head(2)** shows the first outlets in file order.
- Low ratings near **2.1** stand out before any chart.

> <font color='green'>**Result**</font> A first look spots weak outlets without opening a spreadsheet.

<p align="center"><img src="images/06_votes_vs_rating.png" alt="Scatter of votes versus rating on campus eats listings" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** On a new listing CSV, which pair of calls mirrors this lecture’s first pass?

**Options:**
- A) read_csv then head
- B) DELETE then JOIN
- C) input() then sleep
- D) plot only with no load

**Correct Answer:** A

**Explanation:**
- **A)** Load, then preview rows—same pattern as Topics 1–2.
- **B)** SQL verbs are out of scope here.
- **C)** input/sleep do not inspect tables.
- **D)** Plots come after you load and understand columns.

---
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Priya need read_csv plus inspect calls before trusting the warden average?**</font>

Yes. She loaded **120** rows, checked **shape**, **info**, and **describe**, read **dtypes**, caught multi-block room codes, then repeated the habit on the campus eats listing file.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **info** shows dtypes fastest.

```python
print(rooms.shape, round(rooms["clean_score"].mean(), 1))
```

**Output**

```
(120, 4) 79.1
```

#### <font color='#c2410c'>Code Explanation</font>

- **shape** confirms full export size.
- Mean matches the **describe** result from Topic 2.

### <font color='green'>Outcome</font>

| | Retyped lists | Loaded DataFrame |
|:--|:-:|:-:|
| Full **120** rows aligned | Risky | Yes |
| dtypes visible | No | Yes via **info** |

> <font color='green'>**Therefore,**</font> Priya should load **`hostel_room_scores.csv`**, inspect with **head**, **info**, **shape**, and **describe**, then apply the same first look to listing-shaped data.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Load tabular data from a CSV into a DataFrame | **read_csv** brings the warden export into **rooms**. |
| Inspect data with head, info, shape, and describe | Preview rows, confirm size, read dtypes, summarise scores. |
| Read column types and spot obvious issues | **bool** inspected flags and multi-block room codes need a human check. |
| Take a first look at a real dataset such as Zomato restaurant data | **campus_eats_listings.csv** uses the same load-and-inspect steps. |
| **Practical value** | Open a saved sheet once, inspect before averages reach a mentor chat. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.