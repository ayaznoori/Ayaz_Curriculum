# <font color='#1d4ed8'>Lecture Script: Conditional Probability and Bayes Theorem</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-:|:-:|:-:|
| 1 | Complement and multiply | Compute the probability of an event and of its complement<br>Apply the multiplication rule to independent and dependent events | 30 |
| 2 | Read the two-way table | Compute a conditional probability from a two-way table | 32 |
| 3 | Update after a fail test | Apply Bayes' theorem to update a probability given a test result | 28 |
| 4 | Compare rules on the desk | Reinforce when events stay independent | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 builds the table on the board before the Bayes fraction in Topic 3.
> **Colab setup:** upload `data/quality_checks.csv` into a `data` folder; run each cell with the play button.

---

## <font color='blue'>Scenario</font>

A **Meesho-style** quality desk screens Seller A's **SHOP-A** returns. Each of **120** rows is one inspected parcel with `has_defect` and `quick_test_fail` flags in `data/quality_checks.csv`.

> <font color="red">**🎯 Instructor Note**</font> Meesho is framing only. Treat **today** as **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Seller A recalled parcels when the quick test failed. The desk assumed **85%** of failed tests meant a real defect. The file shows only **70.0%** of failed tests are truly defective because many good items also fail the quick screen.

> <font color='purple'>**How do complements, conditional counts, and Bayes' rule turn a scary fail signal into a fair recall decision?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "If **20** tests fail, how many are truly defective — closer to **14** or **6**?" Give learners 30 seconds to respond in chat. Reveal in Closing.

---

## <font color='blue'>What We Will Use</font>

In Descriptive Statistics you counted lists from `parcels.csv` in **Google Colab**. Today you read `quality_checks.csv` the same way and express probabilities as fractions of **120** rows.

| Rule | Formula |
|:--|:--|
| Complement | $P(A^c) = 1 - P(A)$ |
| Multiplication (independent) | $P(A \cap B) = P(A)P(B)$ |
| Conditional | $P(A|B) = \dfrac{P(A \cap B)}{P(B)}$ |
| Bayes | $P(A|B) = \dfrac{P(B|A)P(A)}{P(B)}$ |

---

## <font color='blue'>How: Walking Through the Recall Desk</font>

