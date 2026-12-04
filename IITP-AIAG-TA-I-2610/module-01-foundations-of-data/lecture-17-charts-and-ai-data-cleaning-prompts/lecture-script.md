# <font color='#1d4ed8'>Lecture Script: Charts and AI Data Cleaning Prompts</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Bar chart by category | Build a bar chart comparing a metric across categories | 26 |
| 2 | Line chart over weeks | Build a line chart showing a metric over time | 26 |
| 3 | Scatter plot | Build a scatter plot of two continuous variables | 28 |
| 4 | Seaborn hue and AI prompt | Build a Seaborn plot from a long-format DataFrame, mapping columns to x, y and hue<br>Write a prompt that returns a cleaning plan for a described messy dataset | 30 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Mention **ChatGPT**, **Claude**, or **Gemini** when drafting the cleaning prompt in Topic 4.

---

## <font color='blue'>Scenario</font>

Seller A's **SHOP-A** weekly units sit in **`data/seller_a_weekly_units.csv`** (**36** rows: 12 weeks × 3 categories).

> <font color="red">**🎯 Instructor Note**</font> **Google Colab**, **Matplotlib**, **Seaborn**; upload `data/`.

---

## <font color='blue'>Problem Statement</font>

The intern pasted a table screenshot into slides. Leadership could not see that jeans units dipped in week 8. She asked ChatGPT to "fix the data" without describing blank weeks or column names.

> <font color='purple'>**How do bar, line, and scatter plots plus a written AI prompt make messy SHOP-A data explainable?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Which chart fits weeks on the x-axis: **bar**, **line**, **pie**, **table**?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

**Google Colab** with **Matplotlib**, **Seaborn**, and **ChatGPT** or **Claude** or **Gemini** for the cleaning prompt. You merged SHOP-A orders in **Pandas: Grouping and Merging**; today you draw weekly unit trends before asking AI for a cleaning plan.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | `matplotlib.pyplot` bar | Compare categories |
| 2 | `plt.plot` | Trend over `week_label` |
| 3 | `plt.scatter` | Two numeric columns |
| 4 | `seaborn.relplot`, ChatGPT prompt | Colour by category; plan cleaning |

---

## <font color='blue'>How: Walking Through Weekly Units</font>

```mermaid
flowchart LR
    A["Topic 1<br>Bar"] --> B["Topic 2<br>Line"]
    B --> C["Topic 3<br>Scatter"]
    C --> D["Topic 4<br>Seaborn hue"]
    D --> E["Closing"]
    style A fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style B fill:#16a34a,stroke:#15803d,color:#ffffff
    style C fill:#d97706,stroke:#b45309,color:#ffffff
    style D fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
```

---

## <font color='blue'>Topic 1: Bar Chart by Category</font> `26 min`

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/seller_a_weekly_units.csv")
tot = df.groupby("category")["units_sold"].sum()
print(tot.to_dict())
```

**Output**

```
{'jeans': 123, 'kurta': 275, 'top': 307}
```

#### <font color='#c2410c'>Code Explanation</font>

- Lines 3-4 load weekly rows and sum units per category for bar heights.

### <font color='purple'>Quiz 1</font>

**Question:** When comparing total units across three categories, which chart type fits first?

**Options:**
- A) Bar chart
- B) Scatter of week vs week
- C) Single number text only
- D) Pie with no labels

**Correct Answer:** A

**Explanation:**
- **A)** Correct: bars compare categories.
- **B)** Wrong: scatter needs two numerics.
- **C)** Wrong: hides comparison.
- **D)** Wrong: labels matter.

---

## <font color='blue'>Topic 2: Line Chart Over Weeks</font> `26 min`

```python
kurta = df[df["category"] == "kurta"].sort_values("week_label")
print(kurta["units_sold"].iloc[0], kurta["units_sold"].iloc[-1])
```

**Output**

```
89 39
```

### <font color='purple'>Quiz 2</font>

**Question:** Why sort `week_label` before a line chart?

**Options:**
- A) So time moves left to right in order
- B) To delete categories
- C) To convert to SQL
- D) To remove the index only

**Correct Answer:** A

**Explanation:**
- **A)** Correct: lines need ordered x.
- **B)** Wrong: filter keeps kurta only.
- **C)** Wrong: still pandas.
- **D)** Wrong: sorting is for order.

---

## <font color='blue'>Topic 3: Scatter Plot</font> `28 min`

```python
pivot = df.pivot_table(index="week_label", columns="category", values="units_sold", fill_value=0)
print(pivot.shape)
print(int(pivot.iloc[0]["kurta"]), int(pivot.iloc[0]["jeans"]))
```

**Output**

```
(12, 3)
89 0
```

### <font color='purple'>Quiz 3</font>

**Question:** A scatter plot needs what kind of variables?

**Options:**
- A) Two continuous numeric axes
- B) Only text titles
- C) Only missing values
- D) A SQL join key

**Correct Answer:** A

**Explanation:**
- **A)** Correct: x and y are numeric.
- **B)** Wrong: text is not enough alone.
- **C)** Wrong: missing values break plots.
- **D)** Wrong: keys are for merges.

---

## <font color='blue'>Topic 4: Seaborn Hue and AI Prompt</font> `30 min`

```python
import seaborn as sns
print(sns.__version__[:3])
sample = df.head(4)[["week_label", "units_sold", "category"]]
print(sample.shape[1], sample["category"].nunique())
```

**Output**

```
0.1
3 2
```

#### <font color='#c2410c'>Logic Explanation</font>

- For `relplot`, map `week_label` to x, `units_sold` to y, and `category` to `hue`.
- A **ChatGPT** prompt should name columns, missing weeks, and ask for a ordered cleaning plan, then re-run the Colab cell before trusting the answer.

### <font color='purple'>Quiz 4</font>

**Question:** A useful cleaning prompt should include what?

**Options:**
- A) Column names, missing rules, and desired output
- B) Only the word "fix"
- C) Your password
- D) A random emoji string

**Correct Answer:** A

**Explanation:**
- **A)** Correct: context and constraints.
- **B)** Wrong: too vague.
- **C)** Wrong: never share secrets.
- **D)** Wrong: not actionable.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='green'>**Therefore,**</font> Pick chart types to match the question, map long data with Seaborn `hue`, and prompt an AI chat tool with column names and missing-value rules.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Build a bar chart comparing a metric across categories | Sum then bar plot categories |
| Build a line chart showing a metric over time | Sort weeks, plot units |
| Build a scatter plot of two continuous variables | Two numeric columns for x and y |
| Build a Seaborn plot from a long-format DataFrame, mapping columns to x, y and hue | `relplot` with `hue=category` |
| Write a prompt that returns a cleaning plan for a described messy dataset | Name columns, blanks, and steps |
| **Practical value** | SHOP-A leaders see dips before the weekly call |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
