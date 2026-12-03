# <font color='#1d4ed8'>Lecture Script: NumPy Foundations: Arrays and Vectorised Operations</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | List versus array | Explain what a NumPy array is and how it differs from a list | 30 |
| 2 | Build from mess counts | Create and index arrays | 28 |
| 3 | Vectorise and broadcast | Apply vectorised operations and broadcasting for fast computation | 32 |
| 4 | Mean servings metric | Compute a metric across an array efficiently | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on `+ 10` and `* 1.05`; Topic 4 closes with mean and count above 170.

---
## <font color='blue'>Scenario</font>

The IIT north hostel mess logs **120** daily serving counts in `data/hostel_mess_counts.csv`.

Topic cells work on short arrays in memory; the CSV is for mentors and charts.

> <font color="red">**🎯 Instructor Note**</font> Mess counts are invented for teaching. Upload `data/` to Colab; arrays in cells use small samples.

---

## <font color='blue'>Problem Statement</font>

Volunteer Meera summed 120 lunch counts with a Python loop in three notebook cells. She changed block B in cell two but forgot cell three still used the old list. The warden printed 4,200 plates while the kitchen prepared 4,600.

> <font color='purple'>**How do you store mess counts in NumPy arrays, update them in one vector step, and read one mean metric?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For 120 servings, is adding 10 faster with a loop over each list item or with `arr + 10`? Options: **loop**, **vector**, **both same**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **NumPy** and uploaded **`data/hostel_mess_counts.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | np.array, shape, dtype | One typed block of numbers |
| 2 | index, slice | Pick rows like list indexing |
| 3 | +, *, broadcasting | Apply one rule to every element |
| 4 | mean, boolean mask | Summarise many numbers at once |

---
## <font color='blue'>How: Walking Through the Hostel Mess Counter</font>

```mermaid
flowchart LR
    A["Topic 1<br>List versus array"] --> B["Topic 2<br>Build from mess counts"]
    B --> C["Topic 3<br>Vectorise and broadcast"]
    C --> D["Topic 4<br>Mean servings metric"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: List Versus Array</font> `30 min`

> <font color='purple'>**You stored names in lists last module. Why might 120 serving counts need a NumPy array instead?**</font>

### <font color='green'>Example: types and shape</font>

> <font color='purple'>**How does dtype differ from a plain list?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: `int int64` and shape `(5,)`.

```python
import numpy as np
servings_list = [140, 185, 160, 172, 198]
servings_arr = np.array(servings_list)
print(type(servings_list[-1]).__name__, type(servings_arr[-1]).__name__)
print(servings_arr.shape, servings_arr.dtype)
```

**Output**

```
int int64
(5,) int64
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 2 builds a Python list of five counts.
- Line 3 wraps the same numbers as a NumPy array.
- Line 5 `shape` is one dimension of length five.

> <font color='green'>**Result**</font> Elements stay integers but the array carries shape and dtype metadata.

<p align="center"><img src="images/01_servings_by_meal.png" alt="01 servings by meal.png" width="900"></p>

### <font color='green'>Extending it: slice two middles</font>

> <font color='purple'>**What two values sit at index 1 through 2?**</font>

```python
print(servings_arr[0], servings_arr[1:3])
```

**Output**

```
140 [185 160]
```

> <font color='green'>**Result**</font> Slicing returns a smaller array view for the lunch window.

### <font color='purple'>Quiz 1</font>

**Question:** What does `servings_arr.dtype` tell you?

**Options:**
- A) Row labels
- B) Element storage type
- C) CSV filename
- D) Chart title

**Correct Answer:** B

**Explanation:**
- **A)** dtype names the numeric storage type.
- **B)** Index holds labels in a Series later.
- **C)** Filenames live outside the array.
- **D)** Titles belong in plots.
## <font color='blue'>Topic 2: Build From Mess Counts</font> `28 min`

> <font color='purple'>**Can you turn a longer list of ten blocks into one array for vector work?**</font>

### <font color='green'>Example: ten-day array</font>

> <font color='purple'>**How long is the array built from ten counts?**</font>

```python
all_servings = np.array([140, 185, 160, 172, 198, 205, 190, 210, 188, 176])
print(len(all_servings), all_servings[2], all_servings[-1])
```

**Output**

```
10 160 176
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 packs ten integers.
- Line 2 `len` matches element count.
- Index 2 and -1 pick specific days.

> <font color='green'>**Result**</font> Ten counts sit in one contiguous array.

<p align="center"><img src="images/02_block_a_servings.png" alt="02 block a servings.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Which call returns the last serving count?

**Options:**
- A) all_servings[0]
- B) all_servings[-1]
- C) all_servings.shape
- D) len(all_servings) - 2 only

