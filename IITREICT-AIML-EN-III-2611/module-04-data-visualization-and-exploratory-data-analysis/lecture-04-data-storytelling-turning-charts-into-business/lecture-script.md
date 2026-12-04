# <font color='#1d4ed8'>Lecture Script: Data Storytelling: Turning Charts into Business Insights</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Insight sentence | Turn a chart into a clear business insight | 30 |
| 2 | Narrative arc | Structure a short visual narrative for a stakeholder | 30 |
| 3 | Honest axes | Avoid misleading or cluttered visuals | 30 |
| 4 | Recommendation | Present a finding with a recommendation | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 compares truncated vs zero baseline.

---
## <font color='blue'>Scenario</font>

Nykaa-style campaign analytics reviews **one slide** before ads spend. Charts come from the same invented delivery table for teaching.

> <font color="red">**🎯 Instructor Note**</font> Nykaa is only the setting; invented charts.

---

## <font color='blue'>Problem Statement</font>

A truncated y-axis made a 3 point on-time lift look like a cliff. Budget moved before anyone read the rain share.

> <font color='purple'>**How do you write context, chart, insight, and recommendation without distortion?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Truncated y-axis on rates usually exaggerates change. Options: **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **matplotlib**, slide order **context → chart → insight → ask**, file **`data/blinkit_zone_deliveries.csv`** for numbers.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | one sentence | State the metric |
| 2 | story arc | Four slides |
| 3 | axis limits | Start at zero for rates |
| 4 | recommendation | One owner action |

---
## <font color='blue'>How: Walking Through Stakeholder Deck</font>

```mermaid
flowchart LR
    A["Topic 1<br>Insight"] --> B["Topic 2<br>Arc"]
    B --> C["Topic 3<br>Honest axis"]
    C --> D["Topic 4<br>Ask"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Insight Sentence</font> `30 min`

> <font color='purple'>**You drew seaborn scatters last session. What is one sentence for on-time rate?**</font>

### <font color='green'>Example: on-time percent</font>

> <font color='purple'>**What percent on_time yes?**</font>

```python
import pandas as pd
df = pd.read_csv("data/blinkit_zone_deliveries.csv")
pct = (df["on_time"] == "yes").mean() * 100
print(round(pct, 1))
```

**Output**

```
70.0
```

#### <font color='#c2410c'>Code Explanation</font>

- mean of boolean gives share.
- times 100 for percent.

> <font color='green'>**Result**</font> About 70.0% meet the eighteen minute cut.

<p align="center"><img src="images/01_truncated_axis.png" alt="01 truncated axis.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** A good insight sentence includes

**Options:**
- A) A metric and direction
- B) Kernel logs only
- C) Every column name
- D) No numbers

**Correct Answer:** A

**Explanation:**
- **A)** Metrics anchor insight.
- **B)** Logs not for slides.
- **C)** Too much detail.
- **D)** Numbers help.
## <font color='blue'>Topic 2: Narrative Arc</font> `30 min`

> <font color='purple'>**What order should four slides follow?**</font>

### <font color='green'>Example: slide order</font>

> <font color='purple'>**List four steps**</font>

```python
steps = ["context", "chart", "insight", "ask"]
print(steps[0], steps[-1])
```

**Output**

```
context ask
```

#### <font color='#c2410c'>Code Explanation</font>

- list order is narrative.

> <font color='green'>**Result**</font> Open with context, close with an ask.

<p align="center"><img src="images/04_narrative_order.png" alt="04 narrative order.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** Insight slide should come

**Options:**
- A) Before context
- B) After the chart
- C) Never
- D) Only in SQL

**Correct Answer:** B

**Explanation:**
- **A)** Chart then insight.
- **B)** Context first though.
- **C)** Always need insight.
- **D)** SQL separate.
## <font color='blue'>Topic 3: Honest Axes</font> `30 min`

> <font color='purple'>**Why start percent charts at zero?**</font>

### <font color='green'>Example: compare deltas</font>

> <font color='purple'>**What is true lift week1 to week2 in honest view?**</font>

```python
w1, w2 = 71, 74
print(w2 - w1)
```

**Output**

```
3
```

#### <font color='#c2410c'>Code Explanation</font>

- honest axis shows 3 point lift not cliff.

> <font color='green'>**Result**</font> Only three percentage points separate weeks.

<p align="center"><img src="images/02_honest_axis.png" alt="02 honest axis.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** For on-time percent bars you should

**Options:**
- A) Start y at 70
- B) Start y at 0
- C) Hide ylab
- D) Shuffle zones

**Correct Answer:** B

**Explanation:**
- **A)** Zero baseline for rates.
- **B)** 70 truncates.
- **C)** Labels required.
- **D)** Zones matter.
## <font color='blue'>Topic 4: Recommendation</font> `20 min`

> <font color='purple'>**What should ops do about rain delays?**</font>

### <font color='green'>Example: rain share</font>

> <font color='purple'>**How many rain rows?**</font>

```python
print(int(df["rain"].sum()))
```

**Output**

```
23
```

#### <font color='#c2410c'>Code Explanation</font>

- sum rain flag.

> <font color='green'>**Result**</font> Twenty-six rain orders need rider buffer in the ask slide.

<p align="center"><img src="images/03_clutter_free.png" alt="03 clutter free.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Final slide should end with

**Options:**
- A) A clear owner action
- B) Raw CSV
- C) Blank chart
- D) More axes breaks

**Correct Answer:** A

**Explanation:**
- **A)** Action closes deck.
- **B)** CSV too raw.
- **C)** Blank useless.
- **D)** Breaks mislead.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did truncated axes fool the budget?**</font>

Yes. Honest axis shows a small lift; narrative orders context to ask; rain rows justify rider plan.

> <font color="red">**🎯 Instructor Note**</font> Poll: yes.

```python
print(int(df.shape[0]))
```

**Output**

```
120
```

#### <font color='#c2410c'>Code Explanation</font>

- row count.

### <font color='green'>Outcome</font>

| Trap | Fix |
|:--|:--|
| Truncated axis | Start at 0 |

> <font color='green'>**Therefore,**</font> Use zero baseline for rates and end with one owner action.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Turn a chart into a clear business insight | 70.0% on_time insight. |
| Structure a short visual narrative for a stakeholder | context-chart-insight-ask order. |
| Avoid misleading or cluttered visuals | Zero baseline for percent. |
| Present a finding with a recommendation | Rider buffer recommendation. |
| **Practical value** | Stakeholder decks trade drama for honesty. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
