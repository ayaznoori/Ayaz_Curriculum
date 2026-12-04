# <font color='#1d4ed8'>Lecture Script: NumPy Arrays and Vectorisation</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Import NumPy and build arrays | Apply import, from-import and alias forms to use a module's contents<br>Construct a NumPy array from a Python list or nested list | 28 |
| 2 | Same-shape arithmetic | Apply elementwise arithmetic between two arrays of the same shape | 26 |
| 3 | Replace a loop with vectors | Refactor a loop over a Python list into a vectorised array expression | 30 |
| 4 | Slice and broadcast | Extract elements from a one-dimensional array using indexing, slicing and a step<br>Predict whether two array shapes broadcast, naming the resulting shape | 26 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 contrasts a Python loop with `arr * 1.08`; Topic 4 ends with a `3×1` plus `1×4` broadcast sketch.
> Upload `data/seller_a_daily_units.csv` to Colab for charts; cells below use short in-memory samples.

---

## <font color='blue'>Scenario</font>

An **Ajio-style** fashion desk tracks Seller A's **SHOP-A** daily unit counts. **`data/seller_a_daily_units.csv`** holds **120** invented rows: `day_id`, `shop_code`, `order_date`, `units_sold`.

> <font color="red">**🎯 Instructor Note**</font> Ajio is only the setting. Colab notebook cells run the code below; error traces show `File "<cell>"`, line N.

---

## <font color='blue'>Problem Statement</font>

Seller A's intern summed units with a loop in three cells. She changed the fee percent in cell two but left cell three on the old list, so the slide showed **412** units boosted while the chart still used **380**. She also tried `units + fee` when `units` was a list and `fee` was an array, and Colab raised a shape error.

> <font color='purple'>**How do we import NumPy, store SHOP-A counts in arrays, replace the loop with vector steps, and predict broadcast shapes?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For twelve daily counts, is `counts * 1.08` faster than a Python loop?" Options: **loop**, **vector**, **same**. Give learners 30 seconds to respond in chat. Reveal in Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **NumPy**. Upload **`data/seller_a_daily_units.csv`** for mentors and charts.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `import numpy as np`, `np.array` | Load NumPy and pack lists into arrays |
| 2 | `+`, `-`, `*` on matching shapes | Combine arrays element by element |
| 3 | loop versus `* 1.08` | One expression updates every element |
| 4 | slice `[start:stop:step]`, `.shape`, broadcast rules | Pick ranges and align shapes |

---

## <font color='blue'>How: Walking Through SHOP-A Daily Units</font>

```mermaid
flowchart LR
    A["Topic 1<br>Import and<br>build"] --> B["Topic 2<br>Elementwise<br>math"]
    B --> C["Topic 3<br>Loop to<br>vector"]
    C --> D["Topic 4<br>Slice and<br>broadcast"]
    D --> E["Closing<br>One fee<br>percent"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Import NumPy and Build Arrays</font> `28 min`

> <font color='purple'>**You used lists for product codes in Lists and String Handling. Why import NumPy for 120 unit counts?**</font>

### <font color='green'>Example: import and alias</font>

```python
import numpy as np
from math import sqrt
units_list = [22, 31, 18, 27]
units_arr = np.array(units_list)
print(sqrt(16), units_arr.dtype, units_arr.shape)
```

**Output**

```
4.0 int64 (4,)
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 loads NumPy as `np` while still importing `sqrt` from `math`.
- Line 3 wraps the Python list as a one-dimensional array.
- Line 4 prints a scalar root, the storage dtype, and the `(4,)` shape.

### <font color='green'>Extending it: nested list to 2-D array</font>

