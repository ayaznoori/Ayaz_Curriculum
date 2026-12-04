# <font color='#1d4ed8'>Lecture Script: Cleaning Data II: Type Conversions and Tidying</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Read dtypes | Convert columns to the correct data types | 25 |
| 2 | Parse dates | Convert text dates into real date values | 30 |
| 3 | Clean text fields | Fix inconsistent formatting and text issues | 28 |
| 4 | Tidy workflow | Rename and reorganise columns for clarity<br>Prepare a messy real dataset for analysis | 27 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on `dayfirst` date parsing; Topic 4 chains rename with parsed columns from Topics 2–3.

---
## <font color='blue'>Scenario</font>

| Stage | What the north hostel desk holds |
|:--|:--|
| After **Cleaning Data I** | **120** rows in `hostel_inspection_messy.csv`; blanks and duplicates fixed |
| This session | Same rooms as `hostel_room_scores.csv`, but scores, fees, dates, and block labels still arrive as messy text |
| Framing | An **OYO-style** budget-hostel ops desk checks the sheet before Monday mess billing |

> <font color="red">**🎯 Instructor Note**</font> OYO is only the setting; the export is invented for teaching. Upload `data/hostel_inspection_messy.csv` in Colab.

---

## <font color='blue'>Problem Statement</font>

Meera sorted `InspectDt` as text and listed February rooms before January. She averaged `ScoreTxt` and the notebook treated `88 pts` as words, so the mean line went blank. The upload form rejected headers `RoomCode` and `blk` before any chart ran.

> <font color='purple'>**How do you convert types, parse inspection dates, clean text fields, and rename columns so the hostel table is ready for analysis?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Strip **pts** and currency text **before** or **after** `astype` on the whole column?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **pandas** on uploaded **`data/hostel_inspection_messy.csv`**. You already load CSV files with `read_csv` and spot issues with `info` and `dtypes`.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | dtypes, astype | See which columns are still text |
| 2 | to_datetime, dayfirst | Turn mixed date strings into sortable dates |
| 3 | str accessors, to_numeric, map | Strip symbols and align block spellings |
| 4 | rename, assign columns | Partner-friendly names and one tidy frame |

---
## <font color='blue'>How: Walking Through the Hostel Inspection Export</font>

