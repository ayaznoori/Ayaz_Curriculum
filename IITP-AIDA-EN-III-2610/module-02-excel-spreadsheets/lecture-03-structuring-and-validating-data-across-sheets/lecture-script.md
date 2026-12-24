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

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on IMPORTRANGE-style pulls; Topic 4 decode unfamiliar nesting aloud. Give Topic 1 time for dropdown setup on the Sizes tab.
> Let learners paste one combined product code, split it, then attach validation before moving to filters.

---

## <font color='blue'>Scenario</font>

Meera runs a **Snapdeal-style** online reseller desk for **Seller A** with shop code **SHOP-A**. Every week she gets order rows in **Google Sheets**. Suppliers send one long text in a single column instead of separate code and size fields.

Her workbook has mixed shops in one table, March orders on one tab, April orders on another, and a small **Sizes** list tab for allowed entries.

| Piece on the desk | What Meera sees today | Why it hurts |
|:--|:--|:--|
| Combined upload column | Values such as `KRT-0412-RD/M` in one cell | Size filters cannot target **M** alone |
| One big order table | **120** shop rows scrolled together | Hard to review **SHOP-A** without hiding other shops |
| Split month tabs | March and April each hold part of the story | Reports need one stacked table with the same columns |
| Borrowed formulas | Cells like `=IFERROR(VLOOKUP(...),"missing")` | New volunteers cannot say what number will appear |

When columns stay messy, every later step—lookups, totals, and pivots—starts from shaky ground. Today's work is to shape the sheet so each row keeps its meaning.

> <font color="red">**🎯 Instructor Note**</font> Snapdeal is only the setting; do not claim it uses this data. Work in **Google Sheets** with `data/shop_a_sheet_orders.csv` plus a `Sizes` tab for validation lists.

---

## <font color='blue'>Problem Statement</font>

On upload day Meera pasted supplier strings into one column. She tried to filter "size M" and got zero useful rows, because **M** still sat inside the long text. A volunteer sorted only the price column on **120** rows. Titles slid away from quantities, so two cells that used to belong together now looked like a kurta with six units instead of two.

Meera copied a price formula from a partner file. The range shifted by one column, so the sheet pulled list prices instead of sell prices. She could not explain the nested formula to the owner, and the Monday call ended with "we will fix the tabs first."

> <font color='purple'>**How do you split fields, validate entries, filter and sort without breaking rows, pull from other sheets, stack tables, and read a nested formula?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "When sorting a table, must every column in the row move together? Options: **yes**, **no**, **only dates**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

This session stays on Meera's **Google Sheets** workbook: split text, validate dropdowns, filter views, whole-table sorts, pulls from other tabs, stacked ranges, and calm formula reading.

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

**Splitting** means taking one text cell and filling two columns: a **product code** part and a **size** part. **Data validation** means the sheet only allows sizes from a short list, such as **S**, **M**, and **L**, so typos cannot sneak in.

Meera needs both because filters and dropdowns work on whole columns. While `KRT-0412-RD/M` stays in one cell, "size equals M" has nothing clean to click.

| Step | On the sample string `KRT-0412-RD/M` | What Meera gets |
|:--|:--|:--|
| 1 | Split at the slash `/` | Left piece **KRT-0412-RD**, right piece **M** |
| 2 | Put left piece in a code column | Rows can filter by product code |
| 3 | Put right piece in a size column with a dropdown | Only **S**, **M**, or **L** can be typed |

A tiny walk-through with the same characters as the upload: after split, code is **KRT-0412-RD** and size is **M**. Validation then checks whether **M** is in the allowed list before the row is accepted.

### <font color='green'>Example: split on slash</font>

> <font color='purple'>**What are the two parts of a combined code string?**</font>

The next Python cell uses the same slash rule as **TEXTSPLIT** in the sheet. It will print the left part and the right part on one line, separated by a space.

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

- **Sheet:** `=INDEX(TEXTSPLIT(A2,"/"),1)` puts the code in one column, and column 2 from the same split holds size **M**.
- **Line 1** stores the full supplier string exactly as pasted, including the slash.
- **Line 2** splits on `/` the same way **TEXTSPLIT** does in **Google Sheets**.
- **Line 3** prints both pieces so the class can read code and size side by side.

