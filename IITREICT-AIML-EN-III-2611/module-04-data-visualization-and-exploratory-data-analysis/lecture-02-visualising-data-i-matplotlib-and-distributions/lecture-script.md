# <font color='#1d4ed8'>Lecture Script: Visualising Data I: Matplotlib and Distributions</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Bar chart counts | Create core plots with Matplotlib | 30 |
| 2 | Histogram and boxplot | Visualise a distribution with histograms and boxplots | 30 |
| 3 | Labels and titles | Label and title a chart for clarity | 30 |
| 4 | Read the chart | Read a chart to draw a conclusion | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 2 pairs hist with boxplot; Topic 4 states the rider sentence aloud for South zone.

---
## <font color='blue'>Scenario</font>

| Lens | What the ops desk sees |
|:-:|:-|
| **Raw table** | **120** invented **Swiggy-style** campus trips in `data/campus_delivery_stats.csv` |
| **Chart** | One labeled figure before the rain push replaces the promise tile |

> <font color="red">**🎯 Instructor Note**</font> Swiggy is only the setting; do not claim it uses this data. Upload `data/` in **Google Colab**. Fixed run date **4 December 2026**.

---

## <font color='blue'>Problem Statement</font>

After descriptive stats, intern Rohan pinned median **28** minutes on the tile, but the city lead still saw only `describe()` text. Ten slow trips and rain medians at **33** were buried in columns; **South** zone mean minutes looked worst on a mental guess, yet no chart showed whether riders or rain caused it.

> <font color='purple'>**How do you draw clear matplotlib charts, label them, and state which zone needs more riders before the rain alert?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "For delivery minutes with a right tail, is the mean usually **above**, **below**, or **equal to** the median?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **matplotlib.pyplot**, **pandas** `read_csv`, file **`data/campus_delivery_stats.csv`** (**120** rows). You grouped zones last session and chose medians for the promise—today you turn the same file into charts.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | plt.bar | Compare category counts |
| 2 | hist, boxplot | See spread and outliers |
| 3 | title, xlabel, ylabel | Make charts readable |
| 4 | boolean count | Turn a plot into one sentence |

---
## <font color='blue'>How: Walking Through the Promise Tile Board</font>

```mermaid
flowchart LR
    A["Topic 1<br>Bar counts"] --> B["Topic 2<br>Hist and box"]
    B --> C["Topic 3<br>Labels"]
    C --> D["Topic 4<br>Read chart"]
    D --> E["Closing<br>Chart-backed promise"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Bar Chart Counts</font> `30 min`

> <font color='purple'>**You used groupby and SQL-style summaries last session. How do you show order counts per zone in matplotlib?**</font>

### <font color='green'>Example: orders per zone</font>

> <font color='purple'>**Which zone appears first alphabetically and how many orders does it have?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **East** first after `sort_index` with **30** orders per zone in this balanced sample.

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/campus_delivery_stats.csv")
counts = df["zone"].value_counts().sort_index()
plt.bar(counts.index, counts.values)
plt.xticks(rotation=30, ha="right")
plt.ylabel("Orders")
print(counts.index[0], int(counts.iloc[0]))
```

**Output**

```
East 30
```

#### <font color='#c2410c'>Code Explanation</font>

- `read_csv` loads **120** rows.
- `value_counts` groups by zone.
- `bar` draws one column per zone.
- `print` confirms **East** after `sort_index`.

> <font color='green'>**Result**</font> Each zone has thirty orders; the bar chart shows balance before you compare minutes.

<p align="center"><img src="images/01_order_count_by_zone.png" alt="Bar chart of thirty orders per campus zone East North South West" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Which function draws vertical bars from two lists of labels and heights?

**Options:**
- A) plt.scatter
- B) plt.bar
- C) plt.pie
- D) plt.savefig only

**Correct Answer:** B

**Explanation:**
- **A)** scatter uses points.
- **B)** bar builds columns.
- **C)** pie needs wedge sizes.
- **D)** savefig writes a file.
## <font color='blue'>Topic 2: Histogram and Boxplot</font> `30 min`

> <font color='purple'>**How many orders finish under twenty minutes, and where do slow tails sit?**</font>

### <font color='green'>Example: histogram bands</font>

> <font color='purple'>**How many deliveries are under twenty minutes and what is the median?**</font>

```python
under = (df["delivery_minutes"] < 20).sum()
med = df["delivery_minutes"].median()
plt.hist(df["delivery_minutes"], bins=[0, 10, 15, 20, 25, 30, 35, 40, 70])
plt.xlabel("Minutes")
plt.ylabel("Orders")
print(int(under), round(float(med), 1))
```

**Output**

```
15 28.0
```

#### <font color='#c2410c'>Code Explanation</font>

- `under` counts rows below **20**.
- `median` matches the **28** minute promise from last session.
- `hist` shows the right tail toward long trips.

> <font color='green'>**Result**</font> Fifteen orders finish under twenty minutes; median is **28.0** minutes.

<p align="center"><img src="images/02_delivery_hist_bins.png" alt="Histogram of delivery minutes with dashed line at 28 minute promise" width="900"></p>

