# <font color='#1d4ed8'>Lecture Script: NumPy Arrays and Vectorisation</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Import NumPy and build arrays | Apply import, from-import and alias forms to use a module's contents<br>Construct a NumPy array from a Python list or nested list | 30 |
| 2 | Subtract week totals and drop the loop | Apply elementwise arithmetic between two arrays of the same shape<br>Refactor a loop over a Python list into a vectorised array expression | 32 |
| 3 | Slice and step daily units | Extract elements from a one-dimensional array using indexing, slicing and a step | 28 |
| 4 | Predict broadcast shapes | Predict whether two array shapes broadcast, naming the resulting shape | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 contrasts loop and vector side by side; Topic 4 asks learners to say shapes aloud before every run.
> Upload `data/shop_a_daily_units.csv` to Colab; cells below use short in-memory lists.

---

## <font color='blue'>Scenario</font>

A **Dunzo-style** quick-commerce desk dispatches **Seller A** inventory from **SHOP-A** across city zones. Meera tracks daily units before a five-day festival bonus lands on every zone at once.

| Piece | Count or role | Why it matters today |
|:--|:--|:--|
| **Daily unit file** | **120** rows in `data/shop_a_daily_units.csv` | One row per day with `units_sold` and `city_zone` |
| **Analyst Meera** | Owns the Colab notebook | She must change every day in one cell, not five loop indices |
| **Dispatch screen** | Reads summed units | A one-index typo shows **44** on day five while the warehouse packed **45** |
| **Manager** | Pauses the promo | Mismatched totals block Seller A until arrays replace duplicate loops |

The CSV is invented for teaching. Topic cells use a five-day sample list; the file backs charts and mentor row checks.

> <font color="red">**🎯 Instructor Note**</font> Dunzo is only the setting; do not claim it uses this file. Treat **today** in chat as **18 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Meera kept five daily unit counts in a Python list. She wrote a loop to add a five-unit festival bonus, then duplicated the loop in a second notebook cell with a typo in the last index. The dispatch screen showed 27 units on day one but 44 on day five, while the warehouse packed for 45. The manager paused Seller A's promo until someone could update every day in one step.

> <font color='purple'>**How do import, arrays, vector steps, slices, and broadcast rules let Seller A change every day in one Colab cell without mismatched totals?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "To add five to every list item, is a Python loop faster to maintain than `arr + 5`? Options: **loop**, **vector**, **same**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **NumPy** and uploaded `data/shop_a_daily_units.csv`. Last session you closed SQL CASE and NULL work; today you move the same careful "predict before run" habit to numeric arrays in Python.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `import`, `from … import`, alias `as`, `np.array` | Load NumPy and pack lists into arrays |
| 2 | `-`, `+` on matching shapes, compare to a `for` loop | Same-shape math without hand loops |
| 3 | `[i]`, `[start:stop]`, `[::step]` | Read one day, a window, or every second day |
| 4 | `.shape`, broadcast with row and column vectors | Say the output shape before adding |

---

## <font color='blue'>How: Walking Through Seller A's Five-Day Bonus</font>

```mermaid
flowchart LR
    A["Topic 1<br>Import and<br>build"] --> B["Topic 2<br>Subtract and<br>vectorise"]
    B --> C["Topic 3<br>Slice and<br>step"]
    C --> D["Topic 4<br>Broadcast<br>shapes"]
    D --> E["Closing<br>One bonus<br>cell"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Import NumPy and Build Arrays</font> `30 min`

> <font color='purple'>**You already store counts in lists from Lists and String Handling. Why import NumPy before a promo week?**</font>

Last session you stored counts in Python lists and stepped through them with loops. NumPy turns those same numbers into an **array**: one typed block where `.shape` tells Meera how many days sit in the row before she adds a festival bonus. Importing once in Colab loads that toolkit for every cell in the promo notebook.

### <font color='green'>Example: alias and first array</font>

> <font color='purple'>**What type and shape does `nparr` return?**</font>

`nparr(...)` wraps the list and returns an **ndarray**; **shape** counts slots along each axis and **dtype** names the stored number type.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `ndarray`, shape `(5,)`, dtype `int64`.

```python
import numpy as np
from numpy import array as nparr
units_list = [22, 31, 28, 35, 40]
units = nparr(units_list)
print(type(units).__name__, units.shape, units.dtype)
```

**Output**

```
ndarray (5,) int64
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 imports the module under the usual `np` alias.
- Line 2 shows a from-import with a shorter alias for one function.
- Line 4 wraps the existing Python list without changing the numbers.

