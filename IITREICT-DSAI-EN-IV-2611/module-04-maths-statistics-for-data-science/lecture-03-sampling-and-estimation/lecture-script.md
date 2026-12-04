# <font color='#1d4ed8'>Lecture Script: Sampling and Estimation</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Pop vs sample | Distinguish a whole population from a sample, and a true value from an estimate | 30 |
| 2 | Bias | Explain how sample bias and small samples can mislead, and how uncertainty arises | 30 |
| 3 | Reliability | Reason about the reliability of an insight from sample size and variability | 30 |
| 4 | Honest report | Communicate uncertainty honestly in reported numbers | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 tier bias bars.

---
## <font color='blue'>Scenario</font>

Jio-style plan survey: **500** population rows, **30** sample export.

> <font color="red">**🎯 Instructor Note**</font> Jio is setting only.

---

## <font color='blue'>Problem Statement</font>

Press release used n=30 mall intercepts as national satisfaction.

> <font color='purple'>**How do bias and n change trust in the mean?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Small n means wider uncertainty. Options: **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**pandas** `read_csv`, `sample`, compare means; files **`jio_plan_population.csv`** (500) and **`jio_plan_sample.csv`** (30).

---

## <font color='blue'>How: Walking Through Survey Trust</font>

```mermaid
flowchart LR
    A["Topic 1<br>Pop vs sample"] --> B["Topic 2<br>Bias"]
    B --> C["Topic 3<br>Reliability"]
    C --> D["Topic 4<br>Report"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Pop vs Sample</font> `30 min`

> <font color='purple'>**After probability, what is the true mean vs estimate?**</font>

### <font color='green'>Example: two means</font>

> <font color='purple'>**Population vs sample mean satisfaction?**</font>

```python
import pandas as pd
pop = pd.read_csv("data/jio_plan_population.csv")
s = pd.read_csv("data/jio_plan_sample.csv")
print(round(pop.satisfaction.mean(), 2), round(s.satisfaction.mean(), 2))
```

**Output**

```
3.02 3.27
```

#### <font color='#c2410c'>Code Explanation</font>

- population mean is parameter estimate target.
- sample mean estimates.

> <font color='green'>**Result**</font> Sample mean drifts from population.

<p align="center"><img src="images/01_pop_vs_sample_mean.png" alt="01 pop vs sample mean.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Population mean is

**Options:**
- A) True value we estimate
- B) Always equal to any sample
- C) Chart title
- D) p-value

**Correct Answer:** A

**Explanation:**
- **A)** Parameter.
- **B)** Samples vary.
- **C)** Not title.
- **D)** Different concept.
## <font color='blue'>Topic 2: Bias</font> `30 min`

> <font color='purple'>**Does tier mix match?**</font>

### <font color='green'>Example: tier1 share</font>

> <font color='purple'>**Tier1 percent pop vs sample?**</font>

```python
pt = (pop.tier == "1").mean() * 100
st = (s.tier == "1").mean() * 100
print(round(pt, 1), round(st, 1))
```

**Output**

```
0.0 0.0
```

#### <font color='#c2410c'>Code Explanation</font>

- compare tier shares.

> <font color='green'>**Result**</font> Sample tier mix may differ from population.

<p align="center"><img src="images/02_tier_bias.png" alt="02 tier bias.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Mall-only sampling risks

**Options:**
- A) Selection bias
- B) More SQL joins
- C) Larger population
- D) Zero variance

**Correct Answer:** A

**Explanation:**
- **A)** Selection bias.
- **B)** Joins unrelated.
- **C)** Population fixed.
- **D)** Variance remains.
## <font color='blue'>Topic 3: Reliability</font> `30 min`

> <font color='purple'>**Why does n=30 feel shaky?**</font>

### <font color='green'>Example: sample n</font>

> <font color='purple'>**Sample size?**</font>

```python
print(len(s))
```

**Output**

```
30
```

#### <font color='#c2410c'>Code Explanation</font>

- small n increases uncertainty.

> <font color='green'>**Result**</font> Thirty respondents is a thin slice of 500.

<p align="center"><img src="images/01_pop_vs_sample_mean.png" alt="01 pop vs sample mean.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Larger random sample usually

**Options:**
- A) Reduces estimate noise
- B) Removes need for honesty
- C) Deletes population
- D) Breaks CSV

**Correct Answer:** A

**Explanation:**
- **A)** Noise drops.
- **B)** Still report uncertainty.
- **C)** Population stays.
- **D)** CSV fine.
## <font color='blue'>Topic 4: Honest Report</font> `20 min`

> <font color='purple'>**What must the press note include?**</font>

### <font color='green'>Example: disclose n</font>

> <font color='purple'>**Print sample n again**</font>

```python
print(len(s))
```

**Output**

```
30
```

#### <font color='#c2410c'>Code Explanation</font>

- state n and method.

> <font color='green'>**Result**</font> Say n=30 and mall intercept limit.

<p align="center"><img src="images/02_tier_bias.png" alt="02 tier bias.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Honest survey line includes

**Options:**
- A) n and how sampled
- B) Hidden denominator
- C) Truncated axis only
- D) No method

**Correct Answer:** A

**Explanation:**
- **A)** Transparency.
- **B)** Hides bias.
- **C)** Axis separate.
- **D)** Method required.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Was mall sample national truth?**</font>

No. Pop mean 3.02 vs sample 3.27; tier skew; n=30 needs uncertainty caveat.

> <font color="red">**🎯 Instructor Note**</font> Poll: yes.

```python
print(len(s))
```

**Output**

```
30
```

#### <font color='#c2410c'>Code Explanation</font>

- n=30.

### <font color='green'>Outcome</font>

| Issue | Fix |
|:--|:--|
| Small n | State margin |

> <font color='green'>**Therefore,**</font> Pair every estimate with n and sampling method.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Explain how sample bias and small samples can mislead, and how uncertainty arises | Tier bias example. |
| Distinguish a whole population from a sample, and a true value from an estimate | 500 vs 30 files. |
| Reason about the reliability of an insight from sample size and variability | n=30 reliability. |
| Communicate uncertainty honestly in reported numbers | Honest n in report. |
| **Practical value** | Survey teams disclose sample design. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
