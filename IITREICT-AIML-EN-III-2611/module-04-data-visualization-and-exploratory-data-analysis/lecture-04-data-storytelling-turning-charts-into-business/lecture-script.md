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

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 pairs truncated and honest SLA bars; Topic 4 keeps the ask slide to one owner action.

---
## <font color='blue'>Scenario</font>

| Before Friday ops review | After the storytelling pass |
|:--|:--|
| Intern Isha pasted a **Blinkit-style** SLA bar chart whose y-axis started at **40** | Meera rebuilds a **four-slide** deck from the same **`data/campus_delivery_stats.csv`** export |
| Partner lead approved rider spend from the cliff shape | Zero baseline, rain split, and a named ops owner on the ask slide |

> <font color="red">**🎯 Instructor Note**</font> Blinkit is only the setting; do not claim it uses this data. **Google Colab** with `data/campus_delivery_stats.csv` uploaded. Fixed run date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

Isha re-used the **seaborn** scatter from Wednesday but cropped the SLA bar chart for drama. The y-axis began at **40** on a percent scale, so a drop from **61.7%** to **45.0%** read like a total collapse. Riders were reassigned before anyone wrote the rain split or checked **North** zone, the slowest SLA pocket on the sheet.

> <font color='purple'>**How do you order context, chart, insight, and recommendation so the partner sees honest SLA scale—and still leaves with one clear action?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For share-of-orders meeting a 28-minute SLA, should the y-axis start at zero?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **pandas**, **matplotlib** for one comparison figure, slide order **context → chart → insight → ask**, file **`data/campus_delivery_stats.csv`** (**120** rows). You grouped zones with **pandas**, titled **matplotlib** histograms, and drew **seaborn** relationship plots on this same export last week.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | one insight sentence | State metric, direction, and slice |
| 2 | four-slide arc | Context opens, ask closes |
| 3 | `set_ylim` check | Zero baseline on rate charts |
| 4 | recommendation line | Owner plus one ops action |

---

## <font color='blue'>How: Walking Through the Partner Deck</font>

```mermaid
flowchart LR
    A["Topic 1<br>Insight"] --> B["Topic 2<br>Arc"]
    B --> C["Topic 3<br>Honest axis"]
    C --> D["Topic 4<br>Ask"]
    D --> E["Closing<br>Deck ready"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Insight Sentence</font> `30 min`

> <font color='purple'>**After seaborn exploration, what is one sentence the partner can repeat about the 28-minute SLA?**</font>

### <font color='green'>Example: campus SLA share</font>

> <font color='purple'>**What share of trips meet the dry 28-minute cut on this export?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect about **53.3%**—just over half, not the **70%** shape a truncated axis might imply.

```python
import pandas as pd
df = pd.read_csv("data/campus_delivery_stats.csv")
sla = 28
pct = (df["delivery_minutes"] <= sla).mean() * 100
print(round(pct, 1))
```

**Output**

```
53.3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 2** reloads the same invented delivery sheet from descriptive stats.
- **Line 3** fixes the dry promise at **28** minutes from the prior sessions.
- **Line 4** turns a boolean comparison into a share.
- **Line 5** prints one headline percent for the insight slide.

> <font color='green'>**Result**</font> About **53.3%** of trips meet the **28**-minute SLA—a headline the insight slide can state in plain words.

<p align="center"><img src="images/06_overall_sla_insight.png" alt="Bar chart of overall 53.3 percent share meeting 28 minute SLA on campus export" width="900"></p>

### <font color='green'>Extending it: rain split in the same sentence</font>

> <font color='purple'>**How much does rain drag SLA share so the insight names weather?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Dry share near **63.2%**, rain near **27.3%**—the sentence should mention both.

```python
dry = df[df["rain_flag"] == 0]
rain = df[df["rain_flag"] == 1]
print(round((dry["delivery_minutes"] <= sla).mean() * 100, 1))
print(round((rain["delivery_minutes"] <= sla).mean() * 100, 1))
```

**Output**

