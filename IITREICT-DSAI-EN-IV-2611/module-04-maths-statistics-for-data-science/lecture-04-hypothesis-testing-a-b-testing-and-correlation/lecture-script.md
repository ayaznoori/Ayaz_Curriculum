# <font color='#1d4ed8'>Lecture Script: Hypothesis Testing, A/B Testing, and Correlation vs Causation</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | H0 and Ha | Frame a hypothesis test: null, alternative, and what a p-value means | 30 |
| 2 | Read A/B | Read an A/B test result and avoid the common false conclusions | 32 |
| 3 | Corr vs cause | Distinguish correlation from causation with real examples | 28 |
| 4 | Limitations | Communicate the limitations of an analysis responsibly | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 p-value; Topic 3 ice cream style example in words.

---
## <font color='blue'>Scenario</font>

Ola-style ETA screen **A/B**: **120** riders, booked 0/1.

> <font color="red">**🎯 Instructor Note**</font> Ola is setting only.

---

## <font color='blue'>Problem Statement</font>

Team shipped B because higher booking rate but ignored p-value and city mix confound.

> <font color='purple'>**What do H0, p-value, and correlation≠causation imply for launch?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Low p-value suggests difference unlikely under H0. Options: **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**pandas** + **scipy.stats.ttest_ind** on **`data/ola_eta_ab.csv`**; $H_0$: equal booking rates; $p$-value = tail probability if $H_0$ true.

---

## <font color='blue'>How: Walking Through A/B Decision</font>

```mermaid
flowchart LR
    A["Topic 1<br>H0 Ha"] --> B["Topic 2<br>Read test"]
    B --> C["Topic 3<br>Corr cautions"]
    C --> D["Topic 4<br>Limits"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: H0 and Ha</font> `30 min`

> <font color='purple'>**After sampling lecture, what are we testing on booking rate?**</font>

### <font color='green'>Example: variant means</font>

> <font color='purple'>**Mean booked A and B?**</font>

```python
import pandas as pd
ab = pd.read_csv("data/ola_eta_ab.csv")
a = ab.loc[ab["variant"] == "A", "booked"]
b = ab.loc[ab["variant"] == "B", "booked"]
print(round(a.mean(), 3), round(b.mean(), 3))
```

**Output**

```
0.5 0.467
```

#### <font color='#c2410c'>Code Explanation</font>

- A and B means differ.

> <font color='green'>**Result**</font> B higher booking rate in sample.

<p align="center"><img src="images/01_ab_booking_rate.png" alt="01 ab booking rate.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** H0 in A/B usually means

**Options:**
- A) No difference between variants
- B) B always wins
- C) Sample is population
- D) Correlation is causal

**Correct Answer:** A

**Explanation:**
- **A)** Null is no diff.
- **B)** Alt may win.
- **C)** Sample≠pop.
- **D)** Causation separate.
## <font color='blue'>Topic 2: Read A/B</font> `32 min`

> <font color='purple'>**Is the gap significant at alpha 0.05?**</font>

### <font color='green'>Example: p-value</font>

> <font color='purple'>**Welch t-test p-value?**</font>

```python
from scipy import stats
p = stats.ttest_ind(a, b, equal_var=False).pvalue
print(round(float(p), 4))
```

**Output**

```
0.7176
```

#### <font color='#c2410c'>Code Explanation</font>

- ttest_ind compares means.
- p below 0.05 suggests reject H0.

> <font color='green'>**Result**</font> p=0.7176 guides launch caution.

<p align="center"><img src="images/01_ab_booking_rate.png" alt="01 ab booking rate.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** p-value 0.03 at alpha 0.05 means

**Options:**
- A) Reject H0
- B) Prove causation
- C) Infinite sample
- D) Ignore city mix

**Correct Answer:** A

**Explanation:**
- **A)** Reject null.
- **B)** Not causation.
- **C)** n still 120.
- **D)** Check confounders.
## <font color='blue'>Topic 3: Corr vs Cause</font> `28 min`

> <font color='purple'>**Why might city mix confuse A/B?**</font>

### <font color='green'>Example: city counts</font>

> <font color='purple'>**How many cities?**</font>

```python
print(ab.city.nunique())
```

**Output**

```
2
```

#### <font color='#c2410c'>Code Explanation</font>

- BLR and HYD mix may confound.

> <font color='green'>**Result**</font> Correlation of variant with city is not causal proof alone.

<p align="center"><img src="images/02_corr_rain_book.png" alt="02 corr rain book.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Ice cream and drownings rise together shows

**Options:**
- A) Correlation not causation
- B) Ice cream causes drowning
- C) p-value zero always
- D) No statistics needed

**Correct Answer:** A

**Explanation:**
- **A)** Classic confound.
- **B)** Not causal.
- **C)** p separate.
- **D)** Stats needed.
## <font color='blue'>Topic 4: Limitations</font> `20 min`

> <font color='purple'>**What must launch email say?**</font>

### <font color='green'>Example: sample size</font>

> <font color='purple'>**n riders?**</font>

```python
print(int(ab.shape[0]))
```

**Output**

```
120
```

#### <font color='#c2410c'>Code Explanation</font>

- disclose n and test used.

> <font color='green'>**Result**</font> Say n=120, test used, city mix caveat.

<p align="center"><img src="images/02_corr_rain_book.png" alt="02 corr rain book.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Responsible launch note includes

**Options:**
- A) n, test, limits
- B) Only winner banner
- C) Hide p-value
- D) Claim causation

**Correct Answer:** A

**Explanation:**
- **A)** Full disclosure.
- **B)** Banner incomplete.
- **C)** p required.
- **D)** Causation guarded.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Should B ship on rate alone?**</font>

Not without context: means 0.500 vs 0.467, p=0.7176, n=120, city mix may confound.

> <font color="red">**🎯 Instructor Note**</font> Poll: yes.

```python
print(int(ab.shape[0]))
```

**Output**

```
120
```

#### <font color='#c2410c'>Code Explanation</font>

- n=120.

### <font color='green'>Outcome</font>

| Pitfall | Guard |
|:--|:--|
| Confound | Stratify city |

> <font color='green'>**Therefore,**</font> Report p-value, n, and correlation≠causation before product launch.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Frame a hypothesis test: null, alternative, and what a p-value means | H0 equal rates. |
| Read an A/B test result and avoid the common false conclusions | p=0.7176 read. |
| Distinguish correlation from causation with real examples | City mix caution. |
| Communicate the limitations of an analysis responsibly | n and limits in email. |
| **Practical value** | Experiment teams document limitations. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
