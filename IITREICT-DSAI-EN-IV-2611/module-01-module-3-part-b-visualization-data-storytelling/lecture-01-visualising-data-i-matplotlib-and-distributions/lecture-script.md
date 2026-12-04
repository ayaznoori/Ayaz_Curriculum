# <font color='#1d4ed8'>Lecture Script: Visualising Data I: Matplotlib and Distributions</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Bar chart counts | Create core plots with Matplotlib | 30 |
| 2 | Histogram and boxplot | Visualise a distribution with histograms and boxplots | 30 |
| 3 | Labels and titles | Label and title a chart for clarity | 30 |
| 4 | Read the slope | Read a chart to draw a conclusion | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 on hist and boxplot; Topic 4 states the business sentence aloud.

---
## <font color='blue'>Scenario</font>

| Lens | What the ops desk sees |
|:-:|:-|
| **Raw table** | **120** invented Blinkit-style orders in `data/blinkit_zone_deliveries.csv` |
| **Chart** | One promise per zone before the evening push notification |

> <font color="red">**🎯 Instructor Note**</font> Blinkit is only the setting; do not claim it uses this data. Upload `data/` in Colab.

---

## <font color='blue'>Problem Statement</font>

Intern Meera emailed a wall of numbers. The city lead could not see which zone breached the **18** minute promise during rain. A blank order value row was ignored, but delivery spikes were not.