### <font color='green'>Extending it: boxplot by zone</font>

> <font color='purple'>**Which zone label appears last after sorting zone names?**</font>

```python
zones = sorted(df["zone"].unique())
data = [df.loc[df.zone == z, "delivery_minutes"] for z in zones]
plt.boxplot(data, tick_labels=zones)
plt.ylabel("Minutes")
plt.xticks(rotation=25, ha="right")
print(zones[-1])
```

**Output**

```
West
```

> <font color='green'>**Result**</font> Boxplots compare spread; **West** is last alphabetically in the sorted list.

<p align="center"><img src="images/05_zone_boxplot.png" alt="Boxplot of delivery minutes for East North South West zones" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** What does a boxplot whisker usually show?

**Options:**
- A) Only the mean
- B) Row count only
- C) Spread and outliers
- D) SQL joins

**Correct Answer:** C

**Explanation:**
- **A)** The box centres on quartiles, not the mean.
- **B)** Counts belong in a bar chart.
- **C)** Whiskers and points show spread and outliers.
- **D)** Joins live in SQL.
## <font color='blue'>Topic 3: Labels and Titles</font> `30 min`

> <font color='purple'>**What title helps a lead see rain delay in one glance?**</font>

### <font color='green'>Example: title for zone means</font>

> <font color='purple'>**Which zone has the highest mean delivery minutes?**</font>

```python
means = df.groupby("zone")["delivery_minutes"].mean()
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
South
```

#### <font color='#c2410c'>Code Explanation</font>

- `groupby` mean finds zone averages.
- `title` and axis labels name the chart for managers.
- `idxmax` picks **South** as the highest mean zone.

> <font color='green'>**Result**</font> **South** has the highest mean minutes in this file.

<p align="center"><img src="images/03_mean_minutes_by_zone.png" alt="Bar chart of mean delivery minutes highest in South zone" width="900"></p>

### <font color='green'>Extending it: rain median bars</font>

> <font color='purple'>**What is the rain median in whole minutes?**</font>

```python
rain = df.groupby("rain_flag")["delivery_minutes"].median()
plt.bar(["Dry", "Rain"], rain.values)
plt.title("Median minutes by rain flag (invented)")
plt.ylabel("Minutes")
print(int(rain[1]))
```

**Output**

```
33
```

> <font color='green'>**Result**</font> Rain median is **33** minutes—matches the rain line on the promise tile.

<p align="center"><img src="images/04_rain_median_minutes.png" alt="Bar chart of median 26 minutes dry and 33 minutes rain" width="900"></p>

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

> <font color='purple'>**How many orders blow past the thirty-three minute rain promise, and what should ops do?**</font>

### <font color='green'>Example: breach count</font>

> <font color='purple'>**How many orders exceed thirty-three minutes?**</font>

```python
slow = df.loc[df["delivery_minutes"] > 33].shape[0]
print(slow)
```

**Output**

```
33
```

#### <font color='#c2410c'>Code Explanation</font>

- `shape[0]` counts breach rows.
- Compare to the **33** minute rain median from Topic 3.

> <font color='green'>**Result**</font> Thirty-three orders need a rider follow-up before the rain banner goes live.

<p align="center"><img src="images/06_above_33_minutes.png" alt="Bar chart showing 87 orders at or below 33 minutes and 33 above" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** After seeing a high mean in **South** zone, what is the safest next step?

**Options:**
- A) Hide the zone
- B) Delete the CSV
- C) Remove axis labels
- D) Check rain_flag and distance_km in that zone

**Correct Answer:** D

**Explanation:**
- **A)** Hiding misleads partners.
- **B)** Deleting loses evidence.
- **C)** Labels help review.
- **D)** Context explains spikes before moving riders.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Which zone breached the mean chart and how do counts prove the rain promise?**</font>

Yes. Bars show **South** as slowest mean; hist and boxplot show the tail; labels name rain at **33** minutes; **33** orders pass that line.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: mean **above** median on a right-skewed delivery list.

```python
print(round(float(df["delivery_minutes"].mean()), 2))
print(int((df["delivery_minutes"] <= 28).sum()))
```

**Output**

```
30.35
64
```

#### <font color='#c2410c'>Code Explanation</font>

- Mean **30.35** sits above median **28.0** from Topic 2.
- **64** orders meet the dry **28** minute promise.

### <font color='green'>Outcome</font>

| Desk view | Table only | Matplotlib |
|:--|:-:|:-:|
| Sees outliers | Hard | Yes |
| Shares with lead | Slow | Fast |

> <font color='green'>**Therefore,**</font> Rohan should load the same CSV, plot counts and spread, label axes, and recommend riders for **South** before the rain push—not another wall of `describe()` text.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Create core plots with Matplotlib | `plt.bar` builds zone and rain comparisons. |
| Visualise a distribution with histograms and boxplots | `hist` and `boxplot` show skew and outliers. |
| Label and title a chart for clarity | Titles and axis labels make charts manager-ready. |
| Read a chart to draw a conclusion | Counts above **33** minutes turn the chart into action. |
| **Practical value** | Campus food desks ship one chart with one rider recommendation. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.