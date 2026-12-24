# <font color='#1d4ed8'>Lecture Script: Spreadsheet Formulas and Data Cleaning</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-:|
| 1 | Build line totals | Write a formula that computes a derived column from other cells in a row<br>Apply absolute and relative references so a formula copies correctly across a range | 30 |
| 2 | Column summaries | Compute summary values for a column using SUM, AVERAGE, COUNT, MIN and MAX | 28 |
| 3 | Clean messy titles | Clean a text column using TRIM, PROPER and SUBSTITUTE | 28 |
| 4 | Numbers, dates, dedupe | Convert text-formatted numbers and dates into real numeric and date values<br>Remove duplicate rows from a spreadsheet table using a stated key | 24 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on relative versus dollar-fixed tax rate; Topic 4 on VALUE and duplicate keys.

---
## <font color='blue'>Scenario</font>

Meera supports Seller A on a **BigBasket-style** grocery order sheet. Each evening the owner runs a stock call from one shared **Google Sheets** file. This week Meera imported **120** order lines from `data/shop_a_sheet_orders.csv`. The file lists price, quantity, tax, titles, and a duplicate key column meant to identify one row per order.

Meera's desk goal is simple: every row should show the right line total, column summaries should match what is in the cells, titles should read cleanly for the owner, and no duplicate key should inflate how many kurtas look sold.

| Desk | Seller A order sheet (teaching story) |
|:--|:--|
| Rows | **120** order lines in `shop_a_sheet_orders.csv` |
| Goal | Upload the file to **Google Sheets** and fix totals before the evening stock call |
| Risk | Messy titles, text prices, and double-counted keys |

> <font color="red">**🎯 Instructor Note**</font> BigBasket is only the setting; do not claim it uses this file. Open the CSV in **Google Sheets**. Treat **today** in chat as **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Meera copied March orders into the shared sheet on **15 March 2026**. On the first pass she typed a tax rate once and dragged a formula down **120** rows without locking the rate cell. By row 3 the sheet pointed at the wrong row for tax, so line totals drifted. She ran **AVERAGE** on a price column that still held text from the upload; the average looked tiny because the sheet treated words as zero. Two rows shared the same duplicate key for a red kurta, so quantity summaries counted that item twice. Seller A's owner almost reordered grocery bags that were already in stock because the sheet said demand was higher than truth.

> <font color='purple'>**How do you write row formulas, lock the right cells, summarise a column, clean text, fix number types, and drop duplicate keys?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Should the tax rate cell use `$B$1` or `B1` when you fill down 120 rows? Options: **`$B$1`**, **`B1`**, **both same**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

The same **120** order rows Meera imported now live in **Google Sheets**. The Python cells in this script mirror what the sheet should show after each fix, so you can check numbers without guessing.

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

> <font color='purple'>**On each order row, how do you multiply price and quantity without retyping the math 120 times?**</font>

A **derived column** is a new cell built from other cells on the **same row**. In Seller A's sheet, **line total** should equal price times quantity, then tax if the owner adds a rate. You write the rule once in row 2. When you **fill down**, the sheet copies the pattern. **Relative references** (like `B2` and `C2`) move to `B3` and `C3` on the next row so each order uses its own price and quantity. **Absolute references** (like `$B$1`) stay pinned on the tax rate row so every line uses the same **5%**.

Why Meera's desk needs this: she retyped nothing but the fill still broke tax, because `B1` moved when she wanted the rate locked. Line totals are the numbers the owner reads on the stock call — wrong references reorder bags that were never short.

Tiny walkthrough before tax:

| Row | Price | Qty | Rule | Line total |
|:--|--:|--:|:--|--:|
| 2 | 499 | 2 | price × qty | **998** |

That matches the first Python cell below: **499 × 2 = 998** rupees with no tax yet.

### <font color='green'>Example: first line total</font>

> <font color='purple'>**What is the line total for price 499 and quantity 2 with no tax?**</font>

