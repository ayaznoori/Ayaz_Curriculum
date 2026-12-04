# <font color='#1d4ed8'>Lecture Script: Discrete vs Continuous: Binomial and Normal</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-:|:-:|:-:|
| 1 | Sort the variables | Classify a random variable as discrete or continuous | 28 |
| 2 | Binomial ship success | Compute a binomial probability for a stated number of successes | 32 |
| 3 | Normal hours and z | Compute a normal probability by standardising to the z-scale | 30 |
| 4 | Empirical rule bands | Apply the empirical rule to estimate the proportion of values within k standard deviations | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> SciPy is pre-installed in Colab (`from scipy.stats import binom, norm`). Upload `data/delivery_hours.csv`.

---

## <font color='blue'>Scenario</font>

A **Delhivery-style** courier reports Seller A's **SHOP-A** parcel hours in `delivery_hours.csv` (**120** rows). Coupon redemptions this week are **12** tries with **92%** on-time success — a discrete count.

---

## <font color='blue'>Problem Statement</font>

Seller A promised "72-hour delivery" on the banner. She guessed **10%** of weeks see exactly **10** on-time ships out of **12**. The binomial formula gives a different number. Delivery hours look bell-shaped around **49.31** hours, but she treated them like coupon counts.

> <font color='purple'>**Which counting rule fits coupons, which curve fits hours, and how does the z-scale read 72 hours?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Is **delivery_hours** discrete or continuous?" Give learners 30 seconds to respond in chat. Reveal in Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with **SciPy** `stats` helpers. Descriptive Statistics already computed mean and spread from `parcels.csv`; today you reuse those ideas on `delivery_hours.csv` and add binomial and normal tools.

| Model | When | Key object |
|:--|:--|:--|
| Binomial | Fixed trials, success probability | `binom.pmf(k, n, p)` |
| Normal | Many similar measurements | $z = (x - \mu)/\sigma$, `norm.cdf(z)` |
| Empirical rule | Bell-shaped | ~68% within 1 SD, ~95% within 2 SD |

---

## <font color='blue'>How: Walking Through Coupons and Hours</font>

```mermaid
        flowchart LR
            A["Topic 1<br>Discrete vs<br>continuous"] --> B["Topic 2<br>Binomial<br>PMF"]
            B --> C["Topic 3<br>z-scale<br>normal CDF"]
            C --> D["Topic 4<br>Empirical<br>rule"]
            D --> E["Closing<br>Promise<br>matches data"]
            style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Sort the Variables</font> `28 min`

```python
labels = ['coupons_claimed', 'delivery_hours']
print(labels[0], labels[1])
```

**Output**

```
coupons_claimed delivery_hours
```
#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** builds two variable name labels for the desk chart.
- **Line 2** prints both names for the Colab cell.

<p align="center"><img src="images/01_discrete_vs_continuous.png" alt="Bar chart discrete coupon count 12 vs continuous delivery hours 120 measurements" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** `delivery_hours` is which type?

**Options:**
- A) Discrete
- B) Continuous
- C) Always binomial
- D) Always uniform

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: delivery hours are not a whole-number count.
- **B)** Correct: hours can take any value in an interval.
- **C)** Wrong: binomial is a model choice, not the variable type.
- **D)** Wrong: uniform is a different distribution shape.

---

## <font color='blue'>Topic 2: Binomial Ship Success</font> `32 min`

```python
from scipy.stats import binom
n, p, k = 12, 0.92, 10
print(round(binom.pmf(k, n, p), 4))
```

**Output**

```
0.1835
```

<p align="center"><img src="images/02_binomial_pmf_10_of_12.png" alt="Bar chart binomial PMF for k 8 to 12 when n=12 p=0.92 peak near 10" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** `binom.pmf(10, 12, 0.92)` returns what kind of value?

**Options:**
- A) A whole coupon count
- B) Probability of exactly 10 successes
- C) Mean delivery hours
- D) Standard deviation

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: PMF returns a probability between 0 and 1.
- **B)** Correct: it computes $P(X=10)$ for $n=12$, $p=0.92$.
- **C)** Wrong: mean hours use normal tools, not `binom.pmf`.
- **D)** Wrong: standard deviation is not what PMF returns.

---

## <font color='blue'>Topic 3: Normal Hours and z</font> `30 min`

```python
mu = 49.31
sd = 24.69
z = (72 - mu) / sd
print(round(z, 2))
```

**Output**

```
0.92
```

```python
from scipy.stats import norm
print(round(norm.cdf(z), 4))
```

**Output**

```
0.821
```

<p align="center"><img src="images/03_z_scale_delivery.png" alt="Bar chart Seller A mean delivery hours 49.31 vs 72 hour banner mark" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** If $z=1.28$ for a parcel, the value sits…

**Options:**
- A) Below the mean
- B) Above the mean
- C) At zero variance
- D) Outside the sample

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: negative z sits below the mean.
- **B)** Correct: positive z means the value is above the mean.
- **C)** Wrong: z does not force zero variance.
- **D)** Wrong: z-scores are computed from the sample, not “outside” it.

---

## <font color='blue'>Topic 4: Empirical Rule Bands</font> `20 min`

```python
within1 = 0.68
within2 = 0.95
print(within1, within2)
```

**Output**

```
0.68 0.95
```

<p align="center"><img src="images/04_empirical_rule_band.png" alt="Bar chart empirical rule 68 percent within 1 SD and 95 within 2 SD" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** About what share lies within **2** standard deviations?

**Options:**
- A) 50%
- B) 68%
- C) 95%
- D) 99.9%

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: 50% is not the two-standard-deviation band.
- **B)** Wrong: 68% is the one-standard-deviation band.
- **C)** Correct: about 95% lie within two standard deviations on a bell curve.
- **D)** Wrong: 99.9% is far above the empirical two-SD share.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='green'>**Therefore,**</font> Count coupons with binomial tools, describe hours with normal tools, and check banner promises with **z** and the empirical rule.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **continuous**.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Classify a random variable as discrete or continuous | Coupons discrete, hours continuous |
| Compute a binomial probability for a stated number of successes | **0.1835** for exactly 10/12 |
| Compute a normal probability by standardising to the z-scale | **z = 0.92**, CDF **0.821** |
| Apply the empirical rule to estimate the proportion of values within k standard deviations | 68% / 95% bands |
| **Practical value** | SHOP-A promises align with_coupon math and hour curves |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now.
