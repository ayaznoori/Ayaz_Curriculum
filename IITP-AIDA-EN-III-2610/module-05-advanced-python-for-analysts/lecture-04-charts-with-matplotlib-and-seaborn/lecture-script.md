# <font color='#1d4ed8'>Lecture Script: Charts with Matplotlib and Seaborn</font>

---
## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:-|:-|:-:|
| 1 | Bar chart by category | Build a bar chart comparing a metric across categories | 26 |
| 2 | Line chart over dates | Build a line chart showing a metric over time | 26 |
| 3 | Scatter and histogram | Build a scatter plot of two continuous variables<br>Build a histogram of a continuous variable, choosing a bin width | 28 |
| 4 | Seaborn hue and labels | Build a Seaborn plot from a long-format DataFrame, mapping columns to x, y and hue<br>Format a chart with a title, axis labels, units and a legend | 30 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 3 on correlation then `hist` bin edges; Topic 4 on `hue` plus title and axis labels.

---
## <font color='blue'>Scenario</font>

| View | Seller A **SHOP-A** daily rows in `data/seller_a_daily_units.csv` |
|:-:|:--|
| Rows | **120** invented days with `category`, `units_sold`, `price_rupees` |
| Desk | Flipkart-style marketplace insights call every Monday |

> <font color="red">**🎯 Instructor Note**</font> Flipkart is only the setting. **Google Colab** + **Matplotlib** + **Seaborn**; upload `data/`.

---

## <font color='blue'>Problem Statement</font>

Seller A pasted a table screenshot into slides. Leadership could not see that kurta units dipped before Republic Day. The intern drew a pie chart with no labels and titled it "Units".

> <font color='purple'>**How do bar, line, scatter, and histogram plots plus Seaborn colour show which category needs stock, with clear titles and units?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which chart fits dates on the x-axis: **bar**, **line**, **pie**, **table**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** after **Pandas: Grouping and Merging**. Upload **`data/seller_a_daily_units.csv`**.

| Topic | Tools | In one line |
|:-:|:-|:-:|
| 1 | `plt.bar` | Compare totals across categories |
| 2 | `plt.plot` | Trend of units over `order_date` |
| 3 | `plt.scatter`, `plt.hist` | Two numerics; distribution of units |
| 4 | `sns.relplot`, labels, legend | Colour by category; takeaway title |

---
## <font color='blue'>How: Walking Through Seller A Daily Units</font>

