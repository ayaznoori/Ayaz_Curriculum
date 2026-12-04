# <font color='#1d4ed8'>Lecture Script: Counting and Combinatorics</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Multiply choices | Apply the multiplication principle to count the outcomes of a sequence of choices | 32 |
| 2 | Permutations and combinations | Compute the number of outcomes using permutations and combinations | 32 |
| 3 | Feature subset explosion | Explain why the number of combinations grows too fast to try every one, using feature subsets as the example | 28 |
| 4 | Seller A outfit counts | | 18 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Professor-paced masterclass; **Google Colab** for `math.comb`.

---

## <font color='blue'>Scenario</font>

**Lenskart-style** frames Seller A's catalogue tests: **3** lens coatings, **4** frame colours, and **8** optional tags for a bundle.

> <font color="red">**🎯 Instructor Note**</font> Lenskart is only the setting; counts are invented.

---

## <font color='blue'>Problem Statement</font>

An intern tried every subset of **20** product tags in a loop and Colab timed out. She also treated order of picks as important when rules said it was not.

> <font color='purple'>**How do multiplication, permutations, combinations, and subset math stop brute-force searches?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Pick **3** tags from **8** without order: permutations or combinations?" Give learners 30 seconds to respond in chat.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, `math.perm`, `math.comb`, plain Python integers.

---

## <font color='blue'>How: Walking Through Bundle Choices</font>

```mermaid
flowchart LR
    A["Topic 1<br>Multiply"] --> B["Topic 2<br>nPr nCr"]
    B --> C["Topic 3<br>2^n subsets"]
    C --> D["Topic 4<br>SHOP-A menu"]
    D --> E["Closing"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Multiply Choices</font> `32 min`

```python
open("data/combinatorics_notes.txt").readline()
coatings = 3
colours = 4
print(coatings * colours)
```

**Output**

```
12
```

#### <font color='#c2410c'>Code Explanation</font>

- Multiply independent choices: **12** coating–colour pairs.

### <font color='purple'>Quiz 1</font>

**Question:** Three meals × four drinks counts how many combos?

**Options:**
- A) 7
- B) 12
- C) 1
- D) 43

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: do not add choices.
- **B)** Correct: 3×4=12.
- **C)** Wrong: more than one meal.
- **D)** Wrong: not exponential yet.

---

## <font color='blue'>Topic 2: Permutations and Combinations</font> `32 min`

```python
import math
print(math.perm(8, 3), math.comb(8, 3))
```

**Output**

```
336 56
```

### <font color='purple'>Quiz 2</font>

**Question:** Order matters for shop window display of three tags. Use what?

**Options:**
- A) perm
- B) comb
- C) len only
- D) random shuffle text

**Correct Answer:** A

**Explanation:**
- **A)** Correct: permutations count order.
- **B)** Wrong: combinations ignore order.
- **C)** Wrong: need formula.
- **D)** Wrong: not a count.

---

## <font color='blue'>Topic 3: Feature Subset Explosion</font> `28 min`

```python
tags = 20
print(2 ** tags)
```

**Output**

```
1048576
```

### <font color='purple'>Quiz 3</font>

**Question:** Why not brute-force every subset of 20 tags?

**Options:**
- A) 2^20 exceeds a million paths
- B) Python cannot multiply
- C) Tags are always five only
- D) Combinations equal zero

**Correct Answer:** A

**Explanation:**
- **A)** Correct: exponential growth.
- **B)** Wrong: Python handles big ints.
- **C)** Wrong: example uses 20.
- **D)** Wrong: combinations positive.

---

## <font color='blue'>Topic 4: Seller A Outfit Counts</font> `18 min`

```python
print(3 * 4 * 2)
```

**Output**

```
24
```

### <font color='purple'>Quiz 4</font>

**Question:** `math.comb(8, 3)` counts what?

**Options:**
- A) Unordered triples from eight tags
- B) All permutations of eight
- C) Sum of tags
- D) Weeks in a year

**Correct Answer:** A

**Explanation:**
- **A)** Correct: combination definition.
- **B)** Wrong: use perm for order.
- **C)** Wrong: not addition.
- **D)** Wrong: unrelated.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='green'>**Therefore,**</font> Multiply independent steps, pick perm vs comb by whether order matters, and treat feature subsets as **2^n** before looping.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Apply the multiplication principle to count the outcomes of a sequence of choices | Multiply sizes of independent menus |
| Compute the number of outcomes using permutations and combinations | `math.perm` vs `math.comb` |
| Explain why the number of combinations grows too fast to try every one, using feature subsets as the example | **2^20** subsets beat brute force |
| **Practical value** | Seller A bundle tests stay feasible |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