```
63.2
27.3
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** keeps dry rows where `rain_flag` is zero.
- **Line 2** isolates rain trips for a fair compare.
- **Lines 3–4** print SLA shares side by side for the insight sentence.

> <font color='green'>**Result**</font> SLA share falls from **63.2%** dry to **27.3%** in rain—weather belongs in the insight, not only in a scatter hue.

<p align="center"><img src="images/03_rain_dry_sla.png" alt="Bar chart comparing 63.2 percent dry SLA share to 27.3 percent rain SLA share" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** A stakeholder-ready insight sentence should include

**Options:**
- A) Every column name in the CSV
- B) Kernel stack traces
- C) A metric and direction of change
- D) No numbers at all

**Correct Answer:** C

**Explanation:**
- **A)** Column names belong in the notebook, not the slide headline.
- **B)** Logs are for debugging, not partner decks.
- **C)** Metrics plus direction tell ops what moved.
- **D)** Numbers anchor trust on SLA charts.

## <font color='blue'>Topic 2: Narrative Arc</font> `30 min`

> <font color='purple'>**What order keeps the partner from approving budget before seeing evidence?**</font>

### <font color='green'>Example: four-slide arc</font>

> <font color='purple'>**Which slide opens the deck and which slide must close it?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **context** first and **ask** last—never an insight before the chart.

```python
steps = ["context", "chart", "insight", "ask"]
print(steps[0], steps[-1])
```

**Output**

```
context ask
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** fixes the story order you will mirror in slides.
- **Line 2** prints the first and last slides—the guardrails for pacing.

> <font color='green'>**Result**</font> Open with **context** (why SLA matters this week), close with an **ask** (owner and action).

<p align="center"><img src="images/04_narrative_order.png" alt="Horizontal diagram of four slides from context through chart insight to ask" width="900"></p>

### <font color='green'>Extending it: match chart to the business question</font>

> <font color='purple'>**Which zone needs its own bar on the chart slide?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> **North** is lowest near **40.0%** SLA share—call it on the insight slide before rider moves.

```python
z = df.groupby("zone")["delivery_minutes"].apply(lambda s: (s <= sla).mean() * 100)
print(z.idxmin(), round(z.min(), 1))
```

**Output**

```
North 40.0
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** computes SLA share per zone on the same boolean rule.
- **Line 2** prints the weakest zone for the chart-plus-insight pair.

> <font color='green'>**Result**</font> **North** at **40.0%** SLA share earns a labeled bar—not a cluttered four-metric mash-up on one slide.

<p align="center"><img src="images/05_zone_sla_bars.png" alt="Horizontal bar chart of SLA share by zone with North lowest at 40 percent" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** On a four-slide ops deck, the insight slide should appear

**Options:**
- A) Before any chart
- B) After the chart slide
- C) On a hidden backup slide
- D) Without numbers

**Correct Answer:** B

**Explanation:**
- **A)** Context and chart come first.
- **B)** Evidence, then the insight sentence.
- **C)** Partners need the insight in the main deck.
- **D)** Numbers belong on the insight slide.

## <font color='blue'>Topic 3: Honest Axes</font> `30 min`

> <font color='purple'>**Why did the truncated axis scare ops when the honest scale shows a smaller story?**</font>

### <font color='green'>Example: first-half vs second-half SLA</font>

> <font color='purple'>**What is the true point change in SLA share across the sorted export?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **61.7%**, **45.0%**, and **-16.7** points— a drop, not a wipe to zero.

```python
df = df.sort_values("order_id")
mid = len(df) // 2
early = (df.iloc[:mid]["delivery_minutes"] <= sla).mean() * 100
late = (df.iloc[mid:]["delivery_minutes"] <= sla).mean() * 100
print(round(early, 1), round(late, 1), round(late - early, 1))
```

**Output**

```
61.7 45.0 -16.7
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** sorts ids so halves are stable for teaching.
- **Line 2** splits **120** rows into two equal cohorts.
- **Lines 3–4** compute SLA shares for early vs late windows.
- **Line 5** prints the honest point change for the insight slide.

> <font color='green'>**Result**</font> SLA share falls **16.7** points from **61.7%** to **45.0%**—material, but not the cliff a **40**–**65** axis suggests.

<p align="center"><img src="images/01_truncated_sla_bars.png" alt="SLA share bars with y axis truncated from 40 to 65 exaggerating the drop" width="900"></p>

### <font color='green'>Extending it: honest baseline on the same bars</font>

> <font color='purple'>**What changes when the y-axis starts at zero on the same two bars?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners which chart they would fund. The honest view should win.

<p align="center"><img src="images/02_honest_sla_bars.png" alt="Same SLA cohort bars with y axis from zero to 100 showing true scale" width="900"></p>

> <font color='green'>**Result**</font> Zero baseline keeps the **16.7**-point drop visible without pretending SLA hit zero.