> <font color='green'>**Result**</font> The list becomes one typed block with shape metadata.

<p align="center"><img src="images/01_first_ten_unit_bars.png" alt="Bar chart of first ten daily unit counts for Seller A" width="900"></p>

### <font color='green'>Extending it: nested list to array</font>

> <font color='purple'>**What shape appears for a 3 by 2 table of zone counts?**</font>

```python
zone_grid = np.array([[10, 12], [8, 9], [11, 13]])
print(zone_grid.shape)
```

**Output**

```
(3, 2)
```

> <font color='green'>**Result**</font> A nested list becomes a two-dimensional array with three rows and two columns.

### <font color='purple'>Quiz 1</font>

**Question:** Which line constructs a NumPy array from `units_list`?

**Options:**
- A) `list(units_list)`
- B) `nparr(units_list)`
- C) `units_list.shape`
- D) `print(units_list)`

**Correct Answer:** B

**Explanation:**
- **A)** `list` keeps a plain list.
- **B)** `nparr` wraps the list as an array.
- **C)** Lists do not have `.shape`.
- **D)** `print` only displays values.

---

## <font color='blue'>Topic 2: Subtract Week Totals and Drop the Loop</font> `32 min`

> <font color='purple'>**Two weeks of five-day totals sit in arrays. How do you see day-by-day lifts without typing five subtractions?**</font>

Meera already has **week_a** and **week_b** as five-number arrays from the same shop. **Elementwise** subtraction pairs day one with day one, day two with day two, and so on, so one line replaces five hand-typed minus signs. The dispatch desk can read lifts for every day without a loop that might skip an index.

### <font color='green'>Example: elementwise difference</font>

> <font color='purple'>**What are the first difference, last difference, and sum of differences?**</font>

The expression `week_a - week_b` builds a new array of the five day-by-day gaps; index **0** is the first day and **-1** is the last.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `2`, `2`, and total `6`.

```python
week_a = np.array([22, 31, 28, 35, 40])
week_b = np.array([20, 29, 30, 33, 38])
diff = week_a - week_b
print(diff[0], diff[-1], int(diff.sum()))
```

**Output**

```
2 2 6
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 3 subtracts matching positions because both arrays have shape `(5,)`.
- Line 4 reads the first and last slots, then sums every difference.

> <font color='green'>**Result**</font> Seller A sees uniform +2 lifts on the ends with total six units gained across the week.

<p align="center"><img src="images/02_thirty_day_unit_line.png" alt="Line chart of thirty daily unit counts for SHOP-A" width="900"></p>

### <font color='green'>Extending it: loop versus vector bonus</font>

> <font color='purple'>**Does the vector line match the loop's first and last bonus values?**</font>

```python
bonus = []
for v in units_list:
    bonus.append(v + 5)
