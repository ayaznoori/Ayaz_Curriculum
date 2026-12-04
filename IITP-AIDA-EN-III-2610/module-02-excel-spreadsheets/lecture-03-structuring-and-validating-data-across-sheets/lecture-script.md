# <font color='#1d4ed8'>Lecture Script: Structuring and Validating Data Across Sheets</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Split combined codes | Extract parts of a combined column into separate columns<br>Configure a data-validation dropdown that constrains what can be entered in a column | 32 |
| 2 | Filter and sort safely | Filter and sort a table on multiple criteria without breaking row alignment | 28 |
| 3 | Pull and stack sheets | Retrieve data from another sheet or workbook into the working sheet<br>Construct one table by stacking rows from several sheets that share the same columns | 30 |
| 4 | Read nested formulas | Interpret an unfamiliar nested formula, naming what it returns | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on IMPORTRANGE-style pulls; Topic 4 decode unfamiliar nesting aloud.

---
## <font color='blue'>Scenario</font>

Before / after one **Snapdeal-style** reseller desk for Seller A **SHOP-A**:

| Before | After |
|:--|:--|
| One `product_code_full` column `KRT-0412-RD/M` | Separate code and size columns with dropdown sizes |
| Scrolling 120 mixed shop rows | Filter SHOP-A, sort by date, rows stay aligned |

> <font color="red">**🎯 Instructor Note**</font> Snapdeal is only the setting. Work in **Google Sheets** with `data/shop_a_sheet_orders.csv` plus a `Sizes` tab for validation lists.

---

## <font color='blue'>Problem Statement</font>

Seller A pasted supplier codes into one column, so size filters broke. A volunteer sorted only the price column and misaligned titles from quantities. A formula from another tab pulled the wrong column because the range shifted.

> <font color='purple'>**How do you split fields, validate entries, filter and sort without breaking rows, pull from other sheets, stack tables, and read a nested formula?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "When sorting a table, must every column in the row move together? Options: **yes**, **no**, **only dates**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Spreadsheet Formulas and Data Cleaning left you with clean titles and numeric prices. Today you shape how columns sit across tabs in **Google Sheets**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | TEXTSPLIT, Data validation | Split combined text; constrain size entries |
| 2 | Filter views, Sort range | Hide rows by rule; sort whole table |
| 3 | IMPORTRANGE, QUERY stack | Pull remote columns; append sheets |
| 4 | Formula reading | Name each inner function's result |

---
## <font color='blue'>How: Walking Through the Snapdeal-Style Tabs</font>

```mermaid
flowchart LR
    A["Topic 1<br>Split columns"] --> B["Topic 2<br>Filter sort"]
    B --> C["Topic 3<br>Pull stack"]
    C --> D["Topic 4<br>Read formulas"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Split and Validate</font> `32 min`

> <font color='purple'>**The upload shows `KRT-0412-RD/M` in one cell. How do you separate code and size for dropdown validation?**</font>

### <font color='green'>Example: split on slash</font>

> <font color='purple'>**What are the two parts of a combined code string?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect KRT-0412-RD M.

```python
full = 'KRT-0412-RD/M'
parts = full.split('/')
print(parts[0], parts[1])
```

**Output**

```
KRT-0412-RD M
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** `=INDEX(TEXTSPLIT(A2,"/"),1)` and column 2 for size.
- **Line 2** splits on `/` like TEXTSPLIT.

> <font color='green'>**Result**</font> Code and size become KRT-0412-RD and M.

<p align="center"><img src="images/01_split_bar.png" alt="01 split bar.png" width="900"></p>

### <font color='green'>Extending it: dropdown membership check</font>

> <font color='purple'>**Is size M in the allowed list?**</font>

```python
allowed = ['S', 'M', 'L']
print('M' in allowed)
```

**Output**

```
True
```

> <font color='green'>**Result**</font> Data validation list on the size column mirrors this membership test.

### <font color='purple'>Quiz 1</font>

**Question:** A dropdown validation list belongs on which column?

**Options:**
- A) The column you want to constrain
- B) Only notes
- C) A chart title
- D) The undo stack

**Correct Answer:** A

**Explanation:**
- **A)** Validation attaches to entry cells, such as size.
- **B)** Notes do not block typing.
- **C)** Charts do not validate input.
- **D)** Undo is unrelated.
## <font color='blue'>Topic 2: Filter and Sort</font> `28 min`

> <font color='purple'>**How do you show only SHOP-A March rows without scrambling title and quantity?**</font>

### <font color='green'>Example: filter shop rows</font>

> <font color='purple'>**How many sample rows are SHOP-A?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 3.

```python
shops = ['SHOP-A', 'SHOP-B', 'SHOP-A', 'SHOP-A']
print(sum(1 for s in shops if s == 'SHOP-A'))
```

**Output**

