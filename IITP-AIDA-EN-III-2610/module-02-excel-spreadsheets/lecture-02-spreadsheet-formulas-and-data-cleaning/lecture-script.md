# <font color='#1d4ed8'>Lecture Script: Spreadsheet Formulas and Data Cleaning</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Build line totals | Write a formula that computes a derived column from other cells in a row<br>Apply absolute and relative references so a formula copies correctly across a range | 30 |
| 2 | Column summaries | Compute summary values for a column using SUM, AVERAGE, COUNT, MIN and MAX | 28 |
| 3 | Clean messy titles | Clean a text column using TRIM, PROPER and SUBSTITUTE | 28 |
| 4 | Numbers, dates, dedupe | Convert text-formatted numbers and dates into real numeric and date values<br>Remove duplicate rows from a spreadsheet table using a stated key | 24 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on relative versus dollar-fixed tax rate; Topic 4 on VALUE and duplicate keys.

---
## <font color='blue'>Scenario</font>

| Desk | Seller A **SHOP-A** on a **BigBasket-style** grocery sheet |
|:--|:--|
| Rows | **120** order lines in `data/shop_a_sheet_orders.csv` |
| Goal | Upload the file to **Google Sheets** and fix totals before the evening stock call |
| Risk | Messy titles, text prices, and double-counted keys

> <font color="red">**🎯 Instructor Note**</font> BigBasket is only the setting; do not claim it uses this file. Open the CSV in **Google Sheets**. Treat **today** in chat as **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Seller A's analyst copied March orders into a shared sheet. Line totals used a fixed tax cell once, then she dragged the formula down without locking the rate row. Category averages treated text prices as words, and two duplicate keys inflated kurta counts. The owner almost reordered bags that were already in stock.

> <font color='purple'>**How do you write row formulas, lock the right cells, summarise a column, clean text, fix number types, and drop duplicate keys?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Should the tax rate cell use `$B$1` or `B1` when you fill down 120 rows? Options: **`$B$1`**, **`B1`**, **both same**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

In Window Functions and Ranking you kept every order row in SQL. The same rows now live in **Google Sheets**; these Python cells mirror what the sheet shows so the numbers stay checkable.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `=`, `*`, relative `$` | Build a line total and copy it down |
| 2 | SUM, AVERAGE, COUNT, MIN, MAX | One summary block for a column |
| 3 | TRIM, PROPER, SUBSTITUTE | Fix spaces and odd capitals in titles |
| 4 | VALUE, dates, Remove duplicates | Turn text prices into numbers and keep one row per key |