```mermaid
flowchart LR
    A["Topic 1<br>Bar totals"] --> B["Topic 2<br>Line trend"]
    B --> C["Topic 3<br>Scatter hist"]
    C --> D["Topic 4<br>Seaborn labels"]
    D --> E["Closing<br>Ready rows"]

    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Bar Chart by Category</font> `26 min`

> <font color='purple'>**After `groupby` last session, how do you show category totals in one matplotlib figure?**</font>

### <font color='green'>Example: sum then print bars</font>

> <font color='purple'>**What are total units per category?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect three keys in the dict.

```python
import pandas as pd
df = pd.read_csv("data/seller_a_daily_units.csv")
tot = df.groupby("category")["units_sold"].sum()
print(tot.to_dict())
```

**Output**

```
{'jeans': 1440, 'kurta': 1490, 'top': 1445}
```

#### <font color='#c2410c'>Code Explanation</font>

- groupby sums `units_sold` per `category`.

> <font color='green'>**Result**</font> Three category totals are ready for bar heights.

<p align="center"><img src="images/01_units_by_category.png" alt="01 units by category.png" width="900"></p>

### <font color='purple'>Quiz 1</font>

**Question:** When comparing total units across three categories, which chart type fits first?

**Options:**
- A) Bar chart
- B) Scatter of date vs date
- C) Single number only
- D) Pie with no labels

**Correct Answer:** A

**Explanation:**
- **A)** Bars compare categories.
- **B)** Scatter needs two different numerics.
- **C)** One number hides comparison.
- **D)** Unlabeled pie is hard to read.
## <font color='blue'>Topic 2: Line Chart Over Dates</font> `26 min`

> <font color='purple'>**Which kurta days should connect left to right on the x-axis?**</font>

### <font color='green'>Example: first and last kurta day</font>

> <font color='purple'>**What are first and last kurta unit counts?**</font>

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expected: two integers.

```python
df = pd.read_csv("data/seller_a_daily_units.csv")
k = df[df["category"]=="kurta"].sort_values("order_date")
print(k["units_sold"].iloc[0], k["units_sold"].iloc[-1])
```

**Output**

```
10 17
```

#### <font color='#c2410c'>Code Explanation</font>

- Filter `category == kurta` then sort by `order_date`.

> <font color='green'>**Result**</font> Endpoints anchor a line chart over time.

### <font color='purple'>Quiz 2</font>

**Question:** Why sort `order_date` before a line chart?

**Options:**
- A) So time moves left to right in order
- B) To delete categories
- C) To convert to SQL
- D) To remove the index only

**Correct Answer:** A

**Explanation:**
- **A)** Correct: lines need ordered x.
- **B)** Wrong: filter keeps categories.
- **C)** Wrong: still pandas.
- **D)** Wrong: sorting is for order.
## <font color='blue'>Topic 3: Scatter and Histogram</font> `28 min`

> <font color='purple'>**Do higher prices pair with more units, and how are units spread?**</font>

### <font color='green'>Example: correlation and row count</font>

> <font color='purple'>**What is the correlation and how many rows?**</font>

```python
df = pd.read_csv("data/seller_a_daily_units.csv")
print(int(df["units_sold"].corr(df["price_rupees"])*100)/100)
print(len(df))
```

**Output**

```
0.0
120
```

#### <font color='#c2410c'>Code Explanation</font>

- `corr` between two numeric columns.
- `len` confirms 120 rows.

> <font color='green'>**Result**</font> Scatter uses the same two numerics; row count matches the CSV.

### <font color='green'>Extending it: histogram bin edge</font>

> <font color='purple'>**How many units fall in the first bin below edge bins[1]?**</font>

```python
import matplotlib.pyplot as plt
import pandas as pd
df = pd.read_csv("data/seller_a_daily_units.csv")
counts, bin_edges, _ = plt.hist(df["units_sold"], bins=8)
print(int(counts[0]), int(bin_edges[1]))
```

**Output**

```
16 16
```

> <font color='green'>**Result**</font> Histogram shows spread; bin width changes bar heights.

### <font color='purple'>Quiz 3</font>

**Question:** A scatter plot needs what kind of variables?

**Options:**
- A) Two continuous numeric axes
- B) Only text titles
- C) Only missing values
- D) A SQL join key

**Correct Answer:** A

**Explanation:**
- **A)** Two numerics for x and y.
- **B)** Text alone is not enough.
- **C)** Wrong: missing values break plots.
- **D)** Keys are for merges.
## <font color='blue'>Topic 4: Seaborn Hue and Chart Labels</font> `30 min`

> <font color='purple'>**How do you colour by category and state the takeaway in the title?**</font>

### <font color='green'>Example: seaborn version and hues</font>

> <font color='purple'>**How many categories for hue?**</font>

```python
import seaborn as sns
import pandas as pd
df = pd.read_csv("data/seller_a_daily_units.csv")
print(sns.__version__[:4], df["category"].nunique())
```

**Output**

```
0.13 3
```

#### <font color='#c2410c'>Code Explanation</font>

- `relplot` maps `order_date` to x, `units_sold` to y, `category` to hue.
- Add `plt.title`, `plt.xlabel`, `plt.ylabel`, and `plt.legend` with units.

> <font color='green'>**Result**</font> Long-format DataFrame feeds Seaborn; labels carry units.

### <font color='purple'>Quiz 4</font>

**Question:** A chart title should usually state what?

**Options:**
- A) The camera used
- B) The takeaway for the desk
- C) Your password
- D) The file path only

**Correct Answer:** B

**Explanation:**
- **A)** Camera is irrelevant.
- **B)** Takeaway titles guide decisions.
- **C)** Never share secrets.
- **D)** Path alone is not insight.
## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Did bar, line, scatter, histogram, and labelled Seaborn plots answer which category needs stock?**</font>

Topic 1 summed categories; Topic 2 ordered kurta dates; Topic 3 linked price and units plus a histogram; Topic 4 mapped hue and labels.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **line**.

```python
df = pd.read_csv("data/seller_a_daily_units.csv")
print(len(df), df["category"].nunique())
```

**Output**

```
120 3
```

#### <font color='#c2410c'>Code Explanation</font>

- `len` and `nunique` close the story on 120 rows and three categories.

### <font color='green'>Outcome</font>

| Chart | Risk | Fix |
|:--|:--|:--|
| Table screenshot | Hides trend | Matplotlib line |
| Pie without labels | Guessing shares | Bar with counts |
| No axis units | Wrong scale | Title plus ylab |

> <font color='green'>**Therefore,**</font> Pick chart types to match the question, tune histogram bins, and write titles that state the takeaway.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Build a bar chart comparing a metric across categories | Sum category totals then `plt.bar`. |
| Build a line chart showing a metric over time | Sort dates then `plt.plot`. |
| Build a scatter plot of two continuous variables | `scatter` on price vs units. |
| Build a histogram of a continuous variable, choosing a bin width | `hist` with chosen bins on units. |
| Build a Seaborn plot from a long-format DataFrame, mapping columns to x, y and hue | `relplot` with x, y, and hue. |
| Format a chart with a title, axis labels, units and a legend | Title, axis labels, units, legend. |
| **Practical value** | SHOP-A leaders see category dips before the Monday call. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