arr_bonus = np.array(units_list) + 5
print(bonus[0], arr_bonus[0], arr_bonus[-1])
```

**Output**

```
27 27 45
```

> <font color='green'>**Result**</font> One expression `+ 5` replaces the loop and lands on 27 and 45, fixing Meera's mismatched fifth day.

### <font color='purple'>Quiz 2</font>

**Question:** Why must `week_a` and `week_b` share the same shape before `week_a - week_b`?

**Options:**
- A) NumPy always returns strings
- B) SQL requires joins first
- C) Positions must pair one to one
- D) CSV files must be sorted

**Correct Answer:** C

**Explanation:**
- **A)** Subtraction returns numbers, not strings.
- **B)** SQL is unrelated inside this cell.
- **C)** Elementwise ops need matching positions.
- **D)** File order does not define array shape.

---

## <font color='blue'>Topic 3: Slice and Step Daily Units</font> `28 min`

> <font color='purple'>**The manager only wants the middle three days and every second day for a chart. Which slices do you publish?**</font>

Seller A's dispatch chart does not always need all five days on one slide. An **index** picks one slot, a **slice** takes a contiguous window with `start:stop`, and a **step** skips positions when the middle part of `[::2]` is left empty. Slicing reads from the same `units` array without copying cells into a second list by hand.

### <font color='green'>Example: index, slice, and step</font>

> <font color='purple'>**What values appear for day one, days two to four, and every second day?**</font>

`units[0]` reads the first festival day, `units[1:4]` keeps indices 1 through 3, and `units[::2]` walks the array in steps of two.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect `22`, `[31 28 35]`, and `[22 28 40]`.

```python
print(units[0], units[1:4], units[::2])
```

**Output**

```
22 [31 28 35] [22 28 40]
```

#### <font color='#c2410c'>Code Explanation</font>

- `units[0]` is the first day.
- `units[1:4]` stops before index 4.
- `units[::2]` takes every second element.

> <font color='green'>**Result**</font> Three views come from one array without copying cells by hand.

<p align="center"><img src="images/03_zone_row_counts.png" alt="Bar chart of row counts per city zone in the sample file" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Which slice returns every second element of `units`?

**Options:**
- A) `units[::2]`
- B) `units[2]`
- C) `units[:2]`
- D) `units.shape`

**Correct Answer:** A

**Explanation:**
- **A)** Step two walks every second slot.
- **B)** Index `2` is one element.
- **C)** `:2` is only the first two.
- **D)** `shape` reports size, not values.

---

## <font color='blue'>Topic 4: Predict Broadcast Shapes</font> `20 min`

> <font color='purple'>**Zone grid is 3 by 2. A row vector `[1, 2]` must add to every row. What shape prints?**</font>

Zone counts sit in a **3 by 2** grid, but the festival tweak is only two numbers that must apply to every row. **Broadcasting** repeats the shorter shape along the missing axis so addition lines up without rewriting three separate pairs. Meera names the output shape aloud before she runs the cell so the dispatch screen never sees a ragged grid.

### <font color='green'>Example: broadcast add</font>

> <font color='purple'>**Name both output shapes before running.**</font>

NumPy stretches `adjust` across the three zone rows before it adds; the printed `.shape` should still read **(3, 2)** when the rules match.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Both lines should print `(3, 2)`.

```python
zones = np.array([[10, 12], [8, 9], [11, 13]])
adjust = np.array([1, 2])
print((zones + adjust).shape)
print((zones[:, 0:1] + adjust.reshape(1, 2)).shape)
```

**Output**

```
(3, 2)
(3, 2)
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 3 stretches the length-two vector across three rows.
- Line 4 keeps a column slice and reshapes the adjust vector to `(1, 2)` before add.

> <font color='green'>**Result**</font> Learners can predict `(3, 2)` once they see which axis repeats.

<p align="center"><img src="images/04_units_histogram.png" alt="Histogram of daily units across one hundred twenty days" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** `(3, 2)` plus `(1, 2)` broadcasts to which shape?

**Options:**
- A) `(2, 3)`
- B) `(6,)`
- C) `(3, 6)`
- D) `(3, 2)`

**Correct Answer:** D

**Explanation:**
- **A)** Rows and columns do not swap.
- **B)** Broadcast does not flatten to six.
- **C)** Columns do not triple.
- **D)** The row vector repeats across three rows.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Can Meera ship one bonus cell for every day?**</font>

Yes. Arrays carry shape, subtraction and `+ 5` run without a hand loop, slices pick windows, and broadcast rules keep zone grids aligned.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **vector**.

```python
ten = np.array(units_list * 2)
print(round(float(ten.mean()), 1))
```

**Output**

```
31.2
```

#### <font color='#c2410c'>Code Explanation</font>

- Doubles the five-day list in one array and reports the mean for the slide footer.

### <font color='green'>Outcome</font>

| | Lists with loops | NumPy vectors |
|:--|:-:|:-:|
| One change updates every day | Easy to miss one index | One `+ 5` line |
| Shape visible before run | No | `.shape` prints first |

> <font color='green'>**Therefore,**</font> Seller A should store promo-week units in `np.array`, refactor bonuses to vector steps, and name broadcast shapes before adding zone adjustments.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Apply import, from-import and alias forms to use a module's contents | `import numpy as np` and `from numpy import array as nparr` both load the toolkit. |
| Construct a NumPy array from a Python list or nested list | Lists and nested lists become `ndarray` values with `.shape`. |
| Apply elementwise arithmetic between two arrays of the same shape | `week_a - week_b` pairs positions without a loop. |
| Refactor a loop over a Python list into a vectorised array expression | `np.array(units_list) + 5` replaces the append loop. |
| Extract elements from a one-dimensional array using indexing, slicing and a step | `[0]`, `[1:4]`, and `[::2]` pick one day, a window, or alternating days. |
| Predict whether two array shapes broadcast, naming the resulting shape | `(3, 2)` with `(1, 2)` repeats rows to stay `(3, 2)`. |
| **Practical value** | Dispatch desks can refresh every city zone in one Colab run before the promo goes live. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.