The next cell multiplies **499** and **2** the same way `=B2*C2` would on row 2. Watch for the printed whole number before you add tax in the extending section.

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

On the sheet, **B2** holds price and **C2** holds quantity; the formula lives in **D2** so the total stays in one column you can sum later. The Python lines use the same two inputs so the class can verify the first row before copying the formula down **120** rows.

> <font color='green'>**Result**</font> The first row total is **998** rupees. The bar chart beside this example compares two row totals after similar row math: **Row1** reaches **1000** rupees and **Row2** reaches **900** rupees on the vertical axis — handy when you check that fill-down changed row references but kept the same formula shape.

<p align="center"><img src="images/01_line_totals_bar.png" alt="Bar chart of line totals in rupees showing Row1 at 1000 and Row2 at 900" width="900"></p>

### <font color='green'>Extending it: lock tax rate with absolute reference</font>

> <font color='purple'>**If tax is 5% in cell B1, what total appears on two rows?**</font>

Now multiply each row by **(1 + tax rate)**. On the sheet you might write `=B2*C2*(1+$B$1)` when **B1** holds **0.05**; the quiz uses `=B2*C2*$B$1` to teach which references move. The cell below applies **5%** tax to two price-qty pairs and rounds the totals.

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

> <font color='green'>**Result**</font> With `$B$1` locked, every row uses the same **5%** rate; with `B1` only, row 2 would shift to the wrong cell. The tax chart shows **5pct** at about **1050** rupees versus **Flat** at **1000** rupees — the extra height is the tax layer sitting on top of the pre-tax line.

<p align="center"><img src="images/02_tax_fill_bar.png" alt="Bar chart comparing line totals with 5 percent tax at about 1050 rupees versus flat 1000 rupees" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** You copy `=B2*C2*$B$1` from row 2 to row 3. Which reference changes?

**Options:**
- A) `$B$1` only
- B) `B2` and `C2` only
- C) All three references
- D) None change

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: `$B$1` is dollar-pinned, so it does **not** move when you fill down; only the row-relative parts shift.
- **B)** Correct: `B2` becomes `B3` and `C2` becomes `C3` so each row keeps its own price and quantity; `$B$1` stays on the tax rate.
- **C)** Wrong: the tax cell should not move; if all three changed, every row would point at a different rate row.
- **D)** Wrong: if nothing changed, row 3 would still multiply row 2's price and quantity.

---
## <font color='blue'>Topic 2: Column Summaries</font> `28 min`

> <font color='purple'>**The owner asks for total quantity and average price across Seller A rows. Which functions answer in one block?**</font>

Row formulas answer **this line**. **Column summaries** answer **the whole column** in one or two cells at the bottom. **SUM** adds numeric cells; **AVERAGE** divides the sum by how many numeric cells counted; **COUNT** counts numeric cells and skips blanks; **MIN** and **MAX** find the smallest and largest value after the column truly holds numbers.

Why Meera's desk needs summaries: the owner does not read **120** lines aloud on a call. He wants **total quantity** and **average price** in one glance. When Meera averaged text prices, the sheet silently treated words as zero and the average lied.

Five-quantity walkthrough (teaching sample):

| Quantity values | SUM | AVERAGE |
|:--|--:|--:|
| 2, 1, 3, 1, 2 | **9** | **9 ÷ 5 = 1.8** |

That matches `=SUM(D2:D6)` and `=AVERAGE(D2:D6)` on a tiny range before you point at **D2:D121** on the full file.

### <font color='green'>Example: SUM and AVERAGE on a sample column</font>

> <font color='purple'>**What are the sum and average of these five quantities?**</font>

The list `[2, 1, 3, 1, 2]` is five order quantities from Seller A's sheet. The next print line adds them and divides by **5** the way **SUM** and **AVERAGE** would.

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

On a full sheet, put **SUM** under the quantity column and **AVERAGE** under price only after prices are numeric — Topic 4 fixes text prices first if needed.