```mermaid
flowchart LR
    A["Topic 1<br>dtypes"] --> B["Topic 2<br>Dates"]
    B --> C["Topic 3<br>Text"]
    C --> D["Topic 4<br>Rename"]
    D --> E["Closing<br>120 tidy rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Read dtypes</font> `25 min`

> <font color='purple'>**After you dropped missing rows last session, what does `dtypes` still warn you about before any mean or sort?**</font>

### <font color='green'>Example: score and fee columns load as text</font>

> <font color='purple'>**Are ScoreTxt and mess_fee_rupees numeric yet?**</font>

> <font color='purple'>**Predict before running: What will happen?**</font>

```python
import pandas as pd
df = pd.read_csv("data/hostel_inspection_messy.csv")
print(str(df["ScoreTxt"].dtype))
print(str(df["mess_fee_rupees"].dtype))
```

**Output**

```
str
str
```

#### <font color='#c2410c'>Code Explanation</font>

- `read_csv` kept **pts** suffixes and **Rs** symbols inside the cells.
- You must parse before math on scores or fees.

> <font color='green'>**Result**</font> Both columns are still text, not number columns.

### <font color='green'>Extending it: count score cells that still mention pts</font>

```python
pts_rows = df["ScoreTxt"].astype(str).str.contains("pts", case=False, na=False)
print(int(pts_rows.sum()))
```

**Output**

```
107
```

> <font color='green'>**Result**</font> One hundred seven of one hundred twenty rows still carry a **pts** suffix in the raw export.

### <font color='purple'>Quiz 1</font>

**Question:** Which pair shows column storage types after load?

**Options:**
- A) `df.head()` only
- B) `len(df)` only
- C) `df.sort_values("RoomCode")`
- D) `df.dtypes` or `df.info()`

**Correct Answer:** D

**Explanation:**
- **A)** head previews values, not storage types.
- **B)** len counts rows only.
- **C)** sort_values reorders rows.
- **D)** dtypes and info list text versus number columns.

## <font color='blue'>Topic 2: Parse Dates</font> `30 min`

> <font color='purple'>**InspectDt mixes `2025-01-13`, `13/01/2025`, and `13-Jan-2025`. How do you sort by week without string order?**</font>

### <font color='green'>Example: to_datetime with dayfirst</font>

> <font color='purple'>**How many date cells stay blank after parsing, and what is the earliest parsed day?**</font>

> <font color='purple'>**Predict before running: What will happen?**</font>

```python
dates = pd.to_datetime(df["InspectDt"], dayfirst=True, errors="coerce")
print(int(dates.isna().sum()))
print(str(dates.min())[:10])
```

**Output**

```
8
2025-01-02
```

#### <font color='#c2410c'>Code Explanation</font>

- `dayfirst=True` treats `13/01/2025` as 13 January, not month 13.
- `errors="coerce"` turns `TBD` and blanks into missing dates instead of crashing.

> <font color='green'>**Result**</font> Eight rows lack a real inspection date; the earliest parsed stamp is 2025-01-02.

<p align="center"><img src="images/02_date_parse_bar.png" alt="Parsed inspection dates versus bad date text" width="900"></p>

### <font color='green'>Extending it: earliest room after sort by parsed date</font>

```python
ord_df = df.assign(inspected_on=dates).dropna(subset=["inspected_on"])
ord_df = ord_df.sort_values("inspected_on")
print(str(ord_df["inspected_on"].iloc[0])[:10])
```

**Output**

```
2025-01-02
```

> <font color='green'>**Result**</font> Once dates are real values, sort order matches the calendar instead of alphabet.

### <font color='purple'>Quiz 2</font>

**Question:** Why pass `dayfirst=True` for Indian day/month/year text?

**Options:**
- A) Delete duplicate rows
- B) Read `13/01/2025` as 13 January, not month 13
- C) Rename columns automatically
- D) Fill every blank with zero

**Correct Answer:** B

**Explanation:**
- **A)** dedupe is a separate step from parsing.
- **B)** dayfirst matches how wardens write dates on forms.
- **C)** rename uses a column dictionary.
- **D)** coerce leaves bad text as missing, not zero.

## <font color='blue'>Topic 3: Clean Text Fields</font> `28 min`

> <font color='purple'>**How do you turn ` 76 pts ` and `Rs 3,500` into numbers while keeping rows that fail parsing?**</font>

### <font color='green'>Example: strip score text then to_numeric</font>

```python
score_raw = df["ScoreTxt"].astype(str).str.replace("pts", "", regex=False).str.strip()
scores = pd.to_numeric(score_raw, errors="coerce")
print(int(scores.isna().sum()))
print(round(float(scores.median()), 1))
```

**Output**

```
13
76.0
```

#### <font color='#c2410c'>Code Explanation</font>

- `str.replace` removes the **pts** suffix before parsing.
- `errors="coerce"` marks **unknown** and **n/a** as missing scores.

> <font color='green'>**Result**</font> Thirteen rows lack a numeric score; median parsed score is 76.0.

<p align="center"><img src="images/01_score_parse_bar.png" alt="Clean scores after text cleanup and to_numeric" width="900"></p>

### <font color='green'>Extending it: map block spellings to four zones</font>

```python
blk = df["blk"].astype(str).str.strip().str.lower().str.replace(r"\s+", " ", regex=True)
blk_map = {"east block": "East", "north block": "North", "north": "North",
           "south block": "South", "south blk": "South", "west block": "West", "west": "West"}
std_blk = blk.map(blk_map)
print(int(blk.nunique()))
print(int(std_blk.nunique()))
print(std_blk.value_counts().index[0])
```

**Output**

```
7
4
East
```

> <font color='green'>**Result**</font> Seven raw block strings collapse to four standard blocks; East is the largest group.

<p align="center"><img src="images/03_block_raw_counts.png" alt="Block labels before lower and map" width="900"></p>
<p align="center"><img src="images/04_block_std_bar.png" alt="Blocks after standard labels" width="900"></p>

### <font color='green'>Extending it: parse mess fee strings</font>

```python
fee_raw = (df["mess_fee_rupees"].astype(str).str.replace("Rs", "", regex=False)
           .str.replace("INR", "", regex=False).str.replace("/-", "", regex=False)
           .str.replace(",", "", regex=False).str.replace("--", "", regex=False).str.strip())
