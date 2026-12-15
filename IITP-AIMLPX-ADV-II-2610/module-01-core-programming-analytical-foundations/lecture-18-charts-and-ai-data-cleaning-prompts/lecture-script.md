# <font color='#1d4ed8'>Lecture Script: Charts and AI Data Cleaning Prompts</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Bar chart by category | Build a bar chart comparing a metric across categories | 26 |
| 2 | Line chart over weeks | Build a line chart showing a metric over time | 26 |
| 3 | Scatter plot | Build a scatter plot of two continuous variables | 28 |
| 4 | Seaborn hue and AI prompt | Build a Seaborn plot from a long-format DataFrame, mapping columns to x, y and hue<br>Write a prompt that returns a cleaning plan for a described messy dataset | 30 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Pace: Topic 1 on summed bars, Topic 4 on naming columns before you paste into **ChatGPT**, **Claude**, or **Gemini**.
> Upload `data/seller_a_listing_lines.csv` to **Google Colab**; run cells top to bottom in one notebook kernel.

---

## <font color='blue'>Scenario</font>

A **Myntra-style** fashion marketplace desk tracks Seller A **SHOP-A** listing lines each week.

**The single risk:** leadership picks the wrong chart type and misses a category dip, then trusts a vague AI reply.

- **120** listing lines in **`data/seller_a_listing_lines.csv`** (one row = one category line on a weekly listing export)
- **3** categories: kurta, top, jeans — all rows use shop code **SHOP-A**
- **3** rows carry a blank `week_label`, **3** rows have missing `units_sold`, **1** row has missing `listing_price_inr`
- Twelve week labels from **2026-W01** through **2026-W12**

> <font color="red">**🎯 Instructor Note**</font> Myntra is only the setting; the file is invented for teaching. Treat **today** in chat as **15 March 2026**.

---

## <font color='blue'>Problem Statement</font>

Intern **Riya** pasted a screenshot of the listing export into her slides. She told leadership jeans were steady because she only read the grand total row. She skipped week **2026-W08** on the kurta line chart because three blank `week_label` cells shifted her sort. She then asked **ChatGPT** to "fix the data" without naming columns, missing rules, or the fact that duplicate-looking rows were actually separate listing lines.

> <font color='purple'>**How do bar, line, and scatter plots — plus a Seaborn hue map and a careful AI cleaning prompt — make SHOP-A weekly units trustworthy before the Friday review?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which chart type belongs on the x-axis when the question is weeks in order: **bar**, **line**, **pie**, **table**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

Runs in **Google Colab** with **pandas**, **Matplotlib**, **Seaborn**, and a chat tool (**ChatGPT**, **Claude**, or **Gemini**) for the written cleaning plan. Last session you grouped and merged **`seller_a_orders_small.csv`** with **`seller_a_products_small.csv`** in **Pandas: Grouping and Merging**; today you draw the same **SHOP-A** story before you ask AI how to clean blanks.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `read_csv`, `groupby`, `matplotlib` bars | Compare total units across categories |
| 2 | filter, `sort_values`, `plt.plot` | Show kurta units across ordered weeks |
| 3 | `dropna`, `plt.scatter` | Plot price versus units on numeric rows |
| 4 | `melt`, `seaborn.relplot`, AI prompt | Colour by category; spell out cleaning steps |

---

## <font color='blue'>How: Walking Through Listing Lines</font>

```mermaid
flowchart LR
    A["Topic 1<br>Bar by<br>category"] --> B["Topic 2<br>Line over<br>weeks"]
    B --> C["Topic 3<br>Scatter<br>numeric pair"]
    C --> D["Topic 4<br>Seaborn hue<br>and prompt"]
    D --> E["Closing<br>Charts plus<br>clean plan"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Bar Chart by Category</font> `26 min`

> <font color='purple'>**You already summed `quantity` by city in groupby. Why start charts with one bar per category?**</font>

Riya's manager asks which product type moved the most units, not which city ordered most. A **bar chart** compares one total per **category**, so jeans, kurta, and top sit side by side with bar height showing units sold.

### <font color='green'>Example: total units per category</font>

> <font color='purple'>**Which category sold the most units across all 120 lines?**</font>

`groupby("category")["units_sold"].sum()` rolls listing lines into three category totals before any drawing code runs.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect a dict with three keys; jeans total is largest among kurta, top, and jeans.

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/seller_a_listing_lines.csv")
tot = df.groupby("category")["units_sold"].sum()
print(tot.to_dict())
```

**Output**

