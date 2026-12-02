# <font color='#1d4ed8'>Lecture Script: Types and Scales of Data</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Ask three questions of every column | Classify a variable by measurement scale as nominal, ordinal, interval or ratio | 30 |
| 2 | Count the unique values in each column | Compute per-column unique counts to separate identifiers, categories and free text | 28 |
| 3 | Match the summary to the scale | Explain why a column's data type decides which summary statistic is valid | 28 |
| 4 | Catch charts that tell the wrong story | Explain why a chart that does not suit the data type misleads, with one example | 24 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: spend the most time on the three questions in Topic 1, because Topics 2 to 4 all lean on the scale they give.
> Keep the unique-count loop in Topic 2 quick; learners only need to read the numbers it prints.

---

## <font color='blue'>Scenario</font>

A **Reliance Trends-style fashion retailer** receives Seller A's listing sheet, `seller_a_listings.csv`: 120 listings and 11 columns, one row per product on sale. Every cell arrives as text, and several columns look like something they are not.

| Looks like | Really is |
|:--|:--|
| `warehouse_pincode`: a whole number | a label for a place |
| `star_rating`: a number from 1 to 5 | ordered steps, with no promise that the steps are equal |
| `storage_temp_c`: a measured number | equal steps, but 0 °C does not mean "no heat" |
| `listing_id`: a short text code | a name tag for one row |

> <font color="red">**🎯 Instructor Note**</font> The retailer is only the setting; do not claim any company uses this data. It is invented for teaching.
> **Colab setup:** File → Upload to session storage → upload the whole `data/` folder (or upload a zip of `data/` and unzip in a setup cell). Learners run each block in a code cell.

---

## <font color='blue'>Problem Statement</font>

Seller A's analyst summarised the listing sheet for her manager. She averaged `warehouse_pincode` and reported 465409.3 as the "typical warehouse"; no warehouse in the sheet has that pincode. She wrote that a 30 °C shelf was "twice as warm" as a 15 °C shelf, which stops being true the moment the same shelves are read in °F. Her chart joined the category counts with a line, and it showed a smooth fall that was only the order she had picked.

> <font color='purple'>**How do we tell what each column really is, and pick the summary and the chart that tell the truth about it?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "`warehouse_pincode` is stored as whole numbers. Can we average it: yes or no?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Everything runs in **Google Colab** code cells. Upload the session `data/` folder so that a path like `data/seller_a_listings.csv` works from the notebook.

| Term | Meaning in one line |
|:--|:--|
| **Nominal** | Values are names. They have no order and no size, like colours |
| **Ordinal** | Values have an order, but the steps between them are not known to be equal, like star ratings |
| **Interval** | Values have an order and equal steps, but zero is only a position on the scale, like °C |
| **Ratio** | Equal steps, and zero means none, so "twice as much" makes sense, like stock units |
| **Identifier** | A name tag that is different on every row, such as `listing_id` |
| **Unique count** | How many different values a column holds |

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `csv.DictReader`, `int`, `min`, `max`, `sorted`, `set` | Load the sheet and test each column with three questions |
| 2 | `set`, `len`, `round`, `for` loop | Count the different values in each column |
| 3 | `collections.Counter`, `sum`, `len`, indexing a sorted list | Compute the most common value, the middle value, the average |
| 4 | Pre-drawn charts, `Counter`, `sorted` | See what a chart implies, and check the numbers behind it |

Key formulas for this session:

$$\boxed{\text{unique share} = \frac{\text{unique values}}{\text{rows}} \times 100}$$

$$\boxed{^{\circ}\text{F} = {}^{\circ}\text{C} \times \frac{9}{5} + 32}$$

---

## <font color='blue'>How: Walking Through Seller A's Listing Sheet</font>

