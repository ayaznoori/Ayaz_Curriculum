# <font color='#1d4ed8'>Lecture Script: EDA Project: Blinkit Delivery SLA Diagnostic</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-:|:-:|:-:|
| 1 | Brief and load | Run an end-to-end exploratory data analysis on a quick-commerce delivery dataset | 28 |
| 2 | Clean and chart | Clean, explore, aggregate, and visualise in one workflow | 32 |
| 3 | Segment and drivers | Segment delivery times by hour, store, and product category with SQL or Pandas<br>Find the top causes behind missed delivery targets with simple root cause analysis | 30 |
| 4 | Story and fixes | Summarise the analysis as a short data story with prioritised fixes | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 stays on coerce before any value mean; Topic 3 pairs hour and rain slices before category.
> Topic 4 is three spoken sentences with one fix per driver.

---

## <font color='blue'>Scenario</font>

**Morning tile:** partner Anaya pins **39%** missed **18-minute** SLA on chat with no hour or store slice.

**Evening diagnostic:** the same **120** invented **Blinkit-style** dark-store orders in `data/blinkit_sla_orders.csv` move through clean → segment → chart → ranked fixes.

**Next week:** the ML workflow session reframes targets as labels—today you earn the rows you will split later.

> <font color="red">**🎯 Instructor Note**</font> Blinkit is only the setting; data is invented for teaching. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

Anaya reused last week's storytelling slide and blamed "city traffic" for **39%** misses. Riders were added at all four dark stores. Finance asked which store, hour, and category actually failed the **18-minute** SLA—and whether one bad order-value cell had polluted an average basket line in the deck.

> <font color='purple'>**How do you run end-to-end EDA on quick-commerce orders, segment misses by hour, store, and category, rank root causes, and close with a short story and prioritised fixes?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Before rewriting the SLA promise, should you segment misses by hour and store — **yes** or **no**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

You already load sheets with **pandas**, coerce messy cells from cleaning week, `groupby` from aggregations, and **matplotlib** / **seaborn** charts from the visualization sessions—today they sit in one project notebook on **`data/blinkit_sla_orders.csv`** (**120** rows).

| Topic | Tools | In one line |
|:-:|:-:|:-|
| 1 | `read_csv`, shape | Frame metrics before plots |
| 2 | `to_numeric`, `groupby`, bar charts | Clean then aggregate in place |
| 3 | `groupby` slices, boolean filters | Segment hour, store, category; rank drivers |
| 4 | prose + one median anchor | Three-sentence story with fixes |

---

## <font color='blue'>How: Walking Through the SLA Diagnostic Desk</font>

