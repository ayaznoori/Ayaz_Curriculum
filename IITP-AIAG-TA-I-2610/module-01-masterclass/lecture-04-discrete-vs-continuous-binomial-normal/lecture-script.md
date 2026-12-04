# <font color='#1d4ed8'>Lecture Script: Discrete vs Continuous, Binomial, Normal</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Discrete vs continuous | Classify a random variable as discrete or continuous | 26 |
| 2 | Binomial late stops | Compute a binomial probability for a stated number of successes | 32 |
| 3 | Normal lateness | Compute a normal probability by standardising to the z-scale | 32 |
| 4 | Empirical rule | Apply the empirical rule to estimate the proportion of values within k standard deviations | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 counts successes; Topic 3 draws the z line on the board.

---

## <font color='blue'>Scenario</font>

A **Swiggy-style** rider plan for Seller A **SHOP-A**: each trip has **12** planned stops; `late_stops` is discrete, `delivery_minutes` is continuous across **120** trips in **`data/seller_a_rider_trips.csv`** (invented).

> <font color="red">**🎯 Instructor Note**</font> Swiggy is framing only. **SciPy** in Colab. **Today** is **8 April 2026**.

---

## <font color='blue'>Problem Statement</font>

Ops assumed exactly two late stops per trip was "impossible" without counting. They also compared a 36-minute stop time to the 30-minute mean without converting to z, so they overreacted to normal rain delay.

> <font color='purple'>**When do we count discrete successes, when do we use the normal curve, and what share sits within one standard deviation?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Is late_stops discrete? **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with **SciPy** `binom` and `norm`. You updated defect odds in **Basics of Probability, Conditional & Bayes Theorem**; today those counts meet delivery times on a bell curve.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | column types | Count vs measure |
| 2 | `binom.pmf` | Exact k successes |
| 3 | z formula | Standardise x |
| 4 | 68% rule | ±1σ share |

---

## <font color='blue'>How: Walking Through Rider Trips</font>

```mermaid
flowchart LR
    A["Topic 1<br>Discrete vs<br>continuous"] --> B["Topic 2<br>Binomial<br>pmf"]
    B --> C["Topic 3<br>Normal<br>z"]
    C --> D["Topic 4<br>Empirical<br>rule"]
    D --> E["Closing<br>Calm<br>thresholds"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Discrete vs Continuous</font> `26 min`

> <font color='purple'>**Can late_stops be 2.5?**</font>

### <font color='green'>Example: classify columns</font>

```python
import pandas as pd
df = pd.read_csv("data/seller_a_rider_trips.csv")
print(df["late_stops"].dtype, df["mean_delivery_min"].dtype)
```

**Output**

```
int64 float64
```

### <font color='purple'>Quiz 1</font>

**Question:** `mean_delivery_min` is which type?

**Options:**
- A) Continuous
- B) Discrete count only
- C) Text label
- D) File path

**Correct Answer:** A

**Explanation:**
- **A)** Correct: minutes can take any fractional value.
- **B)** Wrong: counts are whole numbers.
- **C)** Wrong: dtype is float.
- **D)** Wrong: not a path.

---

## <font color='blue'>Topic 2: Binomial Late Stops</font> `32 min`

> <font color='purple'>**If each stop is late with 8% chance, what is P(exactly 2 late on 12)?**</font>

$$\boxed{P(X=k)=\binom{n}{k}p^{k}(1-p)^{n-k}}$$

### <font color='green'>Example: binom pmf</font>

```python
from scipy import stats
p, n, k = 0.08, 12, 2
print(round(stats.binom.pmf(k, n, p), 4))
```

**Output**

```
0.1835
```

<p align="center"><img src="images/01_binomial_pmf.png" alt="Bar chart of binomial probabilities for zero to four late stops" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Binomial counts are always?

**Options:**
- A) Whole numbers
- B) Any real number
- C) Negative only
- D) Text categories

**Correct Answer:** A

**Explanation:**
- **A)** Correct: successes are 0,1,2,...
- **B)** Wrong: that is continuous.
- **C)** Wrong: counts are non-negative.
- **D)** Wrong: not labels.

---

## <font color='blue'>Topic 3: Normal Lateness</font> `32 min`

> <font color='purple'>**A stop at 36 minutes when mean is 30 and sd is 6 — what z?**</font>

$$\boxed{z=\dfrac{x-\mu}{\sigma}}$$

### <font color='green'>Example: z and tail</font>

```python
mu, sig, x = 30, 6, 36
z = (x - mu) / sig
tail = 1 - stats.norm.cdf(z)
print(round(z, 2), round(tail, 3))
```

**Output**

```
1.0 0.159
```

<p align="center"><img src="images/02_normal_curve_z.png" alt="Normal curve with z equals one marked" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Standardising moves units to?

**Options:**
- A) z-scale
- B) Rupees only
- C) Row index
- D) Category codes

**Correct Answer:** A

**Explanation:**
- **A)** Correct: z compares to mean in sd units.
- **B)** Wrong: rupees are raw units.
- **C)** Wrong: index unrelated.
- **D)** Wrong: categories differ.

---

## <font color='blue'>Topic 4: Empirical Rule</font> `20 min`

> <font color='purple'>**What share lies within one sd of the mean on a normal curve?**</font>

### <font color='green'>Example: 68% band</font>

```python
within1 = stats.norm.cdf(1) - stats.norm.cdf(-1)
print(round(within1, 3))
```

**Output**

```
0.683
```

### <font color='purple'>Quiz 4</font>

**Question:** Within ±2σ the rule expects about?

**Options:**
- A) 50%
- B) 68%
- C) 95%
- D) 100%

**Correct Answer:** C

**Explanation:**
- **C)** Correct: empirical rule uses about 95% within two sd.
- **A)** Wrong: half is not the rule.
- **B)** Wrong: 68% is one sd.
- **D)** Wrong: tails remain.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='green'>**Therefore,**</font> label discrete stops, use binomial for exact k, z-score continuous minutes, and use the 68–95 rules before calling a delay abnormal.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **yes**.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Classify a random variable as discrete or continuous | `late_stops` int vs minutes float |
| Compute a binomial probability for a stated number of successes | `binom.pmf(2,12,0.08)≈0.1835` |
| Compute a normal probability by standardising to the z-scale | z=1.0 → tail ≈0.159 |
| Apply the empirical rule to estimate the proportion of values within k standard deviations | ≈0.683 within ±1σ |
| **Practical value** | Seller A sets evidence-based late-stop alerts |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.