> <font color='green'>**Result**</font> Code and size become **KRT-0412-RD** and **M**. The bar chart compares column counts: **One cell** shows **1.0** on the vertical scale, and **Two cols** shows **2.0**, which matches one combined field becoming two separate columns.

<p align="center"><img src="images/01_split_bar.png" alt="Bar chart comparing one combined column versus two columns after a text split" width="900"></p>

### <font color='green'>Extending it: dropdown membership check</font>

> <font color='purple'>**Is size M in the allowed list?**</font>

After split, Meera attaches a dropdown to the size column. The sheet should block **XL** if only **S**, **M**, and **L** are allowed. The next check prints whether **M** is in that short list—the same yes-or-no idea as validation.

```python
allowed = ['S', 'M', 'L']
print('M' in allowed)
```

**Output**

```
True
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** is the allowed list Meera keeps on the **Sizes** tab for the dropdown source.
- **Line 2** prints **True** when **M** is a member of that list, which is what validation enforces before a row is saved.

> <font color='green'>**Result**</font> Data validation on the size column mirrors this membership test. If the print were **False**, the sheet would reject the entry or show a warning, depending on how Meera set the rule.

### <font color='purple'>Quiz 1</font>

**Question:** A dropdown validation list belongs on which column?

**Options:**
- A) The column you want to constrain
- B) Only notes
- C) A chart title
- D) The undo stack

**Correct Answer:** A

**Explanation:**
- **A)** Validation attaches to the cells where people type, such as the size column after split.
- **B)** Notes are free text; they do not block wrong sizes from being saved.
- **C)** Chart titles decorate a graph; they do not control what goes into data cells.
- **D)** Undo is a history tool; it is not where dropdown rules live.

---

## <font color='blue'>Topic 2: Filter and Sort</font> `28 min`

> <font color='purple'>**How do you show only SHOP-A March rows without scrambling title and quantity?**</font>

**Filtering** hides rows that fail a rule, such as shop code equals **SHOP-A**. **Sorting** reorders whole rows by a chosen column, such as order date. Meera needs both on the full **120**-row table without breaking the link between title and quantity.

The classic failure is sorting one column while leaving others still. Row 5's price might move to row 2 while its quantity stays on row 5. The desk then shows impossible pairs.

| Action | Safe habit | What goes wrong if skipped |
|:--|:--|:--|
| Filter | Turn on a filter view on the full table; pick **SHOP-A** in **shop_code** | Hiding rows by eye misses mixed shops |
| Sort | Select the entire data range (all columns in each row); sort by date | Sorting only price scrambles title and qty |

Walk-through on the tiny shop list **SHOP-A**, **SHOP-B**, **SHOP-A**, **SHOP-A**: three rows match **SHOP-A** and one row is another shop. That is the same **3** versus **1** split the filter should show.

### <font color='green'>Example: filter shop rows</font>

> <font color='purple'>**How many sample rows are SHOP-A?**</font>

The next cell counts how many shop codes equal **SHOP-A** in a stand-in list. It will print a single whole number.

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

- **Sheet:** On the real table, Meera filters the **shop_code** column so it equals **SHOP-A** while every column stays visible for the rows that remain.
- **Line 1** lists four shop codes as a miniature of the mixed upload.
- **Line 2** walks the list and adds **1** each time the code is **SHOP-A**, which is how a filter "keeps" matching rows.

> <font color='green'>**Result**</font> Three of four sample rows are **SHOP-A**. The chart bars show **SHOP-A** at **3.0** and **Other** at **1.0** on the row-count scale, which matches three kept rows and one hidden shop.

<p align="center"><img src="images/02_filter_bar.png" alt="Bar chart of row counts for SHOP-A versus other shops in a filtered sample" width="900"></p>

### <font color='green'>Extending it: sort pairs stay aligned</font>

> <font color='purple'>**After sorting by date, do titles still match qty?**</font>

Meera sorts by order date so the newest sales sit at the top. Each row is a tuple: date, title, and quantity. Sorting the whole row keeps those three fields together. The next cell sorts two sample rows by date and prints the title and qty from the first row after sort.

```python
rows = [('2026-03-02', 'Kurta', 2), ('2026-03-01', 'Tee', 1)]
rows.sort(key=lambda r: r[0])
print(rows[0][1], rows[0][2])
```

**Output**

```
Tee 1
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** holds two full rows, each with date, title, and quantity still attached.
- **Line 2** sorts by the date field **without** peeling title away from qty.
- **Line 3** prints **Tee** and **1** from the earliest date row, proving the pair moved together.

