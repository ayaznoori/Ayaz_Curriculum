# <font color='#1d4ed8'>Lecture Script: Cleaning Data II: Type Conversions and Tidying</font>

---
## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | dtypes | Convert columns to the correct data types | 25 |
| 2 | Strip text | Fix inconsistent formatting and text issues | 30 |
| 3 | Map areas | Standardise inconsistent category labels such as different spellings of the same city | 25 |
| 4 | Tidy frame | Rename and reorganise columns for clarity<br>Prepare a messy real dataset for analysis | 30 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 chains str cleaners before to_numeric.

---
## <font color='blue'>Scenario</font>

Priya inherited `campus_restaurants_messy.csv` after Arjun’s duplicate and missing-value pass. A Magicpin-style listing desk needs costs as numbers, areas spelled one way, and column names partners recognise.

> <font color="red">**🎯 Instructor Note**</font> Magicpin is only the setting; the messy export is invented for teaching.

---

## <font color='blue'>Problem Statement</font>

Costs arrived as text like `Rs 508` and `1,200`. Areas mixed `hostel lane` with `Hostel Lane`. Column titles `Name` and `CostForTwo` did not match the upload template, so the sheet failed validation before any chart.

> <font color='purple'>**How do you convert types, clean text fields, standardise area labels, and rename columns so the campus table is analysis-ready?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Should text cleanup happen **before** or **after** to_numeric?" Give learners 30 seconds to respond in chat. Reveal in Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **astype**, **str** accessors, **to_numeric**, **rename**, file **`data/campus_restaurants_messy.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | dtypes | See which columns are still text |
| 2 | str.strip, replace | Peel symbols off cost strings |
| 3 | str.lower, map | One label per campus area |
| 4 | rename, column assign | Partner-friendly names |

---
## <font color='blue'>How: Walking Through the Messy Export</font>