**Correct Answer:** B

**Explanation:**
- **A)** Negative index -1 is last element.
- **B)** Index 0 is first.
- **C)** shape is a tuple, not a value.
- **D)** len returns count, not last value.
## <font color='blue'>Topic 3: Vectorise and Broadcast</font> `32 min`

> <font color='purple'>**Meera added ten plates in a loop. How does `all_servings + 10` compare?**</font>

### <font color='green'>Example: add ten at once</font>

> <font color='purple'>**What are the first and last values after the bonus?**</font>

```python
bonus = all_servings + 10
print(bonus[0], bonus[-1], round(bonus.mean(), 1))
```

**Output**

```
150 186 192.4
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 adds scalar 10 to every element.
- Line 2 prints ends and mean.

> <font color='green'>**Result**</font> Every row gained ten servings without a Python loop.

<p align="center"><img src="images/05_broadcast_demo.png" alt="05 broadcast demo.png" width="900"></p>

### <font color='green'>Extending it: scale by 1.05</font>

> <font color='purple'>**What mean appears after five percent uplift?**</font>

```python
scaled = all_servings * 1.05
print(round(float(scaled[0]), 1), round(float(scaled.mean()), 1))
```

**Output**

```
147.0 191.5
```

> <font color='green'>**Result**</font> Multiplication broadcasts the same rate to every element.

<p align="center"><img src="images/04_array_vs_list.png" alt="04 array vs list.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Why is `arr + 10` called vectorised?

**Options:**
- A) It prints HTML
- B) One operator runs on every element
- C) It needs a CSV
- D) It deletes the array

**Correct Answer:** B

**Explanation:**
- **A)** Vectorised ops apply to all elements.
- **B)** No HTML involved.
- **C)** CSV is optional context.
- **D)** Array still exists after add.
## <font color='blue'>Topic 4: Mean Servings Metric</font> `20 min`

> <font color='purple'>**What one number summarises twelve dinner counts for the warden slide?**</font>

### <font color='green'>Example: mean and mask</font>

> <font color='purple'>**How many days cleared 170 servings?**</font>

```python
full = np.array([120, 132, 145, 150, 160, 158, 170, 180, 175, 190, 200, 210])
print("mean", round(float(full.mean()), 1))
print("above_170", int((full > 170).sum()))
```

**Output**

```
mean 165.8
above_170 5
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 2 `mean` aggregates twelve values.
- Line 3 boolean mask counts True entries.

> <font color='green'>**Result**</font> Mean 165.8 and five peak days answer the warden question.

<p align="center"><img src="images/06_daily_mean_servings.png" alt="06 daily mean servings.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Which expression counts elements above 170?

**Options:**
- A) `(full > 170).sum()`
- B) `full.mean()`
- C) `full.shape`
- D) `len(full) // 170`

**Correct Answer:** A

**Explanation:**
- **A)** Comparison then sum counts Trues.
- **B)** mean is average, not count.
- **C)** shape is dimensions.
- **D)** Integer division is unrelated.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Meera need one array and vector steps?**</font>

Yes. Arrays carried shape and dtype, `+ 10` updated every count, and mean plus mask gave the warden slide.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **vector**.

```python
print(round(float((all_servings + 10).mean()), 1))
```

**Output**

```
192.4
```

#### <font color='#c2410c'>Code Explanation</font>

- Adds ten in one expression then takes mean.

### <font color='green'>Outcome</font>

| | Per-cell loops | NumPy vector |
|:--|:-:|:-:|
| One change updates all rows | No | Yes |
| Single mean call | Harder | Yes |

> <font color='green'>**Therefore,**</font> Meera should keep counts in `np.array`, use broadcasting for bonuses, and report `mean` with masks.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain what a NumPy array is and how it differs from a list | Arrays add shape and dtype beyond plain lists. |
| Create and index arrays | Index and slice behave like lists on one dimension. |
| Apply vectorised operations and broadcasting for fast computation | `+` and `*` apply across elements in one step. |
| Compute a metric across an array efficiently | `mean` and `(full > 170).sum()` summarise fast. |
| **Practical value** | Mess and hostel dashboards can update every block in one Colab cell. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