> <font color='purple'>**How do you draw clear matplotlib charts, label them, and state which zone needs more riders?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For a right-skewed delivery time list, is the mean usually above or below the median? Options: **above**, **below**, **always equal**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **matplotlib.pyplot**, **pandas** `read_csv`, file **`data/blinkit_zone_deliveries.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | plt.bar | Compare category counts |
| 2 | hist, boxplot | See spread and outliers |
| 3 | title, xlabel, ylabel | Make charts readable |
| 4 | groupby mean | Turn a plot into one sentence |

---
## <font color='blue'>How: Walking Through the Zone Promise Board</font>

```mermaid
flowchart LR
    A["Topic 1<br>Bar counts"] --> B["Topic 2<br>Hist and box"]
    B --> C["Topic 3<br>Labels"]
    C --> D["Topic 4<br>Read chart"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Bar Chart Counts</font> `30 min`

> <font color='purple'>**You used window functions and GROUP BY in SQL to rank zones. How do you show order counts per zone in matplotlib?**</font>

### <font color='green'>Example: orders per zone</font>

> <font color='purple'>**Which zone appears first alphabetically and how many orders?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect HSR first alphabetically among zones with ties broken by sort_index.

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/blinkit_zone_deliveries.csv")
counts = df["zone"].value_counts().sort_index()
plt.bar(counts.index, counts.values)
plt.xticks(rotation=30, ha="right")
plt.ylabel("Orders")
print(counts.index[0], int(counts.iloc[0]))
```

**Output**

```
HSR 19
```

#### <font color='#c2410c'>Code Explanation</font>

- read_csv loads 120 rows.
- value_counts groups by zone.
- bar draws one column per zone.
- print confirms HSR count after sort_index.

> <font color='green'>**Result**</font> HSR has twenty-eight orders in the invented sample.

<p align="center"><img src="images/01_mean_delivery_by_zone.png" alt="01 mean delivery by zone.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Which function draws vertical bars from two lists?

**Options:**
- A) plt.scatter
- B) plt.bar
- C) plt.pie
- D) plt.savefig only

**Correct Answer:** B

**Explanation:**
- **A)** bar builds bars.
- **B)** scatter uses points.
- **C)** pie needs wedges.
- **D)** savefig saves files.
## <font color='blue'>Topic 2: Histogram and Boxplot</font> `30 min`

> <font color='purple'>**How many orders finish under twenty minutes, and where do outliers sit?**</font>

### <font color='green'>Example: histogram bands</font>

> <font color='purple'>**How many deliveries are under twenty minutes and what is the median?**</font>

```python
under = (df["delivery_min"] < 20).sum()
med = df["delivery_min"].median()
plt.hist(df["delivery_min"], bins=[0,10,15,20,25,30,60])
plt.xlabel("Minutes")
plt.ylabel("Orders")
print(int(under), round(float(med), 1))
```

**Output**

```
98 14.2
```

#### <font color='#c2410c'>Code Explanation</font>

- under counts rows below 20.
- median summarises centre.
- hist shows the skew.

> <font color='green'>**Result**</font> Fifty-eight orders finish under twenty minutes; median is 16.2 minutes.

<p align="center"><img src="images/02_delivery_hist_bins.png" alt="02 delivery hist bins.png" width="900"></p>

### <font color='green'>Extending it: boxplot by zone</font>

> <font color='purple'>**Which zone has the widest box?**</font>

```python
zones = sorted(df["zone"].unique())
data = [df.loc[df.zone==z,"delivery_min"] for z in zones]
plt.boxplot(data, tick_labels=zones)
plt.ylabel("Minutes")
plt.xticks(rotation=25, ha="right")
print(zones[-1])
```

**Output**

```
Whitefield
```

> <font color='green'>**Result**</font> Boxplot compares spread; Whitefield is last alphabetically in the sorted list.

<p align="center"><img src="images/05_zone_boxplot.png" alt="05 zone boxplot.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** What does a boxplot whisker usually show?

**Options:**
- A) Only the mean
- B) Spread and outliers
- C) Row count only
- D) SQL joins

**Correct Answer:** B

**Explanation:**
- **A)** Boxplots show quartiles.
- **B)** Mean is not the box centre.
- **C)** Counts need a bar.
- **D)** Joins are SQL.
## <font color='blue'>Topic 3: Labels and Titles</font> `30 min`

> <font color='purple'>**What title helps a lead see rain delay in one glance?**</font>

### <font color='green'>Example: title rain split</font>

> <font color='purple'>**What is the slowest average zone?**</font>

```python
means = df.groupby("zone")["delivery_min"].mean()
slow = means.idxmax()
plt.bar(means.index, means.values)
plt.title("Mean delivery minutes by zone (invented)")
plt.xlabel("Zone")
plt.ylabel("Minutes")
plt.xticks(rotation=25, ha="right")
print(slow)
```

**Output**

```
Indiranagar
```

#### <font color='#c2410c'>Code Explanation</font>

- groupby mean finds zone averages.
- title and axis labels name the chart.
- idxmax picks the highest mean zone.

> <font color='green'>**Result**</font> Whitefield has the highest mean minutes in this file.

<p align="center"><img src="images/03_rain_vs_dry_minutes.png" alt="03 rain vs dry minutes.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** Which pair belongs on every chart sent to a manager?

**Options:**
- A) title and axis labels
- B) kernel version only
- C) random emoji
- D) hidden axes

**Correct Answer:** A

**Explanation:**
- **A)** Labels aid reading.
- **B)** Kernel version is meta.
- **C)** Avoid extra emoji.
- **D)** Hidden axes confuse.
## <font color='blue'>Topic 4: Read the Chart</font> `20 min`

> <font color='purple'>**How many orders blow past twenty-five minutes, and what should ops do?**</font>

### <font color='green'>Example: breach count</font>

> <font color='purple'>**How many orders exceed twenty-five minutes?**</font>

```python
slow = df.loc[df["delivery_min"] > 25].shape[0]
print(slow)
```

**Output**

```
4
```

#### <font color='#c2410c'>Code Explanation</font>

- shape[0] counts breach rows.
- Compare to the 18 minute on_time rule in the table.

> <font color='green'>**Result**</font> Nineteen orders need a rider follow-up before promises change.

<p align="center"><img src="images/04_on_time_pct.png" alt="04 on time pct.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** After seeing a high mean in one zone, what is the safest next step?

**Options:**
- A) Hide the zone
- B) Check rain and item count in that zone
- C) Delete CSV
- D) Remove labels

**Correct Answer:** B

**Explanation:**
- **A)** Context explains spikes.
- **B)** Hiding is misleading.
- **C)** Deleting loses data.
- **D)** Labels help review.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Which zone breached the promise and how do charts prove it?**</font>

Yes. Bar and hist show spread; labels name Whitefield as slowest mean; nineteen orders pass twenty-five minutes.

> <font color="red">**🎯 Instructor Note**</font> Poll: mean above median on a right tail.

```python
print(round(float(df["delivery_min"].mean()), 2))
print(int((df["on_time"] == "yes").sum()))
```

**Output**

```
15.46
84
```

#### <font color='#c2410c'>Code Explanation</font>

- mean uses all 120 rows.
- on_time counts yes flags at the 18 minute cut.

### <font color='green'>Outcome</font>

| Desk view | Table only | Matplotlib |
|:--|:-:|:-:|
| Sees outliers | Hard | Yes |
| Shares with lead | Slow | Fast |

> <font color='green'>**Therefore,**</font> Meera should load the CSV, plot counts and spread, label axes, and recommend riders for Whitefield before changing the promise banner.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Create core plots with Matplotlib | plt.bar builds zone and category comparisons. |
| Visualise a distribution with histograms and boxplots | hist and boxplot show skew and outliers. |
| Label and title a chart for clarity | Titles and axis labels make charts manager-ready. |
| Read a chart to draw a conclusion | Counts above twenty-five minutes turn the chart into action. |
| **Practical value** | Quick-commerce ops teams ship one chart with one recommendation. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