```python
```python
block = [[12, 15], [20, 18], [14, 16]]
grid = np.array(block)
print(grid.shape, grid[1, 0])
```
**Output**

```
(3, 2) 20
```

<p align="center"><img src="images/01_servings_by_meal.png" alt="Line chart of sample Seller A daily units for Ajio-style desk" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** What does `import numpy as np` do?

**Options:**
- A) Installs Colab on your phone
- B) Loads NumPy under the short name `np`
- C) Converts every list to pandas
- D) Deletes Python lists from memory

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: import does not install packages.
- **B)** Correct: `as np` is an alias for the module.
- **C)** Wrong: pandas is a separate library.
- **D)** Wrong: lists still exist.

---

## <font color='blue'>Topic 2: Same-Shape Arithmetic</font> `26 min`

> <font color='purple'>**How do we add a delivery fee to every count without `zip` in a loop?**</font>

### <font color='green'>Example: elementwise add</font>

```python
import numpy as np
units = np.array([10, 20, 30])
fee = np.array([2, 2, 2])
print(units + fee, units * fee)
```

**Output**

```
[12 22 32] [20 40 60]
```

#### <font color='#c2410c'>Code Explanation</font>

- Lines 2-3 build two one-dimensional arrays of length three.
- Line 4 adds and multiplies them elementwise in one step each.

### <font color='purple'>Quiz 2</font>

**Question:** `np.array([1,2]) + np.array([3,4])` returns what shape?

**Options:**
- A) `(2,)`
- B) `(4,)`
- C) `(2, 2)`
- D) Error always

**Correct Answer:** A

**Explanation:**
- **A)** Correct: same-length 1-D arrays stay length 2.
- **B)** Wrong: elements are not concatenated.
- **C)** Wrong: no second dimension appears.
- **D)** Wrong: matching shapes add fine.

---

## <font color='blue'>Topic 3: Replace a Loop with Vectors</font> `30 min`

> <font color='purple'>**Can one line apply an 8% platform fee to every unit count?**</font>

### <font color='green'>Example: loop then vector</font>

```python
import numpy as np
counts = [40, 35, 50]
boosted = []
for c in counts:
    boosted.append(round(c * 1.08))
arr = np.array(counts)
vector = np.round(arr * 1.08).astype(int)
print(boosted, vector.tolist())
```

**Output**

```
[43, 38, 54] [43, 38, 54]
```

<p align="center"><img src="images/05_broadcast_demo.png" alt="Seller A units before and after eight percent fee using vector multiply" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Why refactor the loop to `arr * 1.08`?

**Options:**
- A) One operator updates every element in C speed
- B) It removes the need for arrays
- C) It only works on strings
- D) Colab cannot run loops

**Correct Answer:** A

**Explanation:**
- **A)** Correct: vectorised ops run in compiled code.
- **B)** Wrong: you still need an array.
- **C)** Wrong: numeric arrays are required.
- **D)** Wrong: loops work but are slower at scale.

---

## <font color='blue'>Topic 4: Slice and Broadcast</font> `26 min`

> <font color='purple'>**How do we pick every second day and add a row of four fees?**</font>

### <font color='green'>Example: slice with step</font>

```python
import numpy as np
days = np.array([12, 14, 16, 18, 20, 22])
print(days[1:5:2], days[-1])
```

**Output**

```
[14 18] 22
```

### <font color='green'>Extending it: broadcast shapes</font>

```python
import numpy as np
col = np.array([[1], [2], [3]])
row = np.array([10, 20, 30, 40])
print((col + row).shape)
```

**Output**

```
(3, 4)
```

<p align="center"><img src="images/04_array_vs_list.png" alt="Seller A list versus NumPy array memory layout sketch" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** `col` shape `(3,1)` plus `row` shape `(1,4)` gives what result shape?

**Options:**
- A) `(3, 4)`
- B) `(4, 3)`
- C) `(3, 1)`
- D) Cannot broadcast

**Correct Answer:** A

**Explanation:**
- **A)** Correct: lengths 3 and 4 align to `3×4`.
- **B)** Wrong: row/column order is not swapped.
- **C)** Wrong: the row dimension expands.
- **D)** Wrong: 1-sized axes broadcast.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='green'>**Therefore,**</font> Seller A should keep units in `np.array`, use elementwise math for fees, and read `.shape` before adding a column to a row.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **vector**.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Apply import, from-import and alias forms to use a module's contents | `import numpy as np` and `from math import sqrt` coexist in one notebook |
| Construct a NumPy array from a Python list or nested list | Lists and nested lists become `ndarray` with `.shape` |
| Apply elementwise arithmetic between two arrays of the same shape | `+` and `*` work position by position |
| Refactor a loop over a Python list into a vectorised array expression | `arr * 1.08` replaces append-in-loop |
| Extract elements from a one-dimensional array using indexing, slicing and a step | `[1:5:2]` and `-1` pick elements |
| Predict whether two array shapes broadcast, naming the resulting shape | `(3,1) + (1,4)` becomes `(3,4)` |
| **Practical value** | One Colab cell updates every SHOP-A day when the fee percent changes |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.