```mermaid
flowchart LR
    A["Topic 1<br>Three questions<br>give the scale"] --> B["Topic 2<br>Unique counts<br>by column"]
    B --> C["Topic 3<br>Summary that<br>fits the scale"]
    C --> D["Topic 4<br>Charts that<br>mislead"]
    D --> E["Closing<br>Honest summary<br>of the sheet"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Ask Three Questions of Every Column</font> `30 min`

> <font color='purple'>**Every cell in the sheet arrives as text. How do we decide what kind of data a column really holds?**</font>

In Python Files and Data Handling you read a seller's CSV with `csv.DictReader`, and in Dictionaries and JSON with Tuples and Sets you used `set`. Here we load Seller A's listing sheet the same way. The **scale** of a column is its kind of measurement. Three questions find it: can the values be put in order, are the steps between them equal, and does zero mean "none"?

### <font color='green'>Example: load the sheet and look at one row</font>

> <font color='purple'>**How many listings and columns are there, and what does one row look like?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 120 rows and 11 column names. Wrong guess: the numbers in the row print without quotes.

```python
import csv
with open("data/seller_a_listings.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
print(len(rows), list(rows[0]))
```

**Output**

```
120 ['listing_id', 'category', 'colour', 'quality_grade', 'star_rating', 'storage_temp_c', 'listed_year', 'price_rupees', 'stock_units', 'warehouse_pincode', 'seller_note']
```

```python
print(rows[0])
```

**Output**

```
{'listing_id': 'LST-001', 'category': 'kurta', 'colour': 'black', 'quality_grade': 'A', 'star_rating': '3', 'storage_temp_c': '23', 'listed_year': '2025', 'price_rupees': '799', 'stock_units': '12', 'warehouse_pincode': '700001', 'seller_note': 'packaging was replaced, photograph again next week'}
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2 to 3 (first block)** `csv.DictReader` turns each line into a dictionary keyed by the column names, and `list(...)` collects the rows.
- **Line 4 (first block)** `len(rows)` is the number of listings, and `list(rows[0])` lists the keys, which are the column names.
- **Line 1 (second block)** printing the first row shows every value inside quotes, so even `'3'` and `'23'` are text.

> <font color='green'>**Result**</font> The sheet has **120** listings and **11** columns, and every value is text. Python's type does not tell us the scale, so we decide it from what the column means.

| Scale | Order? | Equal steps? | Zero means none? | Example columns |
|:--|:-:|:-:|:-:|:--|
| Nominal | no | no | no | `category`, `colour`, `warehouse_pincode` |
| Ordinal | yes | no | no | `quality_grade`, `star_rating` |
| Interval | yes | yes | no | `storage_temp_c`, `listed_year` |
| Ratio | yes | yes | yes | `price_rupees`, `stock_units` |

### <font color='green'>Extending it: test the "zero" question in code</font>

> <font color='purple'>**What are the smallest and largest stock and shelf temperature, and does a zero make sense in each?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect a stock of 0 for some listings and shelf temperatures between 14 and 32. The generator form `list(... for r in rows)` was used with `Counter` in Python Files and Data Handling.

```python
stock = list(int(r["stock_units"]) for r in rows)
temps = list(int(r["storage_temp_c"]) for r in rows)
print(min(stock), max(stock), min(temps), max(temps))
```

**Output**

```
0 120 14 32
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 2** `int(...)` turns the text into a number, and `for r in rows` inside the brackets visits each listing.
- **Line 3** prints the smallest and largest stock, then the smallest and largest temperature.

> <font color='green'>**Result**</font> Stock runs from **0** to **120**, and a stock of 0 really means no units, so `stock_units` is **ratio**. Temperature runs from **14** to **32** °C, and 0 °C is only a point on the scale, so `storage_temp_c` is **interval**. `listed_year` is interval too, because the year 0 is not "no time".

<p align="center"><img src="images/01_three_questions_scale_matrix.png" alt="Grid of nine columns against three questions: category, colour and warehouse_pincode answer no to all three and are nominal; quality_grade and star_rating can be ordered only and are ordinal; storage_temp_c and listed_year are ordered with equal steps and are interval; price_rupees and stock_units answer yes to all three and are ratio" width="900"></p>

### <font color='green'>Extending it: a number is not always a measurement</font>

> <font color='purple'>**Python turns a pincode into a number without a complaint. Does that make it a measurement?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 700002 from the first block and a `ValueError` from the second. Python allows the sum, but it means nothing.

```python
print(int(rows[0]["warehouse_pincode"]) + 1)
```

**Output**

```
700002
```

```python
print(int(rows[0]["seller_note"]))
```

**Output**

```
Traceback (most recent call last):
  File "<cell>", line 1, in <module>
ValueError: invalid literal for int() with base 10: 'packaging was replaced, photograph again next week'
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1 (first block)** `int(...)` turns the pincode text into the number 700001, and `+ 1` gives 700002, which is a different place, not "one more" of anything.
- **Line 1 (second block)** `int(...)` cannot read a sentence as a whole number, so Python stops with a `ValueError`.

> <font color='green'>**Result**</font> A pincode converts to a number and the sum runs, but **700002** names a different place and carries no meaning. `warehouse_pincode` is **nominal**: a label that happens to be written in digits.

> <font color='#b45309'>**Common mistake**</font> Deciding the scale from how the value looks. Decide it from the three questions, using what the column means.

### <font color='purple'>Quiz 1</font>

**Question:** `warehouse_pincode` is a six-digit whole number. Which scale is it?

**Options:**
- A) Ratio, because a larger pincode means more of something
- B) Nominal, because it names a place and has no order or size
- C) Interval, because the gap between two pincodes is always the same
- D) Ordinal, because a larger pincode is a better warehouse

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: a larger pincode does not mean more of anything, and zero is not "none".
- **B)** Correct: it is a label for a place, so there is no order, no equal step and no true zero.
- **C)** Wrong: the gap 400001 to 411001 is not a measured step of anything.
- **D)** Wrong: a bigger pincode does not rank the warehouse as better.