```mermaid
flowchart LR
    A["Topic 1<br>dtypes"] --> B["Topic 2<br>Text"]
    B --> C["Topic 3<br>Areas"]
    C --> D["Topic 4<br>Rename"]
    D --> E["Closing<br>120 rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: dtypes</font> `25 min`

> <font color='purple'>**You counted missing values last session. What does dtype tell you before you fill or drop?**</font>

### <font color='green'>Example: cost column is text</font>

```python
import pandas as pd
df = pd.read_csv("data/campus_restaurants_messy.csv")
print(str(df["CostForTwo"].dtype))
```

**Output**

```
str
```

#### <font color='#c2410c'>Code Explanation</font>

- read_csv kept currency symbols as strings.
- You must parse before math on cost.

> <font color='green'>**Result**</font> CostForTwo is still text, not a number column.

### <font color='purple'>Quiz 1</font>

**Question:** Which attribute shows column types?

**Options:**
- A) df.shape only
- B) df.sort_index()
- C) len(df)
- D) df.dtypes or df.info()

**Correct Answer:** D

**Explanation:**
- **A)** shape is row and column count.
- **B)** sort_index reorders rows.
- **C)** len counts rows only.
- **D)** dtypes lists storage types.

## <font color='blue'>Topic 2: Strip Text</font> `30 min`

> <font color='purple'>**How do you turn `Rs 1,200` into a float without losing rows?**</font>

### <font color='green'>Example: clean then to_numeric</font>

```python
raw = (
    df["CostForTwo"].astype(str)
    .str.replace("Rs", "", regex=False)
    .str.replace("/-", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)
cost = pd.to_numeric(raw, errors="coerce")
print(int(cost.isna().sum()))
print(round(float(cost.median()), 1))
```

**Output**

```
6
694.0
```

> <font color='green'>**Result**</font> Six costs stay blank after parsing; median parsed cost is 694.0.

<p align="center"><img src="images/01_cost_parse_bar.png" alt="Cost column after text cleanup and to_numeric" width="900"></p>
<p align="center"><img src="images/05_cost_hist_tidy.png" alt="Numeric cost_for_two ready for analysis" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Why use errors='coerce' in to_numeric?

**Options:**
- A) Turn bad text into NaN instead of crashing
- B) Sort the column alphabetically
- C) Delete duplicate rows
- D) Rename columns

**Correct Answer:** A

**Explanation:**
- **A)** coerce marks unparseable text as NaN.
- **B)** Sorting is separate.
- **C)** Deduping is separate.
- **D)** rename changes headers.

## <font color='blue'>Topic 3: Map Areas</font> `25 min`

> <font color='purple'>**How many unique area strings appear when spacing and case differ?**</font>

### <font color='green'>Example: normalise then map</font>

```python
area = df["area"].astype(str).str.strip().str.lower().str.replace(r"\s+", " ", regex=True)
print(int(area.nunique()))
area_map = {"hostel lane": "Hostel Lane", "main gate": "Main Gate", "tech park": "Tech Park", "techpark": "Tech Park", "lake view": "Lake View", "lakeview": "Lake View", "market road": "Market Road"}
std = area.map(area_map)
print(int(std.nunique()))
print(std.value_counts().index[0])
```

**Output**

```
7
5
Lake View
```

> <font color='green'>**Result**</font> Seven raw spellings collapse to five standard campus areas; Lake View is the largest group.

<p align="center"><img src="images/02_area_raw_counts.png" alt="Area labels before standardising spelling" width="900"></p>
<p align="center"><img src="images/03_area_std_bar.png" alt="Areas after standard labels" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Which step reduces `HOSTEL LANE` and `hostel lane` to one key?

**Options:**
- A) df.head()
- B) str.lower before mapping
- C) pivot_table
- D) read_csv with no options

**Correct Answer:** B

**Explanation:**
- **A)** head previews data.
- **B)** lower plus strip makes mapping reliable.
- **C)** pivot_table reshapes aggregates.
- **D)** read_csv alone does not fix case.

## <font color='blue'>Topic 4: Tidy Frame</font> `30 min`

> <font color='purple'>**What column names and yes/no labels does the upload template expect?**</font>

### <font color='green'>Example: rename and standard flags</font>

```python
tidy = df.rename(columns={"Name": "restaurant_name", "CostForTwo": "cost_for_two"})
tidy["cost_for_two"] = cost
tidy["area"] = std
yn = tidy["online_order"].astype(str).str.strip().str.upper().str.startswith("Y")
tidy["online_order"] = yn.map({True: "Yes", False: "No"})
print(tidy.columns[0], tidy.columns[5])
print(int(tidy["cost_for_two"].notna().sum()))
```

**Output**

```
restaurant_name cost_for_two
114
```

> <font color='green'>**Result**</font> Headers match the campus template; one hundred fourteen rows have numeric cost.

<p align="center"><img src="images/04_online_std_bar.png" alt="Online order flags after Y/N cleanup" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Which method renames columns in one step?

**Options:**
- A) sort_values
- B) duplicated
- C) rename with a dictionary
- D) isna

**Correct Answer:** C

**Explanation:**
- **A)** sort_values orders rows.
- **B)** duplicated finds copies.
- **C)** rename maps old to new names.
- **D)** isna finds missing cells.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Priya parses costs, maps areas, renames columns, and normalises yes/no flags so the listing desk can accept the sheet.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: strip currency text **before** to_numeric.

```python
print(round(float(tidy["cost_for_two"].median()), 1), int(tidy.shape[0]))
```

**Output**

```
694.0 120
```

### <font color='green'>Outcome</font>

| | Messy export | Tidy frame |
|:--|:-:|:-:|
| Upload passes | No | Yes |

> <font color='green'>**Therefore,**</font> Fix types and labels first so downstream filters and group reports use one spelling per area.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Convert columns to the correct data types | CostForTwo started as str; parsing yields floats. |
| Fix inconsistent formatting and text issues | Six unparseable cost strings remain NaN. |
| Standardise inconsistent category labels such as different spellings of the same city | Seven raw area strings map to five campus areas. |
| Rename and reorganise columns for clarity | restaurant_name and cost_for_two replace old headers. |
| Prepare a messy real dataset for analysis | One hundred twenty rows with one hundred fourteen numeric costs. |
| **Practical value** | Listing desks reject mixed-case area tags until you tidy them. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.