---
## <font color='blue'>How: Walking Through the BigBasket-Style Sheet Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Line totals"] --> B["Topic 2<br>Column summaries"]
    B --> C["Topic 3<br>Clean titles"]
    C --> D["Topic 4<br>Types and dedupe"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Build Line Totals</font> `30 min`

> <font color='purple'>**Last week you summed orders in SQL. How do you multiply price and quantity on each sheet row without retyping?**</font>

### <font color='green'>Example: first line total</font>

> <font color='purple'>**What is the line total for price 499 and quantity 2 with no tax?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 998 before any tax row.

```python
price = 499
qty = 2
line_total = price * qty
print(line_total)
```

**Output**

```
998
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** in `D2` write `=B2*C2` for price times quantity.
- **Line 1–3** mirror those two cells on the first row.
- **Line 4** prints the same number Sheets would show.

> <font color='green'>**Result**</font> The first row total is 998 rupees.

<p align="center"><img src="images/01_line_totals_bar.png" alt="01 line totals bar.png" width="900"></p>

### <font color='green'>Extending it: lock tax rate with absolute reference</font>

> <font color='purple'>**If tax is 5% in cell B1, what total appears on two rows?**</font>

```python
tax_rate = 0.05
price1, qty1 = 499, 2
price2, qty2 = 299, 1
t1 = price1 * qty1 * (1 + tax_rate)
t2 = price2 * qty2 * (1 + tax_rate)
print(round(t1), round(t2))
```

**Output**

```
1048 314
```

> <font color='green'>**Result**</font> With `$B$1` locked, every row uses the same 5% rate; with `B1` only, row 2 would shift to the wrong cell.

<p align="center"><img src="images/02_tax_fill_bar.png" alt="02 tax fill bar.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** You copy `=B2*C2*$B$1` from row 2 to row 3. Which reference changes?

**Options:**
- A) `$B$1` only
- B) `B2` and `C2` only
- C) All three references
- D) None change

**Correct Answer:** B

**Explanation:**
- **A)** Relative `B2` becomes `B3` and `C2` becomes `C3`; the dollar-pinned rate stays on row 1.
- **B)** `$B$1` is fixed by design.
- **C)** The tax cell should not move.
- **D)** Row-relative cells must move when you fill down.
## <font color='blue'>Topic 2: Column Summaries</font> `28 min`

> <font color='purple'>**The owner asks for total quantity and average price across SHOP-A rows. Which functions answer in one block?**</font>

### <font color='green'>Example: SUM and AVERAGE on a sample column</font>

> <font color='purple'>**What are the sum and average of these five quantities?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `9 1.8`.

```python
qtys = [2, 1, 3, 1, 2]
print(sum(qtys), round(sum(qtys)/len(qtys), 2))
```

**Output**

```
9 1.8
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** `=SUM(D2:D121)` and `=AVERAGE(E2:E121)` on the live column.
- **Line 1** holds five sample order quantities.
- **Line 2** mirrors SUM and AVERAGE.

> <font color='green'>**Result**</font> Sum is 9 and average is 1.8 units.

<p align="center"><img src="images/03_qty_summary_bar.png" alt="03 qty summary bar.png" width="900"></p>

### <font color='green'>Extending it: MIN and MAX price after VALUE</font>

> <font color='purple'>**What are the lowest and highest numeric prices in this tiny list?**</font>

```python
prices = [int('499'), int(' 650 '), int('799')]
print(min(prices), max(prices))
```

**Output**

```
499 799
```

> <font color='green'>**Result**</font> MIN and MAX run after text values become true numbers.

### <font color='purple'>Quiz 2</font>

**Question:** A column has 120 numbers and 4 blank cells. COUNT of the column in Sheets counts:

**Options:**
- A) 120 always
- B) Only numeric cells, often 116 here
- C) Only text cells
- D) Blanks as zeros

**Correct Answer:** B

**Explanation:**
- **A)** COUNT skips blanks in a numeric column.
- **B)** 120 is COUNT(*) on rows, not COUNT(column).
- **C)** Text cells are not counted as numbers.
- **D)** Blanks are not treated as zero in COUNT.
## <font color='blue'>Topic 3: Clean Messy Titles</font> `28 min`

> <font color='purple'>**Why does the same kurta title look three different ways in the upload file?**</font>

### <font color='green'>Example: TRIM and PROPER</font>

> <font color='purple'>**What is the cleaned title for a padded, shouty row?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect Cotton Kurta Red.

```python
raw = '  cotton kurta red  '
clean = ' '.join(raw.strip().split()).title()
print(clean)
```

**Output**

```
Cotton Kurta Red
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** `=PROPER(TRIM(A2))` removes edge spaces and neatens capitals.
- **Line 1** is messy on purpose.
- **Line 2** collapses double spaces then title-cases.

> <font color='green'>**Result**</font> The readable title is Cotton Kurta Red.

<p align="center"><img src="images/04_title_clean_bar.png" alt="04 title clean bar.png" width="900"></p>

### <font color='green'>Extending it: SUBSTITUTE fixes double spaces inside</font>

> <font color='purple'>**How do you replace two spaces with one before PROPER?**</font>

```python
t = 'Cotton  Kurta Red'
while '  ' in t:
    t = t.replace('  ', ' ')