---

## <font color='blue'>Topic 2: Count the Unique Values in Each Column</font> `28 min`

> <font color='purple'>**With 11 columns and 120 rows, how do we get a first read on which columns are identifiers, which are categories and which are free text?**</font>

In Dictionaries and JSON with Tuples and Sets, `set` removed duplicates, so `len(set(values))` is the **unique count**: how many different values a column holds. Compare it with the 120 rows: a column that is different on every row is a name tag or free text, and a column with a handful of values holds labels.

### <font color='green'>Example: unique values in every column</font>

> <font color='purple'>**How many different values does each of the 11 columns hold?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `listing_id` at 120 and `seller_note` close to it. `quality_grade` should be the smallest.

```python
for name in rows[0]:
    print(name, len(set(r[name] for r in rows)))
```

**Output**

```
listing_id 120
category 6
colour 8
quality_grade 3
star_rating 5
storage_temp_c 19
listed_year 5
price_rupees 19
stock_units 72
warehouse_pincode 8
seller_note 112
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** looping over a dictionary gives its keys, so `name` takes each column name in turn.
- **Line 2** `set(r[name] for r in rows)` collects that column's values from all 120 rows with duplicates removed, and `len` counts them.

> <font color='green'>**Result**</font> `listing_id` has **120** unique values, `seller_note` has **112**, and the label-like columns hold between **3** and **8**. The counts already split the sheet into three groups.

<p align="center"><img src="images/02_unique_values_per_column.png" alt="Horizontal bars of unique values per column: listing_id 120, seller_note 112, stock_units 72, price_rupees 19, storage_temp_c 19, warehouse_pincode 8, colour 8, category 6, listed_year 5, star_rating 5, quality_grade 3, with a dashed line at 120 rows" width="900"></p>

### <font color='green'>Extending it: turn the count into a share of the rows</font>

> <font color='purple'>**What share of the rows is unique in an identifier, a text column, a number column and a category column?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 100.0 for `listing_id`, and a small value for `category`. `seller_note` should land just under 100.

```python
for name in ["listing_id", "seller_note", "stock_units", "category"]:
    unique = len(set(r[name] for r in rows))
    print(name, round(100 * unique / len(rows), 1))
