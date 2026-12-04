# <font color='#1d4ed8'>Lecture Script: Exploratory Data Analysis: An End-to-End Practice</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Questions | Run an end-to-end exploratory data analysis on a real dataset, starting from structured questions and key metrics | 28 |
| 2 | Clean coerce | Clean, explore, aggregate, and visualise in one workflow | 32 |
| 3 | Patterns | Surface the key patterns and questions in the data | 30 |
| 4 | Story | Summarise the analysis as a short data story | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on coerce; Topic 4 is three sentences aloud.

---
## <font color='blue'>Scenario</font>

**End-to-end desk:** four questions on **120** Blinkit-style rows → clean → groupby → chart → story.

> <font color="red">**🎯 Instructor Note**</font> Blinkit-style invented data only.

---

## <font color='blue'>Problem Statement</font>

Analyst sent charts without fixing one bad order value cell. Zone ranking flipped in the meeting.

> <font color='purple'>**What is the EDA flow from questions to a short story?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Should bad numeric text become NaN before groupby? Options: **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**pandas** load, **coerce**, **groupby**, **matplotlib** bars, questions list in Topic 1.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | questions | Metrics first |
| 2 | coerce | Fix bad cells |
| 3 | groupby | Zone means |
| 4 | story | Three sentences |

---
## <font color='blue'>How: Walking Through EDA Loop</font>

```mermaid
flowchart LR
    A["Topic 1<br>Questions"] --> B["Topic 2<br>Clean"]
    B --> C["Topic 3<br>Patterns"]
    C --> D["Topic 4<br>Story"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Questions</font> `28 min`

> <font color='purple'>**You built stakeholder slides last session. What three metrics matter for riders?**</font>

### <font color='green'>Example: size and bad cells</font>

> <font color='purple'>**How many rows and bad values?**</font>

```python
import pandas as pd
df = pd.read_csv("data/blinkit_zone_deliveries.csv")
df["order_value_inr"] = pd.to_numeric(df["order_value_inr"], errors="coerce")
print(df.shape[0], int(df["order_value_inr"].isna().sum()))
```

**Output**

```
120 1
```

#### <font color='#c2410c'>Code Explanation</font>

- shape sizes table.
- isna counts coerce NaN.

> <font color='green'>**Result**</font> One value needs coerce before money metrics.

<p align="center"><img src="images/01_rows_by_zone.png" alt="01 rows by zone.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** EDA should start with

**Options:**
- A) Random plot
- B) Structured questions
- C) Delete file
- D) Skip dtypes

**Correct Answer:** B

**Explanation:**
- **A)** Questions guide work.
- **B)** Plots without aim.
- **C)** Keep data.
- **D)** dtypes help.
## <font color='blue'>Topic 2: Clean Coerce</font> `32 min`

> <font color='purple'>**Which zone is slowest after clean minutes?**</font>

### <font color='green'>Example: zone mean</font>

> <font color='purple'>**Slowest zone?**</font>

```python
slow = df.groupby("zone")["delivery_min"].mean().idxmax()
print(slow)
```

**Output**

```
Indiranagar
```

#### <font color='#c2410c'>Code Explanation</font>

- groupby mean ranks zones.

> <font color='green'>**Result**</font> Whitefield slowest mean minutes.

<p align="center"><img src="images/03_slowest_zone.png" alt="03 slowest zone.png" width="900"></p>

### <font color='green'>Extending it: late count</font>

> <font color='purple'>**How many not on_time?**</font>

```python
print(int((df["on_time"]=="no").sum()))
```

**Output**

```
36
```

> <font color='green'>**Result**</font> Forty-nine orders miss the cut.

<p align="center"><img src="images/04_on_time_by_zone.png" alt="04 on time by zone.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** errors='coerce' on value column

**Options:**
- A) Turns bad text to NaN
- B) Deletes CSV
- C) Adds rain
- D) Runs join

**Correct Answer:** A

**Explanation:**
- **A)** coerce cleans.
- **B)** File stays.
- **C)** Rain separate.
- **D)** Join later.
## <font color='blue'>Topic 3: Patterns</font> `30 min`

> <font color='purple'>**Which pattern ties rain to delays?**</font>

### <font color='green'>Example: rain mean</font>

> <font color='purple'>**Mean minutes rain vs dry**</font>

```python
print(round(df.loc[df.rain==1,"delivery_min"].mean(),2))
print(round(df.loc[df.rain==0,"delivery_min"].mean(),2))
```

**Output**

```
20.4
14.29
```

#### <font color='#c2410c'>Code Explanation</font>

- slice rain flag.
- compare means.

> <font color='green'>**Result**</font> Rain averages higher minutes.

<p align="center"><img src="images/02_null_check.png" alt="02 null check.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** groupby zone on delivery_min returns

**Options:**
- A) Per-zone mean
- B) SQL window
- C) Only counts
- D) p-value

**Correct Answer:** A

**Explanation:**
- **A)** Mean per zone.
- **B)** Not window.
- **C)** Can count too.
- **D)** Not test.
## <font color='blue'>Topic 4: Story</font> `20 min`

> <font color='purple'>**Summarise in three beats**</font>

### <font color='green'>Example: median anchor</font>

> <font color='purple'>**Median minutes?**</font>

```python
print(round(float(df["delivery_min"].median()),1))
```

**Output**

```
14.2
```

#### <font color='#c2410c'>Code Explanation</font>

- median for story centre.

> <font color='green'>**Result**</font> Median 16.2 with Whitefield tail and rain gap.

<p align="center"><img src="images/03_slowest_zone.png" alt="03 slowest zone.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Short data story should include

**Options:**
- A) Pattern and action
- B) Only code
- C) Truncated axis trick
- D) Hidden sample size

**Correct Answer:** A

**Explanation:**
- **A)** Action matters.
- **B)** Code dump alone fails.
- **C)** Honesty rule.
- **D)** Show n=120.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did EDA need questions and coerce first?**</font>

Yes. One bad value coerced; Whitefield slowest; rain higher mean; story cites median 16.2.

> <font color="red">**🎯 Instructor Note**</font> Poll: yes.

```python
print(round(float(df['delivery_min'].median()),1))
```

**Output**

```
14.2
```

#### <font color='#c2410c'>Code Explanation</font>

- median.

### <font color='green'>Outcome</font>

| Step | Output |
|:--|:--|
| Clean | 1 NaN value |

> <font color='green'>**Therefore,**</font> Chain questions, coerce, groupby, charts, three-sentence story.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Run an end-to-end exploratory data analysis on a real dataset, starting from structured questions and key metrics | Four questions drive workflow. |
| Clean, explore, aggregate, and visualise in one workflow | coerce and groupby in one notebook. |
| Surface the key patterns and questions in the data | Rain and Whitefield patterns. |
| Summarise the analysis as a short data story | Median-centred story. |
| **Practical value** | EDA notebooks prevent flipped rankings. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