```
{'jeans': 337.0, 'kurta': 237.0, 'top': 292.0}
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 3 loads the **120** listing lines for **SHOP-A**.
- Line 4 groups by `category` and sums `units_sold`, ignoring null units for the sum.

> <font color='green'>**Result**</font> Jeans leads on total units, so a bar chart should show three bars with jeans tallest.

<p align="center"><img src="images/01_units_by_category_bar.png" alt="Bar chart of total units sold by category for SHOP-A listing lines" width="900"></p>

### <font color='green'>Extending it: draw the bars</font>

> <font color='purple'>**Does `kind='bar'` match the three totals you just printed?**</font>

```python
ax = tot.sort_values().plot(kind="bar", color="#2563eb")
print(int(ax.patches[-1].get_height()))
```

**Output**

```
337
```

> <font color='green'>**Result**</font> The tallest bar height matches the jeans total of **337** units.

### <font color='purple'>Quiz 1</font>

**Question:** When the question is "which category sold the most units overall?", which chart type fits first?

**Options:**
- A) Bar chart comparing category totals
- B) Line chart of weeks without categories
- C) Scatter of line id versus shop code
- D) Pie chart with no category labels

**Correct Answer:** A

**Explanation:**
- **A)** Correct: bars compare one metric across discrete categories.
- **B)** Wrong: lines need an ordered x-axis such as weeks.
- **C)** Wrong: shop code is constant on this file.
- **D)** Wrong: pies hide exact comparisons without clear labels.

---

## <font color='blue'>Topic 2: Line Chart Over Weeks</font> `26 min`

> <font color='purple'>**Riya missed a kurta dip because weeks were not sorted. How do you read kurta week by week?**</font>

A **line chart** needs time to run left to right in calendar order. Filter to kurta rows with a real **week_label**, group units per week, then sort so the first point is the earliest week and the last is the latest.

### <font color='green'>Example: first and last kurta week totals</font>

> <font color='purple'>**After dropping blank week labels, what are kurta units in the first and last week on the chart?**</font>

`wk["units_sold"].iloc[0]` and `.iloc[-1]` read the first and last weekly totals after **sort_values("week_label")**.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **26** then **20** after grouping kurta lines by week.

```python
kurta = df[(df["category"] == "kurta") & df["week_label"].notna()].sort_values("week_label")
wk = kurta.groupby("week_label", as_index=False)["units_sold"].sum()
print(int(wk["units_sold"].iloc[0]), int(wk["units_sold"].iloc[-1]))
```

**Output**

```
26 20
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 keeps kurta rows with a real week label.
- Line 2 sums units per week so the line has one point per week label.

> <font color='green'>**Result**</font> Kurta units fall from **26** in **2026-W01** to **20** in **2026-W12**, so a line chart can show the downward trend.

<p align="center"><img src="images/02_kurta_units_line.png" alt="Line chart of kurta units by week for SHOP-A" width="900"></p>

### <font color='green'>Extending it: plot the kurta line</font>

> <font color='purple'>**How many weekly points appear after grouping?**</font>

```python
plt.plot(wk["week_label"], wk["units_sold"], marker="o")
print(len(wk))
```

**Output**

```
12
```

> <font color='green'>**Result**</font> Twelve ordered points match twelve week labels on the x-axis.

### <font color='purple'>Quiz 2</font>

**Question:** Why sort `week_label` before you draw a line chart?

**Options:**
- A) To delete jeans rows from the file
- B) So time moves left to right in calendar order
- C) To convert the table into SQL
- D) To remove the DataFrame index only

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: filtering chooses kurta; jeans rows stay in `df`.
- **B)** Correct: lines connect points in x order.
- **C)** Wrong: the data stays in pandas.
- **D)** Wrong: sorting is about week order, not the index.

---

## <font color='blue'>Topic 3: Scatter Plot</font> `28 min`

> <font color='purple'>**Do higher listing prices link to higher units on the same line export?**</font>

A **scatter plot** pairs two numeric columns so each listing is one dot. Drop rows missing price or units first, then **corr** measures whether dots trend up, down, or barely move together.

### <font color='green'>Example: scatter-ready rows and correlation</font>

> <font color='purple'>**How many rows have both numeric price and units, and how strong is the linear link?**</font>

`dropna` keeps only complete pairs; `.corr` between **listing_price_inr** and **units_sold** returns one number near zero when the cloud is flat.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **116** clean rows and correlation near **0.008** (weak).

```python
scatter = df.dropna(subset=["units_sold", "listing_price_inr"])
r = scatter["listing_price_inr"].corr(scatter["units_sold"])
print(scatter.shape[0], round(float(r), 3))
```

**Output**