```

**Output**

```
listing_id 100.0
seller_note 93.3
stock_units 60.0
category 5.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** the unique count of the column.
- **Line 3** the unique count divided by the 120 rows, times 100, rounded to one decimal.

> <font color='green'>**Result**</font> `listing_id` is **100.0%** unique and `seller_note` is **93.3%**. `stock_units` is **60.0%**, and `category` is **5.0%**. Reading the share: about 90% or more means identifier or free text, a handful of values means labels, and the middle means a measured number. These cut-offs are rules of thumb for this sheet.

### <font color='green'>Extending it: identifier or free text?</font>

> <font color='purple'>**`listing_id` and `seller_note` are both almost all unique. How do we tell them apart?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect one fixed length with no spaces for the identifier, and a wide range of lengths with spaces for the notes.

```python
for name in ["listing_id", "seller_note"]:
    values = list(r[name] for r in rows)
    lengths = set(len(v) for v in values)
    print(name, min(lengths), max(lengths), sum(1 for v in values if " " in v))
```

**Output**

```
listing_id 7 7 0
seller_note 41 60 120
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** the values of one column as a list.
- **Line 3** the set of different lengths, so `min` and `max` on the next line show how much the lengths vary.
- **Line 4** counts the values that contain a space.

> <font color='green'>**Result**</font> Every `listing_id` is **7** characters with **0** spaces: an identifier. The notes run from **41** to **60** characters and **120** of them contain spaces: free text. We never average an identifier, and we read free text, not count it.

### <font color='green'>Extending it: a small count does not give the scale</font>

> <font color='purple'>**Four columns each have only a few unique values. Do they all have the same scale?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect small counts for all four. The scales differ, so the count cannot be the whole answer.

```python
for name in ["quality_grade", "star_rating", "listed_year", "warehouse_pincode"]:
    print(name, len(set(r[name] for r in rows)))
```

**Output**

```
quality_grade 3
star_rating 5
listed_year 5
warehouse_pincode 8
```

> <font color='green'>**Result**</font> The counts are **3, 5, 5 and 8**, and the scales are ordinal, ordinal, interval and nominal. **The unique count sorts a column into identifier, label or measurement, and the three questions from Topic 1 then give the scale.**

> <font color='#b45309'>**Common mistake**</font> Treating a column with a few values as nominal. `star_rating` has five values and is ordinal, and `listed_year` has five values and is interval.

### <font color='purple'>Quiz 2</font>

**Question:** A column has 120 different values in 120 rows. Every value is 7 characters long and has no spaces. What is it most likely to be?

**Options:**
- A) Free text
- B) A category
- C) A ratio-scale measurement
- D) An identifier

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: free text varies in length and contains spaces, like `seller_note`.
- **B)** Wrong: a category repeats a few values many times, so its unique count is small.
- **C)** Wrong: a measurement repeats values, so it would not be unique on every row.
- **D)** Correct: one fixed length, no spaces and a different value on every row is a name tag, like `listing_id`.

---

## <font color='blue'>Topic 3: Match the Summary to the Scale</font> `28 min`

> <font color='purple'>**We know each column's scale. Which summary number is honest for each one?**</font>

In Aggregation and GROUP BY, `AVG`, `COUNT`, `MIN` and `MAX` all ran on any column you gave them. Python's `sum` and `/` do the same, whether the result means something or not. Each scale allows some summaries: the **most common value** for names, the **middle value** (the median) once there is an order, the **average** once steps are equal, and **ratios** once zero means none.

### <font color='green'>Example: names have a most common value, not an average</font>

> <font color='purple'>**Which category is the most common, and what happens if we average the pincodes?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect kurta with 30 listings, and a pincode average that is not one of the eight pincodes in the sheet.

```python
from collections import Counter
print(Counter(r["category"] for r in rows).most_common(1))
pins = list(int(r["warehouse_pincode"]) for r in rows)
print(round(sum(pins) / len(pins), 1))
```

**Output**

```
[('kurta', 30)]
465409.3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 1 to 2** `Counter(...).most_common(1)` counts each category and returns the biggest as a pair: the name and its count.
- **Lines 3 to 4** turn the pincodes into numbers and average them, which runs without any error.