```
3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** Filter `shop_code` column equals SHOP-A on the full table.
- **Line 2** counts matches in a tiny stand-in list.

> <font color='green'>**Result**</font> Three of four sample rows are SHOP-A.

<p align="center"><img src="images/02_filter_bar.png" alt="02 filter bar.png" width="900"></p>

### <font color='green'>Extending it: sort pairs stay aligned</font>

> <font color='purple'>**After sorting by date, do titles still match qty?**</font>

```python
rows = [('2026-03-02', 'Kurta', 2), ('2026-03-01', 'Tee', 1)]
rows.sort(key=lambda r: r[0])
print(rows[0][1], rows[0][2])
```

**Output**

```
Tee 1
```

> <font color='green'>**Result**</font> Sort the whole row range in Sheets so title and qty move together.

### <font color='purple'>Quiz 2</font>

**Question:** Sorting only column E without selecting the table risks:

**Options:**
- A) Losing row alignment
- B) Faster wifi
- C) Auto pivot
- D) Extra tabs

**Correct Answer:** A

**Explanation:**
- **A)** Misaligned rows are the classic sheet mistake.
- **B)** Wifi is unrelated.
- **C)** Pivots are separate.
- **D)** Tabs do not fix sort range.
## <font color='blue'>Topic 3: Pull and Stack</font> `30 min`

> <font color='purple'>**Two tabs hold March and April orders. How do you build one stacked table?**</font>

### <font color='green'>Example: stack two mini tables</font>

> <font color='purple'>**How many rows after stacking March and April samples?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 3.

```python
march = [1, 2]
april = [3]
stacked = march + april
print(len(stacked))
```

**Output**

```
3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** `{March!A2:D50;April!A2:D80}` stacks with same columns.
- **Line 3** concatenates lists like stacked sheets.

> <font color='green'>**Result**</font> Three rows land in one combined table.

<p align="center"><img src="images/03_stack_bar.png" alt="03 stack bar.png" width="900"></p>

### <font color='green'>Extending it: pull price from catalog tab</font>

> <font color='purple'>**What price maps to product_id 3 in a tiny catalog dict?**</font>

```python
catalog = {3: 799, 4: 549}
print(catalog.get(3))
```

**Output**

```
799
```

> <font color='green'>**Result**</font> VLOOKUP or XLOOKUP on the catalog tab mirrors dict lookup.

### <font color='purple'>Quiz 3</font>

**Question:** IMPORTRANGE first needs:

**Options:**
- A) Access permission between sheets
- B) A pivot only
- C) Tableau
- D) Python kernel

**Correct Answer:** A

**Explanation:**
- **A)** Google asks to connect external sheets once.
- **B)** Pivot is optional later.
- **C)** Tableau is another session.
- **D)** Sheets does not need Python.
## <font color='blue'>Topic 4: Read Nested Formulas</font> `20 min`

> <font color='purple'>**A cell shows `=IFERROR(VLOOKUP(...),"missing")`. Where do you start reading?**</font>

### <font color='green'>Example: inside-out value</font>

> <font color='purple'>**What does the inner lookup return before IFERROR?**</font>

```python
inner = 799
out = inner if inner else 'missing'
print(out)
```

**Output**

```
799
```

#### <font color='#c2410c'>Code Explanation</font>

- Read VLOOKUP first, then IFERROR wrapper.
- **Line 2** picks the inner value.

> <font color='green'>**Result**</font> The inner lookup resolves to 799.

### <font color='purple'>Quiz 4</font>

**Question:** In `=IFERROR(XLOOKUP(A2,Cat!A:B,2),"missing")`, the displayed result if no match is:

**Options:**
- A) #N/A
- B) missing
- C) 0
- D) Cat

**Correct Answer:** B

**Explanation:**
- **A)** IFERROR replaces errors with the fallback text.
- **B)** #N/A is hidden by IFERROR.
- **C)** Zero is not the fallback here.
- **D)** Cat is a tab name only.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did split columns, aligned sort, and stacked tabs fix the desk?**</font>

Topics 1–4 split codes, validated sizes, filtered SHOP-A, stacked months, and read nested formulas inside out.

> <font color="red">**🎯 Instructor Note**</font> Poll: yes, move whole rows.

```python
parts = 'KRT-0412-RD/M'.split('/')
print(len(parts), parts[1])
```

**Output**

```
2 M
```

#### <font color='#c2410c'>Code Explanation</font>

- Split proves two fields from one string.

### <font color='green'>Outcome</font>

| | Messy tabs | Structured tabs |
|:--|:-:|:-:|
| Combined code | one column | code + size + validation |
| Sort | misaligned qty | whole row moves |

> <font color='green'>**Therefore,**</font> Split combined fields, validate lists, filter and sort whole tables, pull and stack consistent columns, and read nested formulas from the inside out.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Extract parts of a combined column into separate columns | TEXTSPLIT-style logic separates code and size. |
| Configure a data-validation dropdown that constrains what can be entered in a column | Dropdown validation blocks sizes outside S/M/L. |
| Filter and sort a table on multiple criteria without breaking row alignment | Filter on shop_code; sort whole row ranges. |
| Retrieve data from another sheet or workbook into the working sheet | Pull catalog prices from another tab range. |
| Construct one table by stacking rows from several sheets that share the same columns | Stack March and April rows with matching columns. |
| Interpret an unfamiliar nested formula, naming what it returns | Read IFERROR around XLOOKUP from inside out. |
| **Practical value** | Seller A keeps multi-tab uploads aligned before lookups and pivots. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