### <font color='green'>Extending it: one message per chart</font>

> <font color='purple'>**How many zone categories should share a single chart slide?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **4** zones—enough for one clean bar chart, not six metrics overlaid.

```python
print(int(df["zone"].nunique()))
```

**Output**

```
4
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** counts distinct zones to cap chart clutter on the chart slide.

> <font color='green'>**Result**</font> Four zones fit one SLA bar chart; extra metrics belong on another slide or in the notebook.

> <font color='#b45309'>**Common mistake**</font> Stacking distance, basket, and SLA on one slide—pick one question per chart.

### <font color='purple'>Quiz 3</font>

**Question:** For SLA share bar charts shown to partners, you should

**Options:**
- A) Start the y-axis at 40 to save space
- B) Start the y-axis at 0
- C) Hide axis labels for a cleaner look
- D) Shuffle zone order each refresh

**Correct Answer:** B

**Explanation:**
- **A)** Starting at **40** exaggerates movement on rates.
- **B)** Zero baseline keeps percent charts honest.
- **C)** Labels are required for trust.
- **D)** Keep a stable zone order for compare.

## <font color='blue'>Topic 4: Recommendation</font> `20 min`

> <font color='purple'>**What should ops do about rain and the North zone once the chart is honest?**</font>

### <font color='green'>Example: rain rows in the ask</font>

> <font color='purple'>**How many rain-flag trips need buffer in the recommendation?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **33** rain rows—about a quarter of the export.

```python
print(int(df["rain_flag"].sum()))
```

**Output**

```
33
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** sums `rain_flag` to quantify weather exposure for the ask slide.

> <font color='green'>**Result**</font> **33** rain trips justify a rider-buffer line in the recommendation—not a vague "watch weather" note.

### <font color='green'>Extending it: tie rain to the rain promise</font>

> <font color='purple'>**What share of rain trips blow past the 33-minute rain promise?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Near **48.5%** of rain trips exceed **33** minutes—use that on the ask slide.

```python
print(round((rain["delivery_minutes"] > 33).mean() * 100, 1))
```

**Output**

```
48.5
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** reuses the rain slice from Topic 1 and counts trips above the rain promise line.

> <font color='green'>**Result**</font> About **48.5%** of rain trips exceed **33** minutes—name **Ops lead Meera** as owner to stage riders in **North** before the next rain alert.

### <font color='purple'>Quiz 4</font>

**Question:** The final ask slide should end with

**Options:**
- A) A raw CSV attachment only
- B) Another truncated chart
- C) A blank chart frame
- D) A clear owner and one action

**Correct Answer:** D

**Explanation:**
- **A)** Partners need a decision, not a file dump.
- **B)** Truncated charts repeat the mistake.
- **C)** Blank slides waste the close.
- **D)** Owner plus action closes the narrative.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did the truncated axis fool the rider budget—and what fixes the deck?**</font>

Yes. Honest SLA bars show a **16.7**-point slide, rain explains **27.3%** rain SLA share, and the ask names **Meera** for **North** plus rain buffers on **33** trips.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **yes**—rate and share charts need a zero baseline unless the mentor explicitly teaches a rare exception.

```python
print(int(df.shape[0]))
print(int((df["delivery_minutes"] <= sla).sum()))
```

**Output**

```
120
64
```

#### <font color='#c2410c'>Code Explanation</font>

- **Line 1** confirms the full invented export still has **120** rows.
- **Line 2** counts trips at or below the **28**-minute SLA for the closing headline.

### <font color='green'>Outcome</font>

| Trap | Fix |
|:--|:--|
| Truncated percent axis | Start y at **0** on SLA share |
| Chart before context | **context → chart → insight → ask** |
| No owner on the ask | Name **Meera** and **North** riders |

> <font color='green'>**Therefore,**</font> Ship SLA slides with zero baseline, one chart message per slide, and a rain-aware recommendation—reuse the same `campus_delivery_stats.csv` thread, not a new mystery table.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Turn a chart into a clear business insight | **53.3%** SLA headline plus **63.2%** dry vs **27.3%** rain. |
| Structure a short visual narrative for a stakeholder | **context → chart → insight → ask** order. |
| Avoid misleading or cluttered visuals | Zero baseline shows the **16.7**-point drop honestly. |
| Present a finding with a recommendation | **33** rain trips and **North** at **40.0%** SLA drive the ask. |
| **Practical value** | Campus quick-commerce desks trade chart drama for one owner action partners can approve. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.