> <font color='green'>**Result**</font> The most common category is **kurta** with **30** listings. The average pincode is **465409.3**, which names no warehouse in the sheet. **A nominal column has a most common value, not an average.**

### <font color='green'>Extending it: ordered values have a middle value</font>

> <font color='purple'>**What is the middle star rating, and how does it compare with the average?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 4 and 4 from positions 59 and 60 of the sorted list, since 120 is even. The average will be a decimal such as 3.65.

```python
from collections import Counter
ratings = sorted(int(r["star_rating"]) for r in rows)
print(ratings[59], ratings[60], Counter(ratings)[4])
print(round(sum(ratings) / len(ratings), 2))
```

**Output**

```
4 4 55
3.65
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** the 120 ratings, sorted from lowest to highest.
- **Line 3** with 120 values the middle sits between positions 59 and 60 (counting from 0), and `Counter(ratings)[4]` is the number of 4-star listings.
- **Line 4** the average of the ratings, rounded to two decimals.

> <font color='green'>**Result**</font> The middle rating is **4**, and **55** listings have 4 stars. The average of **3.65** treats a step from 1 to 2 stars as equal to a step from 4 to 5, which an ordinal scale does not promise. For ordinal data, report the middle value and the count at each level.

### <font color='green'>Extending it: equal steps allow an average, but not "twice"</font>

> <font color='purple'>**What is the average shelf temperature, and is a 30 °C shelf really twice as warm as a 15 °C shelf?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect an average near 23 °C. The second line converts both shelves to °F with the formula in the formula box.

```python
temps = list(int(r["storage_temp_c"]) for r in rows)
print(round(sum(temps) / len(temps), 1))
print(30 * 9 / 5 + 32, 15 * 9 / 5 + 32, round(86 / 59, 2))
```

**Output**

```
23.1
86.0 59.0 1.46
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** the 120 shelf temperatures as numbers, and **Line 2** their average, rounded to one decimal.
- **Line 3** converts 30 °C and 15 °C to °F, then divides the two results.

> <font color='green'>**Result**</font> The average of **23.1** °C is valid, because the steps are equal. The 30 °C shelf is **86** °F and the 15 °C shelf is **59** °F, so "twice" becomes **1.46**. A ratio claim that changes with the unit is not valid on an interval scale.

### <font color='green'>Extending it: with a true zero, totals and "twice" are safe</font>

> <font color='purple'>**What is the total stock and its average, and does "twice the price" hold in rupees and in paise?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect a total near 7,000 units and 2.0 on both lines. One rupee is 100 paise.

```python
stock = list(int(r["stock_units"]) for r in rows)
print(sum(stock), round(sum(stock) / len(stock), 1))
print(1200 / 600, 120000 / 60000)
```

**Output**