> <font color='green'>**Result**</font> Sum is **9** and average is **1.8** units. The chart shows a tall **Sum** bar at **9** and a shorter **Avg** bar at **1.8** on the quantity scale.

<p align="center"><img src="images/03_qty_summary_bar.png" alt="Bar chart of quantity sum 9 and average 1.8" width="900"></p>

### <font color='green'>Extending it: MIN and MAX price after VALUE</font>

> <font color='purple'>**What are the lowest and highest numeric prices in this tiny list?**</font>

**MIN** and **MAX** need real numbers. The teaching strings `'499'`, `' 650 '`, and `'799'` look like prices but arrived as text from the upload. Stripping spaces and converting — like **VALUE** on the sheet — lets **MIN** see **499** and **MAX** see **799**.

```python
prices = [int('499'), int(' 650 '), int('799')]
print(min(prices), max(prices))
```

**Output**

```
499 799
```

> <font color='green'>**Result**</font> After text becomes numbers, **MIN** returns **499** and **MAX** returns **799**, so the owner knows the cheapest and costliest lines in the cleaned sample.

### <font color='purple'>Quiz 2</font>

**Question:** A column has 120 numbers and 4 blank cells. COUNT of the column in Sheets counts:

**Options:**
- A) 120 always
- B) Only numeric cells, often 116 here
- C) Only text cells
- D) Blanks as zeros

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: **COUNT** does not count blank cells; counting every row line is a different function such as **COUNTA** or a row count, not **COUNT** on numeric cells.
- **B)** Correct: **COUNT** includes only numeric cells, so **120** entries minus **4** blanks often yields **116** when every non-blank cell is numeric.
- **C)** Wrong: text labels are skipped by **COUNT** unless they are numbers stored as text that the sheet still treats as numeric.
- **D)** Wrong: blanks are not coerced to zero inside **COUNT**; they are skipped.

---
## <font color='blue'>Topic 3: Clean Messy Titles</font> `28 min`

> <font color='purple'>**Why does the same kurta title look three different ways in the upload file?**</font>

Imports often break titles: extra spaces at the ends, double spaces in the middle, and ALL CAPS or all lower case. The item is the same red kurta, but filters and pivot tables treat messy strings as different products. **TRIM** removes leading and trailing spaces. **PROPER** title-cases words for human-readable shelf labels. **SUBSTITUTE** replaces double spaces with single spaces before **PROPER** runs.

Why Meera's desk needs cleaning: the owner searches "Cotton Kurta Red" on the call. A row with `  cotton kurta red  ` will not group with a clean row until text functions match them.

Walkthrough on one raw title:

| Step | Text |
|:--|:--|
| Raw upload | `  cotton kurta red  ` |
| After TRIM + collapse spaces + title case | **Cotton Kurta Red** |

### <font color='green'>Example: TRIM and PROPER</font>

> <font color='purple'>**What is the cleaned title for a padded, shouty row?**</font>

The Python below strips ends, collapses spaces, and title-cases — the same story as `=PROPER(TRIM(A2))` when inner doubles are already gone.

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

**TRIM** alone would still leave double gaps in the middle; **SUBSTITUTE** in the extending section fixes those before **PROPER**.

> <font color='green'>**Result**</font> The readable title is **Cotton Kurta Red**. The chart compares **title length** before and after cleaning: **Raw** is **22** characters and **Clean** is **18** characters — four characters of junk spaces removed.

<p align="center"><img src="images/04_title_clean_bar.png" alt="Bar chart of title character length raw 22 versus clean 18 after TRIM and PROPER" width="900"></p>

### <font color='green'>Extending it: SUBSTITUTE fixes double spaces inside</font>

> <font color='purple'>**How do you replace two spaces with one before PROPER?**</font>

`Cotton  Kurta Red` has a hidden double gap. The loop below shrinks doubles the same way repeated **SUBSTITUTE** would on the sheet.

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