```mermaid
flowchart LR
    A["Topic 1<br>Brief and load"] --> B["Topic 2<br>Clean and chart"]
    B --> C["Topic 3<br>Segment and drivers"]
    C --> D["Topic 4<br>Story and fixes"]
    D --> E["Closing<br>Ranked ops plan"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Brief and Load</font> `28 min`

> <font color='purple'>**You turned charts into stories last session. What three SLA metrics should Anaya list before any plot?**</font>

### <font color='green'>Example: load and size</font>

> <font color='purple'>**How many orders are in the diagnostic file and which columns anchor the brief?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **120** rows and leading columns `order_id`, `store`, `order_hour`, `category`.

```python
import pandas as pd
df = pd.read_csv("data/blinkit_sla_orders.csv")
print(df.shape[0], df.columns.tolist()[:4])
```

**Output**

```
120 ['order_id', 'store', 'order_hour', 'category']
```

#### <font color='#c2410c'>Code Explanation</font>

- `read_csv` loads the project sheet.
- `shape[0]` counts orders for the story footer.
- Column names set hour, store, and category slices for Topic 3.

> <font color='green'>**Result**</font> **120** orders with store, hour, and category ready for segmentation.

<p align="center"><img src="images/06_sla_met_share.png" alt="Bar chart showing about sixty-one percent met SLA and thirty-nine percent missed on 120 orders" width="900"></p>

### <font color='green'>Extending it: count misses</font>

> <font color='purple'>**How many rows missed the eighteen-minute SLA flag?**</font>

```python
print(int((df["met_sla"] == "no").sum()))
```

**Output**

```
47
```

> <font color='green'>**Result**</font> **47** misses match the **39.2%** tile—overall rate alone cannot pick a store.

### <font color='purple'>Quiz 1</font>

**Question:** On a project like this, what should happen before the first chart?

**Options:**
- A) Export the CSV without reading it
- B) Train a model on raw text cells
- C) Drop every row with rain
- D) Load the sheet and list SLA metrics and slices

**Correct Answer:** D

**Explanation:**
- **A)** You must inspect row count and columns first.
- **B)** Models come after labels are trusted; today is EDA.
- **C)** Rain is a driver to study, not auto-delete.
- **D)** Metrics and slices frame the whole workflow.

---

## <font color='blue'>Topic 2: Clean and Chart</font> `32 min`

> <font color='purple'>**One basket value arrived with a comma in the text. What happens if you coerce before means?**</font>

### <font color='green'>Example: coerce and delivery mean</font>

> <font color='purple'>**How many bad value cells remain after coerce, and what is mean delivery minutes?**</font>

```python
df["order_value_inr"] = pd.to_numeric(df["order_value_inr"], errors="coerce")
print(int(df["order_value_inr"].isna().sum()), round(df["delivery_min"].mean(), 2))
```

**Output**

```
1 17.46
```

#### <font color='#c2410c'>Code Explanation</font>

- `errors="coerce"` turns the comma value into `NaN`.
- Mean delivery minutes uses the clean numeric minute column.

> <font color='green'>**Result**</font> One value needs fixing before basket metrics; typical delivery centres near **17.5** minutes.

<p align="center"><img src="images/01_mean_minutes_by_store.png" alt="Bar chart of mean delivery minutes with DS-Whitefield highest near twenty minutes" width="900"></p>

### <font color='green'>Extending it: over-SLA count and miss rate</font>

> <font color='purple'>**Do minute counts line up with the met_sla flag?**</font>

```python
print(int((df["delivery_min"] > 18).sum()))
print(round((df["met_sla"] == "no").mean() * 100, 1))
```

**Output**

```
47
39.2
```

> <font color='green'>**Result**</font> **47** rows exceed **18** minutes and **39.2%** miss the SLA—same count as Topic 1.

### <font color='green'>Extending it: peak mean store</font>

> <font color='purple'>**Which dark store has the highest mean minutes after clean?**</font>

```python
by = df.groupby("store")["delivery_min"].mean().sort_values()
print(by.idxmax(), round(by.max(), 2))
```

**Output**

```
DS-Whitefield 19.7
```

> <font color='green'>**Result**</font> **DS-Whitefield** leads on mean minutes—ops should not spread riders evenly.

### <font color='purple'>Quiz 2</font>

**Question:** `pd.to_numeric(..., errors="coerce")` on `order_value_inr` mainly

**Options:**
- A) Turns bad text into NaN so means stay honest
- B) Deletes the CSV from Colab
- C) Fills rain with zero
- D) Runs an SQL join

**Correct Answer:** A

**Explanation:**
- **A)** Coerce cleans typed money fields.
- **B)** The file remains loaded in memory.
- **C)** Rain stays a separate flag column.
- **D)** Joins were covered earlier; this cell is pandas-only.

---

## <font color='blue'>Topic 3: Segment and Drivers</font> `30 min`

> <font color='purple'>**You used `GROUP BY` in SQL on snack orders. How do you mirror hour and store slices in pandas?**</font>

### <font color='green'>Example: rush hour miss rate</font>

> <font color='purple'>**What share misses SLA in rush hours (19+) versus off-peak?**</font>

```python
df["rush_hour"] = df["order_hour"] >= 19
rush_miss = df.groupby("rush_hour")["met_sla"].apply(lambda s: (s == "no").mean())
print(round(rush_miss[True] * 100, 1), round(rush_miss[False] * 100, 1))
```

**Output**

```
50.0 32.9
```

#### <font color='#c2410c'>Code Explanation</font>

- `rush_hour` tags dinner rush orders.
- `groupby` on the flag gives miss rates per band—same idea as SQL `GROUP BY` with `AVG(met_sla = 'no')`.

> <font color='green'>**Result**</font> Rush hours miss **50.0%** versus **32.9%** off-peak—time slice comes before promise copy.

<p align="center"><img src="images/02_miss_pct_rush_vs_offpeak.png" alt="Green bars showing fifty percent miss rate at rush versus thirty-three percent off-peak" width="900"></p>

### <font color='green'>Extending it: store and category</font>

> <font color='purple'>**Which store is slowest on mean minutes and which category shows the highest miss rate?**</font>

```python
print(df.groupby("store")["delivery_min"].mean().idxmax())
print(df.groupby("category")["met_sla"].apply(lambda s: (s == "no").mean()).idxmax())
```

**Output**

```
DS-Whitefield
Grocery
```

> <font color='green'>**Result**</font> **DS-Whitefield** and **Grocery** top their slices—pair with rush and rain before one fix.

<p align="center"><img src="images/03_miss_pct_by_category.png" alt="Orange bars of missed SLA percent with Grocery highest among categories" width="900"></p>

### <font color='green'>Extending it: rain driver</font>

> <font color='purple'>**What percent of rain-flag orders miss SLA?**</font>

```python
print(round((df.loc[df.rain == 1, "met_sla"] == "no").mean() * 100, 1))
```

**Output**

```
69.0
```

> <font color='green'>**Result**</font> Rain rows miss **69.0%**—the largest driver to name in root-cause ranking.

<p align="center"><img src="images/04_miss_pct_rain.png" alt="Purple bars showing about sixty-nine percent miss under rain versus thirty percent dry" width="900"></p>

### <font color='green'>Extending it: hour curve</font>

> <font color='purple'>**Where do mean minutes peak across the day?**</font>

<p align="center"><img src="images/05_mean_minutes_by_hour.png" alt="Red line plot of mean delivery minutes by order hour with evening lift" width="900"></p>

> <font color='green'>**Result**</font> Evening hours lift mean minutes—aligns with the rush miss split.

### <font color='purple'>Quiz 3</font>

**Question:** Simple root cause ranking here should

**Options:**
- A) Ignore rain because the column is only zero or one
- B) Sort only by order_id
- C) Compare miss rates by slice before picking fixes
- D) Use the overall mean minutes as the only driver

**Correct Answer:** C

**Explanation:**
- **A)** Rain shows a large miss gap and must stay in the rank.
- **B)** IDs do not explain SLA misses.
- **C)** Segment-first ranking matches the LO.
- **D)** Overall means hide hour and store effects.

---

## <font color='blue'>Topic 4: Story and Fixes</font> `20 min`

> <font color='purple'>**Stakeholders need three beats: sample size, pattern, action. What anchor number belongs in beat two?**</font>

### <font color='green'>Example: median anchor</font>

> <font color='purple'>**What is the median delivery minute on the clean file?**</font>

```python
print(round(float(df["delivery_min"].median()), 1))
```

**Output**

```
16.8
```

#### <font color='#c2410c'>Code Explanation</font>

- Median resists the single **52** minute outlier while staying close to the SLA cut.

> <font color='green'>**Result**</font> Median **16.8** with **47** misses shows a right tail, not a fully broken network.

### <font color='green'>Extending it: three-sentence story</font>

> <font color='purple'>**Read aloud: size, drivers, fixes.**</font>

| Beat | Sentence |
|:--|:--|
| Size | On **n=120** Blinkit-style orders, **39.2%** missed the **18-minute** SLA after one value was coerced. |
| Pattern | Rush **19+** hours miss **50.0%** versus **32.9%** off-peak; rain misses **69.0%**; **DS-Whitefield** mean minutes peak at **19.7**. |
| Fixes | (1) Rain push buffers on the promise tile, (2) rider pool at **DS-Whitefield** for rush, (3) pick-path check on **Grocery** lanes before city-wide spend. |

> <font color='green'>**Result**</font> Each fix maps to a slice from Topic 3—no more "traffic everywhere" deck.

### <font color='purple'>Quiz 4</font>

**Question:** A short data story with prioritised fixes should

**Options:**
- A) Hide sample size so executives focus on colour
- B) Name patterns and one action per driver
- C) Show only Python tracebacks
- D) Truncate the y-axis to exaggerate a bar

**Correct Answer:** B

**Explanation:**
- **A)** State **n=120** for trust.
- **B)** Pattern plus ranked action closes the project LO.
- **C)** Code supports the story but is not the deliverable.
- **D)** Honest axes were a storytelling rule earlier.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Should Anaya segment by hour and store before rewriting the SLA promise?**</font>

Yes. Coerce fixed one basket cell; rush, rain, **DS-Whitefield**, and **Grocery** slices rank the drivers; the three-sentence close assigns one fix per driver instead of city-wide riders.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **yes**—segment before you change customer copy.

```python
print(int(df.shape[0]), int((df["met_sla"] == "no").sum()))
```

**Output**

```
120 47
```

#### <font color='#c2410c'>Code Explanation</font>

- Confirms sample size and miss count for the story footer.

### <font color='green'>Outcome</font>

| Step | Output |
|:--|:--|
| Load | **120** orders, **47** misses |
| Clean | **1** coerced value |
| Segment | Rush **50.0%** vs **32.9%**; rain **69.0%** |
| Story | Three beats with three fixes |

> <font color='green'>**Therefore,**</font> End-to-end EDA on quick-commerce rows means brief → clean → segment → rank drivers → short story with prioritised fixes—ready for ML labels next session.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Run an end-to-end exploratory data analysis on a quick-commerce delivery dataset | **120**-row project with metrics before charts. |
| Clean, explore, aggregate, and visualise in one workflow | Coerce, counts, and store means in one notebook. |
| Segment delivery times by hour, store, and product category with SQL or Pandas | Rush, store, and category `groupby` slices mirror SQL habits. |
| Find the top causes behind missed delivery targets with simple root cause analysis | Rain, rush, **DS-Whitefield**, and **Grocery** rank first. |
| Summarise the analysis as a short data story with prioritised fixes | Three sentences tie **n**, drivers, and ops actions. |
| **Practical value** | Prevents blanket rider spend when one dark store and rain drive most misses. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.