```
7023 58.5
2.0 2.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** the total stock, then the average stock rounded to one decimal.
- **Line 3** ₹1,200 over ₹600, then the same prices in paise (120,000 over 60,000).

> <font color='green'>**Result**</font> Total stock is **7023** units and the average is **58.5**. Twice the price is **2.0** in rupees and in paise. With a true zero, the ratio does not change when the unit changes.

<p align="center"><img src="images/03_summary_fits_the_scale.png" alt="Three panels: bars of category counts with kurta highest at 30; a number line of the eight pincodes with the average 465,409.3 falling between them; bars of 15 and 30 degrees Celsius next to 59 and 86 degrees Fahrenheit, giving a ratio of 2.00 in Celsius and 1.46 in Fahrenheit" width="900"></p>

| Scale | Valid summaries | Not valid |
|:--|:--|:--|
| Nominal | count, most common value | average, middle value |
| Ordinal | the above, plus the middle value | average (assumes equal steps), "twice as good" |
| Interval | the above, plus average and differences | ratios such as "twice as warm" |
| Ratio | all of the above, plus totals and ratios | none |

> <font color='#b45309'>**Common mistake**</font> Computing an average just because Python or `AVG` allows it. The code runs on every column, so the scale has to be checked by us.

### <font color='purple'>Quiz 3</font>

**Question:** Which statement about `star_rating` (1 to 5 stars, ordinal) is valid?

**Options:**
- A) The middle rating is 4, and 55 listings have 4 stars
- B) The average is 3.65, so a 4-star listing is exactly 10% better than average
- C) A 4-star listing is twice as good as a 2-star listing
- D) The step from 1 to 2 stars always equals the step from 4 to 5 stars

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the middle value and the count at each level need only an order.
- **B)** Wrong: "10% better" is a ratio claim, and ratings have no true zero or equal steps.
- **C)** Wrong: "twice as good" needs a ratio scale, and ratings are ordinal.
- **D)** Wrong: an ordinal scale does not promise equal steps.

---

## <font color='blue'>Topic 4: Catch Charts That Tell the Wrong Story</font> `24 min`

> <font color='purple'>**A chart is a summary the eye reads at once. What goes wrong when the chart does not suit the column?**</font>

The charts in this topic are drawn by the mentor; you do not plot anything yet. In Aggregation and GROUP BY you got one number per group, and a chart draws those numbers. A **line** joins one point to the next, so it says the points come in an order and that the steps between them matter. A column of names cannot say that.

### <font color='green'>Example: a line through category counts</font>

> <font color='purple'>**What do the six category counts look like in two different orders?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect the same six numbers printed in two orders. A line through each order will look different.

```python
from collections import Counter
counts = Counter(r["category"] for r in rows)
print(list(counts[c] for c in sorted(counts)))
print(list(n for name, n in counts.most_common()))
```

**Output**

```
[13, 20, 18, 30, 15, 24]
[30, 24, 20, 18, 15, 13]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** counts the listings in each category.
- **Line 3** lists the counts with the categories in alphabetical order.
- **Line 4** lists the same counts from most to fewest.

> <font color='green'>**Result**</font> The same six numbers give **[13, 20, 18, 30, 15, 24]** in one order and **[30, 24, 20, 18, 15, 13]** in the other. A line through the second looks like a smooth fall, but the fall is only the order we chose, because category names have no order. **A line chart on a nominal column invents a trend.**

<p align="center"><img src="images/04_line_through_categories.png" alt="Two line charts of the same six category counts: alphabetical order zigzags between 13 and 30, and order from most to fewest falls smoothly from 30 to 13" width="900"></p>

### <font color='green'>Extending it: a pincode as a number axis</font>

> <font color='purple'>**If we put the pincode on a number axis, how far apart do neighbouring pincodes look?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect 7 gaps for 8 pincodes, from 11,000 up to 270,000. Those gaps are digit differences, not distances or amounts.

```python
codes = sorted(set(int(r["warehouse_pincode"]) for r in rows))
gaps = []
for i in range(1, len(codes)):
    gaps.append(codes[i] - codes[i - 1])
print(gaps)
```

**Output**