> <font color='green'>**Result**</font> **SUBSTITUTE** (or repeated replace) shrinks hidden gaps importers miss, so **PROPER** does not leave odd holes in the middle of the title.

### <font color='purple'>Quiz 3</font>

**Question:** TRIM removes spaces from which part of a cell?

**Options:**
- A) Only the middle
- B) Leading and trailing only
- C) Every space in the string
- D) Numbers only

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: **TRIM** does not target only middle spaces; inner doubles need **SUBSTITUTE** or a similar replace.
- **B)** Correct: **TRIM** clears leading and trailing spaces while leaving the middle content unless you add more steps.
- **C)** Wrong: **TRIM** does not delete every space — words still need a single space between them.
- **D)** Wrong: **TRIM** works on text; it is not limited to numbers only.

---
## <font color='blue'>Topic 4: Types and Dedupe</font> `24 min`

> <font color='purple'>**The average price looked tiny because ten cells were still text. How do you fix types and one row per key?**</font>

Spreadsheets store two truths: what you **see** and what the cell **type** is. A price can look like **499** but stay text from CSV import, so **AVERAGE** and **SUM** skip or misread it. **VALUE** (after **TRIM**) turns display text into a real number. **Dates** need the same care when they arrive as text. **Remove duplicates** on a stated **key** column keeps the first row for each key and drops later copies so Seller A does not double-count kurtas.

Why Meera's desk needs this: ten text prices pulled the average down. Two rows with the same duplicate key made **SUM** on quantity count the kurta twice. Cleaning types and keys is the last gate before the evening call.

| Problem Meera saw | Fix |
|:--|:--|
| `' 499 '` stored as text | `=VALUE(TRIM(E2))` |
| Two rows, same dup key | Data → Remove duplicates on **dup_key**, keep first |

### <font color='green'>Example: VALUE on padded price text</font>

> <font color='purple'>**What number does Sheets read from a padded price string?**</font>

The padded string `' 499 '` is what the upload looked like in the formula bar. The next line strips spaces, then converts — the mirror of **VALUE** after **TRIM**.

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

Once the column is numeric, return to **AVERAGE** and **MIN** / **MAX** from Topic 2 so the owner hears the true mean price.

> <font color='green'>**Result**</font> The numeric price is **499**, ready for column math.

### <font color='green'>Extending it: drop duplicate keys</font>

> <font color='purple'>**How many unique keys stay after dedupe on a tiny sample?**</font>

Three keys arrive but `SHOP-A-1` repeats. Keeping the first sight of each key matches **Remove duplicates** on the sheet when **dup_key** is the column.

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

> <font color='green'>**Result**</font> Data → Remove duplicates with column **dup_key** matches Sheets cleanup on the full **120**-row file. The chart shows **Before** at **3** keys and **After** at **2** unique keys — one duplicate pair collapsed.

<p align="center"><img src="images/05_dedupe_bar.png" alt="Bar chart of unique duplicate keys before 3 and after dedupe 2" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Remove duplicates on dup_key keeps which rows when two rows share a key?

**Options:**
- A) Both rows
- B) The first row and drops later matches
- C) Random row
- D) Deletes the whole sheet

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: when two rows share a key, Sheets does not keep both — one is treated as a duplicate.
- **B)** Correct: **Remove duplicates** keeps the **first** row for each key in the selected range and drops later rows that repeat the same key.
- **C)** Wrong: the tool is deterministic; it does not pick a random survivor.
- **D)** Wrong: only duplicate rows within the chosen range are removed, not the entire sheet.

---
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did locking `$B$1`, cleaning titles, and deduping keys fix the sheet?**</font>

Yes. Topic 1 locked the tax rate; Topic 2 summarised qty; Topic 3 cleaned titles; Topic 4 turned text prices into numbers and removed duplicate keys. Meera can hand the owner a sheet whose line totals, summaries, and counts line up with the **120** imported rows.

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