print(t)
```

**Output**

```
Cotton Kurta Red
```

> <font color='green'>**Result**</font> SUBSTITUTE (or repeated replace) shrinks hidden gaps importers miss.

### <font color='purple'>Quiz 3</font>

**Question:** TRIM removes spaces from which part of a cell?

**Options:**
- A) Only the middle
- B) Leading and trailing only
- C) Every space in the string
- D) Numbers only

**Correct Answer:** B

**Explanation:**
- **A)** TRIM targets leading and trailing spaces; inner gaps need SUBSTITUTE.
- **B)** Middle double spaces remain after TRIM alone.
- **C)** TRIM does not delete every space.
- **D)** TRIM works on text, not numbers only.
## <font color='blue'>Topic 4: Types and Dedupe</font> `24 min`

> <font color='purple'>**The average price looked tiny because ten cells were still text. How do you fix types and one row per key?**</font>

### <font color='green'>Example: VALUE on padded price text</font>

> <font color='purple'>**What number does Sheets read from a padded price string?**</font>

```python
print(int(' 499 '.strip()))
```

**Output**

```
499
```

#### <font color='#c2410c'>Code Explanation</font>

- **Sheet:** `=VALUE(TRIM(E2))` or Data cleanup for text-to-columns.
- **Line 1** strips spaces then converts to integer.

> <font color='green'>**Result**</font> The numeric price is 499.

### <font color='green'>Extending it: drop duplicate keys</font>

> <font color='purple'>**How many unique keys stay after dedupe on a tiny sample?**</font>

```python
keys = ['SHOP-A-1', 'SHOP-A-1', 'SHOP-A-2']
seen = set()
uniq = []
for k in keys:
    if k not in seen:
        seen.add(k)
        uniq.append(k)
print(len(uniq))
```

**Output**

```
2
```

> <font color='green'>**Result**</font> Data → Remove duplicates with column dup_key matches Sheets cleanup on the full 120-row file.

<p align="center"><img src="images/05_dedupe_bar.png" alt="05 dedupe bar.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Remove duplicates on dup_key keeps which rows when two rows share a key?

**Options:**
- A) Both rows
- B) The first row and drops later matches
- C) Random row
- D) Deletes the whole sheet

**Correct Answer:** B

**Explanation:**
- **A)** Sheets keeps the first instance of each key in the selection.
- **B)** Later duplicates drop when the key matches.
- **C)** The tool is deterministic, not random.
- **D)** Only duplicate rows within the range are removed.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did locking `$B$1`, cleaning titles, and deduping keys fix the sheet?**</font>

Yes. Topic 1 locked the tax rate; Topic 2 summarised qty; Topic 3 cleaned titles; Topic 4 turned text prices into numbers and removed duplicate keys.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: `$B$1`.

```python
tax_rate = 0.05
line = 499 * 2 * (1 + tax_rate)
print(int(line))
```

**Output**

```
1047
```

#### <font color='#c2410c'>Code Explanation</font>

- Tax applies once via a pinned cell.
- Print mirrors the owner-ready total.

### <font color='green'>Outcome</font>

| | Broken sheet | Fixed sheet |
|:--|:-:|:-:|
| Tax reference | drifted on row 3 | `$B$1` locked |
| Average price | text pulled down mean | VALUE on prices |
| Duplicate keys | double-counted kurta | one row per dup_key |

> <font color='green'>**Therefore,**</font> Use relative cells for row math, absolute cells for one rate table, summary functions for columns, TRIM and PROPER for text, VALUE for numbers, and Remove duplicates on a stated key.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Write a formula that computes a derived column from other cells in a row | Row formulas compute line totals from price and quantity. |
| Apply absolute and relative references so a formula copies correctly across a range | `$` pins rate cells when you fill formulas down. |
| Compute summary values for a column using SUM, AVERAGE, COUNT, MIN and MAX | SUM, AVERAGE, COUNT, MIN, and MAX summarise a column. |
| Clean a text column using TRIM, PROPER and SUBSTITUTE | TRIM, PROPER, and SUBSTITUTE clean text columns. |
| Convert text-formatted numbers and dates into real numeric and date values | VALUE and date cleanup turn text into real numbers and dates. |
| Remove duplicate rows from a spreadsheet table using a stated key | Remove duplicates keeps one row per dup_key. |
| **Practical value** | Seller A can upload order CSVs, fix formulas once, and trust evening totals. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