```
[270000, 20000, 11000, 89000, 60000, 40000, 100000]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** the 8 different pincodes as numbers, in sorted order.
- **Lines 2 to 4** compute the gap between each pincode and the one before it.
- **Line 5** prints the 7 gaps.

> <font color='green'>**Result**</font> The gaps run from **11,000** to **270,000**, so a number axis spaces the bars by them. Those gaps mean nothing for a label. Draw each pincode as an equal-width bar with its label, so no distance is implied.

<p align="center"><img src="images/05_pincode_as_axis_or_label.png" alt="Top chart: bars for 8 pincodes placed at their numeric values, three of them squeezed close together near 400000 and one far to the left at 110001. Bottom chart: the same 8 counts as equal-width labelled bars" width="900"></p>

> <font color='#b45309'>**Common mistake**</font> Choosing the chart before the scale. Ask the three questions first, then pick a chart: bars for labels, a line only where the order matters, such as `listed_year`.

### <font color='purple'>Quiz 4</font>

**Question:** Which chart choice misleads for the `colour` column (8 colours, nominal)?

**Options:**
- A) A bar chart of listings per colour
- B) A table of listings per colour
- C) A line chart joining the colour counts in alphabetical order
- D) Horizontal bars sorted from most to fewest listings

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: separate bars treat each colour as its own label, which suits a nominal column.
- **B)** Wrong: a table shows the counts and implies no order.
- **C)** Correct: the line joins colours that have no order, so the slope between two colours is made up.
- **D)** Wrong: sorting only helps reading, and the bars stay separate.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The analyst's summary went wrong in four places: an average of labels, a ratio claim on an interval column, an identifier treated as a category, and a line through names.

> <font color='purple'>**1. How do we tell what each column really is?**</font>

The three questions (Topic 1) give the scale: nominal, ordinal, interval or ratio. The unique count (Topic 2) sorts the columns into identifier, free text, labels and measurements, and `listing_id` with 120 of 120 unique is a name tag, never a category.

> <font color='purple'>**2. Which summary and which chart tell the truth for three of the columns?**</font>

```python
from collections import Counter
stock = list(int(r["stock_units"]) for r in rows)
ratings = sorted(int(r["star_rating"]) for r in rows)
print(round(sum(stock) / len(stock), 1), ratings[59])
print(Counter(r["category"] for r in rows).most_common(1))
```

**Output**

```
58.5 4
[('kurta', 30)]
```

#### <font color='#c2410c'>Code Explanation</font>

- **Lines 2 and 4** `stock_units` is ratio, so its average is valid (Topic 3).
- **Lines 3 and 4** `star_rating` is ordinal, so we take the middle value, the item at position 59 of the sorted list (Topic 3).
- **Line 5** `category` is nominal, so we take the most common value (Topic 3), and its chart is a bar chart (Topic 4).

<p align="center"><img src="images/06_columns_by_kind.png" alt="Boxes grouping the 11 columns by kind: identifier listing_id; free text seller_note; nominal category, colour, warehouse_pincode; ordinal quality_grade, star_rating; interval storage_temp_c, listed_year; ratio price_rupees, stock_units" width="900"></p>

### <font color='green'>Outcome</font>

| | Careless version | Careful version |
|:--|:-:|:-:|
| Typical warehouse | Average pincode 465409.3 | Most common pincode: 411001, with 19 listings |
| 30 °C shelf against 15 °C shelf | "Twice as warm" | 15 °C apart; 86 °F against 59 °F is 1.46 |
| `listing_id` | Read as a category | An identifier: 120 unique values in 120 rows |
| Category counts | A line that falls smoothly | Separate bars, sorted from most to fewest |

> <font color='green'>**Therefore,**</font> Find the scale with three questions: order, equal steps, and a true zero. Use the unique count to set identifiers and free text aside. Then pick the summary the scale allows, and draw it in a chart that does not imply an order or a distance the data lacks.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: **No**, because a pincode is a label for a place, so the honest summary is the most common value.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Classify a variable by measurement scale as nominal, ordinal, interval or ratio | Ask: can it be ordered, are the steps equal, does zero mean none |
| Compute per-column unique counts to separate identifiers, categories and free text | `len(set(values))` against the rows: all unique means identifier or text, a handful means labels |
| Explain why a column's data type decides which summary statistic is valid | Most common value for names, middle value for ordered, average for equal steps, ratios only with a true zero |
| Explain why a chart that does not suit the data type misleads, with one example | A line through category names invents a trend, because the names have no order |
| **Practical value** | Before summarising any sheet, from a canteen menu to a sales file, check what each column really is, so no average or chart claims something the data cannot support |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
