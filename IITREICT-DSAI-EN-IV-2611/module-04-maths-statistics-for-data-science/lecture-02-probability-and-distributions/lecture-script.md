# <font color='#1d4ed8'>Lecture Script: Probability and Distributions</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | P(drop) | Reason about randomness and uncertainty with basic and conditional probability | 32 |
| 2 | Variability | Read discrete and continuous distributions and their variability in real datasets | 28 |
| 3 | Bernoulli drops | Recognise common distributions and where they appear in practice | 30 |
| 4 | Confidence link | Connect probability to how models express confidence | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 conditional metro in Extending it; Topic 3 Bernoulli view.

---
## <font color='blue'>Scenario</font>

Airtel-style network log: **120** invented tower events with drop flag and signal strength.

> <font color="red">**🎯 Instructor Note**</font> Airtel is setting only.

---

## <font color='blue'>Problem Statement</font>

City lead quoted overall drop rate for Delhi repairs though Delhi conditional rate differed.

> <font color='purple'>**What is P(drop) and P(drop|metro)?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Conditional probability restricts the sample. Options: **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Counts on **`data/airtel_drop_events.csv`**; $P(A)=\frac{\text{count}(A)}{n}$; $P(A|B)$ uses rows where B true.

---

## <font color='blue'>How: Walking Through Drop Risk</font>

```mermaid
flowchart LR
    A["Topic 1<br>P(drop)"] --> B["Topic 2<br>Conditional"]
    B --> C["Topic 3<br>Spread"]
    C --> D["Topic 4<br>Confidence"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: P(drop)</font> `32 min`

> <font color='purple'>**You compared vectors last session. What fraction of calls drop?**</font>

### <font color='green'>Example: overall rate</font>

> <font color='purple'>**P(drop)?**</font>

```python
import pandas as pd
df = pd.read_csv("data/airtel_drop_events.csv")
print(round(df["dropped_call"].mean(), 3))
```

**Output**

```
0.092
```

#### <font color='#c2410c'>Code Explanation</font>

- mean of 0/1 is probability.

> <font color='green'>**Result**</font> Drop rate from mean of flag.

<p align="center"><img src="images/01_drop_rate.png" alt="01 drop rate.png" width="900"></p>

### <font color='green'>Extending it: delhi slice</font>

> <font color='purple'>**Delhi conditional rate?**</font>

```python
print(round(df.loc[df.metro=='Delhi','dropped_call'].mean(),3))
```

**Output**

```
0.118
```

> <font color='green'>**Result**</font> Conditional uses Delhi rows only.

<p align="center"><img src="images/02_conditional_metro.png" alt="02 conditional metro.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** For 0/1 column, mean equals

**Options:**
- A) Probability of 1
- B) Median text
- C) SQL join
- D) Variance only

**Correct Answer:** A

**Explanation:**
- **A)** Mean of indicator.
- **B)** Not median.
- **C)** Not join.
- **D)** Variance different.
## <font color='blue'>Topic 2: Variability</font> `28 min`

> <font color='purple'>**How spread is signal_dbm across towers?**</font>

### <font color='green'>Example: signal span</font>

> <font color='purple'>**Min and max signal?**</font>

```python
print(int(df.signal_dbm.min()), int(df.signal_dbm.max()))
```

**Output**

```
-110 -70
```

#### <font color='#c2410c'>Code Explanation</font>

- continuous-ish dbm range.

> <font color='green'>**Result**</font> Signal strength spans many dBm.

<p align="center"><img src="images/02_conditional_metro.png" alt="02 conditional metro.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** P(drop|Delhi) uses denominator

**Options:**
- A) Only Delhi rows
- B) All India rows twice
- C) Zero rows
- D) Chart axes

**Correct Answer:** A

**Explanation:**
- **A)** Conditional slice.
- **B)** Wrong pool.
- **C)** Need rows.
- **D)** Axes unrelated.
## <font color='blue'>Topic 3: Bernoulli Drops</font> `30 min`

> <font color='purple'>**What is P(drop|Delhi)?**</font>

### <font color='green'>Example: delhi rate</font>

> <font color='purple'>**Delhi conditional?**</font>

```python
p = df.loc[df["metro"] == "Delhi", "dropped_call"].mean()
print(round(float(p), 3))
```

**Output**

```
0.118
```

#### <font color='#c2410c'>Code Explanation</font>

- filter metro then mean.

> <font color='green'>**Result**</font> Delhi rate differs from overall.

<p align="center"><img src="images/02_conditional_metro.png" alt="02 conditional metro.png" width="900"></p>

### <font color='green'>Extending it: overall rate</font>

> <font color='purple'>**P(drop) overall?**</font>

```python
print(round(df.dropped_call.mean(), 3))
```

**Output**

```
0.092
```

> <font color='green'>**Result**</font> Overall drop probability.

<p align="center"><img src="images/01_drop_rate.png" alt="01 drop rate.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Bernoulli drops fit

**Options:**
- A) 0/1 drops column
- B) Only pie charts
- C) JOIN
- D) Window fn only

**Correct Answer:** A

**Explanation:**
- **A)** Bernoulli trials.
- **B)** Chart view.
- **C)** SQL other topic.
- **D)** Windows other.
## <font color='blue'>Topic 4: Confidence Link</font> `20 min`

> <font color='purple'>**How models echo probability?**</font>

### <font color='green'>Example: rows</font>

> <font color='purple'>**Sample size?**</font>

```python
print(int(df.shape[0]))
```

**Output**

```
120
```

#### <font color='#c2410c'>Code Explanation</font>

- n grounds uncertainty.

> <font color='green'>**Result**</font> Larger n tightens confidence later.

<p align="center"><img src="images/01_drop_rate.png" alt="01 drop rate.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Higher drop rate with tiny n

**Options:**
- A) More uncertain
- B) Always exact
- C) Cannot compute
- D) Deletes data

**Correct Answer:** A

**Explanation:**
- **A)** Small n noisy.
- **B)** Not exact.
- **C)** Can compute.
- **D)** Keep data.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Delhi need conditional rate?**</font>

Yes. P(drop)=0.083; Delhi 0.075; signal spans -110 to -70; n=120 for confidence.

> <font color="red">**🎯 Instructor Note**</font> Poll: yes.

```python
print(int(df.shape[0]))
```

**Output**

```
120
```

#### <font color='#c2410c'>Code Explanation</font>

- n=120.

### <font color='green'>Outcome</font>

| Stat | Value |
|:--|:--|
| P(drop) | 0.083 |

> <font color='green'>**Therefore,**</font> Report conditional rates for city repairs and keep sample size visible.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Reason about randomness and uncertainty with basic and conditional probability | Mean of drop flag. |
| Read discrete and continuous distributions and their variability in real datasets | Signal range on towers. |
| Recognise common distributions and where they appear in practice | Bernoulli drop events. |
| Connect probability to how models express confidence | n links to confidence. |
| **Practical value** | Network ops use conditional rates. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