```mermaid
        flowchart LR
            A["Topic 1<br>Complement<br>and multiply"] --> B["Topic 2<br>Two-way<br>table"]
            B --> C["Topic 3<br>Bayes<br>update"]
            C --> D["Topic 4<br>Independent<br>vs dependent"]
            D --> E["Closing<br>Fair recall<br>threshold"]
            style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Complement and Multiply</font> `30 min`

> <font color='purple'>**If **18** of 120 items are defective, what is the chance the next pick is good?**</font>

### <font color='green'>Example: load the file</font>

```python
import csv
with open('data/quality_checks.csv', newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
n = len(rows)
print(n)
```

**Output**

```
120
```
#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** imports `csv` to read the quality file.
- **Lines 2-3** open `data/quality_checks.csv` and load all rows.
- **Line 4** prints **120** rows.

### <font color='green'>Example: defect and complement</font>

```python
defect = sum(int(r['has_defect']) for r in rows)
print(defect, 120 - defect)
```

**Output**

```
18 102
```

> <font color='green'>**Result**</font> $P(\text{defect}) = 18/120 = 0.15$ and $P(\text{good}) = 102/120$.

### <font color='green'>Extending it: independent weekend and rain promos</font>

Assume weekend shoppers (**35%**) and rain coupons (**40%**) are independent.

```python
weekend = 0.35
rain = 0.4
print(round(weekend * rain, 3))
```

**Output**

```
0.14
```

### <font color='green'>Extending it: dependent picks without replacement</font>

```python
picked = 0
remaining = 12
for _ in range(3):
    picked += 1
    p = picked / remaining
    remaining -= 1
print(round(picked/12, 3))
```

**Output**

```
0.25
```

### <font color='purple'>Quiz 1</font>

**Question:** If $P(A)=0.15$, what is $P(A^c)$?

**Options:**
- A) 0.15
- B) 0.30
- C) 0.85
- D) 1.15

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: that is $P(A)$, not the complement.
- **B)** Wrong: complements do not double the probability.
- **C)** Correct: $1 - 0.15 = 0.85$.
- **D)** Wrong: probabilities cannot exceed 1.

---

## <font color='blue'>Topic 2: Read the Two-Way Table</font> `32 min`

> <font color='purple'>**Among failed tests, what share are truly defective?**</font>

| | Test fail | Test pass | Row total |
|:--|:-:|:-:|:-:|
| Defective | 14 | 4 | 18 |
| Good | 6 | 96 | 102 |
| Column total | 20 | 100 | 120 |

<p align="center"><img src="images/02_two_way_fail_counts.png" alt="Bar chart four counts fail with defect 14 fail good 6 pass defect 4 pass good 96" width="900"></p>

### <font color='green'>Example: count fails</font>

```python
fail_n = sum(int(r['quick_test_fail']) for r in rows)
print(fail_n)
```

**Output**

```
20
```

### <font color='green'>Example: conditional probability</font>

```python
fail_defect = sum(1 for r in rows if int(r['has_defect']) and int(r['quick_test_fail']))
print(round(fail_defect / fail_n, 3))
```

**Output**

```
0.7
```

> <font color='green'>**Result**</font> $P(\text{defect}|\text{fail}) = 14/20 = 0.7$.

### <font color='purple'>Quiz 2</font>

**Question:** Which fraction is $P(\text{fail}|\text{defect})$?

**Options:**
- A) 14/120
- B) 14/18
- C) 20/102
- D) 6/20

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: that divides by all 120 rows.
- **B)** Correct: $14/18$ is fail among defectives.
- **C)** Wrong: the denominator must be the defect row, not goods.
- **D)** Wrong: that is $P(\text{good}|\text{fail})$.

---

## <font color='blue'>Topic 3: Update After a Fail Test</font> `28 min`

### <font color='green'>Example: Bayes calculation</font>

```python
p_d = defect / n
p_f_d = fail_defect / defect
p_f = fail_n / n
bayes = p_f_d * p_d / p_f
print(round(bayes, 3))
```

**Output**

```
0.7
```

<p align="center"><img src="images/03_bayes_update_bar.png" alt="Bar chart Seller A probability defect 0.15 vs defect given fail 0.7" width="900"></p>

> <font color='green'>**Result**</font> A fail test raises defect belief from **15.0%** to **70.0%**, not **85%**.

### <font color='purple'>Quiz 3</font>

**Question:** Bayes needs which trio?

**Options:**
- A) Prior, likelihood, marginal
- B) Mean, median, mode
- C) MIN, MAX, COUNT
- D) JOIN, GROUP BY, HAVING

**Correct Answer:** A

**Explanation:**
- **A)** Correct: Bayes needs prior, likelihood, and marginal $P(B)$.
- **B)** Wrong: mean, median, and mode describe centres, not updates.
- **C)** Wrong: aggregates are SQL tools, not probability rules.
- **D)** Wrong: JOIN combines tables; it is unrelated to Bayes.

---

## <font color='blue'>Topic 4: Compare Rules on the Desk</font> `20 min`

<p align="center"><img src="images/01_defect_vs_good_counts.png" alt="Bar chart Seller A defective 18 good 102 items of 120 checks" width="900"></p>

<p align="center"><img src="images/04_independent_vs_dependent.png" alt="Bar chart independent product 0.14 vs dependent first pick share 0.25" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Drawing three logos **without** replacement uses which rule?

**Options:**
- A) Multiply changing fractions each pick
- B) Always multiply the same $P(A)P(B)$
- C) Bayes only
- D) Complement only

**Correct Answer:** A

**Explanation:**
- **A)** Correct: without replacement, each pick changes the remaining pool.
- **B)** Wrong: independent trials keep the same $P(A)$ each time.
- **C)** Wrong: Bayes updates beliefs after evidence; it is not the pick rule.
- **D)** Wrong: complement applies to one event, not multi-pick sequences.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

### <font color='green'>Outcome</font>

| | Before | After |
|:--|:-:|:-:|
| Failed test story | "85% defective" | **0.7** of fails truly defective |
| Prior defect rate | Guess | **0.15** from file |
| Recall policy | Recall all fails | Tiered using **0.7** posterior |

> <font color='green'>**Therefore,**</font> Count complements, read conditional fractions from the table, then apply Bayes before Seller A recalls a full truck.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **14** truly defective fails.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Compute the probability of an event and of its complement | Use counts out of **120** |
| Apply the multiplication rule to independent and dependent events | Independent multiplies; without replacement changes each pick |
| Compute a conditional probability from a two-way table | Divide by the given row or column total |
| Apply Bayes' theorem to update a probability given a test result | **0.7** posterior after fail |
| **Practical value** | SHOP-A recalls match the file, not the panic headline |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now.