> <font color='green'>**Result**</font> Sort the whole row range in **Google Sheets** so title and qty move together. **Tee** still pairs with **1** after the date sort, which is what Meera lost when only the price column moved.

### <font color='purple'>Quiz 2</font>

**Question:** Sorting only column E without selecting the table risks:

**Options:**
- A) Losing row alignment
- B) Faster wifi
- C) Auto pivot
- D) Extra tabs

**Correct Answer:** A

**Explanation:**
- **A)** When one column moves alone, titles and quantities no longer line up on the same row. That is the mistake Meera's volunteer made on **120** rows.
- **B)** Internet speed does not change how sort range works inside the sheet.
- **C)** A pivot table is a separate tool; it does not appear from a bad sort.
- **D)** Adding tabs does not fix a sort that selected too few columns.

---

## <font color='blue'>Topic 3: Pull and Stack</font> `30 min`

> <font color='purple'>**Two tabs hold March and April orders. How do you build one stacked table?**</font>

**Pulling** copies values from another tab or workbook into the sheet Meera is editing, such as catalog prices from a partner file. **Stacking** appends rows from two tabs that share the same column headers, so March sits above April in one table.

Meera's owner wants one March-plus-April view without copy-paste errors. Stacking only works when both tabs use the same column order. If April swaps two columns, stacked rows will look fine but mean the wrong thing.

| Tab | Rows in the toy example | Columns |
|:--|:--|:--|
| March | **2** data rows | Same four columns as April |
| April | **1** data row | Same four columns as March |
| Stacked target | **3** rows total | One header row plus combined data |

Walk-through: March contributes **2** rows, April contributes **1** row, so the stacked table should list **3** rows. A pull from the catalog tab is separate: it fills price cells by product id without moving row counts.

### <font color='green'>Example: stack two mini tables</font>

> <font color='purple'>**How many rows after stacking March and April samples?**</font>

The next cell adds a March list and an April list the way stacked ranges append rows. It will print the length of the combined list.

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

- **Sheet:** `{March!A2:D50;April!A2:D80}` stacks March data above April when column layouts match.
- **Line 1** and **Line 2** stand in for row counts on each month tab (**2** and **1**).
- **Line 3** concatenates those lists like vertically stacked sheet ranges.
- **Line 4** prints **3**, the combined row count Meera should see in the stacked table.

> <font color='green'>**Result**</font> Three rows land in one combined table. The chart shows **March** at **2.0**, **April** at **1.0**, and **Stacked** at **3.0** on the rows scale, so the tall **Stacked** bar equals March plus April.

<p align="center"><img src="images/03_stack_bar.png" alt="Bar chart of March rows, April rows, and three stacked rows combined" width="900"></p>

### <font color='green'>Extending it: pull price from catalog tab</font>

> <font color='purple'>**What price maps to product_id 3 in a tiny catalog dict?**</font>

Stacking builds row lists; **VLOOKUP** or **XLOOKUP** fills a price column by reading a catalog tab. The next cell looks up product id **3** in a small catalog map and prints the price.

```python
catalog = {3: 799, 4: 549}
print(catalog.get(3))
```

**Output**