```
116 0.008
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 1 drops rows missing either numeric column.
- Line 2 measures linear association between price and units.

> <font color='green'>**Result**</font> With **116** points, price and units barely move together, so scatter shows cloud-like points rather than a tight slope.

<p align="center"><img src="images/03_price_units_scatter.png" alt="Scatter plot of listing price versus units sold on SHOP-A lines" width="900"></p>

### <font color='green'>Extending it: set axis labels</font>

> <font color='purple'>**Which column belongs on the x-axis for price versus units?**</font>

```python
plt.scatter(scatter["listing_price_inr"], scatter["units_sold"], alpha=0.6)
print(scatter["listing_price_inr"].min() > 0)
```

**Output**

```
True
```

> <font color='green'>**Result**</font> Both axes are numeric and positive, which satisfies scatter plot rules.

### <font color='purple'>Quiz 3</font>

**Question:** A scatter plot needs which kind of variables on both axes?

**Options:**
- A) Two text columns only
- B) One category and one date string
- C) Two continuous numeric columns
- D) Only missing-value flags

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: text alone cannot form numeric axes.
- **B)** Wrong: strings are not continuous measurements here.
- **C)** Correct: x and y must be numeric for `scatter`.
- **D)** Wrong: missing flags are not the metric pairing.

---

## <font color='blue'>Topic 4: Seaborn Hue and AI Prompt</font> `30 min`

> <font color='purple'>**How do you colour points by category and ask AI for a cleaning plan you can audit?**</font>

Seaborn can paint dots by **category** with **hue** when price and units are both defined. A clear AI prompt lists column names, blank counts, and the chart goal so Riya can re-run cells herself after she checks every row count.

### <font color='green'>Example: long format and hue-ready rows</font>

> <font color='purple'>**How many rows and categories remain after dropping missing units?**</font>

`plot_df` drops rows without **units_sold** so the y-axis is defined; **nunique** on **category** confirms three colours for **relplot**.

**Predict before running: What will happen?**

> <font color="red">**🎯 Instructor Note**</font> Expect **117** rows and **3** categories for `relplot` with `hue="category"`.

```python
import seaborn as sns
plot_df = df.dropna(subset=["units_sold"]).copy()
print(len(plot_df), plot_df["category"].nunique())
```

**Output**

```
117 3
```

#### <font color='#c2410c'>Code Explanation</font>

- Line 2 keeps rows that still have a unit count so y is defined.
- `relplot` can map `listing_price_inr` to x, `units_sold` to y, and `category` to `hue`.

> <font color='green'>**Result**</font> Three colours separate kurta, top, and jeans on one Seaborn scatter.

<p align="center"><img src="images/04_seaborn_hue_scatter.png" alt="Seaborn scatter with hue by category for SHOP-A listing lines" width="900"></p>

### <font color='green'>Extending it: melt to long format</font>

> <font color='purple'>**How many long rows appear when units and price become one measure column?**</font>

```python
long = plot_df.melt(
    id_vars=["line_id", "category"],
    value_vars=["units_sold", "listing_price_inr"],
    var_name="measure",
    value_name="value",
)
print(len(long), long["measure"].nunique())
```

**Output**

```
234 2
```

> <font color='green'>**Result**</font> Each listing line becomes two long rows (`units_sold` and `listing_price_inr`), which is the shape Seaborn tutorials call long format.

<p align="center"><img src="images/05_weekly_units_before_clean.png" alt="Bar chart of total units per week before AI cleaning on SHOP-A data" width="900"></p>

#### <font color='#c2410c'>Logic Explanation</font>

- Paste a **Claude** or **Gemini** prompt that lists column names (`week_label`, `units_sold`, `listing_price_inr`), states **3** blank weeks and **3** missing unit cells, and asks for an ordered cleaning plan (drop versus fill) before any chart.
- Re-run the Colab cells after you apply the plan manually; never trust AI output without checking row counts.

### <font color='purple'>Quiz 4</font>

**Question:** A useful data-cleaning prompt to **ChatGPT** should include what?

**Options:**
- A) Only the word "fix"
- B) Your account password
- C) A random emoji string with no columns
- D) Column names, missing rules, and the output you need

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: too vague to audit.
- **B)** Wrong: never share secrets in a prompt.
- **C)** Wrong: not actionable for cleaning.
- **D)** Correct: context and constraints produce a checkable plan.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**Could Riya show the kurta dip and hand leadership a cleaning checklist?**</font>

Yes. Bars compare categories, lines need sorted weeks, scatters need two numeric columns, Seaborn `hue` separates categories, and a named prompt to **ChatGPT** or **Claude** returns steps you verify in Colab.

> <font color="red">**🎯 Instructor Note**</font> Poll answer: **line** — weeks in order belong on a line chart, not a category bar.

```python
print(int(df["week_label"].isna().sum()), int(df["units_sold"].isna().sum()))
```

**Output**

```
3 3
```

#### <font color='#c2410c'>Code Explanation</font>

- Counts the blank weeks and missing unit cells Riya must mention in her AI prompt.

### <font color='green'>Outcome</font>

| | Table screenshot | Charts plus prompt |
|:--|:-:|:-:|
| See kurta week dip | Easy to hide | Line after sorted weeks |
| Document cleaning | Verbal guess | Column names and null rules in prompt |

> <font color='green'>**Therefore,**</font> Seller A should bar category totals, line kurta across sorted weeks, scatter price versus units on clean rows, colour by category in Seaborn, and send **Gemini** a cleaning plan that names **3** blank weeks and **3** missing unit cells before the Friday review.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Build a bar chart comparing a metric across categories | Sum `units_sold` by `category`, then bar plot. |
| Build a line chart showing a metric over time | Filter kurta, sort `week_label`, plot weekly totals. |
| Build a scatter plot of two continuous variables | `listing_price_inr` on x, `units_sold` on y after `dropna`. |
| Build a Seaborn plot from a long-format DataFrame, mapping columns to x, y and hue | `relplot` with `hue="category"`; `melt` for long shape. |
| Write a prompt that returns a cleaning plan for a described messy dataset | Name columns, null counts, and desired output for **ChatGPT**. |
| **Practical value** | SHOP-A leads spot category dips and audit AI cleaning steps before charts go to leadership. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
