# <font color='#1d4ed8'>Lecture Script: Math Foundations for Data Science</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Scale and log | Apply transformations: scaling, logs, and exponentials, and explain when each helps | 30 |
| 2 | Vectors | Build intuition for vectors as points and directions in space | 30 |
| 3 | Cosine sim | Measure similarity between vectors and connect it to real applications | 30 |
| 4 | ML link | Recognise these operations inside the machine learning and embeddings work ahead | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on cosine; Topic 4 names embeddings hint.

---
## <font color='blue'>Scenario</font>

Groww-style SIP desk compares two months as **vectors** `(sip_inr, volume)` on **120** invented rows.

> <font color="red">**🎯 Instructor Note**</font> Groww is only the setting.

---

## <font color='blue'>Problem Statement</font>

Comparing raw volume 48000 to sip 2000 made similarity meaningless before scaling and logs.

> <font color='purple'>**When do you log-scale, and how do vectors show similarity?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "log1p helps positive skewed counts. Options: **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**NumPy** arrays, **log1p**, cosine similarity; file **`data/groww_sip_returns.csv`**.

| Term | Meaning |
|:--|:--|
| Vector | Ordered list as point or direction |
| Cosine similarity | Angle match: $\frac{a\cdot b}{\|a\|\|b\|}$ |

---

## <font color='blue'>How: Walking Through SIP Feature Space</font>

```mermaid
flowchart LR
    A["Topic 1<br>Scale log"] --> B["Topic 2<br>Vectors"]
    B --> C["Topic 3<br>Cosine"]
    C --> D["Topic 4<br>ML link"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Scale and Log</font> `30 min`

> <font color='purple'>**After EDA you saw skewed counts. When does log1p help volume?**</font>

### <font color='green'>Example: log1p max volume</font>

> <font color='purple'>**log1p of max volume?**</font>

```python
import numpy as np
import pandas as pd
df = pd.read_csv("data/groww_sip_returns.csv")
print(int(df.volume.max()), round(float(np.log1p(df.volume.max())), 2))
```

**Output**

```
49534 10.81
```

#### <font color='#c2410c'>Code Explanation</font>

- log1p compresses large volume.

> <font color='green'>**Result**</font> log1p brings huge volume to a readable scale.

<p align="center"><img src="images/02_log_volume.png" alt="02 log volume.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** log1p(x) is useful when

**Options:**
- A) x is count-heavy right skew
- B) x is always negative
- C) x is text
- D) x is SQL

**Correct Answer:** A

**Explanation:**
- **A)** Skewed counts.
- **B)** Need positive.
- **C)** Not text.
- **D)** Not SQL.
## <font color='blue'>Topic 2: Vectors</font> `30 min`

> <font color='purple'>**How do two months sit as points?**</font>

### <font color='green'>Example: build vectors</font>

> <font color='purple'>**First two sip and volume pairs?**</font>

```python
v = np.array([df.sip_inr.iloc[0], df.volume.iloc[0]])
w = np.array([df.sip_inr.iloc[1], df.volume.iloc[1]])
print(int(v[0]), int(v[1]), int(w[0]))
```

**Output**

```
3984 32567 4204
```

#### <font color='#c2410c'>Code Explanation</font>

- vector stacks sip and volume.

> <font color='green'>**Result**</font> Each month is a 2-D point.

<p align="center"><img src="images/01_raw_returns.png" alt="01 raw returns.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Vector [sip, volume] treats

**Options:**
- A) Two features as one point
- B) Only labels
- C) Only SQL keys
- D) Chart title

**Correct Answer:** A

**Explanation:**
- **A)** Features as point.
- **B)** Labels separate.
- **C)** Keys DB.
- **D)** Title meta.
## <font color='blue'>Topic 3: Cosine Sim</font> `30 min`

> <font color='purple'>**How similar are the first two months?**</font>

### <font color='green'>Example: cosine</font>

> <font color='purple'>**Cosine similarity?**</font>

```python
num = float(np.dot(v, w))
den = float(np.linalg.norm(v) * np.linalg.norm(w))
print(round(num / den, 3))
```

**Output**

```
0.912
```

#### <font color='#c2410c'>Code Explanation</font>

- dot over norms is cosine.

> <font color='green'>**Result**</font> High cosine means direction alignment.

<p align="center"><img src="images/01_raw_returns.png" alt="01 raw returns.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Cosine similarity ignores

**Options:**
- A) Vector length scaling
- B) All numbers
- C) Angles
- D) Dimensions

**Correct Answer:** A

**Explanation:**
- **A)** Length normalized.
- **B)** Uses numbers.
- **C)** Uses angle.
- **D)** Needs dim.
## <font color='blue'>Topic 4: ML Link</font> `20 min`

> <font color='purple'>**Where will this appear again?**</font>

### <font color='green'>Example: mean return</font>

> <font color='purple'>**Mean monthly return pct?**</font>

```python
print(round(float(df.monthly_return_pct.mean()), 2))
```

**Output**

```
0.53
```

#### <font color='#c2410c'>Code Explanation</font>

- mean return context.

> <font color='green'>**Result**</font> Embeddings later use same dot ideas on many dimensions.

<p align="center"><img src="images/02_log_volume.png" alt="02 log volume.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Embeddings represent text as

**Options:**
- A) Vectors compared with similarity
- B) Only pie charts
- C) SQL joins
- D) CSV only

**Correct Answer:** A

**Explanation:**
- **A)** Vectors for ML.
- **B)** Not pie.
- **C)** Joins SQL.
- **D)** CSV storage.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did scale and cosine fix the SIP comparison?**</font>

Yes. log1p tames volume; cosine 0.912 on first pair; mean return 0.53% anchors risk talk.

> <font color="red">**🎯 Instructor Note**</font> Poll: yes.

```python
print(round(float(df.monthly_return_pct.mean()),2))
```

**Output**

```
0.53
```

#### <font color='#c2410c'>Code Explanation</font>

- mean return.

### <font color='green'>Outcome</font>

| Transform | When |
|:--|:--|
| log1p | Skewed counts |

> <font color='green'>**Therefore,**</font> Use logs on skew and cosine before comparing direction in feature space.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Apply transformations: scaling, logs, and exponentials, and explain when each helps | log1p on volume. |
| Build intuition for vectors as points and directions in space | 2-D month vectors. |
| Measure similarity between vectors and connect it to real applications | Cosine 0.912 example. |
| Recognise these operations inside the machine learning and embeddings work ahead | Embeddings preview. |
| **Practical value** | Investing desks scale features before similarity. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
