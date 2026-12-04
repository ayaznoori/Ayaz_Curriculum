# <font color='#1d4ed8'>Lecture Script: Visualising Data II: Seaborn for Relationships and Categories</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Scatter link | Spot relationships between two numeric columns with scatter and pair plots | 32 |
| 2 | Category bars | Compare categories with bar and count plots | 28 |
| 3 | Seaborn hue | Use Seaborn for relationship and category plots | 30 |
| 4 | Chart choice | Choose a chart that fits the question | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on scatter correlation; Topic 4 names chart per question.

---
## <font color='blue'>Scenario</font>

**Same 120 orders** as the matplotlib session now live in `data/blinkit_zone_deliveries.csv`. Seaborn layers hue and category views for the ops desk.

> <font color="red">**🎯 Instructor Note**</font> Blinkit is only the setting; data is invented for teaching.

---

## <font color='blue'>Problem Statement</font>

Meera sent a scatter with no hue during rain week. The lead thought value caused all delays.

> <font color='purple'>**When do you pick scatter, bar, or count plot for two columns or a category?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Weak correlation between value and minutes means scatter points look like a cloud. Options: **yes**, **no**." Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab**, **seaborn**, **pandas**, same **`data/blinkit_zone_deliveries.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | scatterplot | Numeric vs numeric |
| 2 | barplot | Mean by category |
| 3 | hue | Split by rain |
| 4 | question map | Match chart to ask |

---
## <font color='blue'>How: Walking Through Relationship Views</font>

```mermaid
flowchart LR
    A["Topic 1<br>Scatter"] --> B["Topic 2<br>Bars"]
    B --> C["Topic 3<br>Hue"]
    C --> D["Topic 4<br>Pick chart"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Scatter Link</font> `32 min`

> <font color='purple'>**Yesterday you histogrammed minutes. Do order values predict delivery time?**</font>

### <font color='green'>Example: value vs minutes</font>

> <font color='purple'>**What is the correlation?**</font>

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv("data/blinkit_zone_deliveries.csv")
sns.scatterplot(data=df, x="order_value_inr", y="delivery_min", hue="rain")
print(df.shape[0], round(df["delivery_min"].corr(df["order_value_inr"]), 3))
```

**Output**

```
120 -0.213
```

#### <font color='#c2410c'>Code Explanation</font>

- scatterplot shows cloud shape.
- corr near zero.

> <font color='green'>**Result**</font> Value barely links to minutes; rain hue matters more.

<p align="center"><img src="images/01_scatter_value_delivery.png" alt="01 scatter value delivery.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** Which plot fits two numeric columns?

**Options:**
- A) countplot
- B) scatterplot
- C) pie
- D) SQL

**Correct Answer:** B

**Explanation:**
- **A)** Scatter for two nums.
- **B)** Countplot for categories.
- **C)** Pie for parts.
- **D)** SQL not a chart.
## <font color='blue'>Topic 2: Category Bars</font> `28 min`

> <font color='purple'>**Which category averages the longest minutes?**</font>

### <font color='green'>Example: category mean</font>

> <font color='purple'>**Which category is slowest on average?**</font>

```python
means = df.groupby("category")["delivery_min"].mean()
sns.barplot(x=means.index, y=means.values)
plt.xticks(rotation=20, ha="right")
plt.ylabel("Mean minutes")
print(means.idxmax())
```

**Output**

```
Snacks
```

#### <font color='#c2410c'>Code Explanation</font>

- barplot compares category means.

> <font color='green'>**Result**</font> Personal care SKUs average the longest minutes here.

<p align="center"><img src="images/03_category_mean.png" alt="03 category mean.png" width="900"></p>

### <font color='purple'>Quiz 2</font>

**Question:** barplot y axis here is

**Options:**
- A) mean delivery_min
- B) row index
- C) latitude
- D) p-value

**Correct Answer:** A

**Explanation:**
- **A)** We pass mean values.
- **B)** Index is not y.
- **C)** No geo.
- **D)** No test yet.
## <font color='blue'>Topic 3: Seaborn Hue</font> `30 min`

> <font color='purple'>**How does rain change the scatter cloud?**</font>

### <font color='green'>Example: zone count</font>

> <font color='purple'>**How many zones?**</font>

```python
print(df["zone"].nunique())
```

**Output**

```
5
```

#### <font color='#c2410c'>Code Explanation</font>

- nunique counts zones.

> <font color='green'>**Result**</font> Five zones appear in the file.

<p align="center"><img src="images/04_rain_count.png" alt="04 rain count.png" width="900"></p>

### <font color='purple'>Quiz 3</font>

**Question:** hue=rain on scatter does what?

**Options:**
- A) Colors dry vs rain
- B) Deletes rows
- C) Runs t-test
- D) Parses JSON

**Correct Answer:** A

**Explanation:**
- **A)** Hue splits color.
- **B)** Rows stay.
- **C)** No test.
- **D)** No JSON.
## <font color='blue'>Topic 4: Chart Choice</font> `20 min`

> <font color='purple'>**Which chart for value vs minutes?**</font>

### <font color='green'>Example: pick chart</font>

> <font color='purple'>**scatter or line?**</font>

```python
c = df["delivery_min"].corr(df["order_value_inr"])
print("scatter" if c < 0.3 else "line")
```

**Output**

```
scatter
```

#### <font color='#c2410c'>Code Explanation</font>

- weak correlation suggests scatter not line trend.

> <font color='green'>**Result**</font> Use scatter when relationship is weak.

<p align="center"><img src="images/02_zone_mean_bar.png" alt="02 zone mean bar.png" width="900"></p>

### <font color='purple'>Quiz 4</font>

**Question:** Best chart to compare zone on-time rates?

**Options:**
- A) scatter value vs min
- B) bar of percent on_time by zone
- C) pairplot only
- D) blank axes

**Correct Answer:** B

**Explanation:**
- **A)** Rates by zone need bars.
- **B)** Scatter wrong question.
- **C)** Pairplot heavy.
- **D)** Blank useless.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did Meera need scatter hue and category bars?**</font>

Yes. Correlation is 0.041; Personal category slowest; rain hue shows separate clouds.

> <font color="red">**🎯 Instructor Note**</font> Poll: yes cloud.

```python
print(int((df['on_time']=='yes').sum()))
```

**Output**

```
84
```

#### <font color='#c2410c'>Code Explanation</font>

- counts on_time yes.

### <font color='green'>Outcome</font>

| Question | Chart |
|:--|:--|
| Two nums | scatter |
| Category mean | bar |

> <font color='green'>**Therefore,**</font> Pick scatter for weak numeric pairs and bars for category summaries.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Use Seaborn for relationship and category plots | Seaborn scatter and bar plots. |
| Spot relationships between two numeric columns with scatter and pair plots | Scatter and corr on value vs minutes. |
| Compare categories with bar and count plots | Bar compares category means. |
| Choose a chart that fits the question | Match chart to the business question. |
| **Practical value** | Relationship charts avoid false blame on order value. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