fees = pd.to_numeric(fee_raw, errors="coerce")
print(int(fees.isna().sum()))
```

**Output**

```
17
```

> <font color='green'>**Result**</font> Seventeen fee cells stay blank after stripping symbols; the rest are monthly rupee amounts.

<p align="center"><img src="images/05_mess_fee_hist_tidy.png" alt="Mess fee rupees ready for mean and compare" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Why strip **Rs** and **pts** before `to_numeric`?

**Options:**
- A) Symbols block parsing; cleanup must happen first
- B) It sorts the column alphabetically
- C) It removes duplicate room codes
- D) It changes the row index

**Correct Answer:** A

**Explanation:**
- **A)** parsing needs plain digits after symbol removal.
- **B)** sorting is a separate step.
- **C)** dedupe uses other methods.
- **D)** index is unchanged by str cleanup.

## <font color='blue'>Topic 4: Tidy Workflow</font> `27 min`

> <font color='purple'>**What column names does the ops upload template expect, and which parsed columns belong in the final frame?**</font>

### <font color='green'>Example: rename headers and attach parsed columns</font>

```python
ren = {"RoomCode": "room_code", "blk": "block", "ScoreTxt": "score_text",
       "InspectDt": "inspect_date_raw", "mess_fee_rupees": "mess_fee_text"}
tidy = df.rename(columns=ren).assign(clean_score=scores, block=std_blk, mess_fee=fees, inspected_on=dates)
yn = tidy["re_inspect_flag"].astype(str).str.strip().str.upper().str.startswith("Y")
tidy["re_inspect_flag"] = yn.map({True: "Yes", False: "No"})
print(tidy.columns[0], tidy.columns[4])
print(int(tidy["clean_score"].notna().sum()), int(tidy["inspected_on"].notna().sum()))
```

**Output**

```
room_code mess_fee_text
107 112
```

#### <font color='#c2410c'>Code Explanation</font>

- `rename` maps partner names while keeping raw text columns for audit.
- Parsed columns `clean_score`, `mess_fee`, and `inspected_on` sit beside the renamed frame.

> <font color='green'>**Result**</font> Headers start with `room_code`; one hundred seven rows have numeric scores and one hundred twelve have parsed dates.

### <font color='purple'>Quiz 4</font>

**Question:** Which method renames multiple columns in one step?

**Options:**
- A) `duplicated()`
- B) `isna().sum()`
- C) `rename` with a dictionary
- D) `head(5)`

**Correct Answer:** C

**Explanation:**
- **A)** duplicated finds repeated rows.
- **B)** isna counts missing cells.
- **C)** rename maps old header names to new ones.
- **D)** head previews rows only.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

Meera parses scores and fees, turns inspection text into dates, maps blocks, renames columns, and standardises re-inspect flags so the ops desk accepts the hostel sheet.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: strip **pts** and currency text **before** `to_numeric`.

```python
print(round(float(tidy["clean_score"].median()), 1), int(tidy.shape[0]))
```

**Output**

```
76.0 120
```

### <font color='green'>Outcome</font>

| | Messy export | Tidy frame |
|:--|:-:|:-:|
| Upload passes | No | Yes |
| Sort by inspection week | No | Yes |

> <font color='green'>**Therefore,**</font> Fix types, dates, and labels in one workflow before group reports on blocks or mess fees.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Convert columns to the correct data types | ScoreTxt and mess_fee_rupees started as str; parsing yields numbers. |
| Convert text dates into real date values | Eight bad date strings become missing; one hundred twelve rows sort by calendar. |
| Fix inconsistent formatting and text issues | Seven block spellings map to four zones; symbols stripped before numeric parse. |
| Rename and reorganise columns for clarity | room_code and score_text replace RoomCode and ScoreTxt. |
| Prepare a messy real dataset for analysis | One hundred twenty rows with one hundred seven numeric scores ready for analysis. |
| **Practical value** | Hostel ops desks reject mixed text types until you tidy them once. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.