```
799
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** mirrors a two-column catalog tab: ids in one column, prices in the next.
- **Line 2** returns the price for id **3**, which is what a lookup formula would place in Meera's order row.

> <font color='green'>**Result**</font> **VLOOKUP** or **XLOOKUP** on the catalog tab mirrors this dict lookup. Product id **3** brings back **799** rupees without hand-copying from the catalog sheet.

### <font color='purple'>Quiz 3</font>

**Question:** IMPORTRANGE first needs:

**Options:**
- A) Access permission between sheets
- B) A pivot only
- C) Tableau
- D) Python kernel

**Correct Answer:** A

**Explanation:**
- **A)** **Google Sheets** asks once to connect an outside workbook or tab before **IMPORTRANGE** can show live data.
- **B)** A pivot can come later; it is not a requirement to allow a pull between files.
- **C)** **Tableau** is a different reporting tool and is not needed inside this sheet step.
- **D)** **Google Sheets** runs the pull with formulas; no Python kernel is required on the desk.

---

## <font color='blue'>Topic 4: Read Nested Formulas</font> `20 min`

> <font color='purple'>**A cell shows `=IFERROR(VLOOKUP(...),"missing")`. Where do you start reading?**</font>

A **nested formula** puts one function inside another. The cell shows one result, but several steps run in order. Meera's volunteers need to read **inside out**: inner lookup first, outer error wrapper second.

For `=IFERROR(VLOOKUP(...),"missing")`, the lookup runs first. If it finds a price, that number is the inner result. **IFERROR** only changes what displays when the inner step fails—then the sheet shows **missing** instead of an error code.

| Layer | Function | What it returns in the story |
|:--|:--|:--|
| Inner | **VLOOKUP** or **XLOOKUP** | A number such as **799**, or an error if no match |
| Outer | **IFERROR** | The inner number, or the text **missing** when inner fails |

Walk-through with inner value **799**: the inner step succeeds, so the outer wrapper passes **799** through. The printed line should show **799**, not **missing**.

### <font color='green'>Example: inside-out value</font>

> <font color='purple'>**What does the inner lookup return before IFERROR?**</font>

The next Python sketch treats **799** as a successful inner lookup. It will print the value that should appear in the cell when no error happens.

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

- Read **VLOOKUP** or **XLOOKUP** first in the real sheet, then read the **IFERROR** wrapper around it.
- **Line 1** stands in for a successful inner lookup price.
- **Line 2** picks the inner value when it exists, otherwise the fallback word **missing**.
- **Line 3** prints **799**, which is what Meera should say aloud before explaining the wrapper.

> <font color='green'>**Result**</font> The inner lookup resolves to **799**. Because the inner step did not fail, **IFERROR** never needs to show **missing** for this row.

### <font color='purple'>Quiz 4</font>

**Question:** In `=IFERROR(XLOOKUP(A2,Cat!A:B,2),"missing")`, the displayed result if no match is:

**Options:**
- A) #N/A
- B) missing
- C) 0
- D) Cat

**Correct Answer:** B

**Explanation:**
- **A)** **#N/A** is what **XLOOKUP** would return alone; **IFERROR** replaces that error for display.
- **B)** The second argument of **IFERROR** is the fallback text **missing**, which is what people read when there is no match.
- **C)** Zero is not written as the fallback in this formula; the sheet would show **missing** instead.
- **D)** **Cat** names the catalog tab; it is not the displayed fallback value.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did split columns, aligned sort, and stacked tabs fix the desk?**</font>

Meera can answer yes on the checks from Topics 1–4. Combined codes became code plus size with dropdown guardrails. **SHOP-A** filters no longer mix hidden shops. March and April stack to **3** rows in the toy count, and nested formulas are read from the inside out.

> <font color="red">**🎯 Instructor Note**</font> Poll: yes, move whole rows when sorting.

The closing cell splits the same supplier string again and prints how many parts appear plus the size piece.

```python
parts = 'KRT-0412-RD/M'.split('/')
print(len(parts), parts[1])
```

**Output**

```
2 M
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** splits the combined upload string on the slash.
- **Line 2** prints **2** parts and shows size **M**, proving one cell became two fields for filters and validation.

### <font color='green'>Outcome</font>

| | Messy tabs | Structured tabs |
|:--|:-:|:-:|
| Combined code | one column | code + size + validation |
| Sort | misaligned qty | whole row moves |

> <font color='green'>**Therefore,**</font> Split combined fields, validate lists, filter and sort whole tables, pull and stack consistent columns, and read nested formulas from the inside out.

Poll reveal: when sorting a table, **yes**—every column in the row must move together. That is how Meera avoids another scrambled **120